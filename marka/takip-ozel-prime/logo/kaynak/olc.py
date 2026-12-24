"""SVG'yi orijinalle ust uste olcer: python kaynak/olc.py <klasor>"""
import sys,os,subprocess,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import uret as u
T=sys.argv[1]; K=u.K
CH=os.path.expanduser('~/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium')
def ciz(ad,w2,w3):
    u.C=T; u.svg(ad+'.svg',(0,0,1024,1024),(u.LAC,u.lacivert+u.baslik+u.yazi3(w3)),(u.ALT,u.altin+u.yazi2(w2)+u.cizgi+u.yild),'#F8F7F3')
    open(f'{T}/{ad}.html','w').write(f'<body style="margin:0"><img src="{ad}.svg" width=1024 height=1024 style="display:block">')
    subprocess.run([CH,'--headless=old','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=3','--window-size=1024,1024',f'--screenshot={T}/{ad}.png',f'file://{T}/{ad}.html'],capture_output=True)
    return cv2.imread(f'{T}/{ad}.png')
o=cv2.imread(K+'/orijinal.jpg'); bg=np.array([243,247,248.])
al=lambda a:np.clip(np.linalg.norm(a-bg,axis=2)/235,0,1)
for w in('SemiBold',):
    r3=ciz('t_'+w,w,w); r=cv2.resize(r3,(1024,1024),interpolation=cv2.INTER_AREA)
    d=np.abs(o.astype(float)-r).mean(2)
    print(w,'amblem',d[150:665,255:770].mean().round(3),'baslik',d[665:765,185:840].mean().round(3),'satir2',d[775:828,185:840].mean().round(3),'satir3',d[832:865,320:705].mean().round(3))
    if w=='SemiBold':
        S=cv2.resize(o,(3072,3072),interpolation=cv2.INTER_CUBIC)
        ga=lambda a:255-(np.clip(np.linalg.norm(a-bg,axis=2)/200,0,1)*255).astype(np.uint8)
        A,Bb=ga(S),ga(r3); m=np.dstack([Bb,cv2.min(A,Bb),A])  # kirmizi: yalniz SVG, mavi: yalniz orijinal
        cv2.imwrite(T+'/f1.png',m[450:1995,765:2310]); cv2.imwrite(T+'/f2.png',m[1965:2610,540:2535])
        cv2.imwrite(T+'/tam.png',r)
