import sys, json, math, subprocess, re
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx, mix
sys.argv = _argv
from hist_art import (caravel, person, tag, waves, castile, crown, cross_mark, hispaniola, sky, glow, full_moon, ground_shadow,
                      lit_person, chain, shackle, basket, palm, almanac, beached_ship, ALMANAC_CELL)
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep05"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; DUR = round(D["dur"] + 1.8, 2)  # room to read the last line
MK = D.get("marks", {})
def S(k): return CU[k][0]
def E(k): return CU[k][1]
sys.path.insert(0, EP); from script import L as _L; TXT = dict(_L)
import script as _sc; PIPE = getattr(_sc, 'PIPE', {})
_NUM = {"1500": "fifteen hundred", "1502": "fifteen oh two", "1504": "fifteen oh four", "29": "twenty ninth"}
def _spoken(x): return re.sub(r"\d+", lambda m: _NUM.get(m.group(0), "x"*4*len(m.group(0))), x)
FIX = {}  # per-word corrections, checked by cutting the voice and transcribing with whisper
def AT(cid, word): return _at(cid, word) + FIX.get((cid, word), 0.0)
def _at(cid, word):
    """Estimated time the word is spoken in cue cid (by its share of the spoken text of its part)."""
    parts = TXT[cid].split("|"); starts = [S(cid)] + MK.get(cid, []); ends = [m - PIPE.get(cid, 0.4) for m in MK.get(cid, [])] + [E(cid)]
    for p, st, en in zip(parts, starts, ends):
        i = p.find(word)
        if i >= 0:
            sp = _spoken(p.strip()); pre = _spoken(p[:i].lstrip())
            return st + (en - st)*len(pre)/max(1, len(sp))
    raise KeyError(f"{word} not in {cid}")
def ON(t, tw, d=0.3): return seg(t, tw - 0.1, tw - 0.1 + d)
def POP(t, tw): return clamp(seg(t, tw - 0.1, tw + 0.3, back))
def smooth(x): x = clamp(x); return x*x*(3 - 2*x)
def fall(x): x = clamp(x); return x*x                       # falling things accelerate
def rise(x): x = clamp(x); return 1 - (1 - x)**3             # rising things slow down

# Text column keeps the app safe zone free: top 12% (y<230), bottom 20% (y>1536), right 12% (x>950)
TX = 470
def T(s, y, size, col, a, bold=True): text(cr_, s, TX, y, size, col, a, bold)
def TG(s, y, size, col, a): tag(cr_, s, TX, y, size, col, a)
cr_ = None

# Key moment: the Moon turns blood red (e4, second part)
KEY = MK["e4"][0] - 0.3   # boom + the Moon turns red, just before "and turned blood red"
RISE0 = S("e4") + 0.2

class Cam:
    """One smooth push per shot: zoom z around focus (fx, fy). Background moves less than the foreground."""
    def __init__(s, z=1.0, fx=W/2, fy=H/2): s.z, s.fx, s.fy = z, fx, fy
    def apply(s, cr, depth=1.0):
        z = 1 + (s.z - 1)*depth
        cr.translate(s.fx, s.fy); cr.scale(z, z); cr.translate(-s.fx, -s.fy)

