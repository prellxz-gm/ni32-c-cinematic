#!/usr/bin/env python3
"""Build entry.png for news-image-20261205 (ni32-C, Cinematic News Chronicle).

Renders a 1024x1024 front page for Saturday 5 December 2026 from PIL
vector scenes drawn in this file. Deterministic: no timestamps, no random
values, no network. Run: python3 build_entry.py  ->  assets/entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")

# ---- palette: cinematic newspaper ----
PAPER = (247, 241, 227, 255)
INK = (16, 24, 38, 255)          # deep navy masthead
INK2 = (30, 36, 48, 255)
CREAM = (244, 238, 222, 255)
GOLD = (201, 162, 39, 255)
CRIMSON = (163, 22, 33, 255)
SLATE = (84, 92, 104, 255)
RULE = (196, 186, 164, 255)
CARD_BG = (255, 253, 247, 255)
WHY_BG = (250, 240, 210, 255)
MAP_BG = (226, 236, 242, 255)
DC_BG = (238, 232, 216, 255)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_R = lambda s: font("DejaVuSans.ttf", s)

def vgrad(img, box, c1, c2):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    base = Image.new("RGB", (1, h))
    px = base.load()
    for y in range(h):
        t = y / (h - 1)
        px[0, y] = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    base = base.resize((x1 - x0, h))
    img.paste(base, (x0, y0))

def wrap(d, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit width."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_lines(d, text, fnt, width, max_lines, shrink_to=7):
    """Wrap text; shrink font until it fits max_lines. Returns (font, lines)."""
    size = fnt.size
    bold = "Bold" in (fnt.getname()[1] if len(fnt.getname()) > 1 else "")
    fname = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    while size > shrink_to:
        f = font(fname, size)
        lines = wrap(d, text, f, width)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    f = font(fname, size)
    return f, wrap(d, text, f, width)[:max_lines]

def draw_text_block(d, x, y, text, fnt, width, max_lines, fill, lh=None):
    f, lines = fit_lines(d, text, fnt, width, max_lines)
    if " ".join(lines) != " ".join(text.split()):
        print("WARNING TRUNCATED:", text[:60])
    lh = lh or int(f.size * 1.25)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=f, fill=fill)
    return y + len(lines) * lh

def badge(d, x, y, text, fill=CRIMSON, fg=(255, 255, 255, 255)):
    f = F_B(11)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + 12, y + 18], radius=3, fill=fill)
    d.text((x + 6, y + 3), text, font=f, fill=fg)

def num_chip(d, x, y, n, fill=INK, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill, outline=GOLD, width=2)
    f = F_B(12)
    t = str(n)
    d.text((x + r - d.textlength(t, font=f) / 2, y + 4), t, font=f, fill=(255, 255, 255, 255))

def skyline(d, x, ybase, heights, wdt, color):
    x0 = x
    for h in heights:
        d.rectangle([x0, ybase - h, x0 + wdt, ybase], fill=color)
        x0 += wdt + 2

def smoke(img, x, y, w, h, alpha=110):
    w, h = int(w), int(h)
    x, y = int(x), int(y)
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for i, (cx, cy, r) in enumerate([(w * .3, h * .7, h * .28), (w * .5, h * .5, h * .34),
                                     (w * .68, h * .32, h * .3), (w * .45, h * .25, h * .24)]):
        od.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 125, 135, alpha))
    img.paste(ov, (x, y), ov)


# ---- scenes: flat cinematic illustrations, one per picture card ----
def scene_reko(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    # brighter dusk sky (fix: lead was near-black at 256px thumbnail)
    vgrad(img, (0, 0, w, h), (108, 68, 86), (246, 178, 106))
    d.ellipse([w * .68, h * .02, w * .90, h * .38], fill=(250, 196, 116))
    d.ellipse([w * .72, h * .08, w * .86, h * .32], fill=(255, 226, 170))
    d.polygon([(0, h * .62), (w * .18, h * .38), (w * .36, h * .62)], fill=(122, 78, 96))
    d.polygon([(w * .28, h * .62), (w * .52, h * .30), (w * .78, h * .62)], fill=(96, 60, 84))
    d.polygon([(w * .62, h * .62), (w * .86, h * .42), (w, h * .62)], fill=(112, 72, 90))
    d.rectangle([0, h * .62, w, h], fill=(150, 106, 70))
    # mine headframe silhouette
    bx, by = w * .44, h * .62
    d.line([bx, by, bx + 8, by - h * .34], fill=(44, 30, 38), width=4)
    d.line([bx + 22, by, bx + 14, by - h * .34], fill=(44, 30, 38), width=4)
    d.line([bx - 2, by - h * .30, bx + 24, by - h * .30], fill=(44, 30, 38), width=3)
    d.line([bx + 2, by - h * .16, bx + 22, by - h * .30], fill=(44, 30, 38), width=2)
    # helicopter + searchlight (larger, brighter beam)
    hx, hy = w * .15, h * .18
    d.ellipse([hx, hy, hx + 34, hy + 13], fill=(36, 26, 32))
    d.line([hx + 34, hy + 6, hx + 66, hy + 6], fill=(36, 26, 32), width=2)
    d.line([hx - 18, hy + 3, hx + 18, hy + 3], fill=(36, 26, 32), width=3)
    d.polygon([(hx + 8, hy + 13), (hx + 16, hy + 13), (hx + 44, h * .62), (hx + 28, h * .62)],
              fill=(255, 244, 190, 150))
    # camp tents
    for tx in (w * .62, w * .72, w * .82):
        d.polygon([(tx, h * .78), (tx + 16, h * .62), (tx + 32, h * .78)], fill=(232, 220, 190))
    return img

def scene_forthood(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (38, 52, 78), (120, 138, 168))
    d.ellipse([w * .78, h * .10, w * .90, h * .28], fill=(232, 228, 210))
    # courthouse pediment + columns
    d.polygon([(w * .08, h * .42), (w * .5, h * .20), (w * .92, h * .42)], fill=(228, 222, 205))
    d.rectangle([w * .08, h * .42, w * .92, h * .48], fill=(210, 202, 182))
    for cx in (w * .16, w * .34, w * .52, w * .70):
        d.rectangle([cx, h * .48, cx + 12, h * .86], fill=(236, 230, 214))
    d.rectangle([w * .08, h * .86, w * .92, h * .92], fill=(210, 202, 182))
    d.rectangle([0, h * .92, w, h], fill=(52, 58, 74))
    # small US flag
    fx, fy = w * .06, h * .10
    for i in range(7):
        d.rectangle([fx, fy + i * 3, fx + 34, fy + i * 3 + 3],
                    fill=(178, 34, 52) if i % 2 == 0 else (240, 240, 240))
    d.rectangle([fx, fy, fx + 14, fy + 12], fill=(60, 59, 110))
    return img

def scene_kyiv(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (14, 20, 36), (64, 52, 66))
    d.ellipse([w * .82, h * .08, w * .92, h * .24], fill=(226, 220, 200))
    smoke(img, w * .10, 0, w * .55, h * .55, alpha=120)
    smoke(img, w * .55, h * .05, w * .4, h * .45, alpha=100)
    skyline(d, w * .04, h * .82, [34, 52, 28, 62, 40, 48, 30, 58, 36], 14, (24, 28, 44))
    # dam across the river
    d.rectangle([0, h * .82, w, h * .88], fill=(40, 46, 62))
    d.rectangle([0, h * .88, w, h], fill=(58, 88, 118))
    for i in range(6):
        d.rectangle([w * .08 + i * w * .15, h * .82, w * .10 + i * w * .15, h * .88],
                    fill=(120, 160, 200))
    d.polygon([(w * .30, h * .82), (w * .34, h * .82), (w * .44, h * .60), (w * .38, h * .60)],
              fill=(255, 220, 130, 120))
    return img

def scene_riyadh(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (10, 14, 32), (52, 40, 74))
    for sx, sy in [(w * .12, h * .14), (w * .30, h * .08), (w * .55, h * .18), (w * .88, h * .10),
                   (w * .70, h * .06), (w * .42, h * .22)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(240, 240, 220))
    # interceptor burst + missile streak
    bx, by = w * .62, h * .30
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([bx, by, bx + dx * 16, by + dy * 16], fill=(255, 214, 120), width=2)
    d.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=(255, 240, 190))
    d.line([w * .05, h * .55, bx - 8, by + 4], fill=(255, 170, 90), width=3)
    d.ellipse([w * .05 - 4, h * .55 - 4, w * .05 + 4, h * .55 + 4], fill=(255, 200, 120))
    skyline(d, w * .03, h * .92, [40, 66, 30, 84, 44, 58, 36, 72, 42], 14, (18, 22, 40))
    d.rectangle([0, h * .92, w, h], fill=(24, 26, 40))
    return img

def scene_tanker(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (244, 166, 84), (168, 92, 60))
    d.ellipse([w * .70, h * .10, w * .84, h * .30], fill=(255, 228, 170))
    d.rectangle([0, h * .58, w, h], fill=(46, 84, 116))
    for i in range(5):
        d.line([0, h * (.64 + i * .07), w, h * (.64 + i * .07)], fill=(70, 110, 142), width=2)
    # tanker silhouette
    d.rectangle([w * .12, h * .46, w * .86, h * .60], fill=(28, 30, 38))
    d.rectangle([w * .18, h * .38, w * .30, h * .46], fill=(28, 30, 38))
    d.rectangle([w * .68, h * .40, w * .78, h * .46], fill=(28, 30, 38))
    d.line([w * .72, h * .40, w * .72, h * .28], fill=(28, 30, 38), width=3)
    # flare glow on deck
    d.ellipse([w * .44 - 12, h * .40 - 12, w * .44 + 12, h * .40 + 12], fill=(255, 190, 80))
    d.ellipse([w * .44 - 5, h * .40 - 5, w * .44 + 5, h * .40 + 5], fill=(255, 240, 180))
    smoke(img, w * .38, h * .06, w * .3, h * .34, alpha=110)
    return img

def scene_fujian(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (40, 44, 52), (96, 88, 78))
    d.rectangle([0, h * .30, w, h], fill=(58, 56, 52))
    # tunnel mouth
    d.pieslice([w * .14, h * .12, w * .86, h * .98], 180, 360, fill=(18, 18, 22))
    d.pieslice([w * .20, h * .22, w * .80, h * .98], 180, 360, fill=(8, 8, 10))
    smoke(img, w * .24, h * .10, w * .52, h * .42, alpha=130)
    # bus silhouette inside tunnel + headlights
    d.rounded_rectangle([w * .30, h * .62, w * .70, h * .80], radius=6, fill=(120, 118, 110))
    for wx in (w * .34, w * .44, w * .54):
        d.rectangle([wx, h * .66, wx + 12, h * .72], fill=(200, 190, 160))
    d.ellipse([w * .68, h * .74, w * .72, h * .78], fill=(255, 240, 170))
    d.polygon([(w * .70, h * .76), (w * .86, h * .70), (w * .86, h * .82), (w * .70, h * .78)],
              fill=(255, 240, 170, 70))
    d.rectangle([0, h * .92, w, h], fill=(36, 34, 32))
    return img

def scene_gambia(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (126, 190, 226), (246, 220, 160))
    d.ellipse([w * .76, h * .08, w * .90, h * .28], fill=(255, 226, 130))
    d.ellipse([0, h * .55, w * .5, h * 1.05], fill=(112, 164, 90))
    d.ellipse([w * .45, h * .62, w, h * 1.1], fill=(92, 142, 76))
    # ballot drums
    for i, cx in enumerate((w * .16, w * .42, w * .68)):
        col = [(200, 60, 60), (60, 110, 200), (240, 180, 40)][i]
        d.ellipse([cx, h * .52, cx + 52, h * .62], fill=col)
        d.rectangle([cx, h * .57, cx + 52, h * .86], fill=(70, 78, 88))
        d.ellipse([cx, h * .81, cx + 52, h * .91], fill=(52, 58, 66))
        d.ellipse([cx + 18, h * .54, cx + 34, h * .60], fill=(30, 30, 34))
    # marbles in the air
    for mx, my, mc in [(w * .24, h * .30, (200, 60, 60)), (w * .50, h * .24, (60, 110, 200)),
                       (w * .76, h * .32, (240, 180, 40)), (w * .62, h * .18, (90, 180, 90))]:
        d.ellipse([mx, my, mx + 12, my + 12], fill=mc, outline=(255, 255, 255), width=1)
    return img

def scene_worldcup(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (16, 40, 70), (40, 110, 90))
    # floodlights
    for lx in (w * .10, w * .90):
        d.line([lx, h * .10, lx, h * .34], fill=(220, 224, 230), width=3)
        d.rectangle([lx - 14, h * .06, lx + 14, h * .12], fill=(255, 250, 220))
    # stadium bowl
    d.ellipse([w * .05, h * .42, w * .95, h * .95], fill=(210, 214, 220))
    d.ellipse([w * .12, h * .48, w * .88, h * .88], fill=(34, 120, 74))
    d.ellipse([w * .30, h * .58, w * .70, h * .82], outline=(240, 240, 240), width=2)
    # ball
    bx, by, br = w * .5, h * .62, 16
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=(250, 250, 250), outline=(30, 30, 30), width=2)
    d.polygon([(bx, by - 7), (bx + 7, by - 2), (bx + 4, by + 6), (bx - 4, by + 6), (bx - 7, by - 2)],
              fill=(30, 30, 30))
    # confetti
    for cx, cy, cc in [(w * .2, h * .3, (255, 200, 60)), (w * .35, h * .2, (220, 60, 60)),
                       (w * .65, h * .22, (60, 140, 220)), (w * .8, h * .3, (255, 255, 255)),
                       (w * .5, h * .14, (255, 200, 60))]:
        d.rectangle([cx, cy, cx + 6, cy + 3], fill=cc)
    return img

def scene_gaza(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (88, 104, 122), (150, 160, 168))
    d.ellipse([w * .72, h * .06, w * .86, h * .24], fill=(210, 208, 196))
    for rx in range(0, w, 18):
        d.line([rx, h * .05, rx - 8, h * .35], fill=(200, 208, 216), width=1)
    d.rectangle([0, h * .66, w, h], fill=(96, 122, 140))
    for i in range(4):
        d.line([0, h * (.72 + i * .07), w, h * (.72 + i * .07)], fill=(120, 146, 164), width=1)
    # tents in floodwater
    for i, tx in enumerate((w * .08, w * .32, w * .56, w * .78)):
        c = (226, 220, 200) if i % 2 == 0 else (196, 202, 208)
        d.polygon([(tx, h * .68), (tx + 20, h * .48), (tx + 40, h * .68)], fill=c)
        d.polygon([(tx + 4, h * .68), (tx + 20, h * .54), (tx + 36, h * .68)], fill=(120, 126, 130))
        d.polygon([(tx, h * .68), (tx + 20, h * .70), (tx + 40, h * .68), (tx + 34, h * .76),
                   (tx + 6, h * .76)], fill=(150, 158, 160))
    return img

def scene_mi6(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (18, 28, 52), (64, 84, 122))
    skyline(d, w * .04, h * .55, [26, 44, 20, 56, 32, 48, 24], 13, (28, 38, 66))
    d.polygon([(w * .78, h * .55), (w * .84, h * .18), (w * .90, h * .55)], fill=(28, 38, 66))
    # podium + speaker silhouette
    d.rectangle([w * .38, h * .62, w * .62, h * .92], fill=(24, 30, 48))
    d.rectangle([w * .36, h * .58, w * .64, h * .64], fill=(201, 162, 39))
    d.ellipse([w * .46, h * .36, w * .54, h * .48], fill=(40, 44, 56))
    d.polygon([(w * .42, h * .48), (w * .58, h * .48), (w * .62, h * .60), (w * .38, h * .60)],
              fill=(40, 44, 56))
    d.line([w * .56, h * .52, w * .62, h * .44], fill=(220, 220, 220), width=2)
    d.ellipse([w * .60, h * .42, w * .65, h * .47], fill=(220, 220, 220))
    # warning triangle
    d.polygon([(w * .10, h * .80), (w * .17, h * .66), (w * .24, h * .80)], fill=(240, 190, 40))
    d.text((w * .155, h * .70), "!", font=F_B(12), fill=(20, 20, 20))
    return img

def scene_beirut(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (226, 150, 80), (120, 70, 60))
    d.ellipse([w * .76, h * .08, w * .90, h * .28], fill=(255, 220, 150))
    skyline(d, w * .03, h * .72, [36, 54, 28, 64, 40, 50, 32], 14, (74, 52, 52))
    d.rectangle([0, h * .72, w, h], fill=(52, 44, 44))
    # flags
    for i, fx in enumerate((w * .16, w * .44, w * .72)):
        d.line([fx, h * .30, fx, h * .74], fill=(240, 240, 240), width=2)
        d.rectangle([fx, h * .32, fx + 34, h * .46], fill=(250, 210, 40) if i % 2 == 0 else (40, 140, 70))
    # crowd silhouettes
    for cx in range(int(w * .08), int(w * .92), 18):
        d.ellipse([cx, h * .78, cx + 8, h * .86], fill=(24, 20, 22))
        d.rectangle([cx - 1, h * .86, cx + 9, h * .98], fill=(24, 20, 22))
    smoke(img, w * .60, h * .40, w * .34, h * .34, alpha=100)
    return img

def scene_greece(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (30, 44, 74), (90, 120, 150))
    # faint Athens columns
    for cx in (w * .10, w * .22, w * .34):
        d.rectangle([cx, h * .30, cx + 8, h * .62], fill=(150, 160, 175))
    d.rectangle([w * .06, h * .24, w * .44, h * .30], fill=(150, 160, 175))
    # laptop with warning
    d.rectangle([w * .50, h * .34, w * .94, h * .74], fill=(16, 20, 32))
    d.rectangle([w * .52, h * .36, w * .92, h * .72], fill=(200, 60, 60))
    d.polygon([(w * .68, h * .66), (w * .72, h * .44), (w * .76, h * .66)], fill=(255, 220, 60))
    d.text((w * .705, h * .50), "!", font=F_B(14), fill=(20, 20, 20))
    d.polygon([(w * .46, h * .74), (w * .98, h * .74), (w * .94, h * .80), (w * .50, h * .80)],
              fill=(40, 46, 60))
    d.text((w * .52, h * .76), "", font=F_R(8), fill=(255, 255, 255))
    return img

def scene_guterres(w, h):
    img = Image.new("RGB", (w, h)); d = ImageDraw.Draw(img)
    vgrad(img, (0, 0, w, h), (20, 34, 62), (70, 100, 138))
    # flags row
    for i, fc in enumerate([(60, 110, 200), (200, 60, 60), (240, 200, 60), (60, 160, 90),
                            (200, 120, 40), (120, 80, 180), (60, 110, 200)]):
        fx = w * .06 + i * w * .13
        d.line([fx + 8, h * .18, fx + 8, h * .46], fill=(220, 220, 220), width=2)
        d.rectangle([fx + 8, h * .20, fx + 30, h * .32], fill=fc)
    # UN-style podium + speaker
    d.rectangle([w * .36, h * .58, w * .64, h * .92], fill=(30, 44, 70))
    d.ellipse([w * .44, h * .62, w * .56, h * .70], fill=(201, 162, 39))
    d.ellipse([w * .465, h * .44, w * .535, h * .54], fill=(44, 48, 60))
    d.polygon([(w * .44, h * .54), (w * .56, h * .54), (w * .60, h * .62), (w * .40, h * .62)],
              fill=(44, 48, 60))
    d.line([w * .54, h * .50, w * .60, h * .42], fill=(220, 220, 220), width=2)
    d.ellipse([w * .58, h * .40, w * .63, h * .45], fill=(220, 220, 220))
    return img


# ---- story data (all figures verified in research-5dec.md / live checks) ----
# cards: (n, scene_fn, badge, headline, body, tag, why_or_None)
CARDS = [
    (1, scene_reko, "8 EXECUTED",
     "Hostage crisis at a giant copper-gold mine",
     "Militants storm the Barrick-run Reko Diq mine overnight; about 30 workers seized. Special forces free 950+ people; 8 hostages are executed.",
     "CONFIRMED \u00b7 CNN / AP",
     "Foreign workers targeted at one of the world's largest undeveloped copper-gold deposits \u2014 a blow to investment in Balochistan."),
    (2, scene_forthood, "FIRST SINCE 1961",
     "Firing squad ends a 17-year case",
     "Nidal Hasan, 56, is executed by a 14-soldier firing squad at 13:17 CT. He killed 13 in 2009.",
     "OFFICIAL \u00b7 US ARMY / AP",
     "First US military execution in 65 years; the Supreme Court refused a stay on Friday."),
    (3, scene_kyiv, "12 KILLED",
     "Russia hits Kyiv and a Dnipro dam",
     "Overnight strikes kill 12 across Ukraine: 25 cruise missiles, 123 drones. The Kaniv dam is hit and closed.",
     "CONFIRMED \u00b7 REUTERS",
     "A new escalation against civilian infrastructure; Kyiv urges allies to send Patriots."),
    (4, scene_riyadh, "3RD NIGHT",
     "Houthi missile at Riyadh shot down",
     "Saudi defences down a missile and drone bound for Riyadh; a second strike hits Farasan pier, no casualties.",
     "OFFICIAL \u00b7 SAUDI COALITION", None),
    (5, scene_tanker, "3 TANKERS",
     "Third tanker hit off Fujairah in 24 hours",
     "MT Desh Viraat is struck 18 nautical miles off Fujairah at 04:56 UTC; fire out, all 33 Indian crew safe.",
     "REPORTED \u00b7 UKMTO", None),
    (6, scene_fujian, "26 DEAD",
     "Tunnel fire death toll reaches 26",
     "A truck tyre fire traps 58 vehicles in the 2.4 km Jikeng tunnel; 26 bus passengers die and 10 are hurt.",
     "CONFIRMED \u00b7 XINHUA / AFP", None),
    (7, scene_gambia, "1.15M VOTERS",
     "A nation votes with marbles",
     "1,146,474 voters drop glass marbles into steel drums as Barrow seeks a third term. Polls 08:00\u201317:00 GMT.",
     "CONFIRMED \u00b7 REUTERS", None),
    (8, scene_worldcup, "48 TEAMS",
     "World Cup 2026: 48 teams, 12 groups",
     "First 48-team World Cup drawn: Mexico v South Africa open 11 June; Trump receives the first FIFA Peace Prize.",
     "OFFICIAL \u00b7 FIFA", None),
    (9, scene_gaza, "220,000 HIT",
     "Storm floods 12 displacement camps",
     "Heavy rain swamps 103,630 tents sheltering 220,000+ displaced people; 150,000 aid tents wait outside Gaza.",
     "REPORTED \u00b7 GAZA AUTHORITIES", None),
    (10, scene_mi6, "AI PERIL",
     "MI6 chief warns of AI peril",
     "MI6 chief Blaise Metreweli tells the Doha Forum AI could speed access to chemical and biological weapons.",
     "OFFICIAL \u00b7 GOV.UK", None),
    (11, scene_beirut, "DAY 5",
     "Hezbollah launches \u2018defend existence\u2019 campaign",
     "Naim Qassem vows protests over an explosives-smuggling case; supporters block a Beirut road with burning tyres.",
     "CONFIRMED \u00b7 REUTERS", None),
    (12, scene_greece, "3 HRS OFFLINE",
     "Greece tax portal offline after cyberattack",
     "The myAADE portal is taken down for ~3 hours after an attack on government systems; no confirmed data leak.",
     "REPORTED \u00b7 BBC", None),
    (13, scene_guterres, "UN CHIEF",
     "Guterres: expansion destabilises region",
     "The UN chief accuses Israel of collective punishment in Gaza, urges a Palestinian state, and condemns Iran.",
     "CONFIRMED \u00b7 AP", None),
]

# briefs 14-36: (n, place, text) — one line each
BRIEFS = [
    (14, "PLATEAU", "30 killed in village attacks; 1,000 houses burnt."),
    (15, "SAN ANTONIO", "ICE victim named, 48, stable; two relatives held."),
    (16, "WASHINGTON", "Trump names Mike Waltz press secretary from 1 Jan."),
    (17, "CALIFORNIA", "Forest renamed \u201cJohn Wayne National Forest\u201d."),
    (18, "INDIA", "SpiceJet halts scheduled flights 5\u201310 Dec."),
    (19, "DOHA", "Forum opens: 6,750 delegates from 126 nations."),
    (20, "LONDON", "Chelsea 3\u20130 Liverpool; Caicedo 17\u2019, Emegha 82\u2019, Estevao 87\u2019."),
    (21, "ABU DHABI", "Hadjar\u2019s maiden F1 pole, 1:23.956, beats Antonelli."),
    (22, "MARKETS", "Bitcoin hits $40,833, lowest since Jan 2024."),
    (23, "OIL", "Brent $91.63/bbl at Friday\u2019s close, down from $102+."),
    (24, "KYIV", "Rolling blackouts nationwide from Sunday."),
    (25, "GAZA", "150,000 aid tents held outside Gaza awaiting clearance."),
    (26, "GAZA", "Ceasefire \u201cbarely holding\u201d; 1,500+ killed since it began."),
    (27, "LONDON", "MI6: Russia lost 1.6m casualties, 600,000+ dead."),
    (28, "DOHA", "Lavrov speaks hours after the MI6 chief\u2019s warning."),
    (29, "HORMUZ", "F-16 probe: US weighs friendly fire; Iran claims clash."),
    (30, "HORMUZ", "Trump on the jet: \u201cWe don\u2019t know exactly yet.\u201d"),
    (31, "INDIA", "SpiceJet cut to 20 flights a day; ~6 jets flying."),
    (32, "NIGERIA", "Plateau campaigning halted; thousands displaced."),
    (33, "ATHENS", "Ministry sites also hit in attacks on 30 Nov."),
    (34, "CALIFORNIA", "County voted 3\u20132 to strip Wayne from airport."),
    (35, "ZAPORIZHZHIA", "IAEA truce opens repairs after 28th blackout."),
    (36, "DOHA", "Guterres proposes US\u2013Iran ceasefire over Hormuz."),
]

STATS = [
    ("1,146,474", "GAMBIA REGISTERED VOTERS"),
    ("12", "KILLED IN KYIV STRIKES"),
    ("8", "HOSTAGES EXECUTED, REKO DIQ"),
    ("26", "DEAD, FUJIAN TUNNEL FIRE"),
    ("6,750", "DELEGATES, DOHA FORUM"),
    ("$40,833", "BTC SAT LOW, 13:09 UTC"),
    ("1961", "LAST US MILITARY EXECUTION"),
]

TIMELINE = [
    ("01:45", "Kyiv strikes begin"),
    ("04:56", "Tanker hit off Fujairah"),
    ("08:00", "Gambia polls open"),
    ("12:45", "Greece tax portal offline"),
    ("13:09", "BTC $40,833 low"),
    ("17:00", "World Cup draw"),
    ("19:17", "Fort Hood execution"),
]

DATECHECK = [
    "F-16 crash \u2014 Fri 4 Dec (Sat: claims & probe only) \u00b7 Sarov blast \u2014 3 Dec \u00b7 Putin\u2013Modi Delhi deals \u2014 4 Dec \u00b7 Papua unrest, 62 dead \u2014 1\u20132 Dec \u00b7 Bolton sentenced \u2014 4 Dec \u00b7 Yoon sentence cut \u2014 4 Dec",
    "US payrolls \u22126,000 \u2014 4 Dec \u00b7 Cuba leaflets \u2014 4 Dec \u00b7 Chess Game 10 \u2014 rest day; played 6 Dec \u00b7 India\u2013US trade \u2018final\u2019 \u2014 unverified \u00b7 Lagarde to WEF \u2014 4 Dec \u00b7 Tunisia boat, 23 dead \u2014 4 Dec",
]

# world map: land intervals per row (96 cols x 40 rows, equirectangular)
LAND = {
    3: [(10, 26)], 4: [(7, 30)], 5: [(6, 31)], 6: [(5, 30), (60, 86)],
    7: [(6, 28), (54, 88)], 8: [(8, 26), (48, 50), (55, 90)],
    9: [(10, 24), (52, 93)], 10: [(12, 23), (50, 94)],
    11: [(14, 22), (48, 95)], 12: [(16, 22), (47, 95)],
    13: [(18, 24), (46, 94)], 14: [(20, 26), (45, 93)],
    15: [(22, 27), (44, 60), (62, 90)], 16: [(23, 28), (44, 59), (64, 88)],
    17: [(24, 29), (43, 58), (66, 86)], 18: [(24, 30), (43, 57), (70, 84)],
    19: [(25, 30), (44, 56)], 20: [(25, 31), (45, 56)],
    21: [(26, 31), (45, 57)], 22: [(26, 30), (46, 57)],
    23: [(27, 30), (47, 56)], 24: [(27, 29), (47, 55)],
    25: [(28, 29), (48, 54)], 26: [(28, 29), (48, 53)],
    27: [(28, 29), (49, 52)], 28: [(28, 29), (80, 88)],
    29: [(80, 88)], 30: [(81, 87)], 31: [(82, 86)],
}
# pins: (n, col, row)
PINS = [(1, 67, 12), (2, 22, 14), (3, 56, 8), (4, 59, 17), (5, 65, 14),
        (6, 80, 15), (7, 44, 19), (8, 28, 11), (9, 57, 13), (10, 61, 16),
        (11, 58, 12), (12, 54, 11), (13, 63, 17)]
# labels: (n, col, row, text, dx, dy) — dx/dy offset from the pin centre.
# RIYADH sits below-left of its pin so it cannot collide with the DOHA label.
PIN_LABELS = [(3, 56, 8, "KYIV", 9, -10), (7, 44, 19, "BANJUL", 9, -10),
              (6, 80, 15, "FUJIAN", 9, -10), (8, 28, 11, "WASH. DC", 9, -10),
              (2, 22, 14, "TEXAS", 9, -10), (13, 63, 17, "DOHA", -4, 9),
              (4, 59, 17, "RIYADH", -30, 9), (5, 65, 14, "FUJAIRAH", 9, -10)]

# ---- layout ----
def draw_card(img, x, y, w, h, n, scene_fn, bdg, headline, body, tag, why=None):
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=(200, 190, 168), width=1)
    lead = why is not None
    art_h = 72 if lead else 56
    art = scene_fn(w - 2, art_h)
    img.paste(art, (x + 1, y + 1))
    num_chip(d, x + 6, y + 6, n)
    badge(d, x + w - 8 - d.textlength(bdg, font=F_B(11)) - 12, y + 6, bdg)
    ty = y + art_h + 5
    f, lines = fit_lines(d, headline, F_B(14 if lead else 12), w - 14, 2)
    for i, ln in enumerate(lines):
        d.text((x + 7, ty + i * int(f.size * 1.22)), ln, font=f, fill=INK2)
    ty += len(lines) * int(f.size * 1.22) + 2
    ty = draw_text_block(d, x + 7, ty, body, F_R(9), w - 14,
                         2 if lead else 3, INK2)
    if lead:
        wy = y + h - 58
        d.rectangle([x + 7, wy, x + w - 7, y + h - 24], fill=WHY_BG,
                    outline=GOLD, width=1)
        d.text((x + 12, wy + 2), "WHY IT MATTERS", font=F_B(8), fill=(140, 100, 10))
        draw_text_block(d, x + 12, wy + 13, why, F_R(9), w - 24, 2, INK2, lh=10)
    d.text((x + 7, y + h - 15), tag, font=F_B(8), fill=SLATE)

def draw_map(img, x, y, w, h):
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + w, y + h], fill=MAP_BG, outline=(200, 190, 168), width=1)
    d.text((x + 10, y + 6), "WHERE IT HAPPENED \u2014 WORLD MAP", font=F_B(10), fill=INK2)
    d.text((x + w - 10 - d.textlength("10 & 13 \u00b7 DOHA", font=F_R(8)), y + 7),
           "10 & 13 \u00b7 DOHA", font=F_R(8), fill=SLATE)
    mx, my, mw, mh = x + 8, y + 24, w - 16, h - 30
    cw, ch = mw / 96.0, mh / 40.0
    for r, spans in LAND.items():
        for c0, c1 in spans:
            for c in range(c0, c1 + 1):
                cx, cy = mx + c * cw + cw / 2, my + r * ch + ch / 2
                d.ellipse([cx - 1.3, cy - 1.3, cx + 1.3, cy + 1.3], fill=(96, 116, 136))
    for n, c, r in PINS:
        px, py = mx + c * cw + cw / 2, my + r * ch + ch / 2
        d.ellipse([px - 6.5, py - 6.5, px + 6.5, py + 6.5], fill=CRIMSON,
                  outline=(255, 255, 255), width=1)
        f = F_B(8)
        t = str(n)
        d.text((px - d.textlength(t, font=f) / 2, py - 4.5), t, font=f, fill=(255, 255, 255))
    for n, c, r, lab, dx, dy in PIN_LABELS:
        px, py = mx + c * cw + cw / 2, my + r * ch + ch / 2
        lx = px + dx
        if dx > 0:
            lx = min(lx, x + w - 46)
        d.text((lx, py + dy), lab, font=F_B(7), fill=INK2)

def draw_also(img, x, y, w, h):
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=(200, 190, 168), width=1)
    d.text((x + 10, y + 6), "ALSO TODAY \u2014 23 BRIEFS", font=F_B(10), fill=INK2)
    d.text((x + w - 10 - d.textlength("numbered 14\u201336", font=F_R(8)), y + 7),
           "numbered 14\u201336", font=F_R(8), fill=SLATE)
    col_w = (w - 20 - 10) // 2
    fnum, fbody = F_B(8), F_R(8)
    for i, (n, place, text) in enumerate(BRIEFS):
        col = i // 12
        row = i % 12
        bx = x + 10 + col * (col_w + 10)
        by = y + 24 + row * 14
        d.text((bx, by), "%d \u00b7" % n, font=fnum, fill=CRIMSON)
        tx = bx + d.textlength("%d \u00b7 " % n, font=fnum)
        d.text((tx, by), place + " \u2014 ", font=fnum, fill=INK2)
        tx += d.textlength(place + " \u2014 ", font=fnum)
        d.text((tx, by), text, font=fbody, fill=INK2)

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([10, 10, 1014, 88], fill=INK)
    d.rectangle([10, 88, 1014, 91], fill=GOLD)
    d.text((26, 24), "THE SATURDAY CHRONICLE", font=F_SERIF_B(34), fill=CREAM)
    d.text((26, 62), "THE WORLD IN ONE DAY", font=F_B(11), fill=GOLD)
    dt = "5 DECEMBER 2026"
    d.text((1014 - 26 - d.textlength(dt, font=F_SERIF_B(28)), 20), dt,
           font=F_SERIF_B(28), fill=CREAM)
    d.text((1014 - 26 - d.textlength("SATURDAY", font=F_B(11)), 60), "SATURDAY",
           font=F_B(11), fill=GOLD)
    # kicker
    d.text((16, 97), "36 DATED STORIES  \u00b7  13 DRAWN SCENES  \u00b7  WORLD MAP  \u00b7  DATE CHECK  \u00b7  EVERY FIGURE SOURCED",
           font=F_B(11), fill=SLATE)
    # stats strip
    sy = 116
    d.rectangle([16, sy, 1008, sy + 44], fill=CARD_BG, outline=RULE, width=1)
    cw = 992 / 7.0
    for i, (num, lab) in enumerate(STATS):
        cx = 16 + i * cw
        d.text((cx + 8, sy + 5), num, font=F_B(19), fill=CRIMSON if i in (1, 2, 3, 5) else INK)
        for j, ln in enumerate(wrap(d, lab, F_B(8), cw - 16)):
            d.text((cx + 8, sy + 26 + j * 9), ln, font=F_B(8), fill=SLATE)
        if i:
            d.line([cx, sy + 6, cx, sy + 38], fill=RULE, width=1)
    # timeline
    ty = 172
    d.text((16, ty), "SATURDAY IN UTC", font=F_B(9), fill=SLATE)
    d.line([150, ty + 7, 1008, ty + 7], fill=RULE, width=2)
    tw = (1008 - 150) / 7.0
    for i, (tm, lab) in enumerate(TIMELINE):
        cx = 150 + i * tw + tw / 2
        d.ellipse([cx - 4, ty + 3, cx + 4, ty + 11], fill=CRIMSON)
        f1, f2 = F_B(9), F_R(8)
        d.text((cx - d.textlength(tm, font=f1) / 2, ty + 13), tm, font=f1, fill=INK2)
        d.text((cx - d.textlength(lab, font=f2) / 2, ty + 23), lab, font=f2, fill=SLATE)
    # lead row
    ly = 206
    lead_w = [472, 252, 252]
    lx = 16
    for i, c in enumerate(CARDS[:3]):
        draw_card(img, lx, ly, lead_w[i], 200, *c)
        lx += lead_w[i] + 8
    # rows 2 and 3
    for ri, row in enumerate((CARDS[3:8], CARDS[8:13])):
        ry = 412 + ri * 150
        cx = 16
        for c in row:
            draw_card(img, cx, ry, 192, 144, *c)
            cx += 200
    # map + also
    draw_map(img, 16, 712, 372, 200)
    draw_also(img, 396, 712, 612, 200)
    # date check
    dy = 918
    d.rectangle([16, dy, 1008, dy + 62], fill=DC_BG, outline=RULE, width=1)
    d.text((26, dy + 5), "DATE CHECK \u2014 THESE WERE NOT 5 DECEMBER NEWS (LEFT OUT ON PURPOSE)",
           font=F_B(10), fill=CRIMSON)
    for i, ln in enumerate(DATECHECK):
        d.text((26, dy + 22 + i * 17), ln, font=F_R(9), fill=INK2)
    # footer
    d.text((16, 988), "SOURCES: REUTERS \u00b7 AP \u00b7 CNN \u00b7 BBC \u00b7 FIFA \u00b7 GOV.UK \u00b7 UKMTO \u00b7 XINHUA \u00b7 AFP \u00b7 FIA \u00b7 QNA \u00b7 DGCA",
           font=F_R(8), fill=SLATE)
    d.text((16, 1000), "All stories dated Saturday 5 December 2026 (UTC) unless noted. Artwork drawn for this page; no photographs. Rendered 6 Dec 2026.",
           font=F_R(8), fill=SLATE)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    build()
