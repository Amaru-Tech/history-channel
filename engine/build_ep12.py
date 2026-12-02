import os, sys
D = os.environ.get("HC_DIR", os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else ".")
_src = open(f"{D}/build4.py").read().split("# ---------------- render ----------------")[0]
sys_argv_backup = list(sys.argv); sys.argv = [sys.argv[0]]
exec(_src)  # engine, sprites, maps, overlay, compose, music, tts from episode 1
_src5 = open(f"{D}/build5.py").read().split("# ---------------- extra sprites ----------------")[1].split("# ---------------- backgrounds ----------------")[0]
exec(_src5)  # episode 2 sprites: Taino chiefs, sleeper, Caribbean map, fort, canoe, reef
_src6 = open(f"{D}/build_ep03.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- backgrounds ----------------")[0]
exec(_src6)  # episode 3 sprites: pig, friar, sack, sugarcane, huts, church, stone house, rain
_src7 = open(f"{D}/build_ep04.py").read().split("# ---------------- extra sprites: crops and animals ----------------")[1].split("# ---------------- backgrounds ----------------")[0]
exec(_src7)  # episode 4 sprites: crop icons (c_*), cow, chicken, farmers
_src8 = open(f"{D}/build_ep05.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- backgrounds ----------------")[0]
exec(_src8)  # episode 5: Bobadilla, Ferdinand, Ovando, settlers, baskets, region_map, props (torch, clouds, gulls, town, dock...)
sys.argv = sys_argv_backup
CHECK = "check" in sys.argv
OUT = f"{D}/out_ep12"; os.makedirs(OUT, exist_ok=True)
FINAL = f"{D}/ep12_first_contact_with_the_maya_EN.mp4"

_src9 = open(f"{D}/build_ep06.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- maps ----------------")[0]
exec(_src9)  # episode 6: cacica, modern islanders, zemi, hammock, barbacoa, conuco, batey, swirl, cave props
_src9b = open(f"{D}/build_ep06.py").read().split("# ---------------- backgrounds ----------------")[-1].split("def make_bg")[0]
exec(_src9b)  # episode 6 backgrounds: beach, jungle_village, colony
_src9c = open(f"{D}/build_ep05.py").read().split("# ---------------- backgrounds ----------------")[-1].split("def make_bg")[0]
exec(_src9c)  # episode 5 backgrounds: court, room, village, cabin, jamaica_bay
_src10 = open(f"{D}/build_ep07.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- maps ----------------")[0]
exec(_src10)  # episode 7: dominicans, Diego Columbus, cleric, pulpit, nave, calendar, law book, quill, statue, malecon
_src11 = open(f"{D}/build_ep08.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- maps ----------------")[0]
exec(_src11)  # episode 8: recolor, Balboa, dog, Pedrarias, porters, barrel, deck, jungle, vines, parrots, peak, ring, coin, crane, scaffold
_src12 = open(f"{D}/build_ep09.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- maps ----------------")[0]
exec(_src12)  # episode 9: Ponce, chroniclers, old man, archers, fountain, stamp, flowers, sign, current arrows, flying arrows, well, oak, old book
_src13 = open(f"{D}/build_ep10.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- backgrounds ----------------")[0]
exec(_src13)  # episode 10: Magellan, Elcano, Charles I, Lapulapu, Visayans, Pigafetta, rat, cloves, log book, sun, Cape Verde, global poly_map (G_AMER, G_EUAS, G_AFR, G_ISL)
_src14 = open(f"{D}/build_ep11.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- maps ----------------")[0]
exec(_src14)  # episode 11: clerk, Galindez, official, mailbag, House of Trade, bullion, ledger, table, flying letter, seville_bg, river_dock

