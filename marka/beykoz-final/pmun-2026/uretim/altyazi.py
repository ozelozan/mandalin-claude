# Whisper kelime zamanlarını (klip içi) son zaman çizelgesine taşır; metin elle düzeltilmiş halidir.
import json, os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=2.8   # taban videonun kompozisyondaki başlangıcı
wh=json.load(open(P+"/uretim/whisper-ham.json")); zm=json.load(open(P+"/uretim/zaman.json"))
# whisper dosya no (saat sırası) -> kurgu sırası
saat=["11.13.02","11.13.05","11.13.07","11.13.09","11.13.11","11.13.15","11.13.17","11.13.20","11.13.22","11.13.25","11.13.27"]
METIN={ "01":"PMUN means Primary Model United Nations.",
 "02":"We want to make the world a better place.",
 "03":"In PMUN, we act like diplomats from different countries.",
 "04":"We will talk about important problems in the world.",
 "05":"We will listen carefully to each other.",
 "06":"We will share our ideas collectively.",
 "07":"Working together helps us solve problems.",
 "08":"We will represent our countries with pride.",
 "09":"We are excited and we are ready.",
 "10":"We are the delegates of PMUN.",
 "11":"See you at PMUN. Let's change the world together."}
liste=[l.split() for l in open(P+"/uretim/parca/liste.txt")]
out=[]
for (n,t,a,b),k in zip(liste,zm["konusma"]):
    a=float(a); b=float(b); hw=wh[f"{saat.index(t)+1:02d}"]["words"]
    hw=[w for w in hw if w["e"]>=a+0.05 or (a==0)]
    if n=="10": hw=[w for w in hw if w["s"]>=1.4]   # "Hand off!" kısmı kesildi
    words=METIN[n].split()
    assert len(words)==len(hw),(n,len(words),len(hw),[w["w"] for w in hw])
    ws=[]
    for i,(tx,w) in enumerate(zip(words,hw)):
        s=max(w["s"],a+0.22) if i==0 else max(w["s"],ws[-1]["_s"]+0.15)
        e=min(w["e"],b-0.05)
        ws.append({"w":tx,"_s":s,"s":round(G+k["s"]+s-a,3),"e":round(G+k["s"]+max(e,s+0.1)-a,3)})
    for w in ws: w.pop("_s")
    out.append({"n":n,"s":round(G+k["s"],3),"e":round(G+k["e"],3),"w":ws})
json.dump(out,open(P+"/uretim/altyazi.json","w"),ensure_ascii=False,indent=1)
for o in out: print(o["n"],o["s"],o["e"]," ".join(f'{w["w"]}@{w["s"]}' for w in o["w"]))
