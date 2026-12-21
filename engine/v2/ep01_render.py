import sys, json, math, subprocess
sys.path.insert(0, "/home/claude")
_argv = sys.argv; sys.argv = ["x", "none"]
from pizza import rbar, line
from render2 import cairo, W, H, FPS, clamp, ease, back, seg, text, dot, hx
sys.argv = _argv
from hist_art import papal_tiara, caravel, castile, portugal, person, americas, oldworld, coin, tag, waves
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")
EP = "/home/claude/hep01"
D = json.load(open(EP + "/cues.json")); CU = D["cues"]; DUR = D["dur"]
def S(k): return CU[k][0]

def sea(cr, y0, y1, a):
    cr.set_source_rgba(*SEA, 0.25*a); cr.rectangle(0, y0, W, y1 - y0); cr.fill()

def scene_hook(cr, t):
    out = 1 - seg(t, S("m1")-0.5, S("m1")-0.1)
    a = out  # frame 0 fully drawn: platforms use it as the default cover
    text(cr, "He found a new continent", W/2, 520, 74, PARCH, a)
    text(cr, "and never knew it.", W/2, 620, 90, GOLDH, a)
    sa = seg(t, S("h2")-0.2, S("h2")+0.3)*out
    sea(cr, 860, 1360, sa)
    text(cr, "1492", W/2, 830, 120, GOLDH, sa)
    p = seg(t, S("h2")+0.3, S("m1"), lambda x: clamp(x))
    waves(cr, 1260, sa, t)
    for i, (nm, kind, dx, dy, sc) in enumerate((("Niña", "caravel", 0, 30, 0.8), ("Pinta", "caravel", 260, 10, 0.85), ("Santa María", "nao", 520, 0, 1.0))):
        x = 260 + dx - 140*p
        caravel(cr, x, 1200 + dy, sc, sa, kind=kind, flag=(kind == "nao"))
        text(cr, nm, x, 1330 + dy*0.3, 34, DUST, seg(t, S("h2")+0.8+0.2*i, S("h2")+1.2+0.2*i)*out, False)
    text(cr, "sailing west, to reach Japan", W/2, 1470, 48, DUST, seg(t, S("h2")+1.5, S("h2")+1.9)*out, False)
    tag(cr, "Christopher Columbus", W/2, 1590, 52, PARCH, seg(t, S("h2")+0.4, S("h2")+0.8)*out)

def scene_math(cr, t):
    a_in = seg(t, S("m1")-0.3, S("m1")+0.2)
    out = 1 - seg(t, S("s1")-0.5, S("s1")-0.1)
    al = a_in*out
    text(cr, "Canary Islands to Japan", W/2, 400, 64, PARCH, al)
    X0, MAXW = 140, 800
    g1 = seg(t, S("m1")+0.4, S("m1")+1.4)
    text(cr, "Columbus thought", X0, 560, 46, DUST, al, False, "left")
    rbar(cr, X0, 590, MAXW*4500/19600*g1, 90, GOLDH, al)
    text(cr, f"{4500*g1:,.0f} km", X0 + MAXW*4500/19600 + 24, 652, 54, GOLDH, seg(t, S("m1")+1.2, S("m1")+1.5)*out, True, "left")
    g2 = seg(t, S("m2")+0.2, S("m2")+2.0)
    a2 = seg(t, S("m2"), S("m2")+0.3)*out
    text(cr, "The real distance", X0, 790, 46, DUST, a2, False, "left")
    rbar(cr, X0, 820, MAXW*g2, 90, PARCH, a2)
    text(cr, f"{19600*g2:,.0f} km", X0 + MAXW, 980, 54, PARCH, a2, True, "right")
    k = seg(t, S("m2")+2.2, S("m2")+2.7, back)
    cr.save(); cr.translate(W/2, 1130); cr.scale(0.6+0.4*k, 0.6+0.4*k)
    text(cr, "×4", 0, 0, 150, CRIMSON, clamp(k)*out); cr.restore()
    # America in the way
    ma = seg(t, S("m3"), S("m3")+0.4)*out
    sea(cr, 1260, 1700, ma)
    text(cr, "Spain", 900, 1650, 40, DUST, ma); text(cr, "Japan", 170, 1650, 40, DUST, ma)
    dot(cr, 900, 1480, 14, DUST, ma); dot(cr, 170, 1480, 14, DUST, ma)
    am = seg(t, S("m3")+0.6, S("m3")+1.2, back)
    if am > 0:
        cr.save(); cr.translate(520, 1480); cr.scale(clamp(am), clamp(am)); americas(cr, -110, -200, 220, 400, ma, GOLDH); cr.restore()
        text(cr, "America", 330, 1330, 48, GOLDH, clamp(am)*out)
    sp = seg(t, S("m3")+0.2, S("m3")+2.4, lambda x: clamp(x))
    caravel(cr, 880 - 230*sp, 1470, 0.5, ma, kind="nao")

