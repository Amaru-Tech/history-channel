"""Episode 15: Cortes Breaks the Rules (1518-1519), told in first person by Hernan Cortes.
First short in the new format (Jorge, Dec 2026): first-person retro-game view like the long-form episodes,
adapted to 9:16 (fpsv.py), with a Doom-style HUD, MOBA-style top-down maps, objectives and 8-bit sound effects.
Narration: piper en-us-ryan-high (the channel voice), first person.
python3 build_ep15.py check | durs | asr | (no arg: render)"""
import os, sys, math, random, json, subprocess, re
D = os.environ.get("HC_DIR", os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, D)
import numpy as np
from PIL import Image, ImageDraw
import load13, fpsv as V, sfx8
X = load13.load(); SP = X["SP"]; R = X["R"]; outline = X["outline"]; face = X["face"]
K, GOLD, HAIR, BROWN, BROWN_D = X["K"], X["GOLD"], X["HAIR"], X["BROWN"], X["BROWN_D"]
MAYA_SK, MAYA_SKD, COTTON, COTTON_D, QUETZ = X["MAYA_SK"], X["MAYA_SKD"], X["COTTON"], X["COTTON_D"], X["QUETZ"]
FPS = 30; LW, LH, HOR, VIEWB = V.LW, V.LH, V.HOR, V.VIEWB
F8 = V.font(X["FONT"], 8); F16 = V.font(X["FONT"], 16)
OUT = f"{D}/out_ep15"; os.makedirs(OUT, exist_ok=True)
FINAL = f"{D}/ep15_cortes_breaks_the_rules_EN.mp4"
CHECK = "check" in sys.argv

# ---------------- story: (spoken, caption, HUD events) ----------------
# HUD counter = SHIPS in Cortes's fleet. Sources: Prescott (night departure, meat and gold chain), Cortes's letters
# (plot to seize a ship, ships beached as "unseaworthy"), National Geographic 2018 (scuttled, not burned; 11 ships, one sent to Spain).
STORY = [
 dict(key="title", year="1519", place="VERACRUZ", obj="LEAD THE EXPEDITION", lines=[
  ("The man who broke the rules. {Hernán} {Cortés}, and the ships he sank.", "The man who broke the rules: Hernán Cortés, and the ships he sank", {"gold": 11}),
  ("My name is {Hernán} {Cortés}. I defied my own governor, to chase an empire.",
   "My name is Hernán Cortés. I defied my own governor to chase an empire.", {})]),
 dict(key="cuba", year="1518", place="SANTIAGO DE CUBA", obj="TAKE COMMAND", lines=[
  ("The governor of Cuba, Diego {Velázquez}, put me in charge of an expedition. Then he stopped trusting me.",
   "The governor of Cuba, Diego Velázquez, put me in charge of an expedition. Then he stopped trusting me.", {"obj": "TAKE COMMAND"}),
  ("So on the night of November eighteenth, fifteen eighteen, I slipped out of Santiago, before he could replace me.",
   "So on the night of November 18, 1518, I slipped out of Santiago before he could replace me.", {"obj": "SAIL BEFORE DAWN", "done": True})]),
 dict(key="meat", year="1518", place="SANTIAGO DE CUBA", obj="STOCK THE FLEET", lines=[
  ("Before leaving, I took all the meat in town. I paid the butcher with the gold chain I wore.",
   "Before leaving, I took all the meat in town. I paid the butcher with the gold chain I wore.", {"done": True})]),
 dict(key="voyage", year="FEB 1519", place="CARIBBEAN", obj="EXPLORE AND TRADE", lines=[
  ("In February fifteen nineteen, I left Cuba, with eleven ships and about five hundred soldiers.",
   "In February 1519, I left Cuba with 11 ships and about 500 soldiers.", {"gold": 11}),
  ("My orders were to explore and trade. Not to settle.", "My orders were to explore and trade. Not to settle.", {"done": True})]),
 dict(key="town", year="1519", place="VERACRUZ", obj="BREAK FREE", lines=[
  ("On the coast, messengers from the emperor, {Moctezuma}, brought me gifts of gold. A rich empire lay inland.",
   "On the coast, messengers from the emperor Moctezuma brought me gifts of gold. A rich empire lay inland.", {"obj": "FIND THE EMPIRE", "done": True}),
  ("To claim it, I had to break free of the governor. So I founded a town, and named it {Villa} {Rica} {de} {la} {Vera} {Cruz}.",
   "To claim it, I had to break free of the governor. So I founded a town and named it Villa Rica de la Vera Cruz.", {"obj": "FOUND A TOWN", "done": True}),
  ("Its new council made me captain, answering only to the king.",
   "Its new council made me captain, answering only to the king.", {"obj": "BREAK FREE", "done": True})]),
 dict(key="plot", year="JULY 1519", place="VERACRUZ", obj="STOP THE PLOT", lines=[
  ("But men loyal to the governor plotted to steal a ship, and sail back to warn him.",
   "But men loyal to the governor plotted to steal a ship and sail back to warn him.", {"hp": 70}),
  ("I caught them, and I punished them.", "I caught them, and I punished them.", {"done": True})]),
 dict(key="letter", year="JULY 1519", place="VERACRUZ", obj="WIN THE KING", lines=[
  ("One ship sailed for Spain, with gold, and letters asking the king to back me.", "One ship sailed for Spain with gold, and letters asking the king to back me.", {"gold": 10, "done": True})]),
 dict(key="beach", year="1519", place="VERACRUZ", obj="NO WAY BACK", lines=[
  ("Then I had the other ships run aground. I said they were unseaworthy.", "Then I had the other ships run aground. I said they were unseaworthy.", {"gold": 0}),
  ("Now no one could sail back to the governor. The only way out was forward.",
   "Now no one could sail back to the governor. The only way out was forward.", {"done": True})]),
 dict(key="finale", year="1519-1522", place="MEXICO", obj="TAKE THE EMPIRE", lines=[
  ("People say I burned my ships. I did not. I sank them.", "People say I burned my ships. I did not. I sank them.", {}),
  ("In August fifteen twenty-one, with thousands of native allies, I took the Aztec capital.",
   "In August 1521, with thousands of native allies, I took the Aztec capital.", {"done": True}),
  ("The king did not punish me for breaking the rules. He made me governor of New Spain.",
   "The king did not punish me for breaking the rules. He made me governor of New Spain.", {"obj": "BECOME GOVERNOR", "done": True})]),
]

