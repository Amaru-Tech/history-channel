# Shared drawings for the history channel (palette-only)
import math
from render2 import cairo, hx, text
from pizza import rbar
NIGHT, PARCH, DUST = hx("#16130F"), hx("#F3EBDD"), hx("#8C8274")
GOLDH, CRIMSON, SEA, PANEL = hx("#D9A441"), hx("#B3412F"), hx("#3E6E7E"), hx("#2A251E")

def caravel(cr, x, y, s, a, kind="caravel", flag=False, lookout=False, face=-1):
    """Side view, bow pointing left when face=-1. kind 'nao' = Santa Maria (3 square sails, bigger castles)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s*(-face), s)  # face=-1 -> bow left
    # hull
    cr.set_source_rgba(*DUST, a)
    cr.move_to(-95, -10); cr.curve_to(-85, 30, 60, 34, 80, 10); cr.line_to(95, -30); cr.line_to(70, -28)
    cr.line_to(60, -10); cr.line_to(-70, -10); cr.line_to(-100, -28); cr.close_path(); cr.fill()
    # stern castle (right side, x>0) and fore castle
    cr.rectangle(52, -46, 42, 20); cr.fill()
    if kind == "nao": cr.rectangle(-98, -40, 30, 14); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.6); cr.set_line_width(3)
    cr.move_to(-80, 4); cr.line_to(70, 4); cr.stroke()
    # masts
    cr.set_source_rgba(*PARCH, a); cr.set_line_width(5)
    masts = [(-30, 150), (25, 130)] if kind == "nao" else [(-25, 135), (30, 115)]
    for mx, mh in masts:
        cr.move_to(mx, -10); cr.line_to(mx, -10 - mh); cr.stroke()
    # sails: square with red cross (nao: square on both), caravel rear = lateen
    for i, (mx, mh) in enumerate(masts):
        top = -10 - mh + 14
        if kind == "nao" or i == 0:
            w = 64 if kind == "nao" else 58; h = mh*0.62
            cr.set_source_rgba(*PARCH, a)
            cr.move_to(mx - w/2, top); cr.curve_to(mx - w/2 - 8, top + h/2, mx - w/2 - 8, top + h/2, mx - w/2, top + h)
            cr.line_to(mx + w/2, top + h); cr.curve_to(mx + w/2 - 6, top + h/2, mx + w/2 - 6, top + h/2, mx + w/2, top); cr.close_path(); cr.fill()
            cr.set_source_rgba(*CRIMSON, a); cr.set_line_width(7)
            cy = top + h/2
            cr.move_to(mx - 14, cy); cr.line_to(mx + 14, cy); cr.move_to(mx, cy - 16); cr.line_to(mx, cy + 16); cr.stroke()
        else:
            cr.set_source_rgba(*PARCH, a)
            cr.move_to(mx, top - 6); cr.line_to(mx + 52, top + mh*0.62); cr.line_to(mx - 4, top + mh*0.62); cr.close_path(); cr.fill()
    if flag:
        mx, mh = masts[0]; fy = -10 - mh
        cr.set_source_rgba(*PARCH, a); cr.set_line_width(3); cr.move_to(mx, fy); cr.line_to(mx, fy - 10); cr.stroke()
        castile(cr, mx - 34, fy - 40, 30, a)
    if lookout:
        mx, mh = masts[0]; ny = -10 - mh + 4
        cr.set_source_rgba(*DUST, a); cr.rectangle(mx - 12, ny - 4, 24, 14); cr.fill()
        cr.set_source_rgba(*PARCH, a); cr.arc(mx, ny - 14, 8, 0, 2*math.pi); cr.fill()
        cr.set_line_width(4); cr.move_to(mx - 4, ny - 8); cr.line_to(mx - 24, ny - 26); cr.stroke()
    cr.restore()

def castile(cr, x, y, w, a):
    """Simplified banner of Castile and Leon (quartered)."""
    h = w
    q = w/2
    for i, j, col in ((0, 0, CRIMSON), (1, 1, CRIMSON), (1, 0, PARCH), (0, 1, PARCH)):
        cr.set_source_rgba(*col, a); cr.rectangle(x + i*q, y + j*q, q, q); cr.fill()
    for i, j in ((0, 0), (1, 1)):  # castles
        cx, cy = x + i*q + q/2, y + j*q + q/2
        cr.set_source_rgba(*GOLDH, a); cr.rectangle(cx - q*0.28, cy - q*0.12, q*0.56, q*0.34); cr.fill()
        for k in (-1, 0, 1): cr.rectangle(cx + k*q*0.2 - q*0.06, cy - q*0.28, q*0.12, q*0.16); cr.fill()
    for i, j in ((1, 0), (0, 1)):  # lions as dust dots
        cx, cy = x + i*q + q/2, y + j*q + q/2
        cr.set_source_rgba(*DUST, a); cr.arc(cx, cy, q*0.22, 0, 2*math.pi); cr.fill()

def portugal(cr, x, y, w, a):
    """Simplified Portuguese shield with the five blue quinas."""
    cr.set_source_rgba(*PARCH, a)
    cr.move_to(x, y); cr.line_to(x + w, y); cr.line_to(x + w, y + w*0.7); cr.curve_to(x + w, y + w*1.05, x + w/2, y + w*1.2, x + w/2, y + w*1.2)
    cr.curve_to(x + w/2, y + w*1.2, x, y + w*1.05, x, y + w*0.7); cr.close_path(); cr.fill()
    cx, cy, d = x + w/2, y + w*0.55, w*0.24
    for dx, dy in ((0, 0), (-d, 0), (d, 0), (0, -d), (0, d)):
        cr.set_source_rgba(*SEA, a); cr.rectangle(cx + dx - w*0.08, cy + dy - w*0.09, w*0.16, w*0.18); cr.fill()

def person(cr, x, y, s, a, hat=True, col=DUST):
    """Simple 15th-century figure: cloak, head, flat cap."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a)
    cr.move_to(-40, 120); cr.curve_to(-40, 40, -30, 20, 0, 20); cr.curve_to(30, 20, 40, 40, 40, 120); cr.close_path(); cr.fill()
    cr.set_source_rgba(*PARCH, a); cr.arc(0, 0, 22, 0, 2*math.pi); cr.fill()
    if hat:
        cr.set_source_rgba(*CRIMSON, a); cr.save(); cr.translate(0, -16); cr.scale(30, 10); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
        cr.rectangle(-18, -32, 36, 14); cr.fill()
    cr.restore()

AMERICAS = [(0.30,0.02),(0.55,0.03),(0.70,0.10),(0.62,0.18),(0.55,0.28),(0.48,0.36),(0.42,0.42),(0.47,0.46),(0.56,0.50),
            (0.70,0.55),(0.66,0.66),(0.56,0.78),(0.50,0.92),(0.45,0.99),(0.42,0.88),(0.40,0.72),(0.36,0.58),(0.34,0.50),
            (0.30,0.44),(0.22,0.36),(0.14,0.24),(0.10,0.12),(0.18,0.05)]
def americas(cr, x, y, w, h, a, col=DUST):
    cr.set_source_rgba(*col, a)
    for i, (px, py) in enumerate(AMERICAS):
        (cr.move_to if i == 0 else cr.line_to)(x + px*w, y + py*h)
    cr.close_path(); cr.fill()
def oldworld(cr, x, y, w, h, a, col=DUST):
    pts = [(0.1,0.05),(0.6,0.02),(0.95,0.12),(0.9,0.3),(0.7,0.35),(0.6,0.5),(0.55,0.8),(0.45,0.95),(0.35,0.75),(0.2,0.45),(0.05,0.3)]
    cr.set_source_rgba(*col, a)
    for i, (px, py) in enumerate(pts):
        (cr.move_to if i == 0 else cr.line_to)(x + px*w, y + py*h)
    cr.close_path(); cr.fill()

def coin(cr, x, y, r, a):
    cr.set_source_rgba(*GOLDH, a); cr.arc(x, y, r, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.5); cr.set_line_width(3); cr.arc(x, y, r*0.7, 0, 2*math.pi); cr.stroke()

def tag(cr, s, x, y, size, col, a):
    if a <= 0.01: return
    cr.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s)[2]
    rbar(cr, x - w/2 - 24, y - size - 10, w + 48, size + 34, PANEL, a)
    text(cr, s, x, y, size, col, a)

def waves(cr, y, a, t):
    cr.set_source_rgba(*SEA, 0.6*a); cr.set_line_width(4)
    for row in range(3):
        yy = y + row*40
        cr.new_path()
        for i in range(0, 1100, 20):
            cr.line_to(i, yy + 6*math.sin(i/40 + t*2 + row))
        cr.stroke()

def papal_tiara(cr, x, y, s, a):
    """Papal tiara: beehive crown with three gold bands and a small cross. (x, y) = bottom centre."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*PARCH, a)
    cr.move_to(-50, 0); cr.curve_to(-58, -70, -36, -128, 0, -132); cr.curve_to(36, -128, 58, -70, 50, 0); cr.close_path(); cr.fill()
    cr.set_source_rgba(*GOLDH, a)
    for yy, hw in ((-12, 52), (-52, 52), (-92, 42)):
        cr.rectangle(-hw, yy - 9, 2*hw, 16); cr.fill()
    cr.rectangle(-4, -164, 8, 34); cr.fill(); cr.rectangle(-14, -154, 28, 8); cr.fill()
    cr.restore()

# --- added for episode 2 (La Navidad) ---
def moon(cr, x, y, r, a):
    """Crescent moon."""
    if a <= 0.01: return
    cr.push_group()
    cr.set_source_rgba(*PARCH, 1); cr.arc(x, y, r, 0, 2*math.pi); cr.fill()
    cr.set_operator(cairo.OPERATOR_CLEAR); cr.arc(x + r*0.45, y - r*0.2, r*0.9, 0, 2*math.pi); cr.fill()
    cr.pop_group_to_source(); cr.paint_with_alpha(a)

def star(cr, x, y, r, a, col=GOLDH, n=5):
    if a <= 0.01: return
    cr.set_source_rgba(*col, a)
    for i in range(2*n):
        ang = -math.pi/2 + i*math.pi/n; rr = r if i % 2 == 0 else r*0.45
        (cr.move_to if i == 0 else cr.line_to)(x + rr*math.cos(ang), y + rr*math.sin(ang))
    cr.close_path(); cr.fill()

def reef(cr, x, y, w, a):
    """Jagged rocks just above the waterline, base at y."""
    if a <= 0.01: return
    cr.set_source_rgba(*DUST, a)
    pts = [(0, 0), (0.08, -0.35), (0.16, -0.1), (0.27, -0.55), (0.38, -0.15), (0.5, -0.4), (0.62, -0.05), (0.75, -0.3), (0.88, -0.08), (1, 0)]
    for i, (px, py) in enumerate(pts):
        (cr.move_to if i == 0 else cr.line_to)(x + px*w, y + py*w*0.25)
    cr.close_path(); cr.fill()

def canoe(cr, x, y, s, a, rowers=2, col=DUST):
    """Taino dugout canoe with paddlers, centre at (x, y)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a)
    cr.move_to(-110, -12); cr.curve_to(-80, 22, 80, 22, 110, -12); cr.line_to(90, -2); cr.line_to(-90, -2); cr.close_path(); cr.fill()
    for i in range(rowers):
        px = -50 + i*100/max(1, rowers - 1) if rowers > 1 else 0
        cr.set_source_rgba(*PARCH, a); cr.arc(px, -40, 10, 0, 2*math.pi); cr.fill()
        cr.set_source_rgba(*col, a); cr.rectangle(px - 9, -30, 18, 28); cr.fill()
        cr.set_source_rgba(*GOLDH, a); cr.set_line_width(4)
        cr.move_to(px + 18, -38); cr.line_to(px - 10, 18); cr.stroke()
    cr.restore()

