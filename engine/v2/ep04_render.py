import sys, json, math, subprocess
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx
sys.argv = _argv
from hist_art import (caravel, person, tag, waves, americas, oldworld, hispaniola, pig, horse, sugarcane, book_quill,
                      cross_mark, tomato, potato, bison, rider, ireland, italy, mountains, pot, wheat, crown, fries, flag3, rice_bowl)
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep04"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; DUR = D["dur"]
MK = D.get("marks", {})
def S(k): return CU[k][0]
def E(k): return CU[k][1]
sys.path.insert(0, EP); from script import L as _L; TXT = dict(_L)
import re
_NUM = {"1492": "fourteen ninety two", "1544": "fifteen forty four", "1580s": "fifteen eighties", "1830s": "eighteen thirties",
        "1845": "eighteen forty five", "1493": "fourteen ninety three", "1700s": "seventeen hundreds", "25": "twenty five"}
def _spoken(x): return re.sub(r"\d+s?", lambda m: _NUM.get(m.group(0), "x"*4*len(m.group(0))), x)
FIX = {("p1", "Peru"): 0.0, ("t3", "pomodoro"): -0.1, ("r2", "25"): 0.25, ("h2", "potatoes"): -0.15, ("h2", "horses"): -0.15}  # checked by cutting the voice and transcribing with whisper
def AT(cid, word):
    return _at(cid, word) + FIX.get((cid, word), 0.0)
def _at(cid, word):
    """Estimated time the word is spoken in cue cid (by its share of the spoken text of its part)."""
    parts = TXT[cid].split("|"); starts = [S(cid)] + MK.get(cid, []); ends = [m - 0.35 for m in MK.get(cid, [])] + [E(cid)]
    for p, st, en in zip(parts, starts, ends):
        i = p.find(word)
        if i >= 0:
            sp = _spoken(p.strip()); pre = _spoken(p[:i].lstrip())
            return st + (en - st)*len(pre)/max(1, len(sp))
    raise KeyError(f"{word} not in {cid}")
def ON(t, tw, d=0.3): return seg(t, tw - 0.1, tw - 0.1 + d)
def POP(t, tw): return clamp(seg(t, tw - 0.1, tw + 0.3, back))

def sea(cr, y0, y1, a):
    cr.set_source_rgba(*SEA, 0.25*a); cr.rectangle(0, y0, W, y1 - y0); cr.fill()

def arc_arrow(cr, p, q, bend, k, a, col=GOLDH):
    """Curved arrow from p to q drawn up to k; returns the head point."""
    if a <= 0.01 or k <= 0: return None
    mx, my = (p[0] + q[0])/2, (p[1] + q[1])/2 + bend
    def bez(u): return ((1-u)**2*p[0] + 2*(1-u)*u*mx + u*u*q[0], (1-u)**2*p[1] + 2*(1-u)*u*my + u*u*q[1])
    cr.set_source_rgba(*col, a); cr.set_line_width(7); cr.set_dash([20, 14]); cr.move_to(*p)
    N = 40
    for i in range(1, int(N*k) + 1): cr.line_to(*bez(i/N))
    cr.stroke(); cr.set_dash([])
    h = bez(k); b = bez(max(0, k - 0.03)); ang = math.atan2(h[1] - b[1], h[0] - b[0])
    cr.move_to(h[0] + 26*math.cos(ang), h[1] + 26*math.sin(ang))
    cr.line_to(h[0] + 20*math.cos(ang + 2.4), h[1] + 20*math.sin(ang + 2.4))
    cr.line_to(h[0] + 20*math.cos(ang - 2.4), h[1] + 20*math.sin(ang - 2.4)); cr.close_path(); cr.fill()
    return h

def card(cr, x, y, w, h, a):
    rbar(cr, x - w/2, y - h/2, w, h, PANEL, a)

