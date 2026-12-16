"""Episode 17: The Allies Who Won the War (1519-1521), told in first person by Xicotencatl the Younger,
war leader of Tlaxcala. First-person retro-game format (Jorge, Dec 2026, episode 14): 9:16 view (fpsv.py on fps.py),
Doom-style HUD, MOBA-style maps, objectives and 8-bit sound effects. Narration: piper en-us-ryan-high (the channel voice).
HUD counter = ENEMIES of Tlaxcala (the Aztecs, then the Spanish too, then the Aztecs alone, then none when Tenochtitlan falls).
python3 build_ep17.py check | durs | asr | (no arg: render)"""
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
OUT = f"{D}/out_ep17"; os.makedirs(OUT, exist_ok=True)
FINAL = f"{D}/ep17_the_allies_who_won_the_war_EN.mp4"
CHECK = "check" in sys.argv

# ---------------- story: (spoken, caption, HUD events) ----------------
# Sources: Wikipedia "Xicotencatl II" (war leader of Tlaxcala, son of Xicotencatl the Elder of Tizatlan, led the force that
# attacked Cortes and his Totonac allies in 1519, opposed the alliance, nearly destroyed the Spanish force, forced to accept peace,
# hanged on Cortes's orders in 1521 during the siege of Tenochtitlan, accused of deserting); HistoryNet "The warriors who nearly
# destroyed Cortes" (battle of Sept 2 1519, about 400 Spaniards, the elder Xicotencatl advised peace, Cortes entered Tlaxcala
# Sept 23 1519); Wikipedia "Tlaxcala (Nahua state)" (never conquered by the Aztecs, trade embargo); TheCollector "Traitors or
# survivors?" (Aztec blockade banned goods including salt; coat of arms 1535, tax exemptions); Wikipedia "Cholula massacre"
# (Oct 18 1519, Tlaxcalans enemies of Cholula and joined the killing, Cortes wrote 3,000 killed in three hours);
# World History Encyclopedia "The Fall of Tenochtitlan" (818 Spanish soldiers, at least 100,000 Tlaxcalans, fall Aug 13 1521).
STORY = [
 dict(key="title", year="1519", place="TLAXCALA", obj="SURVIVE", lines=[
  ("The allies who won the war. The people of {Tlaxcala}, and their general, {Xicoténcatl}.",
   "The allies who won the war: the people of Tlaxcala and their general, Xicoténcatl.", {"gold": 1}),
  ("My name is {Xicoténcatl}. I fought the Spanish, and then I marched beside them.",
   "My name is Xicoténcatl. I fought the Spanish, and then I marched beside them.", {})]),
 dict(key="salt", year="1450-1519", place="TLAXCALA", obj="STAY FREE", lines=[
  ("My people were surrounded by the Aztec empire. But it never conquered us.",
   "My people were surrounded by the Aztec empire. But it never conquered us.", {"done": True}),
  ("So the Aztec empire blocked our trade. Even salt could not reach us.",
   "So the Aztec empire blocked our trade. Even salt could not reach us.", {"hp": 80})]),
 dict(key="battle", year="SEP 1519", place="TLAXCALA", obj="STOP THE INVADERS", lines=[
  ("In September fifteen nineteen, a few hundred Spaniards marched into our land, with {Totonac} allies.",
   "In September 1519, a few hundred Spaniards marched into our land, with Totonac allies.", {"gold": 2}),
  ("I led our army against them. Again and again we attacked, and nearly broke them.",
   "I led our army against them. Again and again we attacked, and nearly broke them.", {"hp": 60})]),
 dict(key="peace", year="SEP 23 1519", place="TLAXCALA", obj="MAKE PEACE", lines=[
  ("But our lords, and my own father, chose peace. In late September, the Spanish entered our city.",
   "But our lords, and my own father, chose peace. In late September, the Spanish entered our city.", {"gold": 1, "done": True}),
  ("The Aztecs were our old enemy. Now we had allies, with horses and steel.",
   "The Aztecs were our old enemy. Now we had allies, with horses and steel.", {"hp": 80})]),
 dict(key="cholula", year="OCT 1519", place="CHOLULA", obj="MARCH WITH THE SPANISH", lines=[
  ("In October, we marched with them, to the city of {Cholula}. It was our enemy.",
   "In October, we marched with them to the city of Cholula. It was our enemy.", {}),
  ("The Spanish, and our warriors, attacked. Their leader, {Cortés}, wrote that three thousand died, in three hours.",
   "The Spanish and our warriors attacked. Their leader, Cortés, wrote that 3,000 died in three hours.", {"hp": 60, "done": True})]),
 dict(key="siege", year="1521", place="TENOCHTITLAN", obj="TAKE THE AZTEC CAPITAL", lines=[
  ("In fifteen twenty-one, the Spanish besieged the Aztec capital, {Tenochtitlan}.",
   "In 1521, the Spanish besieged the Aztec capital, Tenochtitlan.", {}),
  ("Fewer than a thousand Spaniards. Beside them, tens of thousands of our warriors.",
   "Fewer than a thousand Spaniards. Beside them, tens of thousands of our warriors.", {})]),
 dict(key="finale", year="1521", place="TENOCHTITLAN", obj="TAKE THE AZTEC CAPITAL", lines=[
  ("I never trusted the Spanish. During the siege, {Cortés} had me hanged, for desertion.",
   "I never trusted the Spanish. During the siege, Cortés had me hanged for desertion.", {"hp": 0, "obj": "REST"}),
  ("In August, the Aztec capital fell. Later, Spain rewarded {Tlaxcala} with privileges, and a coat of arms.",
   "In August, the Aztec capital fell. Later, Spain rewarded Tlaxcala with privileges and a coat of arms.", {"gold": 0, "obj": "TAKE THE AZTEC CAPITAL", "done": True}),
  ("Some call us traitors. Others, survivors. But without {Tlaxcala}, the Spanish could not have won.",
   "Some call us traitors. Others, survivors. But without Tlaxcala, the Spanish could not have won.", {"obj": "WIN THE WAR", "done": True})]),
]

