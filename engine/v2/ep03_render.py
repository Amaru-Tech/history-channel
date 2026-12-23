import sys, json, math, subprocess
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx
sys.argv = _argv
from hist_art import (caravel, castile, person, coin, tag, waves, star, americas, oldworld, hispaniola,
                      pig, horse, sugarcane, tree, town, crown, book_quill, sick, caribbean, poly, cross_mark)
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep03"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; DUR = D["dur"]
def S(k): return CU[k][0]
def E(k): return CU[k][1]

def sea(cr, y0, y1, a):
    cr.set_source_rgba(*SEA, 0.25*a); cr.rectangle(0, y0, W, y1 - y0); cr.fill()

def dashed(cr, pts, k, a, col=GOLDH):
    """Dashed route through pts, drawn up to fraction k."""
    if a <= 0.01 or k <= 0: return
    segs = list(zip(pts[:-1], pts[1:])); L = [math.dist(p, q) for p, q in segs]; tot = sum(L); lim = tot*k
    cr.set_source_rgba(*col, a); cr.set_line_width(6); cr.set_dash([18, 14]); cr.move_to(*pts[0]); acc = 0
    end = pts[0]
    for (p, q), l in zip(segs, L):
        if acc + l >= lim:
            f = (lim - acc)/l; end = (p[0] + (q[0]-p[0])*f, p[1] + (q[1]-p[1])*f); cr.line_to(*end); break
        cr.line_to(*q); acc += l; end = q
    cr.stroke(); cr.set_dash([]); return end

def scene_hook(cr, t):
    out = 1 - seg(t, S("p1")-0.5, S("p1")-0.1)
    a = out  # frame 0 fully drawn: platforms use it as the default cover
    a1 = a*(1 - seg(t, S("h2")-0.2, S("h2")+0.2))
    text(cr, "In 1493, Columbus brought", W/2, 400, 64, PARCH, a, False)
    text(cr, "EIGHT PIGS", W/2, 540, 140, GOLDH, a)
    text(cr, "to the Americas", W/2, 640, 64, PARCH, a, False)
    for i in range(8):
        r, c = divmod(i, 4)
        bob = 6*math.sin(t*3 + i)
        pig(cr, 180 + c*240, 880 + r*190 + bob, 0.95, a1, col=PARCH if i % 2 == 0 else DUST)
    sea(cr, 1380, 1760, a1)
    waves(cr, 1400, a1, t)
    caravel(cr, 760 - 20*t, 1380, 1.25, a1, kind="nao", flag=True)
    # h2: the rest of the cargo
    a2 = seg(t, S("h2"), S("h2")+0.4)*out
    n = int(17*seg(t, S("h2")+0.2, S("h2")+1.6, lambda x: clamp(x)))
    for i in range(n):
        r, c = divmod(i, 6)
        caravel(cr, 130 + c*165 + (r % 2)*70, 880 + r*130, 0.5, a2, kind="nao" if i == 0 else "caravel", flag=(i == 0))
    text(cr, f"{n} ships", W/2, 1260, 64, PARCH, a2)
    b = seg(t, S("h2")+1.8, S("h2")+2.2)*out
    for i in range(12): person(cr, 130 + i*75, 1440, 0.45, b, hat=(i % 3 == 0))
    tag(cr, "about 1,200 men", W/2, 1600, 48, PARCH, b)
    c = seg(t, S("h2")+3.2, S("h2")+3.6)*out
    horse(cr, 330, 1720, 0.9, c)
    sugarcane(cr, 780, 1800, 150, c)
    text(cr, "horses", 330, 1860, 40, DUST, c, False)
    text(cr, "sugarcane", 780, 1860, 40, DUST, c, False)

