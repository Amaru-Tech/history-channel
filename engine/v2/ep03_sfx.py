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
np.random.seed(3)
add(pop(1000), S("h2")+0.25); add(pop(800), S("h2")+1.9); add(pop(900), S("h2")+3.3)
add(ding(), S("p1")+0.5)
for i in range(8): add(pop(600+50*i,0.06), S("p2")+0.1*i)
add(ding(1567.98,0.6), S("p2")+1.0)
add(pop(), S("a1")+0.2); add(ding(1318.5,0.6), E("a1")-0.5)
add(pop(1100), S("i1")+2.1); add(pop(800), S("i1")+3.5)
add(ding(1567.98), S("i2")+0.1)
add(thud(), S("i3")+0.8)
for i in range(5): add(pop(700+60*i,0.05), S("x1")+0.6+0.3*i)
add(ding(), E("x2")-0.4)
for i in range(3): add(pop(900+100*i), S("x3")+1.5+0.7*i)
add(ding(1318.5,0.6), S("x4")+1.6)
add(thud(0.7), S("o1")+1.8)
add(ding(1567.98), S("o2")+0.1)
add(pop(), S("o3")+0.9); add(pop(1000), S("o3")+1.9)
add(ding(), S("o3")+2.6)
sf.write("voice_sfx.wav", v+out, sr)
print("ok", D["dur"])
