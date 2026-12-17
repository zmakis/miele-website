<?php
require __DIR__ . '/includes/shop.php';
$settings = shop_settings();
$all = array_values(array_filter(shop_items(), function ($i) { return in_array($i['status'], ['available', 'reserved'], true); }));
$cats = array_values(array_unique(array_filter(array_map(function ($i) { return $i['category']; }, $all))));
sort($cats);
?><!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Antenna &amp; Satellite Parts for Sale | Miele Satellite Antenna, St. Catharines</title>
  <meta name="description" content="Antennas, mounts, masts, cable, splitters and satellite parts for sale in St. Catharines. Reserve online, pick up or get it delivered in the Niagara Region.">
  <link rel="canonical" href="https://www.mielesatelliteantenna.com/parts.php">
  <meta name="theme-color" content="#5066b3">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Miele Satellite Antenna">
  <meta property="og:title" content="Antenna &amp; Satellite Parts for Sale | Miele Satellite Antenna, St. Catharines">
  <meta property="og:description" content="Antennas, mounts, masts, cable, splitters and satellite parts for sale in St. Catharines. Reserve online, pick up or get it delivered in the Niagara Region.">
  <meta property="og:url" content="https://www.mielesatelliteantenna.com/parts.php">
  <meta property="og:image" content="https://www.mielesatelliteantenna.com/images/satellite-13.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@MieleSatellites">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon-180x180.png">
  <link rel="manifest" href="/assets/manifest.json">
  <link rel="preload" href="/fonts/opensans.woff" as="font" type="font/woff" crossorigin>
  <link rel="stylesheet" href="/css/site.css?v=13">
  <link rel="stylesheet" href="/css/shop.css?v=13">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
  <div><span>Family-run since 1993</span><span>Serving the whole Niagara Region</span></div>
  <div><a href="tel:+19056841900">905-684-1900</a><a href="mailto:info@mielesatelliteantenna.com">info@mielesatelliteantenna.com</a></div>
</div></div>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand-wrap">
    <a class="brand" href="/" aria-label="Miele Satellite Antenna - home">
      <span class="brand-logo"><img src="/images/logo-icon.png" alt="" width="52" height="40"></span>
      <span class="brand-name">Miele<small>satellite antenna</small></span>
    </a>
    <a class="tvguide-link" href="https://www.ontvtonight.com/ca/guide/listings/StCatharinesNight.html" target="_blank" rel="noopener">&#128250; TV guide &middot; what&#39;s on tonight</a>
    </div>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="main-nav">
      <span></span><span></span><span></span>
    </button>
    <nav class="main-nav" id="main-nav" aria-label="Main">
      <ul>
        <li><a href="/#starlink">starlink</a></li>
        <li><a href="/#our-services">services</a></li>
        <li><a href="/parts.php">parts</a></li>
        <li><a href="/#channels">channels</a></li>
        <li><a href="/#savings">savings</a></li>
        <li><a href="/#gallery">gallery</a></li>
        <li><a href="/#faq">faq</a></li>
        <li><a href="/#quote">contact</a></li>
        <li><a class="btn nav-call" href="/#quote">Free quote</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="main">
  <section class="page-head"><div class="container">
    <div class="crumbs"><a href="/">Home</a> / Parts store</div>
    <h1>Parts store</h1>
    <p>Antennas, mounts, cable and more. Reserve online and we deliver it to you, or pick it up by appointment. Pay in person.</p>
  </div></section>
  <section class="section" style="padding-top:28px"><div class="container">
    <div class="shop-info">
      <div><strong>Reserve online</strong>No payment online. Pay on delivery or at pickup.</div>
      <div><strong>Delivery</strong><?= $settings['delivery_enabled'] ? 'We deliver anywhere in the ' . h($settings['delivery_area']) . ' for ' . shop_money($settings['delivery_fee']) . '.' : 'Pickup only for now.' ?></div>
      <div><strong>Pickup</strong><?= h($settings['pickup_note']) ?></div>
    </div>
<?php if (!$all): ?>
    <div class="shop-empty"><p><strong>New items are coming soon.</strong><br>Looking for something specific? Call <a href="tel:+19056841900">905-684-1900</a>, we probably have it.</p></div>