SCENES = [
 ("FIRST CONTACT", [
  ("First contact with the Maya. {Francisco Hernández de Córdoba}.", "First Contact With the Maya: Francisco Hernández de Córdoba"),
  ("In fifteen seventeen, a few Spanish ships sailed west from Cuba, and found a land of stone cities.", "In 1517, a few Spanish ships sailed west from Cuba, and found a land of stone cities.")]),
 ("WEST FROM CUBA", [
  ("In February fifteen seventeen, about a hundred and ten men left Cuba, under {Córdoba}.", "In February 1517, about 110 men left Cuba under Córdoba."),
  ("One of their pilots, {Antón de Alaminos}, had sailed with Columbus.", "One of their pilots, Antón de Alaminos, had sailed with Columbus."),
  ("Historians still debate whether they came to explore, or to capture slaves.", "Historians still debate whether they came to explore, or to capture slaves.")]),
 ("THE GREAT CAIRO", [
  ("In early March, they reached Cape {Catoche}, at the tip of the {Yucatán} Peninsula.", "In early March, they reached Cape Catoche, at the tip of the Yucatán Peninsula."),
  ("They saw a town with solid buildings, larger than anything in Cuba. They named it the Great Cairo.", "They saw a town with solid buildings, larger than anything in Cuba. They named it the Great Cairo.")]),
 ("WHAT IS THIS LAND?", [
  ("A famous legend says the Maya people answered: I don't understand you. And that became, {Yucatán}.", "A famous legend says the Maya people answered: \"I don't understand you.\" And that became Yucatán."),
  ("Historians doubt it. {Bernal Díaz}, who sailed on this voyage, said it meant, land of {yuca}, or cassava.", "Historians doubt it. Bernal Díaz, who sailed on this voyage, said it meant \"land of yuca\" (cassava).")]),
 ("THE BATTLE", [
  ("Weeks later, they landed at {Champotón}, to fill their water casks.", "Weeks later, they landed at Champotón to fill their water casks."),
  ("At dawn, a large force of Maya warriors attacked, with arrows, stones and slings.", "At dawn, a large force of Maya warriors attacked with arrows, stones and slings."),
  ("More than fifty Spaniards were killed, and {Córdoba}, was badly wounded.", "More than 50 Spaniards were killed, and Córdoba was badly wounded.")]),
 ("THE BAD FIGHT", [
  ("The survivors fled, and called it the Coast of the Bad Fight.", "The survivors fled, and called it the Coast of the Bad Fight."),
  ("{Córdoba}, made it back to Cuba, but died of his wounds soon after.", "Córdoba made it back to Cuba, but died of his wounds soon after.")]),
 ("THE SECOND VOYAGE", [
  ("Still, his report of stone cities excited the governor of Cuba, {Diego Velázquez}.", "Still, his report of stone cities excited the governor of Cuba, Diego Velázquez."),
  ("In April fifteen eighteen, he sent his relative, {Juan de Grijalva}, with four ships.", "In April 1518, he sent his relative, Juan de Grijalva, with four ships.")]),
 ("GRIJALVA'S TEETH", [
  ("{Grijalva}, also fought the Maya. He was hit by three arrows and lost two teeth.", "Grijalva also fought the Maya. He was hit by three arrows and lost two teeth."),
  ("Further west, at a river now named after him, the locals traded gold with the Spaniards.", "Further west, at a river now named after him, the locals traded gold with the Spaniards.")]),
 ("TWO WORLDS MEET", [
  ("In two voyages, Spain had found a mainland of cities, warriors and gold.", "In two voyages, Spain had found a mainland of cities, warriors and gold."),
  ("And the Maya had won the first battle.", "And the Maya had won the first battle.")]),
]

# ---------------- narration: piper ryan-high (channel voice) with raw IPA for Spanish names ----------------
import re as _re
IPA = {"Francisco Hernández de Córdoba": "fɹɑnsˈiskoʊ ɛɹnˈɑːndɛs dɛ kˈɔːɹdoʊvɑ", "Córdoba": "kˈɔːɹdoʊvɑ",
       "Antón de Alaminos": "ɐntˈoʊn dɛ ɐlɐmˈiːnoʊs", "Catoche": "kɑtˈoʊtʃeɪ", "Bernal Díaz": "bɛɹnˈɑːl dˈiːɑs",
       "Champotón": "tʃˌæmpoʊtˈoʊn", "Diego Velázquez": "diˈeɪɡoʊ vɛlˈɑːskɛs", "Juan de Grijalva": "hwˈɑːn dɛ ɡɹɪhˈælvɑ",
       "Grijalva": "ɡɹiːhˈɑlvə", "Yucatán": "jˌuːkɑtˈɑːn", "yuca": "jˈuːkɑː"}
# Jorge's review of ep 12 (v2 and v3): names must be clear first, Spanish-flavored second, and never rushed.
# Names stay inline in the sentence (synthesizing them apart garbled them), written with phonemes the English voice
# was trained on, set off by commas for a pause, and the narration runs a little slower (0.92).
# Every narrated line is checked with a speech-to-text pass (whisper small.en) before rendering.
LS = 0.92
def tts(text, path):
    t = _re.sub(r"\{([^}]+)\}", lambda m: f"[[ {IPA[m.group(1)]} ]]", text)
    subprocess.run(["python3", "-m", "piper", "-m", VOICE, "-f", path, "--length_scale", str(LS), "--sentence_silence", "0.2"],
                   input=t.encode(), check=True, capture_output=True)

if "durs" in sys.argv:
    tot = 0
    for i, (head, lines) in enumerate(SCENES):
        for li, (sp, cap) in enumerate(lines):
            p = f"{OUT}/t{i}_{li}.wav"; tts(sp, p); dd = wavdur(p) + 0.3; tot += dd; print(i, li, round(dd, 1))
    print("TOTAL", round(tot + len(SCENES) * 0.25 + 2, 1)); sys.exit()

SAFE = 44  # px on the 540 canvas (88 px in the final 1080 frame), from Jorge's review of ep 12
_label_orig = label
def label(d, text, cx, y, fg=WHITE, bg=K, font=F16):
    w = d.textlength(text, font=font); cx = min(max(cx, w / 2 + SAFE), CW - w / 2 - SAFE)
    _label_orig(d, text, cx, y, fg, bg, font)
_put_orig = put
def put(c, key, x, feet=FEET, sc=1, flip=False, alpha=1.0, crop=None, k=None):
    im = SP[key] if isinstance(key, str) else key
    if im.size == (52, 84) and not crop:  # characters stay inside the safe area
        x = min(max(x, SAFE - 6 * sc), CW - SAFE - (52 - 6) * sc)
    return _put_orig(c, key, x, feet, sc, flip, alpha, crop, k)