# ---------------- shared set: the beach on Jamaica's north coast ----------------
def beach(cr, t, cam, red=0.0, dusk=0.0, moon=None, ships=True, a=1.0):
    """Night beach lit by one light (the Moon, upper left). red 0..1 tints the whole scene (eclipse).
    dusk 0..1 = early evening, brighter sky. moon = (x, y, r, bite) or None."""
    top = mix(mix(NIGHT, PANEL, 0.3 + 0.5*dusk), mix(NIGHT, CRIMSON, 0.16), red)
    hor = mix(mix(PANEL, SEA, 0.35 + 0.4*dusk), mix(PANEL, CRIMSON, 0.4), red)
    cr.save(); cam.apply(cr, 0.3)
    sky(cr, top, hor, -200, 1020)
    for i in range(26):  # stars, dim
        sx, sy = (i*397) % 1080, 120 + (i*211) % 700
        dot(cr, sx, sy, 2 + (i % 3), PARCH, a*(0.25 + 0.15*math.sin(t*1.5 + i))*(1 - 0.6*red)*(1 - dusk))
    if moon:
        mx, my, mr, bite = moon
        full_moon(cr, mx, my, mr, a, red=red, bite=bite)
    cr.restore()
    cr.save(); cam.apply(cr, 0.6)
    # sea with a moon path
    seacol = mix(mix(SEA, NIGHT, 0.45 - 0.2*dusk), mix(mix(SEA, NIGHT, 0.5), CRIMSON, 0.35), red)
    sky(cr, seacol, mix(seacol, NIGHT, 0.5), 1000, 1170)
    lc = mix(PARCH, CRIMSON, red)
    if moon:
        for k in range(7):
            yy = 1015 + k*22; ww = 60 + k*30
            cr.set_source_rgba(*lc, a*0.25*(1 - k/8)); cr.rectangle(moon[0] - 40 - ww/2 + 8*math.sin(t*2 + k), yy, ww, 5); cr.fill()
    cr.restore()
    cr.save(); cam.apply(cr, 1.0)
    sand = mix(mix(PANEL, DUST, 0.18 + 0.15*dusk), mix(PANEL, CRIMSON, 0.35), red)
    sky(cr, sand, mix(sand, NIGHT, 0.6), 1150, 1990)
    cr.set_source_rgba(*mix(PARCH, CRIMSON, red), a*0.18); cr.set_line_width(4)
    cr.new_path()
    for i in range(0, 1100, 20): cr.line_to(i, 1158 + 5*math.sin(i/50 + t*1.6))
    cr.stroke()
    palm(cr, 60, 1240, 1.15, a, col=mix(NIGHT, PANEL, 0.4), t=t, lean=0.3)
    palm(cr, 1010, 1210, 0.95, a, col=mix(NIGHT, PANEL, 0.4), t=t + 1, lean=-0.25)
    if ships:
        ground_shadow(cr, 420, 1215, 160, a, 1.2, 50)
        beached_ship(cr, 360, 1180, 1.25, a*0.55, tilt=0.16)
        ground_shadow(cr, 790, 1245, 150, a, 1.1, 50)
        beached_ship(cr, 740, 1215, 1.1, a*0.5, tilt=-0.12, face=1)
    cr.restore()
    return lc

def rimcol(red): return mix(PARCH, CRIMSON, red)

# ---------------- scenes ----------------
def scene_hook(cr, t):
    out = 1 - seg(t, S("a1") - 0.5, S("a1") - 0.1)
    if out <= 0: return
    # h2 "But first, he was sent home in chains": the chain drops and the beach dims (focus on the chain)
    tc = AT("h2", "chains")
    dim = seg(t, S("h2") - 0.2, S("h2") + 0.4)
    cam = Cam(1 + 0.05*seg(t, 0, S("h2"), smooth), 540, 900)
    beach(cr, t, cam, moon=(250, 560, 95, 0.0), a=1.0)
    cr.save(); cam.apply(cr)
    ground_shadow(cr, 330, 1515, 90, 1, 0.8, 40)
    lit_person(cr, 290, 1320, 1.6, 1, hat=True, light=(-1, -1), arm=1.0)
    for i, (cx, cy, sc) in enumerate(((700, 1340, 1.45), (880, 1370, 1.3))):
        ground_shadow(cr, cx + 15, cy + 120*sc, 70, 1, 0.8, 40)
        lit_person(cr, cx, cy, sc, 1, hat=False, col=mix(SEA, NIGHT, 0.5), chief_crown=(i == 0))
    cr.restore()
    cr.set_source_rgba(*NIGHT, 0.65*dim); cr.paint()
    # frame 0 fully drawn: no fade-in on the hook
    h1 = 1 - seg(t, S("h2") - 0.3, S("h2"))
    T("He used the Moon", 360, 92, PARCH, h1*out)
    T("for food", 470, 110, GOLDH, h1*out)
    T("But first...", 360, 80, PARCH, dim*out)
    # chain falls (accelerates), lands with a small heavy bounce, then the hanging end keeps swinging
    k = clamp((t - (tc - 0.45))/0.45)
    y = -120 + (700 + 120)*fall(k)
    if t > tc: y = 700 - 22*math.exp(-(t - tc)*9)*abs(math.sin((t - tc)*14))
    sw = 0 if t < tc else 18*math.exp(-(t - tc)*3.2)*math.sin((t - tc)*7)
    if t > tc - 0.45:
        chain(cr, 150, y - 40, 790, y - 40, out, sag=70 + sw, col=DUST, link=34)
        chain(cr, 150, y - 46, 790, y - 46, out*0.6, sag=70 + sw, col=PARCH, link=34)
    T("IN CHAINS", 920, 130, CRIMSON, POP(t, tc)*out)