def scene_buy(cr, t):
    al = seg(t, S("p1")-0.3, S("p1")+0.2)*(1 - seg(t, S("a1")-0.5, S("a1")-0.1))
    a1 = al*(1 - seg(t, S("p2")-0.3, S("p2")))
    text(cr, "Where did the pigs come from?", W/2, 400, 56, PARCH, a1)
    sea(cr, 520, 1320, a1)
    oldworld(cr, 560, 480, 520, 520, a1*0.9, DUST)  # Iberia and Africa edge
    text(cr, "Spain", 800, 620, 44, NIGHT, a1)
    text(cr, "Africa", 780, 725, 44, NIGHT, a1)
    isl = ((300, 980), (370, 1010), (430, 990), (500, 1020), (560, 1000), (250, 1040), (330, 1060))
    for i, (ix, iy) in enumerate(isl):
        dot(cr, ix, iy, 16, GOLDH if i == 1 else PARCH, a1*seg(t, S("p1")+0.3 + 0.08*i, S("p1")+0.6 + 0.08*i))
    k = seg(t, S("p1")+0.4, S("p1")+0.9, back)
    dot(cr, 370, 1010, 30*clamp(k), GOLDH, a1*0.35)
    tag(cr, "La Gomera", 370, 900, 50, GOLDH, a1*clamp(k))
    text(cr, "Canary Islands, Spain", W/2, 1220, 44, PARCH, seg(t, S("p1")+1.6, S("p1")+2.0)*a1, False)
    # p2: eight sows, sixty maravedis each
    a2 = seg(t, S("p2")-0.1, S("p2")+0.3)*al
    text(cr, "8 sows", W/2, 470, 120, GOLDH, a2)
    for i in range(8):
        r, cc = divmod(i, 4)
        pa = seg(t, S("p2")+0.1*i, S("p2")+0.1*i + 0.3, back)
        pig(cr, 180 + cc*240, 760 + r*330, 0.9*clamp(pa) + 0.01, a2, col=PARCH if i % 2 == 0 else DUST)
        ca = seg(t, S("p2")+1.0 + 0.08*i, S("p2")+1.3 + 0.08*i)*al
        coin(cr, 180 + cc*240, 900 + r*330, 26, ca)
    text(cr, "60 maravedís each", W/2, 1560, 64, PARCH, seg(t, S("p2")+1.0, S("p2")+1.4)*al)
    text(cr, "maravedí: a Spanish coin", W/2, 1650, 40, DUST, seg(t, S("p2")+1.4, S("p2")+1.8)*al, False)

def scene_cross(cr, t):
    al = seg(t, S("a1")-0.3, S("a1")+0.2)*(1 - seg(t, S("i1")-0.5, S("i1")-0.1))
    text(cr, "3 weeks", W/2, 430, 130, GOLDH, al)
    text(cr, "from the Canaries to the Caribbean", W/2, 520, 44, PARCH, al, False)
    sea(cr, 640, 1500, al)
    americas(cr, -260, 600, 700, 1400, al*0.9, DUST)
    oldworld(cr, 820, 700, 420, 520, al*0.9, DUST)
    pts = [(860, 1020), (700, 1100), (480, 1150), (300, 1120)]
    k = seg(t, S("a1")+0.2, E("a1")+0.2, lambda x: clamp(x))
    end = dashed(cr, pts, k, al)
    dot(cr, 860, 1020, 12, PARCH, al)
    if end: caravel(cr, end[0], end[1] - 20, 0.6, al, kind="nao", flag=True)
    text(cr, "Oct 13", 880, 1100, 40, DUST, al, False)
    text(cr, "Caribbean", 300, 1300, 40, PARCH, seg(t, E("a1")-0.6, E("a1")-0.2)*al, False)
    text(cr, "Nov 3, 1493", 300, 1230, 44, PARCH, seg(t, E("a1")-0.6, E("a1")-0.2)*al, False)
    text(cr, "first island sighted: Dominica", W/2, 1600, 40, DUST, seg(t, E("a1")-0.4, E("a1"))*al, False)

