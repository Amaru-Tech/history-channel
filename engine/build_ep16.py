"""Episode 16: The Woman Who Spoke for Two Worlds (1519-1529), told in first person by Malintzin (La Malinche).
First-person retro-game format (Jorge, Dec 2026, episode 14): 9:16 view (fpsv.py on fps.py), Doom-style HUD, MOBA-style map,
objectives and 8-bit sound effects. Narration: piper en-us-ryan-high (the channel voice), first person.
HUD counter = LANGUAGES she speaks (Nahuatl, then Maya, then Spanish).
python3 build_ep16.py check | durs | asr | (no arg: render)"""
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
OUT = f"{D}/out_ep16"; os.makedirs(OUT, exist_ok=True)
FINAL = f"{D}/ep16_the_woman_who_spoke_for_two_worlds_EN.mp4"
CHECK = "check" in sys.argv

# ---------------- story: (spoken, caption, HUD events) ----------------
# Sources: World History Encyclopedia "La Malinche" (Nahua, sold young, traded at Xicalango, Potonchan, one of 20 women,
# Aguilar chain Spanish>Maya>Nahuatl, son Martin, married Juan Jaramillo c.1524, died c.1529, Bernal Diaz quote);
# Wikipedia "La Malinche" (born c.1500, Coatzacoalcos region, baptized Marina, learned Spanish by Nov 1519, Diaz: Nahua called
# Cortes "Malinche", Martin born 1522, Lienzo de Tlaxcala shows her beside Cortes "directing events");
# AHA "Dona Marina" (Cortes mentions her only twice in his letters); Tabscoob (Battle of Centla, March 1519, 20 women).
STORY = [
 dict(key="title", year="1519", place="NEW SPAIN", obj="SPEAK FOR TWO WORLDS", lines=[
  ("The woman who spoke for two worlds. {Malintzin}, called {La} {Malinche}.",
   "The woman who spoke for two worlds: Malintzin, called La Malinche.", {"gold": 3}),
  ("My name is {Malintzin}. I was sold as a slave, and became the voice of a conquest.",
   "My name is Malintzin. I was sold as a slave, and became the voice of a conquest.", {})]),
 dict(key="sold", year="c.1510", place="GULF COAST", obj="SURVIVE", lines=[
  ("I was born around fifteen hundred, on the Gulf coast. I spoke Nahuatl, the Aztec language.",
   "I was born around 1500 on the Gulf coast. I spoke Nahuatl, the Aztec language.", {"gold": 1}),
  ("As a girl, I was sold to traders, and taken to the Maya town of {Potonchán}, where I learned Maya.",
   "As a girl, I was sold to traders and taken to the Maya town of Potonchán, where I learned Maya.", {"hp": 60, "gold": 2, "obj": "LEARN MAYA", "done": True})]),
 dict(key="gift", year="MAR 1519", place="POTONCHAN", obj="SURVIVE", lines=[
  ("In fifteen nineteen, Spanish ships arrived. After a battle, the Maya lords gave them twenty women.",
   "In 1519, Spanish ships arrived. After a battle, the Maya lords gave them twenty women.", {"hp": 50}),
  ("I was one of them. They baptized me, and named me {Marina}.",
   "I was one of them. They baptized me and named me Marina.", {"done": True})]),
 dict(key="chain", year="APR 1519", place="SAN JUAN DE ULUA", obj="TRANSLATE", lines=[
  ("The Spanish had one interpreter, {Jerónimo} {de} {Aguilar}. He spoke Maya, but not Nahuatl.",
   "The Spanish had one interpreter, Jerónimo de Aguilar. He spoke Maya, but not Nahuatl.", {}),
  ("So every word passed through two people. Nahuatl to Maya, through me. Maya to Spanish, through him.",
   "So every word passed through two people. Nahuatl to Maya, through me. Maya to Spanish, through him.", {"done": True})]),
 dict(key="spanish", year="1519", place="ROAD INLAND", obj="LEARN SPANISH", lines=[
  ("Within months, I learned Spanish. Now I translated alone, and I gave advice.",
   "Within months, I learned Spanish. Now I translated alone, and I gave advice.", {"gold": 3, "hp": 70, "done": True}),
  ("A Spanish soldier wrote that the natives called {Cortés} by my name. {Malinche}.",
   "A Spanish soldier wrote that the natives called Cortés by my name: Malinche.", {})]),
 dict(key="meeting", year="NOV 8 1519", place="TENOCHTITLAN", obj="MEET THE EMPEROR", lines=[
  ("In November fifteen nineteen, I stood between {Cortés}, and the emperor, {Moctezuma}.",
   "In November 1519, I stood between Cortés and the emperor Moctezuma.", {}),
  ("Every word of that meeting passed through me.", "Every word of that meeting passed through me.", {"done": True})]),
 dict(key="codex", year="1520-1550", place="NEW SPAIN", obj="BE REMEMBERED", lines=[
  ("In his letters, {Cortés} mentioned me only twice.", "In his letters, Cortés mentioned me only twice.", {}),
  ("But native painters put me at the center.", "But native painters put me at the center.", {"done": True})]),
 dict(key="finale", year="1522-1529", place="NEW SPAIN", obj="A NEW LIFE", lines=[
  ("In fifteen twenty-two, I had a son with {Cortés}. We named him {Martín}.",
   "In 1522, I had a son with Cortés. We named him Martín.", {"hp": 90, "done": True}),
  ("Later I married a conquistador, and died young, around fifteen twenty-nine.",
   "Later I married a conquistador, and died young, around 1529.", {"obj": "REST", "hp": 0}),
  ("Some call me a traitor. Others, a survivor. But without my voice, two worlds could not have spoken.",
   "Some call me a traitor. Others, a survivor. But without my voice, two worlds could not have spoken.", {"obj": "SPEAK FOR TWO WORLDS", "done": True})]),
]

