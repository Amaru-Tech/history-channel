import sys, json, math, subprocess
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx
sys.argv = _argv
from hist_art import (caravel, castile, person, coin, tag, waves, moon, star, reef, canoe, chief, fort, flame,
                      cannon, smoke, tiller_boy, sleeper, cross_mark, hispaniola)
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep02"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; DUR = D["dur"]
def S(k): return CU[k][0]
def E(k): return CU[k][1]

def sea(cr, y0, y1, a):
    cr.set_source_rgba(*SEA, 0.25*a); cr.rectangle(0, y0, W, y1 - y0); cr.fill()

def wreck(cr, x, y, s, a, tilt):
    cr.save(); cr.translate(x, y); cr.rotate(tilt); caravel(cr, 0, 0, s, a, kind="nao", flag=True); cr.restore()

def scene_hook(cr, t):
    out = 1 - seg(t, S("b1")-0.5, S("b1")-0.1)
    a = out  # frame 0 fully drawn: platforms use it as the default cover
    text(cr, "Christmas Eve, 1492", W/2, 430, 64, DUST, a, False)
    text(cr, "Columbus lost", W/2, 540, 92, PARCH, a)
    text(cr, "his biggest ship.", W/2, 645, 92, GOLDH, a)
    moon(cr, 850, 870, 50, a*0.9)
    for i, (sx, sy) in enumerate(((180, 790), (330, 860), (620, 780), (980, 900), (90, 930))):
        star(cr, sx, sy + 50, 9 + 3*(i % 2), a*(0.5 + 0.5*math.sin(t*3 + i)), PARCH)
    sea(cr, 1250, 1700, a)
    waves(cr, 1270, a, t)
    hit = S("h3") + 1.9
    p = seg(t, 0.3, hit, lambda x: clamp(x))
    k = seg(t, hit, hit + 0.5, back)
    x = 900 - 420*p
    tilt = -0.22*clamp(k)
    reef(cr, 300, 1262, 220, seg(t, S("h3")+1.0, S("h3")+1.5)*out)
    wreck(cr, x, 1230 + 14*clamp(k), 1.5, a, tilt)
    text(cr, "Santa María", x + 20, 1360, 40, DUST, a*(1 - seg(t, hit, hit + 0.3)), False)
    ma = seg(t, S("h3"), S("h3")+0.4)*out
    text(cr, "around midnight", W/2, 1540, 56, PARCH, ma, False)
    ra = seg(t, hit, hit + 0.3)*out
    tag(cr, "REEF", 400, 1430, 54, CRIMSON, ra)
    text(cr, "less than 3 months after reaching the Americas", W/2, 750, 40, PARCH, seg(t, S("h2"), S("h2")+0.4)*out, False)

def scene_boy(cr, t):
    al = seg(t, S("b1")-0.3, S("b1")+0.2)*(1 - seg(t, S("g1")-0.5, S("g1")-0.1))
    text(cr, "How did it happen?", W/2, 420, 64, PARCH, al)
    sa = seg(t, S("b1"), S("b1")+0.4)*al
    sleeper(cr, W/2, 720, 1.4, sa, t)
    tag(cr, "Columbus: asleep on board", W/2, 900, 46, PARCH, sa)
    ba = seg(t, S("b1")+2.0, S("b1")+2.4)*al
    tiller_boy(cr, W/2 + 60, 1200, 1.5, ba)
    tag(cr, "a ship's boy at the tiller", W/2, 1420, 46, GOLDH, ba)
    fa = seg(t, S("b2"), S("b2")+0.3)*al
    k = seg(t, S("b2")+0.1, S("b2")+0.6)
    cross_mark(cr, W/2 + 20, 1170, 120, fa, CRIMSON, k)
    kk = seg(t, S("b2")+0.4, S("b2")+0.9, back)
    cr.save(); cr.translate(W/2, 1600); cr.scale(0.6+0.4*kk, 0.6+0.4*kk)
    text(cr, "FORBIDDEN", 0, 0, 110, CRIMSON, clamp(kk)*al); cr.restore()
    text(cr, "by Columbus's own orders", W/2, 1690, 42, DUST, seg(t, S("b2")+0.8, S("b2")+1.2)*al, False)

