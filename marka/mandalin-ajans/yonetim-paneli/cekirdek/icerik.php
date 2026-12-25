<?php
// Site bilgileri modülü: ayar.php'deki 'icerik' alanlarını panelden değiştirir, sablon/ içindeki sayfaları yeniden yazar.
// Yer tutucular: [[x]] metin · [[t:x]] telefon · [[u:x]] adres çubuğu · [[j:x]] JSON metni · [[L:a,b]] dolu olanların JSON listesi
//                [[?x]]…[[/x]] x doluysa · [[?=x]]…[[/x]] x ilk değerindeyse
declare(strict_types=1);

function icerik_alanlar(): array { $r = []; foreach (ayar('icerik') ?? [] as $g) $r += $g['alanlar']; return $r; }
function icerik_ilk(): array { return array_map(fn($a) => $a['deger'], icerik_alanlar()); }
function icerik_degerler(): array { $i = icerik_ilk(); return array_merge($i, array_intersect_key(oku('site.json')['deger'] ?? [], $i)); }

function isle(string $t, array $v, array $ilk): string {
    $jsn = fn($x) => json_encode($x, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_THROW_ON_ERROR);
    $al = function (string $k) use ($v): string { if (!array_key_exists($k, $v)) throw new RuntimeException('bilinmeyen alan: ' . $k); return $v[$k]; };
    $t = preg_replace_callback('/\[\[\?(=?)(\w+)\]\](.*?)\[\[\/\2\]\]/s', fn($m) => ($m[1] ? $al($m[2]) === $ilk[$m[2]] : $al($m[2]) !== '') ? $m[3] : '', $t);
    if ($t === null) throw new RuntimeException('şablon işlenemedi');
    $t = preg_replace_callback('/\[\[(?:([tujL]):)?(\w+(?:,\w+)*)\]\]/', function ($m) use ($al, $jsn) {
        if ($m[1] === 'L') return $jsn(array_values(array_filter(array_map($al, explode(',', $m[2])), fn($x) => $x !== '')));
        $x = $al($m[2]);
        return match ($m[1]) { 't' => telyaz($x), 'u' => rawurlencode($x), 'j' => substr($jsn($x), 1, -1), default => e($x) };
    }, $t);
    if ($t === null || preg_match('/\[\[[?\/]/', $t)) throw new RuntimeException('şablon işlenemedi');
    return $t;
}
// Önce bütün sayfalar hazırlanır, sonra yerlerine konur; biri bile hazırlanamazsa site olduğu gibi kalır.
function icerik_yaz(array $v): int {
    $kok = dirname(__DIR__); $ilk = icerik_ilk(); $h = [];
    foreach (glob(__DIR__ . '/sablon/s--*.html') ?: [] as $f) {
        $s = file_get_contents($f); if ($s === false || $s === '') throw new RuntimeException('şablon okunamadı');
        $h[$kok . '/' . str_replace('--', '/', substr(basename($f), 3))] = isle($s, $v, $ilk);
    }
    if (!$h) throw new RuntimeException('şablon bulunamadı');
    try {
        foreach ($h as $y => $s) if (!is_dir(dirname($y)) || file_put_contents($y . '.yeni', $s) !== strlen($s)) throw new RuntimeException('sayfa yazılamadı');
        foreach ($h as $y => $s) { chmod($y . '.yeni', 0644); if (!rename($y . '.yeni', $y)) throw new RuntimeException('sayfa yerine konamadı'); }
    } finally { foreach ($h as $y => $s) if (is_file($y . '.yeni')) unlink($y . '.yeni'); }
    return count($h);
}
function icerik_surum(): string { return trim((string) @file_get_contents(__DIR__ . '/sablon/surum.txt')); }
function icerik_kaydet(array $v, string $kim): void {
    guncelle('site.json', function (&$d) use ($v, $kim) { icerik_yaz($v); $d = ['deger' => $v, 'surum' => icerik_surum(), 'kim' => $kim, 'zaman' => date('c')]; });
}
// Sitenin yeni sürümü yüklendiyse panelde kayıtlı bilgileri yeni sayfalara da işler.
function icerik_tazele(): void {
    if (!ayar('icerik') || !($s = icerik_surum())) return;
    $d = oku('site.json'); if (!$d || $d['surum'] === $s) return;
    guncelle('site.json', function (&$d) use ($s) { if ($d['surum'] === $s) return; icerik_yaz(array_merge(icerik_ilk(), array_intersect_key($d['deger'], icerik_ilk()))); $d['surum'] = $s; });
}
// Formdan geleni denetler: [değerler, hatalar]
function icerik_denetle(callable $al): array {
    $v = $h = [];
    foreach (icerik_alanlar() as $k => $a) {
        $x = trim((string) preg_replace('/\s+/u', ' ', temiz($al($k), $a['tur'] === 'uzun' ? 500 : 200))); $v[$k] = $x;
        if ($x === '') { if (!empty($a['zorunlu'])) $h[$k] = 'Bu alanı doldurun.'; continue; }
        if (str_contains($x, '[[') || str_contains($x, ']]')) { $h[$k] = 'Çift köşeli parantez kullanılamaz.'; continue; }
        if ($a['tur'] === 'telefon') { $t = telefon($x); if ($t === '') $h[$k] = 'Numarayı 05XX XXX XX XX biçiminde yazın.'; else $v[$k] = $t; }
        if ($a['tur'] === 'eposta' && !filter_var($x, FILTER_VALIDATE_EMAIL)) $h[$k] = 'Geçerli bir e-posta adresi yazın.';
        if (isset($a['desen']) && !preg_match($a['desen'], $x)) $h[$k] = $a['hata'];
        if ($a['tur'] === 'baglanti') {
            $q = preg_quote($a['site'], '/');
            if (preg_match('/^@?([\w.\-]{2,60})$/', $x, $m) && !preg_match('/(^|\.)' . $q . '$/i', $m[1])) $v[$k] = sprintf($a['kalip'], $m[1]);
            else {
                $u = 'https://' . preg_replace('#^https?://#i', '', $x); $yol = trim((string) parse_url($u, PHP_URL_PATH), '/');
                if (!filter_var($u, FILTER_VALIDATE_URL) || !preg_match('/(^|\.)' . $q . '$/i', (string) parse_url($u, PHP_URL_HOST)) || $yol === '') $h[$k] = 'Kullanıcı adını ya da ' . $a['site'] . ' ile başlayan hesap bağlantısını yazın.'; else $v[$k] = $u;
            }
        }
    }
    return [$v, $h];
}
