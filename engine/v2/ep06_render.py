import sys, json, math, subprocess, re
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx, mix
sys.argv = _argv
from hist_art import (canoe, caravel, tag, waves, sky, glow, ground_shadow, lit_person, palm, basket, cross_mark,
                      antilles, trunk, hammock, hurricane, barbacoa, tabaco_pipe, smoke_puff, tooth, helix, old_book, stamp, mine_mouth)
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep06"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; MK = D.get("marks", {})
def S(k): return CU[k][0]
def E(k): return CU[k][1]
DUR = round(E("o3") + 1.5, 2)   # room to read the last line, under 90 s
sys.path.insert(0, EP); from script import L as _L; TXT = dict(_L)
import script as _sc; PIPE = getattr(_sc, 'PIPE', {})
_NUM = {"2018": "twenty eighteen"}
def _spoken(x): return re.sub(r"\d+", lambda m: _NUM.get(m.group(0), "x"*4*len(m.group(0))), x.replace("[", "").replace("]", ""))
FIX = {}
def AT(cid, word): return _at(cid, word) + FIX.get((cid, word), 0.0)
def _at(cid, word):
    """Estimated time the word is spoken in cue cid (by its share of the spoken text of its part)."""
    parts = TXT[cid].split("|"); starts = [S(cid)] + MK.get(cid, []); ends = [m - PIPE.get(cid, 0.15 if getattr(_sc, "MARKS_ONLY", False) else 0.4) for m in MK.get(cid, [])] + [E(cid)]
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

KEY = S("c6") - 0.1          # the tooth flares: "It proved those books wrong"
STAMP = AT("c4", "extinct")   # the EXTINCT stamp slams onto the book

class Cam:
    def __init__(s, z=1.0, fx=W/2, fy=H/2): s.z, s.fx, s.fy = z, fx, fy
    def apply(s, cr, depth=1.0):
        z = 1 + (s.z - 1)*depth
        cr.translate(s.fx, s.fy); cr.scale(z, z); cr.translate(-s.fx, -s.fy)

def sun_sea(cr, t, cam, a=1.0, sun=(800, 980), warm=1.0):
    """Dusk sea. One light: a low sun on the right horizon. Sky, sea and glare all from it."""
    cr.save(); cam.apply(cr, 0.3)
    sky(cr, mix(NIGHT, PANEL, 0.7), mix(mix(PANEL, GOLDH, 0.45*warm), CRIMSON, 0.15*warm), 0, 1000, a)
    glow(cr, sun[0], sun[1], 520, GOLDH, 0.35*a*warm)
    cr.set_source_rgba(*mix(GOLDH, PARCH, 0.4), a); cr.arc(sun[0], sun[1], 70, math.pi, 2*math.pi); cr.fill()
    # a distant island on the horizon, duller than everything in front
    cr.set_source_rgba(*mix(PANEL, NIGHT, 0.3), a); cr.move_to(-20, 1002); cr.curve_to(80, 930, 260, 925, 380, 1002); cr.close_path(); cr.fill()
    cr.restore()
    cr.save(); cam.apply(cr, 0.6)
    sky(cr, mix(SEA, NIGHT, 0.35), mix(SEA, NIGHT, 0.85), 1000, 1990, a)
    for k in range(9):   # glare path from the sun
        yy = 1012 + k*26; ww = 80 + k*36
        cr.set_source_rgba(*GOLDH, a*0.30*(1 - k/10)*warm); cr.rectangle(sun[0] - ww/2 + 10*math.sin(t*2 + k), yy, ww, 5); cr.fill()
    waves(cr, 1090, a*0.6, t)
    cr.restore()

