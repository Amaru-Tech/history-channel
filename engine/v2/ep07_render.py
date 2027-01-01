import sys, json, math, subprocess, re
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx, mix
sys.argv = _argv
from hist_art import (tag, sky, glow, ground_shadow, lit_person, basket, cross_mark, hispaniola, HISPANIOLA, crown, palm,
                      shackle, chain, book_quill, friar, pulpit, whip, stamp,
                      INK, trace, sheet, hatch_sea, compass, ink_ship, throne, oval_frame, speech, fields, pickaxe, nugget, sun_rays)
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
TX = 510
cr_ = None
def T(s, y, size, col, a, bold=True): text(cr_, s, TX, y, size, col, a, bold)
def TG(s, y, size, col, a): tag(cr_, s, TX, y, size, col, a)

KEY = S("s5")                 # "Are these not men?"
SEAL = AT("k2", "Burgos")     # the wax seal slams on the decree
WHIP = AT("k3", "whip")

# ======================= concept: an illustrated chronicle =======================
# Every shot is a page of light parchment on the dark desk. The drawings trace themselves in ink, the accents
# are gold and crimson. One warm light from the upper left: it lights the page, the page casts its shadow down-right.
INKT, GOLDT = mix(NIGHT, PANEL, 0.15), mix(GOLDH, NIGHT, 0.32)
PX0, PY0, PW, PH = 70, 250, 880, 1290
def TI(s, y, size, col, a, bold=True): text(cr_, s, TX, y, size, col, a, bold)

class Cam:
    def __init__(s, z=1.0, fx=W/2, fy=H/2): s.z, s.fx, s.fy = z, fx, fy
    def apply(s, cr):
        cr.translate(s.fx, s.fy); cr.scale(s.z, s.z); cr.translate(-s.fx, -s.fy)

def K(t, t0, d=1.2): return seg(t, t0, t0 + d, smooth)      # trace progress
def leader(cr, x0, y0, x1, y1, k, a, col=None):
    """Label pointer: a thin ink line with a dot at the target."""
    trace(cr, lambda c: (c.move_to(x0, y0), c.curve_to(x0, (y0 + y1)/2, x1, (y0 + y1)/2, x1, y1)), k, 3.5, col or INKT, a)
    dot(cr, x1, y1, 7*clamp(k*3 - 2), col or INKT, a)

# ---------- the church engraving (hook, sermon, reprise) ----------
WINX, WINY = 175, 780
PUX, PUY = 270, 1400           # pulpit base
FRX, FRY = PUX, PUY - 0.8*370  # friar head
ROWS = [(560, 1235), (650, 1255), (740, 1235), (830, 1255), (600, 1315), (690, 1330), (780, 1315)]
CBS, CBX, CBY = 1.2, 510, 1480
def cbase(cr): cr.translate(CBX, CBY); cr.scale(CBS, CBS); cr.translate(-CBX, -CBY)
def CB(x, y): return (CBX + (x - CBX)*CBS, CBY + (y - CBY)*CBS)
def church_eng(cr, t, k=1.0, glowk=0.0, wash=0.0, arm=0.3, lean=0.0, stand=0.0, gov=0.0, anger=0.0):
    a = 1.0
    # floor and vaults, traced
    trace(cr, lambda c: (c.move_to(PX0 + 30, 1400), c.line_to(PX0 + PW - 30, 1400)), k, 5, INKT, a)
    for i in range(9):
        x = PX0 + 60 + i*100
        trace(cr, lambda c, x=x: (c.move_to(x, 1400), c.line_to(x + (x - 510)*0.35, 1500)), k, 2.5, mix(DUST, PARCH, 0.2), a)
    for cx in (390, 630, 870):
        def col_(c, cx=cx):
            c.move_to(cx - 18, 1400); c.line_to(cx - 18, 900); c.move_to(cx + 18, 1400); c.line_to(cx + 18, 900)
            c.move_to(cx - 30, 900); c.line_to(cx + 30, 900)
        trace(cr, col_, k, 4, INKT, a)
        if cx < 870: trace(cr, lambda c, cx=cx: c.arc(cx + 120, 900, 120, math.pi, 2*math.pi), k, 4, INKT, a)
    trace(cr, lambda c: (c.move_to(PX0 + 30, 900), c.line_to(390, 900)), k, 4, INKT, a)
    # the window and its light
    def win(c):
        c.move_to(WINX - 50, WINY + 110); c.line_to(WINX - 50, WINY - 20); c.arc(WINX, WINY - 20, 50, math.pi, 2*math.pi); c.line_to(WINX + 50, WINY + 110); c.close_path()
    wc = mix(mix(SEA, PARCH, 0.55), GOLDH, glowk)
    cr.set_source_rgba(*wc, clamp(k*1.5 - 0.5)); win(cr); cr.fill()
    trace(cr, win, k, 5, INKT, a)
    trace(cr, lambda c: (c.move_to(WINX, WINY - 70), c.line_to(WINX, WINY + 110), c.move_to(WINX - 50, WINY + 30), c.line_to(WINX + 50, WINY + 30)), k, 4, INKT, a)
    # ink wash (key moment): the room darkens around the friar
    if wash > 0:
        g = cairo.RadialGradient(FRX + 40, FRY + 60, 120, FRX + 200, FRY, 1100)
        g.add_color_stop_rgba(0, *NIGHT, 0); g.add_color_stop_rgba(0.35, *NIGHT, 0.35*wash); g.add_color_stop_rgba(1, *NIGHT, 0.75*wash)
        cr.set_source(g); cr.rectangle(PX0, PY0, PW, PH); cr.fill()
    # rays from the window to the pulpit
    rk = clamp(k*2 - 1)
    for i in range(5):
        u = i/4
        cr.set_source_rgba(*mix(mix(SEA, PARCH, 0.3), GOLDH, glowk), rk*(0.18 + 0.5*glowk)*(1 - 0.5*abs(u - 0.5)))
        cr.set_line_width(14 + 26*glowk)
        cr.move_to(WINX - 30 + 60*u, WINY + 110); cr.line_to(PUX - 90 + 190*u, PUY - 260); cr.stroke()
    glow(cr, FRX, FRY + 40, 260 + 150*glowk, GOLDH, rk*(0.12 + 0.5*glowk))
    # congregation (dark silhouettes) and pews
    for i, (x, y) in enumerate(ROWS):
        pk = POP(t, 0) if k >= 1 else clamp(k*3 - 1.6 - i*0.08)
        rim = mix(mix(DUST, PARCH, 0.2), CRIMSON, anger) if i else mix(mix(DUST, PARCH, 0.2), GOLDH, gov)
        up = 30*stand; jig = 3*math.sin(t*10 + i)*anger
        ground_shadow(cr, x + 18, y + 98, 40, pk, 0.8, 12)
        lit_person(cr, x, y - up + jig, 0.72, pk, light=(-1, -0.6), hat=(i == 0), col=mix(INKT, PANEL, 0.4 + 0.3*(i % 2)), rim=rim)
        if i == 0: dot(cr, x, y + 46, 9, GOLDH, pk)   # the governor's gold chain
        if anger > 0.05 and i < 4:   # anger marks above the heads
            cr.set_source_rgba(*CRIMSON, anger); cr.set_line_width(5)
            yy = y - 50 - up
            cr.move_to(x - 16, yy); cr.line_to(x - 8, yy - 14); cr.line_to(x, yy); cr.line_to(x + 8, yy - 14); cr.line_to(x + 16, yy); cr.stroke()
    for y0 in (1310, 1395):
        trace(cr, lambda c, y0=y0: (c.move_to(520, y0), c.line_to(900, y0), c.move_to(540, y0), c.line_to(540, y0 + 40 if y0 < 1390 else 1400), c.move_to(880, y0), c.line_to(880, min(1400, y0 + 40))), k, 6, mix(DUST, INKT, 0.5), a)
    # pulpit and friar
    pa = clamp(k*1.6 - 0.6)
    ground_shadow(cr, PUX + 40, PUY + 4, 120, pa, 0.9, 24)
    pulpit(cr, PUX, PUY, 0.8, pa, col=mix(DUST, PARCH, 0.15), rim=INKT)
    friar(cr, FRX, FRY, 0.8, pa, light=(-1, -1), arm=arm, lean=lean, rim=mix(INKT, GOLDH, glowk))
    cr.set_source_rgba(*mix(DUST, PARCH, 0.15), pa)
    cr.move_to(PUX - 76, PUY - 136); cr.line_to(PUX + 76, PUY - 136); cr.line_to(PUX + 88, PUY - 240); cr.line_to(PUX - 88, PUY - 240); cr.close_path(); cr.fill()
    trace(cr, lambda c: (c.move_to(PUX - 76, PUY - 136), c.line_to(PUX + 76, PUY - 136), c.line_to(PUX + 88, PUY - 240), c.line_to(PUX - 88, PUY - 240), c.close_path()), pa, 4, INKT, pa)
    cr.set_source_rgba(*mix(GOLDH, NIGHT, 0.1), pa); cr.set_line_width(6); cr.move_to(PUX - 90, PUY - 240); cr.line_to(PUX + 90, PUY - 240); cr.stroke()