_bubble_orig = bubble
def bubble(d, text, cx, y, font=None):
    w = d.textlength(text, font=font or F16) + 16; cx = min(max(cx, w / 2 + SAFE), CW - w / 2 - SAFE)
    return _bubble_orig(d, text, cx, y, font) if font else _bubble_orig(d, text, cx, y)

# ---------------- extra sprites ----------------
TEAL_C = (30, 110, 120); TEAL_CD = (18, 74, 84); PURP_C = (120, 50, 130); PURP_CD = (80, 30, 90)
def cordoba_sprite(step=0):  # conquistador leader recolored: teal cape and sleeves, dark brown beard
    return recolor(SP[f"piz{step}"], {RED: TEAL_C, RED_D: TEAL_CD, tint_c(RED, 0.8): TEAL_CD, (150, 140, 132): (90, 60, 36), (150, 40, 40): (40, 50, 60)})
def grijalva_sprite(step=0):  # younger leader: purple cape, black beard
    return recolor(SP[f"piz{step}"], {RED: PURP_C, RED_D: PURP_CD, tint_c(RED, 0.8): PURP_CD, (150, 140, 132): (40, 30, 26), (150, 40, 40): (50, 40, 60)})
def wounded(im):  # red arrow-wound marks on a sprite
    im = im.copy(); d = ImageDraw.Draw(im)
    for x, y in ((22, 42), (31, 50), (14, 46)): R(d, (x, y, x + 2, y + 2), (200, 20, 20)); d.line([(x + 1, y + 1), (x - 6, y - 6)], fill=BROWN_D)
    return im
MAYA_SK = (176, 110, 70); MAYA_SKD = (140, 84, 50); COTTON = (236, 228, 206); COTTON_D = (196, 186, 160); QUETZ = (30, 150, 90)
def maya(step=0, weapon="spear", lord=False):
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im)
    xs = [(20, 23), (29, 32)] if step == 0 else [(17, 20), (32, 35)]
    for x0, x1 in xs: R(d, (x0, 64, x1, 78), MAYA_SK); R(d, (x0 - 1, 78, x1 + 1, 81), BROWN_D)
    R(d, (16, 36, 36, 63), COTTON); R(d, (31, 36, 36, 63), COTTON_D)  # quilted cotton armor
    for y in range(40, 62, 5): d.line([(16, y), (36, y)], fill=COTTON_D)
    for x in range(20, 36, 5): d.line([(x, 36), (x, 63)], fill=COTTON_D)
    R(d, (16, 58, 36, 61), (190, 40, 40) if not lord else GOLD)
    R(d, (11, 37, 16, 54), MAYA_SK); R(d, (36, 37, 41, 54), MAYA_SKD)
    face(d, MAYA_SK, MAYA_SKD); R(d, (17, 13, 35, 19), HAIR); R(d, (16, 19, 19, 34), HAIR); R(d, (33, 19, 36, 34), HAIR)
    R(d, (20, 21, 32, 22), (30, 30, 30))  # face paint band
    R(d, (16, 12, 36, 15), (190, 40, 40) if not lord else GOLD)  # headband
    for k, x in enumerate((18, 24, 30)): d.line([(x + 2, 12), (x + (k - 1) * 4 + 2, 0 if lord else 4)], fill=QUETZ, width=3)
    if lord: R(d, (23, 28, 28, 30), GOLD); d.polygon([(14, 60), (38, 60), (40, 70), (12, 70)], fill=(200, 160, 60))
    if weapon == "spear":
        d.line([(43, 6), (43, 74)], fill=BROWN, width=2); d.polygon([(40, 8), (46, 8), (43, 0)], fill=(40, 40, 46))
        R(d, (4, 40, 15, 58), (190, 140, 70)); R(d, (6, 43, 13, 55), (150, 40, 40)); R(d, (8, 47, 11, 51), GOLD)
    elif weapon == "bow":
        d.arc((30, 24, 50, 64), 270, 90, fill=BROWN_D, width=3); d.line([(40, 24), (40, 64)], fill=(230, 220, 200), width=1)
    elif weapon == "sling":
        d.line([(41, 40), (47, 26)], fill=(200, 180, 140), width=1); R(d, (45, 22, 49, 26), (130, 126, 120))
    return outline(im)
