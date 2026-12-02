"""Long-form video 1: "Columbus: From Discovery to Chains" (16:9, ~15 min).
Reuses the scenes of short episodes 1-5 (re-rendered through the engine), adds extension scenes, bridges, intro and outro,
and wraps every frame in a 1920x1080 game-style HUD (scene panel on the left, title, level track and captions on the right).

python3 long01.py check        -> check/*.png (one frame per line, full 1920x1080 frame)
python3 long01.py audio        -> tts + durations (audio/)
python3 long01.py render A B   -> render scenes A..B-1 into clips/
python3 long01.py final        -> final/long01_columbus_EN.mp4
"""
import os, sys, json, math, random, subprocess, textwrap, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nsload import load
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f"{HERE}/out01"; AUD = f"{OUT}/audio"; CLIPS = f"{OUT}/clips"; CHK = f"{OUT}/check"
for p in (OUT, AUD, CLIPS, CHK): os.makedirs(p, exist_ok=True)
FINAL = f"{HERE}/long01_columbus_EN.mp4"
VW, VH, FPS = 1920, 1080, 30

NS = {n: load(n) for n in range(1, 6)}
X = NS[5]                       # richest namespace: sprites of ep 1, 2, 3, 5 + all helpers
X["SP"].update({k: v for k, v in NS[4]["SP"].items() if k not in X["SP"]})   # + ep 4 crop icons and animals
FONT = X["FONT"]

# remove calls to action and fix labels that no longer match the edited lines
LABEL_FIX = {"FOLLOW FOR MORE HISTORY": None, "DIED 1506, STILL SURE": "SURE IT WAS ASIA"}
for ns in NS.values():
    orig = ns["label"]
    def lab(d, text, *a, _o=orig, **k):
        text = LABEL_FIX.get(text, text)
        if text: _o(d, text, *a, **k)
    ns["label"] = lab