def chief(cr, x, y, s, a, col=SEA):
    """Taino cacique: body, head, feather crown, gold guanin disc on the chest."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for k in range(-3, 4):
        ang = -math.pi/2 + k*0.28
        cr.set_source_rgba(*(GOLDH if k % 2 == 0 else CRIMSON), a)
        cr.save(); cr.translate(0, -8); cr.rotate(ang + math.pi/2)
        cr.scale(9, 34); cr.arc(0, -1.3, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.set_source_rgba(*col, a)
    cr.move_to(-40, 120); cr.curve_to(-40, 40, -30, 20, 0, 20); cr.curve_to(30, 20, 40, 40, 40, 120); cr.close_path(); cr.fill()
    cr.set_source_rgba(*PARCH, a); cr.arc(0, 0, 22, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*GOLDH, a); cr.arc(0, 55, 13, 0, 2*math.pi); cr.fill()
    cr.restore()

def fort(cr, x, y, w, a, burn=0.0, t=0.0, flames=True):
    """Wooden palisade fort with a tower and a Castile flag, base centre (x, y). burn 0..1 chars it."""
    if a <= 0.01: return
    from render2 import mix
    wood = mix(DUST, NIGHT, 0.55*burn) if burn > 0 else DUST
    cr.save(); cr.translate(x, y)
    n = 11; pw = w/n
    for i in range(n):
        h = 120 + (i % 2)*14
        if burn > 0: h *= 1 - 0.55*burn*((i*37) % 5)/4
        px = -w/2 + i*pw
        cr.set_source_rgba(*wood, a)
        cr.move_to(px + 3, 0); cr.line_to(px + 3, -h); cr.line_to(px + pw/2, -h - 18); cr.line_to(px + pw - 3, -h); cr.line_to(px + pw - 3, 0); cr.close_path(); cr.fill()
    th = 230*(1 - 0.6*burn)
    cr.set_source_rgba(*wood, a); cr.rectangle(-46, -th, 92, th); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.7); cr.rectangle(-16, -th + 30, 32, 40); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.5); cr.set_line_width(3)
    cr.move_to(-w/2, -40); cr.line_to(w/2, -40); cr.stroke()
    if burn < 0.2:
        cr.set_source_rgba(*PARCH, a); cr.set_line_width(4); cr.move_to(0, -th); cr.line_to(0, -th - 90); cr.stroke()
        castile(cr, 2, -th - 90, 46, a*(1 - burn*5))
    if burn > 0 and flames:
        for i in range(7):
            fx = -w/2 + 40 + i*(w - 80)/6
            fl = 40 + 25*math.sin(t*9 + i*1.7)
            flame(cr, fx, -60 - (i % 3)*30, fl*burn, a)
    cr.restore()

def flame(cr, x, y, h, a):
    if a <= 0.01 or h <= 1: return
    for col, k in ((CRIMSON, 1.0), (GOLDH, 0.55)):
        hh = h*k
        cr.set_source_rgba(*col, a)
        cr.move_to(x, y - hh); cr.curve_to(x + hh*0.5, y - hh*0.4, x + hh*0.45, y, x, y)
        cr.curve_to(x - hh*0.45, y, x - hh*0.5, y - hh*0.4, x, y - hh); cr.fill()

def cannon(cr, x, y, s, a, face=1):
    """Lombard on a wooden bed, muzzle pointing right when face=1."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s*face, s)
    cr.set_source_rgba(*DUST, a); cr.rectangle(-70, -10, 130, 24); cr.fill()
    cr.arc(-40, 22, 18, 0, 2*math.pi); cr.fill(); cr.arc(30, 22, 18, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*PARCH, a)
    cr.move_to(-80, -44); cr.line_to(90, -34); cr.line_to(90, -10); cr.line_to(-80, -6); cr.close_path(); cr.fill()
    cr.set_source_rgba(*GOLDH, a)
    for bx in (-50, -10, 30, 70): cr.rectangle(bx, -44 + (bx + 80)*0.06, 8, 36 - (bx + 80)*0.02); cr.fill()
    cr.restore()

def smoke(cr, x, y, k, a):
    """Puff of smoke expanding with k 0..1."""
    if a <= 0.01 or k <= 0: return
    for i, (dx, dy, r) in enumerate(((0, 0, 30), (40, -20, 36), (80, 5, 28), (60, -55, 24))):
        cr.set_source_rgba(*DUST, a*(1 - k)*0.8)
        cr.arc(x + dx*k*1.6, y + dy*k*1.6, r*(0.4 + k), 0, 2*math.pi); cr.fill()

def tiller_boy(cr, x, y, s, a):
    """Small figure (ship's boy) holding a tiller bar."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*GOLDH, a); cr.set_line_width(9); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(-120, 40); cr.line_to(10, 10); cr.stroke()
    person(cr, 30, -30, 0.7, a, hat=False, col=SEA)
    cr.restore()

def sleeper(cr, x, y, s, a, t=0.0):
    """Columbus asleep in a bunk, with floating z's."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rbar(cr, -130, 10, 260, 40, PANEL, a)
    cr.set_source_rgba(*DUST, a)
    cr.move_to(-80, 10); cr.curve_to(-60, -40, 100, -40, 120, 10); cr.close_path(); cr.fill()
    cr.set_source_rgba(*PARCH, a); cr.arc(-95, -10, 22, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*CRIMSON, a); cr.save(); cr.translate(-100, -28); cr.scale(28, 9); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.restore()
    for i in range(3):
        ph = (t*0.7 + i/3) % 1
        text(cr, "z", x - 80*s + 40*ph*s + i*10, y - 70*s - 110*ph*s, (28 + 14*i)*s, PARCH, a*(1 - ph))

def cross_mark(cr, x, y, r, a, col=CRIMSON, k=1.0):
    if a <= 0.01 or k <= 0: return
    cr.set_source_rgba(*col, a); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    k1 = min(1, k*2); k2 = max(0, k*2 - 1)
    cr.move_to(x - r, y - r); cr.line_to(x - r + 2*r*k1, y - r + 2*r*k1); cr.stroke()
    if k2 > 0: cr.move_to(x + r, y - r); cr.line_to(x + r - 2*r*k2, y - r + 2*r*k2); cr.stroke()

HISPANIOLA = [(0.0,0.42),(0.08,0.30),(0.2,0.28),(0.3,0.18),(0.42,0.12),(0.55,0.10),(0.68,0.16),(0.8,0.22),(0.92,0.30),(1.0,0.45),
              (0.93,0.55),(0.82,0.62),(0.7,0.66),(0.6,0.75),(0.5,0.70),(0.42,0.78),(0.3,0.70),(0.22,0.62),(0.1,0.60),(0.18,0.50)]
def hispaniola(cr, x, y, w, h, a, col=DUST):
    """Rough outline of Hispaniola (Haiti west, Dominican Republic east)."""
    if a <= 0.01: return
    cr.set_source_rgba(*col, a)
    for i, (px, py) in enumerate(HISPANIOLA):
        (cr.move_to if i == 0 else cr.line_to)(x + px*w, y + py*h)
    cr.close_path(); cr.fill()

# --- added for episode 3 (second voyage, the eight pigs) ---
def pig(cr, x, y, s, a, col=None, face=1, t=None):
    """Side-view pig, centre (x, y), snout right when face=1. t animates the legs (running)."""
    if a <= 0.01: return
    col = col or PARCH
    cr.save(); cr.translate(x, y); cr.scale(s*face, s)
    cr.set_source_rgba(*col, a)
    cr.save(); cr.scale(62, 38); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()  # body
    cr.arc(52, -8, 26, 0, 2*math.pi); cr.fill()  # head
    cr.rectangle(70, -16, 20, 20); cr.fill()      # snout
    cr.move_to(42, -28); cr.line_to(52, -50); cr.line_to(62, -30); cr.close_path(); cr.fill()  # ear
    sw = 0 if t is None else 10*math.sin(t*14)
    for i, lx in enumerate((-40, -18, 22, 42)):
        d = sw if i % 2 == 0 else -sw
        cr.move_to(lx - 6, 20); cr.line_to(lx - 6 + d, 54); cr.line_to(lx + 6 + d, 54); cr.line_to(lx + 6, 20); cr.close_path(); cr.fill()
    cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(-60, -6); cr.curve_to(-80, -24, -84, 4, -72, -2); cr.stroke()  # tail
    cr.set_source_rgba(*NIGHT, a); cr.arc(58, -14, 4, 0, 2*math.pi); cr.fill()
    cr.arc(86, -8, 2.5, 0, 2*math.pi); cr.fill()
    cr.restore()

def horse(cr, x, y, s, a, col=None):
    """Side-view horse, centre of body (x, y), head right."""
    if a <= 0.01: return
    col = col or DUST
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a)
    cr.save(); cr.scale(70, 30); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.move_to(45, -20); cr.line_to(80, -80); cr.line_to(100, -78); cr.line_to(70, -5); cr.close_path(); cr.fill()  # neck
    cr.move_to(78, -88); cr.line_to(126, -62); cr.line_to(120, -48); cr.line_to(80, -60); cr.close_path(); cr.fill()  # head
    cr.move_to(82, -88); cr.line_to(86, -104); cr.line_to(92, -86); cr.close_path(); cr.fill()
    for lx in (-50, -32, 38, 56):
        cr.rectangle(lx - 6, 10, 12, 70); cr.fill()
    cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(-68, -10); cr.curve_to(-92, 0, -90, 40, -96, 56); cr.stroke()
    cr.set_source_rgba(*CRIMSON, a); cr.rectangle(-20, -32, 44, 22); cr.fill()  # saddle cloth
    cr.restore()

