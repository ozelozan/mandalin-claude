"""Okuma kliplerini faster-whisper (medium) ile kelime zamanlı yazıya döker -> transkript.json"""
import json, os, sys, glob
from faster_whisper import WhisperModel
RAW = "/Volumes/Mini_MAN/mandalin-claude/marka/cengelkoy-final/Şiir Dinletisi - Çengelköy Final 2026"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "transkript.json")
files = sys.argv[1:] or sorted(os.path.basename(p) for p in glob.glob(RAW + "/20261217_14*.mp4"))
m = WhisperModel("medium", device="cpu", compute_type="int8")
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for f in files:
    if f in res: continue
    segs, _ = m.transcribe(os.path.join(RAW, f), language="tr", word_timestamps=True, vad_filter=False, beam_size=5)
    res[f] = [{"s": round(s.start, 2), "e": round(s.end, 2), "t": s.text.strip(),
               "w": [[round(w.start, 2), round(w.end, 2), w.word] for w in s.words]} for s in segs]
    print("==", f); [print(f"  {x['s']:6.2f}-{x['e']:6.2f} {x['t']}") for x in res[f]]
    json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=0)