# ======================================================================================
# extension scenes (executed inside namespace X so they can use every helper and sprite)
# ======================================================================================
EXT = r'''
def P_world(w, h): return lambda lon, lat: (6 + (lon + 100) / 125 * (w - 12), 6 + (64 - lat) / 104 * (h - 12))
def prog_of(lt, ldur): return max(0.0, min(1.0, lt / max(ldur, 0.01)))
def stand(c, d, key, x, name, col=GOLD, flip=False, k=None):
    im = put(c, key, x, FEET, sc=2, flip=flip, k=k); label(d, name, x + im.width // 2, 540, col); return im
def dots_on(m, pts, f, w, h, P):
    d = ImageDraw.Draw(m)
    for lon, lat in pts:
        x, y = P(lon, lat); on = (f // 10) % 2 == 0
        R(d, (x - 4, y - 4, x + 4, y + 4), RED if on else WHITE); d.rectangle((x - 4, y - 4, x + 4, y + 4), outline=K)
    return m
def maptitle(m, title):
    d = ImageDraw.Draw(m); w = m.width; tw = d.textlength(title, font=F16)
    R(d, (w / 2 - tw / 2 - 5, 8, w / 2 + tw / 2 + 4, 30), K); d.text((w / 2 - tw / 2, 11), title, font=F16, fill=GOLD)
def isle(m, P, lon, lat, r=4):
    d = ImageDraw.Draw(m); x, y = P(lon, lat); d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(118, 150, 84), outline=(52, 74, 38))
def gold_bits(d, f, x, y, n=5):
    for k in range(n):
        yy = y + int(3 * math.sin(f * 0.2 + k)); R(d, (x + k * 14, yy, x + k * 14 + 8, yy + 6), GOLD); R(d, (x + k * 14, yy, x + k * 14 + 8, yy + 1), YEL)
def bells(d, f, x, y, n=3):
    for k in range(n):
        cx = x + k * 18; sw = int(2 * math.sin(f * 0.3 + k))
        d.polygon([(cx - 6 + sw, y + 10), (cx + 6 + sw, y + 10), (cx + 4, y), (cx - 4, y)], fill=(214, 160, 60), outline=K); R(d, (cx - 1, y + 10, cx + 1, y + 13), K)
def gallows(d, x, base):
    R(d, (x, base - 170, x + 10, base), BROWN_D); R(d, (x, base - 170, x + 90, base - 160), BROWN_D); R(d, (x + 80, base - 160, x + 82, base - 120), (190, 170, 120))
def chains_icon(d, x, y, n=6):
    for k in range(n):
        d.ellipse((x + k * 12, y + (k % 2) * 3, x + k * 12 + 14, y + 10 + (k % 2) * 3), outline=STEEL_L, width=3)
def stone_ruins(d, x0, base):
    rnd = random.Random(7)
    for k in range(9):
        x = x0 + k * 34; h = rnd.randint(10, 34); R(d, (x, base - h, x + 30, base), (176, 168, 150)); R(d, (x, base - h, x + 30, base - h + 3), (206, 198, 180))
        for j in range(0, h, 8): R(d, (x, base - j, x + 30, base - j + 1), (140, 132, 116))

NS1, NS2, NS3, NS4 = None, None, None, None   # set from outside

# ------------------------------ INTRO ------------------------------
def intro_bg(li): return NS1["make_bg"](0, 0)
def intro_draw(c, d, f, t, li, lt, ldur, sdur):
    NS1["draw_scene"](0, c, d, f, t, 0, lt, ldur, sdur)
    p = prog_of(lt, ldur)
    if li == 1 and p > 0.15:
        for k, txt in enumerate(("HERO", "GOVERNOR", "PRISONER")):
            if p > 0.15 + k * 0.25: label(d, txt, 380, 300 + k * 40, WHITE, (RED if k == 2 else K))
    if li == 2: label(d, "5 LEVELS", 270, 260, K, YEL)

# ------------------------------ LEVEL 1 ------------------------------
def pitch_bg(li): return NS1["make_bg"](1, 3)
def pitch_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    m = world_map(f, labels=[("PORTUGAL", -9, 40, WHITE, K), ("SPAIN", -3, 41, WHITE, K)] if li == 0 else [("SPAIN", -3, 41, WHITE, K)],
                  title="LISBON, ~1484" if li == 0 else "CASTILE, 1486-1491")
    c.alpha_composite(m, (25, 110))
    stand(c, d, "col", 60, "COLUMBUS")
    if li == 0:
        stand(c, d, "dPT", 370, "KING JOHN II", GOLD, flip=True)
        if p > 0.55: bubble(d, "NO.", 422, 500)
    else:
        stand(c, d, "dES", 300, "EXPERTS", GOLD, flip=True); stand(c, d, "friar", 410, "", GOLD, flip=True)
        if p > 0.5: bubble(d, "TOO FAR!", 380, 500)

def santafe_bg(li): return NS1["make_bg"](2, 0)
def santafe_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    NS1["draw_scene"](2, c, d, f, t, 0, lt, ldur, sdur)
    if li == 0:
        label(d, "GRANADA, JANUARY 1492", 270, 120, K, YEL)
        if p > 0.5: label(d, "THE WAR IS OVER", 270, 160, WHITE, RED)
    else:
        label(d, "SANTA FE, APRIL 1492", 270, 120, K, YEL)
        for k, txt in enumerate(("ADMIRAL OF THE OCEAN SEA", "VICEROY", "10% OF THE RICHES")):
            if p > 0.12 + k * 0.22: label(d, txt, 270, 170 + k * 34, WHITE, K)

def cross_bg(li): return NS1["make_bg"](2, 1)
def cross_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li < 2:
        pts = [PALOS, CANARY] if li == 0 else [PALOS, CANARY, (-45, 26), BAHAMAS]
        rp = p if li == 0 else 0.25 + 0.75 * p
        m = world_map(f, route=(pts, rp), labels=[("PALOS", -6.9, 41, WHITE, K), ("CANARIES", -15.5, 31, WHITE, K)],
                      title="AUGUST 3, 1492" if li == 0 else "SEPTEMBER 6, 1492")
        c.alpha_composite(m, (25, 110))
        for k, (nm, x) in enumerate((("PINTA", 40), ("NIÑA", 200), ("SANTA MARÍA", 360))):
            put(c, "ship", x, 860 + bob(f, 3, 0.1, k), k=0.8 if nm != "SANTA MARÍA" else 1.0)
        if li == 0 and p > 0.3: label(d, "PINZÓN BROTHERS", 140, 600, K, YEL)
    else:
        put(c, "ship", 150, 760 + bob(f, 4, 0.1), sc=2)
        label(d, "TWO LOGS", 270, 200, K, YEL)
        if p > 0.25: bubble(d, "REAL LOG: 60 LEAGUES", 270, 280)
        if p > 0.55: bubble(d, "CREW LOG: 48 LEAGUES", 270, 360)

def guana_bg(li): return NS1["make_bg"](4, 0)
def guana_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    stand(c, d, "col", 40, "COLUMBUS")
    for k in range(3): put(c, f"tai{k}", 300 + k * 62, FEET, sc=2 if k == 0 else 1, flip=True)
    label(d, "TAÍNO PEOPLE", 400, 540, GOLD)
    if li == 0:
        label(d, "GUANAHANI", 270, 220, WHITE, K)
        if p > 0.45: label(d, "SAN SALVADOR", 270, 260, K, YEL)
    elif li == 1:
        if p > 0.15: label(d, "PARROTS, COTTON, SPEARS", 270, 220, WHITE, K)
        if p > 0.55: label(d, "GOLD!", 330, 300, K, YEL); gold_bits(d, f, 300, 330, 3)
    else:
        bubble(d, "WHERE IS THE GOLD?", 160, 470)

# ------------------------------ BRIDGE 1 ------------------------------
def b1_bg(li): return NS1["make_bg"](1, 0)
def b1_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    m = region_map(f, (-86, -66, 16, 27), labels=[("BAHAMAS", -76, 25.6, WHITE, K), ("CUBA", -79, 22.4, WHITE, K), ("HISPANIOLA", -71, 20.4, WHITE, K)],
                   route=([(-74.6, 23.9), (-75.7, 21.2), (-74.2, 20.25), (-72.4, 19.95)], p if li == 1 else 0.0), title="NEXT: HISPANIOLA")
    c.alpha_composite(m, (25, 110))
    stand(c, d, "col", 218, "COLUMBUS")
    if li == 0 and p > 0.4: bubble(d, "BACK TO SPAIN?", 270, 500)

# ------------------------------ LEVEL 2 ------------------------------
def trade_bg(li): return NS2["make_bg"](3, 1)
def trade_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    stand(c, d, "col", 30, "COLUMBUS"); stand(c, d, "guaca", 380, "GUACANAGARÍ", GOLD, flip=True)
    put(c, "tai1", 300, FEET, flip=True)
    if li == 0:
        if p > 0.2: bells(d, f, 170, 600); label(d, "BELLS", 190, 570, WHITE, K)
        if p > 0.5: gold_bits(d, f, 290, 640, 3); label(d, "GOLD", 310, 610, K, YEL)
    else:
        bubble(d, "A GOLD MINE IS NEAR!", 200, 450)
        if p > 0.5: label(d, "39 MEN WILL STAY", 270, 200, WHITE, RED)

def pinta_bg(li): return NS5BG(4, 0) if li == 2 else (NS5BG(4, 2) if li == 1 else NS1["make_bg"](2, 1))
def NS5BG(i, li): return make_bg(i, li)
def pinta_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        put(c, "ship", 60, 760 + bob(f, 3, 0.1), k=0.9); label(d, "NIÑA", 140, 600, GOLD)
        x = 330 + p * 160; put(c, "ship", x, 720 + bob(f, 3, 0.1, 1), k=0.75); label(d, "PINTA", x + 70, 560, GOLD)
        if p > 0.4: label(d, "PINZÓN: GOING FOR GOLD", 270, 260, WHITE, K)
    elif li == 1:
        rain(d, f) if "rain" in globals() else None
        for k, x in enumerate((80 - p * 40, 320 + p * 60)): put(c, "ship", x, 760 + bob(f, 6, 0.2, k), k=0.6)
        label(d, "STORM, FEBRUARY 1493", 270, 200, WHITE, K)
    else:
        put(c, "ship", 340, 740 + bob(f, 3, 0.1), k=0.9)
        label(d, "PALOS, MARCH 15, 1493", 270, 160, K, YEL)
        if p > 0.4: label(d, "A HERO'S WELCOME", 270, 200, WHITE, RED)

def leg_bg(li): return NS2["make_bg"](6, 0)
def leg_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    stand(c, d, "guaca", 330, "GUACANAGARÍ", GOLD, flip=True)
    R(d, (354, 690, 392, 704), WHITE)  # bandage
    if li == 0:
        stand(c, d, "col", 40, "COLUMBUS")
        if p > 0.4: bubble(d, "I WAS WOUNDED!", 380, 470)
    elif li == 1:
        stand(c, d, "dES", 130, "DR. CHANCA")
        if p > 0.45: bubble(d, "NO WOUND...", 180, 470)
    else:
        stand(c, d, "col", 40, "COLUMBUS")
        if p > 0.3: label(d, "HE NEEDS ALLIES", 270, 200, K, YEL)

# ------------------------------ BRIDGE 2 ------------------------------
def b2_bg(li): return NS1["make_bg"](1, 0)
def b2_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        c.alpha_composite(carib_map(f, labels=[("LA NAVIDAD", -72.1, 21.2, K, YEL)], title="NOVEMBER 1493"), (25, 110))
        label(d, "NOW HE CAME TO STAY", 270, 470, WHITE, RED)
        stand(c, d, "col", 218, "COLUMBUS")
    else:
        m = world_map(f, labels=[("CÁDIZ", -6.3, 40, WHITE, K)], title="REWIND: SEPTEMBER 1493")
        c.alpha_composite(m, (25, 110))
        sea(d, (58, 98, 150), (58, 98, 150), 760, (40, 80, 140), (90, 130, 190)) if False else None
        R(d, (0, 770, CW, CH), (40, 80, 140)); waves(d, f, 770, (110, 150, 200))
        for k in range(5): put(c, "ship", 10 + k * 104, 860 + bob(f, 3, 0.1, k), k=0.7)
        if p > 0.3: label(d, "17 SHIPS GET READY", 270, 600, K, YEL)

# ------------------------------ LEVEL 3 ------------------------------
LA = [(-61.37, 15.4), (-61.6, 16.2), (-62.2, 16.75), (-61.8, 17.07), (-64.8, 18.3), (-66.5, 18.25), (-70.0, 19.95), (-71.08, 19.92)]
def hop_bg(li): return NS1["make_bg"](1, 0)
def hop_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        m = world_map(f, route=([(-17.3, 28.1), (-35, 20), (-61.4, 15.4)], p), labels=[("LA GOMERA", -17, 32, WHITE, K), ("DOMINICA", -60, 12, WHITE, K)],
                      title="21 DAYS: OCT 13 - NOV 3, 1493")
    else:
        box = (-73, -59, 14, 21); m = region_map(f, box, h=380, route=(LA, p), title="ISLAND HOPPING, NOV 1493",
                                                   labels=[("DOMINICA", -61.4, 14.7, WHITE, K), ("GUADELOUPE", -60.6, 16.4, WHITE, K),
                                                           ("MONTSERRAT", -63.0, 16.0, WHITE, K), ("ANTIGUA", -61.0, 17.8, WHITE, K),
                                                           ("PUERTO RICO", -66.5, 17.3, WHITE, K)])
        P = lambda lon, lat: (6 + (lon - box[0]) / (box[1] - box[0]) * (490 - 12), 6 + (box[3] - lat) / (box[3] - box[2]) * (380 - 12))
        for lon, lat in LA[:4]: isle(m, P, lon, lat, 5)
    c.alpha_composite(m, (25, 110))
    stand(c, d, "col", 60, "COLUMBUS"); put(c, "pig0", 320, FEET); put(c, "horse", 380, FEET) if "horse" in SP else None

def fever_bg(li): return NS3["make_bg"](3, 1) if li == 0 else NS1["make_bg"](1, 0)
def fever_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        NS3["draw_scene"](3, c, d, f, t, 1, lt, ldur, sdur)
        label(d, "JANUARY 6, 1494: MASS", 270, 160, K, YEL)
    else:
        box = (-74.6, -68.2, 17.4, 20.6)
        m = region_map(f, box, h=330, route=([(-71.08, 19.92), (-70.9, 19.55), (-70.75, 19.25)], p if li == 1 else 1.0),
                       labels=[("LA ISABELA", -71.1, 20.25, WHITE, K), ("CIBAO VALLEY", -70.5, 18.85, K, YEL)],
                       dots=[(-71.08, 19.92), (-70.75, 19.25)], title="HISPANIOLA, MARCH 1494")
        c.alpha_composite(m, (25, 110))
        stand(c, d, "col", 30, "COLUMBUS"); put(c, "esp0", 160, FEET); put(c, "esp1", 210, FEET)
        if li == 1:
            label(d, "FORT SANTO TOMÁS", 360, 500, WHITE, K)
        else:
            for k in range(3): put(c, f"tai{k}", 330 + k * 60, FEET, flip=True)
            if p > 0.3: label(d, "GOLD EVERY 3 MONTHS", 400, 500, WHITE, RED)

def ruins_bg(li): return NS1["make_bg"](1, 0) if li == 0 else NS3["make_bg"](7, 2)
def ruins_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        box = (-74.6, -68.2, 17.4, 20.6)
        m = region_map(f, box, h=330, route=([(-71.08, 19.92), (-70.6, 19.3), (-70.2, 18.9), (-69.9, 18.47)], p),
                       labels=[("LA ISABELA", -71.1, 20.25, WHITE, K), ("SANTO DOMINGO", -69.6, 18.0, K, YEL)],
                       dots=[(-71.08, 19.92), (-69.9, 18.47)], title="1496: A NEW CAPITAL")
        c.alpha_composite(m, (25, 110)); stand(c, d, "dES", 218, "BARTHOLOMEW")
    else:
        stone_ruins(d, 120, 760)
        label(d, "LA ISABELA TODAY", 270, 200, K, YEL); label(d, "NATIONAL PARK", 270, 240, WHITE, K)
        if p > 0.4: label(d, "COLUMBUS'S HOUSE", 270, 700, WHITE, RED)

# ------------------------------ BRIDGE 3 ------------------------------
def b3_bg(li): return NS3["make_bg"](7, 1)
def b3_draw(c, d, f, t, li, lt, ldur, sdur):
    NS3["draw_scene"](7, c, d, f, t, 1, lt, ldur, sdur)
    if li == 1: label(d, "TWO WORLDS MEET", 270, 160, K, YEL)

# ------------------------------ LEVEL 4 ------------------------------
def choc_bg(li): return NS4["make_bg"](2, 0)
def choc_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        put(c, "c_cacao", 140, 420, sc=4); put(c, "c_chili", 300, 420, sc=4)
        label(d, "AZTEC DRINK: BITTER, COLD", 270, 470, WHITE, K)
        stand(c, d, "tai0", 218, "")
    elif li == 1:
        put(c, "c_cacao", 120, 420, sc=4); put(c, "cane", 300, 460, sc=2)
        label(d, "+ SUGAR, SERVED HOT", 270, 470, K, YEL)
        stand(c, d, "isa", 218, "SPANISH COURT")
    else:
        m = world_map(f, route=([(-38, -8), (-20, -4), (9, -2)], p), labels=[("BRAZIL", -52, -10, WHITE, K), ("AFRICA", 12, 8, WHITE, K)], title="CASSAVA GOES TO AFRICA")
        c.alpha_composite(m, (25, 110)); stand(c, d, "sailor", 218, "PORTUGUESE SHIP")

def sugar_bg(li): return NS4["make_bg"](3, 0)
def sugar_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li < 2:
        n = 3 if li == 0 else 8
        for k in range(n): put(c, "cane", 20 + (k % 8) * 64, FEET - (k // 8) * 20)
        label(d, "SUGARCANE, 1493" if li == 0 else "PLANTATIONS SPREAD", 270, 200, K, YEL)
        if li == 0: stand(c, d, "col", 330, "COLUMBUS", flip=True)
    else:
        m = world_map(f, route=([(-10, 8), (-30, 0), (-45, 5), (-60, 14)], p), labels=[("AFRICA", 12, 8, WHITE, K), ("BRAZIL", -52, -10, WHITE, K), ("CARIBBEAN", -72, 21, WHITE, K)],
                      title="THE ATLANTIC SLAVE TRADE")
        c.alpha_composite(m, (25, 110)); label(d, "MILLIONS FORCED ACROSS", 270, 560, WHITE, RED)

def herd_bg(li): return NS4["make_bg"](5, 0)
def herd_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        for k in range(5):
            x = (k * 120 + f * 3) % (CW + 120) - 100; put(c, "horse", x, FEET - (k % 2) * 30, k=0.8 + (k % 3) * 0.1)
        label(d, "WILD HERDS", 270, 200, K, YEL)
    else:
        for k in range(3):
            x = (k * 170 + f * 4) % (CW + 120) - 100; put(c, "nrider", x, FEET - (k % 2) * 20)
        label(d, "MASTER RIDERS OF THE PLAINS", 270, 200, K, YEL)

# ------------------------------ BRIDGE 4 ------------------------------
def b4_bg(li): return make_bg(0, 0)
def b4_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    stand(c, d, "col", 218, "COLUMBUS")
    if li == 0: label(d, "THE WORLD CHANGED", 270, 200, K, YEL); bubble(d, "AND ME?", 270, 470) if p > 0.5 else None
    else: label(d, "HISPANIOLA, 1500", 270, 200, WHITE, RED)

# ------------------------------ LEVEL 5 ------------------------------
def pear_bg(li): return NS1["make_bg"](1, 0)
def pear_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li < 2:
        m = region_map(f, (-68, -58, 6, 13), h=330, labels=[("PARIA", -63, 11.4, WHITE, K), ("ORINOCO", -61.5, 7.6, K, YEL)], title="FRESH WATER AT SEA, 1498")
        dd = ImageDraw.Draw(m)
        for k in range(30):
            pr = random.Random(k); x = 300 + pr.randint(-80, 120) + int(math.sin(f * 0.1 + k) * 4); y = 120 + pr.randint(0, 90)
            R(dd, (x, y, x + 6, y + 1), (150, 210, 230))
        c.alpha_composite(m, (25, 110))
        stand(c, d, "col", 60, "COLUMBUS")
        if li == 1 and p > 0.4: bubble(d, "THE GARDEN OF EDEN!", 300, 500)
    else:
        stand(c, d, "col", 60, "COLUMBUS"); bubble(d, "THE EARTH IS A PEAR", 300, 470)
        cx, cy = 360, 300
        d.ellipse((cx - 70, cy - 40, cx + 70, cy + 110), fill=(118, 150, 84), outline=K, width=3)
        d.ellipse((cx - 40, cy - 90, cx + 40, cy + 10), fill=(118, 150, 84), outline=K, width=3); R(d, (cx - 3, cy - 110, cx + 3, cy - 88), BROWN)

def rebel_bg(li): return make_bg(2, 1)
def rebel_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        stand(c, d, "set1", 40, "ROLDÁN", WHITE); put(c, "set2", 150, FEET); put(c, "esp0", 200, FEET)
        stand(c, d, "col", 360, "COLUMBUS", flip=True)
        label(d, "REVOLT!", 270, 200, WHITE, RED)
    else:
        gallows(d, 60, FEET); stand(c, d, "bob", 300, "BOBADILLA")
        if p > 0.5: label(d, "HOUSE, GOLD, PAPERS: SEIZED", 270, 200, WHITE, RED)

def keep_bg(li): return make_bg(3, 0) if li == 0 else make_bg(7, 1)
def keep_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        stand(c, d, "colc", 220, "COLUMBUS"); stand(c, d, "sailor", 60, "CAPTAIN")
        if p > 0.2: bubble(d, "SHALL I REMOVE THEM?", 230, 470)
        if p > 0.6: bubble(d, "NO.", 270, 400)
    else:
        chains_icon(d, 300, 420, 7); label(d, "HIS CHAINS", 340, 390, K, YEL)
        stand(c, d, "col", 60, "COLUMBUS")
        if p > 0.4: label(d, "BURY ME WITH THEM", 270, 200, WHITE, K)

BONES = [(-4.7, 41.6), (-6.0, 37.4), (-69.9, 18.5), (-82.4, 23.1), (-6.0, 37.4)]
def bones_bg(li): return NS1["make_bg"](1, 0)
def bones_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    seg = BONES[:3] if li == 0 else BONES
    rp = p if li == 0 else (0.5 + 0.5 * p if li == 1 else 1.0)
    m = world_map(f, route=(seg, rp), labels=[("SEVILLE", -6, 44, WHITE, K), ("SANTO DOMINGO", -66, 14, WHITE, K)] + ([("HAVANA", -84, 28, WHITE, K)] if li else []),
                  title="1506-1898: BONES ON THE MOVE" if li < 2 else "2006: DNA TEST, SEVILLE")
    c.alpha_composite(m, (25, 110))
    if li == 2:
        stand(c, d, "col", 60, "COLUMBUS"); stand(c, d, "dES", 330, "DIEGO", GOLD, flip=True)
        if p > 0.4: label(d, "MATCH!", 270, 600, K, YEL)
    else: stand(c, d, "col", 218, "COLUMBUS")

# ------------------------------ OUTRO ------------------------------
def outro_bg(li): return NS1["make_bg"](8, 1)
def outro_draw(c, d, f, t, li, lt, ldur, sdur):
    NS1["draw_scene"](8, c, d, f, t, 1, lt, ldur, sdur)
    if li == 2: label(d, "SUBSCRIBE FOR MORE HISTORY", 270, 200, WHITE, RED)
# ------------------------------ added scenes (length pass) ------------------------------
def signs_bg(li): return NS1["make_bg"](2, 1)
def signs_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    put(c, "ship", 150, 760 + bob(f, 4, 0.1), sc=2 if li == 0 else 1, k=1.0) if li == 0 else put(c, "ship", 300, 700 + bob(f, 3, 0.1))
    if li == 0:
        label(d, "OCTOBER 10, 1492", 270, 200, K, YEL)
        if p > 0.3: bubble(d, "TURN BACK!", 150, 300)
        if p > 0.6: bubble(d, "KEEP SAILING!", 380, 360)
    elif li == 1:
        x = 80 + int(math.sin(f * 0.05) * 6)
        R(d, (x, 820, x + 70, 826), BROWN); R(d, (x + 10, 818, x + 14, 820), BROWN_D); label(d, "CARVED STICK", x + 35, 780, WHITE, K)
        bx = 300 + int(math.sin(f * 0.06 + 1) * 6)
        R(d, (bx, 860, bx + 80, 864), (90, 60, 30))
        for k in range(5): R(d, (bx + 10 + k * 14, 852 - (k % 2) * 6, bx + 18 + k * 14, 860 - (k % 2) * 6), (60, 140, 60)); R(d, (bx + 14 + k * 14, 848, bx + 18 + k * 14, 852), RED)
        label(d, "BRANCH WITH BERRIES", bx + 40, 900, WHITE, K)
    else:
        gulls(d, f, n=8, y0=180, col=K); label(d, "FOLLOW THE BIRDS", 270, 140, K, YEL)
        if p > 0.4: label(d, "NEW COURSE: SOUTHWEST", 270, 470, WHITE, K)

def welcome_bg(li): return make_bg(3, 1)
def parrot(d, x, y, f):
    yy = y + int(2 * math.sin(f * 0.2)); R(d, (x, yy, x + 10, yy + 14), RED); R(d, (x + 2, yy - 6, x + 10, yy), RED); R(d, (x + 8, yy - 4, x + 12, yy - 2), YEL)
    R(d, (x, yy + 6, x + 4, yy + 18), (40, 100, 200)); R(d, (x + 6, yy - 4, x + 8, yy - 2), K)
def welcome_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    stand(c, d, "ferd", 0, "FERDINAND"); stand(c, d, "isa", 160, "ISABELLA")
    stand(c, d, "col", 400, "COLUMBUS", flip=True)
    label(d, "BARCELONA, APRIL 1493", 270, 150, K, YEL)
    if li >= 1:
        put(c, "tai0", 300, FEET, flip=True); put(c, "tai1", 340, FEET, flip=True)
        parrot(d, 270, 610, f); parrot(d, 300, 600, f + 7); gold_bits(d, f, 250, 700, 3)
    if li == 2 and p > 0.3: label(d, "SECOND VOYAGE: GO!", 270, 200, WHITE, RED)

def oath_bg(li): return NS3["make_bg"](5, 1) if li < 2 else NS1["make_bg"](1, 0)
def oath_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li < 2:
        stand(c, d, "col", 30, "COLUMBUS"); stand(c, d, "dES", 300, "NOTARY", GOLD, flip=True)
        scroll(d, 240, 600)
        for k in range(3): put(c, "sailor", 150 + k * 40, FEET)
        if li == 0: label(d, "CUBA IS THE MAINLAND", 270, 200, K, YEL)
        elif p > 0.3: label(d, "DENY IT? FINE, OR WORSE", 270, 200, WHITE, RED)
    else:
        cuba = [(-84.9, 22.6), (-80.0, 23.6), (-74.3, 20.6), (-76.5, 19.5), (-81, 21.2), (-84.9, 21.4), (-85.2, 22.2)]
        c.alpha_composite(carib_map(f, dot=False, route=(cuba, p), labels=[("CUBA", -79, 22.4, WHITE, K)], title="1508: CUBA IS AN ISLAND"), (25, 110))
        stand(c, d, "sailor", 218, "OCAMPO")

def spud_bg(li): return NS4["make_bg"](4, 0)
def spud_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        put(c, "farmerIE", 60, FEET, sc=2); put(c, "c_potato", 330, 560, sc=4)
        if p > 0.3: bubble(d, "POISON?", 120, 470)
        label(d, "NIGHTSHADE FAMILY", 380, 600, WHITE, K)
    elif li == 1:
        stand(c, d, "ferd", 40, "FREDERICK THE GREAT"); put(c, "farmerIT", 330, FEET); put(c, "farmerIE", 400, FEET)
        label(d, "PRUSSIA, 1756", 270, 200, K, YEL)
        if p > 0.4: bubble(d, "PLANT POTATOES!", 300, 470)
    else:
        stand(c, d, "dES", 40, "PARMENTIER")
        R(d, (230, 640, 500, 652), BROWN); R(d, (250, 652, 262, 738), BROWN_D); R(d, (470, 652, 482, 738), BROWN_D)
        for k in range(3): put(c, "c_potato", 250 + k * 80, 640, sc=2)
        label(d, "HACHIS PARMENTIER", 360, 200, K, YEL)

def mutiny_bg(li): return make_bg(5, 1)
def mutiny_draw(c, d, f, t, li, lt, ldur, sdur):
    p = prog_of(lt, ldur)
    if li == 0:
        stand(c, d, "set1", 260, "PORRAS BROTHERS", WHITE); put(c, "set2", 360, FEET); put(c, "esp0", 420, FEET)
        stand(c, d, "col", 20, "COLUMBUS"); label(d, "JANUARY 1504: MUTINY", 270, 200, WHITE, RED)
    elif li == 1:
        canoe(c, d, 120 + int(p * 80), 640, f); canoe(c, d, 300 + int(p * 40), 670, f, 1)
        label(d, "PUSHED BACK BY THE SEA", 270, 200, K, YEL)
    else:
        stand(c, d, "dES", 40, "BARTHOLOMEW"); put(c, "esp0", 160, FEET); put(c, "esp1", 200, FEET)
        stand(c, d, "set1", 380, "REBELS", WHITE, flip=True)
        if p > 0.4: label(d, "MAY 1504: REBELS DEFEATED", 270, 200, K, YEL)

'''
X["NS1"], X["NS2"], X["NS3"], X["NS4"] = NS[1], NS[2], NS[3], NS[4]
exec(EXT, X)
for nm in ("NS1", "NS2", "NS3", "NS4"): X[nm] = NS[int(nm[-1])]