# ---------------- h: the hook ----------------
def scene_hook(cr, t):
    out = 1 - seg(t, S("a1") - 0.5, S("a1") - 0.1)
    if out <= 0: return
    cam = Cam(1 + 0.06*seg(t, 0, S("a1"), smooth), 520, 1180)
    sun_sea(cr, t, cam, out)
    cr.save(); cam.apply(cr)
    bob = 7*math.sin(t*2.1)
    cx = 430 + 40*seg(t, 0, S("a1"), smooth)
    cr.set_source_rgba(*GOLDH, 0.18*out)   # the canoe's reflection of the sun, under it
    cr.save(); cr.translate(cx, 1300); cr.scale(260, 18); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    canoe(cr, cx, 1270 + bob, 2.7, out, rowers=2, col=mix(NIGHT, PANEL, 0.25))
    cr.restore()
    cr.save(); cam.apply(cr, 1.3)   # foreground palm: moves more than the sea
    palm(cr, 1010, 1820, 1.35, out, col=mix(NIGHT, PANEL, 0.15), t=t, lean=-0.3)
    cr.restore()
    cr.set_source_rgba(*NIGHT, 0.35*out); cr.rectangle(0, 0, W, 900); cr.fill()   # sky behind the text calmer
    # frame 0 fully drawn: no fade-in on the hook
    h1 = 1 - seg(t, S("h2") - 0.4, S("h2") - 0.1)
    T("You speak Taíno", 380, 96, PARCH, h1*out)
    T("every day", 490, 110, GOLDH, h1*out)
    # h2: the five words pop as each is said, staggered down the column
    starts = [S("h2")] + MK["h2"]
    for i, (w, tw) in enumerate(zip(("Hurricane", "Canoe", "Hammock", "Barbecue", "Tobacco"), starts)):
        k = POP(t, tw + 0.05)
        cr.save(); cr.translate(TX, 330 + i*112); cr.scale(0.6 + 0.4*k, 0.6 + 0.4*k)
        ch = 1 - seg(t, MK["h3"][0] - 0.25, MK["h3"][0] + 0.05)   # the words give way to the answer
        tag(cr, w, 0, 0, 70, GOLDH if i == 0 else PARCH, clamp(k)*out*ch); cr.restore()
    # h3: "...then you do." The answer pops in gold after a small dip (anticipation)
    ta = MK["h3"][0]
    dk = seg(t, ta - 0.25, ta - 0.05, smooth)*(1 - seg(t, ta - 0.05, ta + 0.1))
    pk = POP(t, ta + 0.05)
    cr.save(); cr.translate(TX, 560); s_ = (0.92 - 0.05*dk) + 0.08*pk; cr.scale(s_, s_)
    text(cr, "Then you do", 0, 0, 120, GOLDH, clamp(pk)*out); cr.restore()

# ---------------- a: where they lived, who they met ----------------
MX, MY, MW, MH = 70, 700, 880, 560
def scene_map(cr, t):
    al = seg(t, S("a1") - 0.3, S("a1") + 0.2)*(1 - seg(t, S("w1") - 0.5, S("w1") - 0.1))
    if al <= 0: return
    z = 1 + 0.10*seg(t, S("a2"), MK["a2"][0] + 0.8, smooth)
    cam = Cam(z, MX + 0.55*MW, MY + 0.15*MH)
    sky(cr, mix(NIGHT, PANEL, 0.4), NIGHT, 0, H, al)
    glow(cr, 200, 600, 900, GOLDH, 0.08*al)
    cr.save(); cam.apply(cr, 0.5)
    sky(cr, mix(SEA, NIGHT, 0.55), mix(SEA, NIGHT, 0.8), MY - 80, MY + MH + 80, al)
    cr.restore()
    cr.save(); cam.apply(cr)
    k = seg(t, AT("a1", "islands") - 0.4, AT("a1", "islands") + 0.5)
    antilles(cr, MX, MY, MW, MH, al, col=DUST, hi=mix(GOLDH, DUST, 0.25), k=k)
    a1 = al*(1 - seg(t, S("a2") - 0.3, S("a2")))
    text(cr, "Cuba", MX + 0.30*MW, MY + 0.55*MH, 46, PARCH, a1*ON(t, MK["a1"][0] + 0.15))
    text(cr, "Puerto Rico", MX + 0.86*MW, MY + 0.70*MH, 46, PARCH, a1*ON(t, AT("a1", "Puerto")))
    # a2: Columbus's ship sails in from the north-east and stops softly by the Bahamas; sails keep swaying
    a2 = al*seg(t, S("a2") - 0.2, S("a2") + 0.2)
    sk = seg(t, S("a2") - 0.1, MK["a2"][0] + 0.2, smooth)
    sx, sy = 1150 - (1150 - (MX + 0.72*MW))*sk, MY - 160 + (0.16*MH + 140)*sk
    caravel(cr, sx, sy - 30 + 4*math.sin(t*2.4), 0.55, a2, kind="nao", flag=True)
    rk = POP(t, MK["a2"][0])
    cr.set_source_rgba(*GOLDH, a2*rk*0.9); cr.set_line_width(5); cr.arc(MX + 0.52*MW, MY + 0.14*MH, 120*rk + 1, 0, 2*math.pi); cr.stroke()
    cr.restore()
    T("The Taíno", 380, 120, GOLDH, a1*ON(t, AT("a1", "lived")))
    T("first met Columbus", 380, 80, PARCH, a2*ON(t, AT("a2", "Columbus")))
    TG("Bahamas, Oct 1492", 1470, 64, GOLDH, a2*ON(t, MK["a2"][0] + 0.1))

