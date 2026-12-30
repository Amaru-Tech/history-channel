# Sound effects on the exact frames of the actions (times from render.py), music dips in the dark part and a gap before the key moment
import sys, numpy as np, soundfile as sf
sys.argv = ["x", "none"]; sys.path.insert(0, "/home/claude/hep06")
import render as R
S, E, AT, MK, KEY = R.S, R.E, R.AT, R.MK, R.KEY
EP = "/home/claude/hep06"
v, sr = sf.read(EP + "/voice.wav"); N = int(R.DUR*sr); v = np.pad(v, (0, max(0, N - len(v))))[:N]; out = np.zeros(N)
np.random.seed(6)
def x_(d): return np.arange(int(d*sr))/sr
def pop(f=900, d=0.08, g=0.18):
    x = x_(d); return np.sin(2*np.pi*f*x*(1 + 2*np.exp(-x*60)))*np.exp(-x*45)*g
def ding(f=1318.5, d=0.9, g=0.12):
    x = x_(d); return (np.sin(2*np.pi*f*x) + 0.4*np.sin(2*np.pi*2*f*x))*np.exp(-x*5)*g
def thud(f=70, d=0.5, g=0.35):
    x = x_(d); return (np.sin(2*np.pi*f*x*(1 + 0.5*np.exp(-x*20))) + 0.3*np.random.randn(len(x))*np.exp(-x*30))*np.exp(-x*9)*g
def lp(w, k):
    y = np.zeros(len(w)); acc = 0
    for i in range(len(w)): acc += k*(w[i] - acc); y[i] = acc
    return y
def whoosh(d=0.45, g=0.12, up=True):
    n = int(d*sr); w = np.random.randn(n); x = np.arange(n)/n
    env = (x**2 if up else (1 - x)**2)*np.minimum(1, (1 - x)*30 if up else 1)
    return lp(w, 0.12)*env*g*4
def wind(d=3.0, g=0.08):
    n = int(d*sr); x = np.arange(n)/sr; w = lp(np.random.randn(n), 0.05)
    return w*(0.6 + 0.4*np.sin(2*np.pi*0.7*x))*np.minimum(1, x/0.4)*np.minimum(1, (d - x)/0.6)*g*6
def scrape(d=0.9, g=0.08):
    n = int(d*sr); x = np.arange(n)/sr; w = np.random.randn(n)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*7*x)))
    return lp(w, 0.3)*np.minimum(1, x/0.05)*np.minimum(1, (d - x)/0.1)*g*2
def crackle(d=1.8, g=0.10):
    o = np.zeros(int(d*sr))
    for k in range(40):
        c = pop(2500 + 1500*np.random.rand(), 0.015, g); j = int(np.random.rand()*(len(o) - len(c))); o[j:j + len(c)] += c
    return o
def puff(d=0.5, g=0.07):
    n = int(d*sr); x = np.arange(n)/n; return lp(np.random.randn(n), 0.04)*np.sin(np.pi*x)**2*g*6
def boom(d=2.8, g=0.5):
    x = x_(d); return (np.sin(2*np.pi*42*x) + 0.5*np.sin(2*np.pi*63*x) + 0.25*np.sin(2*np.pi*84*x))*np.minimum(1, x/0.01)*np.exp(-x*1.1)*g
def chord(d=3.0, g=0.07):
    x = x_(d); s = sum(np.sin(2*np.pi*f*x) for f in (523.25, 659.25, 783.99, 1046.5))
    return s*np.minimum(1, x/0.02)*np.exp(-x*1.0)*g
def drone(d, f=55, g=0.08):
    x = x_(d); return (np.sin(2*np.pi*f*x) + 0.4*np.sin(2*np.pi*f*1.5*x))*np.minimum(1, x/0.8)*np.minimum(1, (d - x)/0.8)*g
def creak(d=0.5, g=0.05):
    x = x_(d); f = 300 + 80*np.sin(2*np.pi*2*x); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*x/d)*g*np.sign(np.sin(2*np.pi*40*x))*0.6
def add(sig, t, g=1.0):
    j = int(t*sr); n = min(len(sig), N - j)
    if n > 0 and j >= 0: out[j:j + n] += sig[:n]*g
def at_end(sig, t, g=1.0): add(sig, t - len(sig)/sr, g)

