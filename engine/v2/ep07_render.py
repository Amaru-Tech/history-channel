import sys, json, math, subprocess, re
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx, mix
sys.argv = _argv
from hist_art import (caravel, tag, waves, sky, glow, ground_shadow, lit_person, basket, cross_mark, hispaniola, crown,
                      mine_mouth, shackle, chain, book_quill, friar, pulpit, church, beam, scroll, whip, pew, stamp)
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep07"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; MK = D.get("marks", {})
def S(k): return CU[k][0]
def E(k): return CU[k][1]
DUR = round(E("o3") + 1.5, 2)
sys.path.insert(0, EP); from script import L as _L; TXT = dict(_L)
import script as _sc
_NUM = {}
def _spoken(x): return x.replace("[", "").replace("]", "")
FIX = {}
def AT(cid, word): return _at(cid, word) + FIX.get((cid, word), 0.0)
def _at(cid, word):
    """Estimated time the word is spoken in cue cid (by its share of the spoken text of its part)."""
    parts = TXT[cid].split("|"); starts = [S(cid)] + MK.get(cid, []); ends = [m - 0.15 for m in MK.get(cid, [])] + [E(cid)]
    for p, st, en in zip(parts, starts, ends):
        i = p.find(word)
        if i >= 0:
            sp = _spoken(p.strip()); pre = _spoken(p[:i].lstrip())
            return st + (en - st)*len(pre)/max(1, len(sp))
    raise KeyError(f"{word} not in {cid}")
def ON(t, tw, d=0.3): return seg(t, tw - 0.1, tw - 0.1 + d)
def POP(t, tw): return clamp(seg(t, tw - 0.1, tw + 0.3, back))
def smooth(x): x = clamp(x); return x*x*(3 - 2*x)
def fall(x): x = clamp(x); return x*x
def rise(x): x = clamp(x); return 1 - (1 - x)**3

# Safe zone: top 12% (y<230), bottom 20% (y>1536), right 12% (x>950). Text column centred on TX.
TX = 470
cr_ = None
def T(s, y, size, col, a, bold=True): text(cr_, s, TX, y, size, col, a, bold)
def TG(s, y, size, col, a): tag(cr_, s, TX, y, size, col, a)

KEY = S("s5")                 # "Are these not men?"
SEAL = AT("k2", "Burgos")     # the wax seal slams on the decree
WHIP = AT("k3", "whip")

class Cam:
    def __init__(s, z=1.0, fx=W/2, fy=H/2): s.z, s.fx, s.fy = z, fx, fy
    def apply(s, cr, depth=1.0):
        z = 1 + (s.z - 1)*depth
        cr.translate(s.fx, s.fy); cr.scale(z, z); cr.translate(-s.fx, -s.fy)

# ---------------- the church: one set used by the hook, the sermon, the reaction and Las Casas ----------------
PX, PY = 300, 1520            # pulpit base
FX, FY = PX, PY - 250 - 120   # friar head (feet on the pulpit floor)
WIN = (235, 770)              # the high window, upper left: the one light source
G, GX0, GY0, GCX, GCY = 1.45, 540, 1500, 560, 1380   # the church set is drawn big: local -> screen
def SC(x, y): return (GX0 + (x - GCX)*G, GY0 + (y - GCY)*G)
def base(cr): cr.translate(GX0, GY0); cr.scale(G, G); cr.translate(-GCX, -GCY)
ROWS = [(560, 1400), (660, 1430), (760, 1400), (860, 1430), (610, 1500), (710, 1520), (810, 1500)]
GOV = 0                       # front-row seat of the governor
LC = 6                        # Bartolomé de las Casas, at the back