# ---------------- narration: piper ryan-high, names as raw IPA with English-trained phonemes ----------------
IPA = {"Hernán": "hɛɹnˈɑːn", "Cortés": "kɔːɹtˈɛs", "Velázquez": "vɛlˈɑːskɛs", "Villa": "vˈiːlə", "Rica": "ɹˈiːkə", "de": "deɪ", "la": "lɑː", "Vera": "vˈɛɹɑː", "Cruz": "kɹˈuːz", "Moctezuma": "mˌɑktəzˈuːmə"}
LS = 0.92
NAME_PAUSE = 0.3  # Jorge (ep 15 review): always a clear pause after every proper name, so the name can be identified
def _piper(text, path):
    t = re.sub(r"\{([^}]+)\}", lambda m: f"[[ {IPA[m.group(1)]} ]]", text)
    subprocess.run(["python3", "-m", "piper", "-m", X["VOICE"], "-f", path, "--length_scale", str(LS), "--sentence_silence", "0.2"],
                   input=t.encode(), check=True, capture_output=True)
def tts(text, path):
    """Splits the line right after each name group ({A} {B}); the name stays inline with the words before it,
    then NAME_PAUSE seconds of silence follow before the rest of the sentence."""
    import wave
    segs = [x.strip() for x in re.split(r"((?:\{[^}]+\}\s*)+[,.!?:]?)", text)]
    parts = []
    for x in segs:
        if not x: continue
        if parts and not re.search(r"\}[,.!?:]?$", parts[-1]) : parts[-1] += " " + x
        else: parts.append(x)
    pcm, prm = b"", None
    for k, x in enumerate(parts):
        named = re.search(r"\}[,.!?:]?$", x) and k < len(parts) - 1
        if named and x.endswith("}"): x += ","
        _piper(x, path + f".seg{k}.wav"); w = wave.open(path + f".seg{k}.wav"); prm = w.getparams(); pcm += w.readframes(w.getnframes()); w.close()
        os.remove(path + f".seg{k}.wav")
        if named: pcm += b"\x00" * (int(prm.framerate * NAME_PAUSE) * prm.sampwidth)
    w = wave.open(path, "wb"); w.setparams(prm); w.writeframes(pcm); w.close()

# ---------------- sprites ----------------
STEEL, STEEL_D, STEEL_L = (170, 176, 186), (110, 116, 128), (220, 224, 232)
FACE = SP["cort0"].crop((12, 0, 40, 38)).resize((28, 38), Image.NEAREST)
def _img(w, h): return Image.new("RGBA", (w, h), (0, 0, 0, 0))
def butcher():
    im = SP["clerk"].copy(); d = ImageDraw.Draw(im)
    R(d, (17, 38, 35, 66), (236, 232, 222)); d.line([(17, 38), (35, 38)], fill=K); R(d, (24, 44, 28, 47), (180, 40, 40))
    return outline(im)
def meat_rack():
    im = _img(70, 60); d = ImageDraw.Draw(im); d.rectangle((2, 0, 7, 59), fill=(110, 80, 50)); d.rectangle((62, 0, 67, 59), fill=(110, 80, 50))
    d.rectangle((2, 2, 67, 6), fill=(130, 90, 50), outline=K)
    for k in range(4):
        x = 14 + k * 13; d.line([(x + 4, 6), (x + 4, 12)], fill=(60, 60, 60))
        d.ellipse((x, 12, x + 9, 34), fill=(170, 60, 50), outline=K); d.ellipse((x + 2, 26, x + 7, 33), fill=(236, 220, 200))
    return im
def barrel():
    im = _img(26, 30); d = ImageDraw.Draw(im); d.rounded_rectangle((1, 1, 24, 29), 5, fill=(140, 96, 52), outline=K)
    for y in (7, 22): d.line([(1, y), (24, y)], fill=(70, 70, 76), width=2)
    return im
def crate():
    im = _img(30, 26); d = ImageDraw.Draw(im); d.rectangle((0, 0, 29, 25), fill=(170, 124, 70), outline=K); d.line([(0, 0), (29, 25)], fill=(120, 84, 44)); d.line([(29, 0), (0, 25)], fill=(120, 84, 44))
    return im
def cross():
    im = _img(30, 70); d = ImageDraw.Draw(im); d.rectangle((12, 0, 18, 69), fill=(120, 84, 44), outline=K); d.rectangle((0, 14, 29, 20), fill=(120, 84, 44), outline=K)
    return im
def tent(col=(236, 228, 204)):
    im = _img(60, 40); d = ImageDraw.Draw(im); d.polygon([(0, 39), (30, 0), (59, 39)], fill=col, outline=K); d.polygon([(24, 39), (30, 14), (36, 39)], fill=(60, 50, 40))
    return im
def table():
    im = _img(60, 30); d = ImageDraw.Draw(im); d.rectangle((0, 6, 59, 12), fill=(130, 90, 50), outline=K); d.rectangle((4, 12, 8, 29), fill=(100, 70, 40)); d.rectangle((51, 12, 55, 29), fill=(100, 70, 40))
    d.rectangle((14, 1, 30, 6), fill=(240, 232, 200), outline=K); d.line([(40, 0), (46, 6)], fill=(240, 240, 240))
    return im
def sail_pile():
    im = _img(70, 34); d = ImageDraw.Draw(im); d.polygon([(0, 33), (8, 10), (30, 4), (50, 12), (69, 33)], fill=(236, 230, 210), outline=K)
    d.line([(26, 10), (34, 30)], fill=(180, 40, 40), width=3); d.line([(20, 20), (42, 18)], fill=(180, 40, 40), width=3)
    return im
def rope():
    im = _img(30, 20); d = ImageDraw.Draw(im)
    for k in range(4): d.ellipse((2 + k, 2 + k * 2, 27 - k, 18 - k), outline=(190, 160, 100), width=2)
    return im