def scene_help(cr, t):
    al = seg(t, S("g1")-0.3, S("g1")+0.2)*(1 - seg(t, S("f1")-0.5, S("f1")-0.1))
    ca = seg(t, S("g1")+0.8, S("g1")+1.3)*al*(1 - seg(t, S("g2")-0.2, S("g2")+0.2))
    chief(cr, W/2, 430, 1.4, ca)
    tag(cr, "Guacanagarí", W/2, 690, 52, GOLDH, ca)
    text(cr, "Taíno chief", W/2, 765, 42, DUST, ca, False)
    sea(cr, 900, 1500, al)
    waves(cr, 1180, al*0.6, t)
    wreck(cr, 240, 1120, 1.2, al, -0.22)
    reef(cr, 130, 1150, 200, al)
    for i in range(3):
        st = S("g1") + 1.6 + 0.35*i
        p = seg(t, st, st + 2.2)
        x = 1180 - 640*p + 40*i
        canoe(cr, x, 1020 + 130*i, 0.9, seg(t, st, st + 0.3)*al, rowers=2)
        if p > 0.95:
            rbar(cr, x + 40, 965 + 130*i, 34, 28, GOLDH, al)
    text(cr, "canoes saved the cargo", W/2, 1600, 50, PARCH, seg(t, S("g1")+2.6, S("g1")+3.0)*al, False)
    ga = seg(t, S("g2"), S("g2")+0.4)*al
    text(cr, "Columbus wrote:", W/2, 480, 50, DUST, ga, False)
    text(cr, "it was God's will", W/2, 590, 84, GOLDH, ga)

def scene_fort(cr, t):
    al = seg(t, S("f1")-0.3, S("f1")+0.2)*(1 - seg(t, S("r1")-0.5, S("r1")-0.1))
    wa = al*(1 - seg(t, S("f1")+0.8, S("f1")+2.2))
    wreck(cr, W/2, 1150, 1.8, wa, -0.18)
    text(cr, "from ship...", W/2, 420, 70, DUST, seg(t, S("f1"), S("f1")+0.4)*al*(1 - seg(t, S("f2")-0.3, S("f2"))), False)
    text(cr, "...to fort", W/2, 520, 70, PARCH, seg(t, S("f1")+1.4, S("f1")+1.8)*al*(1 - seg(t, S("f2")-0.3, S("f2"))), True)
    # planks flying
    for i in range(8):
        st = S("f1") + 0.6 + 0.15*i
        p = seg(t, st, st + 1.0)
        if 0 < p < 1:
            x0, y0 = W/2 - 100 + 30*i, 1080; x1, y1 = W/2 - 260 + 65*i, 1250
            xx = x0 + (x1 - x0)*p; yy = y0 + (y1 - y0)*p - 160*math.sin(p*math.pi)
            cr.save(); cr.translate(xx, yy); cr.rotate(p*3 + i)
            cr.set_source_rgba(*DUST, al); cr.rectangle(-40, -7, 80, 14); cr.fill(); cr.restore()
    fa = seg(t, S("f1")+1.2, S("f1")+2.4)*al
    if fa > 0:
        cr.save(); cr.rectangle(0, 1300 - 420*fa, W, 600); cr.clip()
        fort(cr, W/2, 1300, 640, al); cr.restore()
    la = seg(t, S("f1")+2.0, S("f1")+2.4)*al
    hispaniola(cr, 340, 650, 400, 190, la, DUST)
    dot(cr, 340 + 0.2*400, 650 + 0.3*190, 12, GOLDH, la)
    text(cr, "north coast of Hispaniola, today's Haiti", W/2, 920, 38, PARCH, la, False)
    na = seg(t, S("f2"), S("f2")+0.4)*al
    text(cr, "LA NAVIDAD", W/2, 500, 110, GOLDH, na)
    star(cr, W/2, 340, 46, seg(t, S("f2")+1.3, S("f2")+1.7, back)*al)
    text(cr, "\"Christmas\"", W/2, 600, 56, PARCH, seg(t, S("f2")+1.3, S("f2")+1.7)*al, False)
    text(cr, "first Spanish settlement in the Americas", W/2, 1390, 38, DUST, seg(t, S("f2")+0.4, S("f2")+0.8)*al, False)
    # 39 men
    ma = seg(t, S("f3")-0.1, S("f3")+0.3)*al
    n = int(39*seg(t, S("f3"), S("f3")+1.5, lambda x: clamp(x)))
    for i in range(n):
        r, c = divmod(i, 13)
        cx, cy = 150 + c*65, 1500 + r*80
        dot(cr, cx, cy - 18, 12, PARCH, ma); rbar(cr, cx - 12, cy - 4, 24, 34, DUST, ma)
    text(cr, f"{n} men", W/2, 1790, 70, GOLDH, ma)
    text(cr, "stayed to look for gold", W/2, 1855, 40, DUST, seg(t, S("f3")+1.2, S("f3")+1.6)*al, False)