def church_set(cr, t, cam, a, light=0.0, gold=0.0, dim=0.0, arm=0.0, lean=0.0, stand=0.0, gov=0.0, lc=0.0, show_friar=True):
    """Side view of the church. light: window beam strength; gold: warms it; dim: darkens the congregation;
    stand: the congregation rises in anger; gov / lc: rim light on the governor / on Las Casas."""
    cr.save(); cam.apply(cr, 0.4); base(cr)
    church(cr, a, light=light, t=t, win=WIN, floor=1560, gold=gold)
    cr.restore()
    cr.save(); cam.apply(cr); base(cr)
    bc = mix(mix(SEA, PARCH, 0.4), mix(GOLDH, PARCH, 0.25), gold)
    beam(cr, WIN[0], WIN[1] + 40, 90, FX + 30, PY - 40, 260, bc, a*(0.06 + 0.16*light))
    glow(cr, FX, FY + 40, 300 + 200*gold, bc, a*(0.08 + 0.22*light))
    # congregation: lit from the window (left), duller than the friar; dim darkens them at the key moment
    for i, (x, y) in enumerate(ROWS):
        rimc = mix(DUST, PARCH, 0.3)
        if i == GOV: rimc = mix(rimc, GOLDH, gov)
        if i == LC: rimc = mix(rimc, GOLDH, lc)
        rimc = mix(rimc, CRIMSON, 0.6*stand) if i not in (LC,) else rimc
        up = stand*(1 - seg(stand, 0, 1))*0 + stand  # 0..1
        jig = 0.0 if stand < 0.5 else 4*math.sin(t*9 + i)*stand
        aa = a*(1 - 0.55*dim*(0 if (i == LC and lc > 0) else 1))
        ground_shadow(cr, x + 20, y + 122, 44, aa, 0.8, 14)
        lit_person(cr, x, y - 40*up + jig, 0.8, aa, light=(-1, -0.6), hat=(i == GOV), col=mix(NIGHT, PANEL, 0.6), rim=rimc)
    for x0 in (510, 560): pew(cr, x0, 1560 if x0 == 510 else 1620, 420, a*(1 - 0.4*dim))
    ground_shadow(cr, PX + 40, PY + 6, 150, a, 0.9, 30)
    pulpit(cr, PX, PY, 1.0, a)
    if show_friar:
        friar(cr, FX, FY, 1.0, a, light=(-1, -1), arm=arm, lean=lean, rim=mix(PARCH, GOLDH, gold))
        pulpit_front(cr, a)
    cr.restore()

def pulpit_front(cr, a):
    """Front of the pulpit basket, redrawn over the friar's legs."""
    col = mix(PANEL, DUST, 0.35); rim = mix(DUST, GOLDH, 0.3)
    cr.set_source_rgba(*col, a); cr.move_to(PX - 95, PY - 170); cr.line_to(PX + 95, PY - 170); cr.line_to(PX + 110, PY - 300); cr.line_to(PX - 110, PY - 300); cr.close_path(); cr.fill()
    cr.set_source_rgba(*rim, a); cr.set_line_width(7); cr.move_to(PX - 112, PY - 300); cr.line_to(PX + 112, PY - 300); cr.stroke()
    cr.set_line_width(3)
    for px in (-55, 0, 55): cr.move_to(PX + px*0.95, PY - 180); cr.line_to(PX + px, PY - 290); cr.stroke()

def shade_top(cr, a):
    """Soft darkening behind the title, fading out downwards (no hard edge)."""
    g = cairo.LinearGradient(0, 0, 0, 760); g.add_color_stop_rgba(0, *NIGHT, a); g.add_color_stop_rgba(0.6, *NIGHT, a*0.7); g.add_color_stop_rgba(1, *NIGHT, 0)
    cr.set_source(g); cr.rectangle(0, 0, W, 760); cr.fill()

# ---------------- h: the hook (frame 0 fully drawn) ----------------
def scene_hook(cr, t):
    out = 1 - seg(t, S("a1") - 0.5, S("a1") - 0.1)
    if out <= 0: return
    cam = Cam(1 + 0.07*seg(t, 0, S("a1"), smooth), *SC(FX, FY + 80))
    church_set(cr, t, cam, out, light=0.6 + 0.2*math.sin(t*1.3)*0.3, arm=0.35 + 0.05*math.sin(t*1.7))
    shade_top(cr, 0.35*out)
    T("One question", 390, 118, GOLDH, out)
    T("made a king", 500, 80, PARCH, out*ON(t, MK["h1"][0]), False)
    T("write new laws", 600, 80, PARCH, out*ON(t, AT("h1", "write")), False)

