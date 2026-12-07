"""Episode 14: The City on the Lake (Tenochtitlan), told in first person by Moctezuma II.
First short in the new format (Jorge, Dec 2026): first-person retro-game view like the long-form episodes,
adapted to 9:16 (fpsv.py), with a Doom-style HUD, MOBA-style top-down maps, objectives and 8-bit sound effects.
Narration: piper en-us-ryan-high (the channel voice), first person.
python3 build_ep14.py check | durs | asr | (no arg: render)"""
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
OUT = f"{D}/out_ep14"; os.makedirs(OUT, exist_ok=True)
FINAL = f"{D}/ep14_the_city_on_the_lake_EN.mp4"
CHECK = "check" in sys.argv

# ---------------- story: (spoken, caption, HUD events) ----------------
STORY = [
 dict(key="title", year="1519", place="TENOCHTITLAN", obj="RULE THE CITY ON THE LAKE", lines=[
  ("The city on the lake. {Tenochtitlan}, and its ruler, {Moctezuma}.", "The City on the Lake: Tenochtitlan and its ruler, Moctezuma", {}),
  ("My name is {Moctezuma}. My city stood in the middle of a lake, and it had more people than any city in Spain.",
   "My name is Moctezuma. My city stood in the middle of a lake, and it had more people than any city in Spain.", {})]),
 dict(key="sign", year="C. 1325", place="LAKE TEXCOCO", obj="FIND THE SIGN", lines=[
  ("Legend says our god, {Huitzilopochtli}, promised my ancestors a sign. An eagle on a cactus, eating a snake.",
   "Legend says our god, Huitzilopochtli, promised my ancestors a sign: an eagle on a cactus, eating a snake.", {}),
  ("Around thirteen twenty-five, they found it, on a swampy island in Lake {Texcoco}. There, they built.",
   "Around 1325, they found it on a swampy island in Lake Texcoco. There, they built.", {"done": True})]),
 dict(key="chinampa", year="1400S", place="TENOCHTITLAN", obj="MAKE LAND FROM WATER", lines=[
  ("Land was scarce, so we made it. We fenced plots in the shallow lake, piled up mud, and planted willows to hold it.",
   "Land was scarce, so we made it. We fenced plots in the shallow lake, piled up mud, and planted willows to hold it.", {}),
  ("On these gardens, the {chinampas}, we grew maize, beans and flowers.", "On these gardens, the chinampas, we grew maize, beans and flowers.", {"done": True})]),
 dict(key="water", year="1400S", place="TENOCHTITLAN", obj="LINK THE ISLAND", lines=[
  ("Stone causeways tied the island to the shore, with bridges we could lift away.", "Stone causeways tied the island to the shore, with bridges we could lift away.", {}),
  ("Fresh water came from {Chapultepec}, in a stone aqueduct with two channels. One could be cleaned, while the other flowed.",
   "Fresh water came from Chapultepec in a stone aqueduct with two channels. One could be cleaned while the other flowed.", {"obj": "BRING FRESH WATER", "done": True})]),
 dict(key="alliance", year="1428", place="VALLEY OF MEXICO", obj="FORM AN ALLIANCE", lines=[
  ("In fourteen twenty-eight, we joined {Texcoco} and {Tlacopan}. The Triple Alliance.", "In 1428, we joined Texcoco and Tlacopan: the Triple Alliance.", {"done": True}),
  ("Conquered cities kept their rulers, as long as they paid tribute.", "Conquered cities kept their rulers, as long as they paid tribute.", {"obj": "COLLECT TRIBUTE", "done": False})]),
 dict(key="tribute", year="1502-1519", place="TENOCHTITLAN", obj="COLLECT TRIBUTE", lines=[
  ("Tribute flowed in, from thirty-eight provinces. Cloth, feathers, jade, warrior costumes.", "Tribute flowed in from 38 provinces: cloth, feathers, jade, warrior costumes.", {"gold": 38}),
  ("And even baskets, of dried chili peppers.", "And even baskets of dried chili peppers.", {"done": True})]),
 dict(key="market", year="1519", place="TLATELOLCO", obj="VISIT THE GREAT MARKET", lines=[
  ("At our great market in {Tlatelolco}, a Spanish captain wrote, more than sixty thousand people traded every day.",
   "At our great market in Tlatelolco, a Spanish captain wrote, more than 60,000 people traded every day.", {}),
  ("That captain, {Cortés}, wrote that my city was as large as Seville. It was far larger.",
   "That captain, Cortés, wrote that my city was as large as Seville. It was far larger.", {"done": True})]),
 dict(key="finale", year="1519", place="TENOCHTITLAN", obj="CITY COMPLETE", lines=[
  ("Over two hundred thousand people. Temples, canals and gardens, all built on a lake.", "Over 200,000 people. Temples, canals and gardens, all built on a lake.", {"done": True}),
  ("This was {Tenochtitlan}. The city on the lake.", "This was Tenochtitlan, the city on the lake.", {"done": True})]),
]

# ---------------- narration: piper ryan-high, names as raw IPA with English-trained phonemes ----------------
IPA = {"Tenochtitlan": "tɛnˌoʊtʃtiːtlˈɑːn", "Moctezuma": "mˌɑktɛzˈuːmɑː", "Huitzilopochtli": "wˌiːtsiːloʊpˈoʊtʃtliː",
       "Texcoco": "tɛskˈoʊkoʊ", "Tlacopan": "tlɑːkˈoʊpɑːn", "Chapultepec": "tʃɑːˈpuːltəpɛk", "Tlatelolco": "tlɑːtɛlˈɔːlkoʊ",
       "chinampas": "tʃiːnˈɑːmpɑs", "Cortés": "kɔːɹtˈɛs"}
