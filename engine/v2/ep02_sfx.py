import json, numpy as np, soundfile as sf
D=json.load(open("cues.json")); C=D["cues"]; S=lambda k:C[k][0]
v,sr=sf.read("voice.wav"); out=np.zeros(len(v))
def pop(f=900,d=0.08):
    x=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*f*x*(1+2*np.exp(-x*60)))*np.exp(-x*45)*0.18
def ding(f=1318.5,d=0.9):
    x=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*f*x)+0.4*np.sin(2*np.pi*2*f*x))*np.exp(-x*5)*0.12
def thud(d=0.5):
    x=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*70*x)+0.3*np.random.randn(len(x))*np.exp(-x*30))*np.exp(-x*9)*0.35
def boom(d=0.9):
    x=np.arange(int(d*sr))/sr; n=np.convolve(np.random.randn(len(x)),np.ones(30)/30,"same")
    return (0.6*np.sin(2*np.pi*55*x)+n*1.5)*np.exp(-x*6)*0.22
def add(sig,t):
    j=int(t*sr); n=min(len(sig),len(out)-j); out[j:j+n]+=sig[:n]
np.random.seed(2)
add(pop(1100), S("h2")+0.1)
add(thud(), S("h2")+3.3)
add(pop(), S("h2")+3.4)
add(pop(1000), S("b1")+0.1); add(pop(800), S("b1")+2.1)
add(pop(600,0.12), S("b2")+0.45)
add(pop(), S("g1")+0.9)
for i in range(3): add(pop(700+80*i,0.06), S("g1")+1.6+0.35*i)
add(ding(), S("g2")+0.1)
for i in range(4): add(pop(500+60*i,0.05), S("f1")+0.6+0.3*i)
add(ding(1567.98), S("f2")+0.1)
add(ding(1318.5,0.6), S("f3")+1.5)
add(pop(), S("r1")+0.1); add(pop(1100), S("r1")+1.5)
add(boom(), S("r2")+0.5); add(boom(), S("r2")+1.0)
add(thud(0.7), S("r3")+1.7)
add(pop(), S("o1")+0.4); add(pop(900), S("o1")+2.5)
add(pop(), S("o2")+0.6)
add(ding(), S("o3")+0.6)
sf.write("voice_sfx.wav", v+out, sr)
print("ok", D["dur"])