# ======================================================================================
# story: (level, head, drawer, [(spoken, caption), ...])
#   drawer = ("orig", ep, scene_index) or ("ext", name)
# ======================================================================================
def O(ep, i, lines_override=None):
    head, lines = NS[ep]["SCENES"][i]
    return (head, ("orig", ep, i), lines_override or lines)

LEVELS = ["THE VOYAGE", "LA NAVIDAD", "THE ARMY", "THE SWAP", "IN CHAINS"]
STORY = []
def add(level, head, drawer, lines): STORY.append(dict(level=level, head=head, drawer=drawer, lines=lines))
def addo(level, ep, i, lines=None):
    h, dr, ls = O(ep, i, lines); add(level, h, dr, ls)

add(0, "COLUMBUS", ("ext", "intro"), [
    ("In fourteen ninety-two, one man sailed west to reach Asia.", "In 1492, one man sailed west to reach Asia."),
    ("He found a New World instead. It made him a hero, then a governor, and finally a prisoner.", "He found a New World instead. It made him a hero, then a governor, and finally a prisoner."),
    ("This is the full story of Christopher Columbus, in five levels.", "This is the full story of Christopher Columbus, in five levels.")])

# ---- level 1
addo(1, 1, 0); addo(1, 1, 1)
add(1, "THE PITCH", ("ext", "pitch"), [
    ("First he tried Portugal. Around fourteen eighty-four, King John the Second listened, and said no.", "First he tried Portugal. Around 1484, King John II listened, and said no."),
    ("Then Spain. A royal commission studied his plan for years. Its verdict was the same: the ocean is too big.", "Then Spain. A royal commission studied his plan for years. Its verdict was the same: the ocean is too big.")])
