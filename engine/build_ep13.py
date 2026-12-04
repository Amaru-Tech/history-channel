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
OUT = f"{D}/out_ep13"; os.makedirs(OUT, exist_ok=True)
FINAL = f"{D}/ep13_the_spaniard_who_became_maya_EN.mp4"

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

_src15 = open(f"{D}/build_ep12.py").read().split("# ---------------- extra sprites ----------------")[-1].split("# ---------------- backgrounds ----------------")[0]
_src15b = open(f"{D}/build_ep12.py").read().split("# ---------------- backgrounds ----------------")[-1].split("def make_bg")[0]

SCENES = [
 ("THE CASTAWAY", [
  ("The Spaniard who became Maya. {Gonzalo Guerrero}.", "The Spaniard Who Became Maya: Gonzalo Guerrero"),
  ("In fifteen nineteen, {Hernán Cortés} offered him a way home. He refused.", "In 1519, Hernán Cortés offered him a way home. He refused.")]),
 ("SHIPWRECK, 1511", [
  ("In fifteen eleven, a Spanish ship sailing from Panama to Santo Domingo, hit shoals and sank.", "In 1511, a Spanish ship sailing from Panama to Santo Domingo hit shoals and sank."),
  ("A few survivors drifted in a small boat for about two weeks, until currents carried them to {Yucatán}.", "A few survivors drifted in a small boat for about two weeks, until currents carried them to Yucatán.")]),
 ("CAPTURED", [
  ("Maya warriors captured them. Their leader, {Valdivia}, and several others were sacrificed.", "Maya warriors captured them. Their leader, Valdivia, and several others were sacrificed."),
  ("Years later, only two were still alive: {Gonzalo Guerrero}, and {Jerónimo de Aguilar}.", "Years later, only two were still alive: Gonzalo Guerrero and Jerónimo de Aguilar.")]),
 ("TWO PATHS", [
  ("{Aguilar}, was a churchman. He kept his book of prayers, and refused to marry.", "Aguilar was a churchman. He kept his book of prayers and refused to marry."),
  ("But {Guerrero}, chose a different path. He served {Nachan Can}, the lord of {Chetumal}, and became a war captain.", "But Guerrero chose a different path. He served Nachan Can, the lord of Chetumal, and became a war captain.")]),
 ("A MAYA FAMILY", [
  ("He married a Maya noblewoman, and they had three children.", "He married a Maya noblewoman, and they had three children."),
  ("They are often called some of the first mestizo children of Mexico.", "They are often called some of the first mestizo children of Mexico.")]),
 ("THE OFFER", [
  ("In fifteen nineteen, {Cortés}, landed on {Cozumel}, and sent letters to the two castaways.", "In 1519, Cortés landed on Cozumel and sent letters to the two castaways."),
  ("{Aguilar}, came at once. He looked so Maya, that the Spaniards could barely tell him apart.", "Aguilar came at once. He looked so Maya that the Spaniards could barely tell him apart.")]),
 ("THE ANSWER", [
  ("But {Guerrero}, refused. According to {Bernal Díaz}, he said: my face is tattooed, and my ears are pierced.", "But Guerrero refused. According to Bernal Díaz, he said: \"My face is tattooed and my ears are pierced.\""),
  ("What would the Spaniards say, if they saw me like this?", "\"What would the Spaniards say if they saw me like this?\"")]),
 ("OPPOSITE SIDES", [
  ("{Aguilar}, became an interpreter for {Cortés}. Spanish captains later blamed {Guerrero} for Maya resistance.", "Aguilar became an interpreter for Cortés. Spanish captains later blamed Guerrero for Maya resistance."),
  ("In fifteen thirty-six, a Spaniard covered in tattoos was shot dead in Honduras, fighting beside native warriors.", "In 1536, a Spaniard covered in tattoos was shot dead in Honduras, fighting beside native warriors."),
  ("Historians believe it was {Guerrero}.", "Historians believe it was Guerrero.")]),
 ("TWO CASTAWAYS", [
  ("Two castaways, two choices.", "Two castaways, two choices."),
  ("One went back to the Spanish side. The other lived, and died, among the Maya.", "One went back to the Spanish side. The other lived and died among the Maya.")]),
]
# ---------------- narration: piper ryan-high (channel voice) with raw IPA for Spanish names ----------------
import re as _re
IPA = {"Francisco Hernández de Córdoba": "fɹɑnsˈiskoʊ ɛɹnˈɑːndɛs dɛ kˈɔːɹdoʊvɑ", "Córdoba": "kˈɔːɹdoʊvɑ",
       "Antón de Alaminos": "ɐntˈoʊn dɛ ɐlɐmˈiːnoʊs", "Catoche": "kɑtˈoʊtʃeɪ", "Bernal Díaz": "bɛɹnˈɑːl dˈiːɑs",
       "Champotón": "tʃˌæmpoʊtˈoʊn", "Diego Velázquez": "diˈeɪɡoʊ vɛlˈɑːskɛs", "Juan de Grijalva": "hwˈɑːn dɛ ɡɹɪhˈælvɑ",
       "Grijalva": "ɡɹiːhˈɑlvə", "Yucatán": "jˌuːkɑtˈɑːn", "yuca": "jˈuːkɑː",
       "Gonzalo Guerrero": "ɡɑnzˈɑːloʊ ɡɛɹˈɛɹoʊ", "Guerrero": "ɡɛɹˈɛɹoʊ", "Jerónimo de Aguilar": "hɛɹˈoʊnimoʊ dɛ ɑːɡiːlˈɑːɹ",
       "Aguilar": "ɑːɡiːlˈɑːɹ", "Valdivia": "vɑldˈiːviə", "Chetumal": "tʃɛtuːmˈɑːl", "Nachan Can": "nɑːtʃˈɑːn kˈɑːn",
       "Hernán Cortés": "ɛɹnˈɑːn kɔːɹtˈɛs", "Cortés": "kɔːɹtˈɛs", "Cozumel": "koʊzuːmˈɛl"}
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