# ---------------- w: the words, one card each ----------------
CX0, CY0, CWD, CHT = 90, 640, 760, 760
CARDS = ["w1", "w2", "w3", "w4", "w5", "w6"]
def card_alpha(t, cid):
    i = CARDS.index(cid)
    st = S(cid) - 0.35
    en = S(CARDS[i + 1]) - 0.35 if i + 1 < len(CARDS) else S("c2") - 0.5
    return st, en
def card(cr, t, cid, draw, title, sub, tags):
    """Slide the card in (heavy: slow start, soft stop), draw its object, slide it out to the left."""
    st, en = card_alpha(t, cid)
    if not (st - 0.05 <= t <= en + 0.45): return
    kin = seg(t, st, st + 0.5, smooth); kout = seg(t, en, en + 0.45, smooth)
    dx = 900*(1 - kin) - 1000*kout
    a = clamp(kin*1.2)*(1 - kout)
    if a <= 0: return
    cr.save(); cr.translate(dx, 0)
    ground_shadow(cr, CX0 + CWD/2 + 30, CY0 + CHT + 10, 330, a, 1.1, 20)
    rbar(cr, CX0, CY0, CWD, CHT, PANEL, a)
    cr.save(); cr.rectangle(CX0, CY0, CWD, CHT); cr.clip()   # every drawing stays inside its card
    glow(cr, CX0 + 120, CY0 + 80, 700, GOLDH, 0.12*a)           # one lamp, upper left of the card
    draw(cr, t, a)
    cr.restore(); cr.restore()
    T(title, 370, 100, PARCH, a)
    if sub: T(sub[0], 480, 78, GOLDH, a*ON(t, sub[1]))
    for s, tw, tw2 in tags:
        TG(s, 1490, 58, PARCH, a*ON(t, tw)*(1 - ON(t, tw2)))

def d_canoe(cr, t, a):
    cx, cy = CX0 + CWD/2, CY0 + 470
    tc = MK["w1"][1]
    cv = seg(t, tc - 0.2, tc + 0.9, smooth)
    sky(cr, mix(SEA, PANEL, 0.5), mix(SEA, NIGHT, 0.6), CY0 + 520, CY0 + CHT, a*cv)
    waves(cr, CY0 + 560, a*cv, t)
    lift = -40*cv; bob = 5*math.sin(t*2.2)*cv
    ground_shadow(cr, cx + 20, cy + 70, 200, a*(1 - cv), 0.9, 15)
    trunk(cr, cx, cy + 60 + lift + bob, 1.6, a, carve=cv, col=mix(DUST, GOLDH, 0.25))
def d_dict(cr, t, a):
    cx, cy = CX0 + CWD/2, CY0 + 400
    ok = seg(t, S("w2") - 0.2, S("w2") + 0.4, smooth)
    for d in (-1, 1):   # open book, two pages
        cr.set_source_rgba(*PARCH, a); cr.new_path()
        cr.move_to(cx, cy - 230); cr.curve_to(cx + d*90, cy - 255, cx + d*220, cy - 255, cx + d*330*ok, cy - 235)
        cr.line_to(cx + d*330*ok, cy + 230); cr.curve_to(cx + d*220, cy + 210, cx + d*90, cy + 210, cx, cy + 235); cr.close_path(); cr.fill()
    cr.set_source_rgba(*DUST, a*ok); cr.set_line_width(4)
    for r in range(7):
        yy = cy - 170 + r*55
        for d in (-1, 1):
            if d == 1 and r == 3: continue
            cr.move_to(cx + d*40, yy); cr.line_to(cx + d*(40 + 250*(0.6 + 0.4*((r*7) % 3)/2)), yy); cr.stroke()
    hk = POP(t, MK["w2"][0])
    cr.set_source_rgba(*GOLDH, a*0.45*hk); cr.rectangle(cx + 30, cy - 34, 270, 62); cr.fill()
    text(cr, "canoa", cx + 165, cy + 12, 50, NIGHT, a*ok)