<?php else: ?>
<?php if (count($cats) > 1): ?>
    <div class="shop-filters" role="group" aria-label="Filter by type"><button type="button" class="on" data-cat="">All</button><?php foreach ($cats as $c): ?><button type="button" data-cat="<?= h($c) ?>"><?= h($c) ?></button><?php endforeach; ?></div>
<?php endif; ?>
    <div class="shop-grid" id="shop-grid">
<?php foreach ($all as $it): ?>
      <article class="shop-card<?= $it['status'] === 'reserved' ? ' is-reserved' : '' ?>" id="item-<?= h($it['id']) ?>" data-cat="<?= h($it['category']) ?>">
        <div class="sc-photo"><?php if ($it['photos']): ?><img src="/shop-photos/<?= h($it['photos'][0]) ?>" alt="<?= h($it['title']) ?>" loading="lazy"><?php endif; ?><?php if ($it['condition'] === 'New'): ?><span class="sc-tag">New</span><?php endif; ?></div>
        <div class="sc-body">
          <h3><?= h($it['title']) ?></h3>
          <div class="sc-price"><?= shop_money($it['price']) ?></div>
          <div class="sc-meta"><?= h($it['condition']) ?><?= !empty($it['delivery']) && $settings['delivery_enabled'] ? ' · pickup or delivery' : ' · pickup' ?></div>
          <button class="btn" type="button" data-open="<?= h($it['id']) ?>">View &amp; reserve</button>
        </div>
        <script type="application/json" class="item-data"><?= json_encode(['id' => $it['id'], 'title' => $it['title'], 'price' => (float) $it['price'], 'priceText' => shop_money($it['price']), 'condition' => $it['condition'], 'qty' => (int) $it['qty'], 'notes' => $it['notes'] ?? '', 'description' => $it['description'], 'delivery' => !empty($it['delivery']) && $settings['delivery_enabled'], 'photos' => $it['photos'], 'status' => $it['status']], JSON_HEX_TAG | JSON_HEX_AMP) ?></script>
      </article>
<?php endforeach; ?>
    </div>
<?php endif; ?>
    <div class="cta-band">
      <h2 style="text-transform:none">Need it installed?</h2>
      <p>We have been installing antennas and satellites in Niagara since 1993. Buy the part, and we can put it up for you.</p>
      <div class="hero-actions"><a class="btn" href="tel:+19056841900"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg> 905-684-1900</a><a class="btn ghost" href="/#quote">Free installation quote</a></div>
    </div>
  </div></section>
</main>

<div class="modal" id="item-modal" role="dialog" aria-modal="true" aria-labelledby="m-title">
  <div class="modal-box">
    <div class="modal-head"><div><h2 id="m-title"></h2><div class="sc-price" id="m-price"></div><div class="sc-meta" id="m-meta"></div></div><button class="modal-close" type="button" aria-label="Close">&times;</button></div>
    <div class="modal-gallery" id="m-gallery"></div>
    <p class="sc-notes" id="m-notes"></p>
    <p class="modal-desc" id="m-desc"></p>
    <form class="form" id="reserve-form" novalidate>
      <h3 style="margin:8px 0 0">Reserve it</h3>
      <input type="hidden" name="item" id="m-item">
      <input type="hidden" name="ts" id="m-ts">
      <div class="method" id="m-method">
        <label id="m-deliv-opt"><input type="radio" name="method" value="delivery">Delivery<small id="m-deliv-text"></small></label>
        <label><input type="radio" name="method" value="pickup">Pickup<small>By appointment, free</small></label>
      </div>
      <div id="m-addr-wrap" hidden><label for="m-addr">Delivery address <span class="req">*</span></label><input id="m-addr" name="address" autocomplete="street-address" maxlength="200"></div>
      <div class="form-row">
        <div><label for="m-name">Name <span class="req">*</span></label><input id="m-name" name="name" autocomplete="name" maxlength="100" required></div>
        <div><label for="m-phone">Phone <span class="req">*</span></label><input id="m-phone" name="phone" type="tel" autocomplete="tel" maxlength="40" required></div>
      </div>
      <div class="form-row">
        <div><label for="m-email">Email</label><input id="m-email" name="email" type="email" autocomplete="email" maxlength="150"></div>
        <div><label for="m-qty">Quantity</label><input id="m-qty" name="qty" type="number" min="1" value="1"></div>
      </div>
      <div><label for="m-note">Note</label><textarea id="m-note" name="note" rows="2" maxlength="1000" placeholder="Best time to call, questions..."></textarea></div>
      <div class="hp" aria-hidden="true"><input name="website" tabindex="-1" autocomplete="off"></div>
      <p class="total-line">Total: <strong id="m-total"></strong> <small>(pay on delivery / at pickup)</small></p>
      <div class="form-status" id="m-status" role="status" aria-live="polite"></div>
      <button class="btn" type="submit" style="width:100%">Reserve</button>
    </form>
  </div>
