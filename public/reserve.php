<?php
/** Parts store: a customer reserves an item (pay at pickup / on delivery). Emails the owner. */
require __DIR__ . '/includes/shop.php';
header('Content-Type: application/json; charset=utf-8');

function out($ok, $error = '') { echo json_encode(['ok' => $ok, 'error' => $error]); exit; }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(false, 'Bad request.');
if (shop_clean($_POST['website'] ?? '', 100) !== '') out(true);                  // bot trap
$ts = (int) ($_POST['ts'] ?? 0);
if ($ts > 0 && time() - $ts < 3) out(true);

$one = function ($k, $max) { return trim(preg_replace('/[\r\n\t]+/', ' ', shop_clean($_POST[$k] ?? '', $max))); };
$name   = $one('name', 100);
$phone  = $one('phone', 40);
$email  = $one('email', 150);
$method = ($_POST['method'] ?? '') === 'delivery' ? 'delivery' : 'pickup';
$addr   = $one('address', 200);
$note   = shop_clean($_POST['note'] ?? '', 1000);
$qty    = max(1, min(99, (int) ($_POST['qty'] ?? 1)));
$item   = shop_find(preg_replace('/[^a-f0-9]/', '', (string) ($_POST['item'] ?? '')));
$set    = shop_settings();

if (!$item || !in_array($item['status'], ['available', 'reserved'], true)) out(false, 'Sorry, this item is no longer available.');
if ((int) $item['qty'] > 0) $qty = min($qty, (int) $item['qty']);
if ($name === '' || $phone === '') out(false, 'Please enter your name and phone number.');
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) out(false, 'Please check your email address.');
if ($method === 'delivery') {
    if (empty($set['delivery_enabled']) || empty($item['delivery'])) out(false, 'Delivery is not available for this item. Please choose pickup.');
    if ($addr === '') out(false, 'Please enter the delivery address.');
}

// rate limit: 5 per hour per IP
$ip = $_SERVER['REMOTE_ADDR'] ?? 'x';
$rf = sys_get_temp_dir() . '/miele_reserve_' . md5($ip);
$now = time();
$hits = is_readable($rf) ? array_filter(array_map('intval', explode(',', (string) file_get_contents($rf))), function ($t) use ($now) { return $t > $now - 3600; }) : [];
if (count($hits) >= 5) out(false, 'Too many requests. Please call ' . SHOP_PHONE . '.');
$hits[] = $now; @file_put_contents($rf, implode(',', $hits));

$total = (float) $item['price'] * $qty + ($method === 'delivery' ? (float) $set['delivery_fee'] : 0);
$t  = "New parts reservation from the website\n";
$t .= "======================================\n\n";
$t .= "Item:      {$item['title']}\n";
$t .= "Price:     " . shop_money($item['price']) . " x $qty\n";
$t .= "Method:    " . ($method === 'delivery' ? 'DELIVERY (' . shop_money($set['delivery_fee']) . ")\nAddress:   $addr" : 'Pickup (by appointment - call to arrange)') . "\n";
$t .= "Total:     " . shop_money($total) . " (paid on delivery / at pickup)\n\n";
$t .= "Name:      $name\nPhone:     $phone\nEmail:     " . ($email ?: '-') . "\n\n";
$t .= "Note:\n" . ($note !== '' ? $note : '-') . "\n\n";
$t .= "Mark it reserved or sold: " . SHOP_SITE . "/shop-admin/\n";

$headers  = "From: Miele Website <" . SHOP_FROM_EMAIL . ">\r\n";
if ($email !== '') $headers .= "Reply-To: " . str_replace(['<', '>', '"'], '', $name) . " <$email>\r\n";
$headers .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
$subject = '=?UTF-8?B?' . base64_encode('Parts reservation: ' . $item['title'] . ' - ' . $name) . '?=';

$sent = @mail(SHOP_TO_EMAIL, $subject, $t, $headers, '-f' . SHOP_FROM_EMAIL);
out($sent, $sent ? '' : 'Sorry, it could not be sent. Please call ' . SHOP_PHONE . '.');
