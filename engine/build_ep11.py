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
OUT = f"{D}/out_ep11"; os.makedirs(OUT, exist_ok=True)
FINAL = f"{D}/ep11_running_an_empire_by_mail_EN.mp4"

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

SCENES = [
 ("AN EMPIRE BY MAIL", [
  ("Running an empire by mail. Spain's House of Trade, and the Council of the Indies.", "Running an Empire by Mail: Spain's House of Trade and the Council of the Indies"),
  ("Imagine ruling lands you have never seen, where every order must cross an ocean by ship.", "Imagine ruling lands you have never seen, where every order must cross an ocean by ship.")]),
 ("THE HOUSE OF TRADE", [
  ("In fifteen oh three, Queen Isabella created the House of Trade in Seville.", "In 1503, Queen Isabella created the House of Trade in Seville."),
  ("In theory, no ship, sailor or settler could leave for the Americas without its approval.", "In theory, no ship, sailor or settler could leave for the Americas without its approval.")]),
 ("THE ROYAL FIFTH", [
  ("Every ship had to carry a clerk, who logged each item on board.", "Every ship had to carry a clerk, who logged each item on board."),
  ("The House collected the taxes, including the royal fifth: twenty percent of the gold and silver.", "The House collected the taxes, including the royal fifth: 20% of the gold and silver.")]),
 ("THE SECRET MAP", [
  ("In fifteen oh eight, Amerigo Vespucci became its first Pilot Major.", "In 1508, Amerigo Vespucci became its first Pilot Major."),
  ("He examined and licensed pilots. Returning pilots reported new coasts for a secret master map.", "He examined and licensed pilots. Returning pilots reported new coasts for a secret master map.")]),
 ("THE POSTMASTER", [
  ("In fifteen fourteen, the jurist {Lorenzo Galíndez de Carvajal} became the first chief postmaster of the Indies.", "In 1514, the jurist Lorenzo Galíndez de Carvajal became the first chief postmaster of the Indies."),
  ("The post was granted in perpetuity, and his descendants held it for generations.", "The post was granted in perpetuity, and his descendants held it for generations.")]),
 ("MONTHS AT SEA", [
  ("Ships took about forty days from Seville to the Caribbean, and two and a half months to Mexico.", "Ships took about 40 days from Seville to the Caribbean, and 2.5 months to Mexico."),
  ("So a letter to Mexico and its reply took at least five months.", "So a letter to Mexico and its reply took at least five months.")]),
 ("THE COUNCIL OF THE INDIES", [
  ("On August first, fifteen twenty-four, King Charles the First created the Council of the Indies.", "On August 1, 1524, King Charles I created the Council of the Indies."),
  ("It advised the king on governing the Americas, and it traveled with his court.", "It advised the king on governing the Americas, and it traveled with his court.")]),
 ("I OBEY, BUT...", [
  ("Far away, officials sometimes received royal orders they thought impossible or unjust.", "Far away, officials sometimes received royal orders they thought impossible or unjust."),
  ("They raised the letter to their forehead, and wrote: I obey, but I do not comply.", "They raised the letter to their forehead, and wrote: \"I obey, but I do not comply.\"")]),
 ("PAPER AND PATIENCE", [
  ("Spain ruled half a world with ships, clerks and letters.", "Spain ruled half a world with ships, clerks and letters."),
  ("And even the king's orders had to wait for the wind.", "And even the king's orders had to wait for the wind.")]),
]

# ---------------- narration: piper ryan-high (channel voice) with raw IPA for Spanish names ----------------
import re as _re
IPA = {"Lorenzo Galíndez de Carvajal": "loʊɹˈɛnsoʊ ɡɑlˈiːndɛs dɛ kˌɑɹvɑhˈɑl"}
_tts_piper = tts
def tts(text, path):
    _tts_piper(_re.sub(r"\{([^}]+)\}", lambda m: f"[[ {IPA[m.group(1)]} ]]", text), path)