# ---------------- a: where, the forced labor, the friars ----------------
MX, MY, MW, MH = 80, 760, 860, 520
def scene_island(cr, t):
    al = seg(t, S("a1") - 0.3, S("a1") + 0.2)*(1 - seg(t, S("s1") - 0.5, S("s1") - 0.1))
    if al <= 0: return
    # a1: the map, Santo Domingo on the south coast; camera closes in on the city
    a1 = al*(1 - seg(t, S("a2") - 0.35, S("a2") - 0.05))
    if a1 > 0:
        SDX, SDY = MX + 0.66*MW, MY + 0.74*MH
        cam = Cam(1 + 0.16*seg(t, S("a1") + 0.6, E("a1"), smooth), SDX, SDY)
        sky(cr, mix(NIGHT, PANEL, 0.4), NIGHT, 0, H, a1)
        cr.save(); cam.apply(cr, 0.5); sky(cr, mix(SEA, NIGHT, 0.55), mix(SEA, NIGHT, 0.85), MY - 120, MY + MH + 120, a1); cr.restore()
        cr.save(); cam.apply(cr)
        waves(cr, MY + MH + 40, a1*0.4, t)
        k = seg(t, S("a1") - 0.2, S("a1") + 0.6, smooth)
        cr.save(); cr.translate(MX + MW/2, MY + MH/2); cr.scale(0.9 + 0.1*k, 0.9 + 0.1*k); cr.translate(-MX - MW/2, -MY - MH/2)
        glow(cr, MX + 0.2*MW, MY + 0.1*MH, 700, GOLDH, 0.07*a1)
        hispaniola(cr, MX, MY, MW, MH, a1*k, col=mix(DUST, PANEL, 0.2))
        # today's border: the Dominican Republic (east) is lit
        dr = ON(t, MK["a1"][0], 0.5)
        cr.save(); cr.rectangle(MX + 0.38*MW, MY - 20, MW, MH + 40); cr.clip()
        hispaniola(cr, MX, MY, MW, MH, a1*dr, col=mix(DUST, GOLDH, 0.55)); cr.restore()
        cr.set_source_rgba(*NIGHT, a1*dr*0.8); cr.set_line_width(4); cr.set_dash([12, 10])
        cr.move_to(MX + 0.38*MW, MY + 0.08*MH); cr.line_to(MX + 0.40*MW, MY + 0.80*MH); cr.stroke(); cr.set_dash([])
        cr.restore()
        pk = POP(t, AT("a1", "Santo"))
        dot(cr, SDX, SDY, 16*pk + 0.1, GOLDH, a1*clamp(pk))
        cr.set_source_rgba(*GOLDH, a1*0.6*pk); cr.set_line_width(4); cr.arc(SDX, SDY, 40*pk + 1, 0, 2*math.pi); cr.stroke()
        cr.restore()
        T("Santo Domingo", 380, 100, GOLDH, a1*ON(t, AT("a1", "Santo")))
        T("on Hispaniola", 480, 66, PARCH, a1*ON(t, AT("a1", "Hispaniola")), False)
        TG("today: Dominican Republic", 1480, 56, PARCH, a1*ON(t, MK["a1"][0] + 0.1))
    # a2: the mine. Cold light, an overseer, workers carrying baskets
    a2 = al*seg(t, S("a2") - 0.3, S("a2"))*(1 - seg(t, S("a3") - 0.35, S("a3") - 0.05))
    if a2 > 0:
        cam = Cam(1 + 0.06*seg(t, S("a2"), E("a2"), smooth), 600, 1300)
        sky(cr, mix(NIGHT, PANEL, 0.5), NIGHT, 0, H, a2)
        glow(cr, 160, 700, 800, mix(DUST, CRIMSON, 0.4), 0.12*a2)
        cr.save(); cam.apply(cr, 0.5); mine_mouth(cr, 660, 1340, 640, a2); cr.restore()
        cr.save(); cam.apply(cr)
        sky(cr, mix(PANEL, NIGHT, 0.3), NIGHT, 1340, 1990, a2)
        ground_shadow(cr, 160, 1480, 70, a2, 0.8, 20)
        lit_person(cr, 140, 1350, 1.2, a2, hat=True, col=mix(NIGHT, PANEL, 0.5), rim=mix(DUST, PARCH, 0.4))
        for i in range(6):
            w = seg(t, S("a2") - 0.2 + 0.08*i, E("a2") + 0.5 + 0.08*i, smooth)
            x = 320 + i*90 + 50*w; y = 1410 + (i % 2)*40 + 4*abs(math.sin(t*4 + i))
            ground_shadow(cr, x + 10, y + 82, 36, a2, 0.8, 10)
            lit_person(cr, x, y, 0.65, a2, hat=False, col=mix(SEA, NIGHT, 0.55), rim=mix(DUST, CRIMSON, 0.3))
            basket(cr, x + 22, y + 30, 0.35, a2, full=0.4)
        cr.restore()
        T("Forced labor", 380, 110, CRIMSON, a2*ON(t, AT("a2", "forced")))
        T("of the Taíno", 480, 66, PARCH, a2*ON(t, AT("a2", "Taino")), False)
        TG("gold mines and fields", 1480, 56, PARCH, a2*ON(t, MK["a2"][0]))
    # a3: the friars' ship arrives (heavy: slow start, soft stop, sails keep swaying), three friars step ashore, staggered
    a3 = al*seg(t, S("a3") - 0.3, S("a3"))
    if a3 > 0:
        cam = Cam(1 + 0.05*seg(t, S("a3"), E("a3"), smooth), 500, 1250)
        sky(cr, mix(NIGHT, PANEL, 0.7), mix(mix(PANEL, GOLDH, 0.35), CRIMSON, 0.12), 0, 1150, a3)
        glow(cr, 180, 1120, 520, GOLDH, 0.28*a3)
        cr.save(); cam.apply(cr, 0.5)
        sky(cr, mix(SEA, NIGHT, 0.35), mix(SEA, NIGHT, 0.85), 1150, 1990, a3)
        waves(cr, 1200, a3*0.6, t)
        cr.restore()
        cr.save(); cam.apply(cr)
        sk = seg(t, S("a3") - 0.3, S("a3") + 1.6, smooth)
        sway = 0.04*math.sin((t - S("a3") - 1.6)*4)*math.exp(-max(0, t - S("a3") - 1.6)*1.5) if t > S("a3") + 1.6 else 0
        cr.save(); cr.translate(-300 + 560*sk, 1215 + 5*math.sin(t*2.2)); cr.rotate(sway); caravel(cr, 0, 0, 1.5, a3, face=1); cr.restore()
        # the shore on the right, duller than the friars
        cr.set_source_rgba(*mix(PANEL, DUST, 0.25), a3); cr.move_to(560, 1990); cr.curve_to(600, 1340, 800, 1300, 1100, 1290); cr.line_to(1100, 1990); cr.close_path(); cr.fill()
        for i in range(3):
            tw = AT("a3", "friars") + 0.1*i
            k = seg(t, tw, tw + 0.5, rise)
            x = 720 + i*100 - 40*(1 - k); y = 1215 - (i % 2)*15
            ground_shadow(cr, x + 14, y + 124, 44, a3*k, 0.8, 16)
            friar(cr, x, y, 1.0, a3*clamp(k*1.5), light=(-1, -0.4))
        cr.restore()
        T("Dominican friars", 380, 100, PARCH, a3*ON(t, AT("a3", "Dominican")))
        T("arrived in 1510", 480, 72, GOLDH, a3*ON(t, AT("a3", "arrived")), False)
        TG("and they saw it all", 1480, 56, PARCH, a3*ON(t, MK["a3"][0]))