def compass():
    im = _img(22, 22); d = ImageDraw.Draw(im); d.ellipse((0, 0, 21, 21), fill=(180, 140, 70), outline=K); d.ellipse((3, 3, 18, 18), fill=(240, 236, 220), outline=K)
    d.polygon([(10, 4), (12, 10), (10, 17), (9, 10)], fill=(200, 40, 40)); return im
def shackles():
    im = _img(30, 16); d = ImageDraw.Draw(im)
    for x in (2, 18): d.ellipse((x, 4, x + 10, 14), outline=(90, 90, 100), width=2)
    d.line([(12, 9), (18, 9)], fill=(90, 90, 100), width=2); return im
def envoy():  # Moctezuma's envoy (as the tribute steward of ep 14): staff and quetzal fan
    im = X["maya"](0, None).copy(); d = ImageDraw.Draw(im)
    R(d, (16, 36, 36, 63), (200, 180, 120)); R(d, (16, 58, 36, 61), (120, 60, 40)); d.line([(42, 20), (42, 78)], fill=BROWN, width=2)
    d.ellipse((38, 10, 48, 22), fill=QUETZ, outline=K)
    return outline(im)
def gold_disk():
    im = _img(30, 30); d = ImageDraw.Draw(im); d.ellipse((0, 0, 29, 29), fill=GOLD, outline=K); d.ellipse((7, 7, 22, 22), outline=(190, 140, 30), width=2)
    d.ellipse((12, 12, 17, 17), fill=(255, 240, 150)); return im
SP.update({"butch": butcher(), "envoy": envoy()})
P = dict(rack=meat_rack(), barrel=barrel(), crate=crate(), cross=cross(), tent=tent(), tent2=tent((214, 196, 150)), table=table(), sails=sail_pile(),
         rope=rope(), compass=compass(), shack=shackles(), house=V._f.prop_house(), church=V._f.prop_church(), pal=V._f.prop_palisade(),
         palm=V._f.prop_palm(), hut=V._f.prop_hut(), disk=gold_disk())

# ---------------- first-person hands (Cortes: steel gauntlets, black sleeves) ----------------
def hands(d, bob, item=None, t=0.0):
    for s, x in ((-1, 52), (1, 218)):
        y = 292 + bob
        if item in (None, "sword", "torch") and s == -1: continue
        d.polygon([(x - 24, VIEWB), (x + 24, VIEWB), (x + 16 * s + 4, y + 18), (x - 12, y + 20)], fill=(30, 30, 36))
        d.rectangle((x - 13, y + 10, x + 15, y + 18), fill=STEEL_D); d.rectangle((x - 11, y - 4, x + 13, y + 10), fill=STEEL)
        for k in range(4): d.rectangle((x - 11 + k * 6, y - 10, x - 7 + k * 6, y - 2), fill=STEEL_L if k % 2 else STEEL)
        d.line((x - 11, y + 2, x + 13, y + 2), fill=STEEL_D)
    x, y = 218, 292 + bob
    if item == "sword":
        d.line((x - 2, y - 6, x - 30, y - 120), fill=STEEL_L, width=4); d.line((x - 2, y - 6, x - 30, y - 120), fill=STEEL, width=1)
        d.line((x - 16, y - 2, x + 14, y - 14), fill=GOLD, width=3); d.ellipse((x - 2, y + 2, x + 6, y + 10), fill=GOLD, outline=K)
    if item == "torch":
        d.line((x, y - 4, x - 14, y - 60), fill=(110, 76, 40), width=5)
        for k in range(5):
            r = 9 - k * 1.5; fx = x - 15 + math.sin(t * 9 + k) * 2; fy = y - 66 - k * 5
            d.ellipse((fx - r, fy - r, fx + r, fy + r), fill=[(240, 120, 30), (250, 170, 40), (255, 220, 80), (255, 240, 160), (255, 250, 220)][k])
    if item == "chain":  # gold chain held out in the left hand
        cx, cy = 52, 270 + bob
        for k in range(12):
            a = math.radians(200 + k * 12); px, py = cx + 30 + math.cos(a) * 28, cy + 8 + math.sin(a) * -18
            d.ellipse((px - 3, py - 2, px + 3, py + 2), outline=GOLD, width=2)
    if item == "scroll":
        cx, cy = 135, 262 + bob
        d.rectangle((cx - 50, cy - 30, cx + 50, cy + 22), fill=(240, 228, 190), outline=K)
        d.rectangle((cx - 54, cy - 34, cx + 54, cy - 28), fill=(200, 170, 110), outline=K); d.rectangle((cx - 54, cy + 20, cx + 54, cy + 26), fill=(200, 170, 110), outline=K)
        for k in range(4): d.line((cx - 40, cy - 18 + k * 9, cx + (40 if k < 3 else 6), cy - 18 + k * 9), fill=(120, 100, 80))
        d.ellipse((cx + 24, cy + 4, cx + 38, cy + 18), fill=(180, 30, 30), outline=K)

# ---------------- environments ----------------
def billboard(img, key, wx, wz, camz=0.0, height=1.7, flip=False, ground=0.0, camx=0.0):
    sp = P[key] if key in P else SP[key]
    return V.billboard(img, sp, wx, wz, camx, camz, height, flip, ground)
def lab(d, box, text, fg=(0, 0, 0), bg=(240, 220, 120), dy=-12):
    if box: x, y, w, h = box; V.tag(d, text, x + w / 2, max(58, y + dy), F8, fg, bg)
def coast(img, t, camz, shore, dusk=False, night=False, sand=((222, 200, 150), (208, 186, 136))):
    """sand in front, sea from depth 'shore' on."""
    fog = (40, 50, 80) if night else ((230, 170, 120) if dusk else (150, 190, 225))
    w = V.water(img, t, camz, deep=(14, 30, 60) if night else (30, 70, 130), light=(30, 50, 90) if night else (70, 120, 180), fog=fog)
    s = V.floor(img, camz, 0, sand[0], sand[1], 0.6, fog, 16); u, v = V.uv(camz)
    edge = shore + 0.25 * np.sin(u * 1.3 + t)
    return V.mix(w, s, v < edge)
def town_floor(img, camz):
    return V.floor(img, camz, 0, (200, 180, 140), (186, 166, 126), 0.6, (180, 200, 220), 16)
