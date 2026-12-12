<?php
/**
 * Quote / contact form handler for mielesatelliteantenna.com
 * Emails the request (with up to 3 photos attached) to the address below.
 */

$TO_EMAIL   = 'info@mielesatelliteantenna.com';
$FROM_EMAIL = 'info@mielesatelliteantenna.com'; // must be an address on this domain
$SUBJECT    = 'Website quote request';

$MAX_FILES  = 3;
$MAX_SIZE   = 8 * 1024 * 1024;   // per photo
$MAX_TOTAL  = 20 * 1024 * 1024;  // all photos together

// ---------------------------------------------------------------------------

$wantsJson = isset($_SERVER['HTTP_ACCEPT']) && strpos($_SERVER['HTTP_ACCEPT'], 'application/json') !== false;

function finish($ok, $error = '') {
    global $wantsJson;
    if ($wantsJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'error' => $error]);
    } else {
        header('Location: /?sent=' . ($ok ? '1' : '0') . '#quote', true, 303);
    }
    exit;
}

function field($key, $max) {
    $v = isset($_POST[$key]) ? (string) $_POST[$key] : '';
    $v = trim(str_replace("\0", '', $v));
    return function_exists('mb_substr') ? mb_substr($v, 0, $max, 'UTF-8') : substr($v, 0, $max);
}

function one_line($v) {
    return trim(preg_replace('/[\r\n\t]+/', ' ', $v));
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    header('Location: /#quote', true, 303);
    exit;
}

// Upload too big for the server (PHP drops the whole POST)
if (empty($_POST) && isset($_SERVER['CONTENT_LENGTH']) && (int) $_SERVER['CONTENT_LENGTH'] > 0) {
    finish(false, 'Your photos are too large to send. Please try smaller photos, or email them to ' . $GLOBALS['TO_EMAIL'] . '.');
}

// Spam checks: hidden field must be empty, and the form must not be sent
// faster than a human could fill it in.
if (field('website', 200) !== '') finish(true);
$ts = (int) field('ts', 20);
if ($ts > 0 && (time() - $ts) < 3) finish(true);

$name    = one_line(field('name', 100));
$email   = one_line(field('email', 150));
$phone   = one_line(field('phone', 40));
$town    = one_line(field('town', 60));
$service = one_line(field('service', 100));
$message = field('message', 5000);

if ($name === '' || $email === '' || $phone === '') {
    finish(false, 'Please fill in your name, telephone and email.');
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    finish(false, 'Please enter a valid email address.');
}
if (preg_match_all('#https?://#i', $message) > 3) {
    finish(false, 'Your message contains too many links. Please call us instead.');
}

// Turn the town slug back into a readable name
$town = ucwords(str_replace('-', ' ', preg_replace('/[^a-z\- ]/i', '', $town)));
$town = str_replace(['St Catharines', ' On The Lake'], ['St. Catharines', '-on-the-Lake'], $town);

// Simple rate limit: max 5 requests per IP per hour.
$ip = isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : 'unknown';
$rateFile = sys_get_temp_dir() . '/miele_form_' . md5($ip);
$now = time();
$hits = [];
if (is_readable($rateFile)) {
    $hits = array_filter(array_map('intval', explode(',', (string) @file_get_contents($rateFile))), function ($t) use ($now) {
        return $t > $now - 3600;
    });
}
if (count($hits) >= 5) {
    finish(false, 'Too many requests sent. Please try again later or call us.');
}

