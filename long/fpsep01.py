"""Long episode 1 in first person: 'Columbus: From Discovery to Chains' (~15 min, 16:9).
python3 fpsep01.py check [scene ...] | audio | render A B | final"""
import numpy as np
import os, sys, json, subprocess, hashlib, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nsload import load
from PIL import Image, ImageDraw
import fps
from fps import LW, LH, HOR, HUDY

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f"{HERE}/oute1"
for p in ("aud", "clips", "chk"): os.makedirs(f"{OUT}/{p}", exist_ok=True)
FINAL = f"{HERE}/ep_long01_columbus_EN.mp4"
X = load(5); NS4 = load(4)
SP = X["SP"]; SP.update({k: v for k, v in NS4["SP"].items() if k not in SP})
F8 = fps.font(8, X["FONT"]); FPS = 30
FACE = SP["col"].crop((14, 4, 38, 38))
PROPS = dict(palm=fps.prop_palm(), hut=fps.prop_hut(), house=fps.prop_house(), church=fps.prop_church(), wall=fps.prop_palisade(),
             burnt=fps.prop_palisade(True), tree=fps.prop_tree(), crate=fps.prop_crate(), bed=fps.prop_bed(), gallows=fps.prop_gallows())
LAND = [X["AMER"], X["EURAF"], X["GB"], X["IE"], X["CUBA"], X["HISP"]]
CARIB = [X["AMER"], X["CUBA2"], X["HISP2"], X["PR"], X["JAM"], X["FLA"], X["TRINIDAD"]] if "TRINIDAD" in X else [X["AMER"], X["CUBA2"], X["HISP2"], X["PR"], X["JAM"]]
W_ = (255, 255, 255); Y_ = (240, 220, 120); G_ = (150, 150, 150); B_ = (200, 230, 255)

def bubble(d, text, x, y):
    w = d.textlength(text, font=F8); x = max(w / 2 + 6, min(LW - w / 2 - 6, x))
    d.rectangle((x - w / 2 - 3, y - 3, x + w / 2 + 3, y + 9), fill=(255, 255, 255), outline=(0, 0, 0))
    d.polygon([(x - 3, y + 9), (x + 3, y + 9), (x, y + 13)], fill=(255, 255, 255)); d.text((x - w / 2, y), text, font=F8, fill=(0, 0, 0))
def tag(d, text, x, y, fg=(0, 0, 0), bg=(240, 220, 120)):
    w = d.textlength(text, font=F8); d.rectangle((x - w / 2 - 2, y - 2, x + w / 2 + 2, y + 9), fill=bg); d.text((x - w / 2, y), text, font=F8, fill=fg)

# ---------------------------------------------------------------- environments
def env(img, S, t, li, p):
    k = S["env"]; d = ImageDraw.Draw(img); camz = min(S.get("walk", 0) * t, S.get("walkmax", 99)); bob = math.sin(t * 7) * 1.2 if S.get("walk") and camz < S.get("walkmax", 99) else 0
    shake = (math.sin(t * 40) * 2 if S.get("shake") and li in S["shake"] else 0)
    if k in ("sea", "sea_night", "storm"):
        night = k != "sea"; sbob = math.sin(t * (3.5 if k == "storm" else 1.6)) * (5 if k == "storm" else 2.5)
        if k == "storm": fps.sky(d, (30, 34, 44), (70, 76, 90))
        elif night: fps.sky(d, (10, 14, 40), (40, 50, 90)); fps.stars(d)
        else: fps.sky(d); fps.clouds(d, t)
        pal = ((14, 24, 60), (30, 50, 100), (140, 160, 200), (40, 50, 90)) if night and k != "storm" else (((40, 50, 70), (70, 80, 100), (200, 210, 220), (70, 76, 90)) if k == "storm" else ())
        img.paste(fps.water(img, t, t * 0.8, *pal, storm=1.0 if k == "storm" else 0.0)); d = ImageDraw.Draw(img)
        if night and k == "sea_night": d.ellipse((380, 20, 396, 36), fill=(240, 240, 220))
        for fn in S.get("far", []): fn(img, d, t, li, p)
        for spk, wx, wz in S.get("ships", []): fps.billboard(img, SP["ship"], wx, wz, 0, 0, height=2.2)
        d = ImageDraw.Draw(img); fps.deck(d, t, sbob + shake)
        people(img, S, li, p, 0, ground=0.05)
        d = ImageDraw.Draw(img)
        if k == "storm": fps.rain(d, t)
        return d, sbob * 0.5 + shake
    # land
    skyk = S.get("sky", "day")
    if skyk == "day": fps.sky(d); fps.clouds(d, t)
    elif skyk == "night": fps.sky(d, (10, 14, 40), (40, 50, 90)); fps.stars(d)
    elif skyk == "storm": fps.sky(d, (30, 34, 44), (70, 76, 90))
    elif skyk == "dusk": fps.sky(d, (60, 40, 90), (240, 150, 90))
    elif skyk == "indoor": d.rectangle((0, 0, LW, HOR), fill=S.get("wallc", (70, 18, 26)))
    if S.get("seaback"):
        img.paste(fps.water(img, t, t * 0.3, *((((14, 24, 60), (30, 50, 100), (140, 160, 200), (40, 50, 90))) if skyk == "night" else ())))
        img.paste(fps.floor_near(img, camz, S.get("zsea", 7), c1=S["fc"][0], c2=S["fc"][1], tile=1.5, fog=S["fc"][0], fogd=99))
    else:
        img.paste(fps.floor(img, camz, c1=S["fc"][0], c2=S["fc"][1], tile=S.get("tile", 0.6), fog=S.get("fog", (60, 20, 26)), fogd=S.get("fogd", 14)))
    d = ImageDraw.Draw(img)
    for fn in S.get("far", []): fn(img, d, t, li, p)
    if S.get("backwall"): fps.wallstrip(d, S["backwall"], camz, col=S.get("wallc2", (110, 24, 34)), height=3.6)
    for fn in S.get("wall", []): fn(img, d, t, li, p)
    if S.get("pillars"):
        for z in range(2, int(S["backwall"]), 2):
            for wx in (-1.6, 1.6): fps.pillar(d, wx, z, 0, camz, col=(214, 190, 130), dark=(160, 136, 90))
    items = [(wz, ("prop", nm, wx, h, fl)) for nm, wx, wz, h, fl in S.get("props", [])]
    items += [(pp[2], ("person", i, pp)) for i, pp in enumerate(S.get("people", []))]
    for wz, it in sorted(items, key=lambda a: -a[0]):
        if it[0] == "prop":
            _, nm, wx, h, fl = it
            if "|" in nm: a_, b_, k_ = nm.split("|"); nm = b_ if li >= int(k_) else a_
            im = PROPS[nm] if nm in PROPS else (fps.prop_smoke(t) if nm == "smoke" else SP[nm])
            fps.billboard(img, im, wx, wz, 0, camz, height=h, flip=fl)
        else: person(img, S, it[1], it[2], li, p, camz)
    d = ImageDraw.Draw(img)
    if skyk == "storm": fps.rain(d, t)
    return d, bob + shake

def person(img, S, i, pp, li, p, camz, ground=0.0):
    key, wx, wz = pp[:3]; opt = pp[3] if len(pp) > 3 else {}
    if "from" in opt and li < opt["from"]: return
    if "until" in opt and li > opt["until"]: return
    r = fps.billboard(img, SP[key], wx, wz, 0, camz, height=opt.get("h", 1.75), flip=opt.get("flip", False), ground=ground)
    if r:
        d = ImageDraw.Draw(img); x, y, w, h = r
        if opt.get("name") and opt.get("name_line", li) == li: tag(d, opt["name"], x + w / 2, max(22, y - 12))
        for bl, txt, at in opt.get("say", []):
            if bl == li and p > at: bubble(d, txt, x + w / 2, max(24, y - 26))
def people(img, S, li, p, camz, ground=0.0):
    for i, pp in sorted(enumerate(S.get("people", [])), key=lambda a: -a[1][2]): person(img, S, i, pp, li, p, camz, ground)

def mapscene(img, S, t, li, p):
    M = S["map"]; n = len(S["lines"]); r0, r1 = M["prog"][0][0], M["prog"][-1][1]; prog = r0 + (r1 - r0) * (li + p) / n
    fps.moba(img, t, M["box"], M.get("land", LAND), path=M.get("path"), prog=prog, known_lon=M.get("known"), units=M.get("units", 3), dots=M.get("dots", []),
             fnt=F8, unit_name=M.get("unit", "COLUMBUS"), labels=M.get("labels", []), title=M.get("title", "TACTICAL MAP"))
    d = ImageDraw.Draw(img); d.fontmode = "1"
    if M.get("extra"): M["extra"](img, d, t, li, p)
    return d, 0

