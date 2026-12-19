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