# ---------------- narration: piper ryan-high, names as raw IPA with English-trained phonemes ----------------
IPA = {"Malintzin": "mɑːlˈiːntsiːn", "La": "lɑː", "Malinche": "mɑːlˈiːntʃeɪ", "Potonchán": "pˌoʊtoʊntʃˈɑːn", "Marina": "mɑːɹˈiːnə",
       "Jerónimo": "hɛɹˈoʊniːmoʊ", "de": "deɪ", "Aguilar": "ɑːɡiːlˈɑːɹ", "Cortés": "kɔːɹtˈɛs", "Moctezuma": "mˌɑktəzˈuːmə",
       "Martín": "mɑːɹtˈɪn", "Díaz": "dˈiːɑːs"}
WORD = {}  # <word>: inline IPA without a name pause. "Nahuatl" reads well as plain English (whisper check)
LS = 0.9  # lessac at 0.85 garbled names in the whisper check; 0.9 plus shorter lines keeps 75-90 s
# Jorge (ep 16 review): the narrator is a woman, so she gets a female voice: piper en-us-lessac-medium (voice_f/, see README).
VOICE = f"{D}/voice_f/en-us-lessac-medium.onnx"
NAME_PAUSE = 0.3  # Jorge (ep 15 review): always a clear pause after every proper name, so the name can be identified
def _piper(text, path):
    t = re.sub(r"\{([^}]+)\}", lambda m: f"[[ {IPA[m.group(1)]} ]]", text)
    t = re.sub(r"<([^>]+)>", lambda m: f"[[ {WORD[m.group(1)]} ]]", t)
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
JADE = (60, 170, 110); RED = (190, 40, 40); YEL = (240, 196, 40); BLUE = (40, 90, 170)
NAHUA_SK, NAHUA_SKD = (176, 116, 76), (140, 90, 58)
def malintzin(step=0, girl=False):
    """Malintzin: white huipil with red and yellow embroidered yoke, long loose hair, jade earrings (as in the Lienzo de Tlaxcala)."""
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im)
    for x0, x1 in ([(20, 23), (29, 32)] if step == 0 else [(19, 22), (30, 33)]): R(d, (x0, 74, x1, 81), NAHUA_SK)
    d.polygon([(16, 36), (36, 36), (40, 75), (12, 75)], fill=(244, 240, 228)); d.polygon([(31, 36), (36, 36), (40, 75), (33, 75)], fill=(214, 208, 192))
    d.polygon([(18, 36), (34, 36), (32, 46), (20, 46)], fill=RED); d.polygon([(21, 36), (31, 36), (29, 43), (23, 43)], fill=YEL)  # yoke
    for x in range(14, 38, 6): R(d, (x, 66, x + 3, 69), RED); R(d, (x + 3, 70, x + 5, 72), BLUE)
    R(d, (13, 60, 39, 61), RED)
    R(d, (11, 37, 16, 54), NAHUA_SK); R(d, (36, 37, 41, 54), NAHUA_SKD)
    face(d, NAHUA_SK, NAHUA_SKD); R(d, (16, 11, 36, 18), HAIR); R(d, (14, 17, 19, 52), HAIR); R(d, (33, 17, 38, 52), HAIR)
    R(d, (25, 11, 27, 14), (60, 50, 50))  # parting
    R(d, (14, 25, 16, 28), JADE); R(d, (36, 25, 38, 28), JADE)
    if step == 1: R(d, (24, 31, 27, 32), K)  # speaking
    im = outline(im)
    if girl:  # smaller and younger: shrink into the bottom of the frame
        g = im.resize((38, 62), Image.NEAREST); im = Image.new("RGBA", (52, 84)); im.alpha_composite(g, (7, 22))
    return im
TURQ = (40, 170, 170); TURQ_D = (24, 120, 124)
def moctezuma(step=0):  # as in episode 14: turquoise diadem, turquoise cloak, gold ear spools, quetzal plumes
    im = X["maya"](step, None, True).copy(); d = ImageDraw.Draw(im)
    d.polygon([(10, 36), (42, 36), (44, 70), (8, 70)], fill=TURQ); d.polygon([(30, 36), (42, 36), (44, 70), (32, 70)], fill=TURQ_D)
    for y in (44, 54, 64): d.line([(10, y), (43, y)], fill=(230, 230, 220))
    R(d, (20, 36, 32, 48), COTTON); R(d, (23, 38, 29, 41), GOLD)
    face(d, MAYA_SK, MAYA_SKD); R(d, (17, 13, 35, 19), HAIR); R(d, (16, 19, 19, 30), HAIR); R(d, (33, 19, 36, 30), HAIR)
    d.polygon([(16, 17), (36, 17), (34, 10), (26, 2), (18, 10)], fill=TURQ); d.line([(18, 10), (34, 10)], fill=TURQ_D)
    R(d, (14, 22, 17, 27), GOLD); R(d, (35, 22, 38, 27), GOLD); R(d, (24, 32, 28, 34), GOLD)
    for k, x in enumerate((12, 18, 34, 40)): d.line([(26, 8), (x, -2 if k in (1, 2) else 2)], fill=QUETZ, width=3)
    return outline(im)
