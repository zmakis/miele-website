<?php
/**
 * Miele parts store - owner's page (add / edit / sell items, delivery settings).
 * Password is set once from cPanel Terminal (see README.md in the repository).
 */
require __DIR__ . '/../includes/shop.php';

ini_set('session.use_strict_mode', '1');
session_name('mieleadmin');
session_set_cookie_params(['lifetime' => 0, 'path' => '/shop-admin/', 'secure' => !empty($_SERVER['HTTPS']), 'httponly' => true, 'samesite' => 'Strict']);
session_start();
header('X-Robots-Tag: noindex, nofollow');
header('Cache-Control: no-store');

$hashFile = shop_data_dir() . '/password.hash';
$hash = is_readable($hashFile) ? trim((string) file_get_contents($hashFile)) : '';
$msg = '';
$err = '';

// ------------------------------------------------------------ login / logout
function too_many_attempts($record = false) {
    $f = shop_data_dir() . '/login-attempts.json';
    $ip = $_SERVER['REMOTE_ADDR'] ?? 'x';
    $all = is_readable($f) ? (json_decode((string) file_get_contents($f), true) ?: []) : [];
    $now = time();
    $mine = array_values(array_filter($all[$ip] ?? [], function ($t) use ($now) { return $t > $now - 900; }));
    if ($record) { $mine[] = $now; $all[$ip] = $mine; shop_ensure_dirs(); @file_put_contents($f, json_encode($all), LOCK_EX); }
    return count($mine) >= 8;
}

if (isset($_GET['logout'])) {
    $_SESSION = [];
    session_destroy();
    header('Location: ./'); exit;
}

if (empty($_SESSION['ok']) && $_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['password'])) {
    if ($hash === '') {
        $err = 'The password has not been set up yet.';
    } elseif (too_many_attempts()) {
        $err = 'Too many tries. Please wait 15 minutes.';
    } elseif (password_verify((string) $_POST['password'], $hash)) {
        session_regenerate_id(true);
        $_SESSION['ok'] = true;
        $_SESSION['csrf'] = bin2hex(random_bytes(16));
        header('Location: ./'); exit;
    } else {
        too_many_attempts(true);
        $err = 'Wrong password.';
    }
}

// Option B: the folder is protected with cPanel "Directory Privacy" (the web server checks the password).
// Only REMOTE_USER / REDIRECT_REMOTE_USER: set by Apache after it checked the password. Never PHP_AUTH_USER (a visitor can send that).
$serverUser = $_SERVER['REMOTE_USER'] ?? $_SERVER['REDIRECT_REMOTE_USER'] ?? '';
if ($serverUser !== '' && empty($_SESSION['ok'])) {
    session_regenerate_id(true);
    $_SESSION['ok'] = true;
    $_SESSION['csrf'] = bin2hex(random_bytes(16));
}

$loggedIn = !empty($_SESSION['ok']);