# ---------------------------------------------------------------- map extras
def Pw(box): lon0, lon1, lat0, lat1 = box; return lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * LW, (lat1 - lat) / (lat1 - lat0) * HUDY)
WORLD = (-100, 30, -40, 60)
def pope_line(img, d, t, li, p):
    P = Pw(WORLD)
    for lon, col, show in ((-38, (240, 220, 120), li >= 0), (-46.5, (240, 80, 80), li >= 1)):
        if not show: continue
        x = P(lon, 0)[0]
        for y in range(0, HUDY, 6): d.line((x, y, x, y + 3), fill=col, width=2)
    tag(d, "1493: POPE'S LINE", P(-38, 0)[0] + 50, 30) if li == 0 else tag(d, "1494: TORDESILLAS", P(-46.5, 0)[0] + 52, 30, (255, 255, 255), (170, 30, 30))
    if li >= 1: tag(d, "SPAIN", P(-75, 0)[0], 120); tag(d, "PORTUGAL", P(-20, 0)[0], 120); tag(d, "BRAZIL", P(-45, -10)[0] - 10, 150, (255, 255, 255), (30, 90, 40))
    if li == 2: tag(d, "1507: AMERICA", P(-62, 10)[0], 70, (0, 0, 0), (240, 220, 120))
def swap_arrows(img, d, t, li, p):
    P = Pw(WORLD); icons_w = ["c_maize", "c_potato", "c_tomato", "c_cacao", "c_chili"]; icons_e = ["c_wheat", "cane", "horse", "pig0", "cow"]
    for k, nm in enumerate(icons_w):
        a = ((t * 0.12 + k / 5) % 1); x0, y0 = P(-70, 15 - k * 6); x1, y1 = P(-5, 40 - k * 3)
        if nm in SP: im = SP[nm].resize((14, 14), Image.NEAREST) if SP[nm].width < 40 else SP[nm].resize((18, 18), Image.NEAREST); img.alpha_composite(im, (int(x0 + (x1 - x0) * a), int(y0 + (y1 - y0) * a)))
    if li >= 1:
        for k, nm in enumerate(icons_e):
            a = ((t * 0.12 + k / 5) % 1); x0, y0 = P(-8, 36 - k * 3); x1, y1 = P(-72, 18 - k * 5)
            if nm in SP: im = SP[nm].resize((18, 18), Image.NEAREST); img.alpha_composite(im, (int(x0 + (x1 - x0) * a), int(y0 + (y1 - y0) * a)))
    tag(d, "AMERICAS > EUROPE", 120, 30); tag(d, "EUROPE > AMERICAS", 360, 30, (255, 255, 255), (30, 90, 160)) if li >= 1 else None
ATL = (-96, 12, 6, 52)
BONES = [(-4.7, 41.6, "1", "VALLADOLID", "1506"), (-6.0, 37.4, "2", "SEVILLE", "1509"), (-69.9, 18.5, "3", "SANTO DOMINGO", "1544"),
         (-82.4, 23.1, "4", "HAVANA", "1795"), (-6.0, 37.4, "5", "SEVILLE", "1898")]
def bones_trip(img, d, t, li, p):
    P = Pw(ATL); path = [(a, b) for a, b, *_ in BONES]
    prog = min(1.0, p * 1.15) if li == 0 else 1.0
    pts = [P(*q) for q in path]
    for i in range(len(pts) - 1):   # route, dashed, slightly offset on the return leg
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]; off = 7 if i == 3 else 0; L = max(1, math.hypot(x1 - x0, y1 - y0))
        for s in range(0, int(L), 7):
            a = s / L; d.rectangle((x0 + (x1 - x0) * a - 1, y0 + (y1 - y0) * a + off - 1, x0 + (x1 - x0) * a + 1, y0 + (y1 - y0) * a + off + 1), fill=(220, 220, 255))
    # stop badges: number + name + year
    seen = {}
    for k, (lon, lat, n, name, yr) in enumerate(BONES):
        x, y = P(lon, lat); first = name not in seen; seen[name] = True
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(240, 220, 120), outline=(0, 0, 0))
        if name == "SEVILLE":
            ty = y + (10 if first else 24); tag(d, f"{n} {name} {yr}", x - 46, ty)
        elif name == "VALLADOLID": tag(d, f"{n} {name} {yr}", x - 20, y - 18)
        elif name == "HAVANA": tag(d, f"{n} {name} {yr}", x + 30, y - 20)
        else: tag(d, f"{n} {name} {yr}", x + 50, y - 20)
    # ghost ship carrying the coffin
    if li >= 1: hx, hy = P(-34, 33)   # after the trip the ghost rests mid-ocean, clear of the labels
    else: hx, hy, ang = fps._path_head(path, max(0.02, prog), P)
    fps._ship_top(d, hx, hy + 6, 0)
    d.rectangle((hx - 7, hy - 4, hx + 7, hy + 2), fill=(90, 56, 30), outline=(30, 16, 6)); d.line((hx - 1, hy - 3, hx - 1, hy + 1), fill=(240, 220, 120)); d.line((hx - 3, hy - 2, hx + 1, hy - 2), fill=(240, 220, 120))
    g = SP["col"].resize((26, 42), Image.NEAREST); a = np.asarray(g).astype(np.float32)
    a[..., :3] = a[..., :3] * 0.35 + np.array([170, 200, 255]) * 0.65; a[..., 3] *= 0.6 + 0.1 * math.sin(t * 4)
    gi = Image.fromarray(a.astype(np.uint8)); img.alpha_composite(gi, (int(hx - 13), int(hy - 46 + math.sin(t * 3) * 2)))
    d.text((hx, hy - 52), "MY BONES", font=F8, fill=(220, 230, 255), anchor="mm", stroke_width=1, stroke_fill=(0, 0, 0))
    if li >= 1:
        x, y = P(-6.0, 37.4); tag(d, "2006: DNA MATCH", x - 46, y + 38, (255, 255, 255), (30, 120, 60))
    if li >= 2:
        x, y = P(-69.9, 18.5); k = int(t * 3) % 2
        d.text((x + 16, y + 4 - k), "?", font=F8.font_variant(size=24), fill=(255, 80, 80), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0))
        tag(d, "WE HAVE THE REAL BONES!", x + 70, y + 16, (255, 255, 255), (170, 30, 30))
def deathroom(img, d, t, li, p):
    fl = 0.85 + 0.15 * math.sin(t * 9) * math.sin(t * 3.3)
    # window with night sky
    d.rectangle((34, 22, 104, 86), fill=(40, 28, 20)); d.rectangle((40, 28, 98, 80), fill=(14, 20, 52))
    d.ellipse((76, 34, 88, 46), fill=(230, 230, 210)); d.line((69, 28, 69, 80), fill=(40, 28, 20), width=3); d.line((40, 54, 98, 54), fill=(40, 28, 20), width=3)
    tag(d, "VALLADOLID", 69, 90) if li < 4 else None
    # crucifix above the bed
    d.rectangle((258, 26, 264, 66), fill=(120, 80, 40)); d.rectangle((248, 36, 274, 42), fill=(120, 80, 40))
    # portrait of Isabella with black mourning ribbon
    d.rectangle((330, 24, 384, 86), fill=(150, 110, 40)); d.rectangle((334, 28, 380, 82), fill=(60, 30, 30))
    img.alpha_composite(SP["isa"].resize((30, 52), Image.NEAREST), (342, 30)); d = ImageDraw.Draw(img)
    d.line((330, 24, 384, 86), fill=(10, 10, 10), width=4)
    if li == 0: tag(d, "QUEEN ISABELLA 1451-1504", 357, 92, (255, 255, 255), (20, 20, 20))
    # my chains on a hook
    d.rectangle((424, 30, 430, 34), fill=(90, 90, 96))
    for k in range(7): y = 36 + k * 7; d.ellipse((420 + (k % 2) * 4, y, 430 + (k % 2) * 4, y + 8), outline=(150, 150, 160), width=2)
    if li in (1, 2): tag(d, "MY CHAINS", 428, 92)
    # candles: warm flicker
    for x in (200, 318):
        d.rectangle((x - 3, 70, x + 3, 92), fill=(236, 226, 200)); d.ellipse((x - 3, 60 - 2 * fl, x + 3, 70), fill=(255, int(200 * fl), 80))
    if li >= 4:   # Fernando's library
        d.rectangle((120, 12, 236, 112), fill=(90, 60, 34))
        cols = [(170, 40, 40), (40, 90, 150), (60, 120, 60), (200, 160, 60), (120, 60, 120)]
        for r in range(4):
            y0 = 18 + r * 24; d.rectangle((124, y0 + 20, 232, y0 + 22), fill=(60, 40, 22))
            for b in range(16): d.rectangle((126 + b * 6.6, y0 + 4 + (b * 7) % 5, 130 + b * 6.6, y0 + 20), fill=cols[(b + r) % 5])
        tag(d, "SEVILLE: 15,000 BOOKS", 178, 2, (255, 255, 255), (60, 40, 22))
