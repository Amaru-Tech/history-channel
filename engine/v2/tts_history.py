import re, subprocess, wave, json, os, sys
VOICE="/home/claude/voice_en/en-us-ryan-high.onnx"; LS=0.92; NAME_PAUSE=0.3
_IPA_OLD={"Taíno":"tɑːˈiːnoʊ","hurakán":"huːɹɑːkˈɑːn","kanoa":"kɑːnˈoʊɑː","hamaka":"hɑːmˈɑːkɑː","barbakoa":"bɑːɹbɑːkˈoʊɑː","huracán":"uːɹɑːkˈɑːn","kasabi":"kɑːsˈɑːbiː"}
sys.path.insert(0,sys.argv[1]); from script import L, IPA
import script as _sc; PAUSE=getattr(_sc,'PAUSE',{})  # optional extra silence (s) before a cue
EP=sys.argv[1]
def piper(t,p):
    t=re.sub(r"\{([^}]+)\}",lambda m:f"[[ {IPA[m.group(1)]} ]]",t)
    subprocess.run(["python3","-m","piper","-m",VOICE,"-f",p,"--length_scale",str(LS),"--sentence_silence","0.2"],input=t.encode(),check=True,capture_output=True)
def tts(text,path):
    segs=[x.strip() for x in re.split(r"((?:\{[^}]+\}\s*)+[,.!?:]?)",text)]
    parts=[]
    for x in segs:
        if not x: continue
        if parts and not re.search(r"\}[,.!?:]?$",parts[-1]): parts[-1]+=" "+x
        else: parts.append(x)
    pcm=b"";prm=None
    for k,x in enumerate(parts):
        named=re.search(r"\}[,.!?:]?$",x) and k<len(parts)-1
        if named and x.endswith("}"): x+=","
        piper(x,path+f".s{k}.wav"); w=wave.open(path+f".s{k}.wav"); prm=w.getparams(); pcm+=w.readframes(w.getnframes()); w.close(); os.remove(path+f".s{k}.wav")
        if named: pcm+=b"\x00"*(int(prm.framerate*NAME_PAUSE)*prm.sampwidth)
    w=wave.open(path,"wb"); w.setparams(prm); w.writeframes(pcm); w.close()
import numpy as np, soundfile as sf
cues={}; t=0.3; prev=None; parts=[]
for cid,s in L:
    tts(s,f"{EP}/{cid}.wav"); a,sr=sf.read(f"{EP}/{cid}.wav")
    idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-200):idx[-1]+400]
    if prev and prev[0]!=cid[0]: t+=0.6
    elif prev: t+=0.4
    t+=PAUSE.get(cid,0)
    cues[cid]=[round(t,3),round(t+len(a)/sr,3)]; parts.append((t,a)); t+=len(a)/sr; prev=cid
total=t+1.4; v=np.zeros(int(total*sr))
for st,a in parts: j=int(st*sr); v[j:j+len(a)]+=a
sf.write(EP+"/voice.wav",v,sr)
json.dump({"cues":cues,"dur":round(total,2)},open(EP+"/cues.json","w"))
print(round(total,1)); [print(k,c) for k,c in cues.items()]