def d_hammock(cr, t, a):
    cx, cy = CX0 + CWD/2, CY0 + 420
    k = seg(t, S("w3") - 0.2, S("w3") + 0.5, smooth)
    sw = 40*math.sin((t - S("w3"))*2.0)*math.exp(-max(0, t - S("w3") - 0.5)*0.4)*k   # it keeps swinging and settles
    for px in (cx - 280, cx + 280): ground_shadow(cr, px, CY0 + 690, 60, a, 0.8, 10)
    ground_shadow(cr, cx + sw*0.6, CY0 + 690, 200, a*0.7, 1.2, 10)
    hammock(cr, cx, cy, 560, a, t=t, col=mix(PARCH, GOLDH, 0.2), swing=sw)
def d_storm(cr, t, a):
    cx, cy = CX0 + CWD/2, CY0 + 380
    k = seg(t, S("w4") - 0.2, S("w4") + 0.8, smooth)
    sky(cr, mix(SEA, NIGHT, 0.4), mix(SEA, NIGHT, 0.8), CY0, CY0 + CHT, a*k*0.8)
    hurricane(cr, cx, cy, 300*(0.5 + 0.5*k), a*k, t=t, spin=1.0 + 0.6*k)
    gk = POP(t, MK["w4"][0])
    cr.set_source_rgba(*GOLDH, a*gk); cr.set_line_width(10); cr.set_line_join(cairo.LINE_JOIN_ROUND)   # the storm god's lightning
    cr.move_to(cx + 190, cy + 140); cr.line_to(cx + 150, cy + 250); cr.line_to(cx + 200, cy + 250); cr.line_to(cx + 150, cy + 360); cr.stroke()
def d_barb(cr, t, a):
    cx, cy = CX0 + CWD/2, CY0 + 360
    h = seg(t, MK["w5"][0], MK["w5"][0] + 0.8, smooth)
    for i, px in enumerate((-150, -60, 60, 150)): ground_shadow(cr, cx + px*1.4, CY0 + 610, 40, a, 0.7, 8)
    glow(cr, cx, CY0 + 590, 260, CRIMSON, 0.25*a*h)
    # sticks land one by one (light: quick with a bounce)
    k = POP(t, S("w5") + 0.1)
    barbacoa(cr, cx, cy - 30*(1 - k), 1.4, a*clamp(k*2), heat=h, t=t)
def d_pipe(cr, t, a):
    cx, cy = CX0 + CWD/2, CY0 + 420
    k = POP(t, S("w6") + 0.2)
    tabaco_pipe(cr, cx, cy + 40*(1 - k), 1.5, a*clamp(k*2))
    t0 = MK["w6"][0]
    for i in range(8):
        for d in (-1, 1):
            age = ((t - t0 - i*0.35) % 2.8)/2.8 if t > t0 + i*0.35 else -1
            smoke_puff(cr, cx + d*80, cy - 160, age, a)

def scene_words(cr, t):
    if not (S("w1") - 0.5 <= t < S("c2")): return
    sky(cr, mix(NIGHT, PANEL, 0.35), NIGHT, 0, H)
    card(cr, t, "w1", d_canoe, "Canoe", ("from canoa", MK["w1"][0]),
         [("Columbus, Oct 26, 1492", S("w1") + 0.3, MK["w1"][0] + 0.2), ("one tree trunk", MK["w1"][1] + 0.2, 99)])
    card(cr, t, "w2", d_dict, "1st American word", None, [("Spanish dictionary", MK["w2"][0], 99)])
    card(cr, t, "w3", d_hammock, "Hammock", ("from hamaca", AT("w3", "hamaca")), [("cotton nets", MK["w3"][0], 99)])
    card(cr, t, "w4", d_storm, "Hurricane", ("from huracán", AT("w4", "huracan")), [("god of storms", MK["w4"][0], 99)])
    card(cr, t, "w5", d_barb, "Barbecue", ("from barbacoa", AT("w5", "barbacoa")), [("wooden frame", MK["w5"][0], 99)])
    card(cr, t, "w6", d_pipe, "Tobacco", ("from tabaco?", AT("w6", "tabaco")), [("a smoke tube", MK["w6"][0], 99)])