def deadly(img, d, t, li, p):
    tag(d, "INVISIBLE CARGO", 240, 30, (255, 255, 255), (170, 30, 30))

# ---------------------------------------------------------------- far props for sea scenes
def island_far(size):
    def f(img, d, t, li, p): fps.island(d, 170, size, size * 0.16, palms=3)
    return f
def island_grow(img, d, t, li, p):
    if li >= 1: fps.island(d, 170, 110 if li >= 2 else 80, 18 if li >= 2 else 12, palms=3)
def reef(img, d, t, li, p):
    if li >= 1:
        for k in range(9): x = 120 + k * 30; d.rectangle((x, HOR + 30 + (k % 3) * 4, x + 16, HOR + 34 + (k % 3) * 4), fill=(200, 200, 190))
def moon_eclipse(img, d, t, li, p):
    k = 0 if li < 3 else min(1, (p + (li - 3)) * 0.9)
    col = (int(240 - 120 * k), int(240 - 200 * k), int(220 - 190 * k)); d.ellipse((300, 24, 330, 54), fill=col)
def sun_far(img, d, t, li, p): d.ellipse((330, HOR - 30, 360, HOR), fill=(255, 210, 120))

def _bedc():
    b = PROPS["bed"].copy(); s = SP["sleeper"]; w = int(b.width * 0.9); s2 = s.resize((w, max(1, int(s.height * w / s.width))), Image.NEAREST)
    b.alpha_composite(s2, ((b.width - w) // 2, max(0, int(b.height * 0.18) - s2.height // 2))); return b
PROPS["bedc"] = _bedc()
# ---------------------------------------------------------------- STORY
SAND = ((230, 210, 150), (220, 198, 138)); GRASS = ((110, 150, 80), (98, 138, 70)); DIRT = ((150, 120, 80), (138, 108, 70))
STONE = ((120, 116, 110), (100, 96, 92)); RED = ((170, 40, 50), (220, 180, 90)); WOOD = ((140, 100, 60), (126, 88, 52))
def L(sp, cap=None, **ev): return (sp, cap or sp, ev)
def M(box, path, prog, **kw): return dict(box=box, path=path, prog=prog, **kw)
CANARY, PALOS, BAH = X["CANARY"], X["PALOS"], X["BAHAMAS"]; CADIZ = (-6.3, 36.5)

STORY = [
 dict(env="map", level=0, year="1451-1506", place="GENOA", card="title", map=M(WORLD, None, [(0, 0)] * 3, dots=[(8.9, 44.4)], labels=[("GENOA", 9, 47, W_), ("EUROPE", 15, 46, Y_), ("AFRICA", 18, 5, Y_), ("ASIA? THAT WAY >>>", -70, 30, G_)], known=-20, title="NEW GAME"),
   lines=[L("My name is Christopher Columbus. You may think you know my story.", hp=100, gold=0, obj="", mood="ok"),
          L("I was born in Genoa, the son of a wool weaver. I went to sea as a boy."),
          L("I crossed an ocean, found a world, governed it, and came home in chains."),
          L("This time, you will see it through my eyes. Five levels. One life.")]),
 # ============ LEVEL 1
 dict(env="court", level=1, levelname="THE VOYAGE", year="1486", place="CASTILE", walk=0.3, walkmax=5.0, sky="indoor", fc=RED, backwall=10.5, pillars=True,
   people=[("ferd", -0.45, 9.0, dict(h=1.8)), ("isa", 0.35, 9.0, dict(say=[(6, "YES.", 0.6)]))], hand="scroll",
   lines=[L("For years, kings laughed at my plan. Sail west, I said, and you will reach Asia.", obj="WIN A ROYAL SPONSOR", mood="angry"),
   L("I waited six years at the Spanish court, following the queen from city to city."),
   L("My plan rested on old books, on Marco Polo, and on a mistake about the size of the Earth."),
          L("My math was simple. Japan was about four thousand kilometers away.", "My math was simple. Japan was about 4,000 km away."),
          L("My math was wrong. The real distance was closer to twenty thousand, with a whole continent in between.", "My math was wrong. The real distance was closer to 20,000 km, with a whole continent in between."),
          L("Portugal said no. Spain's experts said no. Then, in January fourteen ninety-two, Spain took Granada, and the queen finally had time for me.", "Portugal said no. Spain's experts said no. Then, in January 1492, Spain took Granada, and the queen finally had time for me."),
          L("In April, at Santa Fe, she signed. Admiral of the Ocean Sea, viceroy of any land I found, and a tenth of all its riches.", "In April, at Santa Fe, she signed: Admiral of the Ocean Sea, viceroy of any land I found, and a tenth of all its riches.", done=True, mood="happy")]),
 dict(env="map", level=1, year="1492", place="PALOS", map=M((-84, 8, 8, 46), [PALOS, CANARY, (-40, 26), BAH], [(0.0, 0.14), (0.14, 0.9)], known=-19, dots=[PALOS, CANARY],
        labels=[("PALOS", -1, 36.5, W_), ("CANARY ISLANDS", -15.5, 24.5, W_), ("SPAIN", -2, 40.5, Y_), ("AFRICA", 0, 22, Y_), ("UNKNOWN", -48, 36, G_), ("ASIA?", -74, 30, G_), ("<<< TRADE WINDS", -36, 18, B_)]),
   lines=[L("August third. We left Palos with three ships and about ninety men. First south, to the Canary Islands.", "August 3. We left Palos with three ships and about ninety men. First south, to the Canary Islands.", obj="REACH THE INDIES", done=False, mood="ok"),
   L("Two brothers from Palos, the Peenthones, captained the Pinta and the Neenya. I commanded the Santa Maria.", "Two brothers from Palos, the Pinzóns, captained the Pinta and the Niña. I commanded the Santa María."),
   L("In the Canaries we repaired the Pinta's rudder, and loaded water, wood and food."),
          L("On September sixth we turned west, riding the trade winds, into waters no map had ever shown.", "On September 6 we turned west, riding the trade winds, into waters no map had ever shown.")]),
 dict(env="sea", level=1, year="1492", place="ATLANTIC", ships=[("s", -6, 16), ("s", 5, 13)], hand="book",
   people=[("sailor", -0.85, 2.6, dict(say=[(0, "TURN BACK!", 0.4)])), ("esp0", 0.95, 2.9, {}), ("set1", -0.35, 3.6, {})],
   lines=[L("Weeks passed, and still no land. My crew wanted to turn back.", hp=62, mood="hurt"),
          L("So I kept two logbooks. In the one they saw, the distance was always shorter.", mood="ok"),
          L("Then the sea gave us hope. A carved stick. A branch with berries. Birds flying southwest.", hp=75),
          L("Each night, my men sang the Salve Regina on deck, and prayed for land.")]),
 dict(env="sea_night", level=1, year="1492", place="OCT 12", ships=[("s", -6, 16), ("s", 5, 13)], hand="scope", far=[island_grow],
   people=[("sailor", -0.85, 2.6, dict(say=[(1, "LAND! LAND!", 0.2)])), ("esp0", 0.95, 2.9, {})],
   lines=[L("October twelfth, two in the morning. A sailor on the Pinta, Rodrigo de Triana, shouted.", "October 12, two in the morning. A sailor on the Pinta, Rodrigo de Triana, shouted."),
          L("Land! Land!", hp=92, mood="happy"),
          L("The crown had promised a lifetime pension to the first man who saw land. I said I had seen a light the night before, and kept it myself.", gold=10, done=True)]),
 dict(env="beach", level=1, year="1492", place="GUANAHANI", walk=0.15, walkmax=1.2, sky="day", fc=SAND, seaback=True, zsea=6, hand="none",
   props=[("palm", -2.6, 5, 3.2, False), ("palm", 2.4, 6.5, 3.4, True), ("palm", -1.4, 9, 3.0, False)],
   people=[("tai0", 0.6, 4.0, dict(flip=True, name="TAINO PEOPLE", say=[(3, "GOLD?", 0.3)])), ("tai1", 1.3, 4.6, dict(flip=True)), ("tai2", -0.3, 4.4, dict(flip=True)), ("sailor", -1.5, 3.4, {})],
   lines=[L("The island was called Gwanahanee. I named it San Salvador, and claimed it for Castile.", "The island was called Guanahani. I named it San Salvador, and claimed it for Castile.", obj="CLAIM THE LAND"),
   L("I planted the royal banner, and the fleet's notary wrote down my claim."),
          L("Its people were the Tyeeno. They came to trade parrots, cotton thread and spears.", "Its people were the Taíno. They came to trade parrots, cotton thread and spears.", done=True),
          L("Then I noticed small pieces of gold in their noses. From that moment, I had one question. Where does the gold come from?", "Then I noticed small pieces of gold in their noses. From that moment, I had one question: where does the gold come from?", obj="FIND THE GOLD", done=False, gold=15),
          L("I was sure this was Asia. So I called them Indians. I never admitted otherwise."),
          L("When I sailed on, I took several Tyeeno with me as guides, by force.", "When I sailed on, I took several Taíno with me as guides, by force.")]),
 dict(env="map", level=1, year="1493", place="EUROPE", map=M(WORLD, None, [(0, 0)] * 3, labels=[("SPAIN", -4, 41, Y_), ("NEW LANDS", -75, 22, W_)], known=-200, extra=pope_line, title="DIPLOMACY"),
   lines=[L("Back in Europe, my news started a race. In fourteen ninety-three, the Pope drew a line down the ocean. West for Spain, east for Portugal.", "Back in Europe, my news started a race. In 1493, the Pope drew a line down the ocean: west for Spain, east for Portugal."),
          L("A year later, at Tordesillas, they moved the line west. That is why Brazil speaks Portuguese today."),
          L("And the name of the land? In fifteen oh seven, a German mapmaker gave it to Amerigo Vespucci, not to me. America.", "And the name of the land? In 1507, a German mapmaker gave it to Amerigo Vespucci, not to me: America."),
          L("Level one complete. I had crossed the ocean and found new lands. But I had little gold, and no route to Asia.", mood="happy")]),
 # ============ LEVEL 2
 dict(env="map", level=2, levelname="LA NAVIDAD", year="1492", place="CARIBBEAN", map=M((-86, -64, 15, 27), [(-74.6, 23.9), (-75.7, 21.2), (-74.2, 20.25), (-72.4, 19.95)], [(0, 0.5), (0.5, 1.0)], land=CARIB, units=2,
        labels=[("BAHAMAS", -76, 25.8, W_), ("CUBA", -79, 22.2, W_), ("HISPANIOLA", -71, 20.6, W_)], dots=[(-72.2, 19.75)]),
   lines=[L("I sailed on from island to island, looking for gold.", obj="FIND THE GOLD"),
   L("On Cuba, I sent two men inland to find the Great Khan. They found villages, hammocks, and men smoking rolled leaves. Tobacco."),
          L("The Pinta was gone. Its captain, Martin Alonso Peenthone, had sailed off on his own, looking for gold too.", "The Pinta was gone. Its captain, Martín Alonso Pinzón, had sailed off on his own, looking for gold too.", mood="angry"),
          L("Then I reached a large island I named Hispaniola.", mood="ok")]),
 dict(env="sea_night", level=2, year="1492", place="DEC 24", ships=[], hand="none", far=[island_far(140), reef], shake=[2],
   people=[("boy", 0.6, 2.6, dict(name="SHIP'S BOY", name_line=1))] if "boy" in SP else [("sailor", 0.6, 2.6, dict(name="SHIP'S BOY", name_line=1))],
   lines=[L("Christmas Eve, fourteen ninety-two. I was exhausted, and went to sleep.", "Christmas Eve, 1492. I was exhausted, and went to sleep.", mood="ok"),
          L("The helmsman broke the rules. He handed the tiller to a ship's boy, and went to sleep too."),
          L("Just before midnight, the current pushed the Santa Maria onto a reef. The hull cracked open.", "Just before midnight, the current pushed the Santa María onto a reef. The hull cracked open.", hp=48, mood="hurt"),
          L("I decided it was God's will. The wreck had shown me where to build."),
          L("The Santa Maria was my largest ship. By morning, she was gone.", "The Santa María was my largest ship. By morning, she was gone.")]),
 dict(env="beach", level=2, year="1492", place="DEC 25", sky="dusk", fc=SAND, seaback=True, zsea=6, hand="none",
   props=[("palm", -2.6, 5, 3.2, False), ("palm", 2.4, 6.5, 3.4, True), ("crate", -0.6, 3.2, 0.6, False), ("crate", -0.2, 3.6, 0.6, False), ("crate", 0.3, 3.1, 0.6, False)],
   people=[("guaca", 0.9, 4.0, dict(flip=True, name="GUACANAGARI")), ("tai1", 1.6, 4.6, dict(flip=True)), ("tai0", -1.4, 4.2, {})],
   lines=[L("A Tyeeno chief, Gwakanagaree, sent his people in canoes to save our cargo. They worked all night. Nothing went missing.", "A Taíno chief, Guacanagarí, sent his people in canoes to save our cargo. They worked all night. Nothing went missing.", hp=60, mood="ok"),
          L("They traded gold for small brass bells. I was sure a gold mine was close.", gold=25, mood="happy")]),
 dict(env="town", level=2, year="1492", place="LA NAVIDAD", sky="day", fc=DIRT, walk=0.1, walkmax=1.0, hand="none", tile=0.8, fog=(170, 200, 230), fogd=30,
   props=[("wall", -2.0, 6, 1.2, False), ("wall", 0.0, 6.6, 1.2, False), ("wall", 2.0, 6, 1.2, False), ("hut", -1.2, 8, 1.6, False), ("palm", 2.8, 7, 3.2, True)],
   people=[("sailor", -0.6, 3.6, dict(name="39 MEN")), ("esp0", 0.3, 3.9, {}), ("set1", 1.0, 3.5, {})],
   lines=[L("The little Neenya could not carry everyone home. So I built a fort from the timbers of my wrecked ship.", "The little Niña could not carry everyone home. So I built a fort from the timbers of my wrecked ship."),
          L("I called it La Navidad. Christmas. The first European settlement in the Americas since the Vikings.", "I called it La Navidad: Christmas. The first European settlement in the Americas since the Vikings."),
          L("I left them food for a year, seeds, and the ship's boat. Their commander was Diego de Arana, a cousin of the mother of my son Fernando."),
          L("Thirty-nine men stayed behind, with orders to find the gold mine.", "Thirty-nine men stayed behind, with orders to find the gold mine.", obj="RETURN TO SPAIN")]),
 dict(env="map", level=2, year="1493", place="ATLANTIC", map=M((-84, 8, 8, 46), [(-71.5, 20.3), (-55, 30), (-27, 38.5), (-9.3, 38.7), (-6.9, 37.2)], [(0, 0.45), (0.45, 1.0)], known=-200, units=2, dots=[(-27, 38.5), (-6.9, 37.2)],
        labels=[("AZORES", -27, 41, W_), ("LISBON", -12, 41, W_), ("PALOS", -1, 36.5, W_), ("STORM!", -40, 34, (255, 120, 120))]),
   lines=[L("I found the Pinta again in January. On the way home, a storm split us apart.", hp=50, mood="hurt"),
   L("Another storm drove me into Lisbon. The king of Portugal, who had once rejected me, now received me."),
          L("Both ships reached Palos on the same day. March fifteenth, fourteen ninety-three.", "Both ships reached Palos on the same day: March 15, 1493.", done=True, hp=80, mood="happy")]),
 dict(env="court", level=2, year="1493", place="BARCELONA", walk=0.2, walkmax=2.2, sky="indoor", fc=RED, backwall=10.5, pillars=True, hand="gold",
   people=[("ferd", -0.45, 8.0, dict(h=1.8)), ("isa", 0.35, 8.0, {}), ("tai0", -1.1, 6.0, dict(from_=0)), ("tai1", 1.1, 6.3, dict(flip=True))],
   lines=[L("In Barcelona, the king and queen received me with full honors. I showed them parrots, gold, and several Tyeeno people I had brought across the ocean.", "In Barcelona, the king and queen received me with full honors. I showed them parrots, gold, and several Taíno people I had brought across the ocean.", gold=40),
          L("They let me sit in their presence, an honor kept for the greatest nobles of Spain."),
          L("They confirmed my titles, and ordered a second voyage at once. This time, a much bigger one.", obj="RETURN WITH AN ARMY", done=False, hp=100),
          L("Level two complete. I was a hero, admiral and viceroy, the most famous sailor in Europe. And thirty-nine of my men were waiting for me. Or so I thought.", "Level two complete. I was a hero, admiral and viceroy, the most famous sailor in Europe. And 39 of my men were waiting for me. Or so I thought.", mood="happy")]),
 # ============ LEVEL 3
 dict(env="map", level=3, levelname="THE ARMY", year="1493", place="CADIZ", map=M((-84, 8, 8, 46), [CADIZ, (-17.3, 28.1), (-35, 20), (-61.4, 15.4)], [(0, 0.35), (0.35, 0.7), (0.7, 1.0)], known=-200, units=7, unit="17 SHIPS", dots=[CADIZ],
        labels=[("CADIZ", -1, 34, W_), ("LA GOMERA", -15, 25, W_), ("DOMINICA", -55, 12.5, W_)]),
   lines=[L("September fourteen ninety-three. I left Cadiz with seventeen ships and about twelve hundred men.", "September 1493. I left Cádiz with seventeen ships and about 1,200 men.", obj="RETURN WITH AN ARMY"),
          L("We carried horses, cattle, pigs, wheat and sugarcane. A floating farm."),
          L("In just twenty-one days we crossed the ocean. We reached an island on November third. It was a Sunday, Domingo in Spanish, so I named it Dominica.", "In just 21 days we crossed the ocean. We reached an island on November 3. It was a Sunday, Domingo in Spanish, so I named it Dominica."),
          L("Then we sailed north through new islands: Gwadaloop, Montserrat, Anteegwa, Puerto Rico.", "Then we sailed north through new islands: Guadeloupe, Montserrat, Antigua, Puerto Rico.", done=True)]),
 dict(env="ruins", level=3, year="1493", place="LA NAVIDAD", sky="day", fc=DIRT, walk=0.15, walkmax=1.5, hand="none", tile=0.8, fog=(170, 200, 230), fogd=30,
   props=[("burnt", -2.0, 6, 0.9, False), ("burnt", 0.0, 6.6, 0.9, False), ("burnt", 2.0, 6, 0.9, False), ("smoke", -0.6, 6.4, 1.6, False), ("palm", 2.8, 7, 3.2, True)],
   people=[("guaca", 1.2, 4.2, dict(flip=True, from_=3, name="GUACANAGARI", name_line=3, say=[(3, "I WAS WOUNDED!", 0.3)]))],
   lines=[L("November. I fired a cannon to greet my fort. No answer.", obj="FIND THE 39 MEN", mood="ok"),
          L("La Navidad was ashes. All thirty-nine men were dead.", hp=40, mood="hurt"),
          L("Near the fort, we found the bodies of eleven men, buried under the grass."),
          L("Gwakanagaree blamed a rival chief, Kah-o-nah-bo. He showed me a bandaged leg. My doctor found no wound.", "Guacanagarí blamed a rival chief, Caonabo. He showed me a bandaged leg. My doctor found no wound."),
          L("The Tyeeno said my men had brought it on themselves. They stole gold and took women from the villages.", "The Taíno said my men had brought it on themselves. They stole gold and took women from the villages.", done=False)]),
 dict(env="town", level=3, year="1494", place="LA ISABELA", sky="day", fc=DIRT, walk=0.2, walkmax=2.0, hand="none", tile=0.8, fog=(170, 200, 230), fogd=30, seaback=False,
   props=[("church", -1.6, 7, 2.6, False), ("house", 1.6, 7.5, 2.2, False), ("hut", -3.0, 9, 1.6, False), ("hut", 3.2, 9.5, 1.6, False), ("palm", 3.6, 6, 3.2, True)],
   people=[("friar", -0.8, 4.4, dict(name="FRIAR", name_line=1)), ("esp0", 0.5, 4.2, {}), ("set2", 1.2, 5.0, {})],
   lines=[L("I needed a new base, so I founded a town on the north coast. La Isabela, named after the queen.", obj="BUILD A COLONY", hp=55, mood="ok"),
          L("On January sixth, fourteen ninety-four, our priests said Mass there.", "On January 6, 1494, our priests said Mass there."),
          L("We built houses of stone, a church, and a storehouse. It was the first planned European town in the Americas."),
          L("But my men had come for gold, not to farm. Food ran out, and fever spread.", hp=38, mood="hurt"),
          L("Later that year, I fell ill myself, and spent months in bed.")]),
 dict(env="jungle", level=3, year="1494", place="CIBAO", sky="day", fc=GRASS, walk=0.25, walkmax=2.5, hand="none", tile=0.8, fog=(160, 200, 160), fogd=16,
   props=[("tree", -2.2, 4, 2.6, False), ("tree", 2.4, 5, 2.8, True), ("tree", -2.8, 8, 3.0, False), ("tree", 2.6, 9, 2.8, False), ("tree", -1.8, 12, 3.0, True), ("tree", 2.0, 13, 3.0, False), ("wall", 0, 11, 1.2, False)],
   people=[("esp0", -0.6, 5.8, {}), ("esp1", 0.5, 6.2, {}), ("tai0", 1.6, 9.0, dict(flip=True, from_=2)), ("tai1", 2.0, 9.6, dict(flip=True, from_=2))],
   lines=[L("In March, I marched inland to the Seebao valley, where the gold was, and built a fort, Santo Tomas.", "In March, I marched inland to the Cibao valley, where the gold was, and built a fort, Santo Tomás.", obj="FIND THE GOLD", mood="ok", hp=55),
          L("The gold we found was little. Mostly dust, washed out of the rivers."),
          L("Soon every Tyeeno adult in the region was forced to bring us gold, every three months. Those who could not were punished.", "Soon every Taíno adult in the region was forced to bring us gold, every three months. Those who could not were punished.", gold=70),
          L("In fourteen ninety-five, Tyeeno chiefs rose against us. We crushed them with horses and dogs.", "In 1495, Taíno chiefs rose against us. We crushed them with horses and dogs.", hp=60)]),
 dict(env="sea", level=3, year="1494", place="CUBA", ships=[("s", 6, 14)], hand="scroll", far=[island_far(260)],
   people=[("dES", 0.9, 2.8, dict(name="NOTARY")), ("sailor", -0.85, 2.6, dict(say=[(2, "IT'S AN ISLAND...", 0.6)])), ("esp0", -0.2, 3.6, {})],
   lines=[L("Then I explored the coast of Cuba. I was sure it was the mainland of Asia.", obj="PROVE IT IS ASIA", done=False),
   L("We sailed along its southern coast for weeks, among hundreds of small islands."),
          L("I made my crew swear an oath before a notary. Anyone who later said Cuba was an island would be fined, and could have his tongue cut out.", mood="angry"),
          L("In fifteen oh eight, a captain sailed all the way around it. Cuba was an island.", "In 1508, a captain sailed all the way around it. Cuba was an island.", mood="ok")]),
 dict(env="town", level=3, year="1495", place="LA ISABELA", sky="storm", fc=DIRT, hand="none", tile=0.8, fog=(70, 76, 90), fogd=20, shake=[0],
   props=[("church", -1.6, 7, 2.6, False), ("house", 1.6, 7.5, 2.2, False), ("palm", 3.0, 5.5, 3.2, True), ("pig0", -0.8, 3.5, 0.6, False), ("pig0", 0.9, 4.2, 0.6, True), ("pig0", 0.2, 5.0, 0.6, False)],
   people=[],
   lines=[L("In fourteen ninety-five, hurricanes struck La Isabela, and sank ships in the harbor.", "In 1495, hurricanes struck La Isabela, and sank ships in the harbor.", hp=35, mood="hurt"),
          L("A few years later, the town was abandoned. My brother Bartholomew founded a new capital in the south: Santo Domingo."),
          L("Meanwhile, angry settlers sailed back to Spain, and complained about me and my brothers.", mood="angry"),
          L("But the pigs we brought ran wild and multiplied across the islands. They stayed long after we left.", done=False, obj=""),
          L("Level three complete. I had built a colony, but it was failing. Hungry settlers, angry chiefs, and too little gold.", mood="hurt")]),
 # ============ LEVEL 4
 dict(env="dock", level=4, levelname="THE SWAP", year="1493", place="SEVILLE", sky="day", fc=WOOD, seaback=True, zsea=5, hand="none",
   props=[("crate", -1.4, 3.0, 0.6, False), ("crate", -1.0, 3.4, 0.6, False), ("crate", 1.2, 3.2, 0.6, False), ("c_potato", -1.2, 3.0, 0.5, False), ("c_maize", 1.2, 3.2, 0.7, False), ("c_tomato", -0.95, 3.4, 0.45, False)],
   people=[("sailor", 0.3, 4.0, {})], ships=[],
   lines=[L("I did not know it then. But my ships had started the greatest exchange of living things in history.", obj="WITNESS THE EXCHANGE", hp=70, mood="ok"),
          L("Before fourteen ninety-two, Italy had no tomatoes. Ireland had no potatoes. And the Americas had no horses.", "Before 1492, Italy had no tomatoes. Ireland had no potatoes. And the Americas had no horses."),
          L("In nineteen seventy-two, the historian Alfred Crosby gave it a name: the Columbian Exchange.", "In 1972, the historian Alfred Crosby gave it a name: the Columbian Exchange."),
          L("Plants, animals and germs crossed the Atlantic, in both directions.")]),
 dict(env="map", level=4, year="1500s", place="ATLANTIC", map=M(WORLD, None, [(0, 0)] * 2, known=-200, extra=swap_arrows, labels=[("AMERICAS", -80, 0, Y_), ("EUROPE", 10, 50, Y_), ("AFRICA", 18, 5, Y_)], title="TRADE ROUTES"),
   lines=[L("From the Americas went maize, potatoes, beans, tomatoes, peanuts, tobacco and cacao."),
          L("From Europe came wheat, olives, grapevines, sugarcane, horses, cattle and pigs."),
          L("In the fifteen hundreds, the Portuguese carried the chili pepper all the way to India.", "In the 1500s, the Portuguese carried the chili pepper all the way to India."),
          L("Later, sugar, coffee, bananas and oranges became giant crops in the Americas.")]),
 dict(env="market", level=4, year="1600s", place="EUROPE", sky="day", fc=STONE, walk=0.08, walkmax=1.0, hand="none", tile=0.5, fog=(170, 200, 230), fogd=30,
   props=[("house", -2.4, 7, 2.4, False), ("house", 2.4, 7.5, 2.4, True), ("crate", -1.3, 5.0, 0.6, False), ("c_cacao", -1.3, 4.9, 0.5, False), ("crate", 1.3, 5.2, 0.6, False), ("c_potato", 1.3, 5.1, 0.5, False), ("c_chili", 0.0, 6.0, 0.45, False)],
   people=[("isa", -1.6, 5.2, dict(name="SPANISH COURT", name_line=0)), ("ferd", 1.7, 5.6, dict(name="FREDERICK THE GREAT", name_line=2, from_=2))],
   lines=[L("The Aztecs drank cacao bitter and cold. In Spain, people added sugar and drank it hot. Chocolate became the fashion at court."),
          L("Cassava crossed to Africa on Portuguese ships. Today, hundreds of millions of people eat it every day."),
          L("The potato changed Europe most. At first people distrusted it. Then kings like Frederick the Great ordered farmers to plant it, and it helped end centuries of famine.")]),
 dict(env="field", level=4, year="1500s", place="CARIBBEAN", sky="day", fc=GRASS, hand="none", tile=0.8, fog=(170, 200, 230), fogd=30,
   props=[(("cane"), x, z, 1.6, False) for x in (-2.4, -1.6, -0.8, 0.8, 1.6, 2.4) for z in (4, 6, 8)],
   people=[],
   lines=[L("Sugarcane, which I brought in fourteen ninety-three, grew better here than anywhere in Europe.", "Sugarcane, which I brought in 1493, grew better here than anywhere in Europe."),
          L("Plantations spread, and they needed workers. As the native population collapsed, planters turned to Africa. Millions of enslaved Africans were forced across the Atlantic.", mood="hurt")]),
 dict(env="plains", level=4, year="1700s", place="PLAINS", sky="dusk", fc=((150, 140, 80), (138, 128, 70)), hand="none", tile=1.0, fog=(230, 160, 110), fogd=20, far=[sun_far],
   props=[("horse", -1.8, 6, 1.4, False), ("horse", 1.5, 7, 1.4, True), ("horse", -0.4, 10, 1.4, False), ("horse", 2.4, 12, 1.4, True)],
   people=[("nrider", 0.6, 5.0, dict(h=2.0, name="COMANCHE RIDER", name_line=1, from_=1))],
   lines=[L("Our horses escaped and ran wild. Over two centuries, huge herds spread north, onto the Great Plains.", mood="ok"),
          L("Peoples like the Comanche became master riders. The horse changed how they hunted, traded and fought."),
          L("Within a few generations, whole nations were living on horseback.")]),
 dict(env="map", level=4, year="1650", place="AMERICAS", map=M(WORLD, None, [(0, 0)] * 2, known=-200, extra=deadly, labels=[("SMALLPOX", -78, 30, (255, 120, 120)), ("MEASLES", -62, 5, (255, 120, 120)), ("INFLUENZA", -88, 15, (255, 120, 120)), ("TYPHUS", -55, -15, (255, 120, 120))], title="OUTBREAK"),
   lines=[L("But the deadliest cargo was invisible. Smallpox, measles, influenza and typhus.", mood="hurt", hp=40),
          L("The peoples of the Americas had no immunity. Historians estimate that by sixteen fifty, about ninety percent of them had died.", "The peoples of the Americas had no immunity. Historians estimate that by 1650, about 90% of them had died."),
          L("The exchange reshaped what the whole planet eats. Pizza with tomato. Irish potatoes. Indian curry with chili. All began in fourteen ninety-two.", "The exchange reshaped what the whole planet eats. Pizza with tomato. Irish potatoes. Indian curry with chili. All began in 1492."),
          L("Level four complete. This was the real result of my voyages. Not a route to Asia, but a world that would never be the same again.")]),
 # ============ LEVEL 5
 dict(env="map", level=5, levelname="IN CHAINS", year="1498", place="PARIA", map=M((-84, -50, 4, 26), [(-61.5, 14.5), (-61.8, 10.2), (-63.5, 10.6), (-66.5, 13.5), (-69.9, 18.4)], [(0, 0.35), (0.35, 0.45), (0.45, 0.6)], land=CARIB, known=-200,
        labels=[("TRINIDAD", -61, 9.0, W_), ("ORINOCO", -62, 7.5, B_), ("HISPANIOLA", -71, 20.4, W_), ("SOUTH AMERICA", -66, 6, Y_)], dots=[(-61.8, 10.2)], title="THIRD VOYAGE"),
   lines=[L("In fourteen ninety-eight I sailed a third time, farther south, and reached the coast of South America.", "In 1498 I sailed a third time, farther south, and reached the coast of South America.", obj="RULE HISPANIOLA", hp=80, mood="ok", gold=70),
   L("I named the first island Trinidad, for its three hills."),
          L("Near the Orinoco river, the sea was full of fresh water. Only a huge land could pour out that much."),
          L("I wrote that it flowed from the Garden of Eden, and that the Earth was shaped like a pear.")]),
 dict(env="town", level=5, year="1500", place="S. DOMINGO", sky="day", fc=DIRT, hand="none", tile=0.8, fog=(170, 200, 230), fogd=30,
   props=[("house", -2.0, 7.5, 2.2, False), ("house", 2.0, 7.5, 2.2, True), ("gallows", -0.8, 6.0, 2.4, False)],
   people=[("set1", 0.9, 4.4, dict(name="SETTLERS", say=[(0, "TYRANT!", 0.5)])), ("set2", 1.5, 4.8, {}), ("bob", -0.2, 5.6, dict(from_=2, name="BOBADILLA", name_line=2)), ("esp0", 0.5, 6.0, dict(from_=2)), ("esp1", -0.8, 6.2, dict(from_=2))],
   lines=[L("Back on Hispaniola, the colony was close to civil war. Settlers sent complaints about my rule to Spain.", hp=60, mood="angry"),
          L("A Spanish official, Francisco Roldan, had led a revolt against me and my brothers. I hanged rebels.", "A Spanish official, Francisco Roldán, had led a revolt against me and my brothers. I hanged rebels."),
          L("In August fifteen hundred, the crown sent a judge, Francisco de Bobadeeya.", "In August 1500, the crown sent a judge, Francisco de Bobadilla.", obj="KEEP YOUR POWER"),
          L("He took my house, my gold and my papers. He arrested me and my brothers, and sent me home in chains.", hp=25, gold=0, mood="hurt")]),
 dict(env="sea_night", level=5, year="1500", place="ATLANTIC", ships=[], hand="chains",
   people=[("sailor", -0.85, 2.6, dict(name="CAPTAIN", say=[(0, "SHALL I REMOVE THEM?", 0.35)]))],
   lines=[L("On the voyage, the captain offered to remove the chains. I refused.", obj="", mood="angry"),
          L("Only the king and queen who ordered them could take them off. My son later wrote that I kept those chains for the rest of my life."),
          L("When I reached Cadiz in chains, people were shocked. The king and queen ordered my release.", "When I reached Cádiz in chains, people were shocked. The king and queen ordered my release.")]),
 dict(env="court", level=5, year="1502", place="SEVILLE", walk=0.2, walkmax=3.0, sky="indoor", fc=RED, backwall=10.5, pillars=True, hand="none",
   people=[("ferd", -0.45, 8.0, dict(h=1.8)), ("isa", 0.35, 8.0, {})],
   lines=[L("Ferdinand and Isabella set me free. But they never let me govern Hispaniola again.", hp=50, mood="ok"),
          L("In fifteen oh two, they let me sail one last time, with four old ships. I was forbidden to land at Santo Domingo.", "In 1502, they let me sail one last time, with four old ships. I was forbidden to land at Santo Domingo.", obj="ONE LAST VOYAGE")]),
 dict(env="storm", level=5, year="1502", place="S. DOMINGO", ships=[("s", -5, 12), ("s", 4, 15)], hand="none", shake=[1],
   people=[("sailor", 0.85, 2.6, dict(say=[(0, "HURRICANE!", 0.4)]))],
   lines=[L("A hurricane was coming. I warned the new governor. He ignored me."),
          L("His fleet sailed into the storm. About twenty ships sank, and Bobadeeya went down with them.", "His fleet sailed into the storm. About twenty ships sank, and Bobadilla went down with them.", hp=40, mood="hurt"),
          L("Only one of those ships reached Spain, the weakest of them all. It carried my share of the gold."),
          L("My ships survived. I explored Central America, from Honduras to Panama. But worms ate through the hulls."),
          L("Off Honduras, we met a great Maya trading canoe, loaded with cacao and cloth.")]),
 dict(env="beach", level=5, year="1503", place="JAMAICA", sky="day", fc=SAND, seaback=True, zsea=5, hand="none",
   props=[("ship", -1.8, 6.0, 2.0, False), ("ship", 1.6, 6.5, 2.0, True), ("palm", -3.0, 5, 3.2, False), ("palm", 3.2, 6, 3.4, True)],
   people=[("set1", -0.6, 3.6, dict(from_=2, name="MUTINEERS", name_line=2)), ("set2", 0.3, 3.9, dict(from_=2)), ("dES", 1.1, 3.4, dict(name="DIEGO MENDEZ", name_line=1, from_=1))],
   lines=[L("In fifteen oh three, my last ships could not float any longer. I ran them aground on Jamaica.", "In 1503, my last ships could not float any longer. I ran them aground on Jamaica.", hp=30, mood="hurt", obj="SURVIVE"),
          L("Two of my men, Diego Mendez and Bartolome Fieschi, crossed the open sea by canoe, to find help.", "Two of my men, Diego Méndez and Bartolomeo Fieschi, crossed the open sea by canoe, to find help."),
          L("They paddled for days across open water. Some of the Tyeeno rowers died of thirst.", "They paddled for days across open water. Some of the Taíno rowers died of thirst."),
          L("Half my crew mutinied. My brother Bartholomew defeated them on the beach.", mood="angry")]),
 dict(env="beach", level=5, year="1504", place="FEB 29", sky="night", fc=SAND, seaback=True, zsea=5, hand="book", far=[moon_eclipse],
   props=[("ship", -1.8, 6.0, 2.0, False), ("palm", -3.0, 5, 3.2, False), ("palm", 3.2, 6, 3.4, True)],
   people=[("tai0", 0.7, 3.8, dict(flip=True, name="TAINO CHIEFS", say=[(3, "TAKE THE FOOD!", 0.6)])), ("tai1", 1.4, 4.4, dict(flip=True))],
   lines=[L("Months passed, and the Tyeeno stopped bringing us food.", "Months passed, and the Taíno stopped bringing us food.", hp=22, mood="hurt"),
          L("But I had an almanac. It predicted a lunar eclipse on February twenty-ninth, fifteen oh four.", "But I had an almanac. It predicted a lunar eclipse on February 29, 1504."),
          L("I told the chiefs that God was angry, and would hide the moon."),
          L("When the moon turned red and dark, the food came back.", hp=55, mood="happy", obj="SURVIVE", done=True),
          L("I also used the eclipse to calculate where we were. My numbers were wrong again."),
          L("Rescue came in June fifteen oh four, a year after the shipwreck.", "Rescue came in June 1504, a year after the shipwreck.")]),
 dict(env="room", level=5, year="1506", place="VALLADOLID", sky="indoor", fc=STONE, backwall=5.5, wallc2=(70, 56, 52), hand="chains", gameover=2,
   props=[("bed|bedc|1", 0.4, 3.6, 0.9, False)], wall=[deathroom], wallc=(40, 30, 28),
   people=[("friar", -0.65, 3.4, dict(**{"from": 1}, until=3, name="FRIAR", name_line=1)), ("set1", -1.35, 3.0, dict(**{"from": 3}, until=3, name="MY SON DIEGO", name_line=3, say=[(3, "MY FATHER'S TITLES!", 0.55)])),
           ("set2", 1.45, 3.0, dict(**{"from": 4}, name="MY SON FERNANDO", name_line=4))],
   lines=[L("Back in Spain, Queen Isabella died in November fifteen oh four. I had lost my last protector.", "Back in Spain, Queen Isabella died in November 1504. I had lost my last protector.", hp=15, mood="hurt", obj=""),
          L("I died in Valladolid in fifteen oh six. I never got my power back.", "I died in Valladolid in 1506. I never got my power back.", hp=0, mood="hurt", obj=""),
          L("And I was still sure I had reached Asia."),
          L("For years after, my son Diego fought in the courts to win back my titles."),
          L("My other son, Fernando, built a library of fifteen thousand books in Seville. Some of my own books are still there, with my notes in the margins.")]),
 dict(env="map", level=5, year="1506-1898", place="AFTERLIFE", continue_=True, map=M(ATL, None, [(0, 0)] * 3, known=-200, units=0, unit="", labels=[], title="THE LAST VOYAGE", extra=bones_trip),
   lines=[L("Even after death, I kept sailing. My bones went to Seville, then Santo Domingo, then Havana, and back to Seville."),
          L("In two thousand six, DNA tests in Seville matched them to my brother Diego.", "In 2006, DNA tests in Seville matched them to my brother Diego."),
          L("Santo Domingo still says it has the real bones.")]),
 dict(env="map", level=6, year="", place="", card="end", map=M(WORLD, None, [(0, 0)] * 3, known=-200, labels=[("THE AMERICAS", -75, 10, Y_), ("EUROPE", 15, 46, Y_), ("AFRICA", 18, 5, Y_)], title="THE END"),
   lines=[L("I wanted a shortcut to Asia. I found two continents, and never accepted it."),
          L("I began as a hero, and ended in chains. But the worlds I connected would never be apart again."),
          L("If you enjoyed this story, subscribe for more history, told like a video game.")]),
]
# person option alias: from_ -> from
for S in STORY:
    for pp in S.get("people", []):
        if len(pp) > 3 and "from_" in pp[3]: pp[3]["from"] = pp[3].pop("from_")
# ---- dramatic narration (ElevenLabs): replace spoken text and captions, keep HUD events with their line
from drama01 import SCRIPT, REORDER, soften, fx
for _si, _S in enumerate(STORY):
    _old = [_S["lines"][k] for k in REORDER.get(_si, range(len(_S["lines"])))]
    _new = SCRIPT[_si]; assert len(_new) == len(_old), (_si, len(_new), len(_old))
    _S["lines"] = [(soften(sp), cap, ev) for (sp, cap), (_, _, ev) in zip(_new, _old)]
    _S["fx"] = [fx(sp) for sp, _ in _new]
LEVELS = {1: "THE VOYAGE", 2: "LA NAVIDAD", 3: "THE ARMY", 4: "THE SWAP", 5: "IN CHAINS"}

# ---------------------------------------------------------------- frame
import re as _re
_CH = {}
def sub_chunk(text, p, maxc=118):
    """Show the caption sentence by sentence, timed by character share of the line."""
    if text not in _CH:
        sents = [x for x in _re.split(r"(?<=[.!?])\s+", text) if x]; ch = [""]
        for x in sents:
            if ch[-1] and len(ch[-1]) + 1 + len(x) > maxc: ch.append(x)
            else: ch[-1] = (ch[-1] + " " + x).strip()
        tot = sum(len(c) for c in ch); acc = 0; ends = []
        for c in ch: acc += len(c); ends.append(acc / tot)
        _CH[text] = (ch, ends)
    ch, ends = _CH[text]
    for c, e in zip(ch, ends):
        if p <= e: return c
    return ch[-1]

def draw_frame(S, li, lt, ld, t, p, st):
    img = Image.new("RGBA", (LW, LH), (0, 0, 0, 255))
    if S["env"] == "map": d, bob = mapscene(img, S, t, li, p)
    else: d, bob = env(img, S, t, li, p)
    sp = S["lines"][li][0]; FX = S["fx"][li]
    if FX["whisper"]:  # darken the world on whispered lines
        img = Image.blend(img, Image.new("RGBA", img.size, (0, 0, 8, 255)), 0.38)
    if FX["shout"]:  # camera shake, strongest at the start of the line
        a = 4.0 * max(0.0, 1.0 - lt / 2.5)
        if a > 0.3:
            rnd = random.Random(int(t * 30)); dx, dy = rnd.uniform(-a, a), rnd.uniform(-a, a)
            img = img.transform(img.size, Image.AFFINE, (1, 0, dx, 0, 1, dy), fillcolor=(0, 0, 0, 255))
    d = ImageDraw.Draw(img); d.fontmode = "1"
    hand = S.get("hand", "none")
    if hand != "none" and S["env"] != "map": fps.hand(d, 380 if hand in ("book", "chains") else 390, 198 + bob, item=hand, t=t)
    fps.objective(d, st["obj"], F8, st.get("done", False))
    # cards
    if S.get("card") == "title" and li == 0: fps.big_card(d, "THE NEW WORLD", "CAMPAIGN 1  |  1492 TO 1506", F8, (240, 220, 120))
    if S.get("card") == "title" and li == 3 and p > 0.42: select_player(img, d, p)
    if S.get("card") == "end": fps.big_card(d, "THE END", "THANKS FOR PLAYING", F8, (240, 220, 120))
    if S.get("levelname") and li == 0 and lt < 3.0: fps.level_card(d, S["level"], S["levelname"], F8)
    if S.get("gameover") is not None and li == S["gameover"]: fps.big_card(d, "GAME OVER", "", F8)
    if "Level " in sp[:40] and " complete" in sp[:60] and lt < 3.2: fps.big_card(d, f"LEVEL {S['level']}", "COMPLETE", F8, (120, 230, 120))
    if S.get("continue_"):
        n = max(0, 9 - int(t)); d.text((10, 30), f"CONTINUE? {n}", font=F8.font_variant(size=16), fill=(240, 220, 120), anchor="lm", stroke_width=1, stroke_fill=(0, 0, 0))
    if not (S.get("card") == "title" and li == 3 and p > 0.42): fps.subtitle(d, sub_chunk(S["lines"][li][1], p), F8)
    fps.hud(img, st, F8, F8, FACE)
    return img

SLOTS = [("col", "CHRISTOPHER COLUMBUS", "NAVIGATOR", "GENOA")]
def select_player(img, d, p):
    """Fighting-game style SELECT PLAYER screen: slot 1 unlocked, others locked for future campaigns."""
    d.rectangle((40, 22, 440, 212), fill=(12, 10, 24)); d.rectangle((40, 22, 440, 212), outline=(240, 220, 120), width=2)
    d.text((240, 38), "SELECT PLAYER", font=F8.font_variant(size=16), fill=(240, 220, 120), anchor="mm")
    for k in range(12):
        r, c = divmod(k, 6); x = 76 + c * 56; y = 52 + r * 50; lit = k == 0
        d.rectangle((x, y, x + 46, y + 44), fill=(40, 34, 60) if lit else (24, 22, 30), outline=(240, 220, 120) if lit and int(p * 40) % 2 == 0 else (90, 90, 110), width=2)
        if lit:
            fc = FACE.resize((34, 40), Image.NEAREST); img.alpha_composite(fc, (x + 6, y + 2))
        else: d.text((x + 23, y + 22), "?", font=F8.font_variant(size=16), fill=(90, 90, 110), anchor="mm")
    d.text((240, 164), SLOTS[0][1], font=F8.font_variant(size=16), fill=(255, 255, 255), anchor="mm")
    d.text((240, 184), f"CLASS: {SLOTS[0][2]}     ORIGIN: {SLOTS[0][3]}", font=F8, fill=(240, 220, 120), anchor="mm")
    d.text((240, 198), "MORE PLAYERS UNLOCK IN FUTURE CAMPAIGNS", font=F8, fill=(110, 110, 130), anchor="mm")

def scene_state(si):
    st = dict(hp=100, gold=0, obj="", done=False, mood="ok")
    for S in STORY[:si]:
        for l in S["lines"]:
            st.update(l[2])
            if "obj" in l[2] and "done" not in l[2]: st["done"] = False
    return st

# ---------------------------------------------------------------- modes
DUR = f"{OUT}/durations.json"
def audio():
    durs = []
    for si, S in enumerate(STORY):
        ld = []
        for li, (sp, cap, ev) in enumerate(S["lines"]):
            raw = f"el/lines/s{si:02d}_{li}.wav"; pad = f"{OUT}/aud/p{si:02d}_{li}.wav"
            assert os.path.exists(raw), raw
            gap = 1.8 if li == len(S["lines"]) - 1 else 0.55
            if S.get("levelname") and li == 0: gap += 0.4
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", f"aresample=44100,apad=pad_dur={gap}", "-ac", "1", pad], check=True)
            dur = round(X["wavdur"](pad) * FPS) / FPS
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pad, "-af", f"apad=whole_dur={dur:.4f}", "-t", f"{dur:.4f}", pad + ".fit.wav"], check=True)
            ld.append(dur)
        durs.append(ld)
    json.dump(durs, open(DUR, "w")); print("total", round(sum(map(sum, durs)), 1))

