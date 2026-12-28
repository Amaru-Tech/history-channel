# Sound effects on the exact frames of the actions (times from render.py), plus a music gap before the key moment
import sys, json, numpy as np, soundfile as sf
sys.argv = ["x", "none"]; sys.path.insert(0, "/home/claude/hep05")
import render as R
S, E, AT, MK, KEY = R.S, R.E, R.AT, R.MK, R.KEY
EP = "/home/claude/hep05"
v, sr = sf.read(EP + "/voice.wav"); N = int(R.DUR*sr); v = np.pad(v, (0, max(0, N - len(v))))[:N]; out = np.zeros(N)
np.random.seed(5)
def x_(d): return np.arange(int(d*sr))/sr
def pop(f=900, d=0.08, g=0.18):
    x = x_(d); return np.sin(2*np.pi*f*x*(1 + 2*np.exp(-x*60)))*np.exp(-x*45)*g
def ding(f=1318.5, d=0.9, g=0.12):
    x = x_(d); return (np.sin(2*np.pi*f*x) + 0.4*np.sin(2*np.pi*2*f*x))*np.exp(-x*5)*g
def thud(f=70, d=0.5, g=0.35):
    x = x_(d); return (np.sin(2*np.pi*f*x*(1 + 0.5*np.exp(-x*20))) + 0.3*np.random.randn(len(x))*np.exp(-x*30))*np.exp(-x*9)*g
def clank(d=0.45, g=0.22):
    """Heavy iron: low body plus inharmonic metal partials."""
    x = x_(d); m = sum(np.sin(2*np.pi*f*x)*np.exp(-x*k) for f, k in ((523, 9), (1187, 14), (1873, 20), (2950, 30)))
    return (0.5*m + 1.5*np.sin(2*np.pi*90*x)*np.exp(-x*12))*g*0.5 + thud(80, d, g*0.8)[:len(x)]
def rattle(d=0.35, g=0.08):
    o = np.zeros(int(d*sr))
    for k in range(6):
        c = clank(0.12, g)*0.6; j = int((k*0.05 + 0.01*np.random.rand())*sr); n = min(len(c), len(o) - j); o[j:j + n] += c[:n]
    return o
def whoosh(d=0.45, g=0.12, up=True):
    """Rising whoosh for travelling things, peaking at the end (arrival)."""
    n = int(d*sr); w = np.random.randn(n); x = np.arange(n)/n
    env = (x**2 if up else (1 - x)**2)*np.minimum(1, (1 - x)*30 if up else 1)
    k = np.linspace(0.02, 0.25, n) if up else np.linspace(0.25, 0.02, n); y = np.zeros(n); acc = 0
    for i in range(n): acc += k[i]*(w[i] - acc); y[i] = acc
    return y*env*g*4
def boom(d=2.8, g=0.5):
    x = x_(d); return (np.sin(2*np.pi*42*x) + 0.5*np.sin(2*np.pi*63*x) + 0.25*np.sin(2*np.pi*84*x*(1 + 0.002*x)))*np.minimum(1, x/0.01)*np.exp(-x*1.1)*g
def drone(d, f=55, g=0.08):
    x = x_(d); return (np.sin(2*np.pi*f*x) + 0.4*np.sin(2*np.pi*f*1.5*x))*np.minimum(1, x/0.8)*np.minimum(1, (d - x)/0.8)*g
def page(d=0.25, g=0.08):
    n = int(d*sr); w = np.random.randn(n); return np.convolve(w, np.ones(30)/30, "same")*np.sin(np.linspace(0, np.pi, n))*g*3
def add(sig, t, g=1.0):
    j = int(t*sr); n = min(len(sig), N - j)
    if n > 0 and j >= 0: out[j:j + n] += sig[:n]*g
def at_end(sig, t, g=1.0): add(sig, t - len(sig)/sr, g)  # the sound peaks on t (whoosh arriving)

# hook
add(ding(1046.5, 1.2, 0.10), AT("h1", "Moon"))
tc = AT("h2", "chains")
at_end(whoosh(0.45, 0.10), tc); add(clank(0.6, 0.30), tc); add(rattle(0.35, 0.06), tc + 0.12)
# Hispaniola
add(pop(800), AT("a1", "1500")); add(pop(1000), AT("a1", "governor")); add(pop(900, 0.07), MK["a1"][0]); add(pop(1100, 0.07), MK["a1"][0] + 0.5)
add(pop(700, 0.06), S("a1") + 0.5)
for i in range(3):
    tw = AT("a2", "complained") + 0.08*i; add(pop(600 + 60*i, 0.06), tw); add(pop(1300 + 100*i, 0.05, 0.12), tw + 0.25)