def ships(img, t, camz, spots, h=2.6):
    return [billboard(img, "ship", wx, wz + 0 * t, camz, h, flip=wx > 0, ground=-0.15 + 0.05 * math.sin(t * 1.5 + wx)) for wx, wz in spots]

NGULF = [(-100, 24), (-97.5, 24), (-97.4, 26), (-97.1, 27.8), (-95, 29.2), (-93, 29.7), (-90.5, 29.1), (-89.3, 30.2), (-88, 30.4), (-88, 33), (-100, 33)]
FLA2 = [(-88, 30.4), (-86.5, 30.4), (-85.4, 29.9), (-84.3, 30.0), (-83.0, 29.1), (-82.7, 27.5), (-81.1, 25.1), (-80.4, 25.2), (-80.0, 27.0), (-80.6, 28.8), (-81.2, 30.5), (-81.2, 33), (-88, 33)]
SANTIAGO = (-75.83, 20.02); TRINIDAD_C = (-79.98, 21.8); HAVANA = (-82.36, 23.13); CAPE_SA = (-84.95, 21.86)
COZ = (-86.92, 20.45); TABASCO = (-92.65, 18.6); ULUA2 = (-96.13, 19.2); VRICA = (-96.4, 19.66)
ROUTE = [CAPE_SA, (-86.2, 21.0), COZ, (-86.6, 21.9), (-88.5, 21.9), (-90.6, 21.5), (-91.0, 19.6), TABASCO, (-94.5, 18.6), ULUA2]
def gulf_map(img, t, p, li):
    """MOBA-style top-down map of the Caribbean and the Gulf of Mexico."""
    lon0, lon1, lat0, lat1 = -99.0, -74.2, 12.0, 30.0; W, H = LW, VIEWB
    Pp = lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H)
    base = Image.new("RGBA", (W, H), (30, 74, 132, 255)); d = ImageDraw.Draw(base)
    for k in range(70):
        r = random.Random(k); x = (r.uniform(0, W) + t * 4) % W; y = r.uniform(0, H); d.line((x, y, x + 5, y), fill=(50, 96, 156))
    for poly in (NGULF, FLA2, X["AMER_D"], X["CUBA2"], X["JAM"], X["HISP2"]):
        d.polygon([Pp(*q) for q in poly], fill=(96, 136, 72), outline=(214, 200, 150))
    rn = random.Random(3)
    for _ in range(400):
        x, y = rn.uniform(0, W), rn.uniform(0, H)
        if base.getpixel((int(x), int(y)))[:3] == (96, 136, 72): d.rectangle((x, y, x + 2, y + 1), fill=(70, 110, 56))
    cx, cy = Pp(*COZ); d.ellipse((cx - 2, cy - 3, cx + 2, cy + 3), fill=(96, 136, 72), outline=(214, 200, 150))
    def city(lon, lat, name, col=(240, 220, 120), dy=12, dx=0):
        x, y = Pp(lon, lat); d.rectangle((x - 3, y - 3, x + 3, y + 3), fill=col, outline=K)
        if name:
            w = d.textlength(name, font=F8); lx = min(max(x + dx, w / 2 + V.SAFE + 2), W - V.SAFE - 2 - w / 2)
            d.text((lx, y + dy), name, font=F8, fill=col, anchor="mm", stroke_width=1, stroke_fill=K)
    pts = [Pp(*q) for q in ([SANTIAGO, TRINIDAD_C, HAVANA, CAPE_SA] if li == 0 else ROUTE)]
    if li == 0: pts = [pts[0], Pp(-77.5, 19.6), Pp(-79.2, 21.3), pts[1], Pp(-81.5, 21.4), Pp(-84.2, 21.5), pts[3]]
    a = min(1.0, p * 1.3); L = [math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1)]; want = sum(L) * a; acc = 0; head = pts[0]
    for k, l in enumerate(L):
        for s in range(0, int(l), 5):
            if acc + s > want: break
            x = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * s / l; y = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * s / l; d.point((x, y), fill=(120, 240, 120)); head = (x, y)
        acc += l
    if a >= 1: head = pts[-1]
    x, y = head  # fleet unit (upright ship icon), MOBA health bar
    d.polygon([(x - 6, y + 1), (x + 6, y + 1), (x + 4, y + 5), (x - 4, y + 5)], fill=(120, 80, 40), outline=K); d.polygon([(x, y - 8), (x, y), (x + 5, y - 1)], fill=(255, 255, 255))
    d.ellipse((x - 11, y - 11, x + 11, y + 9), outline=(80, 240, 80)); d.rectangle((x - 9, y - 17, x + 9, y - 15), fill=K); d.rectangle((x - 8, y - 16, x + 8, y - 16), fill=(80, 240, 80))
    x = min(max(x, V.SAFE + 36), W - V.SAFE - 36)
    if li == 0: d.text((x, y - 25), "11 SHIPS", font=F8, fill=(255, 255, 255), anchor="mm", stroke_width=1, stroke_fill=K)
    city(*SANTIAGO, "SANTIAGO", dx=-14); city(*HAVANA, "HAVANA", dy=-12) if li == 0 else None
    V.tag(d, "CUBA", Pp(-78.6, 21.6)[0], Pp(-78.6, 21.6)[1] - 4, F8, (255, 255, 255), (60, 90, 50))
    if li == 1:
        city(*COZ, "COZUMEL", dy=-12, dx=26); city(*TABASCO, "TABASCO", dy=-12, dx=18); city(*ULUA2, "SAN JUAN DE ULUA", dy=20, dx=30)
        V.tag(d, "YUCATAN", Pp(-89.0, 20.6)[0], Pp(-89.0, 20.6)[1], F8, (255, 255, 255), (60, 90, 50))
        V.tag(d, "GULF OF MEXICO", 135, 98, F8, (255, 255, 255), (20, 50, 100))
        if p > 0.55: V.tag(d, "NO SETTLING!", 150, 300, F8, (255, 255, 255), (170, 30, 20))
    else:
        V.tag(d, "CARIBBEAN SEA", 175, 300, F8, (255, 255, 255), (20, 50, 100))
    img.paste(base, (0, 0))