def banner(cr, x, y, w, s, size, a, k=1.0, col=None):
    """A ribbon banner with text (chronicle style), unrolling from the centre with k."""
    if a <= 0.01: return
    ww = w*k; h = size*1.5
    for d in (-1, 1):   # tails
        cr.set_source_rgba(*mix(PARCH, DUST, 0.45), a); ex = x + d*ww/2
        cr.move_to(ex, y - h/2 + 14); cr.line_to(ex + d*70, y - h/2 + 14); cr.line_to(ex + d*45, y + 14 + h/4); cr.line_to(ex + d*70, y + h/2 + 14); cr.line_to(ex, y + h/2 + 14); cr.close_path(); cr.fill()
    cr.set_source_rgba(*mix(PARCH, GOLDH, 0.1), a); cr.rectangle(x - ww/2, y - h/2, ww, h); cr.fill()
    cr.set_source_rgba(*INKT, a); cr.set_line_width(4); cr.rectangle(x - ww/2, y - h/2, ww, h); cr.stroke()
    if k > 0.8: text(cr, s, x, y + size*0.35, size, col or INKT, a*seg(k, 0.8, 1.0))

# ---------- pages ----------
def p_hook(cr, t, reprise=False):
    if not reprise:
        cr.save(); cbase(cr); church_eng(cr, t, k=1.0, glowk=0.15, arm=0.35 + 0.05*math.sin(t*1.7)); cr.restore()
        TI("One question", 390, 112, GOLDT, 1)
        TI("made a king", 480, 74, INKT, ON(t, MK["h1"][0]), False)
        TI("write new laws", 565, 74, INKT, ON(t, AT("h1", "write")), False)
        # a big gold question mark, drawn by the quill over the church
        qk = K(t, 0.6, 1.4)
        cr.save(); cr.translate(760, 760)
        trace(cr, lambda c: (c.arc(0, -40, 70, math.pi*1.1, math.pi*2.35), c.curve_to(30, 40, 0, 50, 0, 90)), 0.999 if t < 0.05 else qk, 18, GOLDH, 1)
        dot(cr, 0, 140, 14, GOLDH, clamp((qk if t >= 0.05 else 1)*3 - 2)); cr.restore()
    else:
        t0 = S("o1") - 0.2; k = K(t, t0, 1.6)
        cr.save(); cbase(cr); church_eng(cr, t, k=k, glowk=0.9*seg(t, S("o1"), E("o1"), smooth), arm=0.6); cr.restore()
        TI("One question", 390, 112, GOLDT, ON(t, S("o1") + 0.1))
        TI("started a fight", 480, 70, INKT, ON(t, MK["o1"][0]), False)
        TI("for human rights", 560, 70, INKT, ON(t, AT("o1", "human")), False)