# ---------------- narration: piper ryan-high, names as raw IPA with English-trained phonemes ----------------
IPA = {"Tlaxcala": "tlɑːskˈɑːlə", "Xicoténcatl": "ʃiːkoʊtˈɛŋkɑːtl", "Cholula": "tʃoʊlˈuːlə", "Totonac": "toʊtoʊnˈɑːk", "Cortés": "kɔːɹtˈɛs",
       "Tenochtitlan": "tɛnˌoʊtʃtiːtlˈɑːn"}
LS = 0.92
VOICE = X["VOICE"]  # piper en-us-ryan-high, the channel voice
NAME_PAUSE = 0.3  # Jorge (ep 15 review): always a clear pause after every proper name, so the name can be identified
def _piper(text, path):
    t = re.sub(r"\{([^}]+)\}", lambda m: f"[[ {IPA[m.group(1)]} ]]", text)
    subprocess.run(["python3", "-m", "piper", "-m", VOICE, "-f", path, "--length_scale", str(LS), "--sentence_silence", "0.2"],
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
RED = (190, 40, 40); YEL = (240, 196, 40); BLUE = (40, 90, 170); OBS = (40, 40, 52); WOOD = (130, 90, 50)
def tlax(step=0, general=False):
    """Tlaxcalan warrior: quilted cotton armor, red-and-white twisted headband, macuahuitl (obsidian-edged club), round shield.
    The general adds a feathered back device and gold ornaments."""
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im)
    if general:  # back device: pole with a white-and-red feather crest, drawn first so it sits behind the body
        d.line([(30, 4), (30, 36)], fill=BROWN_D, width=2)
        for k in range(5): d.ellipse((22 + k * 4 - (k == 2) * 0, -1 + abs(k - 2) * 3, 30 + k * 4, 9 + abs(k - 2) * 3), fill=[(240, 240, 236), RED][k % 2])
    xs = [(20, 23), (29, 32)] if step == 0 else [(17, 20), (32, 35)]
    for x0, x1 in xs: R(d, (x0, 64, x1, 78), MAYA_SK); R(d, (x0 - 1, 78, x1 + 1, 81), BROWN_D)
    R(d, (16, 36, 36, 63), COTTON); R(d, (31, 36, 36, 63), COTTON_D)
    for y in range(40, 62, 5): d.line([(16, y), (36, y)], fill=COTTON_D)
    for x in range(20, 36, 5): d.line([(x, 36), (x, 63)], fill=COTTON_D)
    for x in range(16, 36, 4): R(d, (x, 58, x + 1, 61), RED); R(d, (x + 2, 58, x + 3, 61), (240, 240, 236))  # red-white sash
    R(d, (11, 37, 16, 54), MAYA_SK); R(d, (36, 37, 41, 54), MAYA_SKD)
    face(d, MAYA_SK, MAYA_SKD); R(d, (17, 13, 35, 19), HAIR); R(d, (16, 19, 19, 34), HAIR); R(d, (33, 19, 36, 34), HAIR)
    for x in range(16, 36, 4): R(d, (x, 12, x + 1, 15), RED); R(d, (x + 2, 12, x + 3, 15), (240, 240, 236))  # twisted headband
    if general:
        R(d, (14, 22, 17, 27), GOLD); R(d, (35, 22, 38, 27), GOLD); R(d, (24, 31, 28, 33), GOLD)
        d.polygon([(14, 36), (38, 36), (34, 44), (18, 44)], fill=RED)
    # macuahuitl in the right hand
    R(d, (41, 18, 45, 56), WOOD); d.rectangle((41, 18, 45, 56), outline=K)
    for y in range(20, 52, 5): R(d, (38, y, 40, y + 2), OBS); R(d, (46, y, 48, y + 2), OBS)
    # round shield in the left hand
    d.ellipse((2, 38, 20, 56), fill=(240, 240, 236), outline=K); d.ellipse((6, 42, 16, 52), fill=RED); d.line([(2, 47), (20, 47)], fill=YEL)
    return outline(im)
def elder():  # Xicotencatl the Elder: old lord in a white mantle, white hair, staff
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im); GR = (226, 224, 218)
    for x0, x1 in [(20, 23), (29, 32)]: R(d, (x0, 72, x1, 81), MAYA_SK)
    d.polygon([(14, 36), (38, 36), (40, 74), (12, 74)], fill=(244, 240, 228)); d.polygon([(30, 36), (38, 36), (40, 74), (33, 74)], fill=(214, 208, 192))
    for x in range(14, 40, 4): R(d, (x, 68, x + 1, 72), RED)
    R(d, (11, 37, 16, 54), MAYA_SK); R(d, (36, 37, 41, 54), MAYA_SKD)
    face(d, MAYA_SK, MAYA_SKD); R(d, (17, 13, 35, 18), GR); R(d, (16, 18, 19, 30), GR); R(d, (33, 18, 36, 30), GR)
    for x in range(16, 36, 4): R(d, (x, 12, x + 1, 14), RED); R(d, (x + 2, 12, x + 3, 14), (240, 240, 236))
    d.line([(44, 20), (44, 80)], fill=BROWN, width=2)
    return outline(im)
def lord(col=(244, 240, 228)):  # Tlaxcalan lord: mantle in a color, feathers
    im = X["maya"](0, None, True).copy(); d = ImageDraw.Draw(im)
    d.polygon([(12, 36), (40, 36), (42, 72), (10, 72)], fill=col); d.line([(12, 36), (40, 36)], fill=K)
    for x in range(12, 42, 4): R(d, (x, 66, x + 1, 70), RED)
    return outline(im)