def scene_hispaniola(cr, t):
    al = seg(t, S("a1") - 0.3, S("a1") + 0.2)*(1 - seg(t, S("j1") - 0.5, S("j1") - 0.1))
    if al <= 0: return
    # one warm light from the upper left (a lamp-like sun of the islands); background duller than the figures
    sky(cr, mix(NIGHT, PANEL, 0.5), NIGHT, 0, H, al)
    glow(cr, 120, 260, 900, GOLDH, 0.10*al)
    # a1/a2: map of Hispaniola with today's two countries, the governor and the settlers
    am = al*(1 - seg(t, S("a3") - 0.3, S("a3")))
    T("1500", 400, 150, GOLDH, am*ON(t, AT("a1", "1500")))
    T("Governor of Hispaniola", 490, 56, PARCH, am*ON(t, AT("a1", "governor")), False)
    hk = seg(t, MK["a1"][0] - 0.1, MK["a1"][0] + 0.5)
    sky(cr, mix(SEA, NIGHT, 0.55), mix(SEA, NIGHT, 0.75), 560, 1060, am)
    hispaniola(cr, 90, 640, 800, 380, am, DUST)
    cr.set_source_rgba(*NIGHT, am*0.8*hk); cr.set_line_width(5); cr.set_dash([14, 10])
    cr.move_to(370, 690); cr.line_to(340, 960); cr.stroke(); cr.set_dash([])
    text(cr, "Haiti", 265, 870, 40, NIGHT, am*hk)
    text(cr, "Dominican Rep.", 620, 830, 40, NIGHT, am*seg(t, MK["a1"][0] + 0.5, MK["a1"][0] + 0.9))
    # governor figure
    gk = POP(t, S("a1") + 0.5)
    ground_shadow(cr, 300, 1430, 70, am*gk, 0.8, 25)
    lit_person(cr, 260, 1300, 1.1*gk + 0.01, am, hat=True, light=(-1, -1), col=PANEL)
    tag(cr, "Columbus", 260, 1530, 44, PARCH, am*gk)
    # a2 settlers complain: staggered entrances, light things pop and bounce
    for i in range(3):
        tw = AT("a2", "complained") + 0.08*i
        k = POP(t, tw)
        x = 560 + i*130
        ground_shadow(cr, x + 20, 1450, 55, am*k, 0.8, 20)
        lit_person(cr, x, 1330, 0.9*k + 0.01, am, hat=False, col=mix(DUST, NIGHT, 0.55))
        bub = POP(t, tw + 0.25)
        cr.set_source_rgba(*CRIMSON, am*bub); cr.arc(x + 28, 1240 - 16*bub, 30*bub, 0, 2*math.pi); cr.fill()
        text(cr, "!", x + 28, 1258 - 16*bub, 44, PARCH, am*bub)
    TG("harsh rule", 1120, 64, CRIMSON, am*ON(t, AT("a2", "harsh")))
    # a3: the judge arrives from Spain (ship eases in from the right and stops softly, sails keep moving)
    a3 = al*seg(t, S("a3") - 0.1, S("a3") + 0.3)*(1 - seg(t, S("a4") - 0.3, S("a4")))
    crown(cr, TX, 470, 170, a3*POP(t, AT("a3", "king")))
    T("The king and queen", 560, 60, PARCH, a3*ON(t, AT("a3", "king")), False)
    T("sent a judge", 650, 76, GOLDH, a3*ON(t, AT("a3", "judge")))
    sky(cr, mix(SEA, NIGHT, 0.6), mix(SEA, NIGHT, 0.85), 1100, 1300, a3)
    k = seg(t, S("a3"), MK["a3"][0] + 0.3, smooth)
    bob = 6*math.sin(t*2.2)
    caravel(cr, 1150 - 520*k, 1120 + bob, 1.3, a3, kind="nao", flag=True)
    jk = POP(t, MK["a3"][0])
    ground_shadow(cr, 330, 1000, 70, a3*jk, 0.8, 25)
    lit_person(cr, 300, 880, 1.0*jk + 0.01, a3, hat=True, col=mix(NIGHT, PANEL, 0.6))
    TG("Francisco de Bobadilla", 1440, 54, PARCH, a3*jk)
    # a4: the arrest. Light turns cold, background darkens, camera pushes slowly to the chained wrists
    a4 = al*seg(t, S("a4") - 0.1, S("a4") + 0.3)*(1 - seg(t, S("a5") - 0.2, S("a5")))
    a5 = al*seg(t, S("a5") - 0.1, S("a5") + 0.3)
    ta = AT("a4", "arrested"); tch = AT("a4", "chains")
    ab = max(a4, a5)
    if ab > 0:
        z = 1 + 0.12*seg(t, ta - 0.2, tch + 0.6, smooth)*(1 - seg(t, S("a5"), S("a5") + 0.8, smooth))
        cam = Cam(z, TX, 1150)
        cr.set_source_rgba(*NIGHT, 0.7*ab); cr.paint()
        glow(cr, TX, 1050, 520, mix(PARCH, CRIMSON, a4), 0.12*ab)
        cr.save(); cam.apply(cr)
        ground_shadow(cr, TX + 30, 1430, 120, ab, 0.9, 30)
        cr.save(); cr.translate(TX, 1000); cr.scale(2.1, 2.1)
        lit_person(cr, 0, 0, 1.0, ab, hat=True, col=PANEL, rim=mix(PARCH, CRIMSON, 0.6*a4))
        cr.restore()
        # chains: snap on at "chains"; at "free" they fall (accelerate) and bounce once on the floor
        ck = clamp(seg(t, tch - 0.15, tch + 0.1))
        tf = AT("a5", "free")
        fk = fall((t - tf)/0.5) if t > tf else 0
        fy = 330*fk; fy -= 18*math.exp(-max(0, t - tf - 0.5)*10)*abs(math.sin(max(0, t - tf - 0.5)*16)) if t > tf + 0.5 else 0
        op = clamp((t - tf)/0.15)
        shackle(cr, TX - 60, 1140 + fy, 26, ab*ck, col=DUST, open_=op)
        shackle(cr, TX + 60, 1140 + fy, 26, ab*ck, col=DUST, open_=op)
        sw = 10*math.sin(t*6)*math.exp(-max(0, t - tch)*2) if t > tch else 0
        chain(cr, TX - 40, 1150 + fy, TX + 40, 1150 + fy, ab*ck, sag=26 + sw, col=DUST, link=20)
        chain(cr, TX + 60, 1166 + fy, TX + 300, 1440, ab*ck*(1 - op), sag=40 + sw, col=DUST, link=24)
        cr.restore()
        if t < tch - 0.15 or a4 > 0:
            k = seg(t, ta - 0.6, ta - 0.1, smooth)  # the judge's man steps in (anticipation 0.4 s before the arrest)
            cr.save(); cam.apply(cr)
            lit_person(cr, 840 - 40*k - 12*math.sin(clamp((t - ta + 0.6)/0.25)*math.pi)*(t < ta), 1060, 1.5, a4*(1 - 0.0*k), hat=False, col=mix(NIGHT, PANEL, 0.4))
            cr.restore()
        T("ARRESTED", 360, 120, CRIMSON, a4*ON(t, ta))
        T("sent to Spain in chains", 470, 56, PARCH, a4*ON(t, tch), False)
        T("FREED", 360, 130, GOLDH, a5*ON(t, tf))
        tl = AT("a5", "lost")
        T("but he lost his post", 470, 56, PARCH, a5*ON(t, tl), False)
        tag(cr, "Governor", TX, 1530, 56, GOLDH, a5*ON(t, tl - 0.3))
        cross_mark(cr, TX, 1505, 70, a5, k=seg(t, AT("a5", "governor"), AT("a5", "governor") + 0.35, lambda x: clamp(x)))

