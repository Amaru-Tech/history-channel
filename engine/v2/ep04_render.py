import sys, json, math, subprocess
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx
sys.argv = _argv
from hist_art import (caravel, person, tag, waves, americas, oldworld, hispaniola, pig, horse, sugarcane, book_quill,
                      cross_mark, tomato, potato, bison, rider, ireland, italy, mountains, pot, wheat)
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep04"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; DUR = D["dur"]
def S(k): return CU[k][0]
def E(k): return CU[k][1]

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
    out = 1 - seg(t, S("s1")-0.5, S("s1")-0.1)
    a = out  # frame 0 fully drawn: platforms use it as the default cover
    a1 = a*(1 - seg(t, S("h2")-0.2, S("h2")+0.2))
    text(cr, "Before 1492,", W/2, 400, 72, PARCH, a1, False)
    text(cr, "ITALY HAD", W/2, 540, 120, PARCH, a1)
    text(cr, "NO TOMATOES", W/2, 670, 120, GOLDH, a1)
    bob = 8*math.sin(t*2.5)
    tomato(cr, W/2, 1110 + bob, 230, a1)
    cross_mark(cr, W/2, 1110, 260, a1*0.95, k=1.0)
    italy(cr, 640, 1420, 300, 360, a1*0.8, DUST)
    text(cr, "Italy", 760, 1840, 44, DUST, a1, False)
    # h2: three cards
    a2 = seg(t, S("h2")-0.1, S("h2")+0.3)*out
    text(cr, "Before 1492", W/2, 420, 90, PARCH, a2)
    text(cr, "there were no...", W/2, 520, 56, DUST, a2, False)
    items = [("tomatoes", "in Italy", 0.0), ("potatoes", "in Ireland", 1.0), ("horses", "in the Americas", 2.6)]
    for i, (nm, where, dt) in enumerate(items):
        y = 780 + i*360
        ca = seg(t, S("h2") + dt*0.75, S("h2") + dt*0.75 + 0.35, back)*out
        sc = 0.7 + 0.3*clamp(ca)
        card(cr, W/2, y + 60, 900, 320, clamp(ca)*out)
        ix = 260
        if i == 0: tomato(cr, ix, y + 60, 95*sc, clamp(ca))
        if i == 1: potato(cr, ix, y + 60, 100*sc, clamp(ca))
        if i == 2: horse(cr, ix - 20, y + 90, 0.95*sc, clamp(ca), col=PARCH)
        text(cr, nm, 690, y + 50, 76, GOLDH, clamp(ca))
        text(cr, where, 690, y + 120, 46, PARCH, clamp(ca), False)
        cross_mark(cr, ix, y + 60, 90, clamp(ca)*out*0.9, k=seg(t, S("h2") + dt*0.75 + 0.3, S("h2") + dt*0.75 + 0.6, lambda x: clamp(x)))

def swap_map(cr, t, a, t0, y0=640):
    """Two worlds with crops/animals crossing both ways from time t0."""
    sea(cr, y0, y0 + 860, a)
    americas(cr, -330, y0 + 20, 760, 820, a*0.9, DUST)
    oldworld(cr, 700, y0 + 120, 460, 620, a*0.9, DUST)
    text(cr, "Americas", 190, y0 + 900, 40, PARCH, a, False)
    text(cr, "Europe & Africa", 890, y0 + 900, 40, PARCH, a, False)
    k1 = seg(t, t0, t0 + 1.4, lambda x: clamp(x))
    k2 = seg(t, t0 + 0.6, t0 + 2.0, lambda x: clamp(x))
    h1 = arc_arrow(cr, (330, y0 + 260), (760, y0 + 260), -170, k1, a, GOLDH)
    h2 = arc_arrow(cr, (760, y0 + 560), (330, y0 + 560), 170, k2, a, PARCH)
    for i, f in enumerate((0.25, 0.5, 0.75)):
        ia = a*seg(t, t0 + 0.3 + 0.3*i, t0 + 0.6 + 0.3*i, back)
        u = f; px = (1-u)**2*330 + 2*(1-u)*u*545 + u*u*760; py = y0 + 260 - 2*(1-u)*u*170
        if i == 0: tomato(cr, px, py - 55, 34, clamp(ia))
        if i == 1: potato(cr, px, py - 55, 36, clamp(ia))
        if i == 2: tomato(cr, px, py - 55, 0.01, 0); text(cr, "maize", px, py - 40, 34, GOLDH, clamp(ia), False)
        ib = a*seg(t, t0 + 0.9 + 0.3*i, t0 + 1.2 + 0.3*i, back)
        qx = (1-u)**2*760 + 2*(1-u)*u*545 + u*u*330; qy = y0 + 560 + 2*(1-u)*u*170
        if i == 0: horse(cr, qx, qy + 50, 0.42, clamp(ib), col=PARCH)
        if i == 1: pig(cr, qx, qy + 60, 0.45, clamp(ib), col=PARCH)
        if i == 2: wheat(cr, qx, qy + 110, 110, clamp(ib))
    caravel(cr, 545 + 8*math.sin(t), y0 + 470, 0.55, a, kind="nao", flag=True)

