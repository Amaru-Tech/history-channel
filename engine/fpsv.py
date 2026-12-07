"""Vertical (9:16) first-person 'retro game' renderer for shorts, built on fps.py from the long-form engine.
Canvas 270x480, scaled x4 (nearest) to 1080x1920.
Layout: world view 0..VIEWB, black caption box below it, Doom-style HUD at the bottom (health, face, tribute/gold, year, place).
Safe margin: 22 px each side on this canvas (88 px in the final frame) for every name, character and caption."""
import math, random, textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import fps as _f

LW, LH, SC = 270, 480, 4
HOR = 150          # horizon
VIEWB = 336        # bottom of the world view
FOC = 150
SAFE = 22
# patch the long-form module so floor/water/billboard/sky work on the vertical canvas
_f.LW, _f.LH, _f.HOR, _f.HUDY, _f.FOC = LW, LH, HOR, VIEWB, FOC
_f._ys = np.arange(HOR + 1, VIEWB)[:, None].astype(np.float32)
_f._xs = np.arange(LW)[None, :].astype(np.float32)
_f._Z = _f.CAMH * FOC / (_f._ys - HOR)
floor, water, billboard, clouds, stars, rain, pillar = _f.floor, _f.water, _f.billboard, _f.clouds, _f.stars, _f.rain, _f.pillar
def sky(d, top=(70, 120, 200), bot=(170, 205, 235)): _f.sky(d, top, bot, HOR + 1)
def uv(camz, camx=0.0):
    """world lateral (u) and depth (v) for every floor pixel row HOR+1..VIEWB."""
    return (_f._xs - LW / 2) * _f._Z / FOC + camx, _f._Z + camz + 0 * _f._xs
def mix(a, b, mask):
    """rows of the floor: take b where mask is true, else a."""
    A = np.asarray(a).copy(); B = np.asarray(b); m = mask[..., None]
    A[HOR + 1:VIEWB] = np.where(m, B[HOR + 1:VIEWB], A[HOR + 1:VIEWB]); return Image.fromarray(A)
def scale_out(img): return img.convert("RGB").resize((LW * SC, LH * SC), Image.NEAREST)

def font(path, sz=8): return ImageFont.truetype(path, sz)
def tag(d, text, cx, y, fnt, fg=(0, 0, 0), bg=(240, 220, 120)):
    """name label, kept inside the safe area."""
    w = d.textlength(text, font=fnt); h = fnt.size; cx = min(max(cx, w / 2 + SAFE + 2), LW - SAFE - 2 - w / 2)
    d.rectangle((cx - w / 2 - 2, y - 2, cx + w / 2 + 1, y + h + 1), fill=bg); d.text((cx - w / 2, y), text, font=fnt, fill=fg)
def bubble(d, text, cx, y, fnt):
    w = d.textlength(text, font=fnt); cx = min(max(cx, w / 2 + SAFE + 4), LW - SAFE - 4 - w / 2)
    d.rectangle((cx - w / 2 - 4, y - 4, cx + w / 2 + 3, y + 11), fill=(255, 255, 255), outline=(0, 0, 0))
    d.polygon([(cx - 3, y + 11), (cx + 3, y + 11), (cx, y + 16)], fill=(255, 255, 255)); d.text((cx - w / 2, y), text, font=fnt, fill=(0, 0, 0))

def objective(d, text, fnt, done=False):
    if not text: return
    head = "OBJECTIVE COMPLETE" if done else "OBJECTIVE"
    w = max(d.textlength(head, font=fnt), d.textlength(text, font=fnt))
    d.rectangle((SAFE - 3, 26, SAFE + w + 4, 51), fill=(0, 0, 0))
    d.text((SAFE + 1, 29), head, font=fnt, fill=(120, 230, 120) if done else (240, 220, 120)); d.text((SAFE + 1, 40), text, font=fnt, fill=(255, 255, 255))

def caption(d, text, fnt, maxc=27):
    d.rectangle((0, VIEWB, LW, 408), fill=(0, 0, 0)); d.line((0, VIEWB, LW, VIEWB), fill=(240, 220, 120))
    if not text: return
    ls = textwrap.wrap(text, maxc)[:5]; lh = 12; y = 372 - lh * len(ls) / 2
    for k, ln in enumerate(ls):
        w = d.textlength(ln, font=fnt); d.text((LW / 2 - w / 2, y + k * lh), ln, font=fnt, fill=(255, 255, 255))

def hud(img, st, fnt, face, counter="TRIBUTE"):
    d = ImageDraw.Draw(img); d.fontmode = "1"; y0 = 408
    d.rectangle((0, y0, LW, LH), fill=(70, 64, 60))
    for y in range(y0, LH, 4):
        for x in range((y // 4) % 2 * 4, LW, 8): d.point((x, y), fill=(84, 78, 72))
    d.line((0, y0, LW, y0), fill=(160, 150, 140)); d.line((0, y0 + 1, LW, y0 + 1), fill=(30, 26, 24))
    d.rectangle((SAFE, y0 + 6, 112, y0 + 40), fill=(44, 40, 38), outline=(110, 102, 96))
    d.rectangle((158, y0 + 6, LW - SAFE, y0 + 40), fill=(44, 40, 38), outline=(110, 102, 96))
    hp = max(0, min(100, st["hp"]))
    d.text((SAFE + 4, y0 + 10), "HEALTH", font=fnt, fill=(200, 190, 170))
    d.rectangle((SAFE + 4, y0 + 24, 108, y0 + 34), fill=(30, 10, 10), outline=(0, 0, 0))
    d.rectangle((SAFE + 5, y0 + 25, SAFE + 5 + int((108 - SAFE - 6) * hp / 100), y0 + 33), fill=(220, 40, 40))
    fx = LW // 2 - face.width // 2; img.alpha_composite(face, (fx, y0 + 5)); d.rectangle((fx - 2, y0 + 3, fx + face.width + 1, y0 + 5 + face.height + 1), outline=(110, 102, 96))
    d.text((162, y0 + 10), counter, font=fnt, fill=(200, 190, 170))
    for k in range(3): d.ellipse((162 + k * 3, y0 + 25 - k * 2, 172 + k * 3, y0 + 34 - k * 2), fill=(240, 196, 40), outline=(140, 100, 10))
    d.text((182, y0 + 26), f"{int(st['gold']):,}", font=fnt, fill=(240, 200, 60))
    d.text((SAFE, y0 + 50), st.get("year", ""), font=fnt, fill=(170, 200, 230))
    pl = st.get("place", ""); d.text((LW - SAFE - d.textlength(pl, font=fnt), y0 + 50), pl, font=fnt, fill=(170, 200, 230))

def big_title(d, lines, fnt16, y=70, col=(240, 220, 120)):
    for k, (txt, fg, bg) in enumerate(lines):
        f = fnt16 if k < len(lines) - 1 or len(lines) == 1 else fnt16
        w = d.textlength(txt, font=f); d.rectangle((LW / 2 - w / 2 - 4, y + k * 24 - 4, LW / 2 + w / 2 + 3, y + k * 24 + 17), fill=bg)
        d.text((LW / 2 - w / 2, y + k * 24), txt, font=f, fill=fg)