def scene_voyage(cr, t):
    al = seg(t, S("j1") - 0.3, S("j1") + 0.2)*(1 - seg(t, S("j3") - 0.4, S("j3") - 0.05))
    if al <= 0: return
    cam = Cam(1 + 0.06*seg(t, S("j1"), E("j2"), smooth), 540, 1100)
    sky(cr, mix(NIGHT, SEA, 0.35), mix(NIGHT, PANEL, 0.5), 0, 1000, al)
    glow(cr, 160, 300, 700, PARCH, 0.10*al)
    cr.save(); cam.apply(cr, 0.6)
    sky(cr, mix(SEA, NIGHT, 0.35), mix(SEA, NIGHT, 0.75), 1000, 1990, al)
    waves(cr, 1060, al, t)
    cr.restore()
    # j1: four ships sail west (left), easing in, staggered
    a1 = al*(1 - seg(t, S("j2") - 0.3, S("j2")))
    T("1502", 380, 150, GOLDH, a1*ON(t, AT("j1", "1502")))
    T("one last voyage", 480, 64, PARCH, a1*ON(t, AT("j1", "last")), False)
    T("4 ships", 1460, 70, GOLDH, a1*ON(t, AT("j1", "four")))
    cr.save(); cam.apply(cr)
    for i in range(4):
        k = seg(t, S("j1") - 0.3 + 0.1*i, E("j1") + 0.6, smooth)
        x = 1250 + i*150 - 900*k; y = 1040 + (i % 2)*90 + 6*math.sin(t*2 + i)
        caravel(cr, x, y, 0.75 + 0.1*(i % 2), a1*POP(t, S("j1") - 0.2 + 0.08*i), kind="nao" if i == 0 else "caravel", flag=(i == 0))
    cr.restore()
    # j2: close-up of one hull; holes open one by one and the ship sits lower (heavy, slow)
    a2 = al*seg(t, S("j2") - 0.1, S("j2") + 0.3)
    T("A year later", 380, 70, PARCH, a2, False)
    T("SHIPWORMS", 490, 110, CRIMSON, a2*ON(t, AT("j2", "shipworms")))
    sink = 50*seg(t, AT("j2", "holes"), E("j2") + 1.0, smooth)
    cr.save(); cam.apply(cr); cr.translate(0, sink)
    caravel(cr, 520, 1010 + 5*math.sin(t*1.6), 3.0, a2, kind="caravel")
    for i, (hx_, hy_) in enumerate(((-150, 0), (-60, 30), (40, 15), (120, 40), (-110, 50), (0, 55), (90, 0))):
        hk = POP(t, AT("j2", "holes") - 0.2 + 0.1*i)
        cr.set_source_rgba(*NIGHT, a2*hk); cr.arc(520 + hx_*1.3, 1010 + hy_ + 10, 12*hk, 0, 2*math.pi); cr.fill()
    cr.restore()
    cr.set_source_rgba(*mix(SEA, NIGHT, 0.5), a2*0.85); cr.rectangle(0, 1110, W, 900); cr.fill()
    waves(cr, 1110, a2, t)