def scene_town(cr, t):
    al = seg(t, S("i1")-0.3, S("i1")+0.2)*(1 - seg(t, S("x1")-0.5, S("x1")-0.1))
    a1 = al*(1 - seg(t, S("i2")-0.3, S("i2")))
    text(cr, "January 1494", W/2, 420, 96, GOLDH, a1)
    text(cr, "he founds a town", W/2, 510, 50, PARCH, seg(t, S("i1")+0.6, S("i1")+1.0)*a1, False)
    sea(cr, 640, 1260, a1)
    hispaniola(cr, 100, 700, 880, 420, a1, DUST)
    text(cr, "Hispaniola", 560, 960, 44, NIGHT, a1)
    pk = seg(t, S("i1")+2.0, S("i1")+2.5, back)
    dot(cr, 100 + 0.62*880, 700 + 0.13*420, 18*clamp(pk), GOLDH, a1)
    dot(cr, 100 + 0.62*880, 700 + 0.13*420, 40*clamp(pk), GOLDH, a1*0.3)
    text(cr, "north coast", 100 + 0.62*880, 720, 40, PARCH, a1*clamp(pk), False)
    da = seg(t, S("i1")+3.4, S("i1")+3.8)*a1
    tag(cr, "today's Dominican Republic", W/2, 1400, 48, PARCH, da)
    # i2: La Isabela
    a2 = seg(t, S("i2")-0.1, S("i2")+0.3)*al*(1 - seg(t, S("i3")-0.3, S("i3")))
    text(cr, "LA ISABELA", W/2, 470, 120, GOLDH, a2)
    town(cr, W/2, 1150, 820, a2)
    crown(cr, W/2, 1430, 130, seg(t, S("i2")+1.2, S("i2")+1.6, back)*a2)
    text(cr, "named after Queen Isabella", W/2, 1530, 46, PARCH, seg(t, S("i2")+1.3, S("i2")+1.7)*a2, False)
    # i3: sick and hungry
    a3 = seg(t, S("i3")-0.1, S("i3")+0.3)*al
    town(cr, W/2, 900, 820, a3*0.5)
    for i in range(3):
        sick(cr, 230 + i*310, 1200 + (i % 2)*40, 1.0, seg(t, S("i3")+0.2 + 0.2*i, S("i3")+0.5 + 0.2*i)*a3)
    tag(cr, "sick", 330, 1450, 60, CRIMSON, seg(t, S("i3")+0.8, S("i3")+1.1)*a3)
    tag(cr, "short of food", 720, 1450, 60, CRIMSON, seg(t, S("i3")+1.4, S("i3")+1.7)*a3)
    text(cr, "Soon after", W/2, 470, 80, PARCH, a3)

def scene_pigs(cr, t):
    al = seg(t, S("x1")-0.3, S("x1")+0.2)*(1 - seg(t, S("o1")-0.5, S("o1")-0.1))
    a1 = al*(1 - seg(t, S("x2")-0.3, S("x2")))
    text(cr, "The pigs thrived", W/2, 420, 92, GOLDH, a1)
    for i, tx in enumerate((90, 260, 470, 680, 880, 1010)):
        tree(cr, tx, 1150 + (i % 2)*40, 1.3 + 0.2*(i % 3), a1)
    for i in range(5):
        st = S("x1") + 0.6 + 0.3*i
        p = seg(t, st, st + 2.6, lambda x: clamp(x))
        pig(cr, -120 + 1300*p, 1330 + 60*(i % 3), 0.8, a1*(1 if p < 0.98 else 0), col=PARCH if i % 2 else DUST, t=t)
    text(cr, "some ran wild in the forests", W/2, 1640, 50, PARCH, seg(t, S("x1")+1.4, S("x1")+1.8)*a1, False)
    # x2: thousands
    a2 = seg(t, S("x2")-0.1, S("x2")+0.3)*al*(1 - seg(t, S("x3")-0.3, S("x3")))
    text(cr, "Within 10 years", W/2, 400, 72, PARCH, a2)
    n = int(8 + (1000 - 8)*seg(t, S("x2")+0.5, S("x2")+2.6, lambda x: clamp(x)**2))
    shown = min(n, 120)
    for i in range(shown):
        r, c = divmod(i, 10)
        pig(cr, 110 + c*95, 640 + r*80, 0.32, a2, col=GOLDH if i < 8 else DUST)
    lbl = f"{n:,} pigs" if n < 1000 else "thousands of pigs"
    tag(cr, lbl, W/2, 1720, 66, GOLDH, a2)
    text(cr, "on farms in Hispaniola", W/2, 1820, 42, DUST, seg(t, S("x2")+1.0, S("x2")+1.4)*a2, False)
    # x3: spread
    a3 = seg(t, S("x3")-0.1, S("x3")+0.3)*al*(1 - seg(t, S("x4")-0.3, S("x4")))
    text(cr, "Taken on every conquest", W/2, 420, 66, PARCH, a3)
    MX, MY, MW, MH = 60, 560, 960, 900
    sea(cr, MY, MY + MH, a3)
    caribbean(cr, MX, MY, MW, MH, a3, DUST)
    src = (MX + 0.9*MW, MY + 0.53*MH)
    dests = [("Cuba", (0.6, 0.45), (0.6, 0.62)), ("Mexico", (0.22, 0.62), (0.2, 0.86)), ("Florida", (0.66, 0.2), (0.82, 0.22))]
    for i, (nm, (dx, dy), (lx, ly)) in enumerate(dests):
        st = S("x3") + 0.8 + 0.7*i
        k = seg(t, st, st + 0.7, lambda x: clamp(x))
        dst = (MX + dx*MW, MY + dy*MH)
        mid = ((src[0] + dst[0])/2, min(src[1], dst[1]) - 80)
        dashed(cr, [src, mid, dst], k, a3)
        if k >= 1:
            pig(cr, dst[0], dst[1] - 10, 0.35, a3, col=GOLDH)
            tag(cr, nm, MX + lx*MW, MY + ly*MH, 44, PARCH, a3)
    text(cr, "Hispaniola", src[0] - 30, src[1] + 70, 34, GOLDH, a3, False)
    # x4: Las Casas
    a4 = seg(t, S("x4")-0.1, S("x4")+0.3)*al
    book_quill(cr, W/2 - 30, 640, 1.6, a4)
    tag(cr, "Bartolomé de las Casas", W/2, 950, 50, GOLDH, a4)
    q = seg(t, S("x4")+1.6, S("x4")+2.0)*al
    text(cr, "\"All the pigs in the Indies", W/2, 1140, 58, PARCH, q)
    text(cr, "came from those eight\"", W/2, 1220, 58, PARCH, q)
    for i in range(8):
        pig(cr, 150 + i*112, 1440, 0.42, seg(t, S("x4")+2.4 + 0.08*i, S("x4")+2.7 + 0.08*i, back)*al, col=GOLDH)