exec(_src15)  # episode 12: Córdoba, Grijalva, Maya warriors and lord, Velázquez, Bernal Díaz, pyramid, Maya house, Maya canoe, gold, yuc_map
exec(_src15b)  # episode 12 backgrounds: maya_coast, maya_town

# ---------------- extra sprites ----------------
GUE_SK = (206, 150, 106); GUE_SKD = (170, 118, 80); INK = (40, 60, 110); JADE = (60, 170, 120)
def guerrero(step=0, weapon="spear"):  # Spaniard turned Maya war captain: tanned, beard, face tattoos, ear spools, lip plug
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im)
    xs = [(20, 23), (29, 32)] if step == 0 else [(17, 20), (32, 35)]
    for x0, x1 in xs: R(d, (x0, 64, x1, 78), GUE_SK); R(d, (x0 - 1, 78, x1 + 1, 81), BROWN_D)
    R(d, (16, 36, 36, 63), COTTON); R(d, (31, 36, 36, 63), COTTON_D)
    for y in range(40, 62, 5): d.line([(16, y), (36, y)], fill=COTTON_D)
    for x in range(20, 36, 5): d.line([(x, 36), (x, 63)], fill=COTTON_D)
    R(d, (16, 58, 36, 61), GOLD)
    R(d, (11, 37, 16, 54), GUE_SK); R(d, (36, 37, 41, 54), GUE_SKD)
    for y in (40, 45, 50): R(d, (12, y, 15, y + 1), INK); R(d, (37, y, 40, y + 1), INK)  # arm tattoos
    face(d, GUE_SK, GUE_SKD)
    R(d, (20, 20, 21, 23), INK); R(d, (31, 20, 32, 23), INK); R(d, (19, 26, 21, 27), INK); R(d, (31, 26, 33, 27), INK)  # face tattoos
    d.polygon([(19, 28), (33, 28), (31, 36), (26, 38), (21, 36)], fill=(110, 74, 40)); R(d, (24, 31, 28, 31), (150, 80, 70))
    R(d, (25, 33, 27, 35), JADE)  # lip plug
    R(d, (17, 12, 35, 18), HAIR); R(d, (16, 18, 19, 26), HAIR); R(d, (33, 18, 36, 26), HAIR)
    R(d, (14, 22, 18, 27), GOLD); R(d, (34, 22, 38, 27), GOLD)  # ear spools
    R(d, (16, 11, 36, 14), (190, 40, 40))
    for k, x in enumerate((20, 28)): d.line([(x + 2, 11), (x + (k * 2 - 1) * 3 + 2, 2)], fill=QUETZ, width=3)
    R(d, (21, 39, 31, 41), JADE)
    if weapon == "spear":
        d.line([(43, 6), (43, 74)], fill=BROWN, width=2); d.polygon([(40, 8), (46, 8), (43, 0)], fill=(40, 40, 46))
        R(d, (4, 40, 15, 58), (190, 140, 70)); R(d, (6, 43, 13, 55), (40, 90, 140)); R(d, (8, 47, 11, 51), GOLD)
    return outline(im)
