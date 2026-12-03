"""Pilot (~40 s): first-person Columbus, retro shooter look. python3 fps_pilot.py [check]"""
import os, sys, json, subprocess, hashlib, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nsload import load
from PIL import Image, ImageDraw
import fps
from fps import LW, LH, HOR, HUDY

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f"{HERE}/outp"; os.makedirs(f"{OUT}/aud", exist_ok=True)
X = load(5); SP = X["SP"]; FONT = X["FONT"]
F8 = fps.font(8, FONT)
col = SP["col"]; FACE = col.crop((14, 4, 38, 38))
FACE = Image.composite(FACE, Image.new("RGBA", FACE.size, (44, 40, 38, 255)), FACE)
FPS = 30

def bubble(d, text, x, y):
    w = d.textlength(text, font=F8); d.rectangle((x - w / 2 - 3, y - 3, x + w / 2 + 3, y + 9), fill=(255, 255, 255), outline=(0, 0, 0))
    d.polygon([(x - 3, y + 9), (x + 3, y + 9), (x, y + 13)], fill=(255, 255, 255)); d.text((x - w / 2, y), text, font=F8, fill=(0, 0, 0))

# ---------------------------------------------------------------- scenes
def court(img, st, li, lt, ld, t, p):
    d = ImageDraw.Draw(img); camz = min(5.2, t * 0.42); bob = math.sin(t * 7) * 1.5 if camz < 5.2 else 0
    d.rectangle((0, 0, LW, HOR), fill=(70, 18, 26))
    img2 = fps.floor(img, camz, c1=(170, 40, 50), c2=(220, 180, 90), tile=0.6, fog=(60, 20, 26), fogd=14)
    img.paste(img2); d = ImageDraw.Draw(img)
    fps.wallstrip(d, 10.5, camz, col=(110, 24, 34), height=3.6)
    for z in range(2, 11, 2):
        for wx in (-1.6, 1.6): fps.pillar(d, wx, z, 0, camz, col=(214, 190, 130), dark=(160, 136, 90))
    fps.billboard(img, SP["isa"], 0.35, 9.0, 0, camz, height=1.75)
    fps.billboard(img, SP["ferd"], -0.45, 9.0, 0, camz, height=1.8)
    d = ImageDraw.Draw(img)
    if li == 2 and p > 0.6: bubble(d, "YES.", 250, 70)
    fps.hand(d, 400, 196 + bob, item="scroll", t=t); 

def sea(img, st, li, lt, ld, t, p, night=False):
    d = ImageDraw.Draw(img); bob = math.sin(t * 1.6) * 2.5
    if night: fps.sky(d, (10, 14, 40), (40, 50, 90)); fps.stars(d)
    else: fps.sky(d); fps.clouds(d, t)
    img.paste(fps.water(img, t, t * 0.8, *(((14, 24, 60), (30, 50, 100), (140, 160, 200), (40, 50, 90)) if night else ()))); d = ImageDraw.Draw(img)
    if night:
        d.ellipse((380, 20, 396, 36), fill=(240, 240, 220))
        if li >= 1: fps.island(d, 170, 110 if li == 2 else 80, 18 if li == 2 else 12, palms=3)
    for wx, wz in ((-6, 16), (5, 13)): fps.billboard(img, SP["ship"], wx, wz, 0, 0, height=2.2)
    d = ImageDraw.Draw(img); fps.deck(d, t, bob)
    for wx, wz, k in ((-0.85, 2.6, "sailor"), (0.95, 2.9, "esp0"), (-0.35, 3.6, "set1")): fps.billboard(img, SP[k], wx, wz, 0, 0, height=1.6, ground=0.05)
    d = ImageDraw.Draw(img)
    if not night and li == 1 and p > 0.4: bubble(d, "TURN BACK!", 110, 76)
    if night and li == 1 and p > 0.3: bubble(d, "LAND! LAND!", 110, 76)
    item = "book" if not night else "scope"
    fps.hand(d, 380 if item == "book" else 360, 200 + bob * 0.5, item=item, t=t)

def sea_night(*a): sea(*a, night=True)

LAND = [X["AMER"], X["EURAF"], X["GB"], X["IE"], X["CUBA"], X["HISP"]]
def route(img, st, li, lt, ld, t, p):
    path = [X["PALOS"], X["CANARY"], (-40, 26), (-74.5, 24.1)]
    prog = 0.12 + 0.18 * p if li == 0 else 0.3 + 0.62 * p
    fps.moba(img, t, (-84, 8, 8, 46), LAND, path=path, prog=prog, known_lon=-19, units=3, dots=[X["PALOS"], X["CANARY"]], fnt=F8, unit_name="COLUMBUS",
             labels=[("PALOS", -1, 36.5, (255, 255, 255)), ("CANARY ISLANDS", -15.5, 24.5, (255, 255, 255)), ("SPAIN", -2, 40.5, (240, 220, 120)), ("AFRICA", 0, 22, (240, 220, 120)),
                     ("UNKNOWN", -48, 36, (150, 150, 150)), ("ASIA?", -74, 30, (150, 150, 150)), ("TRADE WINDS >>>", -36, 18, (200, 230, 255))[0:1] and ("<<< TRADE WINDS", -36, 18, (200, 230, 255))],
             title="TACTICAL MAP")

