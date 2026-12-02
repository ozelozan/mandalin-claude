# Parçaları xfade geçişleriyle birleştirir; konuşma sesi üst üste binmeden arka arkaya dizilir.
import subprocess, json, os, sys
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=P+"/uretim/parca"; A=P+"/uretim/hf/assets"
FF=os.path.expanduser("~/tools/bin/ffmpeg"); FPS=30; D=0.4
L=[]
for line in open(O+"/liste.txt"):
    n,t,a,b=line.split(); L.append((n,round((float(b)-float(a))*FPS)))   # kare sayısı
GECIS=["smoothleft","zoomin","smoothup","circleopen","smoothright","zoomin","smoothleft","smoothup","circleopen","zoomin"]
# video
inp=[]; fc=[]
for i,(n,k) in enumerate(L):
    inp+=["-i",f"{O}/v{n}.mp4"]
    fc.append(f"[{i}:v]trim=end_frame={k+12},setpts=PTS-STARTPTS[s{i}]")
cur="s0"; outlen=(L[0][1]+12)/FPS; times=[]
for i in range(1,len(L)):
    off=outlen-D; times.append(round(off,3))
    fc.append(f"[{cur}][s{i}]xfade=transition={GECIS[i-1]}:duration={D}:offset={off:.4f}[x{i}]"); cur=f"x{i}"
    outlen=off+(L[i][1]+12)/FPS
fc.append(f"[{cur}]format=yuv420p[vout]")
subprocess.run([FF,"-nostdin","-v","error","-y",*inp,"-filter_complex",";".join(fc),"-map","[vout]","-r","30","-c:v","libx264","-crf","15","-preset","medium",A+"/taban.mp4"],check=True)
# ses: her parça tam kare uzunluğuna getirilir, başta 0,2 sn boşluk
ai=[]; afc=[]
for i,(n,k) in enumerate(L):
    ai+=["-i",f"{O}/a{n}.wav"]; afc.append(f"[{i}:a]apad,atrim=end={k/FPS:.5f}[a{i}]")
afc.append("".join(f"[a{i}]" for i in range(len(L)))+f"concat=n={len(L)}:v=0:a=1,adelay=200:all=1[aout]")
subprocess.run([FF,"-nostdin","-v","error","-y",*ai,"-filter_complex",";".join(afc),"-map","[aout]","-ar","48000","-ac","2",A+"/konusma.wav"],check=True)
# zaman çizelgesi (taban içinde): her konuşmacının ses başlangıcı ve bitişi
t=0.2; tl=[]
for n,k in L: tl.append({"n":n,"s":round(t,3),"e":round(t+k/FPS,3)}); t+=k/FPS
json.dump({"gecis":times,"konusma":tl,"taban_sure":round(outlen,3)},open(P+"/uretim/zaman.json","w"),indent=1)
print(json.dumps({"gecis":times,"taban_sure":round(outlen,3)})); print(tl)