def sugarcane(cr, x, y, h, a, n=3):
    """A few sugarcane stalks with joints and leaves, base at (x, y)."""
    if a <= 0.01: return
    for k in range(n):
        sx = x + (k - (n - 1)/2)*26; hh = h*(0.85 + 0.15*((k*7) % 3)/2)
        cr.set_source_rgba(*GOLDH, a); cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_BUTT)
        cr.move_to(sx, y); cr.line_to(sx, y - hh); cr.stroke()
        cr.set_source_rgba(*NIGHT, a)
        for j in range(1, 5): cr.rectangle(sx - 7, y - hh*j/5 - 2, 14, 4); cr.fill()
        cr.set_source_rgba(*SEA, a); cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for d in (-1, 1):
            cr.move_to(sx, y - hh); cr.curve_to(sx + d*20, y - hh - 30, sx + d*40, y - hh - 20, sx + d*55, y - hh + 10); cr.stroke()

def tree(cr, x, y, s, a, col=None):
    """Tropical tree: trunk and round canopy, base at (x, y)."""
    if a <= 0.01: return
    col = col or SEA
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*DUST, a); cr.rectangle(-8, -90, 16, 90); cr.fill()
    cr.set_source_rgba(*col, a)
    for dx, dy, r in ((0, -130, 52), (-38, -105, 38), (38, -105, 38)):
        cr.arc(dx, dy, r, 0, 2*math.pi); cr.fill()
    cr.restore()

def house(cr, x, y, w, h, a, col=None, roof=None):
    if a <= 0.01: return
    col = col or DUST; roof = roof or CRIMSON
    cr.set_source_rgba(*col, a); cr.rectangle(x - w/2, y - h, w, h); cr.fill()
    cr.set_source_rgba(*roof, a); cr.move_to(x - w/2 - 10, y - h); cr.line_to(x, y - h - w*0.45); cr.line_to(x + w/2 + 10, y - h); cr.close_path(); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.7); cr.rectangle(x - w*0.12, y - h*0.5, w*0.24, h*0.5); cr.fill()

def town(cr, x, y, w, a, ruin=0.0):
    """Small colonial town: houses, a stone church with a cross, a big house. base centre (x, y)."""
    if a <= 0.01: return
    from render2 import mix
    col = mix(DUST, NIGHT, 0.5*ruin)
    for i, (dx, hw, hh) in enumerate(((-0.42, 90, 80), (-0.25, 80, 70), (0.22, 100, 90), (0.4, 80, 70))):
        hh2 = hh*(1 - 0.6*ruin*((i*3) % 4)/3)
        house(cr, x + dx*w, y, hw, hh2, a, col, roof=(CRIMSON if ruin < 0.5 else col))
    # church
    ch = 190*(1 - 0.45*ruin)
    cr.set_source_rgba(*PARCH if ruin < 0.5 else col, a); cr.rectangle(x - 60, y - ch, 120, ch); cr.fill()
    cr.move_to(x - 70, y - ch); cr.line_to(x, y - ch - 60); cr.line_to(x + 70, y - ch); cr.close_path(); cr.fill()
    if ruin < 0.5:
        cr.set_source_rgba(*GOLDH, a); cr.rectangle(x - 5, y - ch - 120, 10, 60); cr.fill(); cr.rectangle(x - 22, y - ch - 102, 44, 10); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.7); cr.arc(x, y - ch + 50, 18, 0, 2*math.pi); cr.fill(); cr.rectangle(x - 20, y - 70, 40, 70); cr.fill()

def crown(cr, x, y, w, a, col=None):
    """Royal crown, base centre (x, y)."""
    if a <= 0.01: return
    col = col or GOLDH
    cr.set_source_rgba(*col, a)
    cr.move_to(x - w/2, y); cr.line_to(x - w/2, y - w*0.55); cr.line_to(x - w/4, y - w*0.28); cr.line_to(x, y - w*0.65)
    cr.line_to(x + w/4, y - w*0.28); cr.line_to(x + w/2, y - w*0.55); cr.line_to(x + w/2, y); cr.close_path(); cr.fill()
    for px, py in ((-w/2, -w*0.55), (0, -w*0.65), (w/2, -w*0.55)):
        cr.set_source_rgba(*CRIMSON, a); cr.arc(x + px, y + py, w*0.06, 0, 2*math.pi); cr.fill()

def book_quill(cr, x, y, s, a):
    """Open book with a quill, centre (x, y)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*PARCH, a)
    for d in (-1, 1):
        cr.move_to(0, 10); cr.curve_to(d*40, -10, d*90, -10, d*130, 0); cr.line_to(d*130, 90); cr.curve_to(d*90, 80, d*40, 80, 0, 100); cr.close_path(); cr.fill()
    cr.set_source_rgba(*DUST, a); cr.set_line_width(4)
    for d in (-1, 1):
        for j in range(4):
            yy = 20 + j*16
            cr.move_to(d*20, yy + 6); cr.line_to(d*110, yy); cr.stroke()
    cr.set_source_rgba(*GOLDH, a)
    cr.move_to(60, 40); cr.curve_to(120, -40, 170, -110, 190, -130); cr.curve_to(170, -60, 120, 0, 64, 44); cr.close_path(); cr.fill()
    cr.restore()

def sick(cr, x, y, s, a):
    """Settler lying on a mat, with a fever mark."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    from pizza import rbar as _rb
    _rb(cr, -110, 10, 220, 24, PANEL, a)
    cr.set_source_rgba(*DUST, a); cr.move_to(-60, 10); cr.curve_to(-40, -30, 80, -30, 100, 10); cr.close_path(); cr.fill()
    cr.set_source_rgba(*PARCH, a); cr.arc(-80, -6, 20, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*CRIMSON, a)
    for k in range(3): cr.arc(-86 + k*14, -50 - (k % 2)*10, 5, 0, 2*math.pi); cr.fill()
    cr.restore()

def poly(cr, pts, x, y, w, h, a, col):
    if a <= 0.01: return
    cr.set_source_rgba(*col, a)
    for i, (px, py) in enumerate(pts):
        (cr.move_to if i == 0 else cr.line_to)(x + px*w, y + py*h)
    cr.close_path(); cr.fill()

# Rough Caribbean map in unit coords (x 0..1 west->east, y 0..1 north->south)
GULF_COAST = [(0.0,0.0),(0.62,0.0),(0.62,0.08),(0.66,0.10),(0.70,0.30),(0.67,0.34),(0.60,0.18),(0.50,0.14),(0.38,0.14),(0.24,0.18),
              (0.14,0.30),(0.12,0.48),(0.18,0.56),(0.26,0.52),(0.32,0.46),(0.30,0.62),(0.26,0.68),(0.20,0.78),(0.24,1.0),(0.0,1.0)]
CUBA = [(0.42,0.43),(0.52,0.38),(0.62,0.40),(0.72,0.45),(0.80,0.50),(0.78,0.53),(0.66,0.50),(0.56,0.47),(0.46,0.47)]
HISP_SMALL = [(0.82,0.52),(0.88,0.49),(0.95,0.51),(0.97,0.55),(0.90,0.57),(0.84,0.56)]
def caribbean(cr, x, y, w, h, a, col=None):
    col = col or DUST
    poly(cr, GULF_COAST, x, y, w, h, a, col)
    poly(cr, CUBA, x, y, w, h, a, col)
    poly(cr, HISP_SMALL, x, y, w, h, a, GOLDH)

# --- added for episode 4 (the Columbian Exchange) ---
def tomato(cr, x, y, r, a, col=None):
    """Round tomato with a green-free (sea) calyx, centre (x, y)."""
    if a <= 0.01: return
    col = col or CRIMSON
    cr.set_source_rgba(*col, a)
    cr.save(); cr.translate(x, y); cr.scale(1.12, 0.92); cr.arc(0, 0, r, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.25); cr.set_line_width(max(2, r*0.05))
    for d in (-0.45, 0.45):
        cr.move_to(x + d*r, y - 0.75*r); cr.curve_to(x + d*r*1.4, y - 0.1*r, x + d*r*1.2, y + 0.5*r, x + d*r*0.8, y + 0.75*r); cr.stroke()
    cr.set_source_rgba(*SEA, a)
    for k in range(5):
        ang = -math.pi/2 + (k - 2)*0.55
        cr.save(); cr.translate(x, y - 0.82*r); cr.rotate(ang + math.pi/2); cr.scale(r*0.12, r*0.32)
        cr.arc(0, -1, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.set_line_width(max(3, r*0.09)); cr.move_to(x, y - 0.85*r); cr.line_to(x + 0.06*r, y - 1.15*r); cr.stroke()
    cr.set_source_rgba(*PARCH, a*0.35); cr.arc(x - 0.4*r, y - 0.3*r, r*0.14, 0, 2*math.pi); cr.fill()

def potato(cr, x, y, r, a, col=None, blight=0.0):
    """Lumpy potato, centre (x, y). blight 0..1 darkens it and adds crimson rot spots."""
    if a <= 0.01: return
    from render2 import mix
    col = col or GOLDH
    c = mix(col, NIGHT, 0.6*blight) if blight > 0 else col
    cr.set_source_rgba(*c, a)
    pts = [(-1.0, 0.0), (-0.8, -0.5), (-0.3, -0.7), (0.3, -0.62), (0.85, -0.45), (1.05, 0.05), (0.8, 0.5), (0.2, 0.62), (-0.4, 0.6), (-0.9, 0.4)]
    cr.move_to(x + pts[0][0]*r, y + pts[0][1]*r)
    n = len(pts)
    for i in range(n):
        p0 = pts[i]; p1 = pts[(i + 1) % n]
        mx, my = (p0[0] + p1[0])/2, (p0[1] + p1[1])/2
        cr.curve_to(x + p0[0]*r, y + p0[1]*r, x + p0[0]*r, y + p0[1]*r, x + mx*r, y + my*r)
    cr.close_path(); cr.fill()
    cr.set_source_rgba(*NIGHT, a*0.45)
    for ex, ey in ((-0.5, -0.2), (0.2, -0.3), (0.55, 0.2), (-0.1, 0.3)):
        cr.arc(x + ex*r, y + ey*r, r*0.06, 0, 2*math.pi); cr.fill()
    if blight > 0:
        cr.set_source_rgba(*CRIMSON, a*min(1, blight*1.5))
        for k, (ex, ey, rr) in enumerate(((-0.55, 0.1, 0.2), (0.1, -0.25, 0.16), (0.6, 0.15, 0.22), (-0.1, 0.35, 0.13), (0.4, -0.35, 0.1))):
            if blight > k*0.15: cr.arc(x + ex*r, y + ey*r, r*rr*min(1, blight*1.4), 0, 2*math.pi); cr.fill()

def bison(cr, x, y, s, a, col=None):
    """Side-view bison, body centre (x, y), head left."""
    if a <= 0.01: return
    col = col or DUST
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a)
    cr.save(); cr.scale(80, 42); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.save(); cr.translate(-40, -22); cr.scale(55, 50); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()  # hump
    cr.save(); cr.translate(-92, 6); cr.scale(30, 34); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()  # head
    cr.move_to(-100, 30); cr.line_to(-92, 62); cr.line_to(-80, 34); cr.close_path(); cr.fill()  # beard
    for lx in (-50, -28, 40, 60): cr.rectangle(lx - 7, 20, 14, 52); cr.fill()
    cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(78, -8); cr.curve_to(95, 0, 98, 20, 92, 34); cr.stroke()
    cr.set_source_rgba(*PARCH, a); cr.set_line_width(5)
    cr.move_to(-104, -18); cr.curve_to(-116, -24, -118, -36, -108, -44); cr.stroke()
    cr.set_source_rgba(*NIGHT, a); cr.arc(-104, 0, 4, 0, 2*math.pi); cr.fill()
    cr.restore()

