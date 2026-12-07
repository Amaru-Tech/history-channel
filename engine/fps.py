"""First-person 'retro shooter' renderer for long-form episodes (no weapons: Columbus's hands hold a logbook, a telescope...).
Everything is drawn on a 480x270 canvas and scaled x4 (nearest) to 1920x1080, Doom-style HUD at the bottom.
"""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

LW, LH = 480, 270          # low-res canvas
SC = 4                     # output scale
HOR = 118                  # horizon line
HUDY = 228                 # HUD top
FOC = 240                  # focal length (px)
CAMH = 0.55                # camera height above the floor (world units)

def font(sz, path): return ImageFont.truetype(path, sz)

# ---------------------------------------------------------------- floors and water (numpy)
_ys = np.arange(HOR + 1, HUDY)[:, None].astype(np.float32)
_xs = np.arange(LW)[None, :].astype(np.float32)
_Z = CAMH * FOC / (_ys - HOR)                    # depth per row
def floor(img, camz, camx=0.0, c1=(150, 110, 70), c2=(128, 92, 58), tile=0.5, fog=(40, 30, 30), fogd=9.0, ytop=HOR + 1):
    u = (_xs - LW / 2) * _Z / FOC + camx; v = _Z + camz
    chk = ((np.floor(u / tile) + np.floor(v / tile)) % 2).astype(np.float32)[..., None]
    col = np.array(c1, np.float32) * (1 - chk) + np.array(c2, np.float32) * chk
    f = np.clip(_Z / fogd, 0, 1)[..., None]
    col = col * (1 - f) + np.array(fog, np.float32) * f
    arr = np.asarray(img).copy(); y0 = max(ytop, HOR + 1)
    arr[y0:HUDY, :, :3] = col[y0 - HOR - 1:].astype(np.uint8)
    return Image.fromarray(arr)

_rng = np.random.default_rng(3); _noise = _rng.random((256, 256)).astype(np.float32)
def water(img, t, camz, deep=(30, 70, 130), light=(70, 120, 180), foam=(200, 225, 240), fog=(150, 190, 225), storm=0.0):
    u = ((_xs - LW / 2) * _Z / FOC * 6 + t * 0.6) % 256; v = ((_Z + camz) * 6 + np.sin(_xs * 0.05 + t) * 0.3) % 256
    n = _noise[v.astype(int) % 256, u.astype(int) % 256]
    band = (np.sin((_Z + camz) * 9 + t * 2 + n * 3) > 0.6).astype(np.float32)
    col = np.array(deep, np.float32)[None, None] * (1 - n[..., None] * 0.4) + np.array(light, np.float32) * (n[..., None] * 0.4)
    col = col * (1 - band[..., None] * 0.35) + np.array(light, np.float32) * band[..., None] * 0.35
    sp = (n > 0.985 - storm * 0.05)[..., None].astype(np.float32); col = col * (1 - sp) + np.array(foam, np.float32) * sp
    f = np.clip(_Z / 14, 0, 1)[..., None] ** 0.7; col = col * (1 - f) + np.array(fog, np.float32) * f
    arr = np.asarray(img).copy(); arr[HOR + 1:HUDY, :, :3] = col.astype(np.uint8); return Image.fromarray(arr)

def sky(d, top=(70, 120, 200), bot=(170, 205, 235), y1=HOR + 1):
    for y in range(0, y1):
        k = y / max(1, y1 - 1); d.line((0, y, LW, y), fill=tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3)))
def clouds(d, t, n=5, seed=1, col=(240, 245, 250), y0=12, y1=70):
    r = random.Random(seed)
    for k in range(n):
        x = (r.randint(0, LW) + t * r.uniform(2, 6)) % (LW + 80) - 40; y = r.randint(y0, y1); w = r.randint(24, 48)
        d.rectangle((x, y, x + w, y + 6), fill=col); d.rectangle((x + 6, y - 4, x + w - 8, y), fill=col)
def stars(d, seed=5, n=60):
    r = random.Random(seed)
    for k in range(n): x, y = r.randint(0, LW), r.randint(0, HOR - 10); d.point((x, y), fill=(230, 230, 250))