def aguilar_sprite(ragged=False):  # shipwrecked churchman: tanned, shorn hair, worn tunic, prayer book
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im)
    TUN = (150, 120, 80) if ragged else (110, 90, 70); TUND = tint_c(TUN, 0.8)
    for x0, x1 in [(20, 23), (29, 32)]: R(d, (x0, 64, x1, 78), GUE_SK)
    R(d, (19, 78, 24, 81), BROWN_D); R(d, (28, 79, 33, 81), GUE_SKD)  # one old sandal
    R(d, (16, 36, 36, 64), TUN); R(d, (31, 36, 36, 64), TUND)
    for x in range(17, 36, 5): d.polygon([(x, 64), (x + 2, 68), (x + 4, 64)], fill=TUN)  # torn hem
    R(d, (16, 54, 36, 56), BROWN_D)
    if ragged: R(d, (20, 44, 23, 47), GUE_SKD); R(d, (28, 50, 31, 52), GUE_SKD)
    R(d, (11, 37, 16, 52), TUN); R(d, (36, 37, 41, 52), TUND); R(d, (11, 52, 15, 55), GUE_SK); R(d, (37, 52, 41, 55), GUE_SK)
    face(d, GUE_SK, GUE_SKD); R(d, (18, 15, 34, 18), (40, 30, 26))  # shorn hair
    R(d, (36, 46, 46, 58), (40, 30, 30)); R(d, (37, 47, 45, 57), (120, 30, 34)); R(d, (40, 49, 42, 55), GOLD)  # prayer book
    return outline(im)
CORT_C = (36, 36, 44); CORT_CD = (20, 20, 26)
def cortes_sprite(step=0):  # Cortés: black cape and sleeves, dark beard
    return recolor(SP[f"piz{step}"], {RED: CORT_C, RED_D: CORT_CD, tint_c(RED, 0.8): CORT_CD, (150, 140, 132): (50, 36, 28), (150, 40, 40): (60, 40, 30)})
def maya_wife():
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im)
    for x0, x1 in [(20, 23), (29, 32)]: R(d, (x0, 72, x1, 81), MAYA_SK)
    d.polygon([(16, 36), (36, 36), (40, 74), (12, 74)], fill=COTTON); d.polygon([(31, 36), (36, 36), (40, 74), (33, 74)], fill=COTTON_D)  # huipil
    for y in (44, 66): R(d, (14, y, 38, y + 2), (190, 40, 40))
    for x in range(16, 36, 6): R(d, (x, 55, x + 3, 58), QUETZ)
    R(d, (11, 37, 16, 54), MAYA_SK); R(d, (36, 37, 41, 54), MAYA_SKD)
    face(d, MAYA_SK, MAYA_SKD); R(d, (16, 12, 36, 18), HAIR); R(d, (15, 18, 19, 48), HAIR); R(d, (33, 18, 37, 48), HAIR)
    R(d, (16, 13, 36, 15), (190, 40, 40)); R(d, (20, 38, 32, 40), JADE); R(d, (14, 24, 17, 27), JADE); R(d, (35, 24, 38, 27), JADE)
    return outline(im)