add(1, "SANTA FE, 1492", ("ext", "santafe"), [
    ("Then, in January fourteen ninety-two, Spain took Granada, the last Muslim kingdom in Iberia. The long war was over.", "Then, in January 1492, Spain took Granada, the last Muslim kingdom in Iberia. The long war was over."),
    ("In April, at Santa Fe, the crown signed his contract. Admiral of the Ocean Sea, viceroy of any lands he found, and a tenth of all their riches.", "In April, at Santa Fe, the crown signed his contract: Admiral of the Ocean Sea, viceroy of any lands he found, and a tenth of all their riches.")])
addo(1, 1, 2)
add(1, "THE CROSSING", ("ext", "cross"), [
    ("They left the port of Palos on August third. Two brothers, the Peenthones, captained the Pinta and the Neenya.", "They left the port of Palos on August 3. Two brothers, the Pinzóns, captained the Pinta and the Niña."),
    ("After repairs in the Canary Islands, they sailed into the unknown on September sixth.", "After repairs in the Canary Islands, they sailed into the unknown on September 6."),
    ("Columbus kept two logs. In the one he showed his crew, he wrote shorter distances, so they would not panic.", "Columbus kept two logs. In the one he showed his crew, he wrote shorter distances, so they would not panic.")])
add(1, "SIGNS OF LAND", ("ext", "signs"), [
    ("On October tenth, the crew complained that they could not go on. Columbus urged them to keep sailing.", "On October 10, the crew complained that they could not go on. Columbus urged them to keep sailing."),
    ("Next day, the sea gave them hope. The Pinta picked up a carved stick, and the Neenya found a branch with berries.", "Next day, the sea gave them hope. The Pinta picked up a carved stick, and the Niña found a branch with berries."),
    ("Days earlier, flocks of birds had flown to the southwest. Columbus had changed course to follow them.", "Days earlier, flocks of birds had flown to the southwest. Columbus had changed course to follow them.")])