# hook: soft sea, the five words pop as said
add(wind(R.S("a1") - 0.2, 0.025), 0.0)
add(ding(1046.5, 1.2, 0.09), AT("h1", "Taino"))
for i, tw in enumerate([S("h2")] + MK["h2"]): add(pop(800 + 90*i, 0.07), tw + 0.05)
add(ding(1567.98, 1.0, 0.11), MK["h3"][0] + 0.05); add(thud(110, 0.3, 0.12), MK["h3"][0] + 0.05)
# map
for i in range(4): add(pop(600 + 80*i, 0.06, 0.14), AT("a1", "islands") - 0.4 + 0.22*i)
add(pop(1000), MK["a1"][0] + 0.15); add(pop(1100), AT("a1", "Puerto"))
add(whoosh(1.3, 0.05), S("a2") - 0.1); add(ding(1318.5, 0.8), MK["a2"][0]); add(pop(900), MK["a2"][0] + 0.1)
# cards: each slides in with a rising whoosh that peaks when it stops; heavy cards land with a low thud
for cid in R.CARDS:
    st = S(cid) - 0.35; at_end(whoosh(0.45, 0.07), st + 0.5); add(thud(90, 0.25, 0.10), st + 0.5)
add(pop(900), S("w1") + 0.3); add(ding(1318.5, 0.7), MK["w1"][0]); add(scrape(1.0, 0.07), MK["w1"][1] - 0.2)
add(pop(800), MK["w2"][0]); add(ding(1567.98, 0.8, 0.09), MK["w2"][0] + 0.05)
add(ding(1318.5, 0.6), AT("w3", "hamaca")); add(creak(0.6, 0.05), S("w3") + 0.4); add(creak(0.6, 0.035), S("w3") + 2.0)
add(ding(1318.5, 0.6), AT("w4", "huracan")); add(wind(3.2, 0.06), S("w4") - 0.1); add(thud(60, 0.6, 0.25), MK["w4"][0])
add(ding(1318.5, 0.6), AT("w5", "barbacoa")); add(pop(1300, 0.05), S("w5") + 0.1); add(crackle(3.0, 0.07), MK["w5"][0])
add(ding(1318.5, 0.6), AT("w6", "tabaco")); add(pop(1200, 0.05), S("w6") + 0.2)
for i in range(4): add(puff(0.6, 0.05), MK["w6"][0] + i*0.7)
# the price: low drone, heavy steps
add(drone(E("c3") - S("c2") + 1.0, 55, 0.05), S("c2") - 0.3)
add(thud(80, 0.4, 0.2), AT("c2", "forced"))
for i in range(8):
    if i not in (3, 6): add(pop(500 - 30*i, 0.1, 0.06), S("c3") + 0.6 + 0.45*i)
add(thud(70, 0.5, 0.22), AT("c3", "died"))
# the stamp: a short silence, then a heavy slam on the exact frame
at_end(whoosh(0.12, 0.08), R.STAMP); add(thud(55, 0.7, 0.45), R.STAMP); add(pop(300, 0.1, 0.15), R.STAMP)
# the cave: drips, then silence before the key moment, then the flare
for i in range(5): add(pop(1800 + 200*(i % 2), 0.04, 0.05), S("c5") + 0.3 + 1.4*i)
add(ding(1318.5, 0.6), AT("c5", "2018"))
add(boom(2.8, 0.35), KEY); add(chord(3.5, 0.08), KEY + 0.02)
add(whoosh(0.3, 0.06), AT("c6", "wrong") - 0.15); add(ding(1567.98, 1.0, 0.1), AT("c6", "wrong"))
for i in range(4): add(pop(900 + 80*i, 0.06), AT("c7", "carry") + 0.1*i)
add(ding(1318.5, 0.9, 0.09), AT("c7", "ancestry"))
# outro
add(wind(3.5, 0.02), S("o1") - 0.4); add(ding(), AT("o1", "survived")); add(pop(900), MK["o1"][0])
for i in range(5): add(pop(800 + 70*i, 0.06), S("o2") + 0.3 + 0.08*i)
add(ding(1318.5, 0.9), E("o2") + 0.55)
add(pop(1000), AT("o3", "Like")); add(pop(1200), AT("o3", "follow")); add(ding(1567.98, 0.8, 0.08), AT("o3", "more"))
# keep the silence before the key moment clean (no effects in it)
g0, g1 = KEY - 0.8, KEY - 0.01; j0, j1 = int(g0*sr), int(g1*sr); out[j0:j1] = 0
mix = v + out; mix /= max(1, np.abs(mix).max()/0.95)
sf.write(EP + "/voice_sfx.wav", mix, sr)
m, msr = sf.read(EP + "/music.wav"); tt = np.arange(len(m))/msr
g = np.ones(len(m))
dark = (tt > S("c2") - 0.5) & (tt < KEY); g[dark] = 0.55                     # quieter in the dark part
gap = (tt >= KEY - 0.8) & (tt < KEY); g[gap] = 0                             # silence just before the flare
fade = (tt >= KEY - 1.05) & (tt < KEY - 0.8); g[fade] = 0.55*(1 - (tt[fade] - KEY + 1.05)/0.25)
bk = (tt >= KEY) & (tt <= KEY + 2.0); g[bk] = (tt[bk] - KEY)/2.0
sf.write(EP + "/music_gap.wav", m*g[:, None], msr)
print("ok", R.DUR, "peak", np.abs(mix).max())