def scene(si, li, img, t, p, lt):
    """draws the world for one frame; returns (draw, bob, hand item)."""
    S = STORY[si]; key = S["key"]; d = ImageDraw.Draw(img); bob = 0.0; item = None
    if key == "title":
        camz = 0 if li == 0 else min(1.5, lt * 0.25); bob = math.sin(t * 7) * 1.2 if li == 1 and camz < 1.5 else 0
        V.sky(d); V.clouds(d, t, 4)
        img.paste(coast(img, t, camz, 5.0)); d = ImageDraw.Draw(img)
        sh = ships(img, t, camz, ((-3.5, 14), (0.2, 9), (0.6, 18), (-1.2, 12), (3.0, 11)))
        for wx, wz, k in ((-2.6, 3.2, "palm"), (2.8, 4.0, "palm"), (-1.6, 4.4, "tent"), (1.6, 3.6, "barrel"), (1.1, 3.4, "crate")):
            billboard(img, k, wx, wz, camz, {"palm": 2.6, "tent": 1.0}.get(k, 0.45))
        sol = [billboard(img, k, wx, wz, camz, 1.7, flip=wx > 0) for k, wx, wz in (("esp0", -1.6, 3.4), ("esp1", 1.9, 4.6), ("sailor", 2.6, 5.4))]
        d = ImageDraw.Draw(img)
        if li == 0:
            img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 150))); d = ImageDraw.Draw(img); d.fontmode = "1"
            V.big_title(d, [("CORTES", K, (240, 220, 120)), ("BREAKS THE RULES", K, (240, 220, 120))], F16, 66)
            V.tag(d, "1518-1519", 135, 118, F8, (255, 255, 255), (120, 20, 20))
            s = SP[f"cort{int(t * 2) % 2}"].resize((104, 168), Image.NEAREST); img.alpha_composite(s, (83, 150))
            V.tag(d, "HERNAN CORTES", 135, 322, F8)
        else:
            lab(d, sh[1], "HIS FLEET", dy=-10); lab(d, sol[0], "SOLDIER", (255, 255, 255), (0, 0, 0)); item = "sword"
    elif key == "cuba":
        if li == 0:
            V.sky(d); V.clouds(d, t, 3)
            img.paste(town_floor(img, 0)); d = ImageDraw.Draw(img)
            for wx, wz, k in ((-3.4, 8, "house"), (3.2, 9, "house"), (0.2, 12, "church"), (-1.6, 10, "house"), (2.6, 5.5, "palm"), (-3.0, 5, "palm")):
                billboard(img, k, wx, wz, 0, {"church": 3.0, "palm": 2.6}.get(k, 1.6))
            v = billboard(img, "vel", -0.3, 3.4, 0, 1.7); g = billboard(img, "offi", 1.1, 4.4, 0, 1.7, flip=True)
            d = ImageDraw.Draw(img); lab(d, v, "DIEGO VELAZQUEZ"); lab(d, g, "GUARD", (255, 255, 255), (0, 0, 0))
            V.tag(d, "GOVERNOR OF CUBA", 135, 300, F8, (255, 255, 255), (120, 20, 20))
            if p < 0.5: V.bubble(d, "YOU WILL LEAD IT", 150, 70, F8)
            else: V.bubble(d, "REPLACE HIM!", 150, 70, F8)
            item = "scroll" if p < 0.5 else None
        else:
            camz = min(1.2, lt * 0.25); bob = math.sin(t * 7) * 1.0
            V.sky(d, (6, 8, 30), (30, 34, 70)); V.stars(d)
            d.ellipse((200, 30, 222, 52), fill=(240, 236, 200))
            img.paste(coast(img, t, camz, 3.6 + 0, night=True, sand=((80, 74, 70), (70, 64, 60)))); d = ImageDraw.Draw(img)
            sh = ships(img, t, camz, ((-2.4, 9), (2.6, 11), (0.2, 14), (-4.2, 15)))
            billboard(img, "house", -4.0, 4.5, camz, 1.6); billboard(img, "house", 4.2, 5.0, camz, 1.6)
            s1 = billboard(img, "esp0", 1.4, 4.6, camz, 1.7, flip=True); billboard(img, "sailor", -1.5, 5.0, camz, 1.7)
            dk = Image.new("RGBA", img.size, (0, 0, 30, 70)); img.alpha_composite(dk); d = ImageDraw.Draw(img)
            lab(d, sh[0], "MIDNIGHT: SET SAIL", (255, 255, 255), (0, 60, 120), dy=-10)
            V.tag(d, "SANTIAGO HARBOR", 135, 300, F8, (255, 255, 255), (0, 0, 0)); item = "torch"
    elif key == "meat":
        V.sky(d, (200, 120, 90), (250, 200, 150)); V.clouds(d, t, 3, col=(250, 230, 200))
        img.paste(town_floor(img, 0)); d = ImageDraw.Draw(img)
        billboard(img, "house", -3.0, 7, 0, 1.6); billboard(img, "house", 3.2, 7.5, 0, 1.6)
        rk = billboard(img, "rack", -0.6, 4.4, 0, 1.4)
        for wx, wz in ((1.2, 3.6), (1.6, 4.2), (-2.0, 3.6)): billboard(img, "barrel", wx, wz, 0, 0.5)
        b = billboard(img, "butch", 0.5, 3.9, 0, 1.7, flip=True)
        sl = billboard(img, "sailor", -1.8, 4.6 + max(0, 1 - lt) * 0, 0, 1.7)
        d = ImageDraw.Draw(img); lab(d, b, "BUTCHER"); V.tag(d, "ALL THE MEAT", 135, 66, F8, (255, 255, 255), (150, 30, 30))
        if p > 0.5: V.tag(d, "PAID: GOLD CHAIN", 135, 300, F8, (0, 0, 0), (240, 196, 40))
        item = "chain"
    elif key == "voyage":
        gulf_map(img, t, p, li)
    elif key == "town":
        camz = min(1.0, lt * 0.2)
        V.sky(d); V.clouds(d, t, 4)
        img.paste(coast(img, t, camz, 12.0)); d = ImageDraw.Draw(img)
        ships(img, t, camz, ((-4, 16), (3.5, 17), (0.5, 20)), 2.4)
        if li == 0:
            for wx, wz, k in ((-3.4, 6, "palm"), (3.6, 6.5, "palm"), (-2.4, 8, "tent"), (2.6, 8.5, "tent2")):
                billboard(img, k, wx, wz, camz, {"tent": 1.1, "tent2": 1.1, "palm": 2.6}[k])
            ev = billboard(img, "envoy", 0.4, 3.8, camz, 1.7, flip=True)
            dk = [billboard(img, "disk", wx, 3.0, camz, 0.35, ground=max(0, 1 - p * 3) * 0.5) for wx in (-0.9, -0.4)]
            d = ImageDraw.Draw(img); lab(d, ev, "MOCTEZUMA'S MESSENGER"); lab(d, dk[0], "GOLD", dy=-14)
            V.tag(d, "AN EMPIRE INLAND", 135, 296, F8, (255, 255, 255), (120, 20, 20)); item = None
        else:
            objs = []
            for wx, wz, k in ((-2.6, 6, "tent"), (2.8, 6.5, "tent2"), (-1.0, 8.5, "tent2"), (1.5, 9, "tent"), (-3.4, 9.5, "pal"), (3.4, 10, "pal"), (0.2, 7.5, "cross"),
                              (-3.6, 4, "palm"), (3.8, 4.5, "palm")):
                objs.append(billboard(img, k, wx, wz, camz, {"tent": 1.1, "tent2": 1.1, "pal": 0.6, "cross": 2.0, "palm": 2.6}[k]))
            if li == 1:
                fr = billboard(img, "friar", -0.9, 3.6, camz, 1.7); s = billboard(img, "esp1", 1.0, 3.8, camz, 1.7, flip=True)
                d = ImageDraw.Draw(img); lab(d, objs[6], "TRUE CROSS", dy=-10); lab(d, fr, "FRIAR", (255, 255, 255), (0, 0, 0))
                V.tag(d, "VILLA RICA", 135, 280, F8, (0, 0, 0), (240, 220, 120)); V.tag(d, "DE LA VERA CRUZ", 135, 294, F8, (0, 0, 0), (240, 220, 120)); item = None
            else:
                billboard(img, "table", 0.1, 3.0, camz, 0.55)
                cs = [billboard(img, k, wx, 3.6, camz, 1.7, flip=wx > 0) for k, wx in (("bernal", -1.1), ("offi", 0.2), ("esp0", 1.2))]
                d = ImageDraw.Draw(img); V.tag(d, "TOWN COUNCIL", 135, cs[1][1] + cs[1][3] + 6, F8)
                if p > 0.45: V.bubble(d, "OUR CAPTAIN!", 135, 66, F8)
                V.tag(d, "ANSWERS ONLY TO THE KING", 135, 300, F8, (255, 255, 255), (120, 20, 20)); item = None
    elif key == "plot":
        if li == 0:
            V.sky(d, (6, 8, 30), (30, 34, 70)); V.stars(d)
            img.paste(coast(img, t, 0, 4.5, night=True, sand=((80, 74, 70), (70, 64, 60)))); d = ImageDraw.Draw(img)
            sh = ships(img, t, 0, ((-2.4, 9), (3, 12)))
            cs = [billboard(img, k, wx, wz + min(1.5, lt * 0.4), 0, 1.7, flip=True) for k, wx, wz in (("esp1", 0.9, 3.4), ("sailor", 1.8, 3.9))]
            dk = Image.new("RGBA", img.size, (0, 0, 30, 70)); img.alpha_composite(dk); d = ImageDraw.Draw(img)
            lab(d, cs[0], "PLOTTERS", (255, 255, 255), (150, 30, 30)); lab(d, sh[0], "STEAL A SHIP", (255, 255, 255), (0, 60, 120), dy=sh[0][3] + 12)
            if p > 0.5: V.bubble(d, "BACK TO CUBA!", 135, 70, F8)
            item = "torch"
        else:
            V.sky(d); V.clouds(d, t, 3)
            img.paste(coast(img, t, 0, 9.0)); d = ImageDraw.Draw(img)
            billboard(img, "tent", -2.6, 6, 0, 1.1); billboard(img, "pal", 2.8, 7, 0, 0.6); ships(img, t, 0, ((-3, 14), (3, 15)), 2.4)
            gs = [billboard(img, k, wx, 3.6, 0, 1.7, flip=wx > 0) for k, wx in (("esp1", -0.9), ("sailor", 0.3), ("esp0", 1.3))]
            billboard(img, "shack", -0.5, 3.0, 0, 0.25); billboard(img, "shack", 0.7, 3.0, 0, 0.25)
            d = ImageDraw.Draw(img); lab(d, gs[0], "CAUGHT", (255, 255, 255), (150, 30, 30)); lab(d, gs[2], "GUARD", (255, 255, 255), (0, 0, 0))
            item = "sword"
    elif key == "letter":
        camz = 0
        V.sky(d); V.clouds(d, t, 4)
        img.paste(coast(img, t, 0, 4.0)); d = ImageDraw.Draw(img)
        dep = billboard(img, "ship", 0.6 - lt * 0.05, 8 + lt * 1.6, 0, 2.6, ground=-0.15)
        ships(img, t, 0, ((-3.6, 10), (3.8, 11)), 2.4)
        billboard(img, "chest", 0, 0, 0) if False else None
        d = ImageDraw.Draw(img); lab(d, dep, "TO SPAIN", (255, 255, 255), (120, 20, 20), dy=-10)
        V.tag(d, "GOLD AND LETTERS", 135, 280, F8, (0, 0, 0), (240, 196, 40)); V.tag(d, "FOR KING CHARLES", 135, 294, F8, (0, 0, 0), (240, 196, 40)); item = None
    elif key == "beach":
        V.sky(d); V.clouds(d, t, 4)
        img.paste(coast(img, t, 0, 5.0)); d = ImageDraw.Draw(img)
        if li == 0:
            k = min(1.0, p * 1.6); wr = []
            for n, (wx, wz) in enumerate(((-3.2, 8), (0.4, 9.5), (3.4, 8.5))):
                if (n / 3) < k: wr.append(billboard(img, "wreck", wx, wz - 2.2, 0, 2.2, flip=wx > 0, ground=-0.35))
                else: wr.append(billboard(img, "ship", wx, wz, 0, 2.6, flip=wx > 0, ground=-0.15))
            pl = billboard(img, "sailor", -2.0, 3.4, 0, 1.7); d = ImageDraw.Draw(img)
            lab(d, wr[1], "RUN AGROUND", (255, 255, 255), (150, 30, 30), dy=-10); lab(d, pl, "PILOT", (255, 255, 255), (0, 0, 0))
            if p > 0.5: V.bubble(d, "UNSEAWORTHY!", 160, 70, F8)
            item = "sword"
        else:
            wr = [billboard(img, "wreck", wx, wz, 0, 2.2, flip=wx > 0, ground=-0.35) for wx, wz in ((-3.2, 5.8), (0.4, 7.3), (3.4, 6.3))]
            sp = billboard(img, "sails", -1.2, 3.2, 0, 0.5); rp = billboard(img, "rope", 0.5, 3.0, 0, 0.3); cp = billboard(img, "compass", 1.4, 2.8, 0, 0.22)
            billboard(img, "esp0", -3.0, 4.2, 0, 1.7); billboard(img, "sailor", 3.0, 4.4, 0, 1.7, flip=True)
            d = ImageDraw.Draw(img); lab(d, sp, "SAILS", dy=-12); lab(d, rp, "ROPES", dy=-26); lab(d, cp, "COMPASSES", dy=24)
            V.tag(d, "NO WAY BACK TO CUBA", 135, 66, F8, (255, 255, 255), (150, 30, 30))
            if p > 0.5: V.tag(d, "ONLY FORWARD", 135, 300, F8, (0, 0, 0), (240, 220, 120))
    elif key == "finale":
        if li == 0:
            V.sky(d); V.clouds(d, t, 3)
            img.paste(coast(img, t, 0, 5.0)); d = ImageDraw.Draw(img)
            wr = [billboard(img, "wreck", wx, wz, 0, 2.2, flip=wx > 0, ground=-0.35) for wx, wz in ((-2.6, 7), (2.6, 7.5))]
            d = ImageDraw.Draw(img)
            # MYTH / FACT board
            d.rectangle((40, 58, 230, 108), fill=(0, 0, 0)); d.rectangle((40, 58, 230, 108), outline=(240, 220, 120))
            d.text((52, 68), "MYTH: BURNED", font=F8, fill=(240, 90, 80))
            if p > 0.3: d.line((50, 72, 158, 72), fill=(240, 90, 80), width=2)
            if p > 0.55: d.text((52, 90), "FACT: SANK", font=F8, fill=(120, 230, 120))
            lab(d, wr[0], "SUNK", (255, 255, 255), (20, 50, 100), dy=-10)
            item = "sword"
        elif li == 1:
            camz = lt * 0.35; bob = math.sin(t * 7) * 1.2
            V.sky(d, (60, 40, 90), (240, 150, 90))
            for cx, h, w in ((80, 60, 90), (200, 44, 80)):
                d.polygon([(cx - w, HOR + 1), (cx - 10, HOR - h), (cx + 10, HOR - h), (cx + w, HOR + 1)], fill=(90, 70, 100))
            img.paste(V.floor(img, camz, 0, (150, 140, 90), (136, 126, 80), 0.6, (230, 160, 120), 20)); d = ImageDraw.Draw(img)
            for k in range(8): billboard(img, "palm", (-1) ** k * (2.6 + k % 3 * 0.6), 3 + k * 1.6, camz, 2.4)
            al = []
            for k, (key2, wx, wz) in enumerate((("esp0", -0.8, 4.5), ("war0", 0.7, 5.0), ("warO0", -1.4, 6.2), ("horse", -0.2, 7.0), ("war1", 1.2, 7.6), ("esp1", -0.9, 9.0))):
                al.append(billboard(img, key2, wx, wz + camz, camz, 1.2 if key2 == "horse" else 1.7, flip=wx > 0))
            d = ImageDraw.Draw(img); lab(d, al[1], "NATIVE ALLIES", (255, 255, 255), (0, 0, 0))
            V.tag(d, "TO TENOCHTITLAN", 135, 66, F8, (0, 0, 0), (240, 220, 120))
            if p > 0.5: V.tag(d, "1521: CAPITAL FALLS", 108, 240, F8, (255, 255, 255), (150, 30, 30))
            item = "sword"
        else:
            d.rectangle((0, 0, LW, VIEWB), fill=(110, 40, 30))
            img.paste(V.floor(img, 0, 0, (150, 110, 70), (128, 92, 58), 0.5, (60, 30, 20), 9)); d = ImageDraw.Draw(img)
            for wx in (-2.2, 2.2):
                for wz in (3, 6, 9): V.pillar(d, wx, wz, 0, 0, (200, 180, 140), (150, 130, 100), 0.35, 3.2)
            ch = billboard(img, "charles", 0.0, 4.2, 0, 1.7)
            d = ImageDraw.Draw(img); lab(d, ch, "KING CHARLES", dy=-12)
            V.big_title(d, [("NO WAY BACK", K, (240, 220, 120))], F16, 62)
            V.tag(d, "GOVERNOR OF NEW SPAIN", 135, 158, F8, (255, 255, 255), (120, 20, 20))
            if p > 0.45: V.tag(d, "FOLLOW FOR MORE HISTORY", 135, 182, F8, (255, 255, 255), (200, 30, 30))
            item = "scroll"
    return d, bob, item