// ------------------------------------------------------------ actions
if ($loggedIn && $_SERVER['REQUEST_METHOD'] === 'POST' && empty($_POST) && (int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 0) {
    $err = 'The photos were too big to upload all at once. Try fewer photos at a time.';
} elseif ($loggedIn && $_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!hash_equals($_SESSION['csrf'] ?? '', (string) ($_POST['csrf'] ?? ''))) {
        $err = 'Your session expired. Please try again.';
    } else {
        $action = $_POST['action'] ?? '';
        $items = shop_items();

        if ($action === 'save') {
            $id = preg_replace('/[^a-f0-9]/', '', (string) ($_POST['id'] ?? ''));
            $existing = null;
            foreach ($items as $i => $it) if ($it['id'] === $id) $existing = $i;
            $price = preg_replace('/[^0-9.]/', '', (string) ($_POST['price'] ?? ''));
            $item = [
                'id'          => $existing !== null ? $id : bin2hex(random_bytes(5)),
                'title'       => shop_clean($_POST['title'] ?? '', 120),
                'price'       => $price === '' ? '0' : $price,
                'condition'   => in_array($_POST['condition'] ?? '', ['New', 'Used - like new', 'Used'], true) ? $_POST['condition'] : 'New',
                'category'    => shop_clean($_POST['category'] ?? '', 60),
                'qty'         => max(0, min(999, (int) ($_POST['qty'] ?? 1))),
                'notes'       => shop_clean($_POST['notes'] ?? '', 1500),
                'description' => shop_clean($_POST['description'] ?? '', 3000),
                'delivery'    => !empty($_POST['delivery']),
                'status'      => $existing !== null ? $items[$existing]['status'] : 'available',
                'photos'      => $existing !== null ? $items[$existing]['photos'] : [],
                'created'     => $existing !== null ? $items[$existing]['created'] : date('c'),
                'updated'     => date('c'),
            ];
            // remove ticked photos
            foreach ((array) ($_POST['remove_photo'] ?? []) as $p) {
                $p = basename((string) $p);
                if (($k = array_search($p, $item['photos'], true)) !== false) {
                    unset($item['photos'][$k]);
                    @unlink(shop_photo_dir() . '/' . $p);
                }
            }
            $item['photos'] = array_values($item['photos']);
            // new photos
            $photoProblems = 0;
            if (!empty($_FILES['photos']) && is_array($_FILES['photos']['tmp_name'])) {
                foreach ($_FILES['photos']['tmp_name'] as $n => $tmp) {
                    $e = $_FILES['photos']['error'][$n] ?? UPLOAD_ERR_NO_FILE;
                    if ($e === UPLOAD_ERR_NO_FILE) continue;
                    if (count($item['photos']) >= 6) break;
                    if ($e !== UPLOAD_ERR_OK) { $photoProblems++; continue; }
                    if (($name = shop_save_photo($tmp)) !== null) $item['photos'][] = $name; else $photoProblems++;
                }
            }
            if ($item['title'] === '') {
                $err = 'Please give the item a name.';
            } else {
                if ($existing !== null) $items[$existing] = $item; else array_unshift($items, $item);
                shop_save_items($items);
                header('Location: ./?saved=' . $item['id'] . ($photoProblems ? '&photoerr=' . $photoProblems : '') . '#item-' . $item['id']); exit;
            }
        }

        if (in_array($action, ['reserved', 'sold', 'available', 'hide', 'delete'], true)) {
            $id = preg_replace('/[^a-f0-9]/', '', (string) ($_POST['id'] ?? ''));
            foreach ($items as $i => $it) {
                if ($it['id'] !== $id) continue;
                if ($action === 'delete') {
                    foreach ($it['photos'] as $p) @unlink(shop_photo_dir() . '/' . basename($p));
                    unset($items[$i]);
                } else {
                    $items[$i]['status'] = $action === 'hide' ? 'hidden' : $action;
                    $items[$i]['updated'] = date('c');
                }
            }
            shop_save_items($items);
            header('Location: ./?done=1'); exit;
        }

        if ($action === 'settings') {
            $s = shop_settings();
            $s['delivery_enabled'] = !empty($_POST['delivery_enabled']);
            $fee = preg_replace('/[^0-9.]/', '', (string) ($_POST['delivery_fee'] ?? ''));
            $s['delivery_fee'] = $fee === '' ? '0' : $fee;
            $s['delivery_area'] = shop_clean($_POST['delivery_area'] ?? '', 80) ?: 'Niagara Region';
            $s['pickup_note'] = shop_clean($_POST['pickup_note'] ?? '', 200);
            shop_write_json('settings.json', $s);
            header('Location: ./?settings=1'); exit;
        }
    }
}

if (isset($_GET['saved'])) $msg = 'Saved. It is on the website now.';
if (isset($_GET['photoerr'])) $err = (int) $_GET['photoerr'] . ' photo(s) could not be added. Use JPG or PNG photos (on iPhone: Settings > Camera > Formats > Most Compatible), then Edit the item and add them again.';
if (isset($_GET['done'])) $msg = 'Updated.';
if (isset($_GET['settings'])) $msg = 'Delivery settings saved.';

$settings = shop_settings();
$items = $loggedIn ? shop_items() : [];
$editing = ($loggedIn && isset($_GET['edit'])) ? shop_find(preg_replace('/[^a-f0-9]/', '', $_GET['edit'])) : null;
$showForm = $loggedIn && ($editing || isset($_GET['new']));
$csrf = $_SESSION['csrf'] ?? '';
$aiReady = is_readable(shop_data_dir() . '/anthropic.key');
?><!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Parts store - owner</title>
<link rel="stylesheet" href="/css/site.css?v=5">
<link rel="stylesheet" href="/css/shop.css?v=5">
</head>
<body class="admin">
<header class="admin-top">
  <div class="container">
    <a href="./"><strong>Miele parts store</strong> &middot; owner</a>
    <?php if ($loggedIn): ?><span><a href="/parts.php" target="_blank">View store</a><?php if ($serverUser === ''): ?> &nbsp; <a href="?logout=1">Log out</a><?php endif; ?></span><?php endif; ?>
  </div>