# ---------------- c: the price, the book, the tooth ----------------
def scene_dark(cr, t):
    al = seg(t, S("c2") - 0.4, S("c2") + 0.1)*(1 - seg(t, S("o1") - 0.5, S("o1") - 0.1))
    if al <= 0: return
    # c2 + c3: the mine. Cold, dim light; the figures fade one by one
    a23 = al*(1 - seg(t, S("c4") - 0.4, S("c4") - 0.05))
    if a23 > 0:
        cam = Cam(1 + 0.08*seg(t, S("c2"), E("c3") + 0.5, smooth), 470, 1250)
        dim = seg(t, S("c3"), E("c3"), smooth)
        sky(cr, mix(NIGHT, PANEL, 0.5 - 0.3*dim), NIGHT, 0, H, a23)
        glow(cr, 160, 500, 800, mix(DUST, CRIMSON, 0.4), (0.12 - 0.06*dim)*a23)
        cr.save(); cam.apply(cr, 0.5); mine_mouth(cr, 640, 1330, 640, a23); cr.restore()
        cr.save(); cam.apply(cr)
        sky(cr, mix(PANEL, NIGHT, 0.3), NIGHT, 1330, 1990, a23)
        # the overseer (crimson hat) stays; the workers walk towards the mine with baskets
        ground_shadow(cr, 160, 1470, 70, a23, 0.8, 20)
        lit_person(cr, 140, 1340, 1.2, a23, hat=True, col=mix(NIGHT, PANEL, 0.5), rim=mix(DUST, PARCH, 0.4))
        for i in range(8):
            die = seg(t, S("c3") + 0.6 + 0.45*i, S("c3") + 1.0 + 0.45*i, smooth) if i not in (3, 6) else 0.0
            w = seg(t, S("c2") - 0.2 + 0.08*i, S("c2") + 3.5 + 0.08*i, smooth)
            x = 300 + i*80 + 40*w; y = 1400 + (i % 2)*40 + 3*abs(math.sin(t*4 + i))*(1 - dim)
            aa = a23*(1 - die)
            ground_shadow(cr, x + 10, y + 82, 36, aa, 0.8, 10)
            lit_person(cr, x, y, 0.65, aa, hat=False, col=mix(SEA, NIGHT, 0.55), rim=mix(DUST, CRIMSON, 0.3))
            basket(cr, x + 22, y + 30, 0.35, aa, full=0.4)
        cr.restore()
        c2 = a23*(1 - seg(t, S("c3") - 0.3, S("c3")))
        T("Forced labor", 380, 110, CRIMSON, c2*ON(t, AT("c2", "forced")))
        T("gold mines and fields", 480, 58, PARCH, c2*ON(t, AT("c2", "gold")), False)
        c3 = a23*seg(t, S("c3") - 0.1, S("c3") + 0.2)
        T("Within 30 years", 380, 84, PARCH, c3, False)
        T("most had died", 490, 100, CRIMSON, c3*ON(t, AT("c3", "died")))
    # c4: the old book, EXTINCT slams on (anticipation: the stamp lifts first)
    a4 = al*seg(t, S("c4") - 0.3, S("c4"))*(1 - seg(t, S("c5") - 0.4, S("c5") - 0.05))
    if a4 > 0:
        sky(cr, mix(NIGHT, PANEL, 0.5), NIGHT, 0, H, a4)
        glow(cr, 250, 700, 700, GOLDH, 0.10*a4)
        ground_shadow(cr, TX + 30, 1300, 260, a4, 1.0, 20)
        old_book(cr, TX, 1000, 1.25, a4)
        sk = seg(t, STAMP - 0.12, STAMP, fall)      # falls, accelerating
        lift = seg(t, STAMP - 0.45, STAMP - 0.12, smooth)
        if t > STAMP - 0.12:
            shake = 6*math.exp(-(t - STAMP)*14)*math.sin((t - STAMP)*60) if t > STAMP else 0
            cr.save(); cr.translate(shake, 0); stamp(cr, "EXTINCT", TX, 1000, 92, a4*sk, k=sk); cr.restore()
        else:
            stamp(cr, "EXTINCT", TX, 1000 - 90*lift, 92, a4*lift*0.9, k=0.6)   # anticipation: it rises before it falls
        T("For centuries", 380, 96, PARCH, a4*ON(t, S("c4")))
        T("books said:", 480, 64, DUST, a4*ON(t, AT("c4", "books")), False)
    # c5 - c7: the cave. Dim light from the cave mouth (upper left), then the tooth flares gold at KEY
    a5 = al*seg(t, S("c5") - 0.3, S("c5"))
    if a5 > 0:
        fl = seg(t, KEY, KEY + 0.6, smooth)           # the flare
        pre = seg(t, KEY - 0.35, KEY, smooth)*(1 - fl)  # anticipation: the tooth dims and shrinks
        zin = 0.22*seg(t, S("c5"), KEY, smooth)
        zout = 0.30*seg(t, S("c7") - 0.2, E("c7") + 0.6, smooth)
        tx_, ty_ = 300, 1350
        cam = Cam(1 + zin - zout, tx_, ty_)
        sky(cr, mix(NIGHT, PANEL, 0.3 + 0.3*fl), NIGHT, 0, H, a5)
        cr.save(); cam.apply(cr, 0.5)
        # cave walls: a dark arch; rim light changes from cold (mouth) to gold (tooth)
        wall = mix(mix(NIGHT, PANEL, 0.6), mix(PANEL, GOLDH, 0.18), fl)
        cr.set_source_rgba(*wall, a5); cr.rectangle(-300, -300, W + 600, H + 600); cr.fill()
        # the cave mouth, upper left: night sky seen from inside (the cold light source before the flare)
        cr.save(); cr.translate(150, 760); cr.scale(170, 140)
        g = cairo.RadialGradient(0, 0, 0.2, 0, 0, 1); g.add_color_stop_rgba(0, *mix(SEA, PARCH, 0.25), a5*(1 - 0.5*fl)); g.add_color_stop_rgba(1, *mix(SEA, NIGHT, 0.4), a5*(1 - 0.5*fl))
        cr.set_source(g); cr.arc(0, 0, 1, 0, 2*math.pi); cr.fill()
        cr.set_source_rgba(*mix(NIGHT, PANEL, 0.2), a5); cr.set_line_width(0.16); cr.new_path()
        for i in range(25):
            ang = i/24*2*math.pi; rr = 1.02 + 0.06*math.sin(i*2.7)
            cr.line_to(rr*math.cos(ang), rr*math.sin(ang))
        cr.close_path(); cr.stroke(); cr.restore()
        # beam of light from the mouth down to the floor
        cr.set_source_rgba(*mix(SEA, PARCH, 0.4), 0.07*a5*(1 - fl)); cr.move_to(40, 840); cr.line_to(260, 820); cr.line_to(470, 1480); cr.line_to(130, 1480); cr.close_path(); cr.fill()
        cr.restore()
        glow(cr, 150, 760, 500, mix(SEA, PARCH, 0.3), 0.14*a5*(1 - fl))
        cr.save(); cam.apply(cr)
        cr.save(); cr.translate(-700, 0); sky(cr, mix(PANEL, mix(PANEL, GOLDH, 0.25), fl), NIGHT, 1420, 2400, a5, W=2500); cr.restore()
        glow(cr, tx_, ty_, 260 + 700*fl, GOLDH, a5*(0.10 + 0.45*fl))
        ground_shadow(cr, tx_ + 20 - 30*(1 - fl), ty_ + 80, 70, a5, 0.8 + 0.5*fl, 10)
        tooth(cr, tx_, ty_, 0.9*(1 - 0.08*pre) + 0.12*fl, a5, col=mix(mix(DUST, PARCH, 0.5), GOLDH, fl))
        # the helix: unrolls from the tooth after the flare, to the living people on the right
        hk = seg(t, KEY + 0.3, S("c7") + 1.6, smooth)
        helix(cr, tx_ + 60, ty_ - 40, 1400, 1100, a5*fl, k=hk, t=t, amp=34, turns=7)
        cr.restore()
        # c7: the camera pulls back and reveals living Puerto Ricans, each lit as the helix reaches them
        a7 = a5*seg(t, S("c7") - 0.2, S("c7") + 0.3)
        for i in range(4):
            tw = AT("c7", "carry") + 0.1*i
            k = POP(t, tw)
            x = 560 + i*95; y = 1230 + (i % 2)*30
            ground_shadow(cr, x + 10, y + 125, 45, a7*k, 0.8, -12)
            lit_person(cr, x, y, 0.85*k + 0.01, a7, hat=False, light=(-1, 0), col=mix(SEA, NIGHT, 0.4), rim=GOLDH)
        c5 = a5*(1 - seg(t, KEY - 0.4, KEY - 0.1))
        T("2018", 380, 150, GOLDH, c5*ON(t, AT("c5", "2018")))
        T("Tooth DNA", 480, 70, PARCH, c5*ON(t, AT("c5", "DNA")), False)
        TG("1,000+ years old", 1490, 58, PARCH, c5*ON(t, MK["c5"][0])*(1 - ON(t, MK["c5"][1])))
        TG("Bahamas cave", 1490, 58, PARCH, c5*ON(t, MK["c5"][1]))
        c6 = a5*seg(t, KEY - 0.1, KEY + 0.2)*(1 - seg(t, S("c7") - 0.3, S("c7")))
        stamp(cr, "EXTINCT", TX, 420, 84, c6, k=1.0)
        tw = AT("c6", "wrong")
        sk = seg(t, tw - 0.15, tw + 0.25, smooth)
        if sk > 0:
            cr.set_source_rgba(*GOLDH, c6); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.move_to(TX - 250, 420); cr.line_to(TX - 250 + 500*sk, 420 - 60*sk); cr.stroke()
        T("WRONG", 560, 110, GOLDH, c6*POP(t, tw))
        c7 = a5*seg(t, S("c7") - 0.1, S("c7") + 0.2)
        T("Puerto Ricans today", 380, 76, PARCH, c7*ON(t, AT("c7", "Puerto")), False)
        T("Taíno ancestry", 480, 96, GOLDH, c7*ON(t, AT("c7", "ancestry")))