# ---------------- frame ----------------
_CH = {}
def sub_chunk(text, p, maxc=100):
    if text not in _CH:
        sents = [x for x in re.split(r"(?<=[.!?:])\s+", text) if x]; ch = [""]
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
def draw_frame(si, li, lt, ld, t, p, st):
    img = Image.new("RGBA", (LW, LH), (0, 0, 0, 255))
    d, bob, item = scene(si, li, img, t, p, lt)
    d = ImageDraw.Draw(img); d.fontmode = "1"
    if item and STORY[si]["key"] not in ("sign",) and not (si == 0 and li == 0): hands(d, bob, item, t)
    if not (si == 0 and li == 0): V.objective(d, st["obj"], F8, st.get("done", False))
    V.caption(d, sub_chunk(STORY[si]["lines"][li][1], p), F8)
    V.hud(img, st, F8, FACE, "SHIPS")
    d = ImageDraw.Draw(img); y0 = 408; d.rectangle((160, y0 + 20, 180, y0 + 36), fill=(44, 40, 38))  # ship icon instead of coins
    d.polygon([(162, y0 + 30), (178, y0 + 30), (175, y0 + 35), (165, y0 + 35)], fill=(150, 100, 56), outline=K); d.line((170, y0 + 20, 170, y0 + 30), fill=(200, 190, 170))
    d.polygon([(171, y0 + 21), (177, y0 + 27), (171, y0 + 28)], fill=(240, 236, 220))
    return img