def envoy():  # Moctezuma's envoy: staff and quetzal fan (as in episode 15)
    im = X["maya"](0, None).copy(); d = ImageDraw.Draw(im)
    R(d, (16, 36, 36, 63), (200, 180, 120)); R(d, (16, 58, 36, 61), (120, 60, 40)); d.line([(42, 20), (42, 78)], fill=BROWN, width=2)
    d.ellipse((38, 10, 48, 22), fill=QUETZ, outline=K)
    return outline(im)
def trader():  # pochteca-style trader with a carrying frame on his back
    im = X["maya"](0, None).copy(); d = ImageDraw.Draw(im)
    R(d, (16, 36, 36, 63), (170, 140, 100)); R(d, (16, 58, 36, 61), (90, 60, 40)); R(d, (16, 12, 36, 15), (150, 110, 60))
    d.rectangle((36, 26, 49, 62), fill=(150, 110, 60), outline=K); d.line([(36, 36), (49, 36)], fill=K); d.line([(36, 48), (49, 48)], fill=K)
    d.line([(10, 40), (2, 78)], fill=BROWN, width=2)
    return outline(im)
SP.update({"mal0": malintzin(0), "mal1": malintzin(1), "girl": malintzin(0, True), "moc0": moctezuma(0), "moc1": moctezuma(1),
           "envoy": envoy(), "trader": trader()})
FACE = SP["mal0"].crop((12, 0, 40, 38)).resize((28, 38), Image.NEAREST)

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
def tent(col=(236, 228, 204)):
    im = _img(60, 40); d = ImageDraw.Draw(im); d.polygon([(0, 39), (30, 0), (59, 39)], fill=col, outline=K); d.polygon([(24, 39), (30, 14), (36, 39)], fill=(60, 50, 40))
    return im
def cross():
    im = _img(30, 70); d = ImageDraw.Draw(im); d.rectangle((12, 0, 18, 69), fill=(120, 84, 44), outline=K); d.rectangle((0, 14, 29, 20), fill=(120, 84, 44), outline=K)
    return im
def gifts():  # cloth, gold and food laid out on a mat
    im = _img(60, 24); d = ImageDraw.Draw(im); d.rectangle((0, 12, 59, 23), fill=(200, 170, 110), outline=K)
    for k in range(3): d.rectangle((4 + k * 6, 4 + k, 22 + k * 2, 12), fill=[COTTON, (190, 40, 40), BLUE][k], outline=K)
    d.ellipse((34, 4, 44, 14), fill=GOLD, outline=K); d.ellipse((46, 6, 56, 14), fill=(240, 210, 80), outline=K)
    return im
def canoe():
    im = _img(64, 50); sp = SP["maytr"].crop((0, 0, 52, 60)).resize((26, 30), Image.NEAREST); im.alpha_composite(sp, (19, 6)); d = ImageDraw.Draw(im)
    d.polygon([(0, 34), (63, 34), (56, 46), (7, 46)], fill=(120, 74, 38), outline=K); d.line([(2, 35), (61, 35)], fill=(160, 110, 60))
    d.line([(40, 14), (50, 46)], fill=BROWN_D, width=2)
    return im
def cradle():  # baby in a woven cradle
    im = _img(40, 26); d = ImageDraw.Draw(im); d.ellipse((0, 8, 39, 25), fill=(190, 150, 90), outline=K)
    for x in range(6, 36, 6): d.line([(x, 10), (x, 24)], fill=(150, 110, 60))
    d.ellipse((8, 4, 22, 16), fill=(200, 150, 110), outline=K); d.rectangle((14, 8, 34, 16), fill=(244, 240, 228), outline=K)
    return im
P = dict(tm=templo_mayor(), tr=small_temple(), tb=small_temple(BLUE), h0=house(0), h1=house(1), h2=house(2), tent=tent(), tent2=tent((214, 196, 150)),
         cross=cross(), gifts=gifts(), canoe=canoe(), cradle=cradle(), palm=V._f.prop_palm(), hut=V._f.prop_hut())

# ---------------- first-person hands (Malintzin: brown hands, white huipil sleeves with red trim, jade bracelet) ----------------
def volutes(d, cx, cy, t, n=3, col=(40, 90, 200)):
    """Aztec speech scrolls, as painted in the codices: small curls rising from the speaker."""
    for k in range(n):
        ph = (t * 0.8 + k / n) % 1.0; x = cx + math.sin(ph * 6 + k) * 6; y = cy - ph * 46; r = 5 + ph * 3
        d.arc((x - r, y - r, x + r, y + r), 40, 330, fill=col, width=2); d.arc((x - r / 2, y - r / 2 + 1, x + r / 2, y + r / 2 + 1), 200, 480, fill=col, width=2)