# ---------------------------------------------------------------- billboards
def billboard(img, sprite, wx, wz, camx=0.0, camz=0.0, height=1.7, flip=False, ground=0.0):
    z = wz - camz
    if z <= 0.25: return None
    hpx = height * FOC / z; s = hpx / sprite.height
    w, h = max(1, int(sprite.width * s)), max(1, int(hpx))
    sp = sprite.transpose(Image.FLIP_LEFT_RIGHT) if flip else sprite
    sp = sp.resize((w, h), Image.NEAREST)
    sx = LW / 2 + (wx - camx) * FOC / z; feet = HOR + (CAMH - ground) * FOC / z
    x, y = int(sx - w / 2), int(feet - h)
    if feet < 0 or x > LW or x + w < 0: return None
    # fog
    if z > 6:
        a = min(0.6, (z - 6) / 12); fog = Image.new("RGBA", sp.size, (60, 50, 50, 0)); sp = sp.copy(); arr = np.asarray(sp).astype(np.float32)
        arr[..., :3] = arr[..., :3] * (1 - a) + np.array([150, 170, 190]) * a; sp = Image.fromarray(arr.astype(np.uint8))
    img.alpha_composite(sp, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
    return (x, y, w, h)

def pillar(d, wx, wz, camx, camz, col=(200, 180, 140), dark=(150, 130, 100), width=0.35, height=3.2):
    z = wz - camz
    if z <= 0.3: return
    sx = LW / 2 + (wx - camx) * FOC / z; w = width * FOC / z; feet = HOR + CAMH * FOC / z; top = feet - height * FOC / z
    d.rectangle((sx - w / 2, top, sx + w / 2, feet), fill=col); d.rectangle((sx + w / 4, top, sx + w / 2, feet), fill=dark)
    d.rectangle((sx - w * 0.7, top, sx + w * 0.7, top + w * 0.3), fill=dark)

def wallstrip(d, z, camz, col=(120, 30, 40), height=3.4):
    zz = z - camz
    if zz <= 0.3: return
    feet = HOR + CAMH * FOC / zz; top = feet - height * FOC / zz; d.rectangle((0, top, LW, feet), fill=col)

def island(d, x, w, h, t=0, palms=2):
    d.polygon([(x - w, HOR + 1), (x - w * 0.6, HOR - h * 0.6), (x, HOR - h), (x + w * 0.5, HOR - h * 0.7), (x + w, HOR + 1)], fill=(70, 120, 60))
    d.line((x - w, HOR, x + w, HOR), fill=(230, 220, 160), width=1)
    for k in range(palms):
        px = x - w * 0.3 + k * w * 0.5; py = HOR - h * 0.8
        d.line((px, py, px + 2, py - h * 0.6), fill=(110, 80, 40), width=1)
        for dx, dy in ((-4, 1), (4, 1), (-3, -2), (3, -2)): d.line((px + 2, py - h * 0.6, px + 2 + dx, py - h * 0.6 + dy), fill=(40, 120, 40))

# ---------------------------------------------------------------- foreground: ship bow, hands
def deck(d, t, bob=0.0, wood=(120, 80, 45), dark=(80, 52, 30), rail=(95, 62, 36)):
    y0 = HUDY; by = HOR + 28 + bob
    d.polygon([(-60, y0), (540, y0), (256, by), (224, by)], fill=wood)
    for k in range(1, 12):
        x0 = -60 + k * 50; d.line((x0, y0, 224 + k * 32 / 12, by), fill=dark)
    d.polygon([(-60, y0), (224, by), (218, by - 4), (-60, HUDY - 30)], fill=rail)
    d.polygon([(540, y0), (256, by), (262, by - 4), (540, HUDY - 30)], fill=rail)
    d.line((-60, HUDY - 30, 218, by - 4), fill=dark, width=2); d.line((540, HUDY - 30, 262, by - 4), fill=dark, width=2)
    # bowsprit and foremast
    d.line((240, by, 240, by - 26), fill=dark, width=3)
    d.rectangle((236, 0, 244, by - 26), fill=(110, 75, 40))
    d.polygon([(176, 8 + bob), (304, 8 + bob), (298, 70 + bob), (182, 70 + bob)], fill=(236, 228, 205), outline=(150, 140, 120))
    d.rectangle((228, 22 + bob, 252, 56 + bob), fill=(200, 30, 40)); d.rectangle((210, 34 + bob, 270, 44 + bob), fill=(200, 30, 40))

SKIN = (222, 176, 136); SKIN_D = (184, 136, 100); SLEEVE = (40, 48, 110); SLEEVE_D = (28, 32, 78); CUFF = (230, 220, 200)
def hand(d, x, y, flip=False, item=None, t=0.0):
    s = -1 if flip else 1
    # sleeve coming from bottom edge
    d.polygon([(x - 26 * s, HUDY), (x + 22 * s, HUDY), (x + 18 * s, y + 18), (x - 14 * s, y + 22)], fill=SLEEVE)
    d.polygon([(x + 6 * s, HUDY), (x + 22 * s, HUDY), (x + 18 * s, y + 18), (x + 8 * s, y + 20)], fill=SLEEVE_D)
    d.rectangle((min(x - 14 * s, x + 18 * s), y + 14, max(x - 14 * s, x + 18 * s), y + 20), fill=CUFF)
    d.rectangle((min(x - 12 * s, x + 14 * s), y - 4, max(x - 12 * s, x + 14 * s), y + 14), fill=SKIN)
    for k in range(4): d.rectangle((min(x - 12 * s + k * 7 * s, x - 7 * s + k * 7 * s), y - 10, max(x - 12 * s + k * 7 * s, x - 7 * s + k * 7 * s), y - 2), fill=SKIN)
    d.line((x - 12 * s, y + 14, x + 14 * s, y + 14), fill=SKIN_D)
    if item == "book":
        bx = x - 40 if not flip else x - 20
        d.rectangle((bx, y - 42, bx + 60, y - 6), fill=(110, 60, 30), outline=(60, 30, 10)); d.rectangle((bx + 4, y - 40, bx + 56, y - 8), fill=(236, 226, 196))
        d.line((bx + 30, y - 40, bx + 30, y - 8), fill=(150, 130, 100))
        for k in range(5): d.line((bx + 8, y - 34 + k * 5, bx + 26, y - 34 + k * 5), fill=(120, 110, 90)); d.line((bx + 34, y - 34 + k * 5, bx + 52, y - 34 + k * 5), fill=(120, 110, 90))
    elif item == "scope":
        d.polygon([(x - 6, y - 4), (x + 6, y - 4), (x + 3, y - 60), (x - 3, y - 60)], fill=(170, 130, 50), outline=(90, 60, 20))
        d.rectangle((x - 5, y - 30, x + 5, y - 26), fill=(110, 70, 30))
    elif item == "scroll":
        d.rectangle((x - 30, y - 38, x + 30, y - 6), fill=(236, 220, 170), outline=(120, 90, 40)); d.rectangle((x - 34, y - 40, x - 28, y - 4), fill=(200, 170, 110))
        for k in range(4): d.line((x - 22, y - 30 + k * 6, x + 22, y - 30 + k * 6), fill=(120, 100, 70))
        d.ellipse((x + 10, y - 16, x + 22, y - 6), fill=(180, 30, 30))
    elif item == "gold":
        for k in range(4): d.rectangle((x - 14 + k * 7, y - 12 - (k % 2) * 3, x - 8 + k * 7, y - 6 - (k % 2) * 3), fill=(240, 196, 40), outline=(150, 110, 10))
    elif item == "chains":
        for k in range(6): d.ellipse((x - 30 + k * 10, y + 2 + (k % 2) * 3, x - 18 + k * 10, y + 10 + (k % 2) * 3), outline=(170, 175, 185), width=2)

# ---------------------------------------------------------------- HUD
def hud(img, st, fnt, fnt_big, face):
    d = ImageDraw.Draw(img); d.fontmode = "1"
    d.rectangle((0, HUDY, LW, LH), fill=(70, 64, 60))
    for y in range(HUDY, LH, 4):
        for x in range((y // 4) % 2 * 4, LW, 8): d.point((x, y), fill=(84, 78, 72))
    d.line((0, HUDY, LW, HUDY), fill=(160, 150, 140)); d.line((0, HUDY + 1, LW, HUDY + 1), fill=(30, 26, 24))
    for x0, x1 in ((4, 160), (198, 282), (320, 476)): d.rectangle((x0, HUDY + 5, x1, LH - 5), fill=(44, 40, 38), outline=(110, 102, 96))
    # health
    hp = max(0, min(100, st["hp"]))
    d.text((10, HUDY + 9), "HEALTH", font=fnt, fill=(200, 190, 170))
    d.text((120, HUDY + 9), f"{int(round(hp))}%", font=fnt, fill=(230, 60, 50), anchor="ra" if False else None)
    d.rectangle((10, HUDY + 24, 154, HUDY + 34), fill=(30, 10, 10), outline=(0, 0, 0))
    col = (220, 40, 40) if hp > 35 else ((240, 120, 30) if (st["t"] * 4) % 2 < 1 else (140, 20, 20))
    d.rectangle((11, HUDY + 25, 11 + int(142 * hp / 100), HUDY + 33), fill=col)
    # face (Doom style), reacts to state
    fx, fy = 240 - face.width // 2, HUDY + 4
    img.alpha_composite(face, (fx, fy)); dd = d; m = st.get("mood", "ok"); ex, ey, my = fx + face.width // 2, fy + 21, fy + 27
    if m == "hurt":
        dd.rectangle((ex - 3, my, ex + 3, my + 1), fill=(120, 20, 20)); dd.rectangle((ex - 7, ey - 4, ex - 5, ey - 4), fill=(40, 20, 20)); dd.rectangle((ex + 5, ey - 4, ex + 7, ey - 4), fill=(40, 20, 20))
        if (st["t"] * 3) % 2 < 1: dd.point((ex + 8, ey + 6), fill=(200, 30, 30))
    elif m == "happy":
        dd.line((ex - 4, my, ex + 4, my), fill=(110, 40, 30)); dd.point((ex - 5, my - 1), fill=(110, 40, 30)); dd.point((ex + 5, my - 1), fill=(110, 40, 30))
    elif m == "angry":
        dd.line((ex - 8, ey - 5, ex - 3, ey - 3), fill=(30, 20, 20)); dd.line((ex + 3, ey - 3, ex + 8, ey - 5), fill=(30, 20, 20))
    # gold and year
    d.text((328, HUDY + 9), "GOLD", font=fnt, fill=(200, 190, 170))
    for k in range(3): d.ellipse((328 + k * 3, HUDY + 22 - k * 2, 340 + k * 3, HUDY + 32 - k * 2), fill=(240, 196, 40), outline=(140, 100, 10))
    d.text((352, HUDY + 22), str(int(st["gold"])), font=fnt, fill=(240, 200, 60))
    d.text((470, HUDY + 9), st.get("year", ""), font=fnt, fill=(170, 200, 230), anchor="ra")
    d.text((470, HUDY + 22), st.get("place", ""), font=fnt, fill=(170, 200, 230), anchor="ra")

def objective(d, text, fnt, done=False, t=0.0):
    if not text: return
    lab = ("OBJECTIVE COMPLETE: " if done else "OBJECTIVE: ") + text
    w = d.textlength(lab, font=fnt); d.rectangle((4, 4, 12 + w, 18), fill=(0, 0, 0))
    d.text((8, 7), lab, font=fnt, fill=(120, 230, 120) if done else (240, 220, 120))

def subtitle(d, text, fnt, lines_max=5):
    import textwrap
    if not text: return
    ls = textwrap.wrap(text, 54)[-lines_max:]; lh = 11; y = HUDY - 6 - lh * len(ls)
    for k, ln in enumerate(ls):
        w = d.textlength(ln, font=fnt); x = LW / 2 - w / 2
        d.rectangle((x - 3, y + k * lh - 2, x + w + 2, y + k * lh + 9), fill=(0, 0, 0))
        d.text((x, y + k * lh), ln, font=fnt, fill=(255, 255, 255))

def scale_out(img): return img.convert("RGB").resize((LW * SC, LH * SC), Image.NEAREST)

# ---------------------------------------------------------------- top-down MOBA view (context maps)
def moba(img, t, box, land, path=None, prog=0.0, labels=(), known_lon=None, lakes=(), units=3, dots=(), title=None, fnt=None, unit_name=""):
    """box=(lon0, lon1, lat0, lat1); land=list of polygons [(lon,lat),...]; path=[(lon,lat)...] traveled up to prog (0..1)."""
    lon0, lon1, lat0, lat1 = box; W, H = LW, HUDY
    P = lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = _noise[(yy.astype(int) * 3 + int(t * 2)) % 256, (xx.astype(int) * 2 + int(t * 6)) % 256]
    sea = np.zeros((H, W, 3), np.float32) + np.array([30, 74, 132], np.float32)
    rip = ((np.sin(xx * 0.35 + yy * 0.12 + t * 2.0) + n * 1.2) > 1.6).astype(np.float32)[..., None]
    sea = sea * (1 - rip * 0.4) + np.array([90, 140, 196], np.float32) * rip * 0.4
    base = Image.fromarray(sea.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(base)
    for poly in land:
        pts = [P(*q[:2]) for q in poly]
        d.polygon(pts, fill=(96, 136, 72)); d.line(pts + [pts[0]], fill=(214, 200, 150), width=2)
    for poly in lakes: d.polygon([P(*q) for q in poly], fill=(30, 74, 132))
    arr = np.asarray(base).astype(np.float32)
    landmask = (np.abs(arr[..., 1] - 136) < 2)[..., None]
    tex = (n > 0.82)[..., None] & landmask
    arr[..., :3] = np.where(tex, arr[..., :3] * 0.72, arr[..., :3])
    trees = (n > 0.965)[..., None] & landmask; arr[..., :3] = np.where(trees, np.array([40, 84, 40], np.float32), arr[..., :3])
    # fog of war: revealed = known world (east of known_lon) + a radius around the traveled path
    if known_lon is not None:
        lon = lon0 + xx / W * (lon1 - lon0); rev = (lon >= known_lon).astype(np.float32)
        if path:
            seg = _path_points(path, prog, 60)
            for (lx, ly) in seg:
                px, py = P(lx, ly); rev = np.maximum(rev, np.clip(1.6 - np.hypot(xx - px, yy - py) / 34, 0, 1))
        rev = np.clip(rev, 0, 1)[..., None]
        fogc = arr[..., :3].mean(axis=2, keepdims=True) * 0.25 + 8
        arr[..., :3] = arr[..., :3] * rev + fogc * (1 - rev)
    m = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(m); d.fontmode = "1"
    for lon, lat in dots:
        x, y = P(lon, lat); d.rectangle((x - 2, y - 2, x + 2, y + 2), fill=(240, 220, 120), outline=(0, 0, 0))
    if path:
        full = [P(*q) for q in path]
        for i in range(len(full) - 1):   # planned route: green dashes
            (x0, y0), (x1, y1) = full[i], full[i + 1]; L = max(1, math.hypot(x1 - x0, y1 - y0))
            for s in range(0, int(L), 6):
                a = s / L; d.point((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), fill=(120, 240, 120))
        gx, gy = full[-1]; k = int(t * 4) % 2
        d.polygon([(gx - 4, gy - 8 - k), (gx + 4, gy - 8 - k), (gx, gy - 3 - k)], fill=(120, 240, 120))
        hx, hy, ang = _path_head(path, prog, P)
        for u in range(units):
            ox, oy = -math.cos(ang) * u * 18 + (u % 2) * 8, -math.sin(ang) * u * 18 - (u % 2) * 12
            if u == 0: d.ellipse((hx - 17, hy - 11, hx + 17, hy + 11), outline=(80, 240, 80))
            _ship_top(d, hx + ox, hy + oy, ang)
        d.rectangle((hx - 14, hy - 22, hx + 14, hy - 19), fill=(0, 0, 0)); d.rectangle((hx - 13, hy - 21, hx + 13, hy - 20), fill=(60, 220, 60))
        if unit_name and fnt: d.text((hx, hy - 30), unit_name, font=fnt, fill=(255, 255, 255), anchor="mm", stroke_width=1, stroke_fill=(0, 0, 0))
    if fnt:
        for txt, lon, lat, colr in labels:
            x, y = P(lon, lat); d.text((x, y), txt, font=fnt, fill=colr, anchor="mm", stroke_width=1, stroke_fill=(0, 0, 0))
        if title:
            w = d.textlength(title, font=fnt); d.rectangle((LW - w - 12, 4, LW - 4, 18), fill=(0, 0, 0)); d.text((LW - w - 8, 7), title, font=fnt, fill=(240, 220, 120))
    img.paste(m, (0, 0))

def _path_points(path, prog, n):
    pts = []; L = [math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]) for i in range(len(path) - 1)]; tot = sum(L) or 1
    for k in range(n + 1):
        s = prog * tot * k / n; i = 0
        while i < len(L) - 1 and s > L[i]: s -= L[i]; i += 1
        a = min(1, s / (L[i] or 1)); pts.append((path[i][0] + (path[i + 1][0] - path[i][0]) * a, path[i][1] + (path[i + 1][1] - path[i][1]) * a))
    return pts
def _path_head(path, prog, P):
    a, b = _path_points(path, max(0.0, prog - 0.01), 1)[-1], _path_points(path, max(0.01, prog), 1)[-1]
    (x0, y0), (x1, y1) = P(*a), P(*b); return x1, y1, math.atan2(y1 - y0, x1 - x0) if (x1, y1) != (x0, y0) else math.pi
def _ship_top(d, x, y, ang):
    c, s = math.cos(ang), math.sin(ang)
    hull = [(13, 0), (6, 6), (-11, 6), (-13, 0), (-11, -6), (6, -6)]
    d.polygon([(x + px * c - py * s, y + px * s + py * c) for px, py in hull], fill=(120, 80, 40), outline=(40, 24, 10))
    for sx in (-4, 5): d.line((x + sx * c - 8 * s, y + sx * s + 8 * c, x + sx * c + 8 * s, y + sx * s - 8 * c), fill=(240, 236, 220), width=3)
    d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=(200, 30, 40))

# ---------------------------------------------------------------- extra environment helpers (episode builds)
def floor_near(img, camz, zmax, **kw):
    """floor only for rows closer than zmax (beach sand in front of the sea)."""
    out = floor(img, camz, **kw); a = np.asarray(img).copy(); b = np.asarray(out)
    rows = np.where(_Z[:, 0] <= zmax)[0] + HOR + 1
    if len(rows): a[rows[0]:HUDY] = b[rows[0]:HUDY]
    return Image.fromarray(a)

def _img(w, h): return Image.new("RGBA", (w, h), (0, 0, 0, 0))
def prop_palm():
    im = _img(30, 64); d = ImageDraw.Draw(im)
    for k in range(40): x = 14 + int(math.sin(k / 9) * 3); d.rectangle((x, 63 - k, x + 2, 63 - k), fill=(120, 84, 44))
    for dx, dy in ((-14, 4), (14, 4), (-11, -3), (11, -3), (0, -6)):
        d.line((15, 24, 15 + dx, 24 + dy), fill=(40, 120, 50), width=3)
    return im
def prop_hut():
    im = _img(44, 36); d = ImageDraw.Draw(im)
    d.rectangle((6, 16, 38, 35), fill=(170, 130, 80)); d.rectangle((18, 22, 26, 35), fill=(60, 40, 20))
    d.polygon([(0, 18), (22, 0), (44, 18)], fill=(200, 170, 90)); d.line((0, 18, 44, 18), fill=(150, 120, 60))
    return im
def prop_house():
    im = _img(48, 40); d = ImageDraw.Draw(im)
    d.rectangle((2, 12, 46, 39), fill=(176, 168, 150)); d.polygon([(0, 14), (24, 0), (48, 14)], fill=(160, 60, 40))
    d.rectangle((20, 24, 28, 39), fill=(80, 50, 30)); d.rectangle((8, 20, 14, 26), fill=(40, 40, 60)); d.rectangle((34, 20, 40, 26), fill=(40, 40, 60))
    return im
def prop_church():
    im = _img(40, 60); d = ImageDraw.Draw(im)
    d.rectangle((4, 24, 36, 59), fill=(230, 222, 200)); d.polygon([(2, 26), (20, 10), (38, 26)], fill=(170, 60, 40))
    d.rectangle((18, 0, 21, 12), fill=(80, 60, 40)); d.rectangle((15, 3, 24, 5), fill=(80, 60, 40)); d.rectangle((16, 42, 24, 59), fill=(90, 60, 30))
    return im
def prop_palisade(burnt=False):
    im = _img(64, 30); d = ImageDraw.Draw(im)
    for k in range(0, 64, 6):
        h = 30 if not burnt else (8 + (k * 7) % 14)
        d.rectangle((k, 30 - h, k + 4, 29), fill=(120, 84, 44) if not burnt else (40, 34, 30)); d.polygon([(k, 30 - h), (k + 2, 26 - h), (k + 4, 30 - h)], fill=(120, 84, 44) if not burnt else (30, 26, 24))
    return im
def prop_tree():
    im = _img(36, 56); d = ImageDraw.Draw(im)
    d.rectangle((16, 30, 20, 55), fill=(100, 70, 40)); d.ellipse((2, 2, 34, 36), fill=(46, 110, 50)); d.ellipse((8, 6, 24, 20), fill=(70, 140, 70))
    return im
def prop_crate():
    im = _img(20, 18); d = ImageDraw.Draw(im); d.rectangle((0, 0, 19, 17), fill=(150, 110, 60), outline=(80, 52, 26)); d.line((0, 0, 19, 17), fill=(80, 52, 26)); d.line((19, 0, 0, 17), fill=(80, 52, 26)); return im
def prop_bed():
    im = _img(56, 26); d = ImageDraw.Draw(im); d.rectangle((0, 8, 55, 25), fill=(110, 70, 40)); d.rectangle((2, 4, 53, 14), fill=(230, 226, 214)); d.rectangle((2, 2, 14, 10), fill=(250, 250, 250)); return im
def prop_gallows():
    im = _img(40, 60); d = ImageDraw.Draw(im); d.rectangle((4, 0, 8, 59), fill=(90, 60, 30)); d.rectangle((4, 0, 36, 4), fill=(90, 60, 30)); d.line((32, 4, 32, 18), fill=(200, 180, 120)); return im
def prop_smoke(t):
    im = _img(30, 60); d = ImageDraw.Draw(im)
    for k in range(6):
        y = 56 - ((t * 12 + k * 10) % 56); r = 4 + (56 - y) / 8; x = 15 + math.sin(t + k) * 4
        d.ellipse((x - r, y - r, x + r, y + r), fill=(90, 90, 90, 150))
    return im

def rain(d, t, n=120, seed=2):
    r = random.Random(seed)
    for k in range(n):
        x = (r.randint(0, LW) + t * 60) % LW; y = (r.randint(0, HUDY) + t * 300 + k * 7) % HUDY
        d.line((x, y, x - 3, y + 8), fill=(170, 190, 220))
def level_card(d, n, name, fnt, a=1.0):
    if a <= 0: return
    tw = d.textlength(f"LEVEL {n}", font=fnt) * 3
    big = fnt.font_variant(size=24); mid = fnt.font_variant(size=16)
    d.rectangle((60, 70, 420, 150), fill=(0, 0, 0)); d.rectangle((60, 70, 420, 150), outline=(240, 220, 120), width=2)
    d.text((240, 95), f"LEVEL {n}", font=big, fill=(240, 220, 120), anchor="mm"); d.text((240, 128), name, font=mid, fill=(255, 255, 255), anchor="mm")
def big_card(d, top, bottom, fnt, col=(220, 40, 40)):
    big = fnt.font_variant(size=32); mid = fnt.font_variant(size=8)
    d.rectangle((0, 70, LW, 138 if bottom else 116), fill=(0, 0, 0)); d.line((0, 70, LW, 70), fill=col); d.line((0, 138 if bottom else 116, LW, 138 if bottom else 116), fill=col)
    d.text((240, 92), top, font=big, fill=col, anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0))
    if bottom: d.text((240, 126), bottom, font=mid, fill=(255, 255, 255), anchor="mm", stroke_width=1, stroke_fill=(0, 0, 0))
