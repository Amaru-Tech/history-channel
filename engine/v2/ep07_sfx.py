# Sound effects on the exact frames of the actions (times from render.py), music dips in the dark part and a gap before the key moment
import sys, numpy as np, soundfile as sf
sys.argv = ["x", "none"]; sys.path.insert(0, "/home/claude/hep07")
import render as R
S, E, AT, MK, KEY, SEAL, WHIP = R.S, R.E, R.AT, R.MK, R.KEY, R.SEAL, R.WHIP
EP = "/home/claude/hep07"
v, sr = sf.read(EP + "/voice.wav"); N = int(R.DUR*sr); v = np.pad(v, (0, max(0, N - len(v))))[:N]; out = np.zeros(N)
np.random.seed(7)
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

def bell(d=4.0, f=110.0, g=0.35):
    x = x_(d); parts = ((1, 1.0, 1.2), (2.0, 0.6, 1.8), (2.4, 0.4, 2.4), (3.0, 0.3, 3.0), (4.2, 0.2, 4.0))
    return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*dd) for r, a, dd in parts)*np.minimum(1, x/0.004)*g
def clink(f=2400, d=0.35, g=0.10):
    x = x_(d); return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*(18 + 6*r)) for r in (1, 1.47, 2.09, 2.76))*g*0.5
def crack(g=0.35):
    n = int(0.06*sr); w = np.random.randn(n); x = np.arange(n)/sr
    return (w - lp(w, 0.3))*np.exp(-x*90)*g
def murmur(d=2.5, g=0.06):
    o = np.zeros(int(d*sr))
    for k in range(14):
        n = int((0.25 + 0.3*np.random.rand())*sr); j = int(np.random.rand()*(len(o) - n)); xx = np.arange(n)/n
        f = 140 + 120*np.random.rand(); s = np.sin(2*np.pi*np.cumsum(f*(1 + 0.2*np.sin(2*np.pi*3*xx)))/sr)*np.sin(np.pi*xx)**2
        o[j:j + n] += s*lp(np.random.randn(n), 0.2)*3
    return o*np.minimum(1, np.arange(len(o))/sr/0.3)*g
def rustle(d=1.2, g=0.06):
    n = int(d*sr); x = np.arange(n)/sr; w = np.random.randn(n); w = w - lp(w, 0.1)
    return w*(0.5 + 0.5*np.abs(np.sin(2*np.pi*5*x)))*np.minimum(1, x/0.1)*np.minimum(1, (d - x)/0.2)*g
def sweep_down(d=1.2, g=0.08):
    x = x_(d); f = 330*np.exp(-x*0.6); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1, x/0.05)*np.exp(-x*1.5)*g