def scene_jamaica(cr, t):
    al = seg(t, S("j3") - 0.3, S("j3") + 0.2)*(1 - seg(t, S("e2") - 0.5, S("e2") - 0.1))
    if al <= 0: return
    # dusk on Jamaica's north coast: the two ships run ashore (heavy: slow start, soft stop, small settle)
    cam = Cam(1 + 0.05*seg(t, S("j3"), E("j4"), smooth), 540, 1250)
    k = seg(t, S("j3") + 0.1, AT("j3", "ashore") + 0.6, smooth)
    settle = 4*math.exp(-max(0, t - AT("j3", "ashore") - 0.6)*4)*math.sin(max(0, t - AT("j3", "ashore") - 0.6)*9)
    beach(cr, t, cam, dusk=0.6, moon=None, ships=False, a=al)
    cr.save(); cam.apply(cr)
    for (x0, x1, y, s, tilt, face) in ((-200, 360, 1180, 1.25, 0.16, -1), (1300, 740, 1215, 1.1, -0.12, 1)):
        x = x0 + (x1 - x0)*k
        ground_shadow(cr, x + 60, y + 35, 150, al*k, 1.2, 40)
        beached_ship(cr, x, y + settle, s, al, tilt=tilt*k)
    cr.restore()
    j3 = al*(1 - seg(t, S("j4") - 0.3, S("j4")))
    T("Jamaica", 380, 120, GOLDH, j3*ON(t, AT("j3", "Jamaica")))
    T("1503", 480, 64, PARCH, j3*ON(t, AT("j3", "Jamaica") + 0.2), False)
    tm = MK["j3"][0]
    for i in range(6):
        px = 230 + i*110
        pk = POP(t, tm + 0.08*i)
        cr.save(); cam.apply(cr)
        ground_shadow(cr, px + 15, 1470, 40, j3*pk, 0.8, 15)
        lit_person(cr, px, 1380, 0.6*pk + 0.01, j3, hat=(i == 2), col=mix(NIGHT, PANEL, 0.5), rim=mix(PARCH, GOLDH, 0.5))
        cr.restore()
    T("100+ men", 1300, 70, PARCH, j3*ON(t, AT("j3", "hundred")))
    # j4: six months later the Taino stop bringing food: they walk away with the baskets
    j4 = al*seg(t, S("j4") - 0.1, S("j4") + 0.3)
    T("6 months later", 380, 90, PARCH, j4*ON(t, AT("j4", "six")))
    T("no more food", 480, 80, CRIMSON, j4*ON(t, AT("j4", "stopped")))
    ts = AT("j4", "stopped")
    cr.save(); cam.apply(cr)
    for i in range(3):
        w = seg(t, ts - 0.2 + 0.1*i, ts + 2.4 + 0.1*i, smooth)
        x = 330 + i*150 + 600*w; y = 1340 + 4*abs(math.sin(t*5 + i))*w
        ground_shadow(cr, x + 15, y + 122, 55, j4, 0.8, 20)
        lit_person(cr, x, y, 0.95, j4, hat=False, col=mix(SEA, NIGHT, 0.5), rim=mix(PARCH, GOLDH, 0.5), chief_crown=(i == 0))
        basket(cr, x + 36, y + 50 - 3*math.sin(t*5 + i), 0.55, j4)
    lit_person(cr, 180, 1300, 1.05, j4, hat=True, col=PANEL)
    ground_shadow(cr, 200, 1425, 60, j4, 0.8, 20)
    basket(cr, 300, 1430, 0.7, j4*ON(t, ts + 0.4), full=0.0)
    cr.restore()
    cross_mark(cr, 300, 1405, 46, j4*ON(t, ts + 0.6), k=seg(t, ts + 0.6, ts + 0.95, lambda x: clamp(x)))