SP.update({"xi0": tlax(0, True), "xi1": tlax(1, True), "tl0": tlax(0), "tl1": tlax(1), "elder": elder(),
           "lordA": lord(), "lordB": lord((200, 70, 60)), "lordC": lord((60, 120, 170))})
FACE = SP["xi0"].crop((12, 0, 40, 38)).resize((28, 38), Image.NEAREST)

def _img(w, h): return Image.new("RGBA", (w, h), (0, 0, 0, 0))
STONE, STONE_D, STONE_L = (214, 204, 176), (170, 160, 134), (236, 228, 204)
def templo_mayor():  # twin-shrine pyramid (episode 14)
    im = _img(200, 170); d = ImageDraw.Draw(im); base = 169; sh = 18
    for k in range(5):
        hw = 98 - k * 13; y1 = base - k * sh; y0 = y1 - sh
        d.rectangle((100 - hw, y0, 100 + hw, y1), fill=STONE, outline=K); d.rectangle((100 + hw - 8, y0 + 1, 100 + hw - 1, y1 - 1), fill=STONE_D)
    top = base - 5 * sh
    for cx in (82, 118):
        d.polygon([(cx - 9, base), (cx + 9, base), (cx + 6, top), (cx - 6, top)], fill=STONE_D)
        for y in range(top + 3, base, 5): d.line([(cx - 8, y), (cx + 8, y)], fill=STONE_L)
    for cx, col in ((70, (180, 40, 36)), (130, (40, 90, 170))):
        d.rectangle((cx - 18, top - 34, cx + 18, top), fill=(230, 222, 200), outline=K); d.rectangle((cx - 6, top - 20, cx + 6, top), fill=K)
        d.rectangle((cx - 21, top - 46, cx + 21, top - 33), fill=col, outline=K)
        for x in range(cx - 18, cx + 18, 8): d.rectangle((x, top - 52, x + 4, top - 46), fill=col)
    return im
def great_pyramid():  # Cholula: a very wide, low stepped pyramid with a temple on top
    im = _img(260, 110); d = ImageDraw.Draw(im); base = 109
    for k in range(4):
        hw = 128 - k * 26; y1 = base - k * 18; y0 = y1 - 18
        d.rectangle((130 - hw, y0, 130 + hw, y1), fill=(196, 170, 130), outline=K); d.rectangle((130 + hw - 10, y0 + 1, 130 + hw - 1, y1 - 1), fill=(160, 136, 100))
    d.polygon([(118, base), (142, base), (136, base - 72), (124, base - 72)], fill=(160, 136, 100))
    d.rectangle((112, base - 100, 148, base - 72), fill=(230, 222, 200), outline=K); d.rectangle((124, base - 88, 136, base - 72), fill=K)
    d.rectangle((108, base - 108, 152, base - 99), fill=(40, 120, 160), outline=K)
    return im
def small_temple(col=(180, 40, 36)):
    im = _img(90, 80); d = ImageDraw.Draw(im)
    for k in range(3): hw = 44 - k * 10; d.rectangle((45 - hw, 79 - (k + 1) * 14, 45 + hw, 79 - k * 14), fill=STONE, outline=K)
    d.rectangle((33, 14, 57, 37), fill=(230, 222, 200), outline=K); d.rectangle((41, 24, 49, 37), fill=K); d.rectangle((30, 6, 60, 15), fill=col, outline=K)
    return im
def house(k=0):
    im = _img(60, 36); d = ImageDraw.Draw(im); col = [(236, 230, 214), (226, 210, 180), (240, 236, 226)][k % 3]
    d.rectangle((0, 8, 59, 35), fill=col, outline=K); d.rectangle((0, 4, 59, 9), fill=(190, 170, 130), outline=K); d.rectangle((24, 18, 34, 35), fill=K)
    d.rectangle((44, 16, 52, 23), fill=(60, 60, 70))
    return im
def stall(full=True):  # market stall: mat with goods; the salt basket stays empty
    im = _img(70, 40); d = ImageDraw.Draw(im)
    d.rectangle((2, 2, 4, 39), fill=BROWN_D); d.rectangle((65, 2, 67, 39), fill=BROWN_D); d.polygon([(0, 4), (70, 4), (64, 12), (6, 12)], fill=(200, 170, 90), outline=K)
    d.rectangle((0, 26, 69, 39), fill=(200, 170, 110), outline=K)
    d.ellipse((6, 18, 22, 30), fill=(240, 200, 60), outline=K); d.ellipse((24, 18, 40, 30), fill=(200, 60, 40), outline=K)
    d.ellipse((44, 16, 64, 32), fill=(150, 110, 60), outline=K); d.ellipse((48, 18, 60, 24), fill=(60, 40, 20))  # empty basket
    return im
def coat_of_arms():  # Tlaxcala's arms (1535): golden castle on red, green-and-gold border
    im = _img(80, 96); d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (79, 0), (79, 60), (40, 95), (0, 60)], fill=(60, 140, 70), outline=K)
    d.polygon([(8, 8), (71, 8), (71, 57), (40, 85), (8, 57)], fill=(190, 30, 30), outline=K)
    d.rectangle((24, 34, 56, 64), fill=(240, 200, 60), outline=K)
    for x in (24, 34, 44, 52): d.rectangle((x, 28, x + 4, 34), fill=(240, 200, 60), outline=K)
    d.rectangle((36, 50, 44, 64), fill=K); d.rectangle((30, 16, 50, 28), fill=(240, 200, 60), outline=K); d.rectangle((38, 20, 42, 28), fill=K)
    for k in range(6): d.ellipse((4 + k * 12, 2, 10 + k * 12, 7), fill=(240, 200, 60))
    return im
P = dict(tm=templo_mayor(), gp=great_pyramid(), tr=small_temple(), tb=small_temple(BLUE), h0=house(0), h1=house(1), h2=house(2),
         stall=stall(), arms=coat_of_arms(), gal=V._f.prop_gallows(), tree=V._f.prop_tree(), hut=V._f.prop_hut())

