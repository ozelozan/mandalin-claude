# Kelime zamanlari: python kelime.py ses.wav cikis.json  (faster_whisper small, tr)
import sys, json
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
seg,_=m.transcribe(sys.argv[1],language='tr',word_timestamps=True,vad_filter=False)
W=[{'w':w.word.strip(),'s':round(w.start,3),'e':round(w.end,3)} for s in seg for w in s.words]
json.dump(W,open(sys.argv[2],'w'),ensure_ascii=False,indent=0); print(' '.join(f"{x['w']}@{x['s']}" for x in W))