def run(si, check=False, durs=None):
    S = STORY[si]; st = scene_state(si); hpv = float(st["hp"]); goldv = float(st["gold"])
    ld_all = durs[si] if durs else [4.0] * len(S["lines"])
    proc = None
    if not check:
        tmp = f"{OUT}/clips/s{si:02d}.tmp.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LW * 4}x{LH * 4}", "-r", str(FPS), "-i", "-",
                                 "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    acc = 0.0
    for li, ld in enumerate(ld_all):
        ev = S["lines"][li][2]; st.update(ev)
        if "obj" in ev and "done" not in ev: st["done"] = False
        st["year"], st["place"] = S["year"], S["place"]
        n = int(round(ld * FPS)); frames = [min(n - 1, int(n * 0.7))] if check else range(n)
        for fi in frames:
            lt = fi / FPS; t = acc + lt; p = lt / ld
            if check: hpv, goldv = st["hp"], st["gold"]
            hpv += (st["hp"] - hpv) * 0.05; goldv += (st["gold"] - goldv) * 0.08
            img = draw_frame(S, li, lt, ld, t, p, dict(st, hp=hpv, gold=round(goldv), t=t))
            if t < 0.3: img = Image.blend(Image.new("RGBA", img.size, (0, 0, 0, 255)), img, t / 0.3)
            out = fps.scale_out(img)
            if check: out.resize((960, 540)).save(f"{OUT}/chk/c{si:02d}_{li}.png")
            else: proc.stdin.write(out.tobytes())
        acc += ld
    if proc: proc.stdin.close(); assert proc.wait() == 0; os.rename(tmp, f"{OUT}/clips/s{si:02d}.mp4")

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "check":
        for si in ([int(a) for a in sys.argv[2:]] or range(len(STORY))): run(si, True)
        print("scenes", len(STORY), "lines", sum(len(S["lines"]) for S in STORY))
    elif mode == "audio": audio()
    elif mode == "render":
        durs = json.load(open(DUR))
        for si in range(int(sys.argv[2]), min(int(sys.argv[3]), len(STORY))):
            if not os.path.exists(f"{OUT}/clips/s{si:02d}.mp4"): run(si, False, durs); print("scene", si, flush=True)
    elif mode == "final":
        durs = json.load(open(DUR))
        A, B = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(STORY))
        R = range(A, B); total = sum(sum(durs[si]) for si in R)
        if (A, B) != (0, len(STORY)): FINAL = f"{OUT}/preview_s{A:02d}_s{B - 1:02d}.mp4"
        # 8-bit sound effects from HUD changes and story beats
        import sfx8
        ev_list = []; st = scene_state(A); t0 = 0.0
        for si in R:
            S = STORY[si]
            for li, (sp, cap, ev) in enumerate(S["lines"]):
                if S.get("levelname") and li == 0: ev_list.append((t0 + 0.05, "start"))
                if "hp" in ev and ev["hp"] < st["hp"]: ev_list.append((t0 + 0.1, "hurt"))
                if "hp" in ev and ev["hp"] > st["hp"]: ev_list.append((t0 + 0.1, "heal"))
                if "gold" in ev and ev["gold"] > st["gold"]: ev_list.append((t0 + 0.35, "coin"))
                if "Level " in sp[:40] and " complete" in sp[:60]: ev_list.append((t0, "level"))
                if S.get("gameover") is not None and li == S["gameover"]: ev_list.append((t0 + 0.2, "gameover"))
                st.update(ev); t0 += durs[si][li]
        sfx8.build(ev_list, total, f"{OUT}/sfx.wav")
        open(f"{OUT}/v.txt", "w").write("".join(f"file '{OUT}/clips/s{si:02d}.mp4'\n" for si in R))
        open(f"{OUT}/a.txt", "w").write("".join(f"file '{OUT}/aud/p{si:02d}_{li}.wav.fit.wav'\n" for si in R for li in range(len(durs[si]))))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/v.txt", "-c", "copy", f"{OUT}/video.mp4"], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/a.txt", "-c:a", "pcm_s16le", f"{OUT}/voice.wav"], check=True)
        X["music"](total, f"{OUT}/music.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/voice.wav", "-i", f"{OUT}/music.wav", "-i", f"{OUT}/sfx.wav", "-filter_complex",
                        "[1:a]aresample=44100,volume=-1dB[v];[2:a]volume=0.09[m];[3:a]volume=0.32[s];[v][m][s]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.89:level=disabled[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", FINAL], check=True)
        print("final", FINAL, round(total, 1))
