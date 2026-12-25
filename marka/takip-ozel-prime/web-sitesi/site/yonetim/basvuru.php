<?php
// Sitedeki formların gönderildiği adres. GET ?form=ad → jeton ve dolu seçenekler; POST (JSON) → kayıt.
require __DIR__ . '/cekirdek.php';
require __DIR__ . '/icerik.php';
header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); header('X-Robots-Tag: noindex'); header('X-Content-Type-Options: nosniff');
function cevap(int $kod, array $d): never { http_response_code($kod); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
function jeton(int $t): string { return $t . '.' . substr(hash_hmac('sha256', 'form' . $t, gizli()), 0, 32); }
try {
    $post = $_SERVER['REQUEST_METHOD'] === 'POST';
    $g = $post ? json_decode((string) file_get_contents('php://input', false, null, 0, 20000), true) : $_GET;
    if (!is_array($g)) cevap(400, ['hata' => 'Form okunamadı.']);
    $ad = is_string($g['form'] ?? null) ? $g['form'] : ''; $F = formlar()[$ad] ?? null;
    if (!$F) cevap(404, ['hata' => 'Form bulunamadı.']);
    $kapali = !empty($F['kapali']) || !empty($F['bitis']) && new DateTime() >= new DateTime($F['bitis']);
    if (!$post) { try { icerik_tazele(); } catch (Throwable $x) { error_log('panel/icerik: ' . $x->getMessage()); } }
    if (!$post) cevap(200, ['jeton' => jeton(time()), 'kapali' => $kapali, 'dolu' => dolu($ad, oku('basvurular.json'))]);

    $o = $_SERVER['HTTP_ORIGIN'] ?? '';
    if ($o !== '' && parse_url($o, PHP_URL_HOST) !== explode(':', $_SERVER['HTTP_HOST'] ?? '')[0]) cevap(403, ['hata' => 'Geçersiz istek.']);
    if ($kapali) cevap(410, ['hata' => 'Bu sınavın başvuruları sona erdi.']);
    if (!empty($g['web'])) cevap(200, ['ok' => true]); // gizli alan: yalnız robotlar doldurur
    $j = is_string($g['jeton'] ?? null) ? $g['jeton'] : ''; $t = (int) $j;
    if (!hash_equals(jeton($t), $j) || time() - $t > 12 * 3600) cevap(400, ['hata' => 'Sayfa uzun süre açık kalmış. Sayfayı yenileyip yeniden deneyin.']);
    if (time() - $t < 2) cevap(429, ['hata' => 'Lütfen birkaç saniye sonra yeniden deneyin.']);
    if (empty($g['onay'])) cevap(422, ['hata' => 'Devam etmek için KVKK aydınlatma metnini okuduğunuzu işaretleyin.', 'alan' => 'onay']);
    $v = [];
    foreach ($F['alanlar'] as $k => $a) {
        $x = temiz($g['v'][$k] ?? '', $a['tur'] === 'uzun' ? 1000 : 120);
        if ($x === '') { if (!empty($a['zorunlu'])) cevap(422, ['hata' => $a['ad'] . ' alanını doldurun.', 'alan' => $k]); continue; }
        if ($a['tur'] === 'telefon' && ($x = telefon($x)) === '') cevap(422, ['hata' => 'Telefon numarasını 05XX XXX XX XX biçiminde yazın.', 'alan' => $k]);
        if ($a['tur'] === 'ad' && !preg_match('/^\p{L}[\p{L}\p{M}\s.\'’-]{2,}$/u', $x)) cevap(422, ['hata' => $a['ad'] . ' alanına adı ve soyadı yazın.', 'alan' => $k]);
        if ($a['tur'] === 'secim' && !in_array($x, $a['secenek'], true)) cevap(422, ['hata' => $a['ad'] . ' için bir seçim yapın.', 'alan' => $k]);
        $v[$k] = $x;
    }
    if (!sinir('basvuru', 30, 3600)) cevap(429, ['hata' => 'Kısa sürede çok sayıda başvuru yapıldı. Lütfen bizi arayın.']);
    $r = guncelle('basvurular.json', function (&$d) use ($ad, $F, $v) {
        $ayni = false; $kk = fn($x) => mb_strtolower(str_replace(['I', 'İ'], ['ı', 'i'], (string) $x));
        foreach ($d as $b) if ($b['form'] === $ad && $b['donem'] === $F['donem'] && ($b['v']['telefon'] ?? '') === ($v['telefon'] ?? '') && $kk($b['v']['ogrenci'] ?? '') === $kk($v['ogrenci'] ?? '')) { if ($b['v'] == $v) return 'var'; $ayni = true; }
        if (isset($F['kontenjan']) && in_array($v[$F['kontenjan']['alan']] ?? '', dolu($ad, $d), true)) return 'dolu';
        array_unshift($d, ['id' => bin2hex(random_bytes(6)), 'form' => $ad, 'donem' => $F['donem'], 'zaman' => date('c'), 'durum' => 'yeni', 'not' => '', 'tekrar' => $ayni, 'kvkk' => ayar('kvkk'), 'v' => $v]);
        return 'ok';
    });
    if ($r === 'dolu') cevap(409, ['hata' => 'Seçtiğiniz seansın kontenjanı doldu. Lütfen başka bir seans seçin.', 'alan' => $F['kontenjan']['alan'], 'dolu' => dolu($ad, oku('basvurular.json'))]);
    cevap(200, ['ok' => true]);
} catch (Throwable $x) { error_log('panel/basvuru: ' . $x->getMessage()); cevap(500, ['hata' => 'Başvurunuz şu an kaydedilemedi. Lütfen bizi arayın.']); }