add(thud(110, 0.3, 0.18), AT("a2", "harsh"))
add(ding(), AT("a3", "king")); add(whoosh(0.9, 0.06), S("a3")); add(pop(800), MK["a3"][0])
ta, tch = AT("a4", "arrested"), AT("a4", "chains")
add(thud(60, 0.6, 0.40), ta); add(clank(0.6, 0.30), tch - 0.1); add(rattle(0.4, 0.05), tch)
tf = AT("a5", "free")
add(clank(0.15, 0.12), tf); at_end(whoosh(0.5, 0.06, True), tf + 0.5); add(clank(0.5, 0.25), tf + 0.5)
add(ding(1567.98, 0.8), tf + 0.1); add(thud(90, 0.4, 0.2), AT("a5", "governor"))
# voyage
add(pop(800), AT("j1", "1502"))
for i in range(4): add(pop(700 + 70*i, 0.06), S("j1") - 0.2 + 0.08*i)
add(pop(1000), AT("j1", "four")); add(thud(120, 0.3, 0.15), AT("j2", "shipworms"))
for i in range(7): add(thud(160 + 15*i, 0.15, 0.12), AT("j2", "holes") - 0.2 + 0.1*i)
add(thud(55, 0.9, 0.35), AT("j3", "ashore") + 0.6); add(page(0.6, 0.06), AT("j3", "ashore") + 0.2)
add(ding(1318.5, 0.6), AT("j3", "Jamaica"))
for i in range(6): add(pop(900 + 40*i, 0.04, 0.12), MK["j3"][0] + 0.08*i)
ts = AT("j4", "stopped"); add(pop(500, 0.1), ts + 0.4); add(thud(90, 0.35, 0.2), ts + 0.6)
# eclipse
add(page(0.3, 0.1), S("e2") - 0.15); add(pop(700), AT("e2", "dark")); add(drone(1.0, 82, 0.05), AT("e2", "dark"))
add(ding(1318.5, 0.6), MK["e2"][0])
add(whoosh(0.4, 0.05), AT("e3", "warned")); add(thud(100, 0.3, 0.15), AT("e3", "angry"))
add(drone(KEY - 0.8 - R.RISE0, 110, 0.04), R.RISE0)   # the Moon rising: a soft rising pad that stops before the silence
add(boom(3.0, 0.5), KEY); add(drone(4.5, 55, 0.06), KEY + 0.3)
tk = AT("e5", "begged")
for i in range(3): add(thud(70, 0.4, 0.22), tk + 0.55 + 0.1*i)
tf2 = AT("e6", "food")
add(ding(1567.98, 1.0, 0.1), tf2 - 0.2)
for i in range(4): add(pop(800 + 80*i, 0.06), tf2 + 0.1*i)
# outro
add(whoosh(1.2, 0.06), S("o1") - 0.2); add(ding(), AT("o1", "rescued")); add(pop(900), AT("o1", "June")); add(pop(800), MK["o1"][0])
add(pop(900), AT("o2", "clever")); add(pop(700), MK["o2"][0] + 0.1); add(ding(1318.5, 0.9), E("o2") + 0.1)
add(pop(1000), AT("o3", "Like")); add(pop(1200), AT("o3", "follow")); add(ding(1567.98, 0.8, 0.08), AT("o3", "more"))
# the silence before the key moment: no effects in it either
mix = v + out; mix /= max(1, np.abs(mix).max()/0.95)
sf.write(EP + "/voice_sfx.wav", mix, sr)
# music: gap from the end of "the Moon rose," to the boom, then back in slowly
m, msr = sf.read(EP + "/music.wav"); tt = np.arange(len(m))/msr
gap_a, gap_b = KEY - 0.75, KEY
g = np.ones(len(m)); g[(tt > gap_a) & (tt < gap_b)] = 0
fade = (tt >= gap_a - 0.25) & (tt <= gap_a); g[fade] = 1 - (tt[fade] - gap_a + 0.25)/0.25
back = (tt >= gap_b) & (tt <= gap_b + 2.5); g[back] = (tt[back] - gap_b)/2.5
sf.write(EP + "/music_gap.wav", m*g[:, None], msr)
print("ok", R.DUR, "peak", np.abs(mix).max())