addo(1, 1, 3)
addo(1, 1, 4, [NS[1]["SCENES"][4][1][0],
               ("He was sure he was in Asia. He would insist on it for the rest of his life.", "He was sure he was in Asia. He would insist on it for the rest of his life.")])
add(1, "GUANAHANI", ("ext", "guana"), [
    ("The Tyeeno called the island Gwanahanee. Columbus renamed it San Salvador, and claimed it for Castile.", "The Taíno called the island Guanahani. Columbus renamed it San Salvador, and claimed it for Castile."),
    ("They traded parrots, cotton thread and spears. But Columbus noticed something else: small pieces of gold in their noses.", "They traded parrots, cotton thread and spears. But Columbus noticed something else: small pieces of gold in their noses."),
    ("From that day on, he kept asking the same question. Where does the gold come from?", "From that day on, he kept asking the same question: where does the gold come from?")])
for i in (5, 6, 7, 8): addo(1, 1, i)

# ---- bridge 1 -> 2
add(2, "NEXT LEVEL", ("ext", "b1"), [
    ("Columbus had found his islands. Now he had to get home, and prove it.", "Columbus had found his islands. Now he had to get home, and prove it."),
    ("First, he sailed along the coast of a large island he named Hispaniola.", "First, he sailed along the coast of a large island he named Hispaniola.")])
