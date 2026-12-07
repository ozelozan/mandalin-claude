#!/usr/bin/env python3
"""Mac mini'deki "iPad" sanal ekranını yerel ağda iPad'e yayınlar.

ffmpeg sanal ekranı yakalar ve MJPEG olarak bu betiğe aktarır; betik son kareyi
bellekte tutar. iPad Safari'de http://<mac-ip>:8765/ açılır, sayfa kareleri
sırayla çeker (eski iOS 10 Safari'ye uygun, ES5).

Ortam değişkenleri:
  EKRAN_ADI   ffmpeg avfoundation aygıt adı (varsayılan: iPad ekranını kendisi bulur)
  FPS         saniyedeki kare (varsayılan 12)
  KALITE      JPEG kalitesi, 2 (iyi) - 31 (kötü) (varsayılan 6)
  GENISLIK    yayın genişliği piksel (varsayılan 2048, iPad Retina)
  PORT        (varsayılan 8765)
"""
import os
import re
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FFMPEG = os.environ.get("FFMPEG", os.path.expanduser("~/tools/bin/ffmpeg"))
FPS = os.environ.get("FPS", "12")
KALITE = os.environ.get("KALITE", "6")
GENISLIK = os.environ.get("GENISLIK", "2048")
PORT = int(os.environ.get("PORT", "8765"))

son_kare = b""
kare_no = 0
kilit = threading.Condition()


def ekran_bul():
    """BetterDisplay 'iPad' sanal ekranının avfoundation adını bulur.

    Ana ekran hep 'Capture screen 0'dır; ikinci ekran 'Capture screen 1'.
    """
    if os.environ.get("EKRAN_ADI"):
        return os.environ["EKRAN_ADI"]
    cikti = subprocess.run(
        [FFMPEG, "-hide_banner", "-f", "avfoundation", "-list_devices", "true", "-i", ""],
        capture_output=True, text=True).stderr
    ekranlar = re.findall(r"\] \[\d+\] (Capture screen \d+)", cikti)
    return ekranlar[1] if len(ekranlar) > 1 else None


def yakala():
    global son_kare, kare_no
    while True:
        ekran = ekran_bul()
        if not ekran:
            print("iPad sanal ekranı bulunamadı, 5 sn sonra tekrar", flush=True)
            time.sleep(5)
            continue
        komut = [FFMPEG, "-hide_banner", "-loglevel", "error",
                 "-f", "avfoundation", "-pixel_format", "nv12", "-capture_cursor", "1", "-framerate", FPS,
                 "-i", ekran, "-vf", "scale=%s:-2" % GENISLIK,
                 "-r", FPS, "-q:v", KALITE, "-f", "mjpeg", "-"]
        print("Yakalama başladı:", ekran, flush=True)
        p = subprocess.Popen(komut, stdout=subprocess.PIPE)
        tampon = b""
        while True:
            parca = p.stdout.read(65536)
            if not parca:
                break
            tampon += parca
            while True:
                bas = tampon.find(b"\xff\xd8")
                son = tampon.find(b"\xff\xd9", bas + 2)
                if bas < 0 or son < 0:
                    break
                kare = tampon[bas:son + 2]
                tampon = tampon[son + 2:]
                with kilit:
                    son_kare = kare
                    kare_no += 1
                    kilit.notify_all()
        p.wait()
        print("ffmpeg durdu, yeniden başlatılıyor", flush=True)
        time.sleep(2)


SAYFA = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<title>Mac Ekranı</title>
<style>
html,body{margin:0;padding:0;background:#000;height:100%;overflow:hidden}
img{position:absolute;top:0;left:0;width:100%;height:100%;object-fit:contain}
#durum{position:absolute;right:8px;bottom:6px;color:#666;font:11px -apple-system,sans-serif}
</style></head>
<body><img id="a"><img id="b" style="visibility:hidden"><div id="durum"></div>
<script>
var a=document.getElementById('a'),b=document.getElementById('b'),d=document.getElementById('durum');
var son=0,hata=0;
function cek(){
  var yeni=b; yeni.onload=function(){
    yeni.style.visibility='visible'; a.style.visibility='hidden';
    var t=a; a=yeni; b=t; hata=0; d.innerHTML=''; setTimeout(cek,0);
  };
  yeni.onerror=function(){hata++; d.innerHTML='bağlantı bekleniyor…'; setTimeout(cek,1000);};
  yeni.src='/kare.jpg?n='+(son++);
}
cek();
</script></body></html>"""


class Isleyici(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith("/kare.jpg"):
            with kilit:
                n0 = kare_no  # yeni kare gelene kadar bekle
                kilit.wait_for(lambda: kare_no > n0, timeout=2)
                kare = son_kare
            if not kare:
                self.send_error(503)
                return
            self.send_response(200)
            self.send_header("Content-Type", "image/jpeg")
            self.send_header("Content-Length", str(len(kare)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(kare)
        elif self.path == "/durum":
            veri = ("kare_no=%d\n" % kare_no).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(veri)))
            self.end_headers()
            self.wfile.write(veri)
        elif self.path in ("/", "/index.html"):
            veri = SAYFA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(veri)))
            self.end_headers()
            self.wfile.write(veri)
        else:
            self.send_error(404)


if __name__ == "__main__":
    threading.Thread(target=yakala, daemon=True).start()
    print("Yayın: http://<mac-ip>:%d/" % PORT, flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Isleyici).serve_forever()