def scene_swap(cr, t):
    al = seg(t, S("s1")-0.3, S("s1")+0.2)*(1 - seg(t, S("t1")-0.5, S("t1")-0.1))
    text(cr, "Columbus starts", W/2, 400, 64, PARCH, al, False)
    text(cr, "A GREAT SWAP", W/2, 520, 110, GOLDH, al)
    swap_map(cr, t, al, S("s1")+0.2)

def scene_tomato(cr, t):
    al = seg(t, S("t1")-0.3, S("t1")+0.2)*(1 - seg(t, S("p1")-0.5, S("p1")-0.1))
    a1 = al*(1 - seg(t, S("t2")-0.3, S("t2")))
    text(cr, "1544", W/2, 470, 170, GOLDH, a1)
    text(cr, "first record of tomatoes in Italy", W/2, 570, 46, PARCH, seg(t, S("t1")+0.5, S("t1")+0.9)*a1, False)
    italy(cr, 260, 700, 620, 800, a1, DUST)
    k = seg(t, S("t1")+1.2, S("t1")+1.7, back)
    tomato(cr, 560, 1050, 90*clamp(k) + 0.01, a1)
    text(cr, "Italy", 330, 1560, 50, PARCH, a1, False)
    text(cr, "about 50 years after 1492", W/2, 1700, 44, DUST, seg(t, S("t1")+2.4, S("t1")+2.8)*a1, False)
    # t2: sauce
    a2 = seg(t, S("t2")-0.1, S("t2")+0.3)*al
    text(cr, "1692", W/2, 470, 170, GOLDH, a2)
    text(cr, "first tomato sauce in a cookbook", W/2, 570, 46, PARCH, seg(t, S("t2")+0.3, S("t2")+0.7)*a2, False)
    book_quill(cr, 330, 900, 1.25, a2)
    pa = seg(t, S("t2")+0.9, S("t2")+1.3, back)
    pot(cr, 740, 1170, 300*clamp(pa) + 1, a2, t)
    for i in range(3):
        tomato(cr, 620 + i*120, 1300, 44, seg(t, S("t2")+1.3 + 0.15*i, S("t2")+1.6 + 0.15*i, back)*a2)
    tag(cr, "200 years after 1492", W/2, 1560, 60, GOLDH, seg(t, S("t2")+2.4, S("t2")+2.8)*a2)