# ---- level 2
for i in (0, 1, 2): addo(2, 2, i)
add(2, "GOLD FOR BELLS", ("ext", "trade"), [
    ("In the days after the wreck, Gwakanagaree's people came to trade. They gave gold for small brass bells.", "In the days after the wreck, Guacanagarí's people came to trade. They gave gold for small brass bells."),
    ("Columbus became convinced that a gold mine was close. That is why he decided to leave men behind.", "Columbus became convinced that a gold mine was close. That is why he decided to leave men behind.")])
for i in (3, 4): addo(2, 2, i)
add(2, "WHERE WAS THE PINTA?", ("ext", "pinta"), [
    ("Why only the Neenya? The Pinta had sailed off on its own weeks earlier. Its captain, Martin Alonso Peenthone, went looking for gold.", "Why only the Niña? The Pinta had sailed off on its own weeks earlier. Its captain, Martín Alonso Pinzón, went looking for gold."),
    ("The two ships met again in January. On the way home, a storm split them apart.", "The two ships met again in January. On the way home, a storm split them apart."),
    ("Both reached Palos on the same day, March fifteenth, fourteen ninety-three. Columbus came home a hero.", "Both reached Palos on the same day, March 15, 1493. Columbus came home a hero.")])
add(2, "THE ROYAL WELCOME", ("ext", "welcome"), [
    ("In April, the king and queen received him in Barcelona, with full honors.", "In April, the king and queen received him in Barcelona, with full honors."),
    ("He showed them parrots, gold, and several Tyeeno people he had brought back across the ocean.", "He showed them parrots, gold, and several Taíno people he had brought back across the ocean."),
    ("The monarchs confirmed his titles, and ordered a second, much larger voyage at once.", "The monarchs confirmed his titles, and ordered a second, much larger voyage at once.")])
for i in (5, 6): addo(2, 2, i)
add(2, "THE CHIEF'S LEG", ("ext", "leg"), [
    ("Gwakanagaree said he had been wounded defending the Spaniards. He showed them a bandaged leg.", "Guacanagarí said he had been wounded defending the Spaniards. He showed them a bandaged leg."),
    ("The fleet's doctor, Diego Alvarez Chanka, looked under the bandage and found no sign of a wound.", "The fleet's doctor, Diego Álvarez Chanca, looked under the bandage and found no sign of a wound."),
    ("Many Spaniards stopped trusting the chief. But Columbus chose to believe him. He needed allies on the island.", "Many Spaniards stopped trusting the chief. But Columbus chose to believe him. He needed allies on the island.")])
addo(2, 2, 7)

# ---- bridge 2 -> 3
add(3, "NEXT LEVEL", ("ext", "b2"), [
    ("La Navidad was gone. But this time, Columbus had not come back to explore. He had come to stay.", "La Navidad was gone. But this time, Columbus had not come back to explore. He had come to stay."),
    ("To see how, we go back two months, to the port of Cadiz.", "To see how, we go back two months, to the port of Cádiz.")])
# ---- level 3
for i in (0, 1): addo(3, 3, i)
add(3, "ISLAND HOPPING", ("ext", "hop"), [
    ("This time he took a more southern route. In just twenty-one days, the fleet crossed the Atlantic.", "This time he took a more southern route. In just 21 days, the fleet crossed the Atlantic."),
    ("Then it sailed north through a chain of islands. Columbus named them as he passed: Gwadaloop, Montserrat, Anteegwa, and the island we now call Puerto Rico.", "Then it sailed north through a chain of islands. Columbus named them as he passed: Guadeloupe, Montserrat, Antigua, and the island we now call Puerto Rico.")])
addo(3, 3, 2, [NS[3]["SCENES"][2][1][0],
               ("At Hispaniola, he found only the ashes of La Navidad. He needed a new base.", "At Hispaniola, he found only the ashes of La Navidad. He needed a new base.")])
addo(3, 3, 3)
add(3, "GOLD FEVER", ("ext", "fever"), [
    ("On January sixth, fourteen ninety-four, priests said Mass at La Isabela, one of the first in the Americas.", "On January 6, 1494, priests said Mass at La Isabela, one of the first in the Americas."),
    ("But most men had come for gold. In March, Columbus marched inland to the Seebao valley, and built a small fort there, Santo Tomas.", "But most men had come for gold. In March, Columbus marched inland to the Cibao valley, and built a small fort there, Santo Tomás."),
    ("Soon every Tyeeno adult in the region was forced to deliver gold to the Spaniards, every three months.", "Soon every Taíno adult in the region was forced to deliver gold to the Spaniards, every three months.")])
for i in (4, 5): addo(3, 3, i)
add(3, "THE OATH", ("ext", "oath"), [
    ("Columbus had a notary write the oath down. Every man had to swear to it.", "Columbus had a notary write the oath down. Every man had to swear to it."),
    ("Anyone who later said Cuba was an island would pay a heavy fine, and could even have his tongue cut out.", "Anyone who later said Cuba was an island would pay a heavy fine, and could even have his tongue cut out."),
    ("In fifteen oh eight, a captain named Sebastian de Okampo sailed all the way around it. Cuba was an island.", "In 1508, a captain named Sebastián de Ocampo sailed all the way around it. Cuba was an island.")])
addo(3, 3, 6)
add(3, "WHAT REMAINS", ("ext", "ruins"), [
    ("In fourteen ninety-six, Columbus's brother Bartholomew moved the colony south, to a new town: Santo Domingo.", "In 1496, Columbus's brother Bartholomew moved the colony south, to a new town: Santo Domingo."),
    ("Today the ruins of La Isabela are a national park in the Dominican Republic. Archaeologists have uncovered the stone foundations of Columbus's house.", "Today the ruins of La Isabela are a national park in the Dominican Republic. Archaeologists have uncovered the stone foundations of Columbus's house.")])
addo(3, 3, 7)

# ---- bridge 3 -> 4
add(4, "NEXT LEVEL", ("ext", "b3"), [
    ("The pigs were only the beginning. Columbus's ships had started something much bigger than any colony.", "The pigs were only the beginning. Columbus's ships had started something much bigger than any colony."),
    ("For the first time, the plants, animals and germs of two worlds began to mix.", "For the first time, the plants, animals and germs of two worlds began to mix.")])
# ---- level 4
for i in (0, 1, 2): addo(4, 4, i)
add(4, "CHOCOLATE AND CASSAVA", ("ext", "choc"), [
    ("Take cacao. The Aztecs drank it bitter and cold, often with chili.", "Take cacao. The Aztecs drank it bitter and cold, often with chili."),
    ("In Spain, people added sugar and drank it hot. By the sixteen hundreds, chocolate was a fashionable drink at the Spanish court.", "In Spain, people added sugar and drank it hot. By the 1600s, chocolate was a fashionable drink at the Spanish court."),
    ("Cassava, a root from the Americas, crossed to Africa on Portuguese ships. Today, hundreds of millions of people eat it every day.", "Cassava, a root from the Americas, crossed to Africa on Portuguese ships. Today, hundreds of millions of people eat it every day.")])