def scene_eclipse(cr, t):
    al = seg(t, S("e2") - 0.3, S("e2") + 0.2)*(1 - seg(t, S("o1") - 0.5, S("o1") - 0.1))
    if al <= 0: return
    # e2: the almanac (close, warm candle light)
    a2 = al*(1 - seg(t, S("e3") - 0.3, S("e3")))
    if a2 > 0:
        sky(cr, mix(NIGHT, PANEL, 0.6), NIGHT, 0, H, a2)
        glow(cr, 200, 700, 700, GOLDH, 0.16*a2)
        T("His almanac", 380, 90, PARCH, a2, False)
        ok = seg(t, S("e2") - 0.2, S("e2") + 0.5, smooth)
        cr.save(); cr.translate(TX, 1000); cr.scale(1, 0.2 + 0.8*ok); cr.translate(-TX, -1000)
        ground_shadow(cr, TX + 40, 1200, 300, a2, 1.0, 30)
        almanac(cr, TX, 1000, 1.7, a2, cell=True)
        cr.restore()
        td = AT("e2", "dark")
        # the eclipse entry on the right page grows and goes dark
        # the eclipse entry sits inside its box on the right page (no halo, so nothing leaves the page)
        mk = POP(t, td)
        ccx, ccy, cw, chh = ALMANAC_CELL
        mxa, mya = TX + 1.7*ccx, 1000 + 1.7*ccy*(0.2 + 0.8*ok)
        full_moon(cr, mxa, mya, 0.36*1.7*min(cw, chh)*mk + 1, a2*ok, red=0.0, bite=seg(t, td, td + 0.8, smooth), halo=False)
        T("the Moon goes dark", 480, 64, GOLDH, a2*ON(t, td))
        TG("Feb 29, 1504", 1420, 70, PARCH, a2*ON(t, MK["e2"][0]))
    # e3 to e6: night beach, the chiefs and Columbus. The Moon rises at e4 and turns red at KEY.
    ab = al*seg(t, S("e3") - 0.3, S("e3"))
    if ab <= 0: return
    tb = MK["e4"][0]
    red = seg(t, KEY - 0.05, KEY + 0.7, smooth)*(1 - seg(t, AT("e6", "food") - 0.3, AT("e6", "food") + 1.0, smooth))
    bite = seg(t, KEY - 0.5, KEY + 0.5, smooth)*(1 - seg(t, AT("e6", "food") - 0.6, AT("e6", "food") + 0.6, smooth))
    rk = seg(t, RISE0, KEY - 0.7, rise)        # rising: slows down near the top
    mx, my = 720, 1060 - 470*rk
    # camera: one slow push towards the Moon from the rise to just after the key moment, soft start and stop
    z = 1 + 0.14*seg(t, RISE0, KEY + 1.4, smooth)
    cam = Cam(z, mx, 700)
    beach(cr, t, cam, red=red, moon=(mx, my, 95, bite) if t > RISE0 - 0.1 else None, a=ab)
    rc = rimcol(red)
    # light from the Moon: figures get rim light only once it has risen (before, they are dark shapes)
    lit = 0.25 + 0.75*rk
    cr.save(); cam.apply(cr)
    # Columbus (left) with raised arm (anticipation: a small dip before raising)
    ta = AT("e3", "warned")
    dip = 0.12*math.sin(clamp((t - ta + 0.3)/0.3)*math.pi) if ta - 0.3 < t < ta else 0
    arm = seg(t, ta, ta + 0.5, smooth)*(1 - seg(t, AT("e6", "food"), AT("e6", "food") + 0.6, smooth))
    ground_shadow(cr, 290, 1515, 95, ab, 0.8 + 0.4*(1 - rk), 40*rk)
    lit_person(cr, 250, 1320 + 30*dip, 1.6, ab, hat=True, light=(1, -1), rim=mix(DUST, rc, lit), arm=max(0, arm - dip))
    # the chiefs (right), they kneel heavily at "begged" and stay down until the food comes back
    tk = AT("e5", "begged")
    for i, (cx, cy, s) in enumerate(((610, 1330, 1.45), (770, 1370, 1.3), (910, 1410, 1.15))):
        kn = seg(t, tk - 0.1 + 0.1*i, tk + 0.6 + 0.1*i, smooth)*(1 - seg(t, AT("e6", "food") + 0.4, AT("e6", "food") + 1.2, smooth))
        ground_shadow(cr, cx + 15, cy + 120*s, 70, ab, 0.8 + 0.3*kn, 30*rk)
        lit_person(cr, cx, cy, s, ab, hat=False, light=(-1, -1), col=mix(SEA, NIGHT, 0.55), rim=mix(DUST, rc, lit), chief_crown=(i == 0), kneel=kn)
    # e6: the baskets come back, popping in one by one in front of Columbus
    tf = AT("e6", "food")
    for i in range(4):
        bk = POP(t, tf + 0.1*i)
        ground_shadow(cr, 380 + i*80, 1585, 45, ab*bk, 0.7, 10)
        basket(cr, 380 + i*80, 1580, 0.55*bk + 0.01, ab*bk)
    cr.restore()
    # text (UI layer, not moved by the camera)
    e3 = ab*(1 - seg(t, S("e4") - 0.3, S("e4")))
    T("He warned the chiefs:", 380, 60, PARCH, e3*ON(t, ta), False)
    T("God is angry", 490, 100, GOLDH, e3*ON(t, AT("e3", "angry")))
    e4 = ab*seg(t, S("e4") - 0.1, S("e4") + 0.2)*(1 - seg(t, S("e5") - 0.3, S("e5")))
    T("That night", 380, 70, PARCH, e4*(1 - ON(t, KEY - 0.3)), False)
    k = POP(t, KEY + 0.45)
    cr.save(); cr.translate(TX, 420); cr.scale(0.8 + 0.2*k, 0.8 + 0.2*k)
    text(cr, "BLOOD RED", 0, 0, 130, CRIMSON, e4*clamp(k)); cr.restore()
    e5 = ab*seg(t, S("e5") - 0.1, S("e5") + 0.2)*(1 - seg(t, S("e6") - 0.3, S("e6")))
    T("Bring it back!", 400, 100, PARCH, e5*ON(t, S("e5") + 0.1))
    e6 = ab*seg(t, S("e6") - 0.1, S("e6") + 0.2)
    T("The food came back", 400, 84, GOLDH, e6*ON(t, tf))