# ---------------- first-person hands (Xicotencatl: brown hands, quilted cotton sleeves, macuahuitl and round shield) ----------------
def hands(d, bob, item=None, t=0.0):
    swing = math.sin(t * 9) * 6 if item == "fight" else 0
    for s, x in ((-1, 52), (1, 218)):
        y = 292 + bob + (swing if s == 1 else 0)
        d.polygon([(x - 24, VIEWB), (x + 24, VIEWB), (x + 16 * s + 4, y + 18), (x - 12, y + 20)], fill=COTTON)
        for k in range(3): d.line([(x - 20 + k * 14, VIEWB), (x - 8 + k * 10, y + 20)], fill=COTTON_D)
        d.rectangle((x - 11, y - 4, x + 13, y + 12), fill=MAYA_SK)
        for k in range(4): d.rectangle((x - 11 + k * 6, y - 10, x - 7 + k * 6, y - 2), fill=MAYA_SK)
        d.line((x - 11, y + 12, x + 13, y + 12), fill=MAYA_SKD)
    # macuahuitl rising from the right hand
    x, y = 218, 292 + bob + swing
    d.polygon([(x - 2, y - 4), (x + 8, y - 4), (x + 20, y - 92), (x + 10, y - 92)], fill=WOOD, outline=K)
    for k in range(7):
        yy = y - 14 - k * 11; xx = x - 1 + (y - yy) * 12 / 88
        d.polygon([(xx - 5, yy), (xx - 1, yy - 4), (xx - 1, yy + 4)], fill=OBS); d.polygon([(xx + 13, yy), (xx + 9, yy - 4), (xx + 9, yy + 4)], fill=OBS)
    # round shield on the left arm
    x, y = 46, 270 + bob
    d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=(240, 240, 236), outline=K); d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=RED, outline=K)
    d.line((x - 34, y, x + 34, y), fill=YEL, width=2)
    for k in range(5): d.line((x - 28 + k * 14, y + 30, x - 30 + k * 14, y + 44), fill=(60, 130, 70), width=3)  # feather fringe

# ---------------- environments ----------------
LATE = []
def late(*a): LATE.append(a)  # tags drawn after the hands, so the shield and club never cover them
def billboard(img, key, wx, wz, camz=0.0, height=1.7, flip=False, ground=0.0, camx=0.0):
    sp = P[key] if key in P else SP[key]
    return V.billboard(img, sp, wx, wz, camx, camz, height, flip, ground)
def lab(d, box, text, fg=(0, 0, 0), bg=(240, 220, 120), dy=-12):
    if box: x, y, w, h = box; V.tag(d, text, x + w / 2, max(58, y + dy), F8, fg, bg)
def under(d, box, text, fg=(255, 255, 255), bg=(0, 0, 0)):
    if box: x, y, w, h = box; V.tag(d, text, x + w / 2, min(VIEWB - 14, y + h + 4), F8, fg, bg)
def volcanoes(d, col=(110, 120, 150)):
    for cx, h, w in ((70, 46, 70), (190, 36, 80)):
        d.polygon([(cx - w, HOR + 1), (cx - 10, HOR - h), (cx + 10, HOR - h), (cx + w, HOR + 1)], fill=col)
        d.polygon([(cx - 18, HOR - h + 10), (cx - 10, HOR - h), (cx + 10, HOR - h), (cx + 18, HOR - h + 10)], fill=(240, 240, 246))
def field(img, camz=0.0, c=((140, 150, 80), (126, 136, 70)), fog=(190, 200, 210)):
    img.paste(V.floor(img, camz, 0, c[0], c[1], 0.6, fog, 20))
def arrows(d, t, n=10, seed=4):
    r = random.Random(seed)
    for k in range(n):
        ph = (t * 0.9 + r.random()) % 1.0; x0 = r.uniform(40, 230); y0 = 60 + ph * 120; x = x0 + (r.random() - 0.5) * 30 * ph
        d.line((x, y0, x + 6, y0 + 10), fill=(60, 40, 30), width=1); d.point((x + 6, y0 + 10), fill=(220, 220, 220))
def fire(img, t, spots):
    for wx, wz, h in spots: billboard(img, "smk", wx, wz, 0, h)

# central Mexico (lon, lat) for the MOBA maps
LON0, LON1, LAT0, LAT1 = -99.6, -97.4, 18.4, 20.4
GULF = [(-97.6, 21.2), (-97.2, 20.7), (-96.7, 20.0), (-96.35, 19.5), (-96.1, 19.2), (-95.9, 18.95), (-95.9, 21.2)]
LAKE = [(-99.2, 19.62), (-99.0, 19.68), (-98.92, 19.55), (-98.95, 19.35), (-99.05, 19.25), (-99.15, 19.28), (-99.22, 19.42)]
TENO = (-99.13, 19.43); TLAX = (-98.24, 19.32); CHOL = (-98.30, 19.06); TEXC = (-98.88, 19.51); CEMP = (-96.4, 19.43)
def base_map(t, tint=True):
    W, H = LW, VIEWB
    Pp = lambda lon, lat: ((lon - LON0) / (LON1 - LON0) * W, (LAT1 - lat) / (LAT1 - LAT0) * H)
    base = Image.new("RGBA", (W, H), (110, 140, 76, 255)); d = ImageDraw.Draw(base)
    rn = random.Random(3)
    for _ in range(500):
        x, y = rn.uniform(0, W), rn.uniform(0, H); d.rectangle((x, y, x + 2, y + 1), fill=(92, 122, 64))
    d.polygon([Pp(*q) for q in GULF], fill=(30, 74, 132), outline=(214, 200, 150))
    for k in range(30):
        r = random.Random(k); x = W - r.uniform(0, 34) + math.sin(t + k) * 2; y = r.uniform(0, H * 0.45); d.line((x, y, x + 4, y), fill=(50, 96, 156))
    d.polygon([Pp(*q) for q in LAKE], fill=(50, 110, 170), outline=(214, 200, 150))
    for lon, lat in ((-98.62, 19.02), (-98.64, 19.18)):  # Popocatepetl and Iztaccihuatl
        x, y = Pp(lon, lat); d.polygon([(x - 9, y + 6), (x, y - 8), (x + 9, y + 6)], fill=(120, 110, 100), outline=K); d.polygon([(x - 3, y - 3), (x, y - 8), (x + 3, y - 3)], fill=(240, 240, 246))
    return base, d, Pp