def maya_child(k=0):  # small child, standing in the lower part of a 52x84 frame
    im = Image.new("RGBA", (52, 84)); d = ImageDraw.Draw(im); sk, skd = (192, 130, 88), (156, 100, 66)
    for x0, x1 in [(21, 23), (28, 30)]: R(d, (x0, 72, x1, 81), sk)
    cl = [COTTON, (200, 170, 110), COTTON][k]
    R(d, (18, 54, 33, 72), cl); R(d, (18, 64, 33, 66), [(190, 40, 40), QUETZ, (40, 90, 140)][k])
    R(d, (14, 55, 18, 66), sk); R(d, (33, 55, 37, 66), skd)
    R(d, (19, 38, 32, 53), sk); R(d, (29, 38, 32, 53), skd); R(d, (22, 44, 23, 45), K); R(d, (28, 44, 29, 45), K); R(d, (24, 49, 27, 49), skd)
    R(d, (18, 35, 33, 40), HAIR); R(d, (18, 40, 20, 46), HAIR); R(d, (31, 40, 33, 46), HAIR)
    return outline(im)
SP.update({"gue0": guerrero(0), "gue1": guerrero(1), "guen": guerrero(0, None), "agu": aguilar_sprite(), "agur": aguilar_sprite(True),
           "cort0": cortes_sprite(0), "cort1": cortes_sprite(1), "wife": maya_wife(), "kid0": maya_child(0), "kid1": maya_child(1), "kid2": maya_child(2)})

# ---------------- props ----------------
def cage(d, x, base, w=150, h=130):
    for xx in range(int(x), int(x + w) + 1, 18): R(d, (xx, base - h, xx + 4, base), (120, 80, 40)); d.rectangle((xx, base - h, xx + 4, base), outline=K)
    for yy in (base - h, base - h / 2, base - 4): R(d, (x - 4, yy, x + w + 8, yy + 6), (100, 64, 30)); d.rectangle((x - 4, yy, x + w + 8, yy + 6), outline=K)
def prayer_book(d, x, y, big=1):
    s = big; R(d, (x, y, x + 40 * s, y + 30 * s), (120, 30, 34)); d.rectangle((x, y, x + 40 * s, y + 30 * s), outline=K)
    R(d, (x + 4 * s, y + 3 * s, x + 36 * s, y + 27 * s), (236, 226, 196)); R(d, (x + 19 * s, y + 3 * s, x + 21 * s, y + 27 * s), (120, 30, 34))
    for k in range(4): R(d, (x + 7 * s, y + (7 + k * 5) * s, x + 16 * s, y + (7 + k * 5) * s), (140, 120, 90)); R(d, (x + 24 * s, y + (7 + k * 5) * s, x + 33 * s, y + (7 + k * 5) * s), (140, 120, 90))
def shot_flash(d, f, x, y):
    if f % 24 < 4: d.polygon([(x, y), (x + 20, y - 6), (x + 10, y), (x + 22, y + 6)], fill=(255, 220, 90)); R(d, (x - 6, y - 4, x, y + 4), (200, 200, 200))

# ---------------- maps ----------------
CAR_BOX = (-92, -68, 7.5, 23.5)
DARIEN = (-77.4, 8.6); WRECKP = (-78.6, 16.8); LANDP = (-87.5, 19.5); CHETU = (-87.8, 18.4); COZU = (-86.9, 20.45); ULUA = (-87.8, 15.8)
def car_map(f, title, route=None, dots=(), labels=(), h=320, xmark=None, coz=False):
    m = region_map(f, CAR_BOX, w=452, h=h, labels=(), route=route, title=title, dots=dots)
    d = ImageDraw.Draw(m); d.fontmode = "1"; w = m.width; lon0, lon1, lat0, lat1 = CAR_BOX
    P = lambda lon, lat: (6 + (lon - lon0) / (lon1 - lon0) * (w - 12), 6 + (lat1 - lat) / (lat1 - lat0) * (h - 12))
    if coz: x, y = P(*COZU); d.ellipse((x - 2, y - 4, x + 3, y + 4), fill=(118, 150, 84), outline=(52, 74, 38))
    if xmark: x, y = P(*xmark); x_mark(d, x, y)
    for text, lon, lat, fg, bg in labels:
        x, y = P(lon, lat); tw = d.textlength(text, font=F16); x = min(max(x, tw / 2 + 8), w - tw / 2 - 8)
        R(d, (x - tw / 2 - 4, y - 10, x + tw / 2 + 3, y + 9), bg); d.text((x - tw / 2, y - 8), text, font=F16, fill=fg)
    return m

# ---------------- backgrounds ----------------
def storm_sea(d):
    sea(d, (30, 34, 44), (70, 76, 90), 600, (30, 50, 64), (110, 120, 130))