# hook: the church. A low hum of the room, the question
add(drone(S("a1") + 0.2, 55, 0.035), 0.0)
add(ding(1046.5, 1.2, 0.09), AT("h1", "question")); add(pop(900), MK["h1"][0]); add(pop(1000), AT("h1", "write"))
# island
add(whoosh(0.5, 0.05), S("a1") - 0.3); add(thud(90, 0.3, 0.10), S("a1") + 0.2)
add(ding(1318.5, 0.8), AT("a1", "Santo")); add(pop(1100), MK["a1"][0] + 0.1)
# the mine: heavy thud, pickaxe clinks in rhythm
add(thud(80, 0.4, 0.2), AT("a2", "forced"))
for i in range(7): add(clink(1700 + 150*(i % 2), 0.2, 0.05), S("a2") + 0.3 + 0.5*i)
add(pop(900), MK["a2"][0])
# the friars' ship: rising whoosh peaking as it stops, soft low landing, the friars step on (light, staggered)
at_end(whoosh(1.6, 0.06), S("a3") + 1.6); add(thud(70, 0.4, 0.12), S("a3") + 1.6)
for i in range(3): add(pop(700 + 90*i, 0.06, 0.12), AT("a3", "friars") + 0.1*i + 0.15)
add(ding(1318.5, 0.7), AT("a3", "arrived"))
# the sermon: the room hum, the name, the governor, mortal sin (low)
add(drone(KEY - 0.9 - (S("s1") - 0.4), 55, 0.04), S("s1") - 0.4)
add(ding(1318.5, 0.8), MK["s1"][0]); add(pop(900), AT("s1", "December"))
add(ding(1567.98, 0.7, 0.08), AT("s2", "governor")); add(pop(800), MK["s2"][0])
add(thud(60, 0.6, 0.25), AT("s3", "mortal"))
# KEY: silence, then the bell and the flare of light
add(bell(4.5, 98.0, 0.32), KEY); add(boom(2.8, 0.25), KEY); add(chord(3.5, 0.06), KEY + 0.02)
add(pop(700, 0.08, 0.1), MK["s5"][0])
# the reaction: they rise, murmur; he refuses
add(murmur(3.0, 0.07), S("r1") - 0.1); add(thud(75, 0.5, 0.28), AT("r1", "furious"))
add(pop(900), MK["r1"][0])
add(pop(1000), S("r2")); add(thud(60, 0.5, 0.22), AT("r2", "refused")); add(ding(1567.98, 1.0, 0.1), AT("r2", "refused") + 0.02)
# to the king
add(whoosh(2.2, 0.04), S("k1") + 0.2); add(wind(3.0, 0.02), S("k1"))
add(ding(1318.5, 0.9), AT("k1", "King")); add(pop(900), MK["k1"][0])
# the decree: paper unrolls, the seal falls into a short silence and slams
add(rustle(1.3, 0.07), S("k2") - 0.1); add(ding(1318.5, 0.8), AT("k2", "Laws") - 0.3)
at_end(whoosh(0.14, 0.08), SEAL); add(thud(55, 0.7, 0.45), SEAL); add(pop(300, 0.1, 0.15), SEAL)
add(pop(1000), AT("k2", "year"))
# the whip cracks, then it is struck out
add(crack(0.30), WHIP + 0.08); add(scrape(0.35, 0.06), WHIP + 0.15); add(ding(1567.98, 0.8, 0.09), AT("k3", "dog"))
# barely obeyed: a falling tone
add(sweep_down(1.4, 0.07), MK["k4"][0] - 0.05); add(thud(70, 0.4, 0.15), MK["k4"][0])
# Las Casas
add(ding(1318.5, 0.9, 0.09), AT("l1", "young")); add(pop(900), MK["l1"][0]); add(pop(1000), AT("l1", "Las Casas"))
add(clink(2600, 0.4, 0.12), AT("l2", "gave") + 0.05); add(clink(2900, 0.4, 0.10), AT("l2", "gave") + 0.12)
add(thud(80, 0.4, 0.2), AT("l2", "workers") + 0.45); add(clink(1800, 0.3, 0.08), AT("l2", "workers") + 0.47)
add(pop(1200, 0.06), MK["l2"][0]); add(ding(1567.98, 0.9, 0.09), AT("l2", "defending"))
# outro
add(bell(3.5, 196.0, 0.10), S("o1")); add(pop(900), MK["o1"][0])
add(pop(900), S("o2") + 0.2); add(ding(1318.5, 0.9), AT("o2", "dared"))
add(ding(1318.5, 0.9), E("o2") + 0.55)
add(pop(1000), AT("o3", "Like")); add(pop(1200), AT("o3", "follow")); add(ding(1567.98, 0.8, 0.08), AT("o3", "more"))
# pages: each one slides in with a paper rustle and lands softly; the quill scratches while it draws
for i, (_d, tin, tout) in enumerate(R.PAGES[1:]):
    add(rustle(0.5, 0.05), tin + 0.02); at_end(whoosh(0.5, 0.04), tin + R.TIN); add(thud(120, 0.2, 0.06), tin + R.TIN)
for t0, d in ((0.6, 1.3), (S("a1") - 0.1, 1.3), (S("a2") - 0.1, 1.0), (S("s1") - 0.1, 1.3), (S("k2") + 0.2, 1.6), (S("l1") - 0.1, 1.0), (AT("l2", "rest"), 1.3), (S("o1") - 0.2, 1.4)):
    add(scrape(d, 0.03), t0)
# keep the silence before the key moment and before the seal clean
for g0, g1 in ((KEY - 0.8, KEY - 0.01), (SEAL - 0.5, SEAL - 0.15)):
    j0, j1 = int(g0*sr), int(g1*sr); out[j0:j1] = 0
mix = v + out; mix /= max(1, np.abs(mix).max()/0.89)
sf.write(EP + "/voice_sfx.wav", mix, sr)
m, msr = sf.read(EP + "/music.wav"); tt = np.arange(len(m))/msr
g = np.ones(len(m))
g[(tt > S("a2") - 0.3) & (tt < S("a3") - 0.2)] = 0.6                         # quieter over the forced labor
g[(tt > S("s3") - 0.3) & (tt < KEY)] = 0.55                                  # tension before the question
gap = (tt >= KEY - 0.8) & (tt < KEY); g[gap] = 0                             # silence just before the question
fade = (tt >= KEY - 1.05) & (tt < KEY - 0.8); g[fade] = 0.55*(1 - (tt[fade] - KEY + 1.05)/0.25)
bk = (tt >= KEY) & (tt <= KEY + 3.0); g[bk] = (tt[bk] - KEY)/3.0
sg = (tt >= SEAL - 0.45) & (tt < SEAL); g[sg] = 0.3
g[(tt > S("k4") - 0.2) & (tt < E("k4") + 0.3)] = 0.6
sf.write(EP + "/music_gap.wav", m*g[:, None], msr)
print("ok", R.DUR, "peak", np.abs(mix).max())
