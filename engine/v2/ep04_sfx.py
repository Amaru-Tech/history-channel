# Pops and dings on the moments the words are spoken (AT() from render.py)
import sys, json, numpy as np, soundfile as sf
sys.argv = ["x", "none"]; sys.path.insert(0, "/home/claude/hep04")
import render as R
S, E, AT, MK = R.S, R.E, R.AT, R.MK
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
for i,tw in enumerate((AT("h1","tomatoes"), AT("h2","potatoes"), AT("h2","horses"))):
    add(pop(500+60*i,0.07), tw); add(pop(420,0.06), tw+0.18)
add(pop(1000), AT("s1","great"))
for i in range(6): add(pop(700+60*i,0.05), AT("s1","crops")+0.25*i)
add(pop(1100), AT("t1","golden")); add(ding(), MK["t1"][0])
add(pop(), AT("t2","1544")); add(ding(1567.98,0.6), AT("t2","golden"))
add(ding(), AT("t3","pomodoro")); add(pop(900), S("t4")); add(pop(1100), MK["t4"][0]); add(ding(1567.98,0.6), E("t4"))
add(pop(800), AT("p1","lumpy")); add(pop(1000), AT("p1","mountains")); add(ding(1318.5,0.6), MK["p1"][0])
add(pop(900), AT("p2","Ireland"))
for i in range(4): add(pop(700+60*i,0.05), AT("p2","1580s")+0.15*i)
add(pop(), AT("p3","1756")); add(ding(), AT("p3","king"))
for i in range(3): add(pop(800+60*i,0.05), AT("p3","grow")+0.12*i)
add(ding(1567.98,0.6), AT("p4","billion"))
for i in range(9): add(pop(700+40*i,0.04), AT("p4","billion")+0.08*i)
add(pop(800), AT("p5","rice")); add(pop(900), AT("p5","wheat")); add(ding(), AT("p5","third"))
add(pop(800), AT("p6","France")); add(pop(1000), AT("p6","Belgium")); add(ding(1567.98,0.7), AT("p6","fries"))
add(pop(600), AT("r1","lost")); add(ding(1567.98,0.8), MK["r1"][0])
add(pop(), AT("r2","Columbus"))
for i in range(5): add(pop(700+50*i,0.05), AT("r2","25")+0.12*i)
add(ding(1318.5,0.6), AT("r2","Caribbean"))
add(ding(), AT("r3","Comanche")); add(pop(1000), AT("r3","hunt"))
add(ding(1318.5,0.6), AT("o1","Columbian"))
for i,nm in enumerate(("tomatoes","potatoes","horses")): add(pop(900+100*i), AT("o2",nm))
add(ding(), E("o2")+0.1)
sf.write("voice_sfx.wav", v+out, sr)
print("ok", R.DUR)