def scene_hook(cr, t):
    # Frame 0 fully drawn with all three cards (the cover shows the three topics); each card is crossed out when it is said
    out = 1 - seg(t, S("s1")-0.5, S("s1")-0.1)
    text(cr, "Before 1492", W/2, 420, 90, PARCH, out)
    text(cr, "there were no...", W/2, 520, 56, DUST, out, False)
    items = [("tomatoes", "in Italy", AT("h1", "tomatoes")), ("potatoes", "in Ireland", AT("h2", "potatoes")),
             ("horses", "in the Americas", AT("h2", "horses"))]
    for i, (nm, where, tw) in enumerate(items):
        y = 780 + i*360
        card(cr, W/2, y + 60, 900, 320, out)
        ix = 260
        bob = 6*math.sin(t*2.5 + i)
        if i == 0: tomato(cr, ix, y + 60 + bob, 95, out)
        if i == 1: potato(cr, ix, y + 60 + bob, 100, out)
        if i == 2: horse(cr, ix - 20, y + 90 + bob, 0.95, out, col=PARCH)
        text(cr, nm, 690, y + 50, 76, GOLDH, out)
        text(cr, where, 690, y + 120, 46, PARCH, out, False)
        k = seg(t, tw, tw + 0.35, lambda x: clamp(x))
        cross_mark(cr, ix, y + 60, 90, out*0.9, k=k)
        # dim the card a little once it is crossed out
        if k > 0:
            cr.set_source_rgba(*NIGHT, 0.25*k*out); cr.rectangle(W/2 - 450, y - 100, 900, 320); cr.fill()

def swap_map(cr, t, a, t0, y0=640):
    """Two worlds with crops/animals crossing both ways from time t0."""
    sea(cr, y0, y0 + 860, a)
    americas(cr, -330, y0 + 20, 760, 820, a*0.9, DUST)
    oldworld(cr, 700, y0 + 120, 460, 620, a*0.9, DUST)
    text(cr, "Americas", 190, y0 + 900, 40, PARCH, a, False)
    text(cr, "Europe & Africa", 890, y0 + 900, 40, PARCH, a, False)
    k1 = seg(t, t0, t0 + 1.2, lambda x: clamp(x))
    k2 = seg(t, t0 + 0.4, t0 + 1.6, lambda x: clamp(x))
    arc_arrow(cr, (330, y0 + 260), (760, y0 + 260), -170, k1, a, GOLDH)
    arc_arrow(cr, (760, y0 + 560), (330, y0 + 560), 170, k2, a, PARCH)
    for i, f in enumerate((0.25, 0.5, 0.75)):
        ia = a*clamp(seg(t, t0 + 0.2 + 0.25*i, t0 + 0.5 + 0.25*i, back))
        u = f; px = (1-u)**2*330 + 2*(1-u)*u*545 + u*u*760; py = y0 + 260 - 2*(1-u)*u*170
        if i == 0: tomato(cr, px, py - 55, 34, ia)
        if i == 1: potato(cr, px, py - 55, 36, ia)
        if i == 2: text(cr, "maize", px, py - 40, 34, GOLDH, ia, False)
        ib = a*clamp(seg(t, t0 + 0.6 + 0.25*i, t0 + 0.9 + 0.25*i, back))
        qx = (1-u)**2*760 + 2*(1-u)*u*545 + u*u*330; qy = y0 + 560 + 2*(1-u)*u*170
        if i == 0: horse(cr, qx, qy + 50, 0.42, ib, col=PARCH)
        if i == 1: pig(cr, qx, qy + 60, 0.45, ib, col=PARCH)
        if i == 2: wheat(cr, qx, qy + 110, 110, ib)
    caravel(cr, 545 + 8*math.sin(t), y0 + 470, 0.55, a, kind="nao", flag=True)

def scene_swap(cr, t):
    al = seg(t, S("s1")-0.3, S("s1")+0.2)*(1 - seg(t, S("t1")-0.5, S("t1")-0.1))
    text(cr, "Columbus started", W/2, 380, 64, PARCH, al, False)
    text(cr, "A GREAT SWAP", W/2, 500, 110, GOLDH, al*ON(t, AT("s1", "great")))
    text(cr, "of crops and animals", W/2, 580, 52, PARCH, al*ON(t, AT("s1", "crops")), False)
    swap_map(cr, t, al, AT("s1", "crops"), y0=660)