</div>
<script>window.SHOP_DELIVERY_FEE = <?= json_encode((float) $settings['delivery_fee']) ?>; window.SHOP_DELIVERY_FEE_TEXT = <?= json_encode(shop_money($settings['delivery_fee'])) ?>;</script>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h3 class="brand-title">Miele Satellite Antenna</h3>
        <p>St. Catharines &amp; the whole Niagara Region, Ontario<br>
        T.: <a href="tel:+19056841900">+1 905-684-1900</a><br>
        <a href="mailto:info@mielesatelliteantenna.com">info@mielesatelliteantenna.com</a></p>
        <div class="social">
          <a href="https://www.facebook.com/Miele-Satellite-Antenna-439481069583224/" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8V6.1c0-.8.2-1.3 1.4-1.3H17V2h-2.6C11.3 2 10.5 3.6 10.5 6v2H8v3h2.5v11H14V11h2.6l.4-3z"/></svg></a>
          <a href="https://x.com/MieleSatellites" target="_blank" rel="noopener" aria-label="X (Twitter)"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.2-8.3L1.9 3h6.4l4.4 5.8zm-1.1 16.2h1.7L7.4 4.7H5.6z"/></svg></a>
        </div>
      </div>
      <div>
        <h3>quick links</h3>
        <ul>
          <li><a href="/">home</a></li>
          <li><a href="/services.html">all services</a></li>
          <li><a href="/parts.php">parts store</a></li>
          <li><a href="/#channels">channel finder</a></li>
          <li><a href="/#savings">savings calculator</a></li>
          <li><a href="https://www.ontvtonight.com/ca/guide/listings/StCatharinesNight.html" target="_blank" rel="noopener">tv guide (on tv tonight)</a></li>
          <li><a href="/#faq">faq</a></li>
          <li><a href="/#quote">free quote</a></li>
          <li><a href="/privacy-policy.html">privacy policy</a></li>
        </ul>
      </div>
      <div>
        <h3>areas we serve</h3>
        <ul class="areas-foot"><li><a href="/areas/st-catharines.html">St. Catharines</a></li><li><a href="/areas/thorold.html">Thorold</a></li><li><a href="/areas/niagara-falls.html">Niagara Falls</a></li><li><a href="/areas/niagara-on-the-lake.html">Niagara-on-the-Lake</a></li><li><a href="/areas/welland.html">Welland</a></li><li><a href="/areas/port-colborne.html">Port Colborne</a></li><li><a href="/areas/fort-erie.html">Fort Erie</a></li><li><a href="/areas/grimsby.html">Grimsby</a></li><li><a href="/areas/beamsville.html">Beamsville</a></li><li><a href="/areas/jordan.html">Jordan</a></li><li><a href="/areas/jordan-station.html">Jordan Station</a></li><li><a href="/areas/wainfleet.html">Wainfleet</a></li><li><a href="/areas/port-robinson.html">Port Robinson</a></li><li><a href="/areas/fonthill.html">Fonthill</a></li><li><a href="/areas/fenwick.html">Fenwick</a></li><li><a href="/areas/pelham.html">Pelham</a></li></ul>
      </div>
    </div>
    <p class="copy">Copyright &copy; <span id="year">2026</span> Miele Satellite Antenna. All rights reserved.</p>
  </div>
</footer>

<div class="action-bar">
  <a class="btn" href="tel:+19056841900"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg> Call now</a>
  <a class="btn outline" href="/#quote">Free quote</a>
</div>

<script src="/js/shop.js?v=13"></script>
<script src="/js/site.js?v=13"></script>
</body>
</html>