LS = 0.92
def tts(text, path):
    t = re.sub(r"\{([^}]+)\}", lambda m: f"[[ {IPA[m.group(1)]} ]]", text)
    subprocess.run(["python3", "-m", "piper", "-m", X["VOICE"], "-f", path, "--length_scale", str(LS), "--sentence_silence", "0.2"],
                   input=t.encode(), check=True, capture_output=True)

# ---------------- sprites ----------------
TURQ = (40, 170, 170); TURQ_D = (24, 120, 124)
def moctezuma(step=0):  # huey tlatoani: turquoise diadem (xiuhuitzolli), turquoise cloak, gold ear spools, quetzal plumes
    im = X["maya"](step, None, True).copy(); d = ImageDraw.Draw(im)
    d.polygon([(10, 36), (42, 36), (44, 70), (8, 70)], fill=TURQ); d.polygon([(30, 36), (42, 36), (44, 70), (32, 70)], fill=TURQ_D)  # cloak
    for y in (44, 54, 64): d.line([(10, y), (43, y)], fill=(230, 230, 220))
    R(d, (20, 36, 32, 48), COTTON); R(d, (23, 38, 29, 41), GOLD)  # tied knot and pendant
    face(d, MAYA_SK, MAYA_SKD); R(d, (17, 13, 35, 19), HAIR); R(d, (16, 19, 19, 30), HAIR); R(d, (33, 19, 36, 30), HAIR)
    d.polygon([(16, 17), (36, 17), (34, 10), (26, 2), (18, 10)], fill=TURQ); d.line([(18, 10), (34, 10)], fill=TURQ_D)  # diadem
    R(d, (14, 22, 17, 27), GOLD); R(d, (35, 22, 38, 27), GOLD); R(d, (24, 32, 28, 34), GOLD)  # ear spools, lip plug
    for k, x in enumerate((12, 18, 34, 40)): d.line([(26, 8), (x, -2 if k in (1, 2) else 2)], fill=QUETZ, width=3)
    return outline(im)
def calpixque():  # tribute steward with a staff and a fan
    im = X["maya"](0, None).copy(); d = ImageDraw.Draw(im)
    R(d, (16, 36, 36, 63), (200, 180, 120)); R(d, (16, 58, 36, 61), (120, 60, 40)); d.line([(42, 20), (42, 78)], fill=BROWN, width=2)
    d.ellipse((38, 10, 48, 22), fill=QUETZ, outline=K)
    return outline(im)
def mexica_woman():
    return SP["wife"]
SP.update({"moc0": moctezuma(0), "moc1": moctezuma(1), "calp": calpixque()})
FACE = SP["moc0"].crop((12, 0, 40, 38)).resize((28, 38), Image.NEAREST)

def _img(w, h): return Image.new("RGBA", (w, h), (0, 0, 0, 0))
STONE, STONE_D, STONE_L = (214, 204, 176), (170, 160, 134), (236, 228, 204)
def templo_mayor():  # twin-shrine pyramid: red shrine (Huitzilopochtli) and blue shrine (Tlaloc)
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
def house(k=0):  # white adobe house with flat roof
    im = _img(60, 36); d = ImageDraw.Draw(im); col = [(236, 230, 214), (226, 210, 180), (240, 236, 226)][k % 3]
    d.rectangle((0, 8, 59, 35), fill=col, outline=K); d.rectangle((0, 4, 59, 9), fill=(190, 170, 130), outline=K); d.rectangle((24, 18, 34, 35), fill=K)
    d.rectangle((44, 16, 52, 23), fill=(60, 60, 70))
    return im
def canoe(who="maytr", k=0):
    im = _img(64, 50); sp = SP[who].crop((0, 0, 52, 60)).resize((26, 30), Image.NEAREST); im.alpha_composite(sp, (19, 6)); d = ImageDraw.Draw(im)
    d.polygon([(0, 34), (63, 34), (56, 46), (7, 46)], fill=(120, 74, 38), outline=K); d.line([(2, 35), (61, 35)], fill=(160, 110, 60))
    d.line([(40, 14), (50, 46)], fill=BROWN_D, width=2)
    return im