def scene_tomato(cr, t):
    al = seg(t, S("t1")-0.3, S("t1")+0.2)*(1 - seg(t, S("p1")-0.5, S("p1")-0.1))
    # t1: "First, the golden apple. | The tomato."
    a0 = al*(1 - seg(t, S("t2")-0.3, S("t2")))
    text(cr, "First,", W/2, 400, 64, PARCH, a0, False)
    text(cr, "the golden apple", W/2, 510, 96, GOLDH, a0*ON(t, AT("t1", "golden")))
    tk = POP(t, MK["t1"][0]); gp = POP(t, AT("t1", "golden"))
    tomato(cr, W/2, 1000 + 8*math.sin(t*2.5), 200*gp + 50*tk + 0.01, a0, col=GOLDH if tk < 0.5 else CRIMSON)
    text(cr, "THE TOMATO", W/2, 1420, 110, CRIMSON, a0*tk)
    # t2: "In 1544, an Italian described it as golden."
    a1 = al*seg(t, S("t2")-0.1, S("t2")+0.3)*(1 - seg(t, S("t3")-0.3, S("t3")))
    text(cr, "1544", W/2, 470, 170, GOLDH, a1*ON(t, AT("t2", "1544")))
    text(cr, "an Italian described it", W/2, 570, 50, PARCH, a1*ON(t, AT("t2", "an Italian")), False)
    italy(cr, 260, 700, 620, 800, a1, DUST)
    text(cr, "Italy", 330, 1560, 50, PARCH, a1, False)
    gk = ON(t, AT("t2", "golden"), 0.4)
    tomato(cr, 560, 1050, 90 + 10*gk, a1, col=GOLDH if gk > 0.5 else CRIMSON)
    tag(cr, "as golden", W/2, 1660, 70, GOLDH, a1*gk)
    # t3: "That is why Italians call it pomodoro."
    a3 = al*seg(t, S("t3")-0.1, S("t3")+0.3)
    text(cr, "Italians call it", W/2, 420, 64, PARCH, a3, False)
    pk = POP(t, AT("t3", "pomodoro"))
    cr.save(); cr.translate(W/2, 600); cr.scale(0.7 + 0.3*pk, 0.7 + 0.3*pk)
    text(cr, "POMODORO", 0, 0, 150, CRIMSON, a3*pk); cr.restore()
    a4 = ON(t, S("t4"))
    tomato(cr, W/2, 980 + 8*math.sin(t*2.5), 180 + 20*pk - 40*a4, a3, col=GOLDH)
    # t4: "Pomo means apple, | and doro means of gold."
    text(cr, "pomo", W/2 - 230, 1340, 100, GOLDH, a3*a4)
    text(cr, "apple", W/2 - 230, 1430, 56, PARCH, a3*ON(t, AT("t4", "apple")), False)
    text(cr, "+", W/2, 1340, 90, DUST, a3*ON(t, MK["t4"][0]))
    text(cr, "d'oro", W/2 + 230, 1340, 100, GOLDH, a3*ON(t, MK["t4"][0]))
    text(cr, "of gold", W/2 + 230, 1430, 56, PARCH, a3*ON(t, AT("t4", "of gold")), False)
    tag(cr, "the golden apple", W/2, 1620, 64, GOLDH, a3*ON(t, E("t4") - 0.1, 0.4))