def scene_return(cr, t):
    al = seg(t, S("r1")-0.3, S("r1")+0.2)*(1 - seg(t, S("o1")-0.5, S("o1")-0.1))
    a1 = al*(1 - seg(t, S("r2")-0.3, S("r2")))
    text(cr, "Almost a year later", W/2, 320, 72, PARCH, al)
    text(cr, "November 1493", W/2, 430, 90, GOLDH, seg(t, S("r1")+0.8, S("r1")+1.2)*al)
    text(cr, "Columbus comes back", W/2, 515, 50, DUST, seg(t, S("r1")+1.2, S("r1")+1.6)*a1, False)
    sea(cr, 700, 1500, a1)
    n = int(17*seg(t, S("r1")+1.6, S("r1")+3.4, lambda x: clamp(x)))
    for i in range(n):
        r, c = divmod(i, 6)
        x = 150 + c*155 + (r % 2)*70 - 20*math.sin(t + i)
        caravel(cr, x, 820 + r*210, 0.75, a1, kind="caravel" if i else "nao", flag=(i == 0))
    text(cr, f"{n} ships", W/2, 1600, 72, PARCH, seg(t, S("r1")+1.6, S("r1")+2.0)*a1)
    # cannons
    a2 = seg(t, S("r2")-0.1, S("r2")+0.3)*al*(1 - seg(t, S("r3")-0.3, S("r3")))
    for i, ft in enumerate((S("r2")+0.5, S("r2")+1.0)):
        cy = 900 + 260*i
        rec = seg(t, ft, ft + 0.15) * (1 - seg(t, ft + 0.15, ft + 0.5))
        cannon(cr, 260 - 30*rec, cy, 1.4, a2)
        smoke(cr, 400, cy - 40, seg(t, ft, ft + 1.4, lambda x: clamp(x)), a2)
        if ft <= t < ft + 0.12: dot(cr, 400, cy - 40, 40, GOLDH, a2)
    na = seg(t, S("r2")+1.4, S("r2")+1.8)*a2
    text(cr, "no answer", W/2, 1500, 80, DUST, na)
    # burned fort
    a3 = seg(t, S("r3")-0.1, S("r3")+0.3)*al
    fort(cr, W/2, 1250, 640, a3, burn=1.0, t=t, flames=False)
    for i in range(4):  # cold ashes: thin smoke wisps
        ph = (t*0.35 + i*0.27) % 1
        dot(cr, W/2 - 220 + 140*i + 20*math.sin(ph*6), 1180 - 160*ph, 10 + 22*ph, DUST, a3*0.5*(1 - ph))
    kk = seg(t, S("r3")+1.7, S("r3")+2.2, back)
    cr.save(); cr.translate(W/2, 1460); cr.scale(0.6+0.4*kk, 0.6+0.4*kk)
    text(cr, "All 39 dead", 0, 0, 100, CRIMSON, clamp(kk)*al); cr.restore()
    text(cr, "already burned when he arrived", W/2, 1560, 42, DUST, seg(t, S("r3")+0.2, S("r3")+0.6)*al, False)