</header>
<main class="container admin-main">

<?php if ($msg): ?><div class="form-status ok"><?= h($msg) ?></div><?php endif; ?>
<?php if ($err): ?><div class="form-status err"><?= h($err) ?></div><?php endif; ?>

<?php if (!$loggedIn): ?>
  <form method="post" class="form admin-card login-card">
    <h1>Log in</h1>
    <?php if ($hash === ''): ?>
      <p>The store password hasn't been set yet. Set it once in cPanel: Terminal, or Directory Privacy on the shop-admin folder.</p>
    <?php else: ?>
      <div><label for="pw">Password</label><input id="pw" type="password" name="password" autocomplete="current-password" required autofocus></div>
      <button class="btn" type="submit">Log in</button>
    <?php endif; ?>
  </form>

<?php elseif ($showForm): $it = $editing ?: ['id' => '', 'title' => '', 'price' => '', 'condition' => 'New', 'category' => '', 'qty' => 1, 'notes' => '', 'description' => '', 'delivery' => true, 'photos' => []]; ?>
  <p><a href="./">&larr; Back to all items</a></p>
  <form method="post" enctype="multipart/form-data" class="form admin-card">
    <h1><?= $editing ? 'Edit item' : 'Add an item' ?></h1>
    <input type="hidden" name="csrf" value="<?= h($csrf) ?>">
    <input type="hidden" name="action" value="save">
    <input type="hidden" name="id" value="<?= h($it['id']) ?>">

    <div class="file-drop">
      <label>Photos</label>
      <div class="photo-btns">
        <label class="btn" for="photos-cam">&#128247; Take a photo</label>
        <label class="btn outline" for="photos">Choose from gallery</label>
      </div>
      <input id="photos-cam" class="vh" type="file" name="photos[]" accept="image/*" capture="environment">
      <input id="photos" class="vh" type="file" name="photos[]" accept="image/*" multiple>
      <small>Up to 6 photos. Take them one at a time, or pick several from the gallery.</small>
      <div class="thumbs" id="thumbs"></div>
      <?php if ($aiReady): ?><button type="button" class="btn ai-btn" id="ai-fill" hidden>&#10024; Fill in the details from the photo</button><?php endif; ?>
      <div class="form-status" id="ai-status"></div>
    </div>
    <?php if ($it['photos']): ?>
      <div class="cur-photos">
        <?php foreach ($it['photos'] as $p): ?>
          <label><img src="/shop-photos/<?= h($p) ?>" alt=""><span><input type="checkbox" name="remove_photo[]" value="<?= h($p) ?>"> remove</span></label>
        <?php endforeach; ?>
      </div>
    <?php endif; ?>

    <div><label for="title">Item name <span class="req">*</span></label>
      <input id="title" name="title" required maxlength="120" value="<?= h($it['title']) ?>" placeholder="e.g. Channel Master 4228HD antenna"></div>
    <div class="form-row">
      <div><label for="price">Price ($)</label><input id="price" name="price" inputmode="decimal" value="<?= h($it['price']) ?>" placeholder="e.g. 89"><small id="price-hint" class="hint"></small></div>
      <div><label for="qty">How many</label><input id="qty" name="qty" type="number" min="0" max="999" value="<?= (int) $it['qty'] ?>"></div>
    </div>
    <div class="form-row">
      <div><label for="condition">Condition</label>
        <select id="condition" name="condition"><?php foreach (['New', 'Used - like new', 'Used'] as $c): ?><option<?= $it['condition'] === $c ? ' selected' : '' ?>><?= $c ?></option><?php endforeach; ?></select></div>
      <div><label for="category">Type</label>
        <input id="category" name="category" list="cats" value="<?= h($it['category']) ?>" placeholder="Antennas, Mounts, Cable...">
        <datalist id="cats"><option>Antennas</option><option>Mounts &amp; brackets</option><option>Masts &amp; tripods</option><option>Cable &amp; connectors</option><option>Splitters &amp; amplifiers</option><option>Rotors</option><option>Satellite</option><option>Other</option></datalist></div>
    </div>
    <div><label for="notes">Your own notes (shown first)</label>
      <textarea id="notes" name="notes" maxlength="1500" rows="3" placeholder="e.g. Tested and working. Comes with mounting hardware. I can install it for you."><?= h($it['notes'] ?? '') ?></textarea></div>
    <div><label for="description">Description</label>
      <textarea id="description" name="description" maxlength="3000" placeholder="What it is, range, what's included... You can paste a description from your phone's AI app here."><?= h($it['description']) ?></textarea></div>
    <label class="check"><input type="checkbox" name="delivery" value="1"<?= !empty($it['delivery']) ? ' checked' : '' ?>> Can be delivered (uncheck for big items like towers)</label>
    <button class="btn" type="submit">Save and put on the website</button>
  </form>