def rider(cr, x, y, s, a, t=None):
    """Plains rider: horse with a rider holding a lance, feather in the hair. body centre (x, y), head right."""
    if a <= 0.01: return
    horse(cr, x, y, s, a, col=PARCH)
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*SEA, a)
    cr.move_to(-26, -30); cr.line_to(-18, -110); cr.line_to(18, -110); cr.line_to(22, -30); cr.close_path(); cr.fill()
    cr.set_source_rgba(*DUST, a); cr.arc(0, -134, 22, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*GOLDH, a); cr.save(); cr.translate(-14, -166); cr.rotate(-0.4); cr.scale(7, 24); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.set_source_rgba(*GOLDH, a); cr.set_line_width(6); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(-60, -40); cr.line_to(150, -150); cr.stroke()
    cr.restore()

IRELAND = [(0.45,0.0),(0.75,0.05),(0.9,0.2),(0.95,0.45),(0.9,0.7),(0.75,0.9),(0.45,1.0),(0.15,0.92),(0.05,0.75),(0.12,0.55),(0.0,0.4),(0.12,0.2),(0.25,0.12)]
ITALY = [(0.25,0.0),(0.55,0.02),(0.6,0.12),(0.5,0.2),(0.52,0.32),(0.66,0.48),(0.82,0.6),(0.98,0.68),(0.92,0.76),(0.8,0.72),(0.86,0.86),(0.76,0.98),(0.7,0.8),
         (0.58,0.66),(0.44,0.54),(0.34,0.42),(0.28,0.28),(0.12,0.2),(0.02,0.12)]
def ireland(cr, x, y, w, h, a, col=None):
    poly(cr, IRELAND, x, y, w, h, a, col or DUST)
def italy(cr, x, y, w, h, a, col=None):
    poly(cr, ITALY, x, y, w, h, a, col or DUST)
    poly(cr, [(0.7,0.84),(0.86,0.86),(0.8,0.96),(0.68,0.92)], x, y + 0.1*h, w, h*0.9, 0, col or DUST)

def mountains(cr, x, y, w, h, a, n=5, col=None, snow=True):
    """Row of peaks, base from (x, y) to (x + w, y)."""
    if a <= 0.01: return
    col = col or DUST
    for i in range(n):
        cx = x + (i + 0.5)*w/n; hh = h*(0.7 + 0.3*((i*5) % 3)/2); bw = w/n*0.8
        cr.set_source_rgba(*col, a); cr.move_to(cx - bw, y); cr.line_to(cx, y - hh); cr.line_to(cx + bw, y); cr.close_path(); cr.fill()
        if snow:
            cr.set_source_rgba(*PARCH, a); cr.move_to(cx - bw*0.25, y - hh*0.75); cr.line_to(cx, y - hh); cr.line_to(cx + bw*0.25, y - hh*0.75); cr.close_path(); cr.fill()

def pot(cr, x, y, w, a, t=0.0):
    """Cooking pot full of red sauce, with steam. base centre (x, y)."""
    if a <= 0.01: return
    h = w*0.6
    cr.set_source_rgba(*DUST, a)
    cr.move_to(x - w/2, y - h); cr.line_to(x + w/2, y - h); cr.curve_to(x + w/2, y - h*0.2, x + w*0.35, y, x, y)
    cr.curve_to(x - w*0.35, y, x - w/2, y - h*0.2, x - w/2, y - h); cr.close_path(); cr.fill()
    cr.set_source_rgba(*CRIMSON, a); cr.save(); cr.translate(x, y - h); cr.scale(w/2, w*0.08); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.set_source_rgba(*DUST, a); cr.set_line_width(w*0.05)
    for d in (-1, 1):
        cr.move_to(x + d*w/2, y - h*0.85); cr.line_to(x + d*w*0.62, y - h*0.85); cr.stroke()
    cr.set_source_rgba(*PARCH, a*0.5); cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        sx = x + k*w*0.22; cr.move_to(sx, y - h - 20)
        for j in range(1, 6): cr.line_to(sx + 10*math.sin(t*3 + j + k), y - h - 20 - j*16)
        cr.stroke()

def wheat(cr, x, y, h, a, col=None):
    """Wheat stalk with grains, base (x, y)."""
    if a <= 0.01: return
    col = col or GOLDH
    cr.set_source_rgba(*col, a); cr.set_line_width(5); cr.move_to(x, y); cr.line_to(x, y - h); cr.stroke()
    for j in range(5):
        yy = y - h + j*h*0.09
        for d in (-1, 1):
            cr.save(); cr.translate(x + d*8, yy); cr.rotate(d*0.5); cr.scale(6, 13); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()

def fries(cr, x, y, s, a):
    """Paper cone of fries, base centre (x, y)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i, (dx, h, ang) in enumerate(((-50, 170, -0.18), (-25, 200, -0.08), (0, 215, 0.0), (25, 195, 0.08), (50, 165, 0.18), (-12, 185, -0.03), (12, 180, 0.04))):
        cr.save(); cr.translate(dx*0.8, -120); cr.rotate(ang)
        cr.set_source_rgba(*GOLDH, a); cr.rectangle(-9, -h + 120, 18, h - 60); cr.fill()
        cr.set_source_rgba(*NIGHT, a*0.15); cr.rectangle(4, -h + 120, 5, h - 60); cr.fill()
        cr.restore()
    cr.set_source_rgba(*CRIMSON, a)
    cr.move_to(-80, -120); cr.line_to(80, -120); cr.line_to(45, 0); cr.line_to(-45, 0); cr.close_path(); cr.fill()
    cr.set_source_rgba(*PARCH, a*0.9); cr.set_line_width(5)
    cr.move_to(-62, -80); cr.line_to(62, -80); cr.stroke()
    cr.restore()

def flag3(cr, x, y, w, h, cols, a, border=None):
    """Vertical tricolour flag, top-left (x, y)."""
    if a <= 0.01: return
    for i, c in enumerate(cols):
        cr.set_source_rgba(*c, a); cr.rectangle(x + i*w/3, y, w/3 + 0.5, h); cr.fill()
    if border:
        cr.set_source_rgba(*border, a); cr.set_line_width(3); cr.rectangle(x, y, w, h); cr.stroke()

def rice_bowl(cr, x, y, w, a):
    """Bowl of rice, base centre (x, y)."""
    if a <= 0.01: return
    cr.new_path(); cr.set_source_rgba(*PARCH, a)
    cr.save(); cr.translate(x, y - w*0.32); cr.scale(w*0.46, w*0.22); cr.arc(0, 0, 1, math.pi, 2*math.pi); cr.close_path(); cr.restore(); cr.fill()
    cr.set_source_rgba(*SEA, a)
    cr.move_to(x - w/2, y - w*0.32); cr.line_to(x + w/2, y - w*0.32); cr.curve_to(x + w*0.45, y - w*0.05, x + w*0.25, y, x, y)
    cr.curve_to(x - w*0.25, y, x - w*0.45, y - w*0.05, x - w/2, y - w*0.32); cr.close_path(); cr.fill()

# --- added for episode 5 (Columbus in chains, the eclipse in Jamaica) ---
from render2 import mix as _mix
def sky(cr, top, bottom, y0, y1, a=1.0, W=1080):
    """Vertical gradient between two palette colours."""
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(1, *bottom, a)
    cr.set_source(g); cr.rectangle(0, y0, W, y1 - y0); cr.fill()

def glow(cr, x, y, r, col, a):
    """Soft radial light (used for the Moon and lamps)."""
    if a <= 0.01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    cr.set_source(g); cr.arc(x, y, r, 0, 2*math.pi); cr.fill()

def full_moon(cr, x, y, r, a, red=0.0, bite=0.0, halo=True):
    """Full Moon. red 0..1 turns it blood red (eclipse); bite 0..1 slides Earth's dark shadow across it."""
    if a <= 0.01: return
    col = _mix(PARCH, CRIMSON, red)
    if halo: glow(cr, x, y, r*3.2, col, 0.22*a*(1 - 0.4*bite))
    cr.set_source_rgba(*col, a); cr.arc(x, y, r, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*_mix(DUST, NIGHT, red*0.6), a*0.35)
    for dx, dy, rr in ((-0.3, -0.2, 0.22), (0.25, 0.1, 0.16), (-0.05, 0.35, 0.12), (0.3, -0.35, 0.09)):
        cr.arc(x + dx*r, y + dy*r, rr*r, 0, 2*math.pi); cr.fill()
    if bite > 0:
        cr.save(); cr.arc(x, y, r, 0, 2*math.pi); cr.clip()
        sx = x + r*2.3 - bite*r*2.3
        g = cairo.RadialGradient(sx, y, r*0.6, sx, y, r*1.25)
        g.add_color_stop_rgba(0, *NIGHT, 0.85*a*(1 - 0.75*red)); g.add_color_stop_rgba(1, *NIGHT, 0)
        cr.set_source(g); cr.arc(sx, y, r*1.25, 0, 2*math.pi); cr.fill(); cr.restore()