def scene_sailor(cr, t):
    a_in = seg(t, S("s1")-0.3, S("s1")+0.2)
    out = 1 - seg(t, S("t1")-0.5, S("t1")-0.1)
    al = a_in*out
    text(cr, "October 12, 1492", W/2, 400, 60, DUST, al, False)
    k = seg(t, S("s1")+2.6, S("s1")+3.0, back)
    cr.save(); cr.translate(W/2-180, 560); cr.scale(0.6+0.4*k, 0.6+0.4*k)
    text(cr, "LAND!", 0, 0, 130, GOLDH, clamp(k)*al); cr.restore()
    # horizon island + Pinta with lookout (fades before the people tags)
    pa = al*(1 - seg(t, S("s2")-0.3, S("s2")+0.1))
    cr.set_source_rgba(*SEA, 0.25*pa); cr.rectangle(0, 900, W, 480); cr.fill()
    cr.save(); cr.translate(230, 1000); cr.scale(120, 22); cr.arc(0, 0, 1, math.pi, 2*math.pi); cr.restore()
    cr.set_source_rgba(*GOLDH, pa); cr.fill()
    text(cr, "Guanahani", 230, 1060, 38, GOLDH, pa, False)
    caravel(cr, 700, 1200, 1.6, pa, kind="caravel", lookout=True)
    text(cr, "the Pinta", 700, 1330, 40, DUST, pa, False)
    # two people as tags
    ra = seg(t, S("s1")+0.6, S("s1")+1.0)*out
    tag(cr, "Rodrigo de Triana", 700, 760, 46, PARCH, ra*(1 - seg(t, S("s2")-0.3, S("s2")+0.1)))
    rb = seg(t, S("s2")-0.1, S("s2")+0.3)*out
    person(cr, 290, 700, 1.0, rb, hat=False)
    tag(cr, "Rodrigo de Triana", 290, 920, 40, PARCH, rb)
    text(cr, "saw land first", 290, 985, 36, DUST, rb, False)
    ca = seg(t, S("s2")+0.3, S("s2")+0.7)*out
    person(cr, 790, 700, 1.0, ca, hat=True)
    tag(cr, "Columbus", 790, 920, 40, PARCH, ca)
    text(cr, "\"saw a light\"", 790, 985, 36, DUST, ca, False)
    # reward
    rw = seg(t, S("s2"), S("s2")+0.4)*out
    text(cr, "The reward", W/2, 1120, 52, DUST, rw, False)
    text(cr, "10,000 maravedís", W/2, 1220, 80, GOLDH, rw)
    text(cr, "every year, for life", W/2, 1295, 46, PARCH, seg(t, S("s2")+0.6, S("s2")+1.0)*out, False)
    mv = seg(t, S("s2")+1.4, S("s2")+2.5)
    for i in range(6):
        cx0, cx1 = 290 + (i % 3 - 1)*50, 790 + (i % 3 - 1)*50
        cy = 1430 + (i // 3)*70
        x = cx0 + (cx1 - cx0)*mv
        coin(cr, x, cy - 40*math.sin(mv*math.pi), 30, rw*seg(t, S("s2")+0.3+0.08*i, S("s2")+0.6+0.08*i))

    kept = seg(t, S("s2")+2.3, S("s2")+2.7)*out
    text(cr, "Columbus kept it", W/2, 1680, 60, CRIMSON, kept)

def scene_line(cr, t):
    a = seg(t, S("t1")-0.3, S("t1")+0.2)*(1 - seg(t, S("n1")-0.5, S("n1")-0.1))
    papal_tiara(cr, W/2, 300, 0.9, seg(t, S("t1")+0.3, S("t1")+0.8)*a)
    text(cr, "1493", W/2, 430, 110, GOLDH, a)
    text(cr, "The Pope split the world", W/2, 525, 60, PARCH, a)
    text(cr, "Pope Alexander VI", W/2, 600, 42, DUST, seg(t, S("t1")+0.6, S("t1")+1.0)*a, False)
    gx, gy, gr = W/2, 1060, 380
    cr.set_source_rgba(*SEA, 0.35*a); cr.arc(gx, gy, gr, 0, 2*math.pi); cr.fill()
    cr.save(); cr.arc(gx, gy, gr, 0, 2*math.pi); cr.clip()
    americas(cr, gx - 330, gy - 330, 300, 620, a*0.9)
    oldworld(cr, gx + 60, gy - 300, 320, 560, a*0.9)
    lp = seg(t, S("t1")+1.4, S("t1")+2.8)
    if lp > 0:
        cr.set_source_rgba(*CRIMSON, a); cr.set_line_width(8); cr.set_dash([26, 16])
        cr.move_to(gx - 20, gy - gr); cr.line_to(gx - 20, gy - gr + 2*gr*lp); cr.stroke(); cr.set_dash([])
    cr.restore()
    la = seg(t, S("t2")-0.1, S("t2")+0.4)*a
    castile(cr, 150, 1500, 90, la); text(cr, "SPAIN", 195, 1660, 54, GOLDH, la); text(cr, "west", 195, 1715, 38, DUST, la, False)
    portugal(cr, 840, 1490, 90, la); text(cr, "PORTUGAL", 885, 1660, 54, PARCH, la); text(cr, "east", 885, 1715, 38, DUST, la, False)
    text(cr, "1494: line moved by the Treaty of Tordesillas", W/2, 1830, 40, DUST, seg(t, S("t2")+1.0, S("t2")+1.4)*a, False)

def scene_name(cr, t):
    a = seg(t, S("n1")-0.3, S("n1")+0.2)*(1 - seg(t, S("o1")-0.5, S("o1")-0.1))
    text(cr, "1507", W/2, 420, 120, GOLDH, a)
    tag(cr, "Martin Waldseemüller", W/2, 590, 50, PARCH, seg(t, S("n1")+2.2, S("n1")+2.6)*a)
    text(cr, "German mapmaker", W/2, 670, 42, DUST, seg(t, S("n1")+2.4, S("n1")+2.8)*a, False)
    # map scroll
    sa = seg(t, S("n1")+0.6, S("n1")+1.2)*a
    rbar(cr, 140, 760, 800, 600, PARCH, sa*0.92)
    cr.set_source_rgba(*DUST, sa*0.5); cr.set_line_width(2)
    for k in range(1, 6): cr.move_to(140, 760 + k*100); cr.line_to(940, 760 + k*100)
    for k in range(1, 8): cr.move_to(140 + k*100, 760); cr.line_to(140 + k*100, 1360)
    cr.stroke()
    americas(cr, 210, 790, 280, 540, sa, DUST)
    oldworld(cr, 600, 800, 300, 500, sa*0.8, DUST)
    word = "AMERICA"
    n = int(len(word)*seg(t, S("n2")+3.0, S("n2")+3.8, lambda x: clamp(x)))
    text(cr, word[:n], 345, 1190, 44, CRIMSON, a)

    tag(cr, "after Amerigo Vespucci", W/2, 1490, 52, PARCH, seg(t, S("n2")+0.2, S("n2")+0.6)*a)
    text(cr, "\"Mundus Novus\": a new world", W/2, 1580, 46, DUST, seg(t, S("n2")+1.6, S("n2")+2.0)*a, False)

def scene_outro(cr, t):
    fe = 1 - seg(t, DUR-0.7, DUR-0.1)
    text(cr, "Columbus died in 1506.", W/2, 600, 70, DUST, seg(t, S("o1")-0.2, S("o1")+0.2)*fe, False)
    k = seg(t, S("o1")+1.9, S("o1")+2.4, back)
    cr.save(); cr.translate(W/2, 760); cr.scale(0.6+0.4*k, 0.6+0.4*k)
    text(cr, "Still sure he had", 0, 0, 84, GOLDH, clamp(k)*fe)
    text(cr, "reached Asia.", 0, 100, 84, GOLDH, clamp(k)*fe); cr.restore()
    person(cr, W/2, 340, 0.9, seg(t, S("o1")-0.2, S("o1")+0.3)*fe*(1 - seg(t, S("o2")-0.2, S("o2")+0.2)), hat=True)
    q = seg(t, S("o2"), S("o2")+0.4)*fe
    text(cr, "Who deserved the name?", W/2, 1110, 68, PARCH, q)
    ca = seg(t, S("o2")+0.5, S("o2")+0.9)*fe; ra = seg(t, S("o2")+0.7, S("o2")+1.1)*fe
    person(cr, 250, 1300, 1.0, ca, hat=True)
    person(cr, 760, 1300, 1.0, ra, hat=False, col=SEA)
    tag(cr, "Columbus", 250, 1530, 46, PARCH, ca)
    tag(cr, "Amerigo Vespucci", 760, 1530, 46, GOLDH, ra)
    text(cr, "saw a new world", 760, 1600, 36, DUST, ra, False)
    text(cr, "got there first", 250, 1600, 36, DUST, ca, False)
    text(cr, "or", 448, 1520, 44, DUST, seg(t, S("o2")+0.6, S("o2")+1.0)*fe, False)
    text(cr, "Tell us in the comments", W/2, 1740, 48, GOLDH, seg(t, S("o2")+1.2, S("o2")+1.6)*fe, False)

def lookout_icon(cr, x, y, a):
    """Mast with crow's nest and the lookout pointing at land (bottom of mast at y)."""
    if a <= 0.01: return
    cr.set_source_rgba(*DUST, a); cr.set_line_width(10)
    cr.move_to(x, y); cr.line_to(x, y - 160); cr.stroke()
    cr.rectangle(x - 34, y - 130, 68, 34); cr.fill()
    cr.set_source_rgba(*PARCH, a); cr.arc(x, y - 150, 18, 0, 2*math.pi); cr.fill()
    cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(x - 10, y - 140); cr.line_to(x - 58, y - 182); cr.stroke()

def frame(cr, t):
    cr.set_source_rgb(*NIGHT); cr.paint()
    if t < S("m1"): scene_hook(cr, t)
    if S("m1")-0.4 <= t < S("s1"): scene_math(cr, t)
    if S("s1")-0.4 <= t < S("t1"): scene_sailor(cr, t)
    if S("t1")-0.4 <= t < S("n1"): scene_line(cr, t)
    if S("n1")-0.4 <= t < S("o1"): scene_name(cr, t)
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