def scene_potato(cr, t):
    al = seg(t, S("p1")-0.3, S("p1")+0.2)*(1 - seg(t, S("r1")-0.5, S("r1")-0.1))
    # p1: "Next, a lumpy root from the mountains of Peru. | The potato."
    a1 = al*(1 - seg(t, S("p2")-0.3, S("p2")))
    text(cr, "Next,", W/2, 380, 64, PARCH, a1, False)
    text(cr, "a lumpy root", W/2, 490, 96, GOLDH, a1*ON(t, AT("p1", "lumpy")))
    americas(cr, -200, 560, 900, 1150, a1*0.9, DUST)
    mountains(cr, 150, 1430, 300, 180, ON(t, AT("p1", "mountains"))*a1, n=4)
    tag(cr, "Peru", 300, 1530, 56, PARCH, ON(t, AT("p1", "Peru"))*a1)
    pk = POP(t, MK["p1"][0]); lp = POP(t, AT("p1", "lumpy"))
    potato(cr, 760, 1250, 100*lp + 30*pk + 0.01, a1, col=GOLDH if pk > 0.5 else DUST)
    text(cr, "THE POTATO", 760, 1470, 76, GOLDH, a1*pk)
    # p2: "It reached Ireland by the 1580s."
    a2 = al*seg(t, S("p2")-0.1, S("p2")+0.3)*(1 - seg(t, S("p3")-0.3, S("p3")))
    text(cr, "It reached Ireland", W/2, 400, 64, PARCH, a2, False)
    text(cr, "by the 1580s", W/2, 520, 110, GOLDH, a2*ON(t, AT("p2", "1580s")))
    sea(cr, 680, 1520, a2)
    ireland(cr, 300, 760, 480, 640, a2*ON(t, AT("p2", "Ireland")), DUST)
    text(cr, "Ireland", 540, 1100, 56, NIGHT, a2*ON(t, AT("p2", "Ireland")))
    for i in range(4):
        potato(cr, 400 + (i % 2)*220, 900 + (i//2)*360, 44, POP(t, AT("p2", "1580s") + 0.15*i)*a2)
    # p3: "In 1756, the king of Prussia ordered his officials to push farmers to grow it."
    a3 = al*seg(t, S("p3")-0.1, S("p3")+0.3)*(1 - seg(t, S("p4")-0.3, S("p4")))
    text(cr, "1756", W/2, 470, 170, GOLDH, a3)
    crown(cr, W/2, 760, 200, a3*POP(t, AT("p3", "king")))
    text(cr, "the king of Prussia", W/2, 860, 64, PARCH, a3*ON(t, AT("p3", "king")))
    text(cr, "now parts of Germany and Poland", W/2, 930, 40, DUST, a3*ON(t, AT("p3", "Prussia") + 0.4), False)
    for i in range(3):
        person(cr, 300 + i*240, 1130, 1.0, a3*ON(t, AT("p3", "farmers") + 0.1*i), hat=(i == 1), col=DUST)
        potato(cr, 300 + i*240, 1320, 42, a3*POP(t, AT("p3", "grow") + 0.12*i))
    tag(cr, "grow potatoes!", W/2, 1530, 64, GOLDH, a3*ON(t, AT("p3", "grow")))
    # p4: "Today, more than a billion people eat potatoes."
    a4 = al*seg(t, S("p4")-0.1, S("p4")+0.3)*(1 - seg(t, S("p5")-0.3, S("p5")))
    text(cr, "Today", W/2, 420, 80, PARCH, a4)
    text(cr, "1,000,000,000+", W/2, 570, 120, GOLDH, a4*ON(t, AT("p4", "billion")))
    text(cr, "people eat potatoes", W/2, 650, 56, PARCH, a4*ON(t, AT("p4", "eat")), False)
    sea(cr, 760, 1480, a4)
    americas(cr, -150, 780, 620, 680, a4*0.9, DUST)
    oldworld(cr, 560, 820, 500, 600, a4*0.9, DUST)
    pts = ((250, 900), (330, 1100), (420, 1330), (650, 900), (760, 960), (900, 920), (800, 1150), (980, 1050), (700, 1280))
    for k, (px, py) in enumerate(pts):
        potato(cr, px, py, 30, a4*POP(t, AT("p4", "billion") + 0.08*k))
    # p5: "It is the world's third food crop, after rice and wheat."
    a5 = al*seg(t, S("p5")-0.1, S("p5")+0.3)*(1 - seg(t, S("p6")-0.3, S("p6")))
    text(cr, "the world's", W/2, 420, 64, PARCH, a5, False)
    text(cr, "No. 3 FOOD CROP", W/2, 540, 100, GOLDH, a5*ON(t, AT("p5", "third")))
    base = 1500
    for k, (lbl, hgt, x, tw) in enumerate((("rice", 520, 200, AT("p5", "rice")), ("wheat", 440, 540, AT("p5", "wheat")), ("potato", 360, 880, AT("p5", "third")))):
        ka = ON(t, tw, 0.4)
        h = hgt*clamp(seg(t, tw - 0.1, tw + 0.4))
        rbar(cr, x - 120, base - h, 240, h + 1, PANEL, a5*ka)
        text(cr, ["1", "2", "3"][k], x, base - 40, 80, GOLDH if k == 2 else DUST, a5*ka)
        text(cr, lbl, x, base + 70, 52, GOLDH if k == 2 else PARCH, a5*ka)
        if k == 0: rice_bowl(cr, x, base - h - 20, 150, a5*ka)
        if k == 1: wheat(cr, x, base - h - 10, 150, a5*ka)
        if k == 2: potato(cr, x, base - h - 70, 70, a5*ka)
    # p6: "And France and Belgium still argue over who invented fries."
    a6 = al*seg(t, S("p6")-0.1, S("p6")+0.3)
    flag3(cr, 110, 560, 300, 200, (SEA, PARCH, CRIMSON), a6*ON(t, AT("p6", "France")))
    text(cr, "France", 260, 830, 56, PARCH, a6*ON(t, AT("p6", "France")))
    flag3(cr, 670, 560, 300, 200, (NIGHT, GOLDH, CRIMSON), a6*ON(t, AT("p6", "Belgium")), border=DUST)
    text(cr, "Belgium", 820, 830, 56, PARCH, a6*ON(t, AT("p6", "Belgium")))
    text(cr, "vs", W/2, 690, 60, DUST, a6*ON(t, AT("p6", "Belgium")), False)
    text(cr, "still arguing", W/2, 420, 80, PARCH, a6*ON(t, AT("p6", "argue")))
    fk = POP(t, AT("p6", "fries"))
    fries(cr, W/2, 1450, 1.6*fk + 0.01, a6)
    tag(cr, "who invented fries?", W/2, 1640, 64, GOLDH, a6*ON(t, AT("p6", "fries")))

def scene_horse(cr, t):
    al = seg(t, S("r1")-0.3, S("r1")+0.2)*(1 - seg(t, S("o1")-0.5, S("o1")-0.1))
    # r1: "Last, an animal the Americas had lost ten thousand years before. | The horse."
    a1 = al*(1 - seg(t, S("r2")-0.3, S("r2")))
    text(cr, "Last,", W/2, 380, 64, PARCH, a1, False)
    text(cr, "an animal lost", W/2, 480, 80, GOLDH, a1*ON(t, AT("r1", "lost")))
    text(cr, "10,000 years before", W/2, 570, 56, PARCH, a1*ON(t, AT("r1", "ten")), False)
    americas(cr, -60, 640, 760, 1000, a1*0.6, DUST)
    hk = POP(t, MK["r1"][0])
    horse(cr, 600, 1150, 1.9, a1*(0.25 + 0.75*hk), col=PARCH)
    text(cr, "THE HORSE", W/2, 1480, 110, GOLDH, a1*hk)
    # r2: "In 1493, Columbus brought 25 to the Caribbean."
    a2 = al*seg(t, S("r2")-0.1, S("r2")+0.3)*(1 - seg(t, S("r3")-0.3, S("r3")))
    text(cr, "1493", W/2, 470, 170, GOLDH, a2)
    text(cr, "Columbus brought", W/2, 560, 50, PARCH, a2*ON(t, AT("r2", "Columbus")), False)
    sea(cr, 640, 1500, a2)
    waves(cr, 1180, a2, t)
    tc = AT("r2", "Caribbean")
    ca = ON(t, tc)
    hispaniola(cr, 80, 1260, 520, 220, a2, DUST)
    text(cr, "Hispaniola", 340, 1360, 40, NIGHT, a2)
    k = seg(t, AT("r2", "Columbus"), tc + 0.6, lambda x: clamp(x))
    caravel(cr, 880 - 420*k, 1180, 1.0, a2, kind="nao", flag=True)
    t25 = AT("r2", "25")
    n = int(25*seg(t, t25 - 0.1, t25 + 0.6, lambda x: clamp(x)))
    for i in range(n):
        r, c = divmod(i, 5)
        horse(cr, 660 + c*82, 680 + r*66, 0.28, a2, col=PARCH if i % 2 else DUST)
    tag(cr, f"{n} horses", 820, 1580, 60, GOLDH, a2*ON(t, t25))
    tag(cr, "to the Caribbean", 300, 1720, 50, PARCH, a2*ca)
    # r3: "By the 1700s, the Comanche of the Plains rode them to hunt bison."
    a3 = al*seg(t, S("r3")-0.1, S("r3")+0.3)
    text(cr, "By the 1700s", W/2, 440, 90, PARCH, a3)
    text(cr, "THE COMANCHE", W/2, 570, 100, GOLDH, a3*ON(t, AT("r3", "Comanche")))
    text(cr, "Great Plains, North America", W/2, 650, 44, DUST, a3*ON(t, AT("r3", "Comanche") + 0.3), False)
    cr.set_source_rgba(*DUST, 0.35*a3); cr.rectangle(0, 1340, W, 8); cr.fill()
    p = seg(t, S("r3")+0.2, S("r3")+4.5, lambda x: clamp(x))
    for i in range(3):
        cr.save(); cr.translate(560 + i*170 + 140*p, 1240 + (i % 2)*40); cr.scale(-1, 1)
        bison(cr, 0, 0, 0.85, a3); cr.restore()
    rider(cr, 150 + 260*p, 1170, 1.0, a3*ON(t, AT("r3", "rode")))
    tag(cr, "to hunt bison", W/2, 1560, 60, PARCH, ON(t, AT("r3", "hunt"))*a3)

def scene_outro(cr, t):
    fe = 1 - seg(t, DUR-0.7, DUR-0.1)
    a1 = seg(t, S("o1")-0.2, S("o1")+0.3)*fe*(1 - seg(t, S("o2")-0.4, S("o2")))
    text(cr, "This was", W/2, 330, 60, PARCH, a1, False)
    tx = ON(t, AT("o1", "Columbian"))
    text(cr, "THE COLUMBIAN", W/2, 440, 100, GOLDH, a1*tx)
    text(cr, "EXCHANGE", W/2, 550, 100, GOLDH, a1*tx)
    swap_map(cr, t, a1, S("o1")-0.2, y0=660)
    # o2: question, each option when it is said
    q = seg(t, S("o2")-0.2, S("o2")+0.2)*fe
    text(cr, "Which swap", W/2, 440, 90, PARCH, q)
    text(cr, "surprises you most?", W/2, 550, 80, PARCH, q)
    for i, nm in enumerate(("tomatoes", "potatoes", "horses")):
        ca = POP(t, AT("o2", nm))*fe
        x = 200 + i*340
        card(cr, x, 900, 300, 380, ca)
        if i == 0: tomato(cr, x, 860, 85, ca)
        if i == 1: potato(cr, x, 860, 95, ca)
        if i == 2: horse(cr, x - 15, 880, 0.85, ca, col=PARCH)
        text(cr, nm, x, 1040, 46, GOLDH, ca)
    text(cr, "Tell us in the comments", W/2, 1300, 60, GOLDH, ON(t, E("o2") + 0.1)*fe, False)

def frame(cr, t):
    cr.set_source_rgb(*NIGHT); cr.paint()
    if t < S("s1"): scene_hook(cr, t)
    if S("s1")-0.4 <= t < S("t1"): scene_swap(cr, t)
    if S("t1")-0.4 <= t < S("p1"): scene_tomato(cr, t)
    if S("p1")-0.4 <= t < S("r1"): scene_potato(cr, t)
    if S("r1")-0.4 <= t < S("o1"): scene_horse(cr, t)
    if t >= S("o1")-0.3: scene_outro(cr, t)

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
    else: main(sys.argv[1])
