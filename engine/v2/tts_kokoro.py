# Same cue timing as tts_history.py, but narrated with Kokoro "am_liam" (the Math About You voice).
import sys, json, re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
VOICE="am_liam"; SPEED=float(__import__("os").environ.get("KSPEED","1.0"))
EP=sys.argv[1]; sys.path.insert(0,EP)
from script import L
import script as _sc; PAUSE=getattr(_sc,'PAUSE',{}); PIPE=getattr(_sc,'PIPE',{})  # PIPE: per-cue length of the '|' pause
PH=getattr(_sc,'PH',{})  # PH: name -> phonemes. Write [name] in a spoken line to say it with these phonemes (Spanish/Native names)
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
cues={}; marks={}; PIPE_PAUSE=0.4; t=0.3; prev=None; parts=[]; sr=24000
for cid,s in L:
    if "{" in s: raise SystemExit("IPA names not supported in tts_kokoro.py: "+cid)
    # "|" splits a line into parts with a short pause (PIPE_PAUSE) between them; part starts go to cues.json "marks"
    chunks=[]; offs=[]
    for part in [x.strip() for x in s.split("|")]:
        if "[" in part:  # phonemize the English around each [name] and splice in the name's phonemes
            ph="".join(PH[x[1:-1]] if x.startswith("[") else k.tokenizer.phonemize(x,"en-us") if x.strip() else x
                       for x in re.split(r"(\[[^\]]+\])",part))
            b,sr=k.create(ph,voice=VOICE,speed=SPEED,lang="en-us",is_phonemes=True)
        else: b,sr=k.create(part,voice=VOICE,speed=SPEED,lang="en-us")
        idx=np.where(np.abs(b)>0.01)[0]; b=b[max(0,idx[0]-200):idx[-1]+400]
        if chunks: chunks.append(np.zeros(int(PIPE.get(cid,PIPE_PAUSE)*sr)))
        offs.append(sum(len(c) for c in chunks)/sr); chunks.append(b)
    a=np.concatenate(chunks)
    sf.write(f"{EP}/{cid}.wav",a,sr)
    if prev and prev[0]!=cid[0]: t+=0.6
    elif prev: t+=0.4
    t+=PAUSE.get(cid,0)
    if len(offs)>1: marks[cid]=[round(t+o,3) for o in offs[1:]]
    cues[cid]=[round(t,3),round(t+len(a)/sr,3)]; parts.append((t,a)); t+=len(a)/sr; prev=cid
total=t+1.4; v=np.zeros(int(total*sr))
for st,a in parts: j=int(st*sr); v[j:j+len(a)]+=a
sf.write(EP+"/voice.wav",v,sr)
json.dump({"cues":cues,"marks":marks,"dur":round(total,2)},open(EP+"/cues.json","w"))
print(round(total,1)); [print(c,x) for c,x in cues.items()]
