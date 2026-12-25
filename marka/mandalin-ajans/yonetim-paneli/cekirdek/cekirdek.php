<?php
// Mandalin yönetim paneli · ortak çekirdek. Müşteriye özel hiçbir şey buraya yazılmaz; hepsi ayar.php'dedir.
declare(strict_types=1);
const SURUM = '0.1.0';
date_default_timezone_set('Europe/Istanbul');
mb_internal_encoding('UTF-8');
$GLOBALS['AYAR'] = require __DIR__ . '/ayar.php';

function ayar(string $k) { return $GLOBALS['AYAR'][$k] ?? null; }
function e($s): string { return htmlspecialchars((string) $s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }

// Veriler web klasörünün dışında durur
function veri(string $ad): string {
    $d = ayar('veri');
    if (!is_dir($d) && !mkdir($d, 0700, true) && !is_dir($d)) throw new RuntimeException('veri klasörü açılamadı');
    return $d . '/' . $ad;
}
function oku(string $ad, array $yok = []): array {
    $f = @fopen(veri($ad), 'r'); if (!$f) return $yok;
    flock($f, LOCK_SH); $s = stream_get_contents($f); flock($f, LOCK_UN); fclose($f);
    $d = json_decode((string) $s, true); return is_array($d) ? $d : $yok;
}
// Kilitle oku-değiştir-yaz. Bozuk dosyanın üstüne yazmaz; her gün ilk yazmada yedek alır (30 gün).
function guncelle(string $ad, callable $fn) {
    $y = veri($ad); $f = fopen($y, 'c+'); if (!$f) throw new RuntimeException('dosya açılamadı');
    flock($f, LOCK_EX); $s = (string) stream_get_contents($f); $d = $s === '' ? [] : json_decode($s, true);
    if (!is_array($d)) { flock($f, LOCK_UN); fclose($f); throw new RuntimeException('veri dosyası okunamadı: ' . $ad); }
    $r = $fn($d); $yeni = json_encode($d, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR);
    if ($yeni !== $s) {
        if ($s !== '' && in_array($ad, ['basvurular.json', 'site.json'], true)) {
            $b = veri('yedek'); if (!is_dir($b)) mkdir($b, 0700); $g = $b . '/' . date($ad === 'site.json' ? 'Y-m-d-His' : 'Y-m-d') . '-' . $ad;
            if (!file_exists($g)) { file_put_contents($g, $s); chmod($g, 0600); foreach (glob($b . '/*.json') ?: [] as $x) if (filemtime($x) < time() - 30 * 86400) unlink($x); }
        }
        rewind($f); ftruncate($f, 0); if (fwrite($f, $yeni) !== strlen($yeni)) throw new RuntimeException('yazılamadı'); fflush($f); chmod($y, 0600);
    }
    flock($f, LOCK_UN); fclose($f); return $r;
}
function gizli(): string { return guncelle('gizli.json', function (&$d) { return $d['imza'] ??= bin2hex(random_bytes(32)); }); }
function temiz($s, int $n): string {
    if (!is_string($s) || !mb_check_encoding($s, 'UTF-8')) return '';
    return mb_substr(trim((string) preg_replace('/[\x00-\x09\x0B-\x1F\x7F]+/u', ' ', $s)), 0, $n);
}
// 05xx…, +90…, 90… → 10 hane; geçersizse boş
function telefon(string $s): string {
    $r = (string) preg_replace('/\D/', '', $s);
    if (strlen($r) === 12 && str_starts_with($r, '90')) $r = substr($r, 2); elseif (strlen($r) === 11 && $r[0] === '0') $r = substr($r, 1);
    return preg_match('/^[2-58]\d{9}$/', $r) ? $r : '';
}
function telyaz(string $t): string { return '0' . substr($t, 0, 3) . ' ' . substr($t, 3, 3) . ' ' . substr($t, 6, 2) . ' ' . substr($t, 8); }
// Aynı bağlantıdan belirli sürede en fazla $en işlem. Adres açık saklanmaz.
function sinir(string $is, int $en, int $sure, bool $ekle = true): bool {
    $k = substr(hash_hmac('sha256', $is . '|' . ($_SERVER['REMOTE_ADDR'] ?? ''), gizli()), 0, 24);
    return guncelle('sinir.json', function (&$d) use ($k, $en, $sure, $ekle) {
        $t = time(); foreach ($d as $x => $v) if ($v[0] < $t) unset($d[$x]);
        if (($d[$k][1] ?? 0) >= $en) return false;
        if ($ekle) $d[$k] = [$d[$k][0] ?? $t + $sure, ($d[$k][1] ?? 0) + 1];
        return true;
    });
}
function sinir_sil(string $is): void {
    $k = substr(hash_hmac('sha256', $is . '|' . ($_SERVER['REMOTE_ADDR'] ?? ''), gizli()), 0, 24);
    guncelle('sinir.json', function (&$d) use ($k) { unset($d[$k]); });
}
// Kontenjanı dolan seçenekler
function dolu(string $form, array $kayitlar): array {
    $k = ayar('formlar')[$form]['kontenjan'] ?? null; if (!$k) return [];
    $n = sayim($form, $kayitlar); return array_values(array_filter(array_keys($n), fn($x) => $n[$x] >= $k['sayi']));
}
function sayim(string $form, array $kayitlar): array {
    $F = ayar('formlar')[$form]; $a = $F['kontenjan']['alan'] ?? null; if (!$a) return [];
    $n = array_fill_keys($F['alanlar'][$a]['secenek'], 0);
    foreach ($kayitlar as $b) if ($b['form'] === $form && $b['donem'] === $F['donem'] && $b['durum'] !== 'vazgecti' && isset($n[$b['v'][$a] ?? ''])) $n[$b['v'][$a]]++;
    return $n;
}
