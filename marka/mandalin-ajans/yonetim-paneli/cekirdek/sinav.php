<?php
// Bursluluk sınavı modülü: panelde girilen gün, seans, sınıf ve kontenjandan sayfalardaki yazıları ve başvuru formunun seçeneklerini türetir.
// Python eşi: yertutucu.py (turet). İkisi aynı kalmalı. ayar.php'de sinav_* alanları yoksa hiçbir şey yapmaz.
declare(strict_types=1);

function sinav_ve(array $l): string { $s = array_pop($l); return $l ? implode(', ', $l) . ' ve ' . $s : (string) $s; }
function sinav_gunler(array $v): array { $g = array_values(array_unique(array_filter([$v['sinav_gun1'], $v['sinav_gun2'], $v['sinav_gun3']], fn($x) => $x !== ''))); sort($g); return $g; }
function sinav_liste(string $s): array { return $s === '' ? [] : explode(', ', $s); }
function sinav_turet(array $v): array {
    if (!isset($v['sinav_gun1'])) return $v;
    $AY = ['', 'Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']; $GN = ['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'];
    $g = array_map(fn($x) => new DateTimeImmutable($x . 'T00:00:00+03:00'), sinav_gunler($v)); $sn = sinav_liste($v['sinav_seans']); $sf = sinav_liste($v['sinav_sinif']);
    $gu = array_map(fn($d) => $d->format('j'), $g); $ay = array_map(fn($d) => $AY[(int) $d->format('n')], $g); $ilk = $g[0]; $son = $g[count($g) - 1];
    $ard = count($g) > 1 && $son->getTimestamp() - $ilk->getTimestamp() === (count($g) - 1) * 86400;
    $v['sinav_tarih'] = count(array_unique($ay)) > 1 ? sinav_ve(array_map(fn($a, $b) => "$a $b", $gu, $ay)) : ($ard ? $gu[0] . '-' . end($gu) : sinav_ve($gu)) . ' ' . $ay[0];
    $v['sinav_yil'] = $ilk->format('Y'); $v['sinav_gunad'] = sinav_ve(array_values(array_unique(array_map(fn($d) => $GN[(int) $d->format('w')], $g))));
    $v['sinav_adet'] = (string) count($sn); $v['sinav_saatler'] = sinav_ve($sn); $v['sinav_siniflar'] = sinav_ve(array_map(fn($x) => explode('.', $x)[0], $sf)) . '. sınıf';
    [$v['sinav_b1'], $v['sinav_b2']] = explode(' ', $v['sinav_burs'], 2) + [1 => ''];
    $sa = fn($d, $s, $ek = 0) => $d->setTime((int) substr($s, 0, 2) + $ek, (int) substr($s, 3))->format('Y-m-d\TH:i:sP');
    $v['sinav_bas'] = $sa($ilk, $sn[0]); $v['sinav_son'] = $sa($son, $sn[count($sn) - 1], 2); $v['sinav_kapali'] = $v['sinav_acik'] === '' ? '1' : '';
    $v['sinav_bitis'] = $v['sinav_kapali'] ? '2000-01-01T00:00:00+03:00' : $son->modify('+1 day')->format('Y-m-d\TH:i:sP');
    $h = ''; foreach ($g as $i => $d) { $a = $gu[$i] . ' ' . $ay[$i]; $b = $GN[(int) $d->format('w')]; $h .= '<div class="gs" style="--n:' . count($sn) . '"><b>' . $a . '<small>' . $b . '</small></b>';
        foreach ($sn as $x) $h .= '<label><input type="radio" name="seans" value="' . "$a $b, $x" . '" required><span>' . $x . '</span></label>'; $h .= '</div>'; }
    $v['sinav_secim'] = $h; $v['sinav_sinifsec'] = implode('', array_map(fn($x) => '<option>' . e($x) . '</option>', $sf));
    return $v;
}
function sinav_seanslar(array $v): array { preg_match_all('/value="([^"]*)"/', sinav_turet($v)['sinav_secim'], $m); return $m[1]; }
// ayar.php'deki formlar; 'sinav' işaretli olanın seçenekleri, kontenjanı ve bitişi paneldeki bilgilerden gelir
function formlar(): array {
    static $r = null; if ($r !== null) return $r;
    $r = ayar('formlar');
    foreach ($r as &$F) if (!empty($F['sinav'])) {
        $v = sinav_turet(icerik_degerler()); $F['donem'] = $v['sinav_yil']; $F['bitis'] = $v['sinav_bas']; $F['kapali'] = $v['sinav_kapali'] !== '';
        $F['kontenjan']['sayi'] = (int) $v['sinav_kontenjan']; $F['alanlar']['seans']['secenek'] = sinav_seanslar($v); $F['alanlar']['sinif']['secenek'] = sinav_liste($v['sinav_sinif']);
    }
    return $r;
}
