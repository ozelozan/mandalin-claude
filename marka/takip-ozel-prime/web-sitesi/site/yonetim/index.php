<?php
// Yönetim paneli ekranı. İlk açılışta veri klasöründeki kurulum-kodu.txt ile yönetici oluşturulur.
require __DIR__ . '/cekirdek.php';
require __DIR__ . '/icerik.php';
$nonce = base64_encode(random_bytes(12)); $yol = rtrim(dirname($_SERVER['SCRIPT_NAME']), '/') . '/';
header('X-Robots-Tag: noindex, nofollow'); header('Cache-Control: no-store'); header('X-Frame-Options: DENY'); header('Referrer-Policy: same-origin'); header('X-Content-Type-Options: nosniff');
header("Content-Security-Policy: default-src 'none'; img-src 'self'; style-src 'nonce-$nonce'; script-src 'nonce-$nonce'; connect-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'");
session_name('panel_' . substr(md5($yol . ayar('veri')), 0, 8));
session_set_cookie_params(['path' => $yol, 'secure' => true, 'httponly' => true, 'samesite' => 'Lax']); ini_set('session.use_strict_mode', '1'); session_start();
const DURUM = ['yeni' => 'Yeni', 'arandi' => 'Arandı', 'gorusme' => 'Görüşme', 'kayit' => 'Kayıt oldu', 'vazgecti' => 'Vazgeçti'];
function git(string $q = ''): never { header('Location: ' . $GLOBALS['yol'] . $q, true, 303); exit; }
function bildir(string $m): void { $_SESSION['mesaj'] = $m; }
$K = oku('giris.json'); $ben = null;
if (!empty($_SESSION['kim'])) foreach ($K as $k) if ($k['ad'] === $_SESSION['kim'] && hash_equals(substr($k['ozet'], -12), $_SESSION['iz'] ?? '') && time() - ($_SESSION['son'] ?? 0) < 8 * 3600) $ben = $k;
if ($ben) $_SESSION['son'] = time(); else unset($_SESSION['kim']);
$_SESSION['csrf'] ??= bin2hex(random_bytes(16)); $yon = ($ben['rol'] ?? '') === 'yonetici';
$P = fn(string $k) => is_string($_POST[$k] ?? null) ? $_POST[$k] : '';
$gir = function (array $k) { session_regenerate_id(true); $_SESSION['kim'] = $k['ad']; $_SESSION['iz'] = substr($k['ozet'], -12); $_SESSION['son'] = time(); };

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!hash_equals($_SESSION['csrf'], $P('csrf'))) { bildir('Sayfa yenilendi, lütfen yeniden deneyin.'); git(); }
    $is = $P('is'); $sifre = $P('sifre'); $kul = mb_strtolower(temiz($P('ad'), 40));
    $zayif = mb_strlen($sifre) < 10 ? 'Şifre en az 10 karakter olmalı.' : (strlen($sifre) > 72 ? 'Şifre çok uzun.' : '');
    if ($is === 'kur' && !$K) {
        if (!sinir('giris', 5, 900)) bildir('Çok sayıda hatalı deneme yapıldı. 15 dakika sonra yeniden deneyin.');
        elseif (!hash_equals(trim((string) @file_get_contents(veri('kurulum-kodu.txt'))) ?: random_bytes(8), strtoupper(trim($P('kod'))))) bildir('Kurulum kodu hatalı.');
        elseif ($kul === '' || $zayif) bildir($zayif ?: 'Kullanıcı adı yazın.');
        else { $y = ['ad' => $kul, 'ozet' => password_hash($sifre, PASSWORD_DEFAULT), 'rol' => 'yonetici'];
            if (guncelle('giris.json', function (&$d) use ($y) { if ($d) return false; $d = [$y]; return true; })) { @unlink(veri('kurulum-kodu.txt')); sinir_sil('giris'); $gir($y); } }
        git();
    }
    if ($is === 'giris') {
        if (!sinir('giris', 5, 900)) { bildir('Çok sayıda hatalı deneme yapıldı. 15 dakika sonra yeniden deneyin.'); git(); }
        $b = null; foreach ($K as $k) if ($k['ad'] === $kul) $b = $k;
        $dogru = password_verify($sifre, $b['ozet'] ?? '$2y$10$abcdefghijklmnopqrstuuW3r2B0V8d1mYb9mR5q3e8uQd6bXo1yG');
        if ($b && $dogru) { sinir_sil('giris'); $gir($b); } else bildir('Kullanıcı adı ya da şifre hatalı.');
        git();
    }
    if (!$ben) { if ($P('js')) { http_response_code(403); exit; } git(); }
    if ($is === 'cikis') { $_SESSION = []; session_destroy(); git(); }
    if ($is === 'kayit') {
        $id = $P('id'); $du = $P('durum'); $not = temiz($P('not'), 1000);
        $ok = isset(DURUM[$du]) && guncelle('basvurular.json', function (&$d) use ($id, $du, $not, $ben) { foreach ($d as &$b) if ($b['id'] === $id) { $b['durum'] = $du; $b['not'] = $not; $b['kim'] = $ben['ad']; $b['degisti'] = date('c'); return true; } return false; });
        http_response_code($ok ? 200 : 400); exit($ok ? 'ok' : 'hata');
    }
    if ($is === 'icerik' && ayar('icerik')) {
        $b = $P('b'); if (!in_array($b, icerik_sekmeler(), true)) git('?s=icerik');
        [$v, $h] = icerik_denetle(fn($k) => is_array($_POST[$k] ?? null) ? implode(', ', array_filter($_POST[$k], 'is_string')) : $P($k), $b);
        if ($h) { $_SESSION['taslak'] = [$v, $h, $b]; bildir('Kaydedilmedi. İşaretli alanları düzeltin.'); }
        else try {
            $ek = ''; $eski = icerik_degerler(); icerik_kaydet($v, $ben['ad']);
            if (isset($v['sinav_gun1'])) { // kaldırılan seansa başvurmuş olanlar
                $kal = array_diff(sinav_seanslar($eski), sinav_seanslar($v)); $n = count(array_filter(oku('basvurular.json'), fn($x) => $x['donem'] === substr($eski['sinav_gun1'], 0, 4) && $x['durum'] !== 'vazgecti' && in_array($x['v']['seans'] ?? '', $kal, true)));
                if ($n) $ek = " Kaldırdığınız seanslarda $n başvuru var, velilere haber verin."; }
            bildir('Kaydedildi, site güncellendi.' . $ek); }
        catch (Throwable $x) { error_log('panel/icerik: ' . $x->getMessage()); $_SESSION['taslak'] = [$v, [], $b]; bildir('Site güncellenemedi. Birazdan yeniden deneyin; sürerse ajansınıza haber verin.'); }
        git('?s=icerik&b=' . rawurlencode($b));
    }
    if ($is === 'sil' && $yon) { $id = $P('id'); guncelle('basvurular.json', function (&$d) use ($id) { $d = array_values(array_filter($d, fn($b) => $b['id'] !== $id)); }); bildir('Başvuru silindi.'); git('?form=' . rawurlencode($P('form'))); }
    if ($is === 'sifre') {
        if (!password_verify($P('eski'), $ben['ozet'])) bildir('Şu anki şifreniz hatalı.'); elseif ($zayif) bildir($zayif);
        else { $o = password_hash($sifre, PASSWORD_DEFAULT); guncelle('giris.json', function (&$d) use ($ben, $o) { foreach ($d as &$k) if ($k['ad'] === $ben['ad']) $k['ozet'] = $o; }); $gir(['ad' => $ben['ad'], 'ozet' => $o]); bildir('Şifreniz değişti.'); }
        git('?s=hesap');
    }
    if ($is === 'kisi-ekle' && $yon) {
        if ($kul === '' || $zayif) bildir($zayif ?: 'Kullanıcı adı yazın.');
        else { $y = ['ad' => $kul, 'ozet' => password_hash($sifre, PASSWORD_DEFAULT), 'rol' => $P('rol') === 'yonetici' ? 'yonetici' : 'kurum'];
            bildir(guncelle('giris.json', function (&$d) use ($y) { foreach ($d as $k) if ($k['ad'] === $y['ad']) return false; $d[] = $y; return true; }) ? 'Kullanıcı eklendi.' : 'Bu kullanıcı adı zaten var.'); }
        git('?s=hesap');
    }
    if ($is === 'kisi-sil' && $yon && $kul !== $ben['ad']) { guncelle('giris.json', function (&$d) use ($kul) { $d = array_values(array_filter($d, fn($k) => $k['ad'] !== $kul)); }); bildir('Kullanıcı silindi.'); git('?s=hesap'); }
    git();
}
$FR = formlar(); $form = is_string($_GET['form'] ?? null) && isset($FR[$_GET['form']]) ? $_GET['form'] : array_key_first($FR); $F = $FR[$form]; $hesap = ($_GET['s'] ?? '') === 'hesap'; $icerik = ayar('icerik') && ($_GET['s'] ?? '') === 'icerik';
if ($ben) try { icerik_tazele(); } catch (Throwable $x) { error_log('panel/icerik: ' . $x->getMessage()); }
if ($ben && isset($_GET['excel'])) {
    header('Content-Type: text/csv; charset=utf-8'); header('Content-Disposition: attachment; filename="' . $form . '-' . date('Y-m-d') . '.csv"');
    $o = fopen('php://output', 'w'); fwrite($o, "\xEF\xBB\xBF"); $h = fn($x) => preg_match('/^[=+\-@\t\r]/', (string) $x) ? "'" . $x : (string) $x;
    fputcsv($o, array_merge(['Tarih', 'Dönem'], array_column($F['alanlar'], 'ad'), ['Durum', 'Not']), ';', '"', '');
    foreach (oku('basvurular.json') as $b) if ($b['form'] === $form) fputcsv($o, array_map($h, array_merge([date('d.m.Y H:i', strtotime($b['zaman'])), $b['donem']], array_map(fn($k) => $k === 'telefon' ? telyaz($b['v'][$k] ?? '') : ($b['v'][$k] ?? ''), array_keys($F['alanlar'])), [DURUM[$b['durum']] ?? '', $b['not']])), ';', '"', '');
    exit;
}
if (!$K && !file_exists(veri('kurulum-kodu.txt'))) { file_put_contents(veri('kurulum-kodu.txt'), strtoupper(bin2hex(random_bytes(5))) . "\n"); chmod(veri('kurulum-kodu.txt'), 0600); }
$mesaj = $_SESSION['mesaj'] ?? ''; unset($_SESSION['mesaj']); $csrf = '<input type="hidden" name="csrf" value="' . e($_SESSION['csrf']) . '">'; [$r1, $r2] = ayar('renk');
?><!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="<?= e($r1) ?>"><title><?= e(ayar('ad')) ?> yönetim paneli</title>
<style nonce="<?= $nonce ?>">
:root{--l:<?= e($r1) ?>;--a:<?= e($r2) ?>;--c:#dfe3e8;--g:#51606f}*{box-sizing:border-box}[hidden]{display:none!important}body{margin:0;background:#f4f5f7;color:var(--l);font:16px/1.5 -apple-system,"Segoe UI",Roboto,Arial,sans-serif}
header{background:var(--l);color:#fff}.w{max-width:1240px;margin:auto;padding:0 16px}header .w{display:flex;align-items:center;gap:8px;min-height:64px;flex-wrap:wrap}header b{font-size:18px;margin-right:auto}header a,header button{color:#fff;background:none;border:0;font:inherit;text-decoration:none;padding:10px 12px;border-radius:10px;cursor:pointer}header a:hover,header button:hover{background:#ffffff1f}
h1{font-size:26px;margin:0}main.w{padding-block:28px 64px}.hs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px;align-items:start}.hs .kut{max-width:none;margin:0}.sek{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:24px}.sek a{padding:11px 18px;border-radius:12px;background:#fff;text-decoration:none;color:inherit;font-weight:600;border:1px solid var(--c)}.sek a[aria-current]{background:var(--l);color:#fff;border-color:var(--l)}
.ust{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:16px}.ust h1{margin-right:auto}input,select,textarea{font:inherit;color:inherit;border:1px solid #b9c1cb;border-radius:10px;padding:10px 12px;background:#fff;width:100%;min-height:46px}.ust input{width:220px}.ust select{width:160px}
.b{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 18px;border-radius:10px;border:0;background:var(--a);color:var(--l);font:inherit;font-weight:700;text-decoration:none;cursor:pointer}.b.i{background:#fff;border:1px solid #b9c1cb}.b:hover{filter:brightness(.94)}:focus-visible{outline:3px solid var(--a);outline-offset:2px}
.dol{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin-bottom:20px}.dol div{display:flex;flex-direction:column;background:#fff;border:1px solid var(--c);border-radius:12px;padding:12px 14px}.dol b{display:block;font-size:20px}.dol progress{margin-top:auto;width:100%;height:8px;accent-color:var(--l)}
.kay{display:grid;gap:10px;list-style:none;margin:0;padding:0}.kay li{background:#fff;border:1px solid var(--c);border-radius:14px;padding:16px;display:grid;grid-template-columns:1.3fr 1.2fr 1.1fr 1.7fr;gap:16px;align-items:start}.kay h2{font-size:18px;margin:0}.kay small,.kay time{color:var(--g);font-size:14px;display:block}.kay .y{display:inline-block;background:var(--a);color:var(--l);font-weight:700;border-radius:6px;padding:1px 8px;margin-top:6px}
.tl{display:flex;gap:8px;flex-wrap:wrap}.tl .b{flex:1;white-space:nowrap}.d{display:grid;grid-template-columns:150px 1fr;gap:8px}.d textarea{min-height:46px;height:46px;resize:vertical}.sl{border:0;background:none;color:#a02b22;font:inherit;font-size:14px;padding:8px 0;cursor:pointer;text-decoration:underline}
.bos{background:#fff;border-radius:14px;padding:40px 20px;text-align:center;color:var(--g)}.ms{background:#fff;border-left:5px solid var(--a);border-radius:10px;padding:12px 16px;margin-bottom:20px;font-weight:600}.kut{background:#fff;border:1px solid var(--c);border-radius:16px;padding:24px;max-width:440px;display:grid;gap:14px;margin-bottom:20px}.kut h1,.kut h2{margin:0;font-size:22px}.kut label{font-weight:600}.kut p{margin:0;color:var(--g)}.tek{margin:8vh auto}fieldset.kut{min-width:0}.kut legend{float:left;width:100%;font-size:22px;font-weight:700;padding:0}.kut legend+*{clear:both}.kut small{display:block;color:var(--g);font-size:14px;margin-top:4px}.kut .ht{color:#a02b22;font-weight:600}[aria-invalid]{border:2px solid #a02b22}.kut .anh{display:flex;align-items:center;gap:12px;min-height:46px;cursor:pointer}.anh input,.cok input{width:24px;height:24px;min-height:0;margin:0;padding:0;flex:none;accent-color:var(--l)}.cok{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:0 12px;border-radius:10px}.cok[aria-invalid]{padding:10px}.cok b{grid-column:1/-1}.kut .cok label{display:flex;align-items:center;gap:10px;min-height:46px;font-weight:400;cursor:pointer}.acik{margin:0 0 20px;color:var(--g)}.kyd{position:sticky;bottom:0;background:#f4f5f7;padding:14px 0;margin-top:8px}.kis{display:flex;align-items:center;gap:10px}.kis span{margin-right:auto}
#bil{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:var(--l);color:#fff;border-radius:10px;padding:12px 20px;font-weight:600}
@media(max-width:900px){.dol{grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}.kay li{grid-template-columns:1fr;gap:12px}.ust h1{width:100%}.ust input,.ust select{flex:1 1 140px;width:auto}.d{grid-template-columns:1fr}header b{width:100%;padding-top:12px}header .w{gap:0}header a:first-of-type{margin-left:-12px}header{padding-bottom:4px}}
</style></head><body>
<?php if (!$ben): ?>
<main class="w"><form class="kut tek" method="post"><?= $csrf ?><h1><?= e(ayar('ad')) ?></h1>
<?php if ($mesaj): ?><div class="ms" role="alert"><?= e($mesaj) ?></div><?php endif ?>
<?php if (!$K): ?><p>Paneli ilk kez açıyorsunuz. Kurulum kodunu yazıp yönetici hesabını oluşturun.</p><input type="hidden" name="is" value="kur"><label>Kurulum kodu<input name="kod" required autocomplete="off"></label><label>Kullanıcı adı<input name="ad" required autocomplete="username" autocapitalize="none"></label><label>Şifre (en az 10 karakter)<input type="password" name="sifre" required minlength="10" autocomplete="new-password"></label><button class="b">Hesabı oluştur</button>
<?php else: ?><p>Yönetim paneline giriş yapın.</p><input type="hidden" name="is" value="giris"><label>Kullanıcı adı<input name="ad" required autocomplete="username" autocapitalize="none"></label><label>Şifre<input type="password" name="sifre" required autocomplete="current-password"></label><button class="b">Giriş yap</button><?php endif ?>
</form></main></body></html><?php exit; endif;
$T = oku('basvurular.json'); $yeni = fn($f) => count(array_filter($T, fn($b) => $b['form'] === $f && $b['durum'] === 'yeni')); ?>
<header><div class="w"><b><?= e(ayar('ad')) ?></b><a href="<?= e($yol) ?>">Başvurular</a><?php if (ayar('icerik')): ?><a href="?s=icerik">Site bilgileri</a><?php endif ?><a href="?s=hesap">Hesap</a><form method="post"><?= $csrf ?><input type="hidden" name="is" value="cikis"><button>Çıkış</button></form></div></header>
<main class="w"><?php if ($mesaj): ?><div class="ms" role="status"><?= e($mesaj) ?></div><?php endif ?>
<?php if ($hesap): ?><div class="hs">
<form class="kut" method="post"><?= $csrf ?><input type="hidden" name="is" value="sifre"><h2>Şifre değiştir</h2><label>Şu anki şifre<input type="password" name="eski" required autocomplete="current-password"></label><label>Yeni şifre (en az 10 karakter)<input type="password" name="sifre" required minlength="10" autocomplete="new-password"></label><button class="b">Değiştir</button></form>
<?php if ($yon): ?><div class="kut"><h2>Kullanıcılar</h2><?php foreach ($K as $k): ?><form class="kis" method="post"><?= $csrf ?><input type="hidden" name="is" value="kisi-sil"><input type="hidden" name="ad" value="<?= e($k['ad']) ?>"><span><b><?= e($k['ad']) ?></b><br><?= $k['rol'] === 'yonetici' ? 'Yönetici' : 'Kurum' ?></span><?php if ($k['ad'] !== $ben['ad']): ?><button class="sl" data-sor="Bu kullanıcı silinsin mi?">Sil</button><?php endif ?></form><?php endforeach ?></div>
<form class="kut" method="post"><?= $csrf ?><input type="hidden" name="is" value="kisi-ekle"><h2>Kullanıcı ekle</h2><label>Kullanıcı adı<input name="ad" required autocomplete="off" autocapitalize="none"></label><label>Şifre (en az 10 karakter)<input type="password" name="sifre" required minlength="10" autocomplete="new-password"></label><label>Yetki<select name="rol"><option value="kurum">Kurum: başvuruları ve site bilgilerini günceller</option><option value="yonetici">Yönetici: siler, kullanıcı ekler</option></select></label><button class="b">Ekle</button></form><?php endif ?></div>
<?php elseif ($icerik): $SK = icerik_sekmeler(); $b = in_array($_GET['b'] ?? '', $SK, true) ? $_GET['b'] : $SK[0]; $ts = $_SESSION['taslak'] ?? null; unset($_SESSION['taslak']); $v = icerik_degerler(); $h = []; if ($ts && $ts[2] === $b) { $v = array_merge($v, $ts[0]); $h = $ts[1]; } $son = oku('site.json'); ?>
<nav class="sek" aria-label="Site bilgileri"><?php foreach ($SK as $x): ?><a href="?s=icerik&amp;b=<?= e(rawurlencode($x)) ?>"<?= $x === $b ? ' aria-current="page"' : '' ?>><?= e($x) ?></a><?php endforeach ?></nav>
<div class="ust"><h1><?= e($b) ?></h1><a class="b i" href="../" target="_blank" rel="noopener">Siteyi aç</a></div>
<p class="acik">Kaydettiğinizde bilgiler sitenin her sayfasında yenilenir.<?php if ($son): ?> Son değişiklik: <?= e($son['kim']) ?>, <?= date('d.m.Y H:i', strtotime($son['zaman'])) ?><?php endif ?></p>
<form method="post" id="bf" novalidate><?= $csrf ?><input type="hidden" name="is" value="icerik"><input type="hidden" name="b" value="<?= e($b) ?>"><div class="hs"><?php foreach (ayar('icerik') as $g): if ($g['sekme'] !== $b) continue; ?><fieldset class="kut"><legend><?= e($g['ad']) ?></legend><?php if (isset($g['not'])): ?><p><?= e($g['not']) ?></p><?php endif ?>
<?php foreach ($g['alanlar'] as $k => $a): $x = $a['tur'] === 'telefon' && strlen($v[$k]) === 10 && ctype_digit($v[$k]) ? telyaz($v[$k]) : $v[$k]; $n = 'name="' . e($k) . '" id="i-' . e($k) . '"' . (isset($h[$k]) ? ' aria-invalid="true"' : '') . (isset($h[$k]) || isset($a['yardim']) ? ' aria-describedby="y-' . e($k) . '"' : ''); ?>
<div><?php if ($a['tur'] === 'acik'): ?><label class="anh"><input type="checkbox" value="1" <?= $n . ($x !== '' ? ' checked' : '') ?>><?= e($a['ad']) ?></label>
<?php elseif ($a['tur'] === 'coklu'): $sec = explode(', ', $x); ?><div class="cok" role="group" aria-label="<?= e($a['ad']) ?>"<?= isset($h[$k]) ? ' aria-invalid="true" tabindex="-1"' : '' ?>><b><?= e($a['ad']) ?></b><?php foreach ($a['secenek'] as $o): ?><label><input type="checkbox" name="<?= e($k) ?>[]" value="<?= e($o) ?>"<?= in_array($o, $sec, true) ? ' checked' : '' ?>><?= e($o) ?></label><?php endforeach ?></div>
<?php else: ?><label for="i-<?= e($k) ?>"><?= e($a['ad']) ?></label><?php if ($a['tur'] === 'secim'): ?><select <?= $n ?>><option value=""><?= e($a['bos'] ?? 'Seçin') ?></option><?php foreach ($a['secenek'] as $o => $y): ?><option value="<?= e($o) ?>"<?= (string) $o === $x ? ' selected' : '' ?>><?= e($y) ?></option><?php endforeach ?></select><?php elseif ($a['tur'] === 'uzun'): ?><textarea rows="3" maxlength="500" <?= $n ?>><?= e($x) ?></textarea><?php else: ?><input <?= ['telefon' => 'type="tel"', 'eposta' => 'type="email"', 'baglanti' => 'inputmode="url" autocapitalize="none"', 'tarih' => 'type="date"', 'sayi' => 'inputmode="numeric"'][$a['tur']] ?? '' ?> maxlength="<?= $a['en'] ?? 200 ?>" value="<?= e($x) ?>" <?= $n ?>><?php endif ?><?php endif ?>
<?php if (isset($h[$k])): ?><small class="ht" id="y-<?= e($k) ?>"><?= e($h[$k]) ?></small><?php elseif (isset($a['yardim'])): ?><small id="y-<?= e($k) ?>"><?= e($a['yardim']) ?></small><?php endif ?></div><?php endforeach ?></fieldset><?php endforeach ?></div>
<div class="kyd"><button class="b">Kaydet ve siteyi güncelle</button></div></form>
<?php else: $L = array_values(array_filter($T, fn($b) => $b['form'] === $form)); ?>
<nav class="sek"><?php foreach ($FR as $k => $x): $y = $yeni($k); ?><a href="?form=<?= e($k) ?>"<?= $k === $form ? ' aria-current="page"' : '' ?>><?= e($x['ad']) . ($y ? " ($y yeni)" : '') ?></a><?php endforeach ?></nav>
<div class="ust"><h1><?= count($L) ?> başvuru</h1><input id="ara" type="search" placeholder="Ad, okul, telefon" aria-label="Ara"><select id="sd" aria-label="Durum"><option value="">Bütün durumlar</option><?php foreach (DURUM as $k => $x): ?><option value="<?= $k ?>"><?= $x ?></option><?php endforeach ?></select><?php $dn = array_values(array_unique(array_filter(array_column($L, 'donem')))); if (count($dn) > 1 || ($dn && $dn[0] !== $F['donem'])): rsort($dn); ?><select id="dn" aria-label="Dönem"><option value="">Bütün yıllar</option><?php foreach ($dn as $x): ?><option<?= $x === $F['donem'] ? ' selected' : '' ?>><?= e($x) ?></option><?php endforeach ?></select><?php endif ?><a class="b i" href="?form=<?= e($form) ?>&amp;excel=1">Excel’e aktar</a></div>
<?php if ($S = sayim($form, $T)): ?><div class="dol"><?php foreach ($S as $k => $x): $en = $F['kontenjan']['sayi']; ?><div><?= e($k) ?><b><?= $x ?> / <?= $en ?></b><progress max="<?= $en ?>" value="<?= $x ?>"></progress></div><?php endforeach ?></div><?php endif ?>
<?php if (!$L): ?><div class="bos">Henüz başvuru yok. Yeni başvurular burada görünecek.</div><?php endif ?>
<ul class="kay"><?php foreach ($L as $b): $v = $b['v']; $tel = $v['telefon'] ?? ''; ?><li data-d="<?= e($b['durum']) ?>" data-n="<?= e($b['donem']) ?>"><div><h2><?= e($v['ogrenci'] ?? '') ?></h2><small><?= e(implode(', ', array_filter([$v['sinif'] ?? '', $v['okul'] ?? '']))) ?></small><time><?= date('d.m.Y H:i', strtotime($b['zaman'])) ?></time><?php if ($b['tekrar']): ?><span class="y">Aynı öğrenci yeniden başvurdu</span><?php endif ?></div>
<div><?php foreach ($F['alanlar'] as $k => $a) if (!in_array($k, ['ogrenci', 'veli', 'telefon', 'sinif', 'okul'], true) && isset($v[$k])): ?><small><?= e($a['ad']) ?></small><b><?= nl2br(e($v[$k])) ?></b><?php endif ?></div>
<div><b><?= e($v['veli'] ?? 'Veli adı yazılmamış') ?></b><small><?= e(telyaz($tel)) ?></small><div class="tl"><a class="b" href="tel:+90<?= e($tel) ?>">Ara</a><?php if (($tel[0] ?? '') === '5'): ?><a class="b i" href="https://wa.me/90<?= e($tel) ?>" target="_blank" rel="noopener noreferrer">WhatsApp</a><?php endif ?></div></div>
<div><form class="d" data-k><?= $csrf ?><input type="hidden" name="is" value="kayit"><input type="hidden" name="js" value="1"><input type="hidden" name="id" value="<?= e($b['id']) ?>"><select name="durum" aria-label="Durum"><?php foreach (DURUM as $k => $x): ?><option value="<?= $k ?>"<?= $k === $b['durum'] ? ' selected' : '' ?>><?= $x ?></option><?php endforeach ?></select><textarea name="not" placeholder="Not yazın" aria-label="Not"><?= e($b['not']) ?></textarea></form>
<?php if ($yon): ?><form method="post"><?= $csrf ?><input type="hidden" name="is" value="sil"><input type="hidden" name="form" value="<?= e($form) ?>"><input type="hidden" name="id" value="<?= e($b['id']) ?>"><button class="sl" data-sor="Bu başvuru kalıcı olarak silinsin mi?">Sil</button></form><?php endif ?></div></li><?php endforeach ?></ul>
<div class="bos" id="yok" hidden>Aramanıza uyan başvuru yok.</div>
<?php endif ?></main><div id="bil" role="status" hidden></div>
<script nonce="<?= $nonce ?>">
const Q=s=>[...document.querySelectorAll(s)],bil=document.getElementById('bil');let bz;
const de=m=>{bil.textContent=m;bil.hidden=false;clearTimeout(bz);bz=setTimeout(()=>bil.hidden=true,2500)};
Q('[data-sor]').forEach(b=>b.onclick=e=>{if(!confirm(b.dataset.sor))e.preventDefault()});
Q('[data-k]').forEach(f=>{f.onsubmit=e=>e.preventDefault();f.onchange=async()=>{try{const r=await fetch(location.pathname,{method:'POST',body:new FormData(f)});if(!r.ok)throw 0;f.closest('li').dataset.d=f.durum.value;de('Kaydedildi')}catch{de('Kaydedilemedi, sayfayı yenileyip yeniden deneyin')}}});
const bf=document.getElementById('bf');if(bf){let dg=false;bf.oninput=()=>dg=true;bf.onsubmit=()=>{dg=false;bf.querySelector('.kyd .b').textContent='Kaydediliyor…'};addEventListener('beforeunload',e=>{if(dg)e.preventDefault()});bf.querySelector('[aria-invalid]')?.focus()}
const ara=document.getElementById('ara'),sd=document.getElementById('sd'),dn=document.getElementById('dn');if(ara){const L=Q('.kay li').map(x=>[x,[...x.children].slice(0,3).map(y=>y.textContent).join(' ').toLocaleLowerCase('tr')]);const s=()=>{const k=ara.value.trim().toLocaleLowerCase('tr'),r=k.replace(/\D/g,'').replace(/^0/,'');let n=0;L.forEach(([x,t])=>{const v=(!k||t.includes(k)||r.length>3&&t.replace(/\D/g,'').includes(r))&&(!sd.value||x.dataset.d===sd.value)&&(!dn?.value||x.dataset.n===dn.value);x.hidden=!v;n+=v});document.getElementById('yok').hidden=n>0||!L.length};ara.oninput=sd.onchange=s;if(dn){dn.onchange=s;s()}}
</script></body></html>