def ground_shadow(cr, x, y, w, a, k=1.0, dx=0.0):
    """Soft contact shadow on the floor: k<1 = closer (small, dark), k>1 = farther (big, soft)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x + dx, y); cr.scale(w*k, w*0.18*k)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, *NIGHT, 0.75*a/max(0.7, k)); g.add_color_stop_rgba(1, *NIGHT, 0)
    cr.set_source(g); cr.arc(0, 0, 1, 0, 2*math.pi); cr.fill(); cr.restore()

def lit_person(cr, x, y, s, a, light=(-1, -1), hat=True, col=None, rim=None, chief_crown=False, kneel=0.0, arm=0.0):
    """Figure with a rim of light on the side facing the light (light = direction towards the source).
    kneel 0..1 bends the figure down (bowing); arm 0..1 raises the right arm (pointing at the sky)."""
    if a <= 0.01: return
    col = col or PANEL; rim = rim or PARCH
    cr.save(); cr.translate(x, y + 45*kneel*s); cr.scale(s, s*(1 - 0.3*kneel)); cr.rotate(0.18*kneel*(-light[0]))
    def body(dx=0, dy=0):
        cr.move_to(-40 + dx, 120 + dy); cr.curve_to(-40 + dx, 40 + dy, -30 + dx, 20 + dy, 0 + dx, 20 + dy)
        cr.curve_to(30 + dx, 20 + dy, 40 + dx, 40 + dy, 40 + dx, 120 + dy); cr.close_path()
    ox, oy = 5*light[0], 5*light[1]
    if chief_crown:
        for k in range(-3, 4):
            ang = -math.pi/2 + k*0.28
            cr.set_source_rgba(*(GOLDH if k % 2 == 0 else CRIMSON), a)
            cr.save(); cr.translate(0, -8); cr.rotate(ang + math.pi/2); cr.scale(9, 34); cr.arc(0, -1.3, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.set_source_rgba(*rim, a*0.9); body(ox, oy); cr.fill()
    cr.arc(ox, oy, 23, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*col, a); body(); cr.fill()
    cr.set_source_rgba(*_mix(col, PARCH, 0.25), a); cr.arc(0, 0, 22, 0, 2*math.pi); cr.fill()
    if arm > 0:
        ang = -0.3 - 1.9*arm
        cr.set_source_rgba(*col, a); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.move_to(22, 40); cr.line_to(22 + 80*math.cos(ang), 40 + 80*math.sin(ang)); cr.stroke()
        cr.set_source_rgba(*rim, a*0.9); cr.set_line_width(6)
        cr.move_to(22 + ox, 40 + oy); cr.line_to(22 + ox + 80*math.cos(ang), 40 + oy + 80*math.sin(ang)); cr.stroke()
    if hat:
        cr.set_source_rgba(*CRIMSON, a); cr.save(); cr.translate(0, -16); cr.scale(30, 10); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
        cr.rectangle(-18, -32, 36, 14); cr.fill()
    if chief_crown:
        cr.set_source_rgba(*GOLDH, a); cr.arc(0, 55, 13, 0, 2*math.pi); cr.fill()
    cr.restore()

def chain(cr, x0, y0, x1, y1, a, sag=40.0, col=None, link=26, k=1.0):
    """Iron chain hanging from (x0, y0) to (x1, y1) with a sag, drawn up to fraction k."""
    if a <= 0.01 or k <= 0: return
    col = col or DUST
    L = math.hypot(x1 - x0, y1 - y0); n = max(2, int(L/link))
    for i in range(int(n*k) + 1):
        u = i/n; px = x0 + (x1 - x0)*u; py = y0 + (y1 - y0)*u + sag*4*u*(1 - u)
        u2 = min(1, (i + 1)/n); qx = x0 + (x1 - x0)*u2; qy = y0 + (y1 - y0)*u2 + sag*4*u2*(1 - u2)
        ang = math.atan2(qy - py, qx - px)
        cr.save(); cr.translate(px, py); cr.rotate(ang)
        cr.set_source_rgba(*col, a); cr.set_line_width(7); cr.new_path()
        if i % 2 == 0: cr.save(); cr.scale(link*0.75, link*0.42); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.stroke()
        else: cr.move_to(-link*0.6, 0); cr.line_to(link*0.6, 0); cr.stroke()
        cr.restore()

def shackle(cr, x, y, r, a, col=None, open_=0.0):
    """Iron cuff (ring) that opens with open_ 0..1."""
    if a <= 0.01: return
    col = col or DUST
    cr.set_source_rgba(*col, a); cr.set_line_width(r*0.35); cr.new_path()
    cr.arc(x, y, r, math.pi*(0.5 + 0.6*open_), math.pi*(2.5 - 0.6*open_)); cr.stroke()

def basket(cr, x, y, s, a, full=1.0):
    """Woven basket of food (cassava, fruit), base centre (x, y)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    if full > 0:
        for i, (dx, dy, r, c) in enumerate(((-30, -50, 24, GOLDH), (0, -62, 26, CRIMSON), (30, -50, 24, GOLDH), (-12, -40, 20, PARCH), (16, -40, 20, GOLDH))):
            cr.set_source_rgba(*c, a*full); cr.arc(dx, dy, r*full, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*DUST, a)
    cr.move_to(-60, -40); cr.line_to(60, -40); cr.line_to(44, 0); cr.line_to(-44, 0); cr.close_path(); cr.fill()
    cr.set_source_rgba(*PANEL, a); cr.set_line_width(4)
    for yy in (-28, -14): cr.move_to(-55 + (yy + 40)*0.3, yy); cr.line_to(55 - (yy + 40)*0.3, yy); cr.stroke()
    cr.restore()

def palm(cr, x, y, s, a, col=None, t=0.0, lean=0.15):
    """Palm tree, base (x, y); fronds sway gently with t."""
    if a <= 0.01: return
    col = col or PANEL
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a); cr.set_line_width(18); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    tx, ty = 260*lean, -260
    cr.move_to(0, 0); cr.curve_to(10, -100, tx*0.5, -200, tx, ty); cr.stroke()
    sw = 0.06*math.sin(t*1.3)
    for k in range(6):
        ang = -math.pi/2 + (k - 2.5)*0.55 + sw
        ex, ey = tx + 150*math.cos(ang), ty + 150*math.sin(ang) + 60
        cr.set_line_width(14)
        cr.move_to(tx, ty); cr.curve_to(tx + 70*math.cos(ang), ty + 70*math.sin(ang) - 20, ex - 10, ey - 30, ex, ey); cr.stroke()
    cr.restore()

def almanac(cr, x, y, s, a, k=1.0, t=0.0, cell=False):
    """Open almanac with a table of moon phases (k reveals rows).
    cell=True: the lower half of the right page is a framed box for the eclipse entry; ALMANAC_CELL gives its centre and size."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*PARCH, a)
    for d in (-1, 1):
        cr.move_to(0, -150); cr.curve_to(d*60, -170, d*150, -170, d*230, -155); cr.line_to(d*230, 150); cr.curve_to(d*150, 135, d*60, 135, 0, 155); cr.close_path(); cr.fill()
    cr.set_source_rgba(*DUST, a*0.8); cr.set_line_width(3); cr.move_to(0, -150); cr.line_to(0, 155); cr.stroke()
    for row in range(5):
        if row > 5*k: break
        yy = -100 + row*52
        cr.set_source_rgba(*DUST, a); cr.set_line_width(4)
        cr.move_to(-205, yy); cr.line_to(-60, yy); cr.stroke()
        if cell and row >= 2: continue
        for j in range(3):
            cx = 50 + j*60
            cr.set_source_rgba(*DUST, a*0.6); cr.arc(cx, yy - 6, 16, 0, 2*math.pi); cr.fill()
    if cell:
        cx, cy, w, h = ALMANAC_CELL
        cr.set_source_rgba(*DUST, a); cr.set_line_width(4)
        cr.rectangle(cx - w/2, cy - h/2, w, h); cr.stroke()
    cr.restore()
ALMANAC_CELL = (115, 55, 170, 140)  # centre x, centre y, width, height in the almanac's own units

def beached_ship(cr, x, y, s, a, tilt=0.18, face=-1):
    """A caravel lying on the sand, tilted, masts bare (sails furled)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.rotate(tilt)
    caravel(cr, 0, 0, s, a, kind="caravel", face=face)
    cr.restore()

# --- added for episode 6 (Taino words) ---
# Greater Antilles in a unit box (x 0..1 west->east, y 0..1 north->south), Bahamas as small islands to the north
ANT_CUBA = [(0.00,0.30),(0.08,0.24),(0.20,0.22),(0.32,0.25),(0.44,0.30),(0.54,0.36),(0.60,0.44),(0.54,0.47),(0.44,0.42),(0.32,0.37),(0.20,0.34),(0.08,0.36)]
ANT_JAM = [(0.36,0.62),(0.42,0.59),(0.48,0.61),(0.47,0.65),(0.39,0.66)]
ANT_HISP = [(0.62,0.48),(0.68,0.44),(0.76,0.45),(0.84,0.48),(0.86,0.55),(0.78,0.58),(0.70,0.60),(0.64,0.58),(0.66,0.53)]
ANT_PR = [(0.90,0.52),(0.97,0.51),(0.98,0.55),(0.91,0.56)]
ANT_BAHAMAS = [(0.40,0.04),(0.46,0.08),(0.50,0.13),(0.55,0.17),(0.60,0.21),(0.66,0.24),(0.36,0.10),(0.44,0.15)]
def antilles(cr, x, y, w, h, a, col=None, hi=None, k=1.0):
    """The big Caribbean islands (Taino homeland). hi = colour of the islands; k 0..1 = staggered pop-in."""
    if a <= 0.01: return
    col = col or DUST; hi = hi or col
    for i, pts in enumerate((ANT_CUBA, ANT_JAM, ANT_HISP, ANT_PR)):
        kk = max(0.0, min(1.0, k*4 - i))
        if kk <= 0: continue
        cx = sum(p[0] for p in pts)/len(pts); cy = sum(p[1] for p in pts)/len(pts)
        cr.save(); cr.translate(x + cx*w, y + cy*h); cr.scale(kk, kk); cr.translate(-(x + cx*w), -(y + cy*h))
        poly(cr, pts, x, y, w, h, a, hi); cr.restore()
    for i, (px, py) in enumerate(ANT_BAHAMAS):
        cr.set_source_rgba(*col, a*0.8); cr.arc(x + px*w, y + py*h, 6 + (i % 3)*2, 0, 2*math.pi); cr.fill()