def scene_outro(cr, t):
    fe = 1 - seg(t, DUR-0.7, DUR-0.1)
    a1 = seg(t, S("o1")-0.2, S("o1")+0.3)*fe*(1 - seg(t, S("o2")-0.3, S("o2")+0.1))
    text(cr, "Who did it?", W/2, 420, 84, PARCH, a1)
    ca = seg(t, S("o1")+0.3, S("o1")+0.7)*a1
    chief(cr, 270, 640, 1.1, ca, col=DUST)
    tag(cr, "Caonabo", 270, 880, 46, GOLDH, ca)
    text(cr, "a rival chief", 270, 950, 36, DUST, ca, False)
    text(cr, "or", W/2, 800, 50, DUST, seg(t, S("o1")+2.2, S("o1")+2.6)*a1, False)
    ma = seg(t, S("o1")+2.4, S("o1")+2.8)*a1
    for i, dx in enumerate((-70, 0, 70)):
        person(cr, 790 + dx, 650 + (i % 2)*20, 0.75, ma, hat=(i != 1))
    tag(cr, "the men", 790, 880, 46, PARCH, ma)
    text(cr, "fighting over gold and women", 790, 950, 34, DUST, ma, False)
    for i in range(5):
        coin(cr, 690 + 50*i, 1040, 22, seg(t, S("o1")+3.3 + 0.1*i, S("o1")+3.6 + 0.1*i)*a1)
    # map
    m = seg(t, S("o2")-0.2, S("o2")+0.3)*fe
    text(cr, "Where was La Navidad?", W/2, 420, 72, PARCH, m)
    sea(cr, 520, 1020, m)
    hispaniola(cr, 140, 560, 800, 420, m, DUST)
    text(cr, "Hispaniola", 640, 790, 40, NIGHT, m)
    qk = seg(t, S("o2")+0.6, S("o2")+1.0, back)
    for i, (qx, qy) in enumerate(((300, 690), (380, 650), (250, 740))):
        dot(cr, qx, qy, 12, GOLDH, clamp(qk)*m*(0.5 + 0.5*math.sin(t*4 + i)))
    text(cr, "?", 330, 640, 90, GOLDH, clamp(qk)*m)
    text(cr, "exact site: never confirmed", W/2, 1090, 42, DUST, seg(t, S("o2")+0.8, S("o2")+1.2)*fe, False)
    q = seg(t, S("o3")-0.1, S("o3")+0.3)*fe
    text(cr, "Who was to blame?", W/2, 1300, 80, GOLDH, q)
    ca2 = seg(t, S("o3")+0.3, S("o3")+0.7)*fe
    tag(cr, "Caonabo", 300, 1480, 46, PARCH, ca2)
    text(cr, "or", W/2, 1470, 44, DUST, ca2, False)
    tag(cr, "the 39 men", 780, 1480, 46, PARCH, ca2)
    text(cr, "Tell us in the comments", W/2, 1700, 52, GOLDH, seg(t, S("o3")+0.6, S("o3")+1.0)*fe, False)

def frame(cr, t):
    cr.set_source_rgb(*NIGHT); cr.paint()
    if t < S("b1"): scene_hook(cr, t)
    if S("b1")-0.4 <= t < S("g1"): scene_boy(cr, t)
    if S("g1")-0.4 <= t < S("f1"): scene_help(cr, t)
    if S("f1")-0.4 <= t < S("r1"): scene_fort(cr, t)
    if S("r1")-0.4 <= t < S("o1"): scene_return(cr, t)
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