def city(d, Pp, ll, name, dy=12, dx=0, col=(240, 220, 120)):
    x, y = Pp(*ll); d.rectangle((x - 3, y - 3, x + 3, y + 3), fill=col, outline=K)
    w = d.textlength(name, font=F8); lx = min(max(x + dx, w / 2 + V.SAFE + 2), LW - V.SAFE - 2 - w / 2)
    d.text((lx, y + dy), name, font=F8, fill=col, anchor="mm", stroke_width=1, stroke_fill=K)
def unit(d, x, y, col=(240, 90, 80)):
    d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=col, outline=K); d.ellipse((x - 10, y - 10, x + 10, y + 10), outline=col)
    d.rectangle((x - 9, y - 17, x + 9, y - 15), fill=K); d.rectangle((x - 8, y - 16, x - 8 + 13, y - 16), fill=(80, 240, 80))
def walk(d, pts, p, col=(240, 90, 80)):
    L = [math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1)]; want = sum(L) * min(1.0, p * 1.4); acc = 0; head = pts[0]
    for k, l in enumerate(L):
        for s in range(0, int(l), 4):
            if acc + s > want: break
            x = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * s / l; y = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * s / l; d.point((x, y), fill=col); d.point((x + 1, y), fill=col); head = (x, y)
        acc += l
    return pts[-1] if want >= sum(L) else head
def blockade_map(img, t, p):
    """MOBA map: Tlaxcala, a free island inside the Aztec empire, with the trade routes cut."""
    base, d, Pp = base_map(t)
    ov = Image.new("RGBA", base.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, LW, VIEWB), fill=(230, 40, 40, 90))
    tx, ty = Pp(*TLAX); r = 34; od.ellipse((tx - r, ty - r, tx + r, ty + r), fill=(0, 0, 0, 0))
    base.alpha_composite(Image.fromarray(np.where(np.asarray(ov)[..., 3:4] > 0, np.asarray(ov), 0).astype(np.uint8)))
    d = ImageDraw.Draw(base)
    pulse = 1 + 0.15 * math.sin(t * 5)
    d.ellipse((tx - r * pulse, ty - r * pulse, tx + r * pulse, ty + r * pulse), outline=(80, 240, 80), width=2)
    d.polygon([Pp(*q) for q in GULF], fill=(30, 74, 132), outline=(214, 200, 150))
    city(d, Pp, TENO, "TENOCHTITLAN", dy=16, dx=8, col=(255, 160, 140)); city(d, Pp, TLAX, "TLAXCALA", dy=14, col=(160, 255, 160))
    if p > 0.3:  # trade routes cut: red X marks around Tlaxcala
        for a in range(0, 360, 60):
            x = tx + math.cos(math.radians(a)) * 54; y = ty + math.sin(math.radians(a)) * 54
            d.line((x - 4, y - 4, x + 4, y + 4), fill=(255, 60, 60), width=2); d.line((x - 4, y + 4, x + 4, y - 4), fill=(255, 60, 60), width=2)
    V.tag(d, "AZTEC EMPIRE", 135, 66, F8, (255, 255, 255), (150, 30, 30))
    if p > 0.4: late("NEVER CONQUERED", 135, 262, F8, (0, 0, 0), (120, 230, 120))
    img.paste(base, (0, 0))
def siege_map(img, t, p):
    """MOBA map: from Tlaxcala to Texcoco and onto the lake around Tenochtitlan."""
    base, d, Pp = base_map(t)
    pts = [Pp(*TLAX), Pp(-98.6, 19.45), Pp(*TEXC), Pp(-99.0, 19.45), Pp(*TENO)]
    head = walk(d, pts, p)
    city(d, Pp, TLAX, "TLAXCALA", dy=-14, dx=0); city(d, Pp, TEXC, "TEXCOCO", dy=-14, dx=16)
    city(d, Pp, CHOL, "CHOLULA", dy=14, dx=0, col=(200, 200, 200)); city(d, Pp, TENO, "TENOCHTITLAN", dy=16, dx=10, col=(255, 160, 140))
    unit(d, *head)
    V.tag(d, "LAKE TEXCOCO", 80, 196, F8, (255, 255, 255), (20, 50, 100))
    V.tag(d, "1521: THE SIEGE", 135, 66, F8, (255, 255, 255), (150, 30, 30))
    if p > 0.5: late("OUR ARMY MARCHES", 135, 262, F8, (0, 0, 0), (240, 220, 120))
    img.paste(base, (0, 0))

def crowd(img, camz, rows, flip=False, step_t=0.0):
    out = []
    for k, (wx, wz) in enumerate(rows): out.append(billboard(img, f"tl{(int(step_t * 3) + k) % 2}", wx, wz + camz, camz, 1.7, flip=flip))
    return out