def scene_outro(cr, t):
    fe = 1 - seg(t, DUR-0.7, DUR-0.1)
    a1 = seg(t, S("o1")-0.2, S("o1")+0.3)*fe*(1 - seg(t, S("o3")-0.4, S("o3")))
    rk = seg(t, S("o1")+0.6, S("o1")+2.2)
    text(cr, "La Isabela", W/2, 420, 92, PARCH, a1)
    town(cr, W/2, 1000, 820, a1*(1 - 0.5*rk), ruin=rk)
    kk = seg(t, S("o1")+1.8, S("o1")+2.3, back)
    cr.save(); cr.translate(W/2, 1170); cr.scale(0.6+0.4*kk, 0.6+0.4*kk)
    text(cr, "ABANDONED", 0, 0, 100, CRIMSON, clamp(kk)*a1); cr.restore()
    text(cr, "within a few years", W/2, 1260, 42, DUST, seg(t, S("o1")+2.0, S("o1")+2.4)*a1, False)
    pa = seg(t, S("o2")-0.1, S("o2")+0.3, back)
    pig(cr, W/2 + 40, 1480, 1.6*clamp(pa) + 0.01, a1, col=GOLDH)
    text(cr, "The pigs stayed.", W/2, 1700, 72, GOLDH, seg(t, S("o2"), S("o2")+0.3)*a1)
    # o3: question
    q = seg(t, S("o3")-0.2, S("o3")+0.2)*fe
    text(cr, "What changed", W/2, 440, 86, PARCH, q)
    text(cr, "the Americas more?", W/2, 545, 86, PARCH, q)
    ca = seg(t, S("o3")+0.9, S("o3")+1.3)*fe
    for i, dx in enumerate((-70, 0, 70)):
        person(cr, 280 + dx, 760 + (i % 2)*20, 0.85, ca, hat=True)
    tag(cr, "the soldiers", 280, 1010, 50, PARCH, ca)
    text(cr, "or", W/2, 900, 50, DUST, seg(t, S("o3")+1.5, S("o3")+1.8)*fe, False)
    cb = seg(t, S("o3")+1.9, S("o3")+2.3)*fe
    pig(cr, 800, 820, 0.9, cb, col=GOLDH); horse(cr, 790, 700, 0.55, cb*0.0)
    sugarcane(cr, 940, 900, 110, cb, n=2)
    tag(cr, "the animals", 800, 1010, 50, GOLDH, cb)
    text(cr, "Tell us in the comments", W/2, 1300, 56, GOLDH, seg(t, S("o3")+2.6, S("o3")+3.0)*fe, False)

def frame(cr, t):
    cr.set_source_rgb(*NIGHT); cr.paint()
    if t < S("p1"): scene_hook(cr, t)
    if S("p1")-0.4 <= t < S("a1"): scene_buy(cr, t)
    if S("a1")-0.4 <= t < S("i1"): scene_cross(cr, t)
    if S("i1")-0.4 <= t < S("x1"): scene_town(cr, t)
    if S("x1")-0.4 <= t < S("o1"): scene_pigs(cr, t)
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