// ---------------------------------------------------------------- photos
$attachments = [];
if (!empty($_FILES['photos']) && is_array($_FILES['photos']['name'])) {
    $allowed = [IMAGETYPE_JPEG => 'jpg', IMAGETYPE_PNG => 'png', IMAGETYPE_GIF => 'gif', IMAGETYPE_WEBP => 'webp'];
    $total = 0;
    $count = min(count($_FILES['photos']['name']), $MAX_FILES);
    for ($i = 0; $i < $count; $i++) {
        $err = $_FILES['photos']['error'][$i];
        if ($err === UPLOAD_ERR_NO_FILE) continue;
        if ($err === UPLOAD_ERR_INI_SIZE || $err === UPLOAD_ERR_FORM_SIZE) {
            finish(false, 'One of your photos is too large. Please use photos under 8 MB.');
        }
        if ($err !== UPLOAD_ERR_OK) continue;
        $tmp  = $_FILES['photos']['tmp_name'][$i];
        $size = (int) $_FILES['photos']['size'][$i];
        if ($size > $MAX_SIZE) finish(false, 'One of your photos is too large. Please use photos under 8 MB.');
        $total += $size;
        if ($total > $MAX_TOTAL) finish(false, 'Your photos are too large in total. Please send fewer or smaller photos.');
        $info = @getimagesize($tmp);
        if (!$info || !isset($allowed[$info[2]])) {
            // HEIC photos from iPhones can't be checked here; attach them if the name says so
            $ext = strtolower(pathinfo($_FILES['photos']['name'][$i], PATHINFO_EXTENSION));
            if (!in_array($ext, ['heic', 'heif'], true)) continue;
            $mime = 'image/heic';
        } else {
            $ext  = $allowed[$info[2]];
            $mime = $info['mime'];
        }
        $attachments[] = [
            'name' => 'photo-' . ($i + 1) . '.' . $ext,
            'mime' => $mime,
            'data' => file_get_contents($tmp),
        ];
    }
}

$hits[] = $now;
@file_put_contents($rateFile, implode(',', $hits));

// ---------------------------------------------------------------- email
$text  = "New quote request from the website\n";
$text .= "==================================\n\n";
$text .= "Name:      $name\n";
$text .= "Telephone: $phone\n";
$text .= "Email:     $email\n";
$text .= "Town:      " . ($town !== '' ? $town : '-') . "\n";
$text .= "Service:   " . ($service !== '' ? $service : '-') . "\n\n";
$text .= "Message:\n" . ($message !== '' ? $message : '(no message)') . "\n\n";
$text .= "Photos attached: " . count($attachments) . "\n";
$text .= "----------------------------------\n";
$text .= "Sent: " . date('Y-m-d H:i') . "  |  IP: $ip\n";

$replyName = str_replace(['<', '>', '"', "\r", "\n"], '', $name);
$headers  = "From: Miele Website <$FROM_EMAIL>\r\n";
$headers .= "Reply-To: $replyName <$email>\r\n";
$headers .= "MIME-Version: 1.0\r\n";

if ($attachments) {
    $boundary = 'b' . md5(uniqid('', true));
    $headers .= "Content-Type: multipart/mixed; boundary=\"$boundary\"\r\n";
    $body  = "--$boundary\r\n";
    $body .= "Content-Type: text/plain; charset=UTF-8\r\n";
    $body .= "Content-Transfer-Encoding: 8bit\r\n\r\n";
    $body .= $text . "\r\n";
    foreach ($attachments as $a) {
        $body .= "--$boundary\r\n";
        $body .= "Content-Type: {$a['mime']}; name=\"{$a['name']}\"\r\n";
        $body .= "Content-Transfer-Encoding: base64\r\n";
        $body .= "Content-Disposition: attachment; filename=\"{$a['name']}\"\r\n\r\n";
        $body .= chunk_split(base64_encode($a['data'])) . "\r\n";
    }
    $body .= "--$boundary--\r\n";
} else {
    $headers .= "Content-Type: text/plain; charset=UTF-8\r\n";
    $headers .= "Content-Transfer-Encoding: 8bit\r\n";
    $body = $text;
}

$subjectLine = $SUBJECT . ' - ' . $name . ($town !== '' ? " ($town)" : '');
$subject = '=?UTF-8?B?' . base64_encode($subjectLine) . '?=';

$sent = @mail($TO_EMAIL, $subject, $body, $headers, '-f' . $FROM_EMAIL);

finish($sent, $sent ? '' : 'Sorry, your request could not be sent. Please call us at 905-684-1900.');