def scene_outro(cr, t):
    fe = 1 - seg(t, DUR - 0.7, DUR - 0.1)
    a1 = seg(t, S("o1") - 0.3, S("o1") + 0.2)*fe*(1 - seg(t, S("o2") - 0.4, S("o2")))
    if a1 > 0:
        # dawn: the rescue ship eases in and stops softly
        cam = Cam(1 + 0.04*seg(t, S("o1"), E("o1"), smooth), 540, 1100)
        sky(cr, mix(PANEL, SEA, 0.4), mix(GOLDH, PANEL, 0.6), 0, 1020, a1)
        glow(cr, 820, 1000, 600, GOLDH, 0.25*a1)
        cr.save(); cam.apply(cr, 0.6)
        sky(cr, mix(SEA, PANEL, 0.3), mix(SEA, NIGHT, 0.6), 1000, 1990, a1)
        waves(cr, 1060, a1, t)
        k = seg(t, S("o1") - 0.2, AT("o1", "June") + 0.4, smooth)
        caravel(cr, 1250 - 650*k, 1030 + 6*math.sin(t*2), 1.4, a1, kind="caravel", flag=True)
        cr.restore()
        T("RESCUED", 380, 130, GOLDH, a1*ON(t, AT("o1", "rescued")))
        T("June 1504", 480, 70, PARCH, a1*ON(t, AT("o1", "June")), False)
        TG("1 year on Jamaica", 1420, 64, PARCH, a1*ON(t, MK["o1"][0]))
    q = seg(t, S("o2") - 0.3, S("o2") + 0.1)*fe
    if q > 0:
        sky(cr, NIGHT, mix(NIGHT, PANEL, 0.5), 0, H, q)
        qo = q*(1 - seg(t, S("o3") - 0.4, S("o3") - 0.05))  # the question gives way to the like and follow screen
        T("The eclipse trick:", 380, 70, PARCH, qo, False)
        for i, (nm, col, tw) in enumerate((("clever", GOLDH, AT("o2", "clever")), ("cruel", CRIMSON, MK["o2"][0] + 0.1))):
            ca = POP(t, tw)*qo
            x = 250 + i*440
            rbar(cr, x - 180, 560, 360, 520, PANEL, ca)
            full_moon(cr, x, 760, 90*ca + 1, ca, red=float(i), bite=0.0)
            text(cr, nm, x, 990, 76, col, ca)
        text(cr, "or", TX, 840, 50, DUST, ON(t, MK["o2"][0])*qo, False)
        T("Tell us in the comments", 1300, 58, GOLDH, ON(t, E("o2") + 0.1)*qo, False)
        # o3: like and follow (a heart and a plus pop when each word is said)
        lk = seg(t, S("o3") - 0.2, S("o3") + 0.2)*fe
        hk = POP(t, AT("o3", "Like"))*lk; pk = POP(t, AT("o3", "follow"))*lk
        heart(cr, TX - 130, 760, 110*hk + 1, hk)
        dot(cr, TX + 130, 760, 100*pk + 1, GOLDH, pk)
        cr.set_source_rgba(*NIGHT, pk); cr.set_line_width(22); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        if pk > 0.05:
            r = 48*pk; cr.move_to(TX + 130 - r, 760); cr.line_to(TX + 130 + r, 760); cr.move_to(TX + 130, 760 - r); cr.line_to(TX + 130, 760 + r); cr.stroke()
        T("Like and follow", 1000, 96, GOLDH, lk*ON(t, AT("o3", "Like")))
        T("for more history", 1100, 62, PARCH, lk*ON(t, AT("o3", "more")), False)