def trunk(cr, x, y, s, a, carve=0.0, col=None):
    """A tree trunk lying on its side that is hollowed into a dugout canoe (carve 0..1). Centre (x, y)."""
    if a <= 0.01: return
    col = col or DUST
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    # log body: round ends become pointed bow and stern as carve grows
    cr.set_source_rgba(*col, a); cr.new_path()
    tip = 18*carve
    cr.move_to(-150 - tip, -10*carve); cr.curve_to(-140, -42 + 20*carve, 140, -42 + 20*carve, 150 + tip, -10*carve)
    cr.curve_to(150, 30 - 8*carve, -150, 30 - 8*carve, -150 - tip, -10*carve); cr.close_path(); cr.fill()
    if carve < 1:  # bark rings at the ends
        cr.set_source_rgba(*_mix(col, NIGHT, 0.4), a*(1 - carve)); cr.set_line_width(4)
        for d in (-1, 1): cr.save(); cr.translate(d*140, -6); cr.scale(10, 30); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.stroke()
    if carve > 0:  # the hollow
        cr.set_source_rgba(*NIGHT, a*0.85); cr.save(); cr.translate(0, -18 + 6*carve); cr.scale(125*carve, 9*carve + 0.1); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore(); cr.fill()
    cr.restore()

def hammock(cr, x, y, w, a, t=0.0, col=None, swing=0.0):
    """A cotton net hammock hung between two posts, centre of the span (x, y), span w. swing in px."""
    if a <= 0.01: return
    col = col or PARCH
    x0, x1 = x - w/2, x + w/2; top = y - 90
    cr.set_source_rgba(*_mix(PANEL, DUST, 0.5), a)
    for px in (x0, x1): cr.rectangle(px - 9, top - 60, 18, 260); cr.fill()
    sw = swing
    def pt(u, depth):  # point along the bed
        return x0 + (x1 - x0)*u + sw*math.sin(u*math.pi), top + depth*4*u*(1 - u)
    cr.set_line_width(3); cr.set_source_rgba(*col, a*0.9)
    for d in range(6):  # net: lengthwise cords
        depth = 120 + d*8; cr.new_path()
        for i in range(31): cr.line_to(*pt(i/30, depth))
        cr.stroke()
    for i in range(1, 12):  # cross cords
        u = i/12; a0 = pt(u, 120); a1 = pt(u, 160)
        cr.move_to(*a0); cr.line_to(*a1); cr.stroke()

def hurricane(cr, x, y, r, a, t=0.0, spin=1.0, col=None):
    """Spiral storm seen from above, centre (x, y). spin multiplies the rotation."""
    if a <= 0.01: return
    col = col or PARCH
    cr.save(); cr.translate(x, y); cr.rotate(-t*1.6*spin)
    for arm in range(3):
        cr.save(); cr.rotate(arm*2*math.pi/3)
        for i in range(60):
            u = i/60; ang = u*3.4; rr = r*(0.15 + 0.85*u)
            cr.set_source_rgba(*col, a*(0.85 - 0.7*u)); cr.arc(rr*math.cos(ang), rr*math.sin(ang), 4 + 14*u*(1 - u)*2, 0, 2*math.pi); cr.fill()
        cr.restore()
    cr.set_source_rgba(*NIGHT, a); cr.arc(0, 0, r*0.09, 0, 2*math.pi); cr.fill()
    cr.restore()

def barbacoa(cr, x, y, s, a, col=None, heat=0.0, t=0.0):
    """Raised frame of wooden sticks on four posts, top centre (x, y). heat 0..1 = embers underneath."""
    if a <= 0.01: return
    col = col or DUST
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    if heat > 0:
        for i in range(5):
            cr.set_source_rgba(*_mix(CRIMSON, GOLDH, (i % 2)*0.6), a*heat*(0.7 + 0.3*math.sin(t*6 + i)))
            cr.arc(-80 + i*40, 150, 16, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*col, a); cr.set_line_width(12); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for px in (-150, -60, 60, 150): cr.move_to(px, 0); cr.line_to(px*1.05, 170); cr.stroke()   # posts
    cr.set_line_width(9)
    cr.move_to(-175, 0); cr.line_to(175, 0); cr.stroke(); cr.move_to(-175, -22); cr.line_to(175, -22); cr.stroke()
    cr.set_source_rgba(*_mix(col, PARCH, 0.35), a); cr.set_line_width(7)
    for i in range(9):  # cross sticks
        px = -160 + i*40; cr.move_to(px, -34); cr.line_to(px + 8, 10); cr.stroke()
    cr.restore()

def tabaco_pipe(cr, x, y, s, a, col=None):
    """Y-shaped tube for breathing in smoke: one stem that splits in two, centre of the fork (x, y)."""
    if a <= 0.01: return
    col = col or GOLDH
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a); cr.set_line_width(16); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(0, 0); cr.line_to(0, 190); cr.stroke()
    for d in (-1, 1): cr.move_to(0, 0); cr.curve_to(d*10, -40, d*40, -70, d*55, -110); cr.stroke()
    cr.restore()

def smoke_puff(cr, x, y, k, a, col=None):
    """A rising puff of smoke (k 0..1 = age): grows, drifts up, fades."""
    if a <= 0.01 or k <= 0 or k >= 1: return
    col = col or DUST
    cr.set_source_rgba(*col, a*0.55*(1 - k)); cr.arc(x + 20*math.sin(k*5), y - 160*(1 - (1 - k)**2), 14 + 30*k, 0, 2*math.pi); cr.fill()

def tooth(cr, x, y, s, a, col=None):
    """A molar, crown up, centre (x, y)."""
    if a <= 0.01: return
    col = col or PARCH
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a); cr.new_path()
    cr.move_to(-50, -40); cr.curve_to(-55, -75, -20, -75, -15, -58); cr.curve_to(-5, -70, 5, -70, 15, -58)
    cr.curve_to(20, -75, 55, -75, 50, -40); cr.curve_to(48, 0, 40, 20, 34, 70); cr.curve_to(30, 85, 18, 85, 14, 60)
    cr.curve_to(10, 30, -10, 30, -14, 60); cr.curve_to(-18, 85, -30, 85, -34, 70); cr.curve_to(-40, 20, -48, 0, -50, -40); cr.close_path(); cr.fill()
    cr.restore()

def helix(cr, x0, y0, x1, y1, a, k=1.0, t=0.0, col=None, col2=None, amp=40, turns=4):
    """DNA double helix along the line (x0, y0)->(x1, y1), drawn up to fraction k, rungs between the strands."""
    if a <= 0.01 or k <= 0: return
    col = col or GOLDH; col2 = col2 or PARCH
    L = math.hypot(x1 - x0, y1 - y0); ang = math.atan2(y1 - y0, x1 - x0); n = int(60*turns/4)
    cr.save(); cr.translate(x0, y0); cr.rotate(ang)
    m = int(n*k)
    for i in range(m + 1):
        u = i/n; px = u*L; ph = u*turns*2*math.pi + t*2
        ya, yb = amp*math.sin(ph), -amp*math.sin(ph)
        if i % 3 == 0:
            cr.set_source_rgba(*DUST, a*0.6); cr.set_line_width(4); cr.move_to(px, ya); cr.line_to(px, yb); cr.stroke()
        za = math.cos(ph)
        cr.set_source_rgba(*col, a*(0.55 + 0.45*za)); cr.arc(px, ya, 7, 0, 2*math.pi); cr.fill()
        cr.set_source_rgba(*col2, a*(0.55 - 0.45*za)); cr.arc(px, yb, 7, 0, 2*math.pi); cr.fill()
    cr.restore()

def old_book(cr, x, y, s, a, col=None):
    """Closed old book seen from the front (cover with a frame), centre (x, y). Returns nothing."""
    if a <= 0.01: return
    col = col or _mix(CRIMSON, PANEL, 0.45)
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rbar(cr, -150, -200, 300, 400, col, a)
    cr.set_source_rgba(*PARCH, a*0.6); cr.rectangle(150, -190, 14, 380); cr.fill()
    cr.set_source_rgba(*GOLDH, a*0.7); cr.set_line_width(4); cr.rectangle(-120, -170, 240, 340); cr.stroke()
    cr.restore()

def stamp(cr, s, x, y, size, a, k=1.0, rot=-0.12, col=None):
    """Rubber stamp text in a box, slammed on with k (1.6 -> 1.0 scale)."""
    if a <= 0.01: return
    col = col or CRIMSON
    sc = 1 + 0.6*(1 - k)
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(sc, sc)
    cr.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    w = cr.text_extents(s)[2]
    cr.set_source_rgba(*col, a); cr.set_line_width(8); cr.rectangle(-w/2 - 24, -size*0.95, w + 48, size*1.35); cr.stroke()
    text(cr, s, 0, size*0.18, size, col, a)
    cr.restore()

def mine_mouth(cr, x, y, w, a, col=None):
    """A hillside with a dark mine entrance, base centre (x, y), width w."""
    if a <= 0.01: return
    col = col or _mix(PANEL, DUST, 0.3)
    cr.set_source_rgba(*col, a); cr.move_to(x - w/2, y); cr.curve_to(x - w/4, y - w*0.55, x + w/4, y - w*0.6, x + w/2, y); cr.close_path(); cr.fill()
    cr.set_source_rgba(*NIGHT, a); cr.move_to(x - 60, y); cr.line_to(x - 60, y - 90); cr.curve_to(x - 60, y - 150, x + 60, y - 150, x + 60, y - 90); cr.line_to(x + 60, y); cr.close_path(); cr.fill()
    cr.set_source_rgba(*_mix(DUST, PANEL, 0.3), a); cr.set_line_width(14)
    cr.move_to(x - 70, y); cr.line_to(x - 70, y - 120); cr.line_to(x + 70, y - 120); cr.line_to(x + 70, y); cr.stroke()

