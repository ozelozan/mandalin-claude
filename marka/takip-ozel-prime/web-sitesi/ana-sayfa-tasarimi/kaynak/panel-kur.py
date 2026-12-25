# Ortak paneli siteye yerleştirir. panel(HEDEF, VERI): HEDEF/yonetim/ = çekirdek + Takip Prime ayarı. Sınav bilgisi sinav.json'dan.
import hashlib,json,pathlib,shutil
from yertutucu import G
k=pathlib.Path(__file__).resolve().parent; C=k.parents[3]/'mandalin-ajans/yonetim-paneli/cekirdek'; n=json.loads((k/'sinav.json').read_text())
A=lambda ad,tur='metin',z=True,**x:dict(ad=ad,tur=tur,zorunlu=z,**x)
def panel(hedef,veri):
    kisi=dict(ogrenci=A('Öğrenci adı soyadı','ad'),veli=A('Veli adı soyadı','ad'),telefon=A('Veli telefonu','telefon'))
    ayar=dict(ad='Takip Prime',icerik=G,renk=['#152E4C','#F3C94F'],veri=veri,kvkk='taslak 2026-12-25',formlar={
     'bursluluk':dict(ad='Bursluluk',donem=str(n['yil']),bitis=n['baslangic'],kontenjan=dict(alan='seans',sayi=n['kontenjan']),alanlar=dict(seans=A('Sınav günü ve seansı','secim',secenek=[f'{g} {a}, {x}' for g,a in n['gunler'] for x in n['seanslar']]),**kisi,sinif=A('Sınıf','secim',secenek=n['siniflar']),okul=A('Okulu'))),
     'on-kayit':dict(ad='Ön kayıt',donem='',alanlar=dict(kisi,veli=A('Veli adı soyadı','ad',False),sinif=A('Sınıf','secim',secenek=['9. sınıf','10. sınıf','11. sınıf','12. sınıf','Mezun']),hizmet=A('İlgilendiği hizmet','secim',secenek=['Kararsızım','Koçluk','Özel ders','8 kişilik sınıf']),mesaj=A('Eklemek istedikleri','uzun',False)))})
    Y=pathlib.Path(hedef)/'yonetim'; shutil.copytree(C,Y,dirs_exist_ok=True)
    j=json.dumps(ayar,ensure_ascii=False,indent=1); assert '\nAYAR' not in j
    (Y/'ayar.php').write_text("<?php\n// panel-kur.py üretir, elle düzenlenmez.\nreturn json_decode(<<<'AYAR'\n"+j+"\nAYAR, true, 512, JSON_THROW_ON_ERROR);\n")
    B=Y/'sablon'; (B/'.htaccess').write_text('Require all denied\n'); (B/'surum.txt').write_text(hashlib.sha1(b''.join(f.read_bytes() for f in sorted(B.glob('*.html')))).hexdigest()[:12])