addo(4, 4, 3)
add(4, "SUGAR", ("ext", "sugar"), [
    ("Columbus brought sugarcane to Hispaniola in fourteen ninety-three. It grew better there than anywhere in Europe.", "Columbus brought sugarcane to Hispaniola in 1493. It grew better there than anywhere in Europe."),
    ("Sugar plantations spread across the Caribbean and Brazil. They needed huge numbers of workers.", "Sugar plantations spread across the Caribbean and Brazil. They needed huge numbers of workers."),
    ("As the native population collapsed, planters turned to Africa. Millions of enslaved Africans were forced across the Atlantic.", "As the native population collapsed, planters turned to Africa. Millions of enslaved Africans were forced across the Atlantic.")])
addo(4, 4, 4)
add(4, "THE POTATO'S FRIENDS", ("ext", "spud"), [
    ("At first, many Europeans distrusted the potato. It grew underground, and it belongs to the same family as deadly nightshade.", "At first, many Europeans distrusted the potato. It grew underground, and it belongs to the same family as deadly nightshade."),
    ("In seventeen fifty-six, King Frederick the Great ordered the farmers of Prussia to plant it.", "In 1756, King Frederick the Great ordered the farmers of Prussia to plant it."),
    ("In France, Antoine Parmentee-ay won people over with potato dinners for famous guests. A French potato dish still carries his name.", "In France, Antoine Parmentier won people over with potato dinners for famous guests. A French potato dish still carries his name.")])
addo(4, 4, 5)
add(4, "WILD HERDS", ("ext", "herd"), [
    ("Some Spanish horses escaped and ran wild. Over two centuries, huge herds spread north, onto the great plains.", "Some Spanish horses escaped and ran wild. Over two centuries, huge herds spread north, onto the Great Plains."),
    ("Peoples like the Comanche became master riders. The horse changed how they hunted bison, traded and fought.", "Peoples like the Comanche became master riders. The horse changed how they hunted bison, traded and fought.")])
for i in (6, 7): addo(4, 4, i)

# ---- bridge 4 -> 5
add(5, "NEXT LEVEL", ("ext", "b4"), [
    ("The exchange would change the whole world. But it brought Columbus no peace.", "The exchange would change the whole world. But it brought Columbus no peace."),
    ("By fifteen hundred, the colony he governed was in trouble, and so was he.", "By 1500, the colony he governed was in trouble, and so was he.")])
# ---- level 5
for i in (0, 1): addo(5, 5, i)
add(5, "A PEAR-SHAPED EARTH", ("ext", "pear"), [
    ("Near the mouth of the Orinoco river, Columbus found the sea full of fresh water.", "Near the mouth of the Orinoco river, Columbus found the sea full of fresh water."),
    ("Only a huge land could pour out that much water. But Columbus had another idea. He wrote that it flowed from the Garden of Eden.", "Only a huge land could pour out that much water. But Columbus had another idea. He wrote that it flowed from the Garden of Eden."),
    ("He even wrote that the Earth was not round like a ball, but shaped like a pear.", "He even wrote that the Earth was not round like a ball, but shaped like a pear.")])
addo(5, 5, 2)
add(5, "REBELS", ("ext", "rebel"), [
    ("Hispaniola was close to civil war. A Spanish official, Francisco Roldan, had led a revolt against Columbus and his brothers.", "Hispaniola was close to civil war. A Spanish official, Francisco Roldán, had led a revolt against Columbus and his brothers."),
    ("When Bobadeeya landed, he saw Spaniards hanged on gallows. He took over Columbus's house, his gold and his papers.", "When Bobadilla landed, he saw Spaniards hanged on gallows. He took over Columbus's house, his gold and his papers.")])
addo(5, 5, 3)
add(5, "KEEP THE CHAINS", ("ext", "keep"), [
    ("On the voyage home, the captain offered to remove the chains. Columbus refused. Only the king and queen who ordered them could take them off.", "On the voyage home, the captain offered to remove the chains. Columbus refused. Only the king and queen who ordered them could take them off."),
    ("His son Fernando later wrote that Columbus kept those chains in his room, and wanted to be buried with them.", "His son Fernando later wrote that Columbus kept those chains in his room, and wanted to be buried with them.")])
for i in (4, 5): addo(5, 5, i)
add(5, "MUTINY ON JAMAICA", ("ext", "mutiny"), [
    ("On Jamaica, waiting turned into rebellion. In January fifteen oh four, the Porras brothers led about half the crew in a mutiny.", "On Jamaica, waiting turned into rebellion. In January 1504, the Porras brothers led about half the crew in a mutiny."),
    ("They took canoes and tried to reach Hispaniola, but the sea pushed them back.", "They took canoes and tried to reach Hispaniola, but the sea pushed them back."),
    ("In May, Columbus's loyal men, led by his brother Bartholomew, defeated the rebels on the beach.", "In May, Columbus's loyal men, led by his brother Bartholomew, defeated the rebels on the beach.")])
for i in (6, 7): addo(5, 5, i)
add(5, "RESTLESS BONES", ("ext", "bones"), [
    ("Even after death, Columbus kept travelling. His remains went from Valladolid to Seville, then across the ocean to Santo Domingo.", "Even after death, Columbus kept travelling. His remains went from Valladolid to Seville, then across the ocean to Santo Domingo."),
    ("Later to Havana, and in eighteen ninety-eight, back to Seville. Santo Domingo still says it has the real bones.", "Later to Havana, and in 1898, back to Seville. Santo Domingo still says it has the real bones."),
    ("In two thousand six, DNA tests in Seville matched those bones to his brother Diego. The admiral had come home.", "In 2006, DNA tests in Seville matched those bones to his brother Diego. The admiral had come home.")])

add(6, "GAME OVER?", ("ext", "outro"), [
    ("Columbus wanted a shortcut to Asia. He found two continents, and never accepted it.", "Columbus wanted a shortcut to Asia. He found two continents, and never accepted it."),
    ("He began as a hero and ended in chains. But the worlds he connected would never be apart again.", "He began as a hero and ended in chains. But the worlds he connected would never be apart again."),
    ("If you enjoyed this story, subscribe for more history, told like a video game.", "If you enjoyed this story, subscribe for more history, told like a video game.")])

# ======================================================================================
# drawing
# ======================================================================================
def scene_fns(s):
    kind = s["drawer"]
    if kind[0] == "orig":
        ns = NS[kind[1]]; i = kind[2]
        return (lambda li: ns["make_bg"](i, li)), (lambda c, d, f, t, li, lt, ldur, sdur: ns["draw_scene"](i, c, d, f, t, li, lt, ldur, sdur))
    nm = kind[1]
    return X[f"{nm}_bg"], X[f"{nm}_draw"]

def F(sz): return ImageFont.truetype(FONT, sz)
BG = (24, 16, 20); PANEL = (36, 26, 34); EDGE = (240, 220, 170); GOLD = X["GOLD"]; WHITE = X["WHITE"]; RED = X["RED"]; K = X["K"]
SX, SW = 40, 608   # scene panel x, width
HX = SX + SW + 40  # hud x
HW = VW - HX - 40

