# Same cue timing as tts_history.py, but narrated with Kokoro "am_liam" (the Math About You voice).
import sys, json, re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
VOICE="am_liam"; SPEED=float(__import__("os").environ.get("KSPEED","1.0"))
EP=sys.argv[1]; sys.path.insert(0,EP)
from script import L
import script as _sc; PAUSE=getattr(_sc,'PAUSE',{})
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
cues={}; t=0.3; prev=None; parts=[]; sr=24000
for cid,s in L:
    if "{" in s: raise SystemExit("IPA names not supported in tts_kokoro.py: "+cid)
    a,sr=k.create(s,voice=VOICE,speed=SPEED,lang="en-us")
    idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-200):idx[-1]+400]
    sf.write(f"{EP}/{cid}.wav",a,sr)
    if prev and prev[0]!=cid[0]: t+=0.6
    elif prev: t+=0.4
    t+=PAUSE.get(cid,0)
    cues[cid]=[round(t,3),round(t+len(a)/sr,3)]; parts.append((t,a)); t+=len(a)/sr; prev=cid
total=t+1.4; v=np.zeros(int(total*sr))
for st,a in parts: j=int(st*sr); v[j:j+len(a)]+=a
sf.write(EP+"/voice.wav",v,sr)
json.dump({"cues":cues,"dur":round(total,2)},open(EP+"/cues.json","w"))
print(round(total,1)); [print(c,x) for c,x in cues.items()]