def velazquez_sprite():  # stout governor: dark red robe, gold chain, brown beard
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im)
    robe_body(d, (110, 30, 36), (74, 20, 24), wide=True); R(d, (16, 36, 36, 39), WHITE)
    for x in range(18, 35, 3): R(d, (x, 44 - abs(x - 26) // 3, x + 1, 45 - abs(x - 26) // 3), GOLD)
    face(d); d.polygon([(18, 27), (34, 27), (32, 37), (26, 40), (20, 37)], fill=(100, 66, 36)); R(d, (24, 30, 28, 30), (150, 80, 70))
    R(d, (16, 9, 36, 15), K); R(d, (19, 6, 33, 9), K)
    return outline(im)
def bernal_sprite():  # young soldier-chronicler: conquistador with a book
    im = SP["esp0"].copy(); d = ImageDraw.Draw(im)
    R(d, (2, 44, 12, 56), (130, 30, 34)); d.rectangle((2, 44, 12, 56), outline=K)
    return im
SP.update({"cor0": cordoba_sprite(0), "cor1": cordoba_sprite(1), "grij0": grijalva_sprite(0), "grij1": grijalva_sprite(1),
           "may0": maya(0), "may1": maya(1), "mayb0": maya(0, "bow"), "mayb1": maya(1, "bow"), "mays0": maya(0, "sling"), "mays1": maya(1, "sling"),
           "maylord": maya(0, None, True), "maytr": maya(0, None), "vel": velazquez_sprite(), "bernal": bernal_sprite()})
SP["corw"] = wounded(SP["cor0"]); SP["grijw"] = wounded(SP["grij0"])

# ---------------- props ----------------
STONE = (214, 204, 176); STONE_D = (170, 160, 134); STONE_L = (236, 228, 204)
def pyramid(d, cx, base, w=220, steps=5, temple=True):
    sh = 22
    for k in range(steps):
        hw = w / 2 - k * (w / 2 - 30) / steps; y1 = base - k * sh; y0 = y1 - sh
        R(d, (cx - hw, y0, cx + hw, y1), STONE); R(d, (cx + hw - 10, y0, cx + hw, y1), STONE_D); d.rectangle((cx - hw, y0, cx + hw, y1), outline=K)
        R(d, (cx - hw + 2, y0 + 2, cx + hw - 12, y0 + 3), STONE_L)
    top = base - steps * sh
    d.polygon([(cx - 14, base), (cx + 14, base), (cx + 10, top), (cx - 10, top)], fill=STONE_D); 
    for y in range(int(top) + 4, base, 6): d.line([(cx - 12, y), (cx + 12, y)], fill=STONE_L)
    if temple:
        R(d, (cx - 30, top - 46, cx + 30, top), STONE); d.rectangle((cx - 30, top - 46, cx + 30, top), outline=K)
        R(d, (cx - 10, top - 28, cx + 10, top), K); R(d, (cx - 34, top - 54, cx + 34, top - 44), (170, 50, 40)); d.rectangle((cx - 34, top - 54, cx + 34, top - 44), outline=K)
        for x in range(int(cx - 24), int(cx + 24), 10): R(d, (x, top - 62, x + 5, top - 54), STONE)
def maya_house(d, x, base, w=90, col=STONE):
    R(d, (x, base - 46, x + w, base), col); d.rectangle((x, base - 46, x + w, base), outline=K)
    R(d, (x + w / 2 - 9, base - 30, x + w / 2 + 9, base), K)
    d.polygon([(x - 8, base - 46), (x + w / 2, base - 84), (x + w + 8, base - 46)], fill=(190, 160, 90), outline=K)
    for k in range(4): d.line([(x + 6 + k * (w - 12) / 3, base - 50), (x + w / 2, base - 80)], fill=(160, 130, 70))
def maya_canoe(c, d, x, y, f, k=0, who="maytr"):
    d.polygon([(x, y), (x + 120, y), (x + 108, y + 14), (x + 12, y + 14)], fill=(120, 74, 38)); R(d, (x + 4, y, x + 116, y + 2), (150, 100, 56))
    for j in range(3):
        put(c, who, x + 10 + j * 34, y + 4, crop=46)
        a = math.sin(f * 0.25 + j + k) * 8; d.line([(x + 40 + j * 34, y - 12), (x + 34 + j * 34 + a, y + 22)], fill=BROWN_D, width=2)
def gold_obj(d, x, y, kind=0):
    if kind == 0: d.ellipse((x, y, x + 22, y + 22), fill=GOLD, outline=GOLD_D); d.ellipse((x + 6, y + 6, x + 16, y + 16), outline=GOLD_D)  # disk
    elif kind == 1: d.arc((x, y, x + 30, y + 24), 0, 180, fill=GOLD, width=4); [R(d, (x + 4 + j * 6, y + 18, x + 7 + j * 6, y + 22), GOLD_D) for j in range(4)]  # necklace
    else: R(d, (x + 6, y, x + 16, y + 26), GOLD); R(d, (x + 4, y + 4, x + 18, y + 8), GOLD_D); R(d, (x + 9, y + 2, x + 13, y + 4), K)  # figurine
def stone_fly(d, f, k, x0, y0, x1, y1, period=20):
    p = ((f + k * 6) % period) / period; x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p - math.sin(p * math.pi) * 60
    R(d, (x, y, x + 5, y + 5), (120, 116, 110))
def cask(d, x, base, empty=False):
    barrel(d, x, base)
def drop(d, x, y): d.polygon([(x, y), (x - 5, y + 10), (x + 5, y + 10)], fill=(120, 190, 240)); d.ellipse((x - 5, y + 5, x + 5, y + 15), fill=(120, 190, 240))
def sickbed(c, d, x, base):
    R(d, (x, base - 50, x + 220, base - 26), (120, 74, 38)); R(d, (x, base - 26, x + 8, base), (90, 58, 30)); R(d, (x + 212, base - 26, x + 220, base), (90, 58, 30))
    R(d, (x, base - 100, x + 12, base - 26), (90, 58, 30)); R(d, (x + 4, base - 64, x + 216, base - 50), (236, 230, 214))
    R(d, (x + 14, base - 72, x + 50, base - 58), WHITE)
    lying = SP["corw"].rotate(90, resample=Image.NEAREST, expand=True); c.alpha_composite(lying, (x + 12, base - 100))
    R(d, (x + 60, base - 74, x + 216, base - 52), (40, 90, 100)); d.rectangle((x + 60, base - 74, x + 216, base - 52), outline=K)
def x_mark(d, x, y): d.line([(x - 10, y - 10), (x + 10, y + 10)], fill=RED, width=4); d.line([(x - 10, y + 10), (x + 10, y - 10)], fill=RED, width=4)

# ---------------- maps ----------------
YUC_BOX = (-98, -79, 15.5, 25.5)
HAV = (-82.0, 23.15); SANANT = (-84.95, 21.85); CATOCHE = (-87.0, 21.5); CAMPECHE = (-90.5, 19.8); CHAMPO = (-90.72, 19.35)
COZUMEL = (-86.45, 20.45); RIOGRI = (-92.65, 18.5); ULUA = (-96.0, 19.0); CUBA_W = (-84.4, 22.3)
ROUTE17 = [HAV, SANANT, (-86.2, 22.1), CATOCHE]
ROUTE17b = [CATOCHE, (-88, 21.9), (-90.3, 21.6), (-90.9, 20.6), (-90.9, 19.9), CHAMPO]
ROUTE17c = [CHAMPO, (-91.3, 20.4), (-90.6, 21.8), (-86.5, 22.6), CUBA_W]
ROUTE18 = [SANANT, (-86.2, 21.0), (-86.25, 20.45), (-86.3, 21.9), (-90.3, 21.7), (-91.1, 20.2), (-91.4, 19.0), RIOGRI, (-94.5, 18.6), ULUA]
def yuc_map(f, title, route=None, dots=(), labels=(), h=330, cozumel=True):
    m = region_map(f, YUC_BOX, w=452, h=h, labels=(), route=route, title=title, dots=dots)
    d = ImageDraw.Draw(m); d.fontmode = "1"; w = m.width; lon0, lon1, lat0, lat1 = YUC_BOX
    P = lambda lon, lat: (6 + (lon - lon0) / (lon1 - lon0) * (w - 12), 6 + (lat1 - lat) / (lat1 - lat0) * (h - 12))
    if cozumel: x, y = P(-86.85, 20.45); d.ellipse((x - 3, y - 7, x + 4, y + 7), fill=(118, 150, 84), outline=(52, 74, 38))
    for text, lon, lat, fg, bg in labels:
        x, y = P(lon, lat); tw = d.textlength(text, font=F16); x = min(max(x, tw / 2 + 8), w - tw / 2 - 8)
        R(d, (x - tw / 2 - 4, y - 10, x + tw / 2 + 3, y + 9), bg); d.text((x - tw / 2, y - 8), text, font=F16, fill=fg)
    return m

# ---------------- backgrounds ----------------
def maya_coast(d, sky="day"):
    beach(d, sky, 560)
    for k in range(3): palm(d, 20 + k * 40, 690 - k * 4, 130 + (k % 2) * 30, 1 if k % 2 else -1)
def maya_town(d):
    grad(d, (80, 170, 240), (200, 230, 250), 0, 620, 12)
    for k in range(9): x = k * 66 - 20; d.ellipse((x, 500, x + 110, 650), fill=(40, 110, 60))
    R(d, (0, 620, CW, CH), (206, 190, 150))
    for x in range(0, CW, 40): R(d, (x, 620, x + 1, CH), (186, 170, 130))

def make_bg(i, li):
    c = Image.new("RGBA", (CW, CH)); d = ImageDraw.Draw(c)
    if i == 0: maya_town(d) if li == 0 else day_sea(d, 600)
    elif i == 1: (colony(d) if li == 0 else beach(d, "day", 560)) if li < 2 else room(d)
    elif i == 2: day_sea(d, 600) if li == 0 else maya_town(d)
    elif i == 3: maya_coast(d) if li == 0 else room(d)
    elif i == 4: maya_coast(d, "sunset" if li == 1 else "day")
    elif i == 5: day_sea(d, 600) if li == 0 else room(d)
    elif i == 6: court(d) if li == 0 else beach(d, "day", 560)
    elif i == 7: maya_coast(d) if li == 0 else beach(d, "day", 560)
    elif i == 8:
        if li == 0: day_sea(d, 600)
        else: maya_town(d)
    return c

# ---------------- scenes ----------------
def draw_scene(i, c, d, f, t, li, lt, ldur, sdur):
    d.fontmode = "1"; prog = min(1.0, lt / max(0.1, ldur)); s = st(f)
    if i == 0:
        if li == 0:  # title card
            clouds(d, f, 140, seed=3); parrots(d, f, 2)
            pyramid(d, 270, 640, 260, 5)
            label(d, "FIRST CONTACT", 270, 250, K, YEL, F16); label(d, "WITH THE MAYA", 270, 290, K, YEL, F16); label(d, "1517-1518", 270, 330, WHITE, RED_D, F16)
            put(c, f"cor{s}", 10, FEET, sc=2); label(d, "FRANCISCO HERNÁNDEZ", 160, 512, GOLD); label(d, "DE CÓRDOBA", 62, 548, GOLD)
            put(c, "maylord", 426, FEET, sc=2, flip=True); label(d, "MAYA", 478, 545, GOLD)
            label(d, "YUCATÁN, 1517", 270, 690, WHITE, K)
        else:  # hook: ships from Cuba to Yucatán
            c.alpha_composite(yuc_map(f, "WEST FROM CUBA", route=(ROUTE17, prog), dots=[HAV],
                                      labels=[("CUBA", -80.6, 22.0, K, YEL), ("YUCATÁN", -89.2, 20.2, K, YEL), ("GULF OF MEXICO", -92, 23.6, WHITE, K)]), (44, 110))
            waves(d, f, 600, (200, 230, 250)); gulls(d, f, 2, 470)
            for k in range(3): put(c, "ship", 40 + k * 150 + t * 5, 660 + bob(f, 3, 0.1, k))
            if prog > 0.5: label(d, "CITIES OF STONE", 270, 490, WHITE, RED_D, F16)
    elif i == 1:
        if li == 0:
            clouds(d, f, 140, seed=4); gulls(d, f, 2, 260)
            put(c, f"cor{s}", 20, FEET, sc=2); label(d, "CÓRDOBA", 72, 545, GOLD)
            for k in range(4): put(c, ["esp0", "sailor", "esp1", "sailor"][k], 220 + k * 72, FEET - (k % 2) * 6, flip=True)
            label(d, "CUBA, FEBRUARY 1517", 270, 250, K, YEL, F16); label(d, "~110 MEN", 360, 600, WHITE, K, F16)
        elif li == 1:
            clouds(d, f, 150, seed=5); gulls(d, f, 3, 300)
            put(c, "ship", 200, 620 + bob(f, 3, 0.1)); put(c, "sailor", 20, FEET, sc=2); label(d, "ANTÓN DE", 92, 509, GOLD); label(d, "ALAMINOS", 92, 545, GOLD)
            label(d, "PILOT", 270, 250, K, YEL, F16)
            if prog > 0.4: put(c, "col", 400, FEET, sc=2, flip=True); label(d, "COLUMBUS", 452, 545, GOLD); label(d, "SAILED WITH COLUMBUS", 270, 300, WHITE, RED_D, F16)
        else:
            put(c, "ovi", 40, FEET, sc=2); label(d, "HISTORIANS", 92, 545, GOLD)
            old_book(d, 300, 400, "1517"); quill(d, 450, 600, f)
            label(d, "EXPLORE?", 270, 250, K, YEL, F16)
            if prog > 0.45: label(d, "OR CAPTURE SLAVES?", 270, 296, WHITE, RED_D, F16)
    elif i == 2:
        if li == 0:
            c.alpha_composite(yuc_map(f, "MARCH 1517", route=(ROUTE17, 1.0), dots=[CATOCHE] if prog > 0.3 else [],
                                      labels=[("CUBA", -80.6, 22.0, K, YEL), ("CAPE CATOCHE", -87.2, 24.0, K, YEL), ("YUCATÁN PENINSULA", -90.4, 18.0, WHITE, K)]), (44, 110))
            waves(d, f, 600, (200, 230, 250)); gulls(d, f, 2, 480)
            put(c, "ship", 170 + t * 4, 660 + bob(f, 3, 0.1)); put(c, tint(SP["ship"], 0.85), 340 + t * 3, 690 + bob(f, 3, 0.1, 1))
            maya_canoe(c, d, 30, 720, f)
        else:
            clouds(d, f, 140, seed=6); parrots(d, f, 2)
            pyramid(d, 400, 640, 220, 5); maya_house(d, 150, 640, 90)
            for k in range(3): put(c, ["maytr", "may0", "maytr"][k], 300 + k * 64, FEET + 6, flip=True)
            put(c, f"cor{s}", 10, FEET, sc=2); label(d, "CÓRDOBA", 62, 545, GOLD); label(d, "MAYA TOWN", 240, 500, WHITE, K)
            label(d, "SOLID BUILDINGS", 270, 250, K, YEL, F16)
            if prog > 0.4: label(d, "\"THE GREAT CAIRO\"", 270, 300, WHITE, RED_D, F16)
    elif i == 3:
        if li == 0:
            clouds(d, f, 140, seed=7)
            put(c, "esp0", 40, FEET, sc=2); label(d, "SPANIARD", 92, 545, GOLD); bubble(d, "WHAT LAND IS THIS?", 200, 330)
            put(c, "may0", 360, FEET, sc=2, flip=True); label(d, "MAYA", 412, 545, GOLD)
            if prog > 0.3: bubble(d, "I DON'T UNDERSTAND YOU", 330, 410)
            if prog > 0.65: label(d, "= YUCATÁN?", 270, 250, K, YEL, F16)
        else:
            put(c, "bernal", 30, FEET, sc=2); label(d, "BERNAL DÍAZ", 82, 545, GOLD)
            label(d, "LEGEND?", 270, 250, K, YEL, F16)
            if prog > 0.35: stamp(d, "DOUBTFUL", 330, 320, 0.8)
            if prog > 0.5:
                label(d, "\"LAND OF YUCA\"", 350, 420, WHITE, RED_D, F16)
                for k in range(3): x = 270 + k * 60; d.polygon([(x, 560), (x + 14, 500), (x + 28, 560)], fill=(120, 80, 50), outline=K); [d.line([(x + 14, 500), (x + 14 + j * 10, 476)], fill=(40, 130, 50), width=3) for j in (-1, 0, 1)]
    elif i == 4:
        if li == 0:
            clouds(d, f, 140, seed=8); gulls(d, f, 2, 280)
            put(c, "ship", 330, 600 + bob(f, 3, 0.1))
            for k in range(3): cask(d, 200 + k * 50, 730)
            for k in range(2): put(c, ["esp0", "sailor"][k], 360 + k * 60, FEET, flip=True)
            put(c, f"cor{s}", 20, FEET, sc=2); label(d, "CÓRDOBA", 72, 545, GOLD)
            label(d, "CHAMPOTÓN", 270, 250, K, YEL, F16)
            if prog > 0.4: drop(d, 230 + (f % 30), 640); label(d, "FRESH WATER", 270, 296, WHITE, K, F16)
        elif li == 1:
            for k in range(3): put(c, [f"may{s}", f"mayb{s}", f"mays{s}"][k], 300 + k * 72, FEET - (k % 2) * 8, flip=True)
            put(c, "maylord", 440, FEET - 30, flip=True)
            for k in range(2): put(c, ["esp0", "esp1"][k], 40 + k * 70, FEET)
            for k in range(4): arrow_fly(d, f, k, 300, 620, 90, 640)
            for k in range(2): stone_fly(d, f, k, 450, 600, 120, 650)
            label(d, "AT DAWN", 270, 250, K, YEL, F16)
            if prog > 0.4: label(d, "ARROWS, STONES, SLINGS", 270, 296, WHITE, RED_D, F16)
        else:
            put(c, "corw", 20, FEET, sc=2); label(d, "CÓRDOBA", 72, 545, GOLD)
            for k in range(3): put(c, [f"may{s}", f"mayb{s}", f"may{1 - s}"][k], 300 + k * 72, FEET - (k % 2) * 8, flip=True)
            for k in range(3): arrow_fly(d, f, k, 300, 600, 120, 640)
            label(d, "50+ SPANIARDS KILLED", 270, 250, WHITE, RED_D, F16)
            if prog > 0.45: label(d, "BADLY WOUNDED", 270, 296, K, YEL, F16)
    elif i == 5:
        if li == 0:
            c.alpha_composite(yuc_map(f, "THE BAD FIGHT", route=(ROUTE17c, prog), dots=[CHAMPO],
                                      labels=[("CHAMPOTÓN", -93.6, 20.3, K, YEL), ("CUBA", -80.6, 22.0, K, YEL)]), (44, 110))
            waves(d, f, 600, (200, 230, 250))
            put(c, "ship", 260 + t * 6, 660 + bob(f, 3, 0.1))
            label(d, "COAST OF THE BAD FIGHT", 270, 490, WHITE, RED_D, F16)
        else:
            window(d, 380, 140, 100, 80, night=False)
            sickbed(c, d, 120, 730)
            label(d, "CÓRDOBA", 200, 600, GOLD); put(c, "friar", 30, FEET); put(c, "esp0", 440, FEET, flip=True)
            label(d, "CUBA, 1517", 270, 250, K, YEL, F16)
            if prog > 0.5: candle(d, 380, 640, f); label(d, "DIED OF HIS WOUNDS", 300, 340, WHITE, RED_D, F16)
    elif i == 6:
        if li == 0:
            put(c, "vel", 20, FEET, sc=2); label(d, "DIEGO", 96, 509, GOLD); label(d, "VELÁZQUEZ", 96, 545, GOLD)
            label(d, "GOVERNOR OF CUBA", 270, 250, K, YEL, F16)
            put(c, "bernal", 380, FEET, flip=True); bubble(d, "STONE CITIES!", 400, 610)
            if prog > 0.4: R(d, (250, 330, 450, 480), (240, 230, 200)); d.rectangle((250, 330, 450, 480), outline=K, width=3); pyramid(d, 350, 470, 130, 3, temple=True)
        else:
            clouds(d, f, 140, seed=9); gulls(d, f, 2, 260)
            put(c, f"grij{s}", 20, FEET, sc=2); label(d, "JUAN DE", 72, 509, GOLD); label(d, "GRIJALVA", 72, 545, GOLD)
            put(c, "vel", 450, FEET, flip=True); label(d, "VELÁZQUEZ", 466, 655, WHITE, K)
            label(d, "APRIL 1518", 270, 250, K, YEL, F16)
            for k in range(4): put(c, "ship" if k % 2 == 0 else tint(SP["ship"], 0.85), 184 + k * 64, 595 + (k % 2) * 20 + bob(f, 3, 0.1, k)) if prog > 0.35 or k == 0 else None
            if prog > 0.35: label(d, "4 SHIPS", 330, 300, WHITE, RED_D, F16)
    elif i == 7:
        if li == 0:
            clouds(d, f, 140, seed=10)
            put(c, "grijw", 20, FEET, sc=2); label(d, "GRIJALVA", 72, 545, GOLD)
            for k in range(3): put(c, [f"mayb{s}", f"may{s}", f"mays{s}"][k], 300 + k * 72, FEET - (k % 2) * 8, flip=True)
            for k in range(3): arrow_fly(d, f, k, 300, 610, 110, 640)
            label(d, "3 ARROWS", 270, 250, WHITE, RED_D, F16)
            if prog > 0.45:
                label(d, "2 TEETH LOST", 270, 296, K, YEL, F16); put(c, "tooth", 160 + (f % 12), 400); put(c, "tooth", 200, 420 + (f % 10))
        else:
            c.alpha_composite(yuc_map(f, "GRIJALVA, 1518", route=(ROUTE18, min(1, prog * 1.2)), dots=[RIOGRI],
                                      labels=[("COZUMEL", -84.0, 20.3, WHITE, K), ("GRIJALVA RIVER", -93.6, 16.6, K, YEL), ("CUBA", -80.6, 22.0, K, YEL)]), (44, 110))
            waves(d, f, 600, (200, 230, 250))
            maya_canoe(c, d, 20, 700, f); maya_canoe(c, d, 160, 730, f, 2)
            put(c, "ship", 370, 680 + bob(f, 3, 0.1))
            for k in range(3): gold_obj(d, 300 + k * 40, 510 + bob(f, 3, 0.12, k), k)
            label(d, "GOLD FOR TRADE", 270, 470, WHITE, K, F16)
    elif i == 8:
        if li == 0:
            gulls(d, f, 3, 450)
            c.alpha_composite(yuc_map(f, "A NEW MAINLAND", route=(ROUTE18, 1.0), dots=[CATOCHE, CHAMPO, RIOGRI],
                                      labels=[("CUBA", -80.6, 22.0, K, YEL), ("MAYA LANDS", -89.2, 18.0, K, YEL)]), (44, 110))
            waves(d, f, 600, (200, 230, 250))
            put(c, "ship", 40 + t * 4, 660 + bob(f, 3, 0.1)); put(c, tint(SP["ship"], 0.85), 300 + t * 3, 690 + bob(f, 3, 0.1, 1))
            label(d, "CITIES, WARRIORS, GOLD", 270, 480, WHITE, K, F16)
        else:
            clouds(d, f, 140, seed=11); parrots(d, f, 2)
            pyramid(d, 270, 640, 240, 5)
            put(c, "maylord", 20, FEET, sc=2); label(d, "MAYA", 72, 545, GOLD)
            for k in range(3): put(c, [f"may{s}", f"mayb{s}", f"mays{s}"][k], 330 + k * 66, FEET - (k % 2) * 6, flip=True)
            label(d, "FIRST BATTLE: MAYA WIN", 270, 250, K, YEL, F16)
            if prog > 0.45: label(d, "FOLLOW FOR MORE HISTORY", 270, 300, WHITE, RED, F16)
# ---------------- render ----------------
if CHECK:
    for i, (head, lines) in enumerate(SCENES):
        for li in range(len(lines)):
            compose(i, li, 40, 2.0, 2.6, 3.0, 8.0, make_bg(i, li), overlay(head, lines[li][1])).save(f"{OUT}/check{i}_{li}.png")
    sys.exit()

audios, clips, total = [], [], 0.0
for i, (head, lines) in enumerate(SCENES):
    ldurs = []
    for li, (spoken, cap) in enumerate(lines):
        raw = f"{OUT}/a{i}_{li}.wav"; pad = f"{OUT}/p{i}_{li}.wav"
        tts(spoken, raw)
        gap = 0.55 if li == len(lines) - 1 else 0.3
        if i == len(SCENES) - 1: gap = 2.2  # hold the final frame with FOLLOW FOR MORE HISTORY
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", f"aresample=44100,apad=pad_dur={gap}", "-ac", "1", pad], check=True)
        dur = round(wavdur(pad) * FPS) / FPS
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pad, "-t", f"{dur:.4f}", "-af", f"apad=whole_dur={dur:.4f}", f"{pad}.fit.wav"], check=True)
        audios.append(f"{pad}.fit.wav"); ldurs.append(dur)
    sdur = sum(ldurs); total += sdur
    bgs = [make_bg(i, li) for li in range(len(lines))]; ovs = [overlay(head, cap) for _, cap in lines]
    tmp, fin = f"{OUT}/s{i}.tmp.mp4", f"{OUT}/s{i}.mp4"
    if os.path.exists(fin) and not os.environ.get("REDO"): clips.append(fin); continue
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(int(round(sdur * FPS))):
        t = f / FPS; li, acc = 0, 0.0
        while li < len(ldurs) - 1 and t >= acc + ldurs[li]: acc += ldurs[li]; li += 1
        img = compose(i, li, f, t, t - acc, ldurs[li], sdur, bgs[li], ovs[li])
        if t < 0.25: img = Image.blend(Image.new("RGB", (FW, FH)), img, t / 0.25)
        p.stdin.write(img.tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(tmp, fin); clips.append(fin); print("scene", i, round(sdur, 1), flush=True)

open(f"{OUT}/v.txt", "w").write("".join(f"file '{c}'\n" for c in clips))
open(f"{OUT}/a.txt", "w").write("".join(f"file '{a}'\n" for a in audios))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/v.txt", "-c", "copy", f"{OUT}/video.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/a.txt", "-c:a", "pcm_s16le", f"{OUT}/voice.wav"], check=True)
music(total, f"{OUT}/music.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/voice.wav", "-i", f"{OUT}/music.wav",
                "-filter_complex", "[1:a]volume=-3dB[v];[2:a]volume=0.12[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=disabled,pan=stereo|c0=c0|c1=c0[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", FINAL], check=True)
print("total", round(total, 1))