def hands(d, bob, item=None, t=0.0):
    for s, x in ((-1, 52), (1, 218)):
        y = 292 + bob
        if item in (None, "volute") and s == -1: continue
        d.polygon([(x - 24, VIEWB), (x + 24, VIEWB), (x + 16 * s + 4, y + 18), (x - 12, y + 20)], fill=(244, 240, 228))
        d.line([(x - 22, VIEWB - 6), (x + 22, VIEWB - 6)], fill=RED, width=2)
        d.rectangle((x - 13, y + 12, x + 15, y + 18), fill=JADE); d.rectangle((x - 11, y - 4, x + 13, y + 12), fill=NAHUA_SK)
        for k in range(4): d.rectangle((x - 11 + k * 6, y - 10, x - 7 + k * 6, y - 2), fill=NAHUA_SK)
        d.line((x - 11, y + 12, x + 13, y + 12), fill=NAHUA_SKD)
    if item == "volute": volutes(d, 234, 268 + bob, t)
    if item == "flower":  # a flower held out in the left hand
        x, y = 52, 270 + bob; d.line((x + 6, y + 18, x + 12, y - 20), fill=(80, 140, 60), width=2)
        for k in range(6): a = k * math.pi / 3; d.ellipse((x + 12 + math.cos(a) * 5 - 3, y - 20 + math.sin(a) * 5 - 3, x + 12 + math.cos(a) * 5 + 3, y - 20 + math.sin(a) * 5 + 3), fill=(240, 150, 40))
        d.ellipse((x + 9, y - 23, x + 15, y - 17), fill=YEL)

# ---------------- environments ----------------
def billboard(img, key, wx, wz, camz=0.0, height=1.7, flip=False, ground=0.0, camx=0.0):
    sp = P[key] if key in P else SP[key]
    return V.billboard(img, sp, wx, wz, camx, camz, height, flip, ground)
def lab(d, box, text, fg=(0, 0, 0), bg=(240, 220, 120), dy=-12):
    if box: x, y, w, h = box; V.tag(d, text, x + w / 2, max(58, y + dy), F8, fg, bg)
def under(d, box, text, fg=(255, 255, 255), bg=(0, 0, 0)):
    if box: x, y, w, h = box; V.tag(d, text, x + w / 2, y + h + 4, F8, fg, bg)
def coast(img, t, camz, shore, sand=((222, 200, 150), (208, 186, 136)), fog=(150, 190, 225)):
    w = V.water(img, t, camz, fog=fog)
    s = V.floor(img, camz, 0, sand[0], sand[1], 0.6, fog, 16); u, v = V.uv(camz)
    edge = shore + 0.25 * np.sin(u * 1.3 + t)
    return V.mix(w, s, v < edge)
def ships(img, t, camz, spots, h=2.6):
    return [billboard(img, "ship", wx, wz, camz, h, flip=wx > 0, ground=-0.15 + 0.05 * math.sin(t * 1.5 + wx)) for wx, wz in spots]
def volcanoes(d, col=(110, 120, 150)):
    for cx, h, w in ((70, 46, 70), (190, 36, 80)):
        d.polygon([(cx - w, HOR + 1), (cx - 10, HOR - h), (cx + 10, HOR - h), (cx + w, HOR + 1)], fill=col)
        d.polygon([(cx - 18, HOR - h + 10), (cx - 10, HOR - h), (cx + 10, HOR - h), (cx + 18, HOR - h + 10)], fill=(240, 240, 246))

# Southern Gulf of Mexico coast (lon, lat), finer than AMER_D for the close-up map
GULF_S = [(-97.8, 22.4), (-97.5, 22.3), (-97.25, 21.0), (-96.7, 20.0), (-96.1, 19.2), (-95.6, 18.75), (-95.0, 18.5), (-94.42, 18.14),
          (-93.6, 18.33), (-92.65, 18.55), (-92.2, 18.62), (-91.85, 18.65), (-91.4, 18.62), (-90.75, 19.3), (-90.55, 19.85),
          (-90.4, 20.8), (-90.05, 21.25), (-89.2, 21.35), (-88.6, 21.45), (-88.6, 12), (-97.8, 12)]