def p_map(cr, t):
    t0 = S("a1") - 0.1
    MX, MY, MW, MH = 110, 720, 800, 520
    hatch_sea(cr, PX0 + 30, 640, PW - 60, 760, 1, t=t, k=K(t, t0, 1.2))
    # neighbours for context: Cuba (left, cut by the page) and Puerto Rico (right)
    cuba = lambda c: (c.move_to(PX0 - 10, 700), c.curve_to(150, 650, 230, 690, 250, 720), c.curve_to(200, 730, 120, 760, PX0 - 10, 770))
    cr.set_source_rgba(*mix(PARCH, DUST, 0.35), clamp(K(t, t0 + 0.2)*1.5 - 0.5)); cuba(cr); cr.fill(); trace(cr, cuba, K(t, t0 + 0.2), 4, INKT, 1)
    pr = lambda c: (c.save(), c.translate(880, 1180), c.scale(60, 22), c.arc(0, 0, 1, 0, 2*math.pi), c.restore())
    cr.set_source_rgba(*mix(PARCH, DUST, 0.35), clamp(K(t, t0 + 0.4)*1.5 - 0.5)); pr(cr); cr.fill(); trace(cr, pr, K(t, t0 + 0.4), 4, INKT, 1)
    isl = lambda c: [(c.move_to if i == 0 else c.line_to)(MX + px*MW, MY + py*MH) for i, (px, py) in enumerate(HISPANIOLA)] and c.close_path()
    ik = K(t, t0 + 0.1, 1.4)
    cr.set_source_rgba(*mix(PARCH, DUST, 0.3), clamp(ik*1.6 - 0.6)); isl(cr); cr.fill()
    dr = ON(t, MK["a1"][0], 0.6)
    cr.save(); cr.rectangle(MX + 0.39*MW, MY - 20, MW, MH + 40); cr.clip(); cr.set_source_rgba(*mix(GOLDH, PARCH, 0.45), dr); isl(cr); cr.fill(); cr.restore()
    trace(cr, isl, ik, 6, INKT, 1)
    cr.set_source_rgba(*INKT, dr); cr.set_line_width(4); cr.set_dash([12, 10])
    cr.move_to(MX + 0.39*MW, MY + 0.09*MH); cr.line_to(MX + 0.41*MW, MY + 0.79*MH); cr.stroke(); cr.set_dash([])
    text(cr, "Haiti", MX + 0.2*MW, MY + 0.45*MH, 40, mix(INKT, DUST, 0.5), dr, False)
    text(cr, "Dominican Rep.", MX + 0.7*MW, MY + 0.42*MH, 40, INKT, dr, False)
    text(cr, "Hispaniola", MX + 0.48*MW, MY - 10, 52, INKT, ON(t, AT("a1", "Hispaniola")))
    # Santo Domingo: a little city pops on the south coast
    SDX, SDY = MX + 0.64*MW, MY + 0.73*MH
    pk = POP(t, AT("a1", "Santo"))
    if pk > 0.01:
        cr.save(); cr.translate(SDX, SDY); cr.scale(pk, pk)
        for dx, hh in ((-34, 30), (30, 26)):
            cr.set_source_rgba(*PARCH, 1); cr.rectangle(dx - 14, -hh, 28, hh); cr.fill(); cr.set_source_rgba(*INKT, 1); cr.set_line_width(3); cr.rectangle(dx - 14, -hh, 28, hh); cr.stroke()
        cr.set_source_rgba(*GOLDH, 1); cr.rectangle(-14, -56, 28, 56); cr.fill(); cr.move_to(-18, -56); cr.line_to(0, -80); cr.line_to(18, -56); cr.close_path(); cr.fill()
        cr.set_source_rgba(*INKT, 1); cr.set_line_width(3); cr.rectangle(-14, -56, 28, 56); cr.stroke(); cr.move_to(0, -80); cr.line_to(0, -98); cr.move_to(-8, -90); cr.line_to(8, -90); cr.stroke()
        cr.restore()
        cr.set_source_rgba(*GOLDH, clamp(pk)*0.8); cr.set_line_width(5); cr.arc(SDX, SDY - 30, 90*pk + 1, 0, 2*math.pi); cr.stroke()
    compass(cr, 820, 700, 60, 1, k=K(t, t0 + 0.5), rot=0.15*(1 - K(t, t0 + 0.5)))
    ink_ship(cr, 260 + 60*K(t, t0, 4.5), 1330 + 4*math.sin(t*2), 0.55, 1, face=1, k=K(t, t0 + 0.3))
    TI("Santo Domingo", 390, 100, GOLDT, ON(t, AT("a1", "Santo")))
    TI("on the island of Hispaniola", 475, 54, INKT, ON(t, AT("a1", "island")), False)
    TG("today: Dominican Republic", 1475, 54, PARCH, ON(t, MK["a1"][0] + 0.1))

