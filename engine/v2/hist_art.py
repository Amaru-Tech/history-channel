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