def make_bg(i, li):
    c = Image.new("RGBA", (CW, CH)); d = ImageDraw.Draw(c)
    if i == 0: maya_town(d) if li == 0 else beach(d, "day", 560)
    elif i == 1: storm_sea(d) if li == 0 else day_sea(d, 600)
    elif i == 2: maya_coast(d) if li == 0 else jungle(d)
    elif i == 3: jungle_village(d) if li == 0 else maya_town(d)
    elif i == 4: maya_town(d)
    elif i == 5: day_sea(d, 600) if li == 0 else beach(d, "day", 560)
    elif i == 6: jungle(d) if li == 0 else maya_town(d)
    elif i == 7: beach(d, "day", 560) if li == 0 else day_sea(d, 600)
    elif i == 8: maya_coast(d, "sunset")
    return c

# ---------------- scenes ----------------
def family(c, d, s, x0=20, labels=True):
    put(c, f"gue{s}", x0, FEET, sc=2); put(c, "wife", x0 + 190, FEET, sc=2, flip=True)
    for k in range(3): put(c, f"kid{k}", x0 + 310 + k * 50, FEET + (k % 2) * 4, flip=k == 1)
    if labels: label(d, "GUERRERO", x0 + 52, 545, GOLD); label(d, "HIS WIFE", x0 + 242, 545, GOLD)