def willow():
    im = _img(48, 80); d = ImageDraw.Draw(im); d.rectangle((21, 36, 26, 79), fill=(110, 80, 50), outline=K)
    d.ellipse((4, 4, 44, 46), fill=(90, 150, 70), outline=K)
    for x in range(6, 44, 4): d.line([(x, 20), (x + 1, 56 - abs(x - 24) // 2)], fill=(110, 170, 80))
    return im
def nopal_eagle(snake=True):
    im = _img(70, 96); d = ImageDraw.Draw(im)
    d.polygon([(4, 95), (66, 95), (58, 80), (12, 80)], fill=(130, 120, 110), outline=K)  # rock
    for (x, y, w, h) in ((26, 56, 18, 26), (14, 44, 16, 20), (40, 42, 16, 20), (28, 34, 14, 18)):
        d.ellipse((x, y, x + w, y + h), fill=(70, 140, 70), outline=K); d.point((x + w // 2, y + h // 2), fill=(240, 220, 120))
    d.ellipse((46, 40, 52, 46), fill=(200, 40, 80))  # tuna fruit
    # eagle: brown body, open wings, white-gold head
    d.polygon([(34, 34), (4, 8), (12, 4), (34, 22)], fill=(110, 70, 36), outline=K); d.polygon([(36, 34), (66, 8), (58, 4), (36, 22)], fill=(110, 70, 36), outline=K)
    d.ellipse((26, 16, 44, 38), fill=(130, 84, 44), outline=K); d.ellipse((30, 6, 42, 18), fill=(200, 160, 80), outline=K)
    d.polygon([(41, 11), (48, 13), (41, 15)], fill=(240, 200, 40)); d.point((38, 10), fill=K)
    if snake:
        for k in range(10): d.rectangle((44 + k * 2, 14 + int(math.sin(k) * 3), 46 + k * 2, 16 + int(math.sin(k) * 3)), fill=(60, 160, 60))
    return outline(im)
def reeds():
    im = _img(30, 40); d = ImageDraw.Draw(im)
    for k in range(8): x = 3 + k * 3.5; d.line([(x, 39), (x + (k % 3 - 1) * 3, 6 + (k * 7) % 12)], fill=(100, 140, 60), width=1)
    for k in (1, 4, 6): d.rectangle((3 + k * 3.5 - 1, 6 + (k * 7) % 12, 3 + k * 3.5 + 1, 12 + (k * 7) % 12), fill=(120, 80, 40))
    return im
def post():
    im = _img(8, 40); d = ImageDraw.Draw(im); d.rectangle((1, 0, 6, 39), fill=(120, 84, 44), outline=K); return im
def mud():
    im = _img(70, 22); d = ImageDraw.Draw(im); d.polygon([(0, 21), (10, 6), (30, 0), (54, 4), (69, 21)], fill=(110, 82, 54), outline=K)
    for k in range(6): d.point((10 + k * 9, 10 + k % 3 * 3), fill=(80, 60, 40))
    return im
def maize():
    im = _img(20, 48); d = ImageDraw.Draw(im); d.line([(10, 47), (10, 4)], fill=(90, 150, 60), width=2)
    for k, y in enumerate(range(12, 44, 7)): d.line([(10, y), (2 if k % 2 else 18, y - 6)], fill=(110, 170, 70), width=2)
    d.ellipse((11, 18, 16, 30), fill=(240, 210, 80), outline=K); d.line([(10, 4), (6, 0)], fill=(220, 200, 120))
    return im
def flowers():
    im = _img(26, 18); d = ImageDraw.Draw(im)
    for k, col in enumerate(((240, 150, 40), (240, 210, 60), (230, 80, 120), (240, 150, 40))):
        x = 3 + k * 6; d.line([(x + 2, 17), (x + 2, 8)], fill=(80, 140, 60)); d.ellipse((x, 3 + k % 2 * 3, x + 5, 8 + k % 2 * 3), fill=col)
    return im
def stall(col):
    im = _img(56, 44); d = ImageDraw.Draw(im)
    d.rectangle((4, 10, 7, 43), fill=(110, 80, 50)); d.rectangle((48, 10, 51, 43), fill=(110, 80, 50))
    d.polygon([(0, 12), (8, 0), (48, 0), (56, 12)], fill=col, outline=K)
    for x in range(8, 48, 8): d.line([(x, 1), (x - 2, 11)], fill=(240, 236, 220))
    d.rectangle((2, 30, 54, 36), fill=(160, 120, 70), outline=K)
    for k in range(6): d.ellipse((6 + k * 8, 24, 12 + k * 8, 30), fill=[(240, 210, 80), (200, 40, 40), (110, 70, 40), (90, 150, 60)][k % 4], outline=K)
    return im
def cloth():
    im = _img(40, 32); d = ImageDraw.Draw(im)
    for k in range(4):
        y = 24 - k * 7; d.rectangle((2 + k, y, 37 - k, y + 7), fill=COTTON, outline=K); d.line([(4 + k, y + 3), (35 - k, y + 3)], fill=[(190, 40, 40), (40, 90, 170)][k % 2])
    return im
def feathers():
    im = _img(30, 46); d = ImageDraw.Draw(im)
    for k in range(5): d.line([(15, 45), (3 + k * 6, 2 + abs(k - 2) * 4)], fill=[QUETZ, (60, 190, 120), QUETZ, (200, 60, 50), QUETZ][k], width=4)
    d.rectangle((11, 36, 19, 45), fill=(200, 160, 80), outline=K)
    return im
def jade():
    im = _img(34, 26); d = ImageDraw.Draw(im); d.arc((2, -14, 32, 22), 20, 160, fill=(200, 190, 160), width=1)
    for k in range(7): a = math.radians(25 + k * 22); x = 17 + math.cos(a) * 15; y = 4 + math.sin(a) * 18; d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(60, 170, 110), outline=K)
    return im
def jaguar_suit():
    im = _img(30, 56); d = ImageDraw.Draw(im); d.line([(15, 55), (15, 44)], fill=BROWN, width=2); d.rectangle((6, 54, 24, 55), fill=BROWN)
    d.rectangle((5, 16, 25, 44), fill=(220, 170, 60), outline=K); d.ellipse((5, 0, 25, 18), fill=(220, 170, 60), outline=K)
    d.rectangle((9, 8, 21, 12), fill=K)
    for (x, y) in ((8, 20), (16, 26), (11, 33), (19, 38), (20, 19), (9, 40)): d.ellipse((x, y, x + 3, y + 3), fill=K)
    return im
def chili_basket():
    im = _img(36, 26); d = ImageDraw.Draw(im); d.polygon([(2, 8), (33, 8), (29, 25), (6, 25)], fill=(190, 150, 90), outline=K)
    for y in (12, 17, 21): d.line([(5, y), (31, y)], fill=(150, 110, 60))
    for k in range(7): x = 4 + k * 4; d.polygon([(x, 8), (x + 3, 0 + k % 3), (x + 5, 8)], fill=(200, 40, 30), outline=K)
    return im
def volcanoes(d, col=(110, 120, 150)):
    for cx, h, w in ((70, 46, 70), (190, 36, 80)):
        d.polygon([(cx - w, HOR + 1), (cx - 10, HOR - h), (cx + 10, HOR - h), (cx + w, HOR + 1)], fill=col)
        d.polygon([(cx - 18, HOR - h + 10), (cx - 10, HOR - h), (cx + 10, HOR - h), (cx + 18, HOR - h + 10)], fill=(240, 240, 246))
P = dict(tm=templo_mayor(), tr=small_temple(), tb=small_temple((40, 90, 170)), h0=house(0), h1=house(1), h2=house(2), canoe=canoe(), canoe2=canoe("may0"),
         willow=willow(), eagle=nopal_eagle(), reeds=reeds(), post=post(), mud=mud(), maize=maize(), flowers=flowers(),
         st0=stall((190, 50, 40)), st1=stall((40, 120, 170)), st2=stall((220, 170, 50)), cloth=cloth(), feathers=feathers(), jade=jade(),
         suit=jaguar_suit(), chili=chili_basket())

# ---------------- first-person hands (Moctezuma: turquoise cloak, gold bracelets) ----------------
def hands(d, bob, item=None, t=0.0):
    for s, x in ((-1, 52), (1, 218)):
        y = 292 + bob
        if item is None and s == -1: continue
        d.polygon([(x - 24, VIEWB), (x + 24, VIEWB), (x + 16 * s + 4, y + 18), (x - 12, y + 20)], fill=V_TURQ)
        d.rectangle((x - 13, y + 12, x + 15, y + 18), fill=GOLD); d.rectangle((x - 11, y - 4, x + 13, y + 12), fill=MAYA_SK)
        for k in range(4): d.rectangle((x - 11 + k * 6, y - 10, x - 7 + k * 6, y - 2), fill=MAYA_SK)
        d.line((x - 11, y + 12, x + 13, y + 12), fill=MAYA_SKD)
    if item == "fan":  # quetzal feather fan in the right hand
        x, y = 218, 292 + bob; cx, cy = x - 4, y - 40; d.line((x, y - 4, cx, cy), fill=BROWN, width=3)
        d.pieslice((cx - 30, cy - 30, cx + 30, cy + 30), 180, 360, fill=QUETZ, outline=K)
        for k in range(9): a = math.radians(180 + k * 22.5); d.line((cx, cy, cx + math.cos(a) * 29, cy + math.sin(a) * 29), fill=(60, 190, 120), width=1)
        d.pieslice((cx - 16, cy - 16, cx + 16, cy + 16), 180, 360, fill=(200, 40, 40), outline=K); d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=GOLD, outline=K)
    if item == "coa":  # digging stick
        x, y = 218, 292 + bob; d.line((x + 4, y + 10, x - 50, y - 70), fill=(130, 90, 50), width=4); d.polygon([(x - 50, y - 70), (x - 60, y - 84), (x - 46, y - 76)], fill=(150, 110, 60))
V_TURQ = TURQ

# ---------------- environments ----------------
def city_floor(img, camz, camx=0.0, canal_u=None):
    a = V.floor(img, camz, camx, c1=(196, 186, 160), c2=(178, 168, 142), tile=0.6, fog=(200, 210, 220), fogd=18)
    if canal_u is None: return a
    w = V.water(img, 0, camz); u, v = V.uv(camz, camx)
    return V.mix(a, w, np.abs(np.abs(u) - canal_u) < 0.45)
def lake(img, t, camz, dusk=False):
    return V.water(img, t, camz, fog=(230, 170, 120) if dusk else (150, 190, 225))
def billboard(img, key, wx, wz, camz=0.0, height=1.7, flip=False, ground=0.0, camx=0.0):
    sp = P[key] if key in P else SP[key]
    return V.billboard(img, sp, wx, wz, camx, camz, height, flip, ground)
def lab(d, box, text, fg=(0, 0, 0), bg=(240, 220, 120), dy=-12):
    if box: x, y, w, h = box; V.tag(d, text, x + w / 2, max(58, y + dy), F8, fg, bg)
def people(img, d, t, camz, spots, labels=()):
    out = []
    for k, (key, wx, wz) in enumerate(spots):
        step = int(t * 3 + k) % 2; key2 = key.replace("#", str(step))
        out.append(billboard(img, key2, wx, wz, camz, 1.7, flip=wx > 0))
    return out

def lake_map(img, t, p, mode):
    """MOBA-style top-down map of Lake Texcoco (schematic shoreline)."""
    lon0, lon1, lat0, lat1 = -99.26, -98.82, 19.20, 19.72; W, H = LW, VIEWB
    Pp = lambda lon, lat: ((lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); n = _NOISE[(yy.astype(int) * 3) % 256, (xx.astype(int) * 2) % 256]
    land = np.zeros((H, W, 3), np.float32) + np.array([96, 136, 72], np.float32)
    land = np.where((n > 0.82)[..., None], land * 0.72, land); land = np.where((n > 0.965)[..., None], np.array([40, 84, 40], np.float32), land)
    base = Image.fromarray(land.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(base)
    LAKE = [(-99.21, 19.70), (-99.10, 19.71), (-99.00, 19.66), (-98.93, 19.58), (-98.91, 19.48), (-98.97, 19.40), (-99.05, 19.32), (-99.11, 19.27),
            (-99.18, 19.29), (-99.21, 19.37), (-99.21, 19.50), (-99.23, 19.60)]
    pts = [Pp(*q) for q in LAKE]; d.polygon(pts, fill=(30, 74, 132)); d.line(pts + [pts[0]], fill=(214, 200, 150), width=2)
    for k in range(40):  # ripples
        r = random.Random(k); x = r.uniform(70, 220); y = r.uniform(40, 300); x = x + (t * 6 + k * 13) % 20
        if base.getpixel((int(min(W - 1, x)), int(y)))[:3] == (30, 74, 132): d.line((x, y, x + 5, y), fill=(90, 140, 196))
    TEN = (-99.133, 19.435); TLA = (-99.19, 19.46); TEX = (-98.88, 19.51); CHA = (-99.19, 19.42)
    tx, ty = Pp(*TEN)
    show_city = mode != "found" or p > 0.55
    if show_city:
        isl = [(tx - 10, ty - 12), (tx + 9, ty - 13), (tx + 11, ty + 9), (tx - 8, ty + 12)]
        d.polygon(isl, fill=(196, 186, 160), outline=(214, 200, 150))
        for k in range(6): r = random.Random(k); hx, hy = tx + r.uniform(-7, 5), ty + r.uniform(-9, 7); d.rectangle((hx, hy, hx + 3, hy + 2), fill=(236, 230, 214))
        d.rectangle((tx - 2, ty - 3, tx + 3, ty + 2), fill=(180, 40, 36), outline=K)
    else:
        d.ellipse((tx - 5, ty - 4, tx + 5, ty + 4), fill=(110, 140, 80), outline=(214, 200, 150))
    def unit(x, y, name, col=(80, 240, 80), boat=True):
        if boat: d.ellipse((x - 6, y - 3, x + 6, y + 3), fill=(120, 80, 40), outline=K)
        else: d.rectangle((x - 3, y - 4, x + 3, y + 3), fill=(220, 200, 160), outline=K)
        d.ellipse((x - 10, y - 7, x + 10, y + 7), outline=col); d.rectangle((x - 9, y - 13, x + 9, y - 11), fill=K); d.rectangle((x - 8, y - 12, x + 8, y - 12), fill=col)
        if name: d.text((x, y - 21), name, font=F8, fill=(255, 255, 255), anchor="mm", stroke_width=1, stroke_fill=K)
    def city(lon, lat, name, col=(240, 220, 120), above=False, dx=0):
        x, y = Pp(lon, lat); d.rectangle((x - 3, y - 3, x + 3, y + 3), fill=col, outline=K)
        w = d.textlength(name, font=F8); lx = min(max(x + dx, w / 2 + V.SAFE + 2), W - V.SAFE - 2 - w / 2)
        d.text((lx, y + (-12 if above else 12)), name, font=F8, fill=col, anchor="mm", stroke_width=1, stroke_fill=K)
    if mode == "found":
        a = min(1, p * 1.6); x0, y0 = Pp(-99.215, 19.39); ux, uy = x0 + (tx - x0) * a, y0 + (ty - y0) * a
        for k in range(0, int(math.hypot(tx - x0, ty - y0)), 6):
            s = k / math.hypot(tx - x0, ty - y0); d.point((x0 + (tx - x0) * s, y0 + (ty - y0) * s), fill=(120, 240, 120))
        unit(ux, uy, "MEXICA")
        if show_city: city(*TEN, "TENOCHTITLAN", dx=12); city(-99.133, 19.38, "C. 1325", (255, 255, 255))
        V.tag(d, "LAKE TEXCOCO", 160, 70, F8, (255, 255, 255), (20, 50, 100))
    elif mode == "aqueduct":
        for end in ((-99.12, 19.49), TLA, (-99.10, 19.36)):  # three causeways
            ex, ey = Pp(*end); d.line((tx, ty, ex, ey), fill=(214, 204, 176), width=3)
        cx_, cy_ = Pp(*CHA); a = min(1, p * 1.5)
        for off in (-2, 2):  # two channels
            d.line((cx_, cy_ + off, cx_ + (tx - cx_) * a, cy_ + (ty - cy_) * a + off), fill=(150, 140, 120), width=2)
        k = int(t * 3) % 2  # one channel cleaned while the other flows
        for s in np.arange((t * 0.8) % 0.1, a, 0.1):
            off = 2 if k else -2; d.point((cx_ + (tx - cx_) * s, cy_ + (ty - cy_) * s + off), fill=(150, 220, 255))
        city(*CHA, "CHAPULTEPEC", dx=-4); city(*TEN, "TENOCHTITLAN", above=True, dx=10)
        if p > 0.5: V.tag(d, "2 CHANNELS", 150, 250, F8, (255, 255, 255), (20, 50, 100))
        V.tag(d, "CAUSEWAYS", tx + 50, ty - 50, F8, (0, 0, 0), (214, 204, 176))
    elif mode == "alliance":
        pts3 = [Pp(*TEN), Pp(*TEX), Pp(*TLA)]; a = min(1, p * 1.4)
        for i in range(3):
            (x0, y0), (x1, y1) = pts3[i], pts3[(i + 1) % 3]; L = math.hypot(x1 - x0, y1 - y0)
            for s in range(0, int(L * a), 4): d.point((x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L), fill=(240, 220, 120))
        city(*TEN, "TENOCHTITLAN", dx=14); city(*TEX, "TEXCOCO", above=True); city(*TLA, "TLACOPAN", above=True)
        V.big_title(d, [("TRIPLE ALLIANCE", K, (240, 220, 120))], F8, 66) if False else V.tag(d, "TRIPLE ALLIANCE  1428", 135, 66, F8)
    img.paste(base, (0, 0))
_NOISE = np.random.default_rng(3).random((256, 256)).astype(np.float32)

def scene(si, li, img, t, p, lt):
    """draws the world for one frame; returns (draw, bob, hand item)."""
    S = STORY[si]; key = S["key"]; d = ImageDraw.Draw(img); bob = 0.0; item = None
    if key == "title":
        camz = 0 if li == 0 else min(2.5, lt * 0.35); bob = math.sin(t * 7) * 1.2 if li == 1 and camz < 2.5 else 0
        V.sky(d); V.clouds(d, t, 4); volcanoes(d)
        img.paste(city_floor(img, camz, canal_u=2.6)); d = ImageDraw.Draw(img)
        for wx, wz, k in ((-4.5, 12, "tb"), (4.5, 13, "tr"), (-2.2, 6, "h0"), (2.4, 6.5, "h1")):
            billboard(img, k, wx, wz, camz, 2.6 if k[0] == "t" else 1.3)
        tm = billboard(img, "tm", 0, 10, camz, 5.2)
        for kk, (wx, wz) in enumerate(((-1.2, 4.5), (1.4, 5.5), (-0.4, 7))): billboard(img, ["maytr", "wife", "may0"][kk], wx, wz, camz, 1.7)
        billboard(img, "canoe", -2.6, 5 + math.sin(t) * 0.3, camz, 0.9, ground=-0.1); billboard(img, "canoe2", 2.6, 8 - t * 0.2, camz, 0.9, ground=-0.1)
        d = ImageDraw.Draw(img)
        if li == 0:
            img.alpha_composite(Image.new("RGBA", img.size, (0, 0, 0, 150))); d = ImageDraw.Draw(img); d.fontmode = "1"
            V.big_title(d, [("THE CITY", K, (240, 220, 120)), ("ON THE LAKE", K, (240, 220, 120))], F16, 66)
            V.tag(d, "1325-1519", 135, 118, F8, (255, 255, 255), (120, 20, 20))
            s = SP[f"moc{int(t * 2) % 2}"].resize((104, 168), Image.NEAREST); img.alpha_composite(s, (83, 150))
            V.tag(d, "MOCTEZUMA II", 135, 322, F8)
        else:
            lab(d, tm, "TEMPLO MAYOR"); item = "fan"
    elif key == "sign":
        if li == 0:
            V.sky(d, (220, 150, 90), (250, 210, 150)); V.clouds(d, t, 3, col=(250, 230, 200)); volcanoes(d, (150, 120, 120))
            w = lake(img, t, 0, True); u, v = V.uv(0)
            img.paste(V.mix(w, V.floor(img, 0, 0, (110, 130, 70), (96, 116, 60), 0.5, (200, 170, 130), 14), (v < 6.5) & (np.abs(u) < 3.2 - v * 0.2))); d = ImageDraw.Draw(img)
            for wx, wz in ((-2.6, 3), (2.4, 3.4), (-1.6, 5), (1.8, 5.5), (-3.4, 6), (3.0, 2.4)): billboard(img, "reeds", wx, wz, 0, 0.9)
            e = billboard(img, "eagle", 0, 4.2 - min(1.2, lt * 0.2), 0, 2.4)
            m = [billboard(img, k, wx, wz, 0, 1.7, flip=wx > 0) for k, wx, wz in (("maytr", -1.6, 2.4), ("wife", 1.7, 2.6))]
            d = ImageDraw.Draw(img)
            if p > 0.45: lab(d, e, "THE SIGN", dy=-14)
            lab(d, m[0], "MEXICA", (255, 255, 255), (0, 0, 0))
        else:
            lake_map(img, t, p, "found")
    elif key == "chinampa":
        camz = lt * 0.25
        V.sky(d); V.clouds(d, t, 4); volcanoes(d)
        w = lake(img, t, camz); u, v = V.uv(camz)
        if li == 0:
            plot = (np.abs(u - 0.2) < 1.3) & (v > 2.5 + camz) & (v < 6 + camz); built = min(1, p * 1.4)
            land = V.floor(img, camz, 0, (110, 82, 54), (96, 70, 46), 0.4, (180, 190, 200), 14)
            img.paste(V.mix(w, land, plot & (v < 2.5 + camz + 3.5 * built))); d = ImageDraw.Draw(img)
            for wz in (2.5, 4.2, 6.0):
                for wx in (-1.1, 1.5): billboard(img, "post", wx, wz, camz, 0.7, ground=-0.1)
            wl = billboard(img, "willow", -2.0, 5.6, camz, 2.4) if p > 0.6 else None
            billboard(img, "willow", 2.3, 6.0, camz, 2.4) if p > 0.75 else None
            mdb = billboard(img, "mud", 0.3, 3.6, camz, 0.4)
            ws = [billboard(img, "maytr" if k else "may0", wx, wz, camz, 1.7, flip=wx > 0) for k, (wx, wz) in enumerate(((-0.6, 3.3), (1.0, 4.4)))]
            billboard(img, "canoe", -2.8, 4 + math.sin(t) * 0.2, camz, 0.9, ground=-0.1)
            d = ImageDraw.Draw(img); lab(d, mdb, "MUD", dy=-10)
            if p > 0.25: lab(d, ws[1], "CHINAMPA", dy=-12)
            if wl: lab(d, wl, "WILLOW", dy=-10)
            item = "coa"
        else:
            m = ((u + 50) % 3.0) < 2.2
            land = V.floor(img, camz, 0, (98, 128, 64), (86, 116, 56), 0.4, (180, 190, 200), 16)
            img.paste(V.mix(w, land, m)); d = ImageDraw.Draw(img)
            labs = []
            for row in range(8):
                wz = 2.2 + row * 1.2
                for wx in (-2.1, -0.6, 0.9, 2.4):
                    k = ["maize", "maize", "flowers", "maize"][(row + int(wx * 3)) % 4] if row % 3 else "flowers"
                    b = billboard(img, k, wx + (row % 2) * 0.2, wz, camz, 0.9 if k == "maize" else 0.35)
                    if row == 1 and wx == -0.6: labs.append((b, "MAIZE"))
                    if row == 2 and wx == 0.9 and k == "flowers": labs.append((b, "FLOWERS"))
            billboard(img, "canoe", 2.0 + (u.max() * 0) - 0.05, 3.5 + math.sin(t) * 0.3, camz, 0.9, ground=-0.1)
            f = billboard(img, "maytr", -1.4, 3.0, camz, 1.7)
            d = ImageDraw.Draw(img)
            for b, s in labs: lab(d, b, s, dy=-10)
            lab(d, f, "FARMER", (255, 255, 255), (0, 0, 0))
            crops = ["c_maize", "c_bean"]
            for k, ck in enumerate(crops):  # pickups
                if p > 0.3 + k * 0.2:
                    ic = SP[ck].resize((36, 36), Image.NEAREST) if ck in SP else None
                    if ic: img.alpha_composite(ic, (150 + k * 50, 62)); d.text((168 + k * 50, 104), ["+MAIZE", "+BEANS"][k], font=F8, fill=(120, 230, 120), anchor="mm", stroke_width=1, stroke_fill=K)
            item = None
    elif key == "water":
        if li == 0:
            camz = lt * 0.6; bob = math.sin(t * 7) * 1.2
            V.sky(d); V.clouds(d, t, 4); volcanoes(d)
            w = lake(img, t, camz); u, v = V.uv(camz)
            road = V.floor(img, camz, 0, (200, 190, 164), (184, 174, 148), 0.5, (180, 190, 200), 18)
            wood = V.floor(img, camz, 0, (150, 100, 56), (126, 82, 44), 0.25, (180, 190, 200), 18)
            onroad = np.abs(u) < 0.9; gap = (v % 14 > 9) & (v % 14 < 10.4)
            img2 = V.mix(w, road, onroad & ~gap); img.paste(V.mix(img2, wood, onroad & gap)); d = ImageDraw.Draw(img)
            br = billboard(img, "post", -0.95, 9 + (14 * math.floor((camz + 2) / 14)) - camz + camz, camz, 0.7)
            ps = [billboard(img, k, wx, wz, camz, 1.7, flip=wx > 0) for k, wx, wz in (("maytr", -0.4, 4 + t * 0.2), ("calp", 0.5, 7 + t * 0.2), ("wife", -0.5, 10 + t * 0.2))]
            for wx, wz in ((-3.0, 6), (3.2, 9), (2.6, 4)): billboard(img, "canoe", wx, wz + math.sin(t + wx) * 0.3, camz, 0.9, ground=-0.1)
            tm = billboard(img, "tm", 0, 30, camz, 5.2)
            d = ImageDraw.Draw(img)
            V.tag(d, "CAUSEWAY", 135, 300, F8, (0, 0, 0), (214, 204, 176))
            if p > 0.35: V.tag(d, "LIFTING BRIDGE", 135, 118, F8, (255, 255, 255), (120, 70, 30))
        else:
            lake_map(img, t, p, "aqueduct")
    elif key == "alliance":
        if li == 0: lake_map(img, t, p, "alliance")
        else:
            d.rectangle((0, 0, LW, VIEWB), fill=(110, 40, 30))
            img.paste(V.floor(img, 0, 0, (150, 110, 70), (128, 92, 58), 0.5, (60, 30, 20), 9)); d = ImageDraw.Draw(img)
            for wx in (-2.2, 2.2):
                for wz in (3, 6, 9): V.pillar(d, wx, wz, 0, 0, (200, 180, 140), (150, 130, 100), 0.35, 3.2)
            d.rectangle((40, 60, 230, 74), fill=(190, 150, 60)); d.rectangle((40, 74, 230, 78), fill=(40, 90, 170))
            lr = billboard(img, "maylord", -0.6, 3.6, 0, 1.7); cp = billboard(img, "calp", 0.8, 3.2, 0, 1.7, flip=True)
            billboard(img, "cloth", -0.2, 2.6, 0, 0.45)
            d = ImageDraw.Draw(img); lab(d, lr, "LOCAL RULER"); lab(d, cp, "STEWARD", (255, 255, 255), (0, 0, 0), dy=-26)
            if p > 0.45: V.bubble(d, "WE WILL PAY", 90, 150, F8)
            item = "fan"
    elif key == "tribute":
        d.rectangle((0, 0, LW, VIEWB), fill=(120, 44, 32)); d.rectangle((0, 60, LW, 70), fill=(190, 150, 60))
        img.paste(V.floor(img, 0, 0, (160, 120, 76), (138, 100, 62), 0.5, (70, 34, 22), 9)); d = ImageDraw.Draw(img)
        items = [("cloth", -1.4, 3.0, 0.55, "CLOTH", 0.05), ("feathers", -0.45, 3.4, 0.75, "FEATHERS", 0.38), ("jade", 0.5, 3.0, 0.45, "JADE", 0.55),
                 ("suit", 1.4, 3.4, 1.2, "WARRIOR SUIT", 0.68)] if li == 0 else []
        if li == 1:
            for wx, wz, k in ((-1.4, 3.6, 0), (-0.45, 3.9, 1), (0.5, 3.6, 2), (1.4, 3.9, 3)): billboard(img, ["cloth", "feathers", "jade", "suit"][k], wx, wz, 0, [0.55, 0.75, 0.45, 1.2][k])
            for k in range(5): billboard(img, "chili", -0.9 + k * 0.45, 2.3 + (k % 2) * 0.25, 0, 0.4)
        d = ImageDraw.Draw(img); boxes = []
        for key2, wx, wz, h, name, at in items:
            if p >= at:
                drop = max(0.0, 1 - (p - at) * 8); b = billboard(img, key2, wx, wz, 0, h, ground=drop * 0.8); boxes.append((b, name))
        d = ImageDraw.Draw(img)
        for k, (b, name) in enumerate(boxes): lab(d, b, name, dy=-12 - (k % 2) * 14)
        if li == 1: V.tag(d, "CHILI PEPPERS", 135, 120, F8, (255, 255, 255), (170, 30, 20))
        V.tag(d, "38 PROVINCES", 135, 296, F8, (255, 255, 255), (0, 0, 0))
        item = "fan"
    elif key == "market":
        camz = lt * 0.3; bob = math.sin(t * 7) * 1.0
        V.sky(d); V.clouds(d, t, 4); volcanoes(d)
        img.paste(city_floor(img, camz)); d = ImageDraw.Draw(img)
        billboard(img, "tr", 0, 16, camz, 2.6)
        for k in range(6):
            for s in (-1, 1): billboard(img, f"st{(k + (s > 0)) % 3}", s * 2.4, 3 + k * 1.8, camz, 1.2, flip=s > 0)
        crowd = []
        r = random.Random(4)
        for k in range(16):
            wx = r.uniform(-1.8, 1.8); wz = r.uniform(2.6, 12); key2 = r.choice(["maytr", "wife", "may#", "mays#", "calp"])
            crowd.append((key2.replace("#", str(int(t * 3 + k) % 2)), wx + math.sin(t * 0.7 + k) * 0.15, wz))
        crowd.sort(key=lambda c: -c[2]); boxes = {}
        for key2, wx, wz in crowd: boxes[(key2, round(wx, 1))] = billboard(img, key2, wx, wz, camz, 1.7, flip=wx > 0)
        d = ImageDraw.Draw(img)
        if li == 0:
            V.tag(d, "60,000+ PEOPLE A DAY", 135, 66, F8, (0, 0, 0), (240, 220, 120))
            V.tag(d, "TLATELOLCO MARKET", 135, 300, F8, (255, 255, 255), (0, 0, 0))
        else:
            c = billboard(img, f"cort{int(t * 2) % 2}", -1.0, 3.4 + camz, camz, 1.7); d = ImageDraw.Draw(img); lab(d, c, "CORTÉS", dy=-12)
            if p <= 0.55: V.bubble(d, "AS LARGE AS SEVILLE!", 150, 70, F8)
            else:  # population bars, right of Cortés
                x0, y = 120, 96; d.rectangle((x0, y, 248, y + 80), fill=(0, 0, 0)); d.rectangle((x0, y, 248, y + 80), outline=(240, 220, 120))
                d.text((x0 + 6, y + 10), "SEVILLE", font=F8, fill=(255, 255, 255)); d.rectangle((x0 + 6, y + 22, x0 + 6 + 22, y + 30), fill=(200, 60, 50))
                d.text((x0 + 6, y + 44), "TENOCHTITLAN", font=F8, fill=(255, 255, 255)); a = min(1, (p - 0.55) * 4)
                d.rectangle((x0 + 6, y + 56, x0 + 6 + int(114 * a), y + 64), fill=(120, 230, 120)); d.text((244, y + 72), "200,000+", font=F8, fill=(120, 230, 120), anchor="rm")
        item = "fan"
    elif key == "finale":
        camz = 0
        V.sky(d, (60, 40, 90), (240, 150, 90)); volcanoes(d, (90, 70, 100))
        w = lake(img, t, 0, True); u, v = V.uv(0)
        c = V.floor(img, 0, 0, (190, 170, 140), (172, 152, 124), 0.6, (230, 170, 120), 30)
        island = v < 22; canal = (np.abs(((u + 40) % 4.0) - 2.0) < 0.35) | (np.abs((v % 5.0) - 2.5) < 0.25)
        img.paste(V.mix(w, c, island & ~canal)); d = ImageDraw.Draw(img)
        r = random.Random(7); objs = []
        for k in range(26):
            wx = r.uniform(-9, 9); wz = r.uniform(4, 21); objs.append((wz, wx, r.choice(["h0", "h1", "h2", "h0", "tr", "tb", "willow"])))
        objs.sort(reverse=True)
        for wz, wx, k in objs: billboard(img, k, wx, wz, 0, {"tr": 2.4, "tb": 2.4, "willow": 1.8}.get(k, 1.2))
        for k in range(4): billboard(img, "canoe", -6 + k * 4 + math.sin(t + k) * 0.4, 5 + k * 3.5, 0, 0.9, ground=-0.1)
        d = ImageDraw.Draw(img)
        if li == 0: V.tag(d, "200,000+ PEOPLE", 135, 66, F8)
        else:
            V.big_title(d, [("TENOCHTITLAN", K, (240, 220, 120))], F16, 70)
            if p > 0.45: V.tag(d, "FOLLOW FOR MORE HISTORY", 135, 110, F8, (255, 255, 255), (200, 30, 30))
        item = "fan"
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
    V.hud(img, st, F8, FACE, "PROVINCES")
    return img

def scene_state(si):
    st = dict(hp=100, gold=0, obj="", done=False)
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
ev_list = []; t0 = 0.0; prev = scene_state(0)
for si, S in enumerate(STORY):
    ev_list.append((t0 + 0.05, "start"))
    for li, (sp, cap, ev) in enumerate(S["lines"]):
        if ev.get("done"): ev_list.append((t0 + durs[si][li] * 0.5, "level" if si == len(STORY) - 1 and li == 0 else "heal"))
        if ev.get("gold", 0) > prev.get("gold", 0):
            for k in range(4): ev_list.append((t0 + 0.3 + k * 0.5, "coin"))
            prev["gold"] = ev["gold"]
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