STORY = [
  dict(draw=court, year="1492", place="CASTILE", lines=[
    ("My name is Christopher Columbus. For years, kings laughed at my plan.", dict(hp=100, gold=0, obj="WIN A ROYAL SPONSOR", mood="angry")),
    ("Sail west, I told them, and you will reach Asia.", dict()),
    ("In April, fourteen ninety-two, Queen Isabella finally said yes.", dict(done=True, mood="happy"))],
    caps=["My name is Christopher Columbus. For years, kings laughed at my plan.", "Sail west, I told them, and you will reach Asia.", "In April 1492, Queen Isabella finally said yes."]),
  dict(draw=route, year="1492", place="MAP", lines=[
    ("Here was my plan. First south, to the Canary Islands.", dict(obj="REACH THE INDIES", done=False, mood="ok")),
    ("Then west, riding the trade winds, into waters no map had ever shown.", dict())],
    caps=["Here was my plan. First south, to the Canary Islands.", "Then west, riding the trade winds, into waters no map had ever shown."]),
  dict(draw=sea, year="1492", place="ATLANTIC", lines=[
    ("August third. We left Palos with three small ships and about ninety men.", dict(obj="REACH THE INDIES", done=False, mood="ok")),
    ("Weeks passed, and still no land. My crew wanted to turn back.", dict(hp=62, mood="hurt")),
    ("So I kept two logbooks. In the one they saw, the distance was always shorter.", dict(mood="ok"))],
    caps=["August 3. We left Palos with three small ships and about ninety men.", "Weeks passed, and still no land. My crew wanted to turn back.", "So I kept two logbooks. In the one they saw, the distance was always shorter."]),
  dict(draw=sea_night, year="1492", place="OCT 12", lines=[
    ("October twelfth, two in the morning. A cry came from the Pinta.", dict()),
    ("Land! Land!", dict(hp=90, mood="happy")),
    ("We had reached the Indies. Or so I believed.", dict(done=True, gold=3))],
    caps=["October 12, two in the morning. A cry came from the Pinta.", "Land! Land!", "We had reached the Indies. Or so I believed."]),
]

def audio():
    durs = []
    for si, s in enumerate(STORY):
        ld = []
        for li, (sp, ev) in enumerate(s["lines"]):
            raw = f"{OUT}/aud/{hashlib.md5(sp.encode()).hexdigest()[:10]}.wav"; pad = f"{OUT}/aud/p{si}_{li}.wav"
            if not os.path.exists(raw): X["tts"](sp, raw)
            gap = 1.2 if li == len(s["lines"]) - 1 else 0.45
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", f"aresample=44100,apad=pad_dur={gap}", "-ac", "1", pad], check=True)
            dur = round(X["wavdur"](pad) * FPS) / FPS
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pad, "-af", f"apad=whole_dur={dur:.4f}", "-t", f"{dur:.4f}", pad + ".fit.wav"], check=True)
            ld.append(dur)
        durs.append(ld)
    return durs

def render(durs, check=False):
    st = dict(hp=100, gold=0, obj="", done=False, mood="ok", t=0.0); hpv = 100.0; goldv = 0.0
    tmp = f"{OUT}/video.mp4"
    if not check:
        proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LW * 4}x{LH * 4}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    T = 0.0
    for si, s in enumerate(STORY):
        sdur = sum(durs[si]); acc = 0.0
        for li, ld in enumerate(durs[si]):
            st.update(s["lines"][li][1]); st["year"], st["place"] = s["year"], s["place"]
            n = int(round(ld * FPS)); frames = [n // 2] if check else range(n)
            for fi in frames:
                lt = fi / FPS; t = acc + lt; p = lt / ld
                hpv += (st["hp"] - hpv) * 0.06; goldv += (st["gold"] - goldv) * 0.1
                img = Image.new("RGBA", (LW, LH), (0, 0, 0, 255))
                s["draw"](img, st, li, lt, ld, t, p)
                d = ImageDraw.Draw(img); d.fontmode = "1"
                fps.objective(d, st["obj"], F8, st.get("done", False))
                fps.subtitle(d, s["caps"][li], F8)
                hs = dict(st, hp=hpv, gold=round(goldv), t=T + t); fps.hud(img, hs, F8, F8, FACE)
                if t < 0.3: img = Image.blend(Image.new("RGBA", img.size, (0, 0, 0, 255)), img, t / 0.3)
                out = fps.scale_out(img)
                if check: out.save(f"{OUT}/chk_{si}_{li}.png")
                else: proc.stdin.write(out.tobytes())
            acc += ld
        T += sdur
    if not check: proc.stdin.close(); proc.wait()

if __name__ == "__main__":
    durs = audio()
    if len(sys.argv) > 1 and sys.argv[1] == "check": render(durs, True); print("check ok"); sys.exit()
    render(durs)
    total = sum(map(sum, durs))
    open(f"{OUT}/a.txt", "w").write("".join(f"file '{OUT}/aud/p{si}_{li}.wav.fit.wav'\n" for si in range(len(STORY)) for li in range(len(durs[si]))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/a.txt", "-c:a", "pcm_s16le", f"{OUT}/voice.wav"], check=True)
    X["music"](total, f"{OUT}/music.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/video.mp4", "-i", f"{OUT}/voice.wav", "-i", f"{OUT}/music.wav", "-filter_complex",
                    "[1:a]volume=-3dB[v];[2:a]volume=0.10[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=disabled[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{HERE}/fps_pilot_EN.mp4"], check=True)
    print("ok", round(total, 1))