COATZ = (-94.42, 18.14); XICAL = (-91.85, 18.65); POTON = (-92.62, 18.53)
def sold_map(img, t, p):
    """MOBA-style top-down map: from the Coatzacoalcos region to Xicalango and Potonchan."""
    lon0, lon1, lat0, lat1 = -97.8, -88.6, 12.6, 23.6; W, H = LW, VIEWB
    Pp = lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H)
    base = Image.new("RGBA", (W, H), (30, 74, 132, 255)); d = ImageDraw.Draw(base)
    for k in range(70):
        r = random.Random(k); x = (r.uniform(0, W) + t * 4) % W; y = r.uniform(0, H * 0.5); d.line((x, y, x + 5, y), fill=(50, 96, 156))
    d.polygon([Pp(*q) for q in GULF_S], fill=(96, 136, 72), outline=(214, 200, 150))
    rn = random.Random(3)
    for _ in range(500):
        x, y = rn.uniform(0, W), rn.uniform(0, H)
        if base.getpixel((int(x), int(y)))[:3] == (96, 136, 72): d.rectangle((x, y, x + 2, y + 1), fill=(70, 110, 56))
    pts = [Pp(*COATZ), Pp(-93.5, 18.05), Pp(-92.6, 18.25), Pp(*XICAL), Pp(*POTON)]
    a = min(1.0, p * 1.4); L = [math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1)]; want = sum(L) * a; acc = 0; head = pts[0]
    for k, l in enumerate(L):
        for s in range(0, int(l), 4):
            if acc + s > want: break
            x = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * s / l; y = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * s / l; d.point((x, y), fill=(240, 90, 80)); head = (x, y)
        acc += l
    if a >= 1: head = pts[-1]
    def city(ll, name, dy=12, dx=0, col=(240, 220, 120)):
        x, y = Pp(*ll); d.rectangle((x - 3, y - 3, x + 3, y + 3), fill=col, outline=K)
        w = d.textlength(name, font=F8); lx = min(max(x + dx, w / 2 + V.SAFE + 2), W - V.SAFE - 2 - w / 2)
        d.text((lx, y + dy), name, font=F8, fill=col, anchor="mm", stroke_width=1, stroke_fill=K)
    city(COATZ, "COATZACOALCOS", dy=14, dx=-6); city(XICAL, "XICALANGO", dy=14, dx=22); city(POTON, "POTONCHAN", dy=-20, dx=-34)
    x, y = head  # unit: the traders with the girl (MOBA ring and health bar)
    d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(240, 90, 80), outline=K)
    d.ellipse((x - 10, y - 10, x + 10, y + 10), outline=(240, 90, 80)); d.rectangle((x - 9, y - 17, x + 9, y - 15), fill=K); d.rectangle((x - 8, y - 16, x - 8 + int(16 * 0.6), y - 16), fill=(80, 240, 80))
    V.tag(d, "GULF OF MEXICO", 135, 70, F8, (255, 255, 255), (20, 50, 100))
    V.tag(d, "NAHUATL LANDS", 90, 230, F8, (255, 255, 255), (60, 90, 50)); V.tag(d, "MAYA LANDS", 190, 262, F8, (255, 255, 255), (60, 90, 50))
    if p > 0.25: V.tag(d, "SOLD TO TRADERS", 135, 300, F8, (255, 255, 255), (150, 30, 30))
    img.paste(base, (0, 0))

def codex_panel(img, t, p, li):
    """A flat painted panel in the style of the Lienzo de Tlaxcala: Malintzin at the center, between Cortes and native lords."""
    d = ImageDraw.Draw(img); d.rectangle((0, 0, LW, VIEWB), fill=(60, 40, 30))
    x0, y0, x1, y1 = 26, 64, 244, 300
    d.rectangle((x0, y0, x1, y1), fill=(232, 214, 170), outline=K)
    for k in range(0, x1 - x0, 9): d.line((x0 + k, y0, x0 + k + 3, y1), fill=(222, 202, 156))
    d.rectangle((x0 + 4, y0 + 4, x1 - 4, y1 - 4), outline=RED, width=2)
    s = lambda key, x, y, sc: img.alpha_composite(SP[key].resize((int(52 * sc), int(84 * sc)), Image.NEAREST), (int(x), int(y)))
    s("cort0", 40, 150, 1.2); s("moc0", 170, 150, 1.2); s(f"mal{int(t * 2) % 2}", 104, 118, 1.5)
    d = ImageDraw.Draw(img); volutes(d, 150, 150, t, 2); volutes(d, 70, 160, t + 0.4, 2, (40, 140, 60))
    d.line((x0 + 8, 262, x1 - 8, 262), fill=K)
    for k in range(5): d.rectangle((40 + k * 40, 268, 60 + k * 40, 284), fill=[RED, BLUE, (40, 140, 60), YEL, RED][k], outline=K)
    V.tag(d, "NATIVE PAINTING", 135, 72, F8, (255, 255, 255), (120, 20, 20))
    lab(d, (104, 118, 78, 126), "MALINTZIN", dy=-14)
    return d

