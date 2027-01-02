<?php
/*
 * Formularz „Umów wizytę” – wysyła zgłoszenie e-mailem do Marcela.
 * Działa na zwykłym hostingu z PHP (np. VH.pl). Nic nie zapisuje w bazie.
 *
 * USTAWIENIA: zmień tylko adres odbiorcy, jeśli trzeba.
 * Nadawca to adres w Twojej domenie (np. formularz@magikprzezz.pl). Na części hostingów
 * trzeba założyć taką skrzynkę w panelu, żeby poczta nie trafiała do spamu.
 */
$ODBIORCA = 'marcelmazik@gmail.com';
$NADAWCA  = 'formularz@' . preg_replace('/^www\./', '', $_SERVER['HTTP_HOST'] ?? 'localhost');
$LIMIT_NA_GODZINE = 5; // ile zgłoszeń z jednego adresu IP na godzinę
date_default_timezone_set('Europe/Warsaw'); // godzina w mailu po polsku, nie UTC

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

function odpowiedz($kod, $ok, $blad = '') {
    http_response_code($kod);
    echo json_encode($ok ? ['ok' => true] : ['ok' => false, 'blad' => $blad], JSON_UNESCAPED_UNICODE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') odpowiedz(405, false, 'Tylko POST.');

// Dane przychodzą jako JSON (formularz.js) albo zwykły formularz (bez JavaScriptu).
$surowe = file_get_contents('php://input', false, null, 0, 20000);
$dane = json_decode($surowe, true);
if (!is_array($dane)) $dane = $_POST;
$pole = function ($nazwa, $max) use ($dane) {
    $v = isset($dane[$nazwa]) && is_string($dane[$nazwa]) ? trim($dane[$nazwa]) : '';
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v);
    return mb_substr($v, 0, $max);
};

// Pułapka na boty: to pole jest niewidoczne dla ludzi.
if ($pole('www', 200) !== '') odpowiedz(200, true);

$imie      = $pole('imie', 60);
$poznanie  = ['online' => 'online', 'miasto' => 'na mieście'][$pole('poznanie', 20)] ?? '';
$ubezpieczenie = $pole('ubezpieczenie', 1000);
$telefon   = $pole('telefon', 20);
$email     = $pole('email', 120);
$zgoda     = $pole('zgoda', 5);

if ($imie === '') odpowiedz(422, false, 'Brak imienia.');
if ($poznanie === '') odpowiedz(422, false, 'Brak odpowiedzi, gdzie się poznaliśmy.');
if ($ubezpieczenie === '') odpowiedz(422, false, 'Brak rodzaju ubezpieczenia.');
if (strlen(preg_replace('/\D/', '', $telefon)) < 9) odpowiedz(422, false, 'Zły numer telefonu.');
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) odpowiedz(422, false, 'Zły adres e-mail.');
if (!in_array($zgoda, ['tak', 'on', '1'], true)) odpowiedz(422, false, 'Brak zgody.');

// Prosty limit zgłoszeń z jednego adresu IP.
$ip = $_SERVER['REMOTE_ADDR'] ?? '0';
$plik = sys_get_temp_dir() . '/magik-formularz-' . md5($ip . __FILE__);
$teraz = time();
$czasy = is_file($plik) ? array_filter(array_map('intval', explode(',', (string) file_get_contents($plik))), fn($t) => $t > $teraz - 3600) : [];
if (count($czasy) >= $LIMIT_NA_GODZINE) odpowiedz(429, false, 'Za dużo zgłoszeń. Spróbuj później.');
$czasy[] = $teraz;
@file_put_contents($plik, implode(',', $czasy));

$linie = [
    'Nowe zgłoszenie z formularza „Umów wizytę”',
    '',
    'Imię: ' . $imie,
    'Gdzie się poznaliśmy: ' . $poznanie,
    'Jakie ubezpieczenie chce kupić: ' . $ubezpieczenie,
    'Telefon: ' . $telefon,
    'E-mail: ' . $email,
    '',
    'Zgoda na kontakt e-mailem i telefonem w sprawie ubezpieczeń: tak (bezterminowo, do wycofania)',
    'Wysłano: ' . date('Y-m-d H:i'),
];
$tresc = implode("\r\n", $linie);
$temat_maila = '=?UTF-8?B?' . base64_encode('Umów wizytę: ' . $imie . ', ' . $telefon) . '?=';
$naglowki = [
    'From: =?UTF-8?B?' . base64_encode('magikprzezz.pl') . '?= <' . $NADAWCA . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
];
if ($email !== '') $naglowki[] = 'Reply-To: ' . $email;

$wyslane = mail($ODBIORCA, $temat_maila, $tresc, implode("\r\n", $naglowki), '-f' . $NADAWCA);
if (!$wyslane) odpowiedz(500, false, 'Serwer nie wysłał wiadomości.');

// Formularz wysłany bez JavaScriptu: od razu strona z podziękowaniem.
if (!is_array(json_decode($surowe, true))) {
    header('Content-Type: text/html; charset=utf-8');
    header('Location: dziekuje.html', true, 303);
    exit;
}
odpowiedz(200, true);
