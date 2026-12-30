# Same cue timing as tts_history.py, but narrated with Kokoro "am_liam" (the Math About You voice).
import sys, json, re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
VOICE="am_liam"; SPEED=float(__import__("os").environ.get("KSPEED","1.0"))
EP=sys.argv[1]; sys.path.insert(0,EP)
from script import L
import script as _sc; PAUSE=getattr(_sc,'PAUSE',{}); PIPE=getattr(_sc,'PIPE',{})  # PIPE: per-cue length of the '|' pause
PH=getattr(_sc,'PH',{})  # PH: name -> phonemes. Write [name] in a spoken line to say it with these phonemes (Spanish/Native names)
# MARKS_ONLY (ep06, Jorge 30 Dec 2026: separate takes broke the flow): each line is ONE take with natural commas;
# '|' only marks a timing point (found at the nearest pause in the audio), it adds no silence.
MARKS_ONLY=getattr(_sc,'MARKS_ONLY',False)
SPD=getattr(_sc,'SPD',{})  # per-cue speed (e.g. a slightly slower list)
k=Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx","/home/claude/kokoro/voices-v1.0.bin")
def speak(part,sp=SPEED):
    if "[" in part:  # phonemize the English around each [name] and splice in the name's phonemes, keeping word spaces
        bits=[]
        for x in re.split(r"(\[[^\]]+\])",part):
            if x.startswith("["): bits.append(PH[x[1:-1]])
            elif x.strip():
                p=k.tokenizer.phonemize(x.strip(),"en-us")
                bits.append(p)
        ph=" ".join(bits); ph=re.sub(r"\s+([,.!?;:])",r"\1",ph)
        b,sr=k.create(ph,voice=VOICE,speed=sp,lang="en-us",is_phonemes=True)
    else: b,sr=k.create(part,voice=VOICE,speed=sp,lang="en-us")
    idx=np.where(np.abs(b)>0.01)[0]; return b[max(0,idx[0]-200):idx[-1]+400],sr
def onsets(a,sr):
    """Speech onsets after pauses of 60 ms or more (in seconds from the start of the take)."""
    f=int(0.02*sr); e=np.array([np.sqrt(np.mean(a[i:i+f]**2)) for i in range(0,len(a)-f,f)])
    q=e<0.012; out=[]; run=0
    for i,s in enumerate(q):
        if s: run+=1
        else:
            if run>=3 and i>0: out.append(i*f/sr)
            run=0
    return out
cues={}; marks={}; PIPE_PAUSE=0.4; t=0.3; prev=None; parts=[]; sr=24000
for cid,s in L:
    if "{" in s: raise SystemExit("IPA names not supported in tts_kokoro.py: "+cid)
    chunks=[]; offs=[]
    if MARKS_ONLY:
        ps=s.split("|"); a,sr=speak("".join(ps).replace("  "," "),SPD.get(cid,SPEED))
        clean=lambda x: re.sub(r"\[|\]","",x)
        tot=len(clean("".join(ps))); acc=0; on=onsets(a,sr); dur=len(a)/sr
        for p in ps[:-1]:
            acc+=len(clean(p)); est=dur*acc/tot
            near=[o for o in on if abs(o-est)<0.6]
            offs.append(min(near,key=lambda o:abs(o-est)) if near else est)
        offs=[0.0]+offs
    else:
        # "|" splits a line into parts with a short pause (PIPE_PAUSE) between them; part starts go to cues.json "marks"
        for part in [x.strip() for x in s.split("|")]:
            b,sr=speak(part,SPD.get(cid,SPEED))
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
print(round(total,1)); [print(c,x,marks.get(c,"")) for c,x in cues.items()]
