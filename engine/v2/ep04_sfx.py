import json, numpy as np, soundfile as sf
D=json.load(open("cues.json")); C=D["cues"]; S=lambda k:C[k][0]; E=lambda k:C[k][1]
v,sr=sf.read("voice.wav"); out=np.zeros(len(v))
def pop(f=900,d=0.08):
    x=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*f*x*(1+2*np.exp(-x*60)))*np.exp(-x*45)*0.18
def ding(f=1318.5,d=0.9):
    x=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*f*x)+0.4*np.sin(2*np.pi*2*f*x))*np.exp(-x*5)*0.12
def thud(d=0.5):
    x=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*70*x)+0.3*np.random.randn(len(x))*np.exp(-x*30))*np.exp(-x*9)*0.35
def add(sig,t):
    j=int(t*sr); n=min(len(sig),len(out)-j); out[j:j+n]+=sig[:n]
np.random.seed(4)
for i,dt in enumerate((0.0,1.0,2.6)):
    add(pop(900+100*i), S("h2")+dt*0.75); add(pop(500,0.06), S("h2")+dt*0.75+0.35)
for i in range(3): add(pop(800+80*i,0.06), S("s1")+0.5+0.3*i)
for i in range(3): add(pop(700+80*i,0.06), S("s1")+1.1+0.3*i)
add(ding(), S("t1")+0.1); add(pop(), S("t1")+1.3)
add(ding(1567.98,0.6), S("t2")+0.1); add(pop(800), S("t2")+1.0)
for i in range(3): add(pop(900+60*i,0.05), S("t2")+1.35+0.15*i)
add(ding(1318.5,0.6), S("t2")+2.5)
add(pop(), S("p1")+1.1); add(ding(1567.98,0.6), S("p2")+0.1)
for i in range(4): add(pop(700+60*i,0.05), S("p2")+0.85+0.2*i)
add(ding(), S("p3")+0.4)
add(thud(), S("p4")+1.9)
add(thud(0.7), S("p5")+0.1)
add(thud(0.6), S("r1")+1.9)
add(ding(1567.98,0.6), S("r2")+0.1)
for i in range(5): add(pop(700+50*i,0.05), S("r2")+1.2+0.4*i)
add(ding(), S("r3")+0.3); add(pop(1000), S("r3")+2.7)
add(ding(1318.5,0.6), S("o1")+0.1)
for i,dt in enumerate((0.9,1.6,2.4)): add(pop(900+100*i), S("o2")+dt)
add(ding(), S("o2")+3.0)
sf.write("voice_sfx.wav", v+out, sr)
print("ok", D["dur"])
