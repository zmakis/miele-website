<?php
/**
 * Miele parts store - shared functions.
 * Data lives OUTSIDE public_html in ~/miele-shop/ so the GitHub deploy never touches it:
 *   items.json      the items
 *   settings.json   delivery fee etc.
 *   password.hash   admin password (created once from cPanel Terminal)
 * Photos live in public_html/shop-photos/ (the deploy never deletes files).
 */

const SHOP_TO_EMAIL   = 'info@mielesatelliteantenna.com';
const SHOP_FROM_EMAIL = 'info@mielesatelliteantenna.com';
const SHOP_PHONE      = '905-684-1900';
const SHOP_PICKUP     = 'by appointment in St. Catharines';
const SHOP_SITE       = 'https://www.mielesatelliteantenna.com';

function shop_root()      { return rtrim($_SERVER['DOCUMENT_ROOT'], '/'); }
function shop_data_dir()  { return dirname(shop_root()) . '/miele-shop'; }
function shop_photo_dir() { return shop_root() . '/shop-photos'; }

function shop_ensure_dirs() {
    foreach ([shop_data_dir(), shop_photo_dir()] as $d) {
        if (!is_dir($d)) @mkdir($d, 0755, true);
    }
}

function shop_read_json($name, $default) {
    $f = shop_data_dir() . '/' . $name;
    if (!is_readable($f)) return $default;
    $j = json_decode((string) file_get_contents($f), true);
    return is_array($j) ? $j : $default;
}

function shop_write_json($name, $data) {
    shop_ensure_dirs();
    $f = shop_data_dir() . '/' . $name;
    $tmp = $f . '.tmp';
    file_put_contents($tmp, json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), LOCK_EX);
    rename($tmp, $f);
}

function shop_items()          { return shop_read_json('items.json', []); }
function shop_save_items($x)   { shop_write_json('items.json', array_values($x)); }

function shop_settings() {
    return array_merge([
        'delivery_enabled' => true,
        'delivery_fee'     => '25',
        'delivery_area'    => 'Niagara Region',
        'pickup_note'      => 'By appointment only. Call or text to arrange a time; we send the address when it is confirmed.',
    ], shop_read_json('settings.json', []));
}

function shop_find($id) {
    foreach (shop_items() as $it) if ($it['id'] === $id) return $it;
    return null;
}

function h($s) { return htmlspecialchars((string) $s, ENT_QUOTES, 'UTF-8'); }

function shop_money($v) {
    $n = (float) $v;
    return '$' . (floor($n) == $n ? number_format($n, 0) : number_format($n, 2));
}

function shop_clean($v, $max) {
    $v = trim(str_replace("\0", '', (string) $v));
    return function_exists('mb_substr') ? mb_substr($v, 0, $max, 'UTF-8') : substr($v, 0, $max);
}

/** Save an uploaded photo as a resized JPEG. Returns the file name or null. */
function shop_save_photo($tmp) {
    $info = @getimagesize($tmp);
    if (!$info || !in_array($info[2], [IMAGETYPE_JPEG, IMAGETYPE_PNG, IMAGETYPE_WEBP, IMAGETYPE_GIF], true)) return null;
    shop_ensure_dirs();
    $name = bin2hex(random_bytes(8)) . '.jpg';
    $dest = shop_photo_dir() . '/' . $name;
    if (!function_exists('imagecreatefromstring')) {
        return move_uploaded_file($tmp, $dest) ? $name : null;
    }
    $src = @imagecreatefromstring(file_get_contents($tmp));
    if (!$src) return null;
    // Phone photos: respect the camera's rotation
    if ($info[2] === IMAGETYPE_JPEG && function_exists('exif_read_data')) {
        $exif = @exif_read_data($tmp);
        $o = $exif['Orientation'] ?? 1;
        if ($o == 3) $src = imagerotate($src, 180, 0);
        if ($o == 6) $src = imagerotate($src, -90, 0);
        if ($o == 8) $src = imagerotate($src, 90, 0);
    }
    $w = imagesx($src); $hgt = imagesy($src);
    $max = 1400;
    $scale = min(1, $max / max($w, $hgt));
    $nw = (int) round($w * $scale); $nh = (int) round($hgt * $scale);
    $dst = imagecreatetruecolor($nw, $nh);
    imagefill($dst, 0, 0, imagecolorallocate($dst, 255, 255, 255));
    imagecopyresampled($dst, $src, 0, 0, 0, 0, $nw, $nh, $w, $hgt);
    imagejpeg($dst, $dest, 82);
    imagedestroy($src); imagedestroy($dst);
    return $name;
}

/** Ready-to-paste text for Kijiji / Facebook Marketplace. */
function shop_listing_text($it, $settings) {
    $lines = [];
    $lines[] = $it['title'] . ' - ' . shop_money($it['price']);
    $lines[] = '';
    if (!empty($it['notes'])) { $lines[] = $it['notes']; $lines[] = ''; }
    if ($it['description'] !== '') { $lines[] = $it['description']; $lines[] = ''; }
    $lines[] = 'Condition: ' . $it['condition'];
    if ((int) $it['qty'] > 1) $lines[] = 'Quantity available: ' . (int) $it['qty'];
    $lines[] = '';
    if (!empty($settings['delivery_enabled']) && !empty($it['delivery'])) {
        $lines[] = 'Delivery anywhere in the ' . $settings['delivery_area'] . ' for ' . shop_money($settings['delivery_fee']) . '.';
    }
    $lines[] = 'Pickup ' . SHOP_PICKUP . ' (call or text first).';
    $lines[] = 'Installation available too - we have been installing antennas and satellites in Niagara since 1993.';
    $lines[] = '';
    $lines[] = 'Call or text ' . SHOP_PHONE . ' or reserve online:';
    $lines[] = SHOP_SITE . '/parts.php#item-' . $it['id'];
    return implode("\n", $lines);
}