def scene(si, li, img, t, p, lt):
    """draws the world for one frame; returns (draw, bob, hand item)."""
    S = STORY[si]; key = S["key"]; d = ImageDraw.Draw(img); bob = 0.0; item = None
    if key == "title":
        if li == 0:
            V.sky(d, (60, 40, 90), (240, 150, 90)); volcanoes(d, (100, 90, 120))
            img.paste(V.water(img, t, 0, fog=(230, 170, 120))); d = ImageDraw.Draw(img)
            billboard(img, "tm", 0.6, 12, 0, 4.2)
            for wx, wz, k in ((-3.6, 10, "tr"), (3.8, 11, "tb"), (-2.2, 9, "h0"), (2.4, 8.5, "h1")): billboard(img, k, wx, wz, 0, {"tr": 2.2, "tb": 2.2}.get(k, 1.0))
            img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 150))); d = ImageDraw.Draw(img); d.fontmode = "1"
            V.big_title(d, [("THE WOMAN", K, (240, 220, 120)), ("WHO SPOKE FOR", K, (240, 220, 120)), ("TWO WORLDS", K, (240, 220, 120))], F16, 60)
            V.tag(d, "1519-1529", 135, 136, F8, (255, 255, 255), (120, 20, 20))
            s = SP[f"mal{int(t * 2) % 2}"].resize((92, 148), Image.NEAREST); img.alpha_composite(s, (89, 160))
            d = ImageDraw.Draw(img); volutes(d, 176, 206, t)
            V.tag(d, "MALINTZIN (LA MALINCHE)", 135, 316, F8)
        else:
            camz = min(1.2, lt * 0.25); bob = math.sin(t * 7) * 1.0 if camz < 1.2 else 0
            V.sky(d); V.clouds(d, t, 4)
            img.paste(coast(img, t, camz, 7.0)); d = ImageDraw.Draw(img)
            sh = ships(img, t, camz, ((2.2, 12), (4.4, 14), (0.8, 16)))
            for wx, wz in ((-3.4, 5.5), (-2.4, 7.5)): billboard(img, "palm", wx, wz, camz, 2.6)
            e = [billboard(img, k, wx, wz, camz, 1.7) for k, wx, wz in (("envoy", -1.5, 4.2), ("calp" if "calp" in SP else "envoy", -2.3, 5.2))]
            c = [billboard(img, k, wx, wz, camz, 1.7, flip=True) for k, wx, wz in (("cort0", 1.4, 4.2), ("esp0", 2.3, 5.2))]
            d = ImageDraw.Draw(img); lab(d, e[0], "AZTECS", (255, 255, 255), (20, 100, 100)); lab(d, c[0], "SPANISH", (255, 255, 255), (120, 20, 20))
            lab(d, sh[0], "SPANISH SHIPS", dy=-10)
            item = "volute"
    elif key == "sold":
        if li == 0:
            V.sky(d); V.clouds(d, t, 3)
            img.paste(coast(img, t, 0, 9.0, sand=((150, 170, 90), (136, 156, 80)))); d = ImageDraw.Draw(img)
            for wx, wz, k in ((-3.2, 6, "hut"), (3.0, 6.5, "hut"), (-1.2, 8, "hut"), (1.6, 8.5, "hut"), (-3.8, 4, "palm"), (3.9, 4.4, "palm")):
                billboard(img, k, wx, wz, 0, {"palm": 2.6}.get(k, 1.4))
            kids = [billboard(img, f"kid{k}", wx, wz, 0, 1.7, flip=wx > 0) for k, wx, wz in ((0, -1.2, 3.6), (1, 1.4, 4.0))]
            g = billboard(img, "girl", 0.2, 3.4, 0, 1.7)
            d = ImageDraw.Draw(img); lab(d, g, "YOUNG MALINTZIN", dy=-2); V.tag(d, "MY VILLAGE", 135, 66, F8, (255, 255, 255), (60, 90, 50))
            V.tag(d, "LANGUAGE 1: NAHUATL", 135, 262, F8, (0, 0, 0), (240, 220, 120))
            item = "flower"
        else:
            sold_map(img, t, p)
    elif key == "gift":
        V.sky(d); V.clouds(d, t, 4)
        img.paste(coast(img, t, 0, 4.2, sand=((176, 150, 104), (160, 136, 92)))); d = ImageDraw.Draw(img)
        sh = ships(img, t, 0, ((-3.4, 12), (3.6, 13)), 2.4)
        billboard(img, "tr", -2.6, 9.5, 0, 2.0); billboard(img, "palm", 3.8, 5, 0, 2.6)
        if li == 0:
            billboard(img, "gifts", 0.0, 3.0, 0, 0.4)
            ws = [billboard(img, "wife", -0.6 + k * 0.6, 7.2, 0, 1.7) for k in range(3)]
            ml = billboard(img, "maylord", -1.5, 3.6, 0, 1.7); ct = billboard(img, "cort0", 1.5, 3.8, 0, 1.7, flip=True)
            d = ImageDraw.Draw(img); lab(d, ml, "MAYA LORD"); under(d, ct, "HERNAN CORTES", (0, 0, 0), (240, 220, 120))
            V.tag(d, "GIFT: 20 WOMEN", 135, 66, F8, (255, 255, 255), (150, 30, 30))
            V.tag(d, "AFTER THE BATTLE", 135, 262, F8, (255, 255, 255), (120, 20, 20)); item = None
        else:
            billboard(img, "cross", -2.0, 5.0, 0, 2.0)
            fr = billboard(img, "friar", 0.4, 3.4, 0, 1.7, flip=True); ws = [billboard(img, "wife", wx, 4.4, 0, 1.7) for wx in (-1.3, 1.7)]
            d = ImageDraw.Draw(img); lab(d, fr, "FRIAR", (255, 255, 255), (0, 0, 0))
            if p > 0.35: V.bubble(d, "YOU ARE MARINA", 150, 70, F8)
            V.tag(d, "BAPTIZED: MARINA", 135, 262, F8, (0, 0, 0), (240, 220, 120)); item = "volute"
    elif key == "chain":
        V.sky(d); V.clouds(d, t, 4)
        img.paste(coast(img, t, 0, 9.0)); d = ImageDraw.Draw(img)
        ships(img, t, 0, ((-3.8, 15), (0.6, 17), (3.8, 16)), 2.4)
        for wx, wz, k in ((-3.0, 7, "tent"), (3.0, 7.5, "tent2"), (-3.9, 4.5, "palm"), (3.9, 4.8, "palm")): billboard(img, k, wx, wz, 0, {"palm": 2.6}.get(k, 1.1))
        ev = billboard(img, "envoy", -1.5, 3.6, 0, 1.7); ag = billboard(img, "agu", 0.1, 4.2, 0, 1.7, flip=True); ct = billboard(img, "cort0", 1.6, 3.8, 0, 1.7, flip=True)
        d = ImageDraw.Draw(img)
        if li == 0:
            lab(d, ev, "AZTEC ENVOY", (255, 255, 255), (20, 100, 100)); lab(d, ct, "CORTES", dy=-2)
            under(d, ag, "JERONIMO DE AGUILAR", (0, 0, 0), (240, 220, 120)); item = None
            if p > 0.5: V.bubble(d, "NO NAHUATL!", 135, 70, F8)
        else:
            d.rectangle((V.SAFE, 62, LW - V.SAFE, 122), fill=(0, 0, 0)); d.rectangle((V.SAFE, 62, LW - V.SAFE, 122), outline=(240, 220, 120))
            d.text((135, 72), "TRANSLATION CHAIN", font=F8, fill=(240, 220, 120), anchor="mm")
            rows = [("NAHUATL > MAYA", "ME", (120, 230, 120)), ("MAYA > SPANISH", "AGUILAR", (120, 190, 250))]
            for k, (a, b, col) in enumerate(rows):
                if p > 0.25 + k * 0.3: d.text((V.SAFE + 6, 88 + k * 14), a, font=F8, fill=(255, 255, 255)); d.text((LW - V.SAFE - 6, 88 + k * 14), b, font=F8, fill=col, anchor="ra")
            under(d, ev, "NAHUATL", (255, 255, 255), (20, 100, 100)); under(d, ct, "SPANISH", (255, 255, 255), (120, 20, 20))
            item = "volute"
    elif key == "spanish":
        camz = lt * 0.3; bob = math.sin(t * 7) * 1.2
        V.sky(d); V.clouds(d, t, 3); volcanoes(d)
        img.paste(V.floor(img, camz, 0, (150, 140, 90), (136, 126, 80), 0.6, (190, 200, 210), 20)); d = ImageDraw.Draw(img)
        for k in range(8): billboard(img, "palm" if k % 3 else "hut", (-1) ** k * (2.8 + k % 3 * 0.6), 3 + k * 1.6, camz, 2.4 if k % 3 else 1.3)
        ct = billboard(img, f"cort{int(t * 3) % 2}", 1.1, 3.4 + camz, camz, 1.7, flip=True)
        sl = [billboard(img, k, wx, wz + camz, camz, 1.7, flip=wx > 0) for k, wx, wz in (("esp0", -1.0, 5.2), ("horse", 0.3, 6.4), ("warO0", -1.6, 7.4), ("esp1", 1.4, 7.8))]
        d = ImageDraw.Draw(img)
        if li == 0:
            lab(d, ct, "CORTES", dy=-2); V.tag(d, "LANGUAGE 3: SPANISH", 135, 262, F8, (0, 0, 0), (240, 220, 120))
            if p > 0.55: V.bubble(d, "ADVICE: BE CAREFUL", 135, 70, F8)
        else:
            lab(d, ct, "CORTES", dy=-2); lab(d, sl[2], "NATIVE ALLY", (255, 255, 255), (0, 0, 0))
            if p > 0.45: V.bubble(d, "MALINCHE!", 120, 70, F8)
            V.tag(d, "SOLDIER BERNAL DIAZ", 135, 248, F8, (255, 255, 255), (120, 20, 20)); V.tag(d, "WROTE IT", 135, 262, F8, (255, 255, 255), (120, 20, 20))
        item = "volute"
    elif key == "meeting":
        V.sky(d); V.clouds(d, t, 3); volcanoes(d)
        w = V.water(img, t, 0); s = V.floor(img, 0, 0, STONE, STONE_D, 0.6, (150, 190, 225), 18); u, v = V.uv(0)
        img.paste(V.mix(w, s, np.abs(u) < 1.9)); d = ImageDraw.Draw(img)
        billboard(img, "tm", 0.0, 16, 0, 4.4)
        for wx, wz, k in ((-4.6, 11, "tr"), (4.6, 12, "tb"), (-3.6, 8, "canoe"), (3.4, 7, "canoe")): billboard(img, k, wx, wz, 0, {"canoe": 0.9}.get(k, 2.2))
        nb = [billboard(img, k, wx, wz, 0, 1.7) for k, wx, wz in (("calp" if "calp" in SP else "envoy", -1.6, 6.0), ("maylord", -0.8, 6.4))]
        sp = [billboard(img, k, wx, wz, 0, 1.7, flip=True) for k, wx, wz in (("esp0", 1.6, 6.0), ("esp1", 0.9, 6.4))]
        mc = billboard(img, f"moc{int(t * 2) % 2}", -0.8, 3.8, 0, 1.7); ct = billboard(img, "cort0", 0.9, 3.8, 0, 1.7, flip=True)
        d = ImageDraw.Draw(img); lab(d, mc, "MOCTEZUMA", (255, 255, 255), (20, 100, 100)); lab(d, ct, "CORTES", dy=-2)
        V.tag(d, "THE CAUSEWAY", 135, 66, F8, (255, 255, 255), (60, 60, 60))
        if li == 1 and p > 0.3: V.tag(d, "EVERY WORD THROUGH ME", 135, 262, F8, (0, 0, 0), (240, 220, 120))
        item = "volute"
    elif key == "codex":
        if li == 0:
            d.rectangle((0, 0, LW, VIEWB), fill=(70, 50, 36))
            img.paste(V.floor(img, 0, 0, (120, 84, 50), (104, 72, 42), 0.5, (50, 34, 24), 9)); d = ImageDraw.Draw(img)
            cx, cy = 135, 190
            d.rectangle((cx - 70, cy - 90, cx + 70, cy + 60), fill=(240, 232, 204), outline=K)
            for k in range(11): d.line((cx - 58, cy - 70 + k * 11, cx + (58 if k % 4 != 3 else 10), cy - 70 + k * 11), fill=(120, 100, 80))
            hl = [(cx - 58, cy - 48, cx + 14, cy - 40), (cx - 58, cy + 18, cx + 36, cy + 26)]
            for k, b in enumerate(hl):
                if p > 0.25 + k * 0.3: d.rectangle(b, outline=(220, 40, 40), width=2)
            d.ellipse((cx + 34, cy + 34, cx + 52, cy + 52), fill=(180, 30, 30), outline=K)
            V.tag(d, "LETTERS OF CORTES", 135, 66, F8, (0, 0, 0), (240, 220, 120))
            if p > 0.55: V.tag(d, "MENTIONS OF ME: 2", 135, 262, F8, (255, 255, 255), (150, 30, 30))
        else:
            d = codex_panel(img, t, p, li)
            if p > 0.4: V.tag(d, "AT THE CENTER", 135, 308, F8, (0, 0, 0), (240, 220, 120))
    elif key == "finale":
        if li == 0:
            V.sky(d); V.clouds(d, t, 3)
            img.paste(V.floor(img, 0, 0, (196, 186, 160), (178, 168, 142), 0.6, (200, 210, 220), 18)); d = ImageDraw.Draw(img)
            for wx, wz, k in ((-3.0, 8, "h0"), (3.0, 8.5, "h1"), (0.2, 11, "tr"), (-3.8, 4.5, "palm"), (3.9, 4.8, "palm")):
                billboard(img, k, wx, wz, 0, {"tr": 2.2, "palm": 2.6}.get(k, 1.0))
            cr = billboard(img, "cradle", 0.0, 2.6, 0, 0.45)
            d = ImageDraw.Draw(img); lab(d, cr, "MARTIN, BORN 1522", dy=-14)
            V.tag(d, "A CHILD OF TWO WORLDS", 135, 262, F8, (0, 0, 0), (240, 220, 120)); item = None
        elif li == 1:
            V.sky(d, (120, 70, 90), (240, 170, 110)); V.clouds(d, t, 3, col=(250, 220, 200))
            img.paste(V.floor(img, 0, 0, (160, 150, 110), (146, 136, 98), 0.6, (230, 170, 130), 16)); d = ImageDraw.Draw(img)
            for wx, wz, k in ((-2.6, 7, "h2"), (2.8, 7.5, "h0"), (-3.8, 4.5, "palm"), (3.9, 4.8, "palm"), (-0.6, 9, "cross")):
                billboard(img, k, wx, wz, 0, {"palm": 2.6, "cross": 1.6}.get(k, 1.0))
            d = ImageDraw.Draw(img); V.tag(d, "MARRIED A CONQUISTADOR", 135, 66, F8, (0, 0, 0), (240, 220, 120))
            if p > 0.5: V.tag(d, "DIED AROUND 1529", 135, 262, F8, (255, 255, 255), (60, 60, 60))
            item = "flower"
        else:
            d.rectangle((0, 0, LW, VIEWB), fill=(110, 40, 30))
            img.paste(V.floor(img, 0, 0, (150, 110, 70), (128, 92, 58), 0.5, (60, 30, 20), 9)); d = ImageDraw.Draw(img)
            for wx in (-2.2, 2.2):
                for wz in (3, 6, 9): V.pillar(d, wx, wz, 0, 0, (200, 180, 140), (150, 130, 100), 0.35, 3.2)
            m = billboard(img, f"mal{int(t * 2) % 2}", 0.0, 3.6, 0, 1.7)
            d = ImageDraw.Draw(img); lab(d, m, "MALINTZIN", dy=-12); volutes(d, m[0] + m[2] - 4, m[1] + 30, t) if m else None
            V.big_title(d, [("TRAITOR OR", K, (240, 220, 120)), ("SURVIVOR?", K, (240, 220, 120))], F16, 62)
            if p > 0.45: V.tag(d, "FOLLOW FOR MORE HISTORY", 135, 262, F8, (255, 255, 255), (200, 30, 30))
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
    V.hud(img, st, F8, FACE, "LANGUAGES")
    d = ImageDraw.Draw(img); y0 = 408; d.rectangle((160, y0 + 20, 180, y0 + 36), fill=(44, 40, 38))  # speech-scroll icon instead of coins
    volutes(d, 170, y0 + 34, 0.35, 1, (120, 190, 250))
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