def scene(si, li, img, t, p, lt):
    """draws the world for one frame; returns (draw, bob, hand item)."""
    S = STORY[si]; key = S["key"]; d = ImageDraw.Draw(img); bob = 0.0; item = None; LATE.clear()
    P["smk"] = V._f.prop_smoke(t)
    if key == "title":
        if li == 0:
            V.sky(d, (60, 40, 90), (240, 150, 90)); volcanoes(d, (100, 90, 120))
            field(img, 0, fog=(230, 170, 120)); d = ImageDraw.Draw(img)
            for wx, wz, k in ((-3.6, 10, "tr"), (3.8, 11, "tb"), (-2.2, 9, "h0"), (2.4, 8.5, "h1"), (0.2, 12, "h2")): billboard(img, k, wx, wz, 0, {"tr": 2.2, "tb": 2.2}.get(k, 1.0))
            img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 150))); d = ImageDraw.Draw(img); d.fontmode = "1"
            V.big_title(d, [("THE ALLIES", K, (240, 220, 120)), ("WHO WON", K, (240, 220, 120)), ("THE WAR", K, (240, 220, 120))], F16, 60)
            V.tag(d, "1519-1521", 135, 136, F8, (255, 255, 255), (120, 20, 20))
            s = SP[f"xi{int(t * 2) % 2}"].resize((92, 148), Image.NEAREST); img.alpha_composite(s, (89, 160))
            for k, x in enumerate((36, 196)): img.alpha_composite(SP["tl0"].resize((52, 84), Image.NEAREST), (x - 8 + k * 0, 220))
            d = ImageDraw.Draw(img); V.tag(d, "XICOTENCATL THE YOUNGER", 135, 314, F8); V.tag(d, "TLAXCALA", 135, 150, F8, (255, 255, 255), (60, 90, 50))
        else:
            camz = min(1.2, lt * 0.25); bob = math.sin(t * 7) * 1.0 if camz < 1.2 else 0
            V.sky(d); V.clouds(d, t, 4); volcanoes(d)
            field(img, camz); d = ImageDraw.Draw(img)
            for wx, wz in ((-3.6, 6), (3.8, 7.5)): billboard(img, "tree", wx, wz, camz, 2.2)
            sp = [billboard(img, k, wx, wz, camz, 1.7 if k != "horse" else 1.5, flip=True) for k, wx, wz in (("rider", 0.9, 11), ("esp0", 1.8, 11.5), ("esp1", 0.0, 12))]
            w = crowd(img, camz, ((-1.6, 3.4), (-2.4, 4.6), (1.8, 3.8), (2.6, 5.0)), False, t)
            d = ImageDraw.Draw(img); lab(d, w[0], "TLAXCALAN", (255, 255, 255), (150, 30, 30)); lab(d, sp[0], "SPANISH", (255, 255, 255), (120, 20, 20), dy=-12)
            item = "fight"
    elif key == "salt":
        if li == 0: blockade_map(img, t, p)
        else:
            V.sky(d); V.clouds(d, t, 3); volcanoes(d)
            field(img, 0, ((196, 186, 160), (178, 168, 142)), (200, 210, 220)); d = ImageDraw.Draw(img)
            for wx, wz, k in ((-3.2, 8, "h0"), (3.2, 8.5, "h1"), (0.0, 11, "tr")): billboard(img, k, wx, wz, 0, {"tr": 2.2}.get(k, 1.0))
            st = billboard(img, "stall", 0.0, 3.0, 0, 0.9)
            ppl = [billboard(img, k, wx, wz, 0, 1.7, flip=wx > 0) for k, wx, wz in (("wife", -1.5, 3.6), ("lordA", 1.6, 3.8), ("kid0", -2.4, 4.4))]
            d = ImageDraw.Draw(img); V.tag(d, "TLAXCALA MARKET", 135, 66, F8, (255, 255, 255), (60, 90, 50))
            if st and p > 0.35: x, y, w, h = st; V.bubble(d, "NO SALT!", x + w * 0.78, y - 16, F8)
            late("AZTEC BLOCKADE", 135, 262, F8, (255, 255, 255), (150, 30, 30))
    elif key == "battle":
        camz = lt * 0.25 if li == 1 else 0.0; bob = math.sin(t * 7) * 1.2 if li == 1 else 0
        V.sky(d); V.clouds(d, t, 3); volcanoes(d)
        field(img, camz, ((150, 140, 90), (136, 126, 80))); d = ImageDraw.Draw(img)
        for wx, wz in ((-3.8, 6), (3.9, 7), (-3.4, 12), (3.6, 13)): billboard(img, "tree", wx, wz + camz, camz, 2.2)
        if li == 0:
            col = [billboard(img, k, wx, wz, 0, h, flip=True) for k, wx, wz, h in (("rider", 0.6, 9.0, 1.9), ("esp0", 1.6, 9.4, 1.7), ("esp1", -0.4, 9.6, 1.7), ("cannon", 1.0, 10.4, 0.6),
                                                                                  ("may0", -1.6, 8.4, 1.7), ("mays0", -2.3, 9.0, 1.7))]
            d = ImageDraw.Draw(img); lab(d, col[0], "CORTES", dy=-12); under(d, col[4], "TOTONACS", (255, 255, 255), (20, 100, 100))
            late("ABOUT 400 SPANIARDS", 135, 262, F8, (255, 255, 255), (120, 20, 20)); item = "fight"
        else:
            e = [billboard(img, k, wx, wz + camz, camz, 1.7, flip=True) for k, wx, wz in (("esp0", 0.6, 6.0), ("esp1", -0.5, 6.4), ("rider", 1.4, 7.0))]
            w = crowd(img, camz, ((-1.8, 3.4), (1.9, 3.6), (-2.8, 4.6), (2.8, 5.0), (-1.0, 4.8), (1.2, 5.2)), False, t)
            d = ImageDraw.Draw(img); arrows(d, t, 14)
            lab(d, w[0], "MY WARRIORS", (255, 255, 255), (150, 30, 30))
            if p > 0.4: late("WE NEARLY BROKE THEM", 135, 262, F8, (0, 0, 0), (240, 220, 120))
            item = "fight"
    elif key == "peace":
        if li == 0:
            d.rectangle((0, 0, LW, VIEWB), fill=(110, 70, 40))
            img.paste(V.floor(img, 0, 0, (170, 130, 80), (150, 112, 68), 0.5, (70, 44, 26), 9)); d = ImageDraw.Draw(img)
            for wx in (-2.2, 2.2):
                for wz in (3, 6, 9): V.pillar(d, wx, wz, 0, 0, (220, 200, 160), (170, 150, 110), 0.35, 3.2)
            ls = [billboard(img, k, wx, wz, 0, 1.7, flip=wx > 0) for k, wx, wz in (("lordB", -1.5, 5.6), ("lordC", 1.5, 5.6), ("lordA", -0.6, 6.4))]
            fa = billboard(img, "elder", 0.5, 3.8, 0, 1.7, flip=True)
            d = ImageDraw.Draw(img); lab(d, fa, "MY FATHER", dy=-12); under(d, ls[0], "LORDS OF TLAXCALA", (0, 0, 0), (240, 220, 120))
            if p > 0.35: V.bubble(d, "WE CHOOSE PEACE", 135, 70, F8)
        else:
            camz = lt * 0.2
            V.sky(d); V.clouds(d, t, 3); volcanoes(d)
            img.paste(V.floor(img, camz, 0, (200, 190, 166), (182, 172, 148), 0.6, (200, 210, 220), 18)); d = ImageDraw.Draw(img)
            for k in range(6): billboard(img, f"h{k % 3}", (-1) ** k * 3.2, 4 + k * 1.8, camz, 1.0)
            billboard(img, "tr", 0.0, 14, camz, 2.4)
            sp = [billboard(img, k, wx, wz, camz, h, flip=True) for k, wx, wz, h in (("rider", 0.7, 6.2 + camz, 1.9), ("esp0", -0.6, 6.6 + camz, 1.7))]
            cr = [billboard(img, k, wx, wz + camz, camz, 1.7, flip=wx > 0) for k, wx, wz in (("wife", -2.0, 4.0), ("lordA", 2.1, 4.2), ("kid1", -2.6, 5.0))]
            d = ImageDraw.Draw(img); lab(d, sp[0], "CORTES ARRIVES", dy=-12)
            V.tag(d, "OLD ENEMY: THE AZTECS", 135, 66, F8, (255, 255, 255), (150, 30, 30))
            if p > 0.45: late("NEW ALLY: SPAIN", 135, 262, F8, (0, 0, 0), (120, 230, 120))
            item = "rest"
    elif key == "cholula":
        V.sky(d, (90, 110, 160) if li == 0 else (80, 40, 40), (200, 200, 210) if li == 0 else (220, 120, 70)); V.clouds(d, t, 3, col=(240, 240, 245) if li == 0 else (120, 90, 90))
        camz = lt * 0.2 if li == 0 else 0; bob = math.sin(t * 7) * 1.0 if li == 0 else 0
        img.paste(V.floor(img, camz, 0, (196, 176, 136), (180, 160, 120), 0.6, (200, 200, 210) if li == 0 else (200, 120, 90), 18)); d = ImageDraw.Draw(img)
        gp = billboard(img, "gp", 0.0, 16, camz, 4.0)
        for k in range(6): billboard(img, f"h{k % 3}", (-1) ** k * (2.6 + k * 0.3), 6 + k * 1.6, camz, 1.0)
        if li == 0:
            sp = [billboard(img, k, wx, wz + camz, camz, 1.7, flip=True) for k, wx, wz in (("esp0", 0.8, 4.6), ("esp1", 1.6, 5.4))]
            w = crowd(img, camz, ((-1.4, 4.2), (-2.2, 5.2)), True, t)
            d = ImageDraw.Draw(img); lab(d, gp, "CHOLULA", (255, 255, 255), (0, 0, 0), dy=-14)
            late("OUR ENEMY CITY", 135, 262, F8, (255, 255, 255), (150, 30, 30)); item = "fight"
        else:
            for wx, wz, h in ((-2.6, 7, 2.0), (2.8, 8.5, 2.4), (-0.6, 12, 3.0), (3.6, 6.2, 1.6)): billboard(img, "smk", wx, wz, 0, h)
            d = ImageDraw.Draw(img)
            cx, cy = 135, 196  # Cortes's letter
            d.rectangle((cx - 60, cy - 40, cx + 60, cy + 40), fill=(240, 232, 204), outline=K)
            for k in range(6): d.line((cx - 50, cy - 28 + k * 9, cx + (50 if k % 3 != 2 else 10), cy - 28 + k * 9), fill=(120, 100, 80))
            if p > 0.45: d.rectangle((cx - 52, cy - 4, cx + 30, cy + 4), outline=(220, 40, 40), width=2)
            d.ellipse((cx + 32, cy + 20, cx + 48, cy + 36), fill=(180, 30, 30), outline=K)
            V.tag(d, "CORTES'S LETTER", 135, 66, F8, (0, 0, 0), (240, 220, 120))
            if p > 0.45: late("3,000 DEAD IN 3 HOURS", 135, 262, F8, (255, 255, 255), (150, 30, 30))
    elif key == "siege":
        if li == 0: siege_map(img, t, p)
        else:
            V.sky(d); V.clouds(d, t, 3); volcanoes(d)
            w_ = V.water(img, t, 0); s = V.floor(img, 0, 0, STONE, STONE_D, 0.6, (150, 190, 225), 18); u, v = V.uv(0)
            img.paste(V.mix(w_, s, np.abs(u) < 2.2)); d = ImageDraw.Draw(img)
            tm = billboard(img, "tm", 0.0, 17, 0, 4.4)
            for wx, wz in ((-4.6, 12), (4.6, 13)): billboard(img, "smk", wx, wz, 0, 2.6)
            w = crowd(img, 0, ((-1.8, 4.4), (1.9, 4.6), (-1.0, 5.4), (1.1, 5.6), (-1.9, 6.4), (2.0, 6.6), (-0.4, 7.2), (0.8, 7.4), (-1.3, 8.2), (1.5, 8.4)), False, t)
            sp = [billboard(img, k, wx, wz, 0, 1.7, flip=True) for k, wx, wz in (("esp0", 0.35, 3.2), ("esp1", -0.45, 3.4))]
            d = ImageDraw.Draw(img); V.tag(d, "TENOCHTITLAN", 135, 66, F8, (255, 255, 255), (150, 30, 30))
            lab(d, sp[0], "UNDER 1,000 SPANIARDS", (255, 255, 255), (120, 20, 20), dy=-12)
            if p > 0.4: late("TLAXCALANS: TENS OF THOUSANDS", 135, 262, F8, (0, 0, 0), (240, 220, 120))
            item = "fight"
    elif key == "finale":
        if li == 0:
            V.sky(d, (14, 16, 40), (50, 50, 90)); V.stars(d)
            img.paste(V.floor(img, 0, 0, (70, 76, 70), (60, 66, 60), 0.6, (30, 30, 50), 12)); d = ImageDraw.Draw(img)
            for wx, wz in ((-3.0, 7), (3.2, 8)): billboard(img, "tree", wx, wz, 0, 2.2)
            g = billboard(img, "gal", 0.0, 4.0, 0, 2.4)
            ct = billboard(img, "cort0", 1.6, 4.4, 0, 1.7, flip=True)
            d = ImageDraw.Draw(img); lab(d, ct, "CORTES", dy=-12)
            V.tag(d, "ACCUSED OF DESERTION", 135, 66, F8, (255, 255, 255), (150, 30, 30))
            if p > 0.5: late("HANGED, 1521", 135, 262, F8, (255, 255, 255), (60, 60, 60))
        elif li == 1:
            if p < 0.5:
                V.sky(d, (120, 70, 60), (240, 160, 100)); V.clouds(d, t, 3, col=(150, 120, 110))
                w_ = V.water(img, t, 0, fog=(230, 160, 120)); s = V.floor(img, 0, 0, STONE, STONE_D, 0.6, (230, 160, 120), 18); u, v = V.uv(0)
                img.paste(V.mix(w_, s, np.abs(u) < 2.2)); d = ImageDraw.Draw(img)
                tm = billboard(img, "tm", 0.0, 14, 0, 4.4)
                for wx, wz, h in ((-2.0, 12, 3.0), (2.4, 13, 3.4), (0.4, 15, 3.6)): billboard(img, "smk", wx, wz, 0, h)
                d = ImageDraw.Draw(img); V.tag(d, "AUGUST 13, 1521", 135, 66, F8, (0, 0, 0), (240, 220, 120))
                late("TENOCHTITLAN FALLS", 135, 262, F8, (255, 255, 255), (150, 30, 30))
            else:
                d.rectangle((0, 0, LW, VIEWB), fill=(60, 40, 30))
                for k in range(0, LW, 9): d.line((k, 0, k + 3, VIEWB), fill=(70, 48, 36))
                a = P["arms"].resize((120, 144), Image.NEAREST); img.alpha_composite(a, (75, 92)); d = ImageDraw.Draw(img)
                V.tag(d, "TLAXCALA'S COAT OF ARMS", 135, 66, F8, (0, 0, 0), (240, 220, 120))
                late("PRIVILEGES FROM SPAIN", 135, 262, F8, (0, 0, 0), (120, 230, 120))
        else:
            V.sky(d, (60, 40, 90), (240, 150, 90)); volcanoes(d, (100, 90, 120))
            field(img, 0, fog=(230, 170, 120)); d = ImageDraw.Draw(img)
            crowd(img, 0, ((-2.4, 6.0), (2.4, 6.0), (-1.4, 7.0), (1.4, 7.0), (-0.4, 8.0), (0.6, 8.0)), False, t)
            m = billboard(img, f"xi{int(t * 2) % 2}", 0.0, 3.4, 0, 1.7)
            d = ImageDraw.Draw(img); under(d, m, "XICOTENCATL", (0, 0, 0), (240, 220, 120))
            V.big_title(d, [("TRAITORS OR", K, (240, 220, 120)), ("SURVIVORS?", K, (240, 220, 120))], F16, 62)
            if p > 0.45: late("FOLLOW FOR MORE HISTORY", 135, 262, F8, (255, 255, 255), (200, 30, 30))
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
    if item and not (si == 0 and li == 0): hands(d, bob, item, t)
    for a in LATE: V.tag(d, *a)
    LATE.clear()
    if not (si == 0 and li == 0): V.objective(d, st["obj"], F8, st.get("done", False))
    V.caption(d, sub_chunk(STORY[si]["lines"][li][1], p), F8)
    V.hud(img, st, F8, FACE, "ENEMIES")
    d = ImageDraw.Draw(img); y0 = 408; d.rectangle((160, y0 + 20, 180, y0 + 36), fill=(44, 40, 38))  # crossed-spears icon instead of coins
    d.line((163, y0 + 34, 177, y0 + 22), fill=(200, 170, 120), width=2); d.line((163, y0 + 22, 177, y0 + 34), fill=(200, 170, 120), width=2)
    d.polygon([(177, y0 + 22), (174, y0 + 21), (178, y0 + 19)], fill=(220, 220, 230)); d.polygon([(163, y0 + 22), (166, y0 + 21), (162, y0 + 19)], fill=(220, 220, 230))
    return img

def scene_state(si):
    st = dict(hp=100, gold=1, obj="", done=False)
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
        if si == len(STORY) - 1 and li == len(S["lines"]) - 1: gap = 2.0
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
        if ev.get("done"): ev_list.append((t0 + durs[si][li] * 0.5, "level" if si == len(STORY) - 1 and li == len(S["lines"]) - 1 else "heal"))
        if "gold" in ev and ev["gold"] > prev["gold"] and si > 0: ev_list.append((t0 + 0.5, "coin"))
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