# ---------------- s + r: the sermon, the key moment, the reaction ----------------
def scene_sermon(cr, t):
    al = seg(t, S("s1") - 0.4, S("s1") + 0.1)*(1 - seg(t, S("k1") - 0.5, S("k1") - 0.1))
    if al <= 0: return
    # light: calm cold beam; anticipation before KEY: the congregation darkens, the beam gathers; at KEY it turns gold
    pre = seg(t, KEY - 0.6, KEY - 0.05, smooth)
    fl = seg(t, KEY - 0.05, KEY + 0.5, smooth)*(1 - seg(t, S("r1") - 0.3, S("r1") + 0.2, smooth))
    light = 0.5 + 0.2*pre + 0.6*fl
    dim = pre*(1 - seg(t, S("r1") - 0.3, S("r1") + 0.2))
    # the arm: dips back (anticipation), then rises on the question; the hand stays up and settles
    arm = 0.25 - 0.15*pre + 0.75*seg(t, KEY - 0.05, KEY + 0.45, back) - 0.35*seg(t, S("r1") - 0.3, S("r1") + 0.4, smooth)
    arm += 0.03*math.sin((t - KEY)*5)*math.exp(-max(0, t - KEY - 0.45)*2) if t > KEY + 0.45 else 0
    lean = 0.08*seg(t, S("s3"), S("s3") + 0.5, smooth) - 0.05*pre + 0.1*seg(t, KEY - 0.05, KEY + 0.3, smooth)
    lean *= 1 - seg(t, S("r1") - 0.3, S("r1") + 0.3, smooth)
    stand = seg(t, S("r1") - 0.15, S("r1") + 0.5, smooth)*(1 - seg(t, S("r2") - 0.2, S("r2") + 0.6, smooth))
    gov = ON(t, AT("s2", "governor"), 0.5)*(1 - seg(t, S("s3") - 0.3, S("s3")))
    # camera: slow push towards the pulpit, then a closer, soft move on the key moment; back out for the reaction
    z = 1 + 0.06*seg(t, S("s1"), E("s4"), smooth) + 0.16*seg(t, KEY - 0.6, KEY + 1.2, smooth) - 0.22*seg(t, S("r1") - 0.2, S("r1") + 0.8, smooth)
    fy = FY + 90
    cam = Cam(z, *SC(FX + 40, fy))
    church_set(cr, t, cam, al, light=light, gold=fl, dim=dim, arm=arm, lean=lean, stand=stand, gov=gov)
    # text
    a1 = al*(1 - seg(t, S("s2") - 0.3, S("s2")))
    T("Antonio de Montesinos", 390, 66, PARCH, a1*ON(t, MK["s1"][0]))
    TG("Dec 21, 1511", 540, 60, GOLDH, a1*ON(t, AT("s1", "December")))
    a2 = al*seg(t, S("s2") - 0.1, S("s2") + 0.2)*(1 - seg(t, S("s3") - 0.3, S("s3")))
    T("The governor", 390, 100, GOLDH, a2*ON(t, AT("s2", "governor")))
    T("Columbus's son Diego", 490, 64, PARCH, a2*ON(t, AT("s2", "son")), False)
    TG("front row", 620, 56, PARCH, a2*ON(t, MK["s2"][0]))
    a3 = al*seg(t, S("s3") - 0.1, S("s3") + 0.2)*(1 - seg(t, S("s4") - 0.2, S("s4") + 0.1))
    T("You are all", 390, 80, PARCH, a3*ON(t, S("s3") + 0.2), False)
    T("in mortal sin", 500, 110, CRIMSON, a3*ON(t, AT("s3", "mortal")))
    # key moment: the question, big and gold; the second question under it
    ak = al*(1 - seg(t, S("r1") - 0.4, S("r1") - 0.1))
    q = POP(t, KEY + 0.05)
    cr.save(); cr.translate(TX, 420); sc = 0.85 + 0.15*q; cr.scale(sc, sc)
    text(cr, "Are these", 0, 0, 120, GOLDH, ak*clamp(q)); text(cr, "not men?", 0, 125, 120, GOLDH, ak*clamp(q)); cr.restore()
    T("Do they not have", 700, 56, PARCH, ak*ON(t, MK["s5"][0]), False)
    T("rational souls?", 770, 56, PARCH, ak*ON(t, AT("s5", "rational")), False)
    # reaction
    ar = al*seg(t, S("r1") - 0.1, S("r1") + 0.2)*(1 - seg(t, S("r2") - 0.3, S("r2")))
    T("Furious", 400, 130, CRIMSON, ar*POP(t, AT("r1", "furious")))
    T("Take it back!", 510, 72, PARCH, ar*ON(t, MK["r1"][0]), False)
    a5 = al*seg(t, S("r2") - 0.1, S("r2") + 0.2)
    TG("One week later", 540, 60, PARCH, a5*ON(t, S("r2")))
    rk = AT("r2", "refused")
    T("He refused", 400, 120, GOLDH, a5*POP(t, rk))