if "durs" in sys.argv:
    tot = 0
    for i, (head, lines) in enumerate(SCENES):
        for li, (sp, cap) in enumerate(lines):
            p = f"{OUT}/t{i}_{li}.wav"; tts(sp, p); dd = wavdur(p) + 0.3; tot += dd; print(i, li, round(dd, 1))
    print("TOTAL", round(tot + len(SCENES) * 0.25 + 2, 1)); sys.exit()

_label_orig = label
def label(d, text, cx, y, fg=WHITE, bg=K, font=F16):
    w = d.textlength(text, font=font); cx = min(max(cx, w / 2 + 8), CW - w / 2 - 8)
    _label_orig(d, text, cx, y, fg, bg, font)

# ---------------- extra sprites ----------------
def clerk_sprite():  # ship's clerk: grey robe, no beard, book under arm
    return chronicler((90, 90, 100), (60, 60, 70), (50, 36, 24), beard=False)
def galindez_sprite():  # jurist: black robe, grey hair
    return chronicler((30, 30, 40), (18, 18, 24), (150, 146, 140), beard=True)
def official_sprite(up=False):  # colonial official in a blue doublet; up=True raises a letter to his forehead
    im = chronicler((40, 70, 140), (26, 46, 96), (70, 50, 30), beard=True).copy(); d = ImageDraw.Draw(im)
    if up: R(d, (14, 2, 40, 12), (240, 230, 200)); d.rectangle((14, 2, 40, 12), outline=K); R(d, (24, 10, 30, 14), RED_D)
    return outline(im)
def mailbag():
    im = Image.new("RGBA", (34, 38)); d = ImageDraw.Draw(im)
    d.ellipse((2, 8, 32, 37), fill=(150, 110, 60)); R(d, (12, 2, 22, 10), (120, 84, 44)); R(d, (8, 18, 26, 26), (190, 30, 40)); R(d, (14, 20, 20, 24), GOLD)
    return outline(im)
SP.update({"clerk": clerk_sprite(), "galin": galindez_sprite(), "offi": official_sprite(), "offiup": official_sprite(True), "mailbag": mailbag()})

# ---------------- props ----------------
def house_of_trade(d, x, base, w=300):  # Seville building with arches, tiled roof and royal banner
    R(d, (x, base - 170, x + w, base), (236, 220, 180)); d.rectangle((x, base - 170, x + w, base), outline=K)
    d.polygon([(x - 10, base - 170), (x + w / 2, base - 214), (x + w + 10, base - 170)], fill=(180, 80, 50), outline=K)
    for k in range(5):
        ax = x + 16 + k * (w - 32) / 5; aw = (w - 32) / 5 - 12
        R(d, (ax, base - 70, ax + aw, base), (90, 60, 40)); d.ellipse((ax, base - 84, ax + aw, base - 56), fill=(90, 60, 40))
        R(d, (ax + 4, base - 150, ax + aw - 4, base - 118), (70, 100, 150)); d.rectangle((ax + 4, base - 150, ax + aw - 4, base - 118), outline=K)
    castile_banner(d, x + w / 2 - 25, base - 300); R(d, (x + w / 2 - 2, base - 304, x + w / 2 + 2, base - 214), BROWN_D)
def gold_bar(d, x, y):
    d.polygon([(x, y + 14), (x + 6, y), (x + 34, y), (x + 40, y + 14)], fill=GOLD, outline=GOLD_D); R(d, (x + 8, y + 3, x + 30, y + 5), (255, 240, 150))
def silver_bar(d, x, y):
    d.polygon([(x, y + 14), (x + 6, y), (x + 34, y), (x + 40, y + 14)], fill=(200, 205, 215), outline=(120, 125, 140)); R(d, (x + 8, y + 3, x + 30, y + 5), WHITE)
def bullion_pile(d, x, base, n=6):
    for k in range(n):
        r, c0 = divmod(k, 3)
        (gold_bar if k % 2 == 0 else silver_bar)(d, x + c0 * 42 + r * 20, base - 16 - r * 16)