# ---------------- o: outro ----------------
def scene_outro(cr, t):
    fe = 1 - seg(t, DUR - 0.7, DUR - 0.1)
    a1 = seg(t, S("o1") - 0.4, S("o1") + 0.1)*fe*(1 - seg(t, S("o2") - 0.4, S("o2")))
    if a1 > 0:
        # dawn: the sun rises (slows near the top), the canoe paddles on
        rk = seg(t, S("o1") - 0.4, E("o1") + 0.5, rise)
        cam = Cam(1 + 0.04*seg(t, S("o1"), E("o1"), smooth), 540, 1150)
        sun_sea(cr, t, cam, a1, sun=(300, 1000 - 120*rk), warm=0.6 + 0.4*rk)
        cr.save(); cam.apply(cr)
        canoe(cr, 600 - 120*seg(t, S("o1") - 0.4, E("o1") + 0.5, smooth), 1220 + 6*math.sin(t*2.1), 1.6, a1, rowers=2, col=mix(NIGHT, PANEL, 0.3))
        cr.restore()
        T("They survived", 380, 110, GOLDH, a1*ON(t, AT("o1", "survived")))
        T("and so did their words", 490, 60, PARCH, a1*ON(t, MK["o1"][0]), False)
    q = seg(t, S("o2") - 0.3, S("o2") + 0.1)*fe
    if q > 0:
        sky(cr, NIGHT, mix(NIGHT, PANEL, 0.5), 0, H, q)
        qo = q*(1 - seg(t, S("o3") - 0.4, S("o3") - 0.05))
        tq = q*(1 - seg(t, E("o2") + 0.3, E("o2") + 0.6))
        T("Which surprised you?", 400, 70, PARCH, tq*ON(t, S("o2")), False)
        # five small panels, one object each, staggered
        draws = [lambda c, x, y, a: canoe(c, x, y + 20, 0.68, a, rowers=1, col=DUST),
                 lambda c, x, y, a: hammock(c, x, y + 30, 120, a, col=PARCH),
                 lambda c, x, y, a: hurricane(c, x, y, 62, a, t=t),
                 lambda c, x, y, a: barbacoa(c, x, y - 20, 0.33, a, heat=0.6, t=t),
                 lambda c, x, y, a: tabaco_pipe(c, x, y - 20, 0.42, a)]
        for i, dr in enumerate(draws):
            ca = POP(t, S("o2") + 0.3 + 0.08*i)*qo
            x = 125 + i*180
            rbar(cr, x - 82, 620, 164, 250, PANEL, ca)
            cr.save(); cr.rectangle(x - 82, 620, 164, 250); cr.clip(); dr(cr, x, 745, ca); cr.restore()
        T("Tell us in the comments", 1300, 58, GOLDH, ON(t, E("o2") + 0.55)*qo, False)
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
    if S("a1") - 0.4 <= t < S("w1"): scene_map(cr, t)
    if S("w1") - 0.5 <= t < S("c2"): scene_words(cr, t)
    if S("c2") - 0.5 <= t < S("o1"): scene_dark(cr, t)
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