# ---------------- k: to the king, the decree, the limits ----------------
def scene_king(cr, t):
    al = seg(t, S("k1") - 0.4, S("k1") + 0.1)*(1 - seg(t, S("l1") - 0.5, S("l1") - 0.1))
    if al <= 0: return
    # k1: the friar's ship crosses the ocean east to Spain; the king waits on the right
    a1 = al*(1 - seg(t, S("k2") - 0.35, S("k2") - 0.05))
    if a1 > 0:
        cam = Cam(1 + 0.05*seg(t, S("k1"), E("k1"), smooth), 700, 1250)
        sky(cr, mix(NIGHT, PANEL, 0.6), mix(PANEL, SEA, 0.3), 0, 1150, a1)
        glow(cr, 860, 1050, 600, GOLDH, 0.18*a1)
        cr.save(); cam.apply(cr, 0.5); sky(cr, mix(SEA, NIGHT, 0.4), mix(SEA, NIGHT, 0.85), 1150, 1990, a1); waves(cr, 1200, a1*0.6, t); cr.restore()
        cr.save(); cam.apply(cr)
        sk = seg(t, S("k1") + 0.2, MK["k1"][0] + 1.3, smooth)
        caravel(cr, 80 + 520*sk, 1215 + 5*math.sin(t*2.2), 1.1, a1, face=1)
        # Spain: a dark coast with the king, lit from behind (gold rim)
        cr.set_source_rgba(*mix(PANEL, DUST, 0.2), a1); cr.move_to(760, 1990); cr.curve_to(790, 1330, 900, 1290, 1100, 1280); cr.line_to(1100, 1990); cr.close_path(); cr.fill()
        kk = seg(t, AT("k1", "King") - 0.2, AT("k1", "King") + 0.5, rise)
        ground_shadow(cr, 885, 1470, 70, a1*kk, 0.8, 16)
        lit_person(cr, 870, 1300 + 30*(1 - kk), 1.35, a1*kk, light=(-1, -0.5), hat=False, col=mix(NIGHT, CRIMSON, 0.35), rim=GOLDH)
        crown(cr, 870, 1300 + 30*(1 - kk) - 22, 66, a1*kk)
        cr.restore()
        T("King Ferdinand", 390, 100, GOLDH, a1*ON(t, AT("k1", "King")))
        T("the friar sailed to Spain", 490, 60, PARCH, a1*ON(t, MK["k1"][0]), False)
    # k2 - k4: the decree. Heavy: it unrolls slowly, the seal falls (accelerating) and slams
    a2 = al*seg(t, S("k2") - 0.3, S("k2"))
    if a2 > 0:
        fade = seg(t, S("k4") - 0.1, E("k4"), smooth)   # k4: the law loses its light, it goes dull
        cam = Cam(1 + 0.08*seg(t, S("k2"), SEAL, smooth) + 0.04*seg(t, SEAL, E("k3"), smooth), TX, 1180)
        sky(cr, mix(NIGHT, PANEL, 0.5 - 0.3*fade), NIGHT, 0, H, a2)
        glow(cr, 240, 700, 800, GOLDH, (0.14 - 0.1*fade)*a2)
        cr.save(); cam.apply(cr)
        uk = seg(t, S("k2") - 0.1, S("k2") + 1.3, smooth)
        ground_shadow(cr, TX + 30, 1410, 300, a2, 1.1, 20)
        sl = seg(t, SEAL - 0.14, SEAL, fall)
        shake = 7*math.exp(-(t - SEAL)*14)*math.sin((t - SEAL)*60) if t > SEAL else 0
        cr.save(); cr.translate(shake, 0)
        scroll(cr, TX, 740, 520, 640, a2, k=uk, col=mix(PARCH, DUST, 0.45*fade), seal=sl)
        cr.restore()
        if SEAL - 0.5 < t < SEAL:   # anticipation: the seal rises above the scroll before it falls
            lift = seg(t, SEAL - 0.5, SEAL - 0.14, smooth)*(1 - sl)
            dot(cr, TX + 520*0.28, 740 + 640 - 90 - 140*lift, 60, CRIMSON, a2*lift)
        # k3: the whip, struck out in crimson
        w3 = a2*seg(t, S("k3") - 0.2, S("k3") + 0.2)*(1 - seg(t, S("k4") - 0.3, S("k4")))
        if w3 > 0:
            rbar(cr, TX - 230, 880, 460, 400, PANEL, w3*0.92)
            whip(cr, TX + 10, 1080, 1.0, w3, t=t, lash=seg(t, WHIP - 0.15, WHIP + 0.1, smooth)*(1 - seg(t, WHIP + 0.1, WHIP + 0.6, smooth)))
            cross_mark(cr, TX, 1080, 150, w3, k=seg(t, WHIP + 0.15, WHIP + 0.5, smooth))
        cr.restore()
        k2a = a2*(1 - seg(t, S("k3") - 0.3, S("k3")))
        T("Laws of Burgos", 390, 110, GOLDH, k2a*ON(t, AT("k2", "Laws")))
        TG("Dec 27, 1512", 1480, 60, PARCH, k2a*ON(t, AT("k2", "year")))
        k3a = a2*seg(t, S("k3") - 0.1, S("k3") + 0.2)*(1 - seg(t, S("k4") - 0.3, S("k4")))
        T("No whipping", 390, 110, PARCH, k3a*ON(t, WHIP))
        T("not even \u201cdog\u201d", 500, 76, GOLDH, k3a*ON(t, AT("k3", "dog")), False)
        k4a = a2*seg(t, S("k4") - 0.1, S("k4") + 0.2)
        T("Barely obeyed", 420, 110, CRIMSON, k4a*ON(t, MK["k4"][0]))
        TG("on the islands", 1480, 56, PARCH, k4a*ON(t, AT("k4", "islands")))