def p_labor(cr, t):
    t0 = S("a2") - 0.1
    sun_rays(cr, 190, 700, 50, 1, k=K(t, t0, 1.0), t=t)
    hill = lambda c: (c.move_to(300, 1330), c.curve_to(380, 830, 760, 820, 880, 1330))
    cr.set_source_rgba(*mix(PARCH, DUST, 0.4), clamp(K(t, t0)*1.5 - 0.5)); hill(cr); cr.close_path(); cr.fill()
    trace(cr, hill, K(t, t0), 6, INKT, 1)
    for i in range(6):   # engraved shading on the hill
        trace(cr, lambda c, i=i: (c.move_to(420 + i*60, 1000 + i*20), c.line_to(400 + i*60, 1080 + i*20)), K(t, t0 + 0.3 + 0.05*i, 0.5), 3, mix(DUST, INKT, 0.4), 1)
    mouth = lambda c: (c.move_to(520, 1330), c.line_to(520, 1200), c.curve_to(520, 1120, 660, 1120, 660, 1200), c.line_to(660, 1330))
    cr.set_source_rgba(*INKT, clamp(K(t, t0 + 0.4)*1.5 - 0.5)); mouth(cr); cr.close_path(); cr.fill()
    trace(cr, lambda c: (c.move_to(505, 1330), c.line_to(505, 1185), c.line_to(675, 1185), c.line_to(675, 1330)), K(t, t0 + 0.5), 12, mix(DUST, INKT, 0.3), 1)
    fields(cr, PX0 + 30, 1390, PW - 60, 3, 1, k=K(t, AT("a2", "fields") - 0.3, 1.2))
    trace(cr, lambda c: (c.move_to(PX0 + 30, 1335), c.line_to(PX0 + PW - 30, 1335)), K(t, t0), 5, INKT, 1)
    # gold in the basket
    for i in range(6): nugget(cr, 610 + (i % 3)*28 - 20, 1312 - (i//3)*16, 14, POP(t, AT("a2", "gold") + 0.05*i))
    pickaxe(cr, 740, 1270, 0.8, POP(t, S("a2") + 0.5), rot=0.5 + 0.1*math.sin(t*5))
    # the overseer with a whip, the workers carrying baskets
    ok = POP(t, AT("a2", "forced"))
    ground_shadow(cr, 200, 1340, 60, ok, 0.8, 16)
    lit_person(cr, 180, 1215, 1.05, ok, hat=True, col=mix(INKT, PANEL, 0.3), rim=PARCH)
    whip(cr, 250, 1240, 0.45, ok, col=INKT, t=t)
    for i in range(4):
        wk = POP(t, AT("a2", "Taino") + 0.08*i)
        w = seg(t, S("a2"), E("a2") + 1, smooth)
        x = 330 + i*70 + 30*w; y = 1245 + (i % 2)*12 + 3*abs(math.sin(t*4 + i))
        ground_shadow(cr, x + 8, y + 86, 30, wk, 0.8, 8)
        lit_person(cr, x, y, 0.66, wk, hat=False, col=mix(SEA, INKT, 0.35), rim=PARCH)
        basket(cr, x + 22, y + 30, 0.33, wk, full=0.4)
    TI("Forced labor", 390, 110, CRIMSON, ON(t, AT("a2", "forced")))
    TI("of the Taíno", 480, 64, INKT, ON(t, AT("a2", "Taino")), False)
    TG("gold mines and fields", 1475, 54, PARCH, ON(t, MK["a2"][0]))

def p_arrival(cr, t):
    t0 = S("a3") - 0.1
    sun_rays(cr, 720, 820, 46, 1, k=K(t, t0, 1.0), t=t, col=mix(GOLDH, CRIMSON, 0.2))
    trace(cr, lambda c: (c.move_to(PX0 + 30, 900), c.line_to(PX0 + PW - 30, 900)), K(t, t0), 4, INKT, 1)
    hatch_sea(cr, PX0 + 30, 940, PW - 60, 420, 1, t=t, k=K(t, t0 + 0.1))
    # the route from Spain (east, off the page on the right), dotted, then the ship on it
    sk = seg(t, S("a3") - 0.2, S("a3") + 1.8, smooth)
    x_s = 990 - 470*sk
    cr.set_source_rgba(*GOLDT, 1); cr.set_line_width(5); cr.set_dash([4, 16]); cr.move_to(PX0 + PW, 1040); cr.curve_to(900, 1060, 800, 1070, x_s + 60, 1080); cr.stroke(); cr.set_dash([])
    sway = 0.05*math.sin((t - S("a3") - 1.8)*4)*math.exp(-max(0, t - S("a3") - 1.8)*1.6) if t > S("a3") + 1.8 else 0
    cr.save(); cr.translate(x_s, 1090 + 4*math.sin(t*2.2)); cr.rotate(sway); ink_ship(cr, 0, 0, 0.9, 1, face=-1, k=K(t, t0, 0.8)); cr.restore()
    # the shore (left) with palms; the friars step off one by one
    shore = lambda c: (c.move_to(PX0, 1180), c.curve_to(250, 1150, 380, 1200, 470, 1290), c.curve_to(540, 1360, 580, 1450, 600, PY0 + PH), c.line_to(PX0, PY0 + PH))
    cr.set_source_rgba(*mix(PARCH, DUST, 0.35), clamp(K(t, t0 + 0.2)*1.5 - 0.5)); shore(cr); cr.close_path(); cr.fill()
    trace(cr, lambda c: (c.move_to(PX0, 1180), c.curve_to(250, 1150, 380, 1200, 470, 1290)), K(t, t0 + 0.2), 5, INKT, 1)
    palm(cr, 130, 1190, 0.9, clamp(K(t, t0 + 0.3)*2 - 1), col=mix(INKT, SEA, 0.2), t=t, lean=0.2)
    for i in range(3):
        tw = AT("a3", "friars") + 0.1*i; k = seg(t, tw, tw + 0.5, rise)
        x = 230 + i*80 - 30*(1 - k); y = 1120 + i*18
        ground_shadow(cr, x + 12, y + 100, 36, k, 0.8, 12)
        friar(cr, x, y, 0.8, clamp(k*1.5), light=(1, -0.6), rim=INKT)
    TI("Dominican friars", 390, 100, INKT, ON(t, AT("a3", "Dominican")))
    TI("arrived in 1510", 480, 70, GOLDT, ON(t, AT("a3", "arrived")), False)
    TG("and they saw it all", 1475, 54, PARCH, ON(t, MK["a3"][0]))

def p_sermon(cr, t):
    t0 = S("s1") - 0.1
    pre = seg(t, KEY - 0.6, KEY - 0.05, smooth)
    fl = seg(t, KEY - 0.05, KEY + 0.5, smooth)*(1 - seg(t, S("r1") - 0.3, S("r1") + 0.3, smooth))
    wash = (0.45*pre + 0.55*fl)*(1 - seg(t, S("r1") - 0.3, S("r1") + 0.3, smooth))
    arm = 0.25 - 0.15*pre + 0.75*seg(t, KEY - 0.05, KEY + 0.45, back) - 0.35*seg(t, S("r1") - 0.3, S("r1") + 0.4, smooth) + 0.4*seg(t, AT("r2", "refused") - 0.2, AT("r2", "refused") + 0.3, back)
    arm += 0.03*math.sin((t - KEY)*5)*math.exp(-max(0, t - KEY - 0.45)*2) if t > KEY + 0.45 else 0
    lean = (0.08*seg(t, S("s3"), S("s3") + 0.5, smooth) - 0.05*pre + 0.1*seg(t, KEY - 0.05, KEY + 0.3, smooth))*(1 - seg(t, S("r1") - 0.3, S("r1") + 0.3, smooth))
    anger = seg(t, S("r1") - 0.15, S("r1") + 0.4, smooth)*(1 - seg(t, S("r2") - 0.2, S("r2") + 0.5, smooth))
    gov = ON(t, AT("s2", "governor"), 0.5)*(1 - seg(t, S("s3") - 0.3, S("s3")))
    z = 1 + 0.05*seg(t, S("s1"), E("s4"), smooth) + 0.40*seg(t, KEY - 0.6, KEY + 1.4, smooth) - 0.45*seg(t, S("r1") - 0.2, S("r1") + 0.9, smooth)
    cam = Cam(z, -218, 982)   # zooming about a point left of the friar brings him towards the centre
    cr.save(); cam.apply(cr); cbase(cr)
    church_eng(cr, t, k=K(t, t0, 1.4), glowk=0.2 + 0.8*fl, wash=wash, arm=arm, lean=lean, stand=anger, gov=gov, anger=anger)
    # labels with pointers
    la = 1 - seg(t, S("s2") - 0.3, S("s2"))
    leader(cr, 470, 740, FRX + 30, FRY - 10, K(t, MK["s1"][0], 0.6), la)
    text(cr, "Montesinos", 560, 725, 46, INKT, la*ON(t, MK["s1"][0]))
    lg = gov
    leader(cr, 640, 1010, ROWS[0][0] + 10, ROWS[0][1] - 30, K(t, AT("s2", "governor"), 0.6), lg, GOLDT)
    la2 = lg*ON(t, AT("s2", "son"))
    cr.set_source_rgba(*mix(PARCH, GOLDH, 0.05), la2); cr.rectangle(490, 948, 300, 58); cr.fill()
    text(cr, "Diego Columbus", 640, 990, 40, GOLDT, la2)
    cr.restore()
    a1 = 1 - seg(t, S("s2") - 0.3, S("s2"))
    TI("Antonio de Montesinos", 390, 66, INKT, a1*ON(t, MK["s1"][0]))
    TG("Dec 21, 1511", 480, 58, GOLDH, a1*ON(t, AT("s1", "December")))
    a2 = seg(t, S("s2") - 0.1, S("s2") + 0.2)*(1 - seg(t, S("s3") - 0.3, S("s3")))
    TI("The governor", 390, 100, GOLDT, a2*ON(t, AT("s2", "governor")))
    TI("Columbus's own son", 480, 60, INKT, a2*ON(t, AT("s2", "son")), False)
    a3 = seg(t, S("s3") - 0.1, S("s3") + 0.2)*(1 - seg(t, S("s4") - 0.2, S("s4") + 0.1))
    TI("You are all", 390, 76, INKT, a3*ON(t, S("s3") + 0.2), False)
    TI("in mortal sin", 490, 104, CRIMSON, a3*ON(t, AT("s3", "mortal")))
    # key: the banner unrolls with the question
    ak = 1 - seg(t, S("r1") - 0.4, S("r1") - 0.1)
    bk = seg(t, KEY - 0.02, KEY + 0.4, smooth)
    banner(cr, TX, 410, 800, "Are these not men?", 82, ak*clamp(bk*3), k=bk)
    TG("Do they not have", 570, 52, PARCH, ak*ON(t, MK["s5"][0]))
    TG("rational souls?", 665, 52, GOLDH, ak*ON(t, AT("s5", "rational")))
    # reaction
    ar = seg(t, S("r1") - 0.1, S("r1") + 0.2)*(1 - seg(t, S("r2") - 0.3, S("r2")))
    TI("Furious", 400, 124, CRIMSON, ar*POP(t, AT("r1", "furious")))
    sb = ar*ON(t, MK["r1"][0] - 0.1)
    if sb > 0:
        cr.set_source_rgba(*PARCH, sb); cr.rectangle(560, 930, 360, 120); cr.fill()
        speech(cr, 740, 990, 360, 120, sb, k=K(t, MK["r1"][0] - 0.1, 0.4))
        text(cr, "Take it back!", 740, 1005, 46, CRIMSON, sb)
    a5 = seg(t, S("r2") - 0.1, S("r2") + 0.2)
    TG("One week later", 480, 58, PARCH, a5*ON(t, S("r2")))
    TI("He refused", 390, 112, GOLDT, a5*POP(t, AT("r2", "refused")))

def p_atlantic(cr, t):
    t0 = S("k1") - 0.1
    hatch_sea(cr, PX0 + 30, 640, PW - 60, 780, 1, t=t, k=K(t, t0, 1.0))
    # Hispaniola, small, lower left; Spain, upper right
    hx_, hy_ = 110, 1200
    isl = lambda c: [(c.move_to if i == 0 else c.line_to)(hx_ + px*240, hy_ + py*150) for i, (px, py) in enumerate(HISPANIOLA)] and c.close_path()
    cr.set_source_rgba(*mix(PARCH, DUST, 0.3), clamp(K(t, t0)*1.5 - 0.5)); isl(cr); cr.fill(); trace(cr, isl, K(t, t0), 4, INKT, 1)
    text(cr, "Hispaniola", 230, 1390, 40, INKT, clamp(K(t, t0)*2 - 1), False)
    spain = lambda c: (c.move_to(PX0 + PW, 650), c.line_to(760, 660), c.curve_to(700, 700, 690, 780, 720, 830), c.curve_to(700, 900, 740, 960, 800, 990), c.line_to(PX0 + PW, 1010))
    cr.set_source_rgba(*mix(PARCH, DUST, 0.3), clamp(K(t, t0 + 0.2)*1.5 - 0.5)); spain(cr); cr.close_path(); cr.fill(); trace(cr, spain, K(t, t0 + 0.2), 5, INKT, 1)
    text(cr, "Spain", 850, 940, 44, INKT, clamp(K(t, t0 + 0.2)*2 - 1))
    # the route arcs across the ocean; the ship follows it (an arc, easing in and out)
    P0, P1, P2 = (330, 1210), (420, 760), (690, 860)
    def bez(u): return ((1-u)**2*P0[0] + 2*(1-u)*u*P1[0] + u*u*P2[0], (1-u)**2*P0[1] + 2*(1-u)*u*P1[1] + u*u*P2[1])
    sk = seg(t, S("k1") + 0.1, MK["k1"][0] + 1.4, smooth)
    cr.set_source_rgba(*GOLDT, 1); cr.set_line_width(5); cr.set_dash([4, 16]); cr.move_to(*P0)
    for i in range(1, 41):
        u = i/40*sk; cr.line_to(*bez(u))
    cr.stroke(); cr.set_dash([])
    bx, by = bez(sk); bx2, by2 = bez(min(1, sk + 0.02))
    cr.save(); cr.translate(bx, by + 4*math.sin(t*2.2)); cr.rotate(0.3*math.atan2(by2 - by, bx2 - bx + 1e-6)); ink_ship(cr, 0, 0, 0.55, 1, face=1, k=K(t, t0, 0.6)); cr.restore()
    # the king on his throne (heavy: rises slowly, settles)
    kk = seg(t, AT("k1", "King") - 0.3, AT("k1", "King") + 0.5, rise)
    if kk > 0:
        ground_shadow(cr, 790, 1290, 90, kk, 0.9, 20)
        throne(cr, 780, 1170, 0.9, kk, k=kk)
        lit_person(cr, 780, 1110 + 20*(1 - kk), 1.15, kk, light=(-1, -0.5), hat=False, col=mix(CRIMSON, INKT, 0.35), rim=INKT)
        crown(cr, 780, 1110 + 20*(1 - kk) - 20, 60, kk)
    TI("King Ferdinand", 390, 100, GOLDT, ON(t, AT("k1", "King")))
    TI("the friar sailed to Spain", 480, 58, INKT, ON(t, MK["k1"][0]), False)

def p_decree(cr, t):
    t0 = S("k2") - 0.1
    fade = seg(t, S("k4") - 0.1, E("k4"), smooth)
    DX, DY, DW, DH = 200, 600, 620, 820
    cam = Cam(1 + 0.06*seg(t, S("k2"), SEAL, smooth), DX + DW*0.78, DY + DH - 100)
    cr.save(); cam.apply(cr)
    dk = K(t, t0, 0.8)
    cr.save(); cr.translate(DX + DW/2, DY + DH/2); cr.rotate(-0.02 - 0.02*fade); cr.translate(-DX - DW/2, -DY - DH/2)
    for k_, al in ((16, 0.12), (8, 0.2)):
        cr.set_source_rgba(*NIGHT, al*dk); cr.rectangle(DX + k_, DY + k_*1.2, DW, DH); cr.fill()
    cr.set_source_rgba(*mix(mix(PARCH, GOLDH, 0.06), DUST, 0.35*fade), dk); cr.rectangle(DX, DY, DW, DH*dk); cr.fill()
    trace(cr, lambda c: c.rectangle(DX + 20, DY + 20, DW - 40, DH - 40), K(t, t0 + 0.2, 1.0), 4, mix(GOLDH, NIGHT, 0.2), 1)
    text(cr, "LAWS OF BURGOS", DX + DW/2, DY + 110, 52, INKT, ON(t, AT("k2", "Laws")))
    cr.set_source_rgba(*CRIMSON, ON(t, AT("k2", "Laws"))); cr.rectangle(DX + 60, DY + 150, 74, 74); cr.fill()   # illuminated initial
    text(cr, "I", DX + 97, DY + 208, 60, PARCH, ON(t, AT("k2", "Laws")))
    for i in range(13):   # the lines of the law, written by the quill
        yy = DY + 170 + i*44; x0 = DX + (150 if i < 2 else 60); ww = (DW - 120 - (x0 - DX - 60))*(0.6 if i % 5 == 4 else 1)
        trace(cr, lambda c, yy=yy, x0=x0, ww=ww: (c.move_to(x0, yy), c.line_to(x0 + ww, yy)), K(t, S("k2") + 0.2 + 0.12*i, 0.35), 5, mix(DUST, INKT, 0.35), 1)
    # the seal: rises (anticipation), falls accelerating, slams with a short shake
    sl = seg(t, SEAL - 0.14, SEAL, fall)
    SX, SY = DX + DW - 130, DY + DH - 120
    if SEAL - 0.5 < t < SEAL:
        lift = seg(t, SEAL - 0.5, SEAL - 0.14, smooth)*(1 - sl)
        dot(cr, SX, SY - 150*lift, 64, CRIMSON, lift*0.9)
    if t >= SEAL:
        shake = 6*math.exp(-(t - SEAL)*14)*math.sin((t - SEAL)*60)
        r = 58*(1 + 0.25*math.exp(-(t - SEAL)*10))
        cr.set_source_rgba(*CRIMSON, 1); cr.new_path()
        for i in range(19):
            ang = i/18*2*math.pi; rr = r*(1 + 0.08*math.sin(i*2.3)); cr.line_to(SX + shake + rr*math.cos(ang), SY + rr*math.sin(ang))
        cr.close_path(); cr.fill()
        crown(cr, SX + shake, SY + 18, 52, 1, col=mix(CRIMSON, NIGHT, 0.4))
    # stains of neglect (k4)
    for i, (sx_, sy_, rr) in enumerate(((320, 900, 70), (640, 1150, 90), (420, 1290, 60))):
        g = cairo.RadialGradient(sx_, sy_, 0, sx_, sy_, rr); g.add_color_stop_rgba(0, *DUST, 0.45*fade*seg(t, S("k4") + 0.2*i, S("k4") + 0.6 + 0.2*i)); g.add_color_stop_rgba(1, *DUST, 0)
        cr.set_source(g); cr.arc(sx_, sy_, rr, 0, 2*math.pi); cr.fill()
    cr.restore(); cr.restore()
    # k3: two badges over the law, each crossed out
    w3 = seg(t, S("k3") - 0.2, S("k3") + 0.2)*(1 - seg(t, S("k4") - 0.3, S("k4")))
    if w3 > 0:
        for (bx, tw) in ((330, WHIP), (690, AT("k3", "dog"))):
            pk = POP(t, tw - 0.2)*w3
            cr.save(); cr.translate(bx, 1060); cr.scale(0.7 + 0.3*pk, 0.7 + 0.3*pk)
            ground_shadow(cr, 10, 170, 150, pk, 1.0, 20)
            cr.set_source_rgba(*PARCH, pk); cr.arc(0, 0, 160, 0, 2*math.pi); cr.fill()
            cr.set_source_rgba(*CRIMSON, pk); cr.set_line_width(14); cr.arc(0, 0, 160, 0, 2*math.pi); cr.stroke()
            if bx == 330: draw_whip(cr, pk, t, seg(t, WHIP - 0.15, WHIP + 0.1, smooth)*(1 - seg(t, WHIP + 0.1, WHIP + 0.6, smooth)))
            else:
                speech(cr, 0, -20, 220, 110, pk, k=1.0)
                text(cr, "dog", 0, 0, 64, INKT, pk)
            sk_ = seg(t, tw + 0.15, tw + 0.45, smooth)
            if sk_ > 0:
                cr.set_source_rgba(*CRIMSON, pk); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND)
                cr.move_to(-113, -113); cr.line_to(-113 + 226*sk_, -113 + 226*sk_); cr.stroke()
            cr.restore()
    # k4: the stamp slams on the fading law
    st = AT("k4", "barely")
    if t > st - 0.35:
        sk_ = seg(t, st - 0.1, st + 0.05, fall); lift = seg(t, st - 0.35, st - 0.1, smooth)
        if t < st - 0.1: stamp(cr, "BARELY OBEYED", TX, 1040 - 60*lift, 72, lift*0.8, k=0.6)
        else: stamp(cr, "BARELY OBEYED", TX, 1040, 72, sk_, k=sk_)
    k2a = 1 - seg(t, S("k3") - 0.3, S("k3"))
    TI("Laws of Burgos", 390, 104, GOLDT, k2a*ON(t, AT("k2", "Laws")))
    TG("Dec 27, 1512", 480, 58, PARCH, k2a*ON(t, AT("k2", "year")))
    k3a = seg(t, S("k3") - 0.1, S("k3") + 0.2)*(1 - seg(t, S("k4") - 0.3, S("k4")))
    TI("No whipping", 390, 104, INKT, k3a*ON(t, WHIP))
    TI("not even \u201cdog\u201d", 485, 70, GOLDT, k3a*ON(t, AT("k3", "dog")), False)
    k4a = seg(t, S("k4") - 0.1, S("k4") + 0.2)
    TI("On the islands", 400, 80, INKT, k4a*ON(t, AT("k4", "islands")), False)

def draw_whip(cr, a, t, lash):
    """Whip icon: a thick handle and a long lash that curls; lash 0..1 straightens it (the crack)."""
    cr.set_source_rgba(*mix(DUST, INKT, 0.3), a); cr.set_line_width(22); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(-90, 90); cr.line_to(-35, 30); cr.stroke()
    cr.set_source_rgba(*INKT, a); cr.set_line_width(9)
    c1 = (20 - 40*lash, -70 + 60*lash); c2 = (110 - 20*lash, 60 - 80*lash); e = (70 + 30*lash, -90 + 40*lash)
    cr.move_to(-35, 30); cr.curve_to(c1[0], c1[1], c2[0], c2[1], e[0], e[1]); cr.stroke()
    cr.set_line_width(4); cr.move_to(*e); cr.line_to(e[0] + 18, e[1] - 18); cr.stroke()

def p_lascasas(cr, t):
    t0 = S("l1") - 0.1
    OX, OY = TX, 960
    a1 = 1 - seg(t, S("l2") - 0.3, S("l2") + 0.1)
    if a1 > 0:
        cam = Cam(1 + 0.08*seg(t, S("l1"), E("l1"), smooth), OX, OY)
        cr.save(); cam.apply(cr)
        glow(cr, OX - 120, OY - 200, 500, GOLDH, 0.18*a1)
        oval_frame(cr, OX, OY, 250, 320, a1, k=K(t, t0, 1.1))
        pk = POP(t, AT("l1", "young"))
        cr.save(); cr.translate(OX, OY); cr.scale(250, 320); cr.arc(0, 0, 0.9, 0, 2*math.pi); cr.restore(); cr.save(); cr.clip()
        lit_person(cr, OX, OY - 110, 2.2, a1*pk, light=(-1, -1), hat=False, col=mix(INKT, PANEL, 0.4), rim=GOLDH)
        cr.restore()
        banner(cr, OX, OY + 360, 640, "Bartolomé de las Casas", 46, a1*ON(t, MK["l1"][0]), k=seg(t, MK["l1"][0] - 0.1, MK["l1"][0] + 0.4, smooth))
        cr.restore()
        TI("A young settler", 390, 66, INKT, a1*ON(t, AT("l1", "young")), False)
    a2 = seg(t, S("l2") - 0.3, S("l2"))
    if a2 > 0:
        op = seg(t, AT("l2", "gave") - 0.1, AT("l2", "gave") + 0.4, back)
        dr = seg(t, AT("l2", "workers") - 0.1, AT("l2", "workers") + 0.45, fall)
        sa = a2*(1 - seg(t, MK["l2"][0] - 0.2, MK["l2"][0] + 0.2))
        yy = 860 + 360*dr
        ground_shadow(cr, TX + 20, 1300, 200*(0.6 + 0.4*dr), sa, 1.4 - 0.5*dr, 10)
        chain(cr, TX - 120, yy + 60, TX + 120, yy + 60, sa, sag=50, col=INKT)
        shackle(cr, TX - 140, yy, 80, sa, col=INKT, open_=op); shackle(cr, TX + 140, yy, 80, sa, col=INKT, open_=op)
        bk = seg(t, MK["l2"][0] - 0.1, MK["l2"][0] + 0.6, rise)
        ground_shadow(cr, TX + 20, 1150, 260, a2*bk, 1.0, 10)
        book_quill(cr, TX - 20, 1010 + 40*(1 - bk), 2.0, a2*bk)
        # a long arrow: the rest of his life
        trace(cr, lambda c: (c.move_to(PX0 + 90, 1330), c.line_to(PX0 + PW - 90, 1330)), K(t, AT("l2", "rest"), 1.4), 8, GOLDT, a2)
        ek = clamp(K(t, AT("l2", "rest"), 1.4)*4 - 3)
        cr.set_source_rgba(*GOLDT, a2*ek); cr.move_to(PX0 + PW - 60, 1330); cr.line_to(PX0 + PW - 100, 1305); cr.line_to(PX0 + PW - 100, 1355); cr.close_path(); cr.fill()
        TI("He gave up", 390, 96, INKT, a2*ON(t, AT("l2", "gave")))
        TI("his own native workers", 480, 60, INKT, a2*ON(t, AT("l2", "native")), False)
        TG("and defended them for life", 1475, 52, GOLDH, a2*ON(t, AT("l2", "defending")))

def p_question(cr, t):
    TI("Would you", 390, 104, INKT, ON(t, S("o2")))
    TI("have dared?", 500, 104, GOLDT, ON(t, AT("o2", "dared")))
    pk = POP(t, S("o2") + 0.2)
    oval_frame(cr, TX, 960, 230, 290, pk, k=K(t, S("o2") + 0.1, 0.9))
    cr.save(); cr.translate(TX, 960); cr.scale(230, 290); cr.arc(0, 0, 0.9, 0, 2*math.pi); cr.restore(); cr.save(); cr.clip()
    for i in range(5):
        u = i/4; cr.set_source_rgba(*GOLDH, 0.25*pk); cr.set_line_width(22); cr.move_to(TX - 200 + 60*u, 700); cr.line_to(TX - 60 + 100*u, 1080); cr.stroke()
    glow(cr, TX, 960, 260, GOLDH, 0.3*pk)
    pulpit(cr, TX, 1240, 0.9, pk, col=mix(DUST, PARCH, 0.15), rim=INKT)
    friar(cr, TX, 1240 - 0.9*370, 0.9, pk, arm=0.85, rim=INKT)
    cr.set_source_rgba(*mix(DUST, PARCH, 0.15), pk); cr.move_to(TX - 86, 1240 - 153); cr.line_to(TX + 86, 1240 - 153); cr.line_to(TX + 99, 1240 - 270); cr.line_to(TX - 99, 1240 - 270); cr.close_path(); cr.fill()
    cr.set_source_rgba(*INKT, pk); cr.set_line_width(4); cr.move_to(TX - 86, 1240 - 153); cr.line_to(TX + 86, 1240 - 153); cr.line_to(TX + 99, 1240 - 270); cr.line_to(TX - 99, 1240 - 270); cr.close_path(); cr.stroke()
    cr.restore()
    TG("Tell us in the comments", 1460, 54, GOLDH, ON(t, E("o2") + 0.55))

def p_follow(cr, t):
    hk = POP(t, AT("o3", "Like")); pk2 = POP(t, AT("o3", "follow"))
    ground_shadow(cr, TX - 120, 920, 120*hk + 1, hk, 1.0, 10); ground_shadow(cr, TX + 140, 920, 110*pk2 + 1, pk2, 1.0, 10)
    heart(cr, TX - 130, 780, 120*hk + 1, hk)
    dot(cr, TX + 130, 780, 105*pk2 + 1, GOLDH, pk2)
    cr.set_source_rgba(*INKT, pk2); cr.set_line_width(22); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if pk2 > 0.05:
        r = 50*pk2; cr.move_to(TX + 130 - r, 780); cr.line_to(TX + 130 + r, 780); cr.move_to(TX + 130, 780 - r); cr.line_to(TX + 130, 780 + r); cr.stroke()
    TI("Like and follow", 1070, 96, GOLDT, ON(t, AT("o3", "Like")))
    TI("for more history", 1170, 62, INKT, ON(t, AT("o3", "more")), False)
    # a quill signs the page
    trace(cr, lambda c: (c.move_to(330, 1320), c.curve_to(400, 1260, 460, 1380, 530, 1310), c.curve_to(580, 1270, 640, 1350, 700, 1300)), K(t, AT("o3", "more"), 0.9), 5, INKT, 1)

def heart(cr, x, y, r, a, col=None):
    if a <= 0.01: return
    col = col or CRIMSON
    cr.set_source_rgba(*col, a); cr.new_path()
    cr.move_to(x, y + r*0.9)
    cr.curve_to(x - r*1.4, y - r*0.1, x - r*0.7, y - r*1.1, x, y - r*0.45)
    cr.curve_to(x + r*0.7, y - r*1.1, x + r*1.4, y - r*0.1, x, y + r*0.9); cr.close_path(); cr.fill()

# page schedule: (draw, comes in, goes out)
PAGES = [
    (lambda cr, t: p_hook(cr, t), -9, S("a1") - 0.45),
    (p_map, S("a1") - 0.45, S("a2") - 0.45),
    (p_labor, S("a2") - 0.45, S("a3") - 0.45),
    (p_arrival, S("a3") - 0.45, S("s1") - 0.45),
    (p_sermon, S("s1") - 0.45, S("k1") - 0.45),
    (p_atlantic, S("k1") - 0.45, S("k2") - 0.45),
    (p_decree, S("k2") - 0.45, S("l1") - 0.45),
    (p_lascasas, S("l1") - 0.45, S("o1") - 0.45),
    (lambda cr, t: p_hook(cr, t, reprise=True), S("o1") - 0.45, S("o2") - 0.45),
    (p_question, S("o2") - 0.45, S("o3") - 0.45),
    (p_follow, S("o3") - 0.45, 999),
]
TIN = 0.55
def page(cr, t, draw, tin, tout):
    """Slide a page in from the right (heavy: slow start, soft stop) and out to the left (it lifts first)."""
    if t < tin or t > tout + 0.6: return
    kin = seg(t, tin, tin + TIN, smooth) if tin > 0 else 1.0
    lift = seg(t, tout - 0.15, tout, smooth)
    kout = seg(t, tout, tout + 0.55, smooth)
    dx = 1100*(1 - kin) - 1150*kout
    rot = 0.05*(1 - kin) - 0.04*kout
    sc = 1 + 0.012*lift*(1 - kout)
    cr.save(); cr.translate(W/2 + dx, H/2); cr.rotate(rot); cr.scale(sc, sc); cr.translate(-W/2, -H/2)
    sheet(cr, PX0, PY0, PW, PH, 1.0)
    cr.save(); cr.rectangle(PX0 + 4, PY0 + 4, PW - 8, PH - 8); cr.clip()   # every drawing stays inside its page
    draw(cr, t)
    cr.restore(); cr.restore()

def frame(cr, t):
    global cr_
    cr_ = cr
    cr.set_source_rgb(*NIGHT); cr.paint()
    glow(cr, 160, 200, 1400, mix(GOLDH, PANEL, 0.5), 0.10)   # the lamp on the desk, upper left
    for draw, tin, tout in PAGES: page(cr, t, draw, tin, tout)
    fe = seg(t, DUR - 0.6, DUR - 0.05)
    if fe > 0: cr.set_source_rgba(*NIGHT, fe); cr.paint()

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