def scene_state(si):
    st = dict(hp=100, gold=11, obj="", done=False)
    for S in STORY[:si + 1]:
        st["obj"] = S["obj"]; st["done"] = False
        if S is STORY[si]: break
        for l in S["lines"]:
            st.update(l[2])
    st["obj"] = STORY[si]["obj"]; st["done"] = False
    return st

# ---------------- modes ----------------
if "durs" in sys.argv or "asr" in sys.argv:
    tot = 0; os.makedirs(f"{OUT}/t", exist_ok=True)
    for si, S in enumerate(STORY):
        for li, (sp, cap, ev) in enumerate(S["lines"]):
            pth = f"{OUT}/t/t{si}_{li}.wav"; tts(sp, pth); dd = X["wavdur"](pth) + 0.45; tot += dd; print(si, li, round(dd, 1), flush=True)
    print("TOTAL", round(tot + 2.5, 1)); sys.exit()

def run(si, durs, check=False):
    S = STORY[si]; st = scene_state(si); goldv = float(st["gold"]); proc = None
    if not check:
        tmp = f"{OUT}/s{si}.tmp.mp4"
        proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LW * 4}x{LH * 4}", "-r", str(FPS), "-i", "-",
                                 "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    acc = 0.0
    for li, ld in enumerate(durs):
        ev = S["lines"][li][2]; st.update(ev); st["year"], st["place"] = S["year"], S["place"]
        n = int(round(ld * FPS)); frames = [min(n - 1, int(n * 0.72))] if check else range(n)
        for fi in frames:
            lt = fi / FPS; t = acc + lt; p = lt / ld
            if check: goldv = st["gold"]
            goldv += (st["gold"] - goldv) * 0.06
            img = draw_frame(si, li, lt, ld, t, p, dict(st, gold=round(goldv), t=t))
            if t < 0.25: img = Image.blend(Image.new("RGBA", img.size, (0, 0, 0, 255)), img, t / 0.25)
            if check: img.convert("RGB").save(f"{OUT}/check{si}_{li}.png")
            else: proc.stdin.write(V.scale_out(img).tobytes())
        acc += ld
    if proc: proc.stdin.close(); assert proc.wait() == 0; os.rename(tmp, f"{OUT}/s{si}.mp4")