# ---------------- l: Las Casas in the church, then his choice ----------------
def scene_lascasas(cr, t):
    al = seg(t, S("l1") - 0.4, S("l1") + 0.1)*(1 - seg(t, S("o1") - 0.5, S("o1") - 0.1))
    if al <= 0: return
    a1 = al*(1 - seg(t, S("l2") - 0.35, S("l2") - 0.05))
    if a1 > 0:
        lx, ly = ROWS[LC]
        lc = seg(t, AT("l1", "young") - 0.2, AT("l1", "young") + 0.6, smooth)
        cam = Cam(1 + 0.2*seg(t, S("l1"), E("l1"), smooth), *SC(lx, ly))   # closer to him, soft start and stop
        church_set(cr, t, cam, a1, light=0.4, dim=lc, lc=lc, arm=0.2)
        cr.save(); cam.apply(cr); base(cr); glow(cr, lx, ly + 40, 180, GOLDH, 0.25*a1*lc); cr.restore()
        T("A young settler", 390, 70, PARCH, a1*ON(t, AT("l1", "young")), False)
        T("Bartolomé", 500, 110, GOLDH, a1*ON(t, MK["l1"][0]))
        T("de las Casas", 610, 80, GOLDH, a1*ON(t, AT("l1", "Las Casas")))
    a2 = al*seg(t, S("l2") - 0.3, S("l2"))
    if a2 > 0:
        sky(cr, mix(NIGHT, PANEL, 0.5), NIGHT, 0, H, a2)
        glow(cr, 220, 760, 760, GOLDH, 0.14*a2)
        op = seg(t, AT("l2", "gave") - 0.1, AT("l2", "gave") + 0.4, back)
        dr = seg(t, AT("l2", "workers") - 0.1, AT("l2", "workers") + 0.45, fall)   # they drop after opening
        sa = a2*(1 - seg(t, MK["l2"][0] - 0.2, MK["l2"][0] + 0.2))
        yy = 1060 + 330*dr
        ground_shadow(cr, TX + 20, 1420, 200*(0.6 + 0.4*dr), sa, 1.4 - 0.5*dr, 10)
        chain(cr, TX - 120, yy + 60, TX + 120, yy + 60, sa, sag=50, col=DUST)
        shackle(cr, TX - 140, yy, 80, sa, col=mix(DUST, PARCH, 0.25), open_=op); shackle(cr, TX + 140, yy, 80, sa, col=mix(DUST, PARCH, 0.25), open_=op)
        bk = seg(t, MK["l2"][0] - 0.1, MK["l2"][0] + 0.6, rise)
        ba = a2*bk
        ground_shadow(cr, TX + 20, 1310, 240, ba, 1.0, 10)
        book_quill(cr, TX - 20, 1150 + 40*(1 - bk), 1.9, ba)
        T("He gave up", 390, 90, PARCH, a2*ON(t, AT("l2", "gave")))
        T("his own workers", 490, 76, PARCH, a2*ON(t, AT("l2", "native")), False)
        TG("and defended them for life", 1480, 54, GOLDH, a2*ON(t, AT("l2", "defending")))