def scene_potato(cr, t):
    al = seg(t, S("p1")-0.3, S("p1")+0.2)*(1 - seg(t, S("r1")-0.5, S("r1")-0.1))
    a1 = al*(1 - seg(t, S("p2")-0.3, S("p2")))
    text(cr, "Potatoes", W/2, 420, 110, GOLDH, a1)
    text(cr, "first grown in the Andes", W/2, 510, 48, PARCH, a1, False)
    americas(cr, -200, 560, 900, 1150, a1*0.9, DUST)
    mountains(cr, 150, 1430, 300, 180, seg(t, S("p1")+0.5, S("p1")+1.0)*a1, n=4)
    pk = seg(t, S("p1")+1.0, S("p1")+1.5, back)
    potato(cr, 760, 1300, 110*clamp(pk) + 0.01, a1)
    tag(cr, "today's Peru", 760, 1520, 56, PARCH, seg(t, S("p1")+1.6, S("p1")+2.0)*a1)
    # p2: Ireland 1580s
    a2 = al*seg(t, S("p2")-0.1, S("p2")+0.3)*(1 - seg(t, S("p3")-0.3, S("p3")))
    text(cr, "1580s", W/2, 470, 160, GOLDH, a2)
    text(cr, "potatoes reach Ireland", W/2, 570, 48, PARCH, a2, False)
    sea(cr, 680, 1520, a2)
    ireland(cr, 300, 760, 480, 640, a2, DUST)
    text(cr, "Ireland", 540, 1100, 56, NIGHT, a2)
    for i in range(4):
        potato(cr, 400 + (i % 2)*220, 900 + (i//2)*360, 44, seg(t, S("p2")+0.8 + 0.2*i, S("p2")+1.1 + 0.2*i, back)*a2)
    # p3: one in three
    a3 = al*seg(t, S("p3")-0.1, S("p3")+0.3)*(1 - seg(t, S("p4")-0.3, S("p4")))
    text(cr, "By the 1830s", W/2, 430, 80, PARCH, a3)
    text(cr, "1 in 3", W/2, 600, 150, GOLDH, a3)
    for i in range(3):
        person(cr, 260 + i*280, 860, 1.6, a3, hat=False, col=GOLDH if i == 1 else DUST)
    for i in range(5):
        potato(cr, 360 + i*90, 1150 + (i % 2)*30, 38, seg(t, S("p3")+1.6 + 0.12*i, S("p3")+1.9 + 0.12*i, back)*a3)
    text(cr, "lived almost only on potatoes", W/2, 1380, 52, PARCH, seg(t, S("p3")+2.0, S("p3")+2.4)*a3, False)
    # p4: blight
    a4 = al*seg(t, S("p4")-0.1, S("p4")+0.3)*(1 - seg(t, S("p5")-0.3, S("p5")))
    text(cr, "1845", W/2, 470, 170, GOLDH, a4)
    bl = seg(t, S("p4")+0.6, S("p4")+2.4, lambda x: clamp(x))
    potato(cr, W/2, 1000, 260, a4, blight=bl)
    kk = seg(t, S("p4")+1.8, S("p4")+2.2, back)
    cr.save(); cr.translate(W/2, 1430); cr.scale(0.6 + 0.4*kk, 0.6 + 0.4*kk)
    text(cr, "BLIGHT", 0, 0, 120, CRIMSON, clamp(kk)*a4); cr.restore()
    text(cr, "a disease that rots the crop", W/2, 1530, 44, DUST, seg(t, S("p4")+2.2, S("p4")+2.6)*a4, False)
    # p5: a million died
    a5 = al*seg(t, S("p5")-0.1, S("p5")+0.3)
    text(cr, "about", W/2, 420, 56, PARCH, a5, False)
    text(cr, "1,000,000", W/2, 560, 150, CRIMSON, a5)
    text(cr, "died", W/2, 650, 60, PARCH, a5, False)
    for i in range(40):
        r, c = divmod(i, 8)
        da = a5*seg(t, S("p5")+0.02*i, S("p5")+0.02*i + 0.3)
        person(cr, 150 + c*111, 800 + r*150, 0.6, da, hat=False, col=CRIMSON if (i*7) % 5 == 0 else DUST)
    text(cr, "Ireland's Great Famine, 1845-1852", W/2, 1640, 44, DUST, seg(t, S("p5")+0.6, S("p5")+1.0)*a5, False)

def scene_horse(cr, t):
    al = seg(t, S("r1")-0.3, S("r1")+0.2)*(1 - seg(t, S("o1")-0.5, S("o1")-0.1))
    a1 = al*(1 - seg(t, S("r2")-0.3, S("r2")))
    text(cr, "10,000 years", W/2, 450, 130, GOLDH, a1)
    text(cr, "without horses in the Americas", W/2, 550, 48, PARCH, a1, False)
    americas(cr, -60, 640, 760, 1000, a1*0.6, DUST)
    fade = 1 - 0.75*seg(t, S("r1")+0.6, S("r1")+2.2)
    horse(cr, 600, 1150, 1.9, a1*fade, col=PARCH)
    tag(cr, "vanished", 600, 1450, 60, CRIMSON, seg(t, S("r1")+1.8, S("r1")+2.2)*a1)
    # r2: 1493, 25 horses to Hispaniola
    a2 = al*seg(t, S("r2")-0.1, S("r2")+0.3)*(1 - seg(t, S("r3")-0.3, S("r3")))
    text(cr, "1493", W/2, 470, 170, GOLDH, a2)
    text(cr, "Columbus's second voyage", W/2, 560, 46, PARCH, a2, False)
    sea(cr, 640, 1500, a2)
    waves(cr, 1180, a2, t)
    hispaniola(cr, 80, 1260, 520, 220, a2, DUST)
    text(cr, "Hispaniola", 340, 1360, 40, NIGHT, a2)
    k = seg(t, S("r2")+0.2, S("r2")+2.6, lambda x: clamp(x))
    caravel(cr, 880 - 420*k, 1130, 1.1, a2, kind="nao", flag=True)
    n = int(25*seg(t, S("r2")+1.2, S("r2")+3.2, lambda x: clamp(x)))
    for i in range(n):
        r, c = divmod(i, 5)
        horse(cr, 660 + c*82, 700 + r*80, 0.3, a2, col=PARCH if i % 2 else DUST)
    tag(cr, f"{n} horses", 820, 1580, 60, GOLDH, a2*seg(t, S("r2")+1.2, S("r2")+1.5))
    text(cr, "the Caribbean", W/2, 1720, 44, DUST, a2, False)
    # r3: Comanche
    a3 = al*seg(t, S("r3")-0.1, S("r3")+0.3)
    text(cr, "By the 1700s", W/2, 440, 90, PARCH, a3)
    text(cr, "THE COMANCHE", W/2, 570, 100, GOLDH, a3)
    text(cr, "Great Plains, North America", W/2, 650, 44, DUST, a3, False)
    cr.set_source_rgba(*DUST, 0.35*a3); cr.rectangle(0, 1340, W, 8); cr.fill()
    p = seg(t, S("r3")+0.2, S("r3")+4.5, lambda x: clamp(x))
    for i in range(3):
        cr.save(); cr.translate(560 + i*170 + 140*p, 1240 + (i % 2)*40); cr.scale(-1, 1)
        bison(cr, 0, 0, 0.85, a3); cr.restore()
    rider(cr, 150 + 260*p, 1170, 1.0, a3)
    tag(cr, "hunting bison", W/2, 1560, 60, PARCH, seg(t, S("r3")+2.6, S("r3")+3.0)*a3)

def scene_outro(cr, t):
    fe = 1 - seg(t, DUR-0.7, DUR-0.1)
    a1 = seg(t, S("o1")-0.2, S("o1")+0.3)*fe*(1 - seg(t, S("o2")-0.4, S("o2")))
    text(cr, "THE COLUMBIAN", W/2, 400, 100, GOLDH, a1)
    text(cr, "EXCHANGE", W/2, 520, 100, GOLDH, a1)
    swap_map(cr, t, a1, S("o1")-0.2)
    # o2: question
    q = seg(t, S("o2")-0.2, S("o2")+0.2)*fe
    text(cr, "Which swap", W/2, 440, 90, PARCH, q)
    text(cr, "surprises you most?", W/2, 550, 80, PARCH, q)
    opts = [("tomatoes", 0.9), ("potatoes", 1.6), ("horses", 2.4)]
    for i, (nm, dt) in enumerate(opts):
        ca = seg(t, S("o2") + dt, S("o2") + dt + 0.35, back)*fe
        x = 200 + i*340
        card(cr, x, 900, 300, 380, clamp(ca)*fe)
        if i == 0: tomato(cr, x, 860, 85, clamp(ca))
        if i == 1: potato(cr, x, 860, 95, clamp(ca))
        if i == 2: horse(cr, x - 15, 880, 0.85, clamp(ca), col=PARCH)
        text(cr, nm, x, 1040, 46, GOLDH, clamp(ca))
    text(cr, "Tell us in the comments", W/2, 1300, 60, GOLDH, seg(t, S("o2")+3.0, S("o2")+3.4)*fe, False)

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