<?php else: ?>
  <div class="admin-head">
    <h1>Your items</h1>
    <a class="btn" href="?new=1">+ Add an item</a>
  </div>

  <?php if (!$items): ?>
    <div class="admin-card"><p>No items yet. Tap <strong>Add an item</strong>, take a photo, type the name and price, and save.</p></div>
  <?php endif; ?>

  <div class="admin-list">
  <?php foreach ($items as $it): ?>
    <div class="admin-item status-<?= h($it['status']) ?>" id="item-<?= h($it['id']) ?>">
      <div class="ai-photo"><?php if ($it['photos']): ?><img src="/shop-photos/<?= h($it['photos'][0]) ?>" alt=""><?php endif; ?></div>
      <div class="ai-body">
        <strong><?= h($it['title']) ?></strong>
        <div><?= shop_money($it['price']) ?> &middot; <?= h($it['condition']) ?> &middot; qty <?= (int) $it['qty'] ?></div>
        <span class="pill <?= $it['status'] === 'available' ? 'strong' : ($it['status'] === 'reserved' ? 'fringe' : 'weak') ?>"><?= h(ucfirst($it['status'])) ?></span>
        <div class="ai-actions">
          <a class="btn small outline" href="?edit=<?= h($it['id']) ?>">Edit</a>
          <button class="btn small outline" type="button" data-copy="<?= h(shop_listing_text($it, $settings)) ?>">Copy for Kijiji / Facebook</button>
          <?php foreach (['reserved' => 'Mark reserved', 'sold' => 'Mark sold', 'available' => 'Available again', 'hide' => 'Hide'] as $a => $label):
              if (($a === 'reserved' && $it['status'] === 'reserved') || ($a === 'sold' && $it['status'] === 'sold') || ($a === 'available' && $it['status'] === 'available') || ($a === 'hide' && $it['status'] === 'hidden')) continue; ?>
            <form method="post"><input type="hidden" name="csrf" value="<?= h($csrf) ?>"><input type="hidden" name="id" value="<?= h($it['id']) ?>"><button class="btn small outline" name="action" value="<?= $a ?>"><?= $label ?></button></form>
          <?php endforeach; ?>
          <form method="post" onsubmit="return confirm('Delete this item and its photos?')"><input type="hidden" name="csrf" value="<?= h($csrf) ?>"><input type="hidden" name="id" value="<?= h($it['id']) ?>"><button class="btn small danger" name="action" value="delete">Delete</button></form>
        </div>
      </div>
    </div>
  <?php endforeach; ?>
  </div>

  <form method="post" class="form admin-card" style="margin-top:32px">
    <h2 style="text-transform:none;font-size:1.3rem">Pickup &amp; delivery</h2>
    <input type="hidden" name="csrf" value="<?= h($csrf) ?>">
    <input type="hidden" name="action" value="settings">
    <label class="check"><input type="checkbox" name="delivery_enabled" value="1"<?= $settings['delivery_enabled'] ? ' checked' : '' ?>> Offer delivery</label>
    <div class="form-row">
      <div><label for="fee">Delivery charge ($)</label><input id="fee" name="delivery_fee" inputmode="decimal" value="<?= h($settings['delivery_fee']) ?>"></div>
      <div><label for="area">Delivery area</label><input id="area" name="delivery_area" value="<?= h($settings['delivery_area']) ?>"></div>
    </div>
    <div><label for="pnote">Pickup note</label><input id="pnote" name="pickup_note" value="<?= h($settings['pickup_note']) ?>"></div>
    <button class="btn" type="submit">Save</button>
  </form>
