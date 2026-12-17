<?php
/**
 * Owner page helper: look at a product photo with Claude and suggest name, type,
 * condition, description and a price range. The owner reviews and edits before saving.
 * API key: ~/miele-shop/anthropic.key (outside public_html, never in GitHub).
 */
require __DIR__ . '/../includes/shop.php';
session_name('mieleadmin');
session_start();
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function out($a) { echo json_encode($a); exit; }

if (empty($_SESSION['ok'])) out(['ok' => false, 'error' => 'Please log in again.']);
if (!hash_equals($_SESSION['csrf'] ?? '', (string) ($_POST['csrf'] ?? ''))) out(['ok' => false, 'error' => 'Session expired. Reload the page.']);

$keyFile = shop_data_dir() . '/anthropic.key';
$key = is_readable($keyFile) ? trim((string) file_get_contents($keyFile)) : '';
if ($key === '') out(['ok' => false, 'error' => 'The AI key is not set up yet.']);

if (empty($_FILES['photo']['tmp_name']) || $_FILES['photo']['error'] !== UPLOAD_ERR_OK) out(['ok' => false, 'error' => 'Please choose a photo first.']);
$tmp = $_FILES['photo']['tmp_name'];
$info = @getimagesize($tmp);
if (!$info) out(['ok' => false, 'error' => 'That file is not a photo.']);

// shrink to max 1024px JPEG before sending
$src = @imagecreatefromstring(file_get_contents($tmp));
if (!$src) out(['ok' => false, 'error' => 'Could not read the photo.']);
if ($info[2] === IMAGETYPE_JPEG && function_exists('exif_read_data')) {
    $o = (@exif_read_data($tmp))['Orientation'] ?? 1;
    if ($o == 3) $src = imagerotate($src, 180, 0);
    if ($o == 6) $src = imagerotate($src, -90, 0);
    if ($o == 8) $src = imagerotate($src, 90, 0);
}
$w = imagesx($src); $h = imagesy($src); $s = min(1, 1024 / max($w, $h));
$dst = imagecreatetruecolor((int) ($w * $s), (int) ($h * $s));
imagecopyresampled($dst, $src, 0, 0, 0, 0, (int) ($w * $s), (int) ($h * $s), $w, $h);
ob_start(); imagejpeg($dst, null, 80); $jpeg = ob_get_clean();

$prompt = <<<TXT
You help a small family antenna & satellite installer in St. Catharines, Ontario list parts for sale on his website and on Kijiji.
Look at the photo and identify the item (TV antenna, mount, mast, tripod, rotor, coax cable, splitter, amplifier, satellite dish, LNB, receiver, etc.).
If you can read a brand or model on it, use it. Never invent a model number you cannot see.
Reply with ONLY a JSON object, no other text:
{
 "title": "short listing title, max 70 characters, brand + model if visible",
 "category": one of "Antennas","Mounts & brackets","Masts & tripods","Cable & connectors","Splitters & amplifiers","Rotors","Satellite","Other",
 "condition": one of "New","Used - like new","Used" (judge from the photo; packaging = New),
 "description": "2-4 plain sentences for buyers: what it is, what it's used for, key features you can see. No prices, no phone numbers, no hype.",
 "price_low": number in CAD, "price_high": number in CAD (typical used/new resale range in Canada; best guess),
 "confidence": "high" | "medium" | "low"
}
TXT;

$body = json_encode([
    'model' => 'claude-sonnet-5-5',
    'max_tokens' => 600,
    'messages' => [[
        'role' => 'user',
        'content' => [
            ['type' => 'image', 'source' => ['type' => 'base64', 'media_type' => 'image/jpeg', 'data' => base64_encode($jpeg)]],
            ['type' => 'text', 'text' => $prompt],
        ],
    ]],
]);

$ch = curl_init('https://api.anthropic.com/v1/messages');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 60,
    CURLOPT_HTTPHEADER => ['content-type: application/json', 'x-api-key: ' . $key, 'anthropic-version: 2023-06-01'],
    CURLOPT_POSTFIELDS => $body,
]);
$res = curl_exec($ch);
$code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

if ($res === false || $code !== 200) out(['ok' => false, 'error' => 'The AI did not answer (code ' . $code . '). Fill it in by hand this time.']);
$j = json_decode($res, true);
$text = '';
foreach (($j['content'] ?? []) as $c) if (($c['type'] ?? '') === 'text') $text .= $c['text'];
if (!preg_match('/\{.*\}/s', $text, $m) || !is_array($d = json_decode($m[0], true))) {
    out(['ok' => false, 'error' => 'Could not understand the AI answer. Try another photo.']);
}
out([
    'ok' => true,
    'title' => shop_clean($d['title'] ?? '', 120),
    'category' => shop_clean($d['category'] ?? '', 60),
    'condition' => in_array($d['condition'] ?? '', ['New', 'Used - like new', 'Used'], true) ? $d['condition'] : '',
    'description' => shop_clean($d['description'] ?? '', 1500),
    'price_low' => is_numeric($d['price_low'] ?? null) ? round($d['price_low']) : null,
    'price_high' => is_numeric($d['price_high'] ?? null) ? round($d['price_high']) : null,
    'confidence' => shop_clean($d['confidence'] ?? '', 10),
]);