# ---------------- o: outro ----------------
def scene_outro(cr, t):
    fe = 1 - seg(t, DUR - 0.7, DUR - 0.1)
    a1 = seg(t, S("o1") - 0.4, S("o1") + 0.1)*fe*(1 - seg(t, S("o2") - 0.4, S("o2")))
    if a1 > 0:
        cam = Cam(1.12 - 0.12*seg(t, S("o1") - 0.4, E("o1") + 0.5, smooth), *SC(FX, FY + 80))   # pull back: the empty church, one light
        church_set(cr, t, cam, a1, light=0.9, gold=0.8*seg(t, S("o1"), E("o1"), smooth), arm=0.6)
        shade_top(cr, 0.35*a1)
        T("One question", 390, 110, GOLDH, a1*ON(t, S("o1") + 0.1))
        T("a fight for human rights", 500, 60, PARCH, a1*ON(t, MK["o1"][0]), False)
    q = seg(t, S("o2") - 0.3, S("o2") + 0.1)*fe
    if q > 0:
        sky(cr, NIGHT, mix(NIGHT, PANEL, 0.5), 0, H, q)
        qo = q*(1 - seg(t, S("o3") - 0.4, S("o3") - 0.05))
        tq = q*(1 - seg(t, E("o2") + 0.3, E("o2") + 0.6))
        T("Would you", 400, 100, PARCH, tq*ON(t, S("o2")))
        T("have dared?", 510, 100, GOLDH, tq*ON(t, AT("o2", "dared")))
        pk = POP(t, S("o2") + 0.2)*qo
        glow(cr, TX, 900, 300, mix(GOLDH, PARCH, 0.3), 0.2*pk)
        rbar(cr, TX - 150, 700, 300, 420, PANEL, pk)
        cr.save(); cr.rectangle(TX - 150, 700, 300, 420); cr.clip()
        beam(cr, TX - 120, 700, 60, TX, 1060, 160, mix(GOLDH, PARCH, 0.3), 0.18*pk)
        pulpit(cr, TX, 1110, 0.72, pk); friar(cr, TX, 1110 - 0.72*370, 0.72, pk, arm=0.8)
        cr.set_source_rgba(*mix(PANEL, DUST, 0.35), pk); cr.move_to(TX - 68, 1110 - 122); cr.line_to(TX + 68, 1110 - 122); cr.line_to(TX + 79, 1110 - 216); cr.line_to(TX - 79, 1110 - 216); cr.close_path(); cr.fill()
        cr.restore()
        T("Tell us in the comments", 1300, 58, GOLDH, ON(t, E("o2") + 0.55)*qo, False)
        lk = seg(t, S("o3") - 0.2, S("o3") + 0.2)*fe
        hk = POP(t, AT("o3", "Like"))*lk; pk2 = POP(t, AT("o3", "follow"))*lk
        heart(cr, TX - 130, 760, 110*hk + 1, hk)
        dot(cr, TX + 130, 760, 100*pk2 + 1, GOLDH, pk2)
        cr.set_source_rgba(*NIGHT, pk2); cr.set_line_width(22); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        if pk2 > 0.05:
            r = 48*pk2; cr.move_to(TX + 130 - r, 760); cr.line_to(TX + 130 + r, 760); cr.move_to(TX + 130, 760 - r); cr.line_to(TX + 130, 760 + r); cr.stroke()
        T("Like and follow", 1000, 96, GOLDH, lk*ON(t, AT("o3", "Like")))
        T("for more history", 1100, 62, PARCH, lk*ON(t, AT("o3", "more")), False)

def heart(cr, x, y, r, a, col=None):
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
    if S("a1") - 0.4 <= t < S("s1"): scene_island(cr, t)
    if S("s1") - 0.5 <= t < S("k1"): scene_sermon(cr, t)
    if S("k1") - 0.5 <= t < S("l1"): scene_king(cr, t)
    if S("l1") - 0.5 <= t < S("o1"): scene_lascasas(cr, t)
    if t >= S("o1") - 0.5: scene_outro(cr, t)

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