# --- added for episode 7 (Montesinos' sermon, the Laws of Burgos) ---
def friar(cr, x, y, s, a, light=(-1, -1), arm=0.0, lean=0.0, hood=0.0, rim=None, tunic=None):
    """Dominican friar: white tunic, black cape, tonsured head. Feet at (x, y + 120*s) like lit_person (head at y).
    arm 0..1 raises the right arm (preaching); lean tilts him forward."""
    if a <= 0.01: return
    rim = rim or PARCH; tunic = tunic or _mix(PARCH, DUST, 0.25)
    cape = _mix(NIGHT, PANEL, 0.55)
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.rotate(lean)
    ox, oy = 5*light[0], 5*light[1]
    def robe(dx=0, dy=0, w=44):
        cr.move_to(-w + dx, 120 + dy); cr.curve_to(-w + 4 + dx, 50 + dy, -28 + dx, 22 + dy, dx, 22 + dy)
        cr.curve_to(28 + dx, 22 + dy, w - 4 + dx, 50 + dy, w + dx, 120 + dy); cr.close_path()
    cr.set_source_rgba(*rim, a*0.9); robe(ox, oy, 48); cr.fill()
    cr.set_source_rgba(*cape, a); robe(0, 0, 48); cr.fill()                  # black cape behind
    cr.set_source_rgba(*tunic, a); robe(0, 4, 22); cr.fill()                 # white tunic in front
    cr.set_source_rgba(*rim, a*0.9); cr.arc(ox, oy, 23, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*_mix(DUST, PARCH, 0.35), a); cr.arc(0, 0, 22, 0, 2*math.pi); cr.fill()
    cr.set_source_rgba(*cape, a); cr.arc(0, 0, 22, math.pi*1.05, math.pi*1.95); cr.arc_negative(0, -6, 14, math.pi*1.9, math.pi*1.1); cr.close_path(); cr.fill()  # ring of hair (tonsure)
    if hood > 0:
        cr.set_source_rgba(*cape, a*hood); cr.arc(0, -2, 26, math.pi*0.9, math.pi*2.1); cr.fill()
    if arm > 0:
        ang = -0.4 - 1.5*arm
        cr.set_source_rgba(*tunic, a); cr.set_line_width(15); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.move_to(18, 42); cr.line_to(18 + 78*math.cos(ang), 42 + 78*math.sin(ang)); cr.stroke()
        cr.set_source_rgba(*_mix(DUST, PARCH, 0.35), a); cr.arc(18 + 86*math.cos(ang), 42 + 86*math.sin(ang), 9, 0, 2*math.pi); cr.fill()
    cr.restore()

def pulpit(cr, x, y, s, a, col=None, rim=None):
    """Raised wooden pulpit, base centre (x, y). The preacher stands with his feet at (x, y - 250*s)."""
    if a <= 0.01: return
    col = col or _mix(PANEL, DUST, 0.35); rim = rim or _mix(DUST, GOLDH, 0.3)
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*col, a); cr.move_to(-30, 0); cr.line_to(30, 0); cr.line_to(18, -170); cr.line_to(-18, -170); cr.close_path(); cr.fill()   # column
    cr.move_to(-95, -170); cr.line_to(95, -170); cr.line_to(110, -300); cr.line_to(-110, -300); cr.close_path(); cr.fill()  # basket (hides his legs)
    cr.set_source_rgba(*rim, a); cr.set_line_width(7); cr.move_to(-112, -300); cr.line_to(112, -300); cr.stroke()
    cr.set_line_width(3)
    for px in (-55, 0, 55): cr.move_to(px*0.95, -180); cr.line_to(px, -290); cr.stroke()
    cr.set_source_rgba(*col, a)
    for i in range(5): cr.rectangle(40 + i*26, -34*i - 34, 30, 34*i + 34); cr.fill()   # steps on the right
    cr.restore()

def church(cr, a, light=0.0, t=0.0, win=(230, 470), floor=1500, gold=0.0):
    """Interior of a plain early church: back wall, two arches, a high window (upper left) as the one light source.
    light 0..1 = brightness of the window beam; gold 0..1 warms it."""
    if a <= 0.01: return
    wall_top = _mix(NIGHT, PANEL, 0.75); wall_bot = _mix(NIGHT, PANEL, 0.35)
    sky(cr, wall_top, wall_bot, 0, floor, a)
    cr.set_source_rgba(*_mix(NIGHT, PANEL, 0.2), a)
    for ax in (430, 830):   # arches, duller than what is in front
        cr.move_to(ax - 130, floor); cr.line_to(ax - 130, 760); cr.arc(ax, 760, 130, math.pi, 2*math.pi); cr.line_to(ax + 130, floor); cr.close_path(); cr.fill()
    sky(cr, _mix(PANEL, DUST, 0.15), _mix(NIGHT, PANEL, 0.3), floor, 1920, a)
    wx, wy = win
    wc = _mix(_mix(SEA, PARCH, 0.45), _mix(GOLDH, PARCH, 0.3), gold)
    cr.set_source_rgba(*wc, a*(0.55 + 0.45*light))
    cr.move_to(wx - 45, wy + 90); cr.line_to(wx - 45, wy - 30); cr.arc(wx, wy - 30, 45, math.pi, 2*math.pi); cr.line_to(wx + 45, wy + 90); cr.close_path(); cr.fill()
    cr.set_source_rgba(*wall_top, a); cr.set_line_width(6); cr.move_to(wx, wy - 75); cr.line_to(wx, wy + 90); cr.move_to(wx - 45, wy + 20); cr.line_to(wx + 45, wy + 20); cr.stroke()
    glow(cr, wx, wy, 260, wc, 0.25*a*(0.5 + light))

def beam(cr, x0, y0, w0, x1, y1, w1, col, a):
    """Shaft of light from a window: a soft quad that fades towards the floor."""
    if a <= 0.01: return
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, a*0.25)
    cr.set_source(g); cr.move_to(x0 - w0/2, y0); cr.line_to(x0 + w0/2, y0); cr.line_to(x1 + w1/2, y1); cr.line_to(x1 - w1/2, y1); cr.close_path(); cr.fill()

def scroll(cr, x, y, w, h, a, k=1.0, lines=True, col=None, seal=0.0):
    """Parchment decree unrolling downwards from the top roller (k 0..1), centre top (x, y). seal 0..1 = wax seal pressed on."""
    if a <= 0.01: return
    col = col or PARCH
    hh = h*k
    cr.set_source_rgba(*col, a); cr.rectangle(x - w/2, y, w, hh); cr.fill()
    if lines:
        cr.set_source_rgba(*DUST, a); cr.set_line_width(5)
        for i in range(int((hh - 120)/44)):
            yy = y + 90 + i*44; ww = w*0.7 if i % 4 != 3 else w*0.45
            cr.move_to(x - w*0.35, yy); cr.line_to(x - w*0.35 + ww, yy); cr.stroke()
    for ry in (y, y + hh):   # rollers
        rbar(cr, x - w/2 - 22, ry - 16, w + 44, 32, _mix(DUST, PANEL, 0.3), a)
    if seal > 0:
        r = 46*(1.4 - 0.4*seal)
        cr.set_source_rgba(*CRIMSON, a*min(1, seal*1.5)); cr.new_path()
        for i in range(19):
            ang = i/18*2*math.pi; rr = r*(1 + 0.08*math.sin(i*2.3))
            cr.line_to(x + w*0.28 + rr*math.cos(ang), y + hh - 90 + rr*math.sin(ang))
        cr.close_path(); cr.fill()
        cr.set_source_rgba(*_mix(CRIMSON, NIGHT, 0.35), a*min(1, seal*1.5)); cr.set_line_width(4); cr.arc(x + w*0.28, y + hh - 90, r*0.6, 0, 2*math.pi); cr.stroke()

def whip(cr, x, y, s, a, col=None, t=0.0, lash=0.0):
    """A whip: short handle and a curling lash. lash 0..1 straightens it (a crack)."""
    if a <= 0.01: return
    col = col or DUST
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.set_source_rgba(*_mix(PANEL, DUST, 0.5), a); cr.set_line_width(18); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(-120, 120); cr.line_to(-50, 40); cr.stroke()
    cr.set_source_rgba(*col, a); cr.set_line_width(7); cr.new_path(); cr.move_to(-50, 40)
    for i in range(1, 30):
        u = i/29; ang = -0.8 + (1 - lash)*u*5.0 + 0.15*math.sin(t*3 + u*6)
        px = -50 + 240*u*math.cos(-0.7 + (1 - lash)*u*1.6); py = 40 - 180*u*math.sin(0.9) + (1 - lash)*110*math.sin(u*math.pi)
        cr.line_to(px, py)
    cr.stroke(); cr.restore()

def pew(cr, x, y, w, a, col=None):
    """A simple church bench seen from the side-back, base left (x, y)."""
    if a <= 0.01: return
    col = col or _mix(PANEL, DUST, 0.25)
    cr.set_source_rgba(*col, a); cr.rectangle(x, y - 70, w, 16); cr.fill(); cr.rectangle(x, y - 130, 14, 130); cr.fill(); cr.rectangle(x + w - 14, y - 70, 14, 70); cr.fill()