def heart(cr, x, y, r, a, col=None):
    """Heart for the like button, centre (x, y)."""
    if a <= 0.01: return
    col = col or CRIMSON
    cr.set_source_rgba(*col, a); cr.new_path()
    cr.move_to(x, y + r*0.9)
    cr.curve_to(x - r*1.4, y - r*0.1, x - r*0.7, y - r*1.1, x, y - r*0.45)
    cr.curve_to(x + r*0.7, y - r*1.1, x + r*1.4, y - r*0.1, x, y + r*0.9); cr.close_path(); cr.fill()

def frame(cr, t):
    global cr_
    cr_ = cr
    cr.set_source_rgb(*NIGHT); cr.paint()
    if t < S("a1"): scene_hook(cr, t)
    if S("a1") - 0.4 <= t < S("j1"): scene_hispaniola(cr, t)
    if S("j1") - 0.4 <= t < S("j3"): scene_voyage(cr, t)
    if S("j3") - 0.4 <= t < S("e2"): scene_jamaica(cr, t)
    if S("e2") - 0.4 <= t < S("o1"): scene_eclipse(cr, t)
    if t >= S("o1") - 0.4: scene_outro(cr, t)

def main(out, stills=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    if stills:
        for s in stills: frame(cr, s); surf.write_to_png(f"{EP}/still_{s}.png")
        return
    p = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}",
        "-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",
        "-movflags","+faststart",out], stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):
        frame(cr, i/FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); sys.exit(p.wait())

if __name__ == "__main__":
    if sys.argv[1] == "stills": main(None, [float(x) for x in sys.argv[2:]])
    elif sys.argv[1] == "none": pass
    else: main(sys.argv[1])