def hud(s, li):
    im = Image.new("RGB", (VW, VH), BG); d = ImageDraw.Draw(im); d.fontmode = "1"
    # checkered border
    for x in range(0, VW, 16):
        for y in (0, VH - 8):
            d.rectangle((x, y, x + 7, y + 7), fill=(60, 40, 50) if (x // 16) % 2 else (40, 28, 36))
    d.rectangle((SX - 6, 14, SX + SW + 5, VH - 15), outline=EDGE, width=4)
    # header
    d.text((HX, 50), "COLUMBUS:", font=F(40), fill=GOLD); d.text((HX, 104), "FROM DISCOVERY TO CHAINS", font=F(32), fill=WHITE)
    # level track
    ty = 230; n = len(LEVELS); step = (HW - 60) // (n - 1); lv = s["level"]
    d.line((HX + 30, ty, HX + 30 + step * (n - 1), ty), fill=(110, 90, 80), width=6)
    for k, name in enumerate(LEVELS):
        x = HX + 30 + k * step; done = lv > k + 1 or lv == 6; cur = lv == k + 1
        col = GOLD if cur else ((120, 170, 90) if done else (90, 80, 80))
        d.rectangle((x - 18, ty - 18, x + 18, ty + 18), fill=col, outline=K, width=3)
        d.text((x, ty), str(k + 1), font=F(16), fill=K, anchor="mm")
        lines = name.split(" ")
        for j, w in enumerate(lines): d.text((x, ty + 40 + j * 22), w, font=F(16), fill=GOLD if cur else (170, 160, 150), anchor="mm")
    if 1 <= lv <= 5:
        ship = X["SP"]["ship"]; ship = ship.resize((ship.width // 2, ship.height // 2), Image.NEAREST)
        x = HX + 30 + (lv - 1) * step - ship.width // 2; im.paste(ship, (x, ty - 26 - ship.height), ship)
    # scene head
    head = s["head"]; hy = 400
    tag = "INTRO" if lv == 0 else ("THE END" if lv == 6 else f"LEVEL {lv}")
    d.text((HX, hy - 40), tag, font=F(24), fill=(170, 160, 150))
    for sz in (56, 48, 40, 32):
        if d.textlength(head, font=F(sz)) <= HW: break
    d.text((HX + 6, hy + 6), head, font=F(sz), fill=K); d.text((HX, hy), head, font=F(sz), fill=GOLD)
    # caption box
    cap = s["lines"][li][1]
    bx0, by0, bx1, by1 = HX, 560, VW - 40, VH - 60
    d.rectangle((bx0, by0, bx1, by1), fill=(0, 0, 0)); d.rectangle((bx0, by0, bx1, by1), outline=WHITE, width=6)
    d.rectangle((bx0 + 12, by0 + 12, bx1 - 12, by1 - 12), outline=(120, 120, 120), width=3)
    for sz, wrapn in ((32, 32), (28, 37), (24, 43)):
        ls = textwrap.wrap(cap, wrapn)
        if len(ls) * (sz + 22) <= (by1 - by0 - 60): break
    y = (by0 + by1) // 2 - (len(ls) * (sz + 22)) // 2 + (sz + 22) // 2
    for ln in ls: d.text(((bx0 + bx1) // 2, y), ln, font=F(sz), fill=WHITE, anchor="mm"); y += sz + 22
    return im

def frame(s, bgs, draw, li, f, t, lt, ldur, sdur, hudim):
    c = bgs[li].copy(); d = ImageDraw.Draw(c); d.fontmode = "1"
    draw(c, d, f, t, li, lt, ldur, sdur)
    sc = c.convert("RGB").resize((SW, VH - 40), Image.NEAREST)
    if t < 0.25: sc = Image.blend(Image.new("RGB", sc.size), sc, t / 0.25)
    im = hudim.copy(); im.paste(sc, (SX, 20)); return im

# ======================================================================================
MODE = sys.argv[1] if len(sys.argv) > 1 else "check"
DUR = f"{OUT}/durations.json"

if MODE == "check":
    which = [int(a) for a in sys.argv[2:]] or range(len(STORY))
    for si in which:
        s = STORY[si]; bgf, draw = scene_fns(s); bgs = [bgf(li) for li in range(len(s["lines"]))]
        for li in range(len(s["lines"])):
            frame(s, bgs, draw, li, 40, 2.0, 2.4, 3.0, 8.0, hud(s, li)).save(f"{CHK}/c{si:02d}_{li}.png")
    print("scenes", len(STORY), "lines", sum(len(s["lines"]) for s in STORY))

elif MODE == "audio":
    tts, wavdur = X["tts"], X["wavdur"]; durs = []
    for si, s in enumerate(STORY):
        ld = []
        for li, (spoken, cap) in enumerate(s["lines"]):
            import hashlib; raw = f"{AUD}/tts_{hashlib.md5(spoken.encode()).hexdigest()[:12]}.wav"; pad = f"{AUD}/p{si:02d}_{li}.wav"
            if not os.path.exists(raw): tts(spoken, raw)
            gap = 1.8 if li == len(s["lines"]) - 1 else 0.4
            if li == len(s["lines"]) - 1 and s["drawer"][0] == "ext" and s["head"] == "NEXT LEVEL": gap = 0.9
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", f"aresample=44100,apad=pad_dur={gap}", "-ac", "1", pad], check=True)
            dur = round(wavdur(pad) * FPS) / FPS
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pad, "-t", f"{dur:.4f}", "-af", f"apad=whole_dur={dur:.4f}", f"{pad}.fit.wav"], check=True)
            ld.append(dur)
        durs.append(ld)
    json.dump(durs, open(DUR, "w")); print("total", round(sum(map(sum, durs)), 1))

elif MODE == "render":
    durs = json.load(open(DUR)); a, b = int(sys.argv[2]), int(sys.argv[3])
    for si in range(a, min(b, len(STORY))):
        fin = f"{CLIPS}/s{si:02d}.mp4"
        if os.path.exists(fin): continue
        s = STORY[si]; bgf, draw = scene_fns(s); ld = durs[si]; sdur = sum(ld)
        bgs = [bgf(li) for li in range(len(ld))]; huds = [hud(s, li) for li in range(len(ld))]
        tmp = f"{CLIPS}/s{si:02d}.tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for f in range(int(round(sdur * FPS))):
            t = f / FPS; li, acc = 0, 0.0
            while li < len(ld) - 1 and t >= acc + ld[li]: acc += ld[li]; li += 1
            p.stdin.write(frame(s, bgs, draw, li, f, t, t - acc, ld[li], sdur, huds[li]).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.rename(tmp, fin); print("scene", si, round(sdur, 1), flush=True)

elif MODE == "final":
    durs = json.load(open(DUR)); total = sum(map(sum, durs))
    open(f"{OUT}/v.txt", "w").write("".join(f"file '{CLIPS}/s{si:02d}.mp4'\n" for si in range(len(STORY))))
    open(f"{OUT}/a.txt", "w").write("".join(f"file '{AUD}/p{si:02d}_{li}.wav.fit.wav'\n" for si in range(len(STORY)) for li in range(len(durs[si]))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/v.txt", "-c", "copy", f"{OUT}/video.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/a.txt", "-c:a", "pcm_s16le", f"{OUT}/voice.wav"], check=True)
    X["music"](total, f"{OUT}/music.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/voice.wav", "-i", f"{OUT}/music.wav",
                    "-filter_complex", "[1:a]volume=-3dB[v];[2:a]volume=0.10[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=disabled[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", FINAL], check=True)
    print("final", FINAL, round(total, 1))