def draw_scene(i, c, d, f, t, li, lt, ldur, sdur):
    d.fontmode = "1"; prog = min(1.0, lt / max(0.1, ldur)); s = st(f)
    if i == 0:
        if li == 0:  # title card
            clouds(d, f, 140, seed=3); parrots(d, f, 2)
            pyramid(d, 330, 640, 240, 5)
            label(d, "THE SPANIARD", 270, 230, K, YEL, F16); label(d, "WHO BECAME MAYA", 270, 270, K, YEL, F16); label(d, "1511-1536", 270, 310, WHITE, RED_D, F16)
            put(c, f"gue{s}", 40, FEET, sc=2); label(d, "GONZALO", 92, 509, GOLD); label(d, "GUERRERO", 92, 545, GOLD)
            for k in range(2): put(c, ["may0", "mayb0"][k], 330 + k * 70, FEET, flip=True)
            label(d, "YUCATÁN", 400, 640, WHITE, K)
        else:  # hook
            clouds(d, f, 140, seed=4); gulls(d, f, 2, 300)
            put(c, "ship", 150, 600 + bob(f, 3, 0.1))
            put(c, f"cort{s}", 40, FEET, sc=2); label(d, "HERNÁN", 92, 509, GOLD); label(d, "CORTÉS", 92, 545, GOLD)
            bubble(d, "COME HOME!", 150, 390)
            put(c, "gue0", 340, FEET, sc=2, flip=True); label(d, "GUERRERO", 392, 545, GOLD)
            label(d, "1519", 270, 230, K, YEL, F16)
            if prog > 0.55: bubble(d, "NO.", 400, 420); label(d, "HE REFUSED", 270, 276, WHITE, RED_D, F16)
    elif i == 1:
        if li == 0:  # storm and wreck
            lightning(d, f, 380); big_waves(d, f, 640, (40, 64, 80), WHITE)
            put(c, "wreck", 160, 700 + bob(f, 4, 0.15))
            rain(d, f) if "rain" in globals() else None
            label(d, "1511", 270, 230, K, YEL, F16); label(d, "PANAMA TO SANTO DOMINGO", 270, 276, WHITE, K, F16)
            if prog > 0.6: label(d, "HIT SHOALS AND SANK", 270, 322, WHITE, RED_D, F16)
        else:  # drift map
            c.alpha_composite(car_map(f, "ADRIFT, 1511", route=([WRECKP, (-82.5, 18.0), LANDP], min(1, prog * 1.3)), dots=[LANDP] if prog > 0.75 else [],
                                      xmark=WRECKP, labels=[("CUBA", -79.0, 21.0, K, YEL), ("JAMAICA", -76.0, 19.0, WHITE, K), ("YUCATÁN", -89.5, 21.6, K, YEL),
                                                            ("PANAMA", -80.2, 10.0, K, YEL), ("SHIPWRECK", -75.5, 15.3, WHITE, RED_D)]), (44, 110))
            waves(d, f, 600, (200, 230, 250))
            rowboat(c, d, 210 + t * 4, 700 + bob(f, 3, 0.1), f, who="esp0")
            label(d, "ABOUT 2 WEEKS ADRIFT", 270, 480, WHITE, K, F16)
    elif i == 2:
        if li == 0:  # captured
            clouds(d, f, 140, seed=5)
            cage(d, 50, FEET, 170, 140)
            for k in range(3): put(c, ["esp0", "sailor", "agu"][k], 60 + k * 48, FEET)
            for k in range(3): put(c, [f"may{s}", f"mayb{s}", "maylord"][k], 300 + k * 64, FEET - (k % 2) * 6, flip=True)
            label(d, "CAPTURED", 270, 230, K, YEL, F16)
            label(d, "SPANIARDS", 140, 575, WHITE, K); label(d, "MAYA", 400, 640, GOLD)
            if prog > 0.35: label(d, "VALDIVIA AND OTHERS", 270, 276, WHITE, K, F16); label(d, "SACRIFICED", 270, 322, WHITE, RED_D, F16)
        else:
            vines(d, f) if "vines" in globals() else None
            put(c, f"gue{s}", 30, FEET, sc=2); label(d, "GONZALO", 82, 509, GOLD); label(d, "GUERRERO", 82, 545, GOLD)
            put(c, "agu", 360, FEET, sc=2, flip=True); label(d, "JERÓNIMO", 412, 509, GOLD); label(d, "DE AGUILAR", 412, 545, GOLD)
            label(d, "YEARS LATER", 270, 230, K, YEL, F16)
            if prog > 0.3: label(d, "ONLY 2 STILL ALIVE", 270, 276, WHITE, RED_D, F16)
    elif i == 3:
        if li == 0:
            put(c, "agu", 40, FEET, sc=2); label(d, "AGUILAR", 92, 545, GOLD)
            prayer_book(d, 300, 380, 2); label(d, "CHURCHMAN", 270, 230, K, YEL, F16)
            if prog > 0.5: label(d, "REFUSED TO MARRY", 270, 276, WHITE, RED_D, F16)
            put(c, "wife", 420, FEET, flip=True); put(c, "maytr", 360, FEET + 4, flip=True)
        else:
            clouds(d, f, 140, seed=6); parrots(d, f, 2)
            maya_house(d, 150, 640, 90)
            for k in range(2): put(c, [f"may{s}", f"mays{s}"][k], 190 + k * 60, FEET - 4)
            put(c, f"gue{s}", 20, FEET, sc=2); label(d, "GUERRERO", 72, 545, GOLD)
            put(c, "maylord", 380, FEET, sc=2, flip=True); label(d, "NACHAN CAN", 420, 509, GOLD); label(d, "LORD OF CHETUMAL", 380, 545, WHITE, K)
            label(d, "A DIFFERENT PATH", 270, 230, K, YEL, F16)
            if prog > 0.6: label(d, "WAR CAPTAIN", 270, 276, WHITE, RED_D, F16)
    elif i == 4:
        clouds(d, f, 140, seed=7); parrots(d, f, 2)
        maya_house(d, 330, 600, 100)
        family(c, d, s)
        label(d, "3 CHILDREN", 410, 640, WHITE, K)
        if li == 0: label(d, "A MAYA FAMILY", 270, 230, K, YEL, F16)
        else:
            label(d, "AMONG THE FIRST", 270, 230, K, YEL, F16); label(d, "MESTIZO CHILDREN", 270, 270, K, YEL, F16)
            if prog > 0.4: label(d, "OF MEXICO", 270, 310, WHITE, RED_D, F16)
    elif i == 5:
        if li == 0:
            c.alpha_composite(yuc_map(f, "COZUMEL, 1519", route=([COZUMEL, (-87.3, 19.6), CHETU], prog), dots=[COZUMEL, CHETU],
                                      labels=[("COZUMEL", -83.6, 20.6, WHITE, K), ("CHETUMAL", -84.5, 18.3, K, YEL), ("YUCATÁN", -89.8, 20.2, K, YEL), ("CUBA", -80.6, 22.0, K, YEL)]), (44, 110))
            waves(d, f, 600, (200, 230, 250)); gulls(d, f, 2, 470)
            for k in range(3): put(c, "ship" if k != 1 else tint(SP["ship"], 0.85), 40 + k * 150, 650 + (k % 2) * 30 + bob(f, 3, 0.1, k))
            flying_letter(d, f, 0, 150, 560, 420, 500, 40)
            label(d, "LETTERS FROM CORTÉS", 270, 490, WHITE, RED_D, F16)
        else:
            clouds(d, f, 140, seed=8); gulls(d, f, 2, 300)
            put(c, "ship", 190, 590 + bob(f, 3, 0.1))
            put(c, f"cort{s}", 20, FEET, sc=2); label(d, "CORTÉS", 72, 545, GOLD)
            put(c, "esp0", 150, FEET); put(c, "esp1", 196, FEET)
            put(c, "agur", 380, FEET, sc=2, flip=True); label(d, "AGUILAR", 432, 545, GOLD)
            label(d, "AGUILAR ARRIVES", 270, 230, K, YEL, F16)
            if prog > 0.35: bubble(d, "WHICH ONE IS THE SPANIARD?", 270, 330)
    elif i == 6:
        if li == 0:
            put(c, "guen", 40, FEET, sc=3); label(d, "GUERRERO", 118, 545, GOLD)
            put(c, "bernal", 420, FEET, flip=True); label(d, "BERNAL DÍAZ", 430, 655, WHITE, K)
            label(d, "HE REFUSED", 270, 230, WHITE, RED_D, F16)
            if prog > 0.4: quote_box(d, ["\"MY FACE IS TATTOOED,", "MY EARS ARE PIERCED\""], 300)
        else:
            clouds(d, f, 140, seed=9); parrots(d, f, 2)
            family(c, d, s)
            quote_box(d, ["\"WHAT WOULD THE", "SPANIARDS SAY?\""], 250)
    elif i == 7:
        if li == 0:
            put(c, f"cort{s}", 20, FEET, sc=2); label(d, "CORTÉS", 72, 545, GOLD)
            put(c, "agu", 170, FEET, sc=2, flip=True); label(d, "INTERPRETER", 222, 473, WHITE, K); label(d, "AGUILAR", 222, 509, GOLD)
            put(c, f"gue{s}", 320, FEET, flip=True); put(c, f"mayb{s}", 380, FEET - 6, flip=True); put(c, f"may{1 - s}", 440, FEET, flip=True)
            label(d, "GUERRERO", 350, 600, GOLD)
            label(d, "OPPOSITE SIDES", 270, 230, K, YEL, F16)
            if prog > 0.55: label(d, "BLAMED FOR MAYA RESISTANCE", 270, 276, WHITE, RED_D, F16)
        else:
            if li == 2: prog = 1.0
            c.alpha_composite(car_map(f, "HONDURAS, 1536", route=([CHETU, (-87.4, 17.0), ULUA], min(1, prog * 1.5)), dots=[ULUA] if prog > 0.6 else [],
                                      labels=[("CHETUMAL", -84.0, 18.6, K, YEL), ("HONDURAS", -86.0, 13.6, K, YEL), ("CUBA", -79.0, 21.0, K, YEL)]), (44, 110))
            waves(d, f, 600, (200, 230, 250))
            maya_canoe(c, d, 50, 660, f); maya_canoe(c, d, 220, 700, f, 2); maya_canoe(c, d, 380, 650, f, 4)
            label(d, "A TATTOOED SPANIARD", 270, 480, WHITE, K, F16)
            if li == 2: label(d, "LIKELY GUERRERO", 270, 526, K, YEL, F16)
    elif i == 8:
        put(c, "agu", 30, FEET, sc=2); label(d, "AGUILAR", 82, 545, GOLD)
        put(c, f"gue{s}", 360, FEET, sc=2, flip=True); label(d, "GUERRERO", 412, 545, GOLD)
        put(c, "ship", 170, 600 + bob(f, 3, 0.1)); gulls(d, f, 3, 380)
        label(d, "TWO CASTAWAYS", 270, 230, K, YEL, F16); label(d, "TWO CHOICES", 270, 270, K, YEL, F16)
        if li == 1 and prog > 0.4: label(d, "FOLLOW FOR MORE HISTORY", 270, 320, WHITE, RED, F16)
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