# --- added for episode 7, concept "illustrated chronicle": light parchment pages, ink drawings that trace themselves ---
INK = _mix(NIGHT, PANEL, 0.3)
def trace(cr, build, k, lw=5.0, col=None, a=1.0, cap=None):
    """Stroke the path made by build(cr) up to fraction k of its length (a quill drawing it)."""
    if a <= 0.01 or k <= 0: return
    col = col or INK
    cr.new_path(); build(cr); path = list(cr.copy_path_flat()); cr.new_path()
    segs = []; cur = None; start = None
    for typ, pts in path:
        if typ == cairo.PATH_MOVE_TO: cur = start = pts
        elif typ == cairo.PATH_LINE_TO:
            segs.append((cur, pts, False)); cur = pts
        elif typ == cairo.PATH_CLOSE_PATH:
            if cur and start and cur != start: segs.append((cur, start, False))
            cur = start
    if not segs: return
    Ls = [math.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b, _ in segs]; tot = sum(Ls); goal = tot*min(1, k)
    cr.set_source_rgba(*col, a); cr.set_line_width(lw); cr.set_line_cap(cap if cap is not None else cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    acc = 0; last = None
    for (p, q, _), l in zip(segs, Ls):
        if acc >= goal: break
        if last != p: cr.move_to(*p)
        if acc + l <= goal: cr.line_to(*q); last = q
        else:
            u = (goal - acc)/max(l, 1e-6); cr.line_to(p[0] + (q[0] - p[0])*u, p[1] + (q[1] - p[1])*u); last = None
        acc += l
    cr.stroke()

def sheet(cr, x, y, w, h, a, lit=(0.2, 0.15), wash=0.0):
    """A page of parchment: deckled edge, warm light from the upper left, darker edges. wash 0..1 darkens it (ink wash)."""
    if a <= 0.01: return
    def edge():
        cr.new_path(); n = 40
        for i in range(n): cr.line_to(x + w*i/n, y + 3*math.sin(i*1.7))
        for i in range(n): cr.line_to(x + w + 3*math.sin(i*2.1), y + h*i/n)
        for i in range(n): cr.line_to(x + w - w*i/n, y + h + 3*math.sin(i*1.3))
        for i in range(n): cr.line_to(x + 3*math.sin(i*2.7), y + h - h*i/n)
        cr.close_path()
    # cast shadow down-right (light from the upper left)
    for k, al in ((26, 0.18), (14, 0.25), (6, 0.35)):
        cr.save(); cr.translate(k, k*1.2); edge(); cr.set_source_rgba(*NIGHT, a*al); cr.fill(); cr.restore()
    edge(); cr.save(); cr.clip()
    g = cairo.RadialGradient(x + w*lit[0], y + h*lit[1], 50, x + w*0.5, y + h*0.55, max(w, h)*0.95)
    g.add_color_stop_rgba(0, *_mix(PARCH, GOLDH, 0.05), a); g.add_color_stop_rgba(0.6, *_mix(PARCH, DUST, 0.18), a); g.add_color_stop_rgba(1, *_mix(PARCH, DUST, 0.55), a)
    cr.set_source(g); cr.paint()
    if wash > 0: cr.set_source_rgba(*_mix(NIGHT, PANEL, 0.4), a*wash); cr.paint()
    cr.restore()

def hatch_sea(cr, x, y, w, h, a, t=0.0, k=1.0, col=None):
    """Engraved sea: rows of short wavy strokes."""
    col = col or SEA
    rows = int(h/34)
    for r in range(rows):
        for c in range(int(w/90)):
            cx = x + c*90 + (r % 2)*45 + 6*math.sin(t*1.5 + r); cy = y + r*34
            if (c + r) % 3 == 0: continue
            kk = clampk(k*1.6 - (r + c)/(rows + w/90)*0.6)
            if kk <= 0: continue
            cr.set_source_rgba(*col, a*0.7*kk); cr.set_line_width(4); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.move_to(cx, cy); cr.curve_to(cx + 12, cy - 8, cx + 24, cy - 8, cx + 36, cy); cr.curve_to(cx + 44, cy + 6, cx + 52, cy + 6, cx + 60, cy); cr.stroke()
def clampk(x): return max(0.0, min(1.0, x))

def compass(cr, x, y, r, a, k=1.0, rot=0.0):
    """Compass rose: gold north point, ink circle, N label."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    trace(cr, lambda c: c.arc(0, 0, r, -math.pi/2, 1.5*math.pi), k, 4, INK, a)
    kk = clampk(k*1.5 - 0.5)
    for i in range(4):
        ang = i*math.pi/2 - math.pi/2
        cr.set_source_rgba(*(_mix(GOLDH, NIGHT, 0.15) if i == 0 else INK), a*kk)
        cr.move_to(r*0.95*math.cos(ang), r*0.95*math.sin(ang)); cr.line_to(r*0.18*math.cos(ang + 0.8), r*0.18*math.sin(ang + 0.8)); cr.line_to(r*0.18*math.cos(ang - 0.8), r*0.18*math.sin(ang - 0.8)); cr.close_path(); cr.fill()
    cr.restore()
    text(cr, "N", x, y - r - 14, r*0.45, INK, a*clampk(k*1.5 - 0.5))

def ink_ship(cr, x, y, s, a, face=1, k=1.0):
    """Engraving-style ship: dark hull, pale sails with ink outlines and red crosses. face=1 sails right."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s*face, s)
    fk = clampk(k*1.4 - 0.4)
    def hull(c):
        c.move_to(-100, -12); c.curve_to(-85, 32, 70, 34, 88, 8); c.line_to(102, -32); c.line_to(60, -28); c.line_to(50, -12); c.close_path()
    cr.set_source_rgba(*_mix(DUST, NIGHT, 0.45), a*fk); hull(cr); cr.fill()
    trace(cr, hull, k, 4, INK, a)
    trace(cr, lambda c: (c.move_to(-20, -12), c.line_to(-20, -170), c.move_to(40, -12), c.line_to(40, -140)), k, 5, INK, a)
    for mx, top, hgt, wd in ((-20, -160, 100, 80), (40, -130, 80, 64)):
        def sail(c, mx=mx, top=top, hgt=hgt, wd=wd):
            c.move_to(mx - wd/2, top); c.curve_to(mx - wd/2 + 14, top + hgt/2, mx - wd/2 + 14, top + hgt/2, mx - wd/2, top + hgt)
            c.line_to(mx + wd/2, top + hgt); c.curve_to(mx + wd/2 + 14, top + hgt/2, mx + wd/2 + 14, top + hgt/2, mx + wd/2, top); c.close_path()
        cr.set_source_rgba(*_mix(PARCH, GOLDH, 0.12), a*fk); sail(cr); cr.fill(); trace(cr, sail, k, 3.5, INK, a)
        cr.set_source_rgba(*CRIMSON, a*fk); cr.set_line_width(7)
        cy = top + hgt/2; cr.move_to(mx - 14, cy); cr.line_to(mx + 14, cy); cr.move_to(mx, cy - 18); cr.line_to(mx, cy + 18); cr.stroke()
    cr.set_source_rgba(*CRIMSON, a*fk); cr.move_to(-20, -170); cr.line_to(12, -162); cr.line_to(-20, -154); cr.close_path(); cr.fill()
    cr.restore()

def throne(cr, x, y, s, a, k=1.0):
    """High-backed throne outline, seat at (x, y)."""
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    def b(c):
        c.move_to(-70, 120); c.line_to(-70, -150); c.curve_to(-70, -200, 70, -200, 70, -150); c.line_to(70, 120)
        c.move_to(-90, 20); c.line_to(90, 20); c.move_to(-90, 20); c.line_to(-90, 120); c.move_to(90, 20); c.line_to(90, 120)
    cr.set_source_rgba(*_mix(CRIMSON, PARCH, 0.55), a*clampk(k*1.4 - 0.4)); cr.move_to(-70, 20); cr.line_to(-70, -150); cr.curve_to(-70, -200, 70, -200, 70, -150); cr.line_to(70, 20); cr.close_path(); cr.fill()
    trace(cr, b, k, 6, INK, a)
    cr.restore()

def oval_frame(cr, x, y, rx, ry, a, k=1.0):
    """Gold oval portrait frame with an inner ink line, like an engraving in an old book."""
    if a <= 0.01: return
    def o(c, r1=1.0):
        c.save(); c.translate(x, y); c.scale(rx*r1, ry*r1); c.arc(0, 0, 1, -math.pi/2, 1.5*math.pi); c.restore()
    cr.save(); cr.translate(x, y); cr.scale(rx, ry); cr.arc(0, 0, 1, 0, 2*math.pi); cr.restore()
    cr.set_source_rgba(*_mix(PARCH, DUST, 0.3), a*clampk(k*1.4 - 0.4)); cr.fill()
    trace(cr, lambda c: o(c, 1.0), k, 16, _mix(GOLDH, NIGHT, 0.1), a)
    trace(cr, lambda c: o(c, 0.9), k, 3, INK, a)

def speech(cr, x, y, w, h, a, k=1.0, col=None):
    """Speech bubble outline with a tail to the lower left."""
    if a <= 0.01: return
    def b(c):
        r = 30
        c.move_to(x - w/2 + r, y - h/2); c.line_to(x + w/2 - r, y - h/2); c.arc(x + w/2 - r, y - h/2 + r, r, -math.pi/2, 0)
        c.line_to(x + w/2, y + h/2 - r); c.arc(x + w/2 - r, y + h/2 - r, r, 0, math.pi/2); c.line_to(x - w/4, y + h/2)
        c.line_to(x - w/2 + 10, y + h/2 + 50); c.line_to(x - w/2 + 60, y + h/2); c.line_to(x - w/2 + r, y + h/2)
        c.arc(x - w/2 + r, y + h/2 - r, r, math.pi/2, math.pi); c.line_to(x - w/2, y - h/2 + r); c.arc(x - w/2 + r, y - h/2 + r, r, math.pi, 1.5*math.pi)
    trace(cr, b, k, 6, col or INK, a)

def fields(cr, x, y, w, rows, a, k=1.0, col=None):
    """Rows of planted crops in perspective (little sprouts)."""
    col = col or _mix(SEA, DUST, 0.4)
    for r in range(rows):
        yy = y + r*34; n = int(w/40)
        for i in range(n):
            kk = clampk(k*2 - (r*n + i)/(rows*n))
            if kk <= 0: continue
            px = x + i*40 + (r % 2)*20
            cr.set_source_rgba(*col, a*kk); cr.set_line_width(4)
            cr.move_to(px, yy); cr.line_to(px, yy - 18*kk); cr.move_to(px, yy - 10*kk); cr.line_to(px - 9*kk, yy - 18*kk); cr.move_to(px, yy - 12*kk); cr.line_to(px + 9*kk, yy - 20*kk); cr.stroke()

def pickaxe(cr, x, y, s, a, rot=0.0):
    if a <= 0.01: return
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.set_source_rgba(*_mix(DUST, NIGHT, 0.3), a); cr.set_line_width(9); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(0, 60); cr.line_to(0, -40); cr.stroke()
    cr.set_source_rgba(*INK, a); cr.set_line_width(10); cr.move_to(-50, -30); cr.curve_to(-20, -55, 20, -55, 50, -30); cr.stroke()
    cr.restore()

def nugget(cr, x, y, r, a):
    if a <= 0.01: return
    cr.set_source_rgba(*GOLDH, a); cr.new_path()
    for i in range(7):
        ang = i/7*2*math.pi; rr = r*(1 + 0.25*math.sin(i*2.9)); cr.line_to(x + rr*math.cos(ang), y + rr*0.8*math.sin(ang))
    cr.close_path(); cr.fill()
    cr.set_source_rgba(*PARCH, a*0.7); cr.arc(x - r*0.3, y - r*0.3, r*0.25, 0, 2*math.pi); cr.fill()

def sun_rays(cr, x, y, r, a, k=1.0, n=12, col=None, t=0.0):
    """Engraved sun: a disc with straight and wavy rays."""
    if a <= 0.01: return
    col = col or _mix(GOLDH, NIGHT, 0.1)
    cr.set_source_rgba(*col, a*clampk(k*1.5)); cr.arc(x, y, r, 0, 2*math.pi); cr.fill()
    cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ang = i/n*2*math.pi + 0.05*math.sin(t); kk = clampk(k*2 - i/n)
        if kk <= 0: continue
        r0, r1 = r*1.3, r*(1.9 if i % 2 == 0 else 1.6)
        cr.set_source_rgba(*col, a*kk); cr.move_to(x + r0*math.cos(ang), y + r0*math.sin(ang)); cr.line_to(x + (r0 + (r1 - r0)*kk)*math.cos(ang), y + (r0 + (r1 - r0)*kk)*math.sin(ang)); cr.stroke()
