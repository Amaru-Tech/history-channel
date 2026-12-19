import numpy as np, soundfile as sf
import sys
SR=48000; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 20.0; BPM=100; beat=60/BPM; N=int(DUR*SR)
out=np.zeros((N,2))
def midi(m): return 440*2**((m-69)/12)
def add(sig,t,pan=0.0,g=1.0):
    j=int(t*SR); n=min(len(sig),N-j)
    if n<=0: return
    l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    out[j:j+n,0]+=sig[:n]*l*g; out[j:j+n,1]+=sig[:n]*r*g
def marimba(f,d=0.6):
    x=np.arange(int(d*SR))/SR
    s=np.sin(2*np.pi*f*x)*np.exp(-x*7)+0.35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*28)+0.1*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*60)
    a=np.minimum(1,x/0.003); return s*a
def bass(f,d):
    x=np.arange(int(d*SR))/SR
    s=np.sin(2*np.pi*f*x)+0.25*np.sin(2*np.pi*2*f*x)
    env=np.minimum(1,x/0.02)*np.exp(-x*1.2)*np.minimum(1,(d-x)/0.08)
    return s*env
def pluck(f,d=0.35):
    x=np.arange(int(d*SR))/SR
    s=np.sign(np.sin(2*np.pi*f*x))*0.3+np.sin(2*np.pi*f*x)
    return s*np.exp(-x*14)*np.minimum(1,x/0.002)
def shaker(d=0.06):
    n=int(d*SR); s=np.random.randn(n); s=np.diff(np.concatenate([[0],s]))  # high-pass-ish
    return s*np.exp(-np.arange(n)/SR*60)*0.25
np.random.seed(1)
# C - Am - F - G, one bar (4 beats) each
prog=[(48,[60,64,67,72]),(45,[57,60,64,69]),(41,[53,57,60,65]),(43,[55,59,62,67])]
bar=4*beat
pattern=[0,2,1,3,2,1,3,2]           # arpeggio order over 8 eighths
mel=[[None,None,None,None,76,None,74,None],[None,None,72,None,None,None,None,None],
     [None,None,None,None,72,None,74,None],[None,None,71,None,None,None,74,None]]
nb=int(DUR/bar)+1
for b in range(nb):
    t0=b*bar; root,ch=prog[b%4]
    add(bass(midi(root),bar*0.95),t0,0,0.5)
    add(bass(midi(root),beat*0.9),t0+2.5*beat,0,0.25)
    for e in range(8):
        n=ch[pattern[e]]
        add(marimba(midi(n)),t0+e*beat/2,-0.3+0.15*(e%3),0.22 if e%2==0 else 0.16)
        add(shaker(),t0+e*beat/2+ (0.02 if e%2 else 0),0.4,0.5 if e%2 else 0.25)
    if b>=2:   # melody enters after 2 bars
        for e,m in enumerate(mel[b%4]):
            if m: add(pluck(midi(m)),t0+e*beat/2,0.25,0.12)
# simple room: short delays
for dl,g in ((0.083,0.25),(0.161,0.15),(0.29,0.08)):
    d=int(dl*SR); out[d:]+=out[:-d]*g
t=np.arange(N)/SR
out*=np.minimum(1,t/1.0)[:,None]
out/=np.abs(out).max()/0.8
sf.write(sys.argv[2] if len(sys.argv)>2 else "out/music_minimal.wav",out,SR)
print("ok")