def ledger(d, x, y, n_lines, f):  # open register with lines being written
    R(d, (x, y, x + 200, y + 120), (90, 50, 26)); R(d, (x + 8, y + 6, x + 192, y + 114), (240, 230, 200)); R(d, (x + 98, y + 6, x + 102, y + 114), (160, 140, 110))
    for k in range(min(10, n_lines)): R(d, (x + 14 + (k // 5) * 96, y + 18 + (k % 5) * 19, x + 84 + (k // 5) * 96, y + 20 + (k % 5) * 19), (60, 50, 40))
def table(d, x0, x1, top):
    R(d, (x0, top, x1, top + 16), (120, 74, 38)); R(d, (x0, top + 16, x1, top + 20), (80, 50, 26))
    R(d, (x0 + 10, top + 20, x0 + 22, top + 80), (90, 58, 30)); R(d, (x1 - 22, top + 20, x1 - 10, top + 80), (90, 58, 30))
def flying_letter(d, f, k, x0, y0, x1, y1, period=50):
    p = ((f + k * period // 3) % period) / period
    x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p - math.sin(p * math.pi) * 60
    letter(d, x, y)
def seville_bg(d):
    sea(d, (110, 180, 240), (210, 230, 250), 600, (60, 120, 160), (160, 200, 220))
    town(d, 600, 0, CW)
    R(d, (0, 600, CW, CH), (196, 170, 120))
    for x in range(0, CW, 30): R(d, (x, 600, x + 1, CH), (176, 150, 100))
def river_dock(d):
    sea(d, (110, 180, 240), (210, 230, 250), 560, (60, 120, 160), (160, 200, 220))
    town(d, 560, 300, CW); dock(d, 540, 700)

# ---------------- maps ----------------
SEVILLE = (-6.35, 36.8); CANARIES = (-15.5, 28); HISPANIOLA = (-68.4, 18.5); VERACRUZ = (-96.0, 20.1)
ATL = (-100, 2, 5, 48)
def atl_map(f, prog=1.0, title=None, labels=(), dots=(), route_pts=None, h=330):
    route = (route_pts, prog) if route_pts else None
    return poly_map(f, ATL, h=h, grid=10, labels=labels, dots=dots, route=route, title=title)

# ---------------- backgrounds ----------------
def make_bg(i, li):
    c = Image.new("RGBA", (CW, CH)); d = ImageDraw.Draw(c)
    if i == 0:
        if li == 0: court(d)
        else: day_sea(d, 600)
    elif i == 1:
        if li == 0: seville_bg(d)
        else: river_dock(d)
    elif i == 2:
        if li == 0: day_sea(d, 590); ship_deck(d, 0)
        else: room(d)
    elif i == 3: room(d); window(d, 200, 130, 110, 90, night=False) if li == 0 else None
    elif i == 4:
        if li == 0: room(d); window(d, 120, 380, 100, 80, night=False)
        else: seville_bg(d)
    elif i == 5: day_sea(d, 600)
    elif i == 6: court(d)
    elif i == 7: colony(d) if "colony" in globals() else village(d)
    elif i == 8:
        if li == 0: day_sea(d, 600)
        else: sea(d, (250, 150, 90), (250, 210, 150), 600, (40, 110, 170), (240, 200, 160)); dock(d, 210, 700)
    return c

# ---------------- scenes ----------------
def draw_scene(i, c, d, f, t, li, lt, ldur, sdur):
    d.fontmode = "1"; prog = min(1.0, lt / max(0.1, ldur))
    if i == 0:
        if li == 0:  # title card
            castile_banner(d, 30, 150); castile_banner(d, 460, 150)
            label(d, "RUNNING AN EMPIRE", 270, 250, K, YEL, F16); label(d, "BY MAIL", 270, 290, K, YEL, F16)
            scroll(d, 240, 330 + bob(f, 4, 0.1)); letter(d, 190, 380 + bob(f, 3, 0.12, 1)); letter(d, 330, 370 + bob(f, 3, 0.12, 2))
            put(c, "isa", 20, FEET, sc=2); label(d, "QUEEN ISABELLA", 110, 545, GOLD)
            put(c, "charles", 416, FEET, sc=2, flip=True); label(d, "KING CHARLES I", 430, 545, GOLD)
            label(d, "HOUSE OF TRADE", 270, 440, WHITE, K); label(d, "COUNCIL OF THE INDIES", 270, 476, WHITE, K)
        else:  # hook: Spain and the Americas, an ocean between
            c.alpha_composite(atl_map(f, prog, title="AN OCEAN APART", route_pts=[SEVILLE, CANARIES, (-40, 22), HISPANIOLA, (-85, 22), VERACRUZ],
                                      labels=[("SPAIN", -12, 42, K, YEL), ("THE AMERICAS", -80, 35, K, YEL), ("ATLANTIC OCEAN", -40, 32, WHITE, K)], dots=[SEVILLE]), (25, 110))
            waves(d, f, 600, (200, 230, 250)); gulls(d, f, 2, 470)
            put(c, "ship", 170 + t * 6, 650 + bob(f, 3, 0.1))
            for k in range(3): flying_letter(d, f, k, 60, 520, 480, 520)
            if prog > 0.45: label(d, "EVERY ORDER BY SHIP", 270, 490, WHITE, RED_D, F16)
    elif i == 1:
        if li == 0:
            clouds(d, f, 140, seed=3); gulls(d, f, 2, 260)
            house_of_trade(d, 200, 600, 320); label(d, "HOUSE OF TRADE", 360, 500, GOLD)
            put(c, "isa", 20, FEET, sc=2); label(d, "QUEEN ISABELLA", 110, 545, GOLD)
            label(d, "SEVILLE, 1503", 270, 250, K, YEL, F16)
            for k in range(3): put(c, f"set{1 + k % 2}", 260 + k * 70, FEET + 4, flip=k % 2 == 1)
        else:
            clouds(d, f, 140, seed=5); gulls(d, f, 3, 280)
            put(c, "ship", 340, 600 + bob(f, 3, 0.1)); waves(d, f, 560, (160, 200, 220))
            put(c, "clerk", 220, FEET); scroll(d, 236, 600 + bob(f, 2, 0.1)); label(d, "HOUSE OFFICIAL", 250, 570, GOLD)
            for k in range(3): put(c, ["sailor", "set1", "set2"][k], 20 + k * 58, FEET - (k % 2) * 6)
            label(d, "SHIPS, SAILORS, SETTLERS", 270, 250, K, YEL, F16)
            if prog > 0.4: stamp(d, "APPROVED?", 270, 330, 0.9)
    elif i == 2:
        if li == 0:
            clouds(d, f, 150, seed=4); gulls(d, f, 2, 300)
            put(c, "clerk", 40, FEET, sc=2); label(d, "SHIP'S CLERK", 92, 545, GOLD)
            ledger(d, 210, 560, int(prog * 12), f); quill(d, 400, 600, f)
            for k in range(3): crate(d, 230 + k * 60, 720 - (k % 2) * 4)
            barrel(d, 430, 724)
            label(d, "EVERY ITEM LOGGED", 270, 250, K, YEL, F16)
        else:
            castile_banner(d, 40, 140); castile_banner(d, 450, 140)
            bullion_pile(d, 160, 700, 9 if prog > 0.3 else 6)
            put(c, "clerk", 20, FEET, sc=2); label(d, "TAX COLLECTOR", 82, 545, GOLD)
            put(c, "ferd", 430, FEET, flip=True); label(d, "THE CROWN", 452, 620, WHITE, K)
            label(d, "THE ROYAL FIFTH", 270, 250, K, YEL, F16)
            if prog > 0.35: label(d, "20% OF GOLD", 270, 300, WHITE, RED_D, F16); label(d, "AND SILVER", 270, 336, WHITE, RED_D, F16)
            if prog > 0.5: gold_bar(d, 340 + min(1, (prog - 0.5) * 3) * 60, 640); silver_bar(d, 340 + min(1, (prog - 0.5) * 3) * 60, 660)
    elif i == 3:
        castile_banner(d, 460, 140)
        if li == 0:
            put(c, "vesp", 30, FEET, sc=2); label(d, "AMERIGO VESPUCCI", 140, 545, GOLD)
            label(d, "1508", 270, 250, K, YEL, F16); label(d, "FIRST PILOT MAJOR", 270, 290, K, YEL, F16)
            for k in range(3): put(c, "sailor", 290 + k * 70, FEET - (k % 2) * 6, flip=True)
            label(d, "PILOTS", 360, 620, WHITE, K)
            if prog > 0.5: stamp(d, "EXAMINED", 380, 400, 0.8)
        else:
            m = atl_map(f, 1.0, title="MASTER MAP", h=300, labels=[("SPAIN", -12, 42, K, YEL), ("NEW COASTS", -80, 35, K, YEL)],
                        dots=[HISPANIOLA, VERACRUZ] if prog > 0.4 else [HISPANIOLA])
            c.alpha_composite(m, (25, 110))
            put(c, "vesp", 30, FEET, sc=2); label(d, "VESPUCCI", 82, 545, GOLD)
            put(c, f"sailor", 300, FEET, flip=True); bubble(d, "NEW COAST!", 330, 560)
            if prog > 0.55: stamp(d, "SECRET", 270, 450, 1.0)
    elif i == 4:
        if li == 0:
            castile_banner(d, 40, 140)
            put(c, "galin", 330, FEET, sc=2, flip=True); label(d, "LORENZO GALÍNDEZ", 380, 545, GOLD); label(d, "DE CARVAJAL", 380, 580, GOLD)
            put(c, "mailbag", 160, FEET); put(c, "mailbag", 210, FEET - 4)
            for k in range(4): letter(d, 100 + k * 40, 640 + (k % 2) * 10 + bob(f, 2, 0.12, k))
            label(d, "1514", 270, 250, K, YEL, F16); label(d, "CHIEF POSTMASTER", 270, 290, K, YEL, F16); label(d, "OF THE INDIES", 270, 326, K, YEL, F16)
        else:
            clouds(d, f, 140, seed=2); gulls(d, f, 2, 280)
            for k in range(3): put(c, "galin", 30 + k * 170, FEET - (k % 2) * 6, sc=1 if k else 2)
            label(d, "GALÍNDEZ", 82, 545, GOLD); label(d, "HEIRS", 320, 620, WHITE, K)
            put(c, "mailbag", 230, FEET); put(c, "mailbag", 420, FEET)
            label(d, "IN PERPETUITY", 270, 250, K, YEL, F16)
            if prog > 0.45: label(d, "FOR GENERATIONS", 270, 300, WHITE, RED_D, F16)
    elif i == 5:
        if li == 0:
            pts = [SEVILLE, CANARIES, (-40, 22), HISPANIOLA, (-85, 22), VERACRUZ]
            c.alpha_composite(atl_map(f, min(1, prog * 1.1), title="MONTHS AT SEA", route_pts=pts, dots=[SEVILLE],
                                      labels=[("SEVILLE", -12, 42, K, YEL), ("CARIBBEAN", -63, 13, WHITE, K), ("MEXICO", -92, 26, WHITE, K)]), (25, 110))
            waves(d, f, 600, (200, 230, 250)); gulls(d, f, 2, 480)
            put(c, "ship", 180 + t * 4, 650 + bob(f, 3, 0.1))
            label(d, "CARIBBEAN: ~40 DAYS", 270, 480, WHITE, K, F16)
            if prog > 0.5: label(d, "MEXICO: ~2.5 MONTHS", 270, 518, K, YEL, F16)
        else:
            clouds(d, f, 150, seed=6); gulls(d, f, 3, 300)
            calendar(d, 60, 260, str(min(5, 1 + int(prog * 5))), "MONTHS", RED_D)
            put(c, "ship", 40 + prog * 120, 650 + bob(f, 3, 0.1)); put(c, "ship", 420 - prog * 120, 620 + bob(f, 3, 0.1, 1), flip=True)
            waves(d, f, 600, (200, 230, 250))
            label(d, "LETTER", 300, 300, WHITE, K); letter(d, 280, 330)
            if prog > 0.4: label(d, "REPLY", 420, 380, WHITE, K); letter(d, 400, 410)
            label(d, "AT LEAST 5 MONTHS", 270, 480, WHITE, RED_D, F16)
    elif i == 6:
        table(d, 140, 400, 640)
        for k in range(2): put(c, ["dES", "galin"][k], 150 + k * 190, 660, flip=k == 1)
        scroll(d, 240, 600)
        if li == 0:
            put(c, "charles", 20, FEET, sc=2); label(d, "KING CHARLES I", 100, 545, GOLD)
            label(d, "AUGUST 1, 1524", 270, 250, K, YEL, F16); label(d, "COUNCIL OF THE INDIES", 270, 290, K, YEL, F16)
            castile_banner(d, 460, 140)
        else:
            put(c, "charles", 20, FEET, sc=2); label(d, "THE KING", 82, 545, GOLD)
            label(d, "COUNCIL OF THE INDIES", 270, 250, K, YEL, F16)
            label(d, "ADVISED THE KING", 270, 300, WHITE, K, F16)
            if prog > 0.4: label(d, "TRAVELED WITH THE COURT", 270, 340, WHITE, RED_D, F16)
            put(c, "rider", 330 + (f * 2) % 120, FEET)
    elif i == 7:
        clouds(d, f, 150, seed=7); gulls(d, f, 2, 300)
        label(d, "THE AMERICAS", 270, 250, K, YEL, F16)
        if li == 0:
            put(c, "offi", 40, FEET, sc=2); label(d, "COLONIAL OFFICIAL", 120, 545, GOLD)
            scroll(d, 300, 520); label(d, "ROYAL ORDER", 330, 490, WHITE, K)
            if prog > 0.4: label(d, "IMPOSSIBLE?", 380, 620, WHITE, RED_D, F16)
            for k in range(2): put(c, "set1", 360 + k * 70, FEET, flip=True)
        else:
            put(c, "offiup", 40, FEET, sc=2); label(d, "COLONIAL OFFICIAL", 120, 545, GOLD)
            if prog > 0.3: quote_box(d, ["\"I OBEY,", "BUT I DO NOT", "COMPLY.\""], 320, YEL)
            if prog > 0.6: R(d, (300, 600, 460, 700), (240, 230, 200)); d.rectangle((300, 600, 460, 700), outline=K); [R(d, (312, 616 + k * 18, 448, 618 + k * 18), (60, 50, 40)) for k in range(4)]
            if prog > 0.6: quill(d, 400, 660, f)
    elif i == 8:
        if li == 0:
            gulls(d, f, 3, 450)
            c.alpha_composite(atl_map(f, 1.0, title="HALF A WORLD", route_pts=[SEVILLE, CANARIES, (-40, 22), HISPANIOLA, (-85, 22), VERACRUZ],
                                      labels=[("SPAIN", -12, 42, K, YEL), ("THE AMERICAS", -80, 35, K, YEL)], dots=[SEVILLE, VERACRUZ]), (25, 110))
            waves(d, f, 600, (200, 230, 250))
            put(c, "ship", 40 + t * 4, 650 + bob(f, 3, 0.1)); put(c, tint(SP["ship"], 0.85), 300 + t * 3, 680 + bob(f, 3, 0.1, 1))
            for k in range(3): flying_letter(d, f, k, 60, 520, 480, 520)
            label(d, "SHIPS, CLERKS, LETTERS", 270, 480, WHITE, K, F16)
        else:
            gulls(d, f, 3, 260, (80, 50, 50)); waves(d, f, 600, (240, 200, 160))
            put(c, "charles", 20, FEET, sc=2); label(d, "KING CHARLES I", 100, 545, GOLD)
            put(c, "ship", 300 + bob(f, 6, 0.04), 640 + bob(f, 3, 0.1)); clouds(d, f, 380, col=(250, 220, 190), n=3, seed=9)
            label(d, "WAITING FOR THE WIND", 270, 250, K, YEL, F16)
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