if CHECK:
    for si, S in enumerate(STORY): run(si, [4.0] * len(S["lines"]), True)
    sys.exit()

# audio
durs, audios = [], []
for si, S in enumerate(STORY):
    ld = []
    for li, (sp, cap, ev) in enumerate(S["lines"]):
        raw = f"{OUT}/a{si}_{li}.wav"; pad = f"{OUT}/p{si}_{li}.wav"; tts(sp, raw)
        gap = 0.6 if li == len(S["lines"]) - 1 else 0.35
        if si == len(STORY) - 1 and li == len(S["lines"]) - 1: gap = 2.4
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", f"aresample=44100,apad=pad_dur={gap}", "-ac", "1", pad], check=True)
        dur = round(X["wavdur"](pad) * FPS) / FPS
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pad, "-t", f"{dur:.4f}", "-af", f"apad=whole_dur={dur:.4f}", f"{pad}.fit.wav"], check=True)
        audios.append(f"{pad}.fit.wav"); ld.append(dur)
    durs.append(ld)
total = sum(map(sum, durs)); print("total", round(total, 1), flush=True)
for si in range(len(STORY)):
    if not os.path.exists(f"{OUT}/s{si}.mp4") or os.environ.get("REDO"): run(si, durs[si]); print("scene", si, flush=True)
# 8-bit sound effects from objectives and tribute
ev_list = []; t0 = 0.0; prev = dict(scene_state(0))
for si, S in enumerate(STORY):
    ev_list.append((t0 + 0.05, "start"))
    for li, (sp, cap, ev) in enumerate(S["lines"]):
        if ev.get("done"): ev_list.append((t0 + durs[si][li] * 0.5, "level" if si == len(STORY) - 1 and li == 0 else "heal"))
        if "gold" in ev and ev["gold"] < prev["gold"] - 1:
            for k in range(3): ev_list.append((t0 + 0.6 + k * 0.9, "boom"))
        if "hp" in ev and ev["hp"] < prev["hp"]: ev_list.append((t0 + 0.4, "hurt"))
        prev.update({k: v for k, v in ev.items() if k in ("gold", "hp")})
        t0 += durs[si][li]
sfx8.build(ev_list, total, f"{OUT}/sfx.wav")
open(f"{OUT}/v.txt", "w").write("".join(f"file '{OUT}/s{si}.mp4'\n" for si in range(len(STORY))))
open(f"{OUT}/a.txt", "w").write("".join(f"file '{a}'\n" for a in audios))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/v.txt", "-c", "copy", f"{OUT}/video.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/a.txt", "-c:a", "pcm_s16le", f"{OUT}/voice.wav"], check=True)
X["music"](total, f"{OUT}/music.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/voice.wav", "-i", f"{OUT}/music.wav", "-i", f"{OUT}/sfx.wav", "-filter_complex",
                "[1:a]aresample=44100,volume=-3dB[v];[2:a]volume=0.11[m];[3:a]volume=0.25[s];[v][m][s]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.89:level=disabled,pan=stereo|c0=c0|c1=c0[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", FINAL], check=True)
print("final", FINAL, round(total, 1))