<?php endif; ?>
</main>
<script>
document.querySelectorAll('[data-copy]').forEach(function (b) {
  b.addEventListener('click', function () {
    var t = b.getAttribute('data-copy');
    var done = function () { var o = b.textContent; b.textContent = 'Copied! Paste it in Kijiji'; setTimeout(function () { b.textContent = o; }, 2500); };
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(done, function () { prompt('Copy this:', t); });
    else { prompt('Copy this:', t); }
  });
});
// Make phone photos small (max 1600px JPEG) before they are sent, so big photos never hit the server's upload limit.
function shrinkPhoto(file) {
  return new Promise(function (resolve) {
    if (!/^image\//.test(file.type) || !window.createImageBitmap) return resolve(file);
    createImageBitmap(file, { imageOrientation: 'from-image' }).then(function (bmp) {
      var max = 1600, s = Math.min(1, max / Math.max(bmp.width, bmp.height));
      var c = document.createElement('canvas');
      c.width = Math.round(bmp.width * s); c.height = Math.round(bmp.height * s);
      var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
      g.drawImage(bmp, 0, 0, c.width, c.height);
      c.toBlob(function (b) { resolve(b ? new File([b], (file.name || 'photo').replace(/\.[^.]+$/, '') + '.jpg', { type: 'image/jpeg' }) : file); }, 'image/jpeg', 0.85);
    }).catch(function () { resolve(file); });
  });
}
var picked = [];
function addPicked(input) {
  Array.prototype.forEach.call(input.files, function (f) { if (picked.length < 6) picked.push(f); });
  input.value = '';
  renderThumbs();
}
function renderThumbs() {
  var th = document.getElementById('thumbs'); if (!th) return;
  th.innerHTML = '';
  picked.forEach(function (f, i) {
    var w = document.createElement('span'); w.className = 'thumb';
    var img = document.createElement('img'); img.src = URL.createObjectURL(f); img.alt = '';
    var x = document.createElement('button'); x.type = 'button'; x.textContent = '\u00d7'; x.setAttribute('aria-label', 'Remove photo');
    x.onclick = function () { picked.splice(i, 1); renderThumbs(); };
    w.appendChild(img); w.appendChild(x); th.appendChild(w);
  });
  var ai = document.getElementById('ai-fill'); if (ai) ai.hidden = !picked.length;
}
['photos', 'photos-cam'].forEach(function (id) { var el = document.getElementById(id); if (el) el.addEventListener('change', function () { addPicked(el); }); });

var itemForm = document.querySelector('form input[name=action][value=save]');
itemForm = itemForm && itemForm.form;
if (itemForm) itemForm.addEventListener('submit', function (e) {
  if (!picked.length || !window.fetch) return;   // no new photos: normal submit
  e.preventDefault();
  var btn = itemForm.querySelector('button[type=submit]');
  btn.disabled = true; btn.textContent = 'Saving photos...';
  Promise.all(picked.map(shrinkPhoto)).then(function (small) {
    var fd = new FormData(itemForm);
    fd.delete('photos[]');
    small.forEach(function (f) { fd.append('photos[]', f, f.name); });
    return fetch(itemForm.action || location.href, { method: 'POST', body: fd, credentials: 'same-origin' });
  }).then(function (r) { location.href = r.url; })
    .catch(function () { btn.disabled = false; btn.textContent = 'Save and put on the website'; alert('Could not save. Check your connection and try again.'); });
});

var ai = document.getElementById('ai-fill'), aist = document.getElementById('ai-status');
if (ai) ai.addEventListener('click', function () {
  if (!picked.length) return;
  var fd = new FormData();
  shrinkPhoto(picked[0]).then(function (f) {
  fd.append('photo', f, f.name);
  fd.append('csrf', <?= json_encode($csrf) ?>);
  ai.disabled = true; aist.className = 'form-status ok'; aist.textContent = 'Looking at the photo... (about 10 seconds)';
  fetch('ai.php', { method: 'POST', body: fd }).then(function (r) { return r.json(); }).then(function (d) {
    if (!d.ok) { aist.className = 'form-status err'; aist.textContent = d.error; return; }
    var set = function (id, v) { var el = document.getElementById(id); if (el && v) el.value = v; };
    set('title', d.title); set('category', d.category); set('description', d.description);
    if (d.condition) document.getElementById('condition').value = d.condition;
    var hint = document.getElementById('price-hint');
    if (d.price_low && d.price_high) hint.textContent = 'AI guess: $' + d.price_low + ' - $' + d.price_high + '. You decide.';
    aist.className = 'form-status ok';
    aist.textContent = 'Done. Check the details, add your own notes, set the price, and save.' + (d.confidence === 'low' ? ' (The AI was not sure, please check carefully.)' : '');
  }).catch(function () { aist.className = 'form-status err'; aist.textContent = 'Something went wrong. Fill it in by hand this time.'; })
    .then(function () { ai.disabled = false; });
  });
});
</script>
</body>
</html>
