#!/usr/bin/env python3
"""Draw the fridge-at-3-a.m. food party, single scene, as a 1024x1024 PNG.

The make.fun entry contract is /output/entry.png.  An optional first
argument overrides the output path, which is handy for local previews.
Only Pillow and the Python standard library are used.
"""

import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersampling factor; the saved image is 1024x1024
W = H = 1024 * S
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
random.seed(3)

img = Image.new("RGB", (W, H), (18, 24, 54))
d = ImageDraw.Draw(img, "RGBA")


def p(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [p(x0), p(y0), p(x1), p(y1)]


def pts(coords):
    return [(p(x), p(y)) for x, y in coords]


def rr(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=p(r), **kw)


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def line(coords, fill, width=5, joint="curve"):
    d.line(pts(coords), fill=fill, width=p(width), joint=joint)


def poly(coords, **kw):
    d.polygon(pts(coords), **kw)


def face(cx, cy, scale=1.0, mood="happy", look=0):
    """Simple readable cartoon face."""
    ink = (42, 35, 48, 255)
    ex = 17 * scale
    ey = 6 * scale
    if mood == "sleepy":
        line([(cx - ex - 8 * scale, cy), (cx - ex + 8 * scale, cy + 3 * scale)], ink, 4 * scale)
        line([(cx + ex - 8 * scale, cy + 3 * scale), (cx + ex + 8 * scale, cy)], ink, 4 * scale)
        d.arc(box(cx - 10 * scale, cy + 12 * scale, cx + 10 * scale, cy + 28 * scale),
              200, 340, fill=ink, width=p(4 * scale))
    elif mood == "wow":
        for sx in (-1, 1):
            ell(cx + sx * ex - 7 * scale, cy - ey - 8 * scale,
                cx + sx * ex + 7 * scale, cy - ey + 8 * scale, fill=ink)
            ell(cx + sx * ex - 2 * scale + look, cy - ey - 5 * scale,
                cx + sx * ex + 3 * scale + look, cy - ey, fill=(255, 255, 255, 255))
        ell(cx - 9 * scale, cy + 12 * scale, cx + 9 * scale, cy + 32 * scale, fill=ink)
        ell(cx - 5 * scale, cy + 23 * scale, cx + 5 * scale, cy + 31 * scale,
            fill=(238, 105, 125, 255))
    else:
        for sx in (-1, 1):
            ell(cx + sx * ex - 6 * scale, cy - ey - 8 * scale,
                cx + sx * ex + 6 * scale, cy - ey + 8 * scale, fill=ink)
            ell(cx + sx * ex - 2 * scale + look, cy - ey - 5 * scale,
                cx + sx * ex + 3 * scale + look, cy - ey, fill=(255, 255, 255, 255))
        d.arc(box(cx - 17 * scale, cy + 2 * scale, cx + 17 * scale, cy + 30 * scale),
              15, 165, fill=ink, width=p(5 * scale))
    # rosy cheeks
    for sx in (-1, 1):
        ell(cx + sx * 30 * scale - 9 * scale, cy + 10 * scale,
            cx + sx * 30 * scale + 9 * scale, cy + 20 * scale,
            fill=(255, 120, 140, 105))


def limb(coords, color=(58, 48, 62, 255), width=9):
    line(coords, color, width)
    x, y = coords[-1]
    ell(x - 9, y - 9, x + 9, y + 9, fill=color)


def note(x, y, scale=1.0, color=(255, 209, 102, 255), flip=1):
    ell(x - 13 * scale, y - 8 * scale, x + 13 * scale, y + 10 * scale, fill=color)
    line([(x + flip * 11 * scale, y - 2 * scale),
          (x + flip * 11 * scale, y - 48 * scale)], color, 6 * scale)
    poly([(x + flip * 11 * scale, y - 48 * scale),
          (x + flip * 34 * scale, y - 38 * scale),
          (x + flip * 34 * scale, y - 20 * scale),
          (x + flip * 11 * scale, y - 30 * scale)], fill=color)


def star(x, y, r, color):
    coords = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        coords.append((x + rad * math.cos(a), y + rad * math.sin(a)))
    poly(coords, fill=color)


def zzz(x, y, scale=1.0, color=(170, 205, 255, 255)):
    for i, (dx, dy, s) in enumerate([(0, 0, 1.0), (28, -30, 1.35), (64, -68, 1.8)]):
        w = 22 * s * scale
        h = 28 * s * scale
        xx, yy = x + dx * scale, y + dy * scale
        line([(xx, yy), (xx + w, yy), (xx, yy + h), (xx + w, yy + h)],
             color, 6 * s * scale)


# ---------------------------------------------------------------- kitchen
for y in range(0, 1024, 4):
    t = y / 1024
    d.rectangle(box(0, y, 1024, y + 4),
                fill=(int(16 + 22 * t), int(22 + 24 * t), int(54 + 34 * t), 255))
# floor
poly([(0, 900), (1024, 900), (1024, 1024), (0, 1024)], fill=(34, 35, 70, 255))
for x in range(-200, 1200, 150):
    line([(x, 1024), (x + 110, 900)], (58, 58, 105, 160), 4)
line([(0, 900), (1024, 900)], (88, 84, 135, 255), 5)

# window with moon, top left
rr(38, 54, 202, 238, 18, fill=(20, 34, 82, 255), outline=(92, 104, 160, 255), width=p(7))
line([(120, 58), (120, 234)], (92, 104, 160, 255), 6)
line([(42, 146), (198, 146)], (92, 104, 160, 255), 6)
ell(66, 76, 122, 132, fill=(255, 238, 170, 255))
ell(88, 66, 138, 122, fill=(20, 34, 82, 255))
for x, y, r in [(150, 88, 4), (176, 118, 3), (66, 184, 3), (164, 196, 4), (92, 214, 3)]:
    ell(x - r, y - r, x + r, y + r, fill=(255, 255, 220, 255))

# wall clock showing exactly 3:00, top right
ell(842, 48, 972, 178, fill=(245, 240, 224, 255), outline=(72, 76, 112, 255), width=p(9))
for a in range(0, 360, 30):
    x1 = 907 + 48 * math.sin(math.radians(a))
    y1 = 113 - 48 * math.cos(math.radians(a))
    x2 = 907 + 56 * math.sin(math.radians(a))
    y2 = 113 - 56 * math.cos(math.radians(a))
    line([(x1, y1), (x2, y2)], (90, 92, 120, 255), 5)
line([(907, 113), (907, 72)], (45, 45, 70, 255), 8)      # minute hand up
line([(907, 113), (945, 113)], (45, 45, 70, 255), 10)    # hour hand at 3
ell(899, 105, 915, 121, fill=(238, 105, 125, 255))

# ------------------------------------------------------------- fridge glow
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.polygon(pts([(250, 150), (770, 150), (980, 960), (40, 960)]),
           fill=(255, 214, 120, 62))
glow = glow.filter(ImageFilter.GaussianBlur(p(38)))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# fridge shadow and body
ell(150, 930, 900, 1005, fill=(8, 10, 34, 150))
rr(218, 118, 792, 958, 34, fill=(184, 205, 220, 255),
   outline=(82, 105, 132, 255), width=p(8))
rr(246, 146, 764, 928, 24, fill=(255, 241, 205, 255),
   outline=(214, 190, 150, 255), width=p(5))
# interior side shading
poly([(246, 146), (292, 146), (292, 928), (246, 928)], fill=(244, 219, 176, 255))
poly([(718, 146), (764, 146), (764, 928), (718, 928)], fill=(244, 219, 176, 255))
# fridge light
rr(462, 158, 548, 184, 12, fill=(255, 255, 225, 255), outline=(225, 190, 110, 255), width=p(4))
poly([(470, 184), (540, 184), (700, 470), (310, 470)], fill=(255, 230, 150, 58))

# open door, swung toward the viewer on the right
poly([(792, 150), (958, 214), (958, 902), (792, 958)],
     fill=(205, 226, 238, 255), outline=(82, 105, 132, 255))
poly([(812, 196), (934, 246), (934, 856), (812, 906)],
     fill=(238, 248, 250, 255), outline=(168, 196, 212, 255))
# door shelves and bottles
for shelf_y, items in [(430, [(838, (238, 105, 125)), (884, (255, 183, 71))]),
                       (650, [(842, (90, 200, 170)), (888, (150, 130, 240))])]:
    poly([(820, shelf_y), (928, shelf_y - 34), (928, shelf_y - 8), (820, shelf_y + 26)],
         fill=(190, 218, 232, 255), outline=(140, 175, 198, 255))
    for bx, col in items:
        by = shelf_y - 34 - (bx - 820) * 0.31
        rr(bx, by - 92, bx + 34, by, 10, fill=col + (255,),
           outline=(90, 90, 110, 255), width=p(4))
        rr(bx + 9, by - 112, bx + 25, by - 90, 5, fill=(70, 70, 92, 255))
        ell(bx + 8, by - 66, bx + 15, by - 30, fill=(255, 255, 255, 110))

# shelves inside
for sy in (402, 628, 850):
    rr(258, sy, 752, sy + 20, 9, fill=(255, 255, 255, 235),
       outline=(205, 190, 160, 255), width=p(4))
    line([(270, sy + 7), (740, sy + 7)], (220, 232, 238, 255), 4)

# string lights across the top shelf
bulb_colors = [(255, 105, 125), (255, 209, 102), (96, 214, 190),
               (120, 170, 255), (205, 140, 255)]
prev = None
for i in range(11):
    x = 285 + i * 44
    y = 218 + 26 * math.sin(i / 10 * math.pi)
    if prev:
        line([prev, (x, y)], (110, 92, 80, 255), 3)
    col = bulb_colors[i % len(bulb_colors)]
    ell(x - 17, y - 4, x + 17, y + 30, fill=col + (70,))
    ell(x - 9, y + 2, x + 9, y + 22, fill=col + (255,))
    prev = (x, y)

# disco onion hanging from the top
line([(505, 184), (505, 204)], (110, 92, 80, 255), 4)
ell(458, 204, 552, 298, fill=(218, 225, 238, 255), outline=(130, 142, 170, 255), width=p(4))
for gx in range(472, 548, 18):
    line([(gx, 210), (gx - 6, 292)], (160, 172, 198, 255), 3)
for gy in range(220, 296, 17):
    line([(462, gy), (548, gy)], (160, 172, 198, 255), 3)
poly([(492, 206), (505, 184), (520, 206)], fill=(120, 190, 120, 255))
for x, y in [(430, 250), (580, 262), (452, 330), (566, 338)]:
    star(x, y, 13, (255, 230, 140, 230))

# ------------------------------------------------------------ top: DJ cheese
# egg-carton turntables
for tx in (330, 590):
    rr(tx - 78, 356, tx + 78, 402, 14, fill=(226, 205, 178, 255),
       outline=(170, 148, 118, 255), width=p(4))
    ell(tx - 58, 338, tx + 58, 384, fill=(52, 48, 66, 255))
    ell(tx - 42, 346, tx + 42, 376, fill=(78, 72, 96, 255))
    ell(tx - 13, 354, tx + 13, 368, fill=(238, 105, 125, 255))
# cheese wedge body
poly([(420, 398), (505, 268), (592, 398)], fill=(255, 196, 64, 255),
     outline=(205, 145, 35, 255))
poly([(505, 268), (592, 398), (548, 398), (505, 318)], fill=(255, 214, 105, 255))
for hx, hy, hr in [(468, 356, 15), (528, 338, 11), (492, 306, 9), (552, 378, 10)]:
    ell(hx - hr, hy - hr, hx + hr, hy + hr, fill=(232, 160, 44, 255))
# headphones
d.arc(box(448, 262, 564, 372), 180, 360, fill=(58, 48, 72, 255), width=p(15))
rr(438, 306, 472, 362, 14, fill=(238, 105, 125, 255), outline=(58, 48, 72, 255), width=p(5))
rr(540, 306, 574, 362, 14, fill=(238, 105, 125, 255), outline=(58, 48, 72, 255), width=p(5))
limb([(438, 368), (392, 352), (356, 366)])
limb([(574, 368), (618, 350), (652, 364)])
face(506, 340, 0.95, "wow")

# ------------------------------------------------------- middle: dance floor
# milk carton dancing, left
limb([(356, 560), (312, 520), (292, 478)])
limb([(424, 552), (466, 516), (478, 472)])
poly([(348, 492), (390, 452), (432, 492)], fill=(120, 185, 235, 255),
     outline=(70, 120, 170, 255))
rr(344, 490, 436, 628, 14, fill=(250, 252, 255, 255),
   outline=(120, 150, 185, 255), width=p(5))
rr(344, 490, 436, 548, 14, fill=(120, 185, 235, 255))
ell(366, 566, 414, 614, fill=(190, 225, 250, 255))
for sx, sy in [(356, 560), (420, 600), (362, 612)]:
    ell(sx - 10, sy - 7, sx + 10, sy + 7, fill=(120, 185, 235, 160))
line([(414, 470), (438, 438), (462, 442)], (238, 105, 125, 255), 9)
face(390, 584, 0.85, "happy")
line([(368, 628), (352, 650)], (58, 48, 62, 255), 9)
line([(412, 628), (434, 646)], (58, 48, 62, 255), 9)

# carrot with sunglasses, centre, doing a spin
limb([(512, 540), (462, 506), (438, 462)], width=8)
limb([(548, 536), (600, 500), (628, 458)], width=8)
poly([(486, 478), (574, 478), (532, 650)], fill=(255, 133, 51, 255),
     outline=(205, 95, 30, 255))
for ly in (520, 562, 600):
    wdt = 34 - (ly - 478) // 6
    line([(530 - wdt, ly), (530 + wdt - 12, ly + 6)], (220, 105, 35, 255), 5)
for ang in (-42, -14, 14, 42):
    x2 = 530 + 58 * math.sin(math.radians(ang))
    y2 = 478 - 62 * math.cos(math.radians(ang))
    line([(530, 482), (x2, y2)], (74, 178, 92, 255), 13)
    ell(x2 - 13, y2 - 13, x2 + 13, y2 + 13, fill=(96, 205, 110, 255))
# sunglasses
rr(488, 496, 528, 528, 12, fill=(40, 38, 56, 255))
rr(536, 496, 576, 528, 12, fill=(40, 38, 56, 255))
line([(528, 508), (536, 508)], (40, 38, 56, 255), 6)
line([(496, 504), (516, 520)], (255, 255, 255, 190), 5)
line([(544, 504), (564, 520)], (255, 255, 255, 190), 5)
d.arc(box(512, 532, 552, 566), 15, 165, fill=(120, 55, 25, 255), width=p(6))

# broccoli breakdancing, right (upside-down-ish, one hand on the shelf)
limb([(676, 584), (640, 622), (632, 646)], width=10)
limb([(716, 576), (756, 540), (742, 500)], width=10)
poly([(668, 540), (724, 540), (712, 632), (680, 632)], fill=(150, 205, 130, 255),
     outline=(95, 160, 90, 255))
for bx, by, br in [(650, 520, 42), (696, 492, 50), (742, 522, 42),
                   (672, 548, 38), (722, 550, 38)]:
    ell(bx - br, by - br, bx + br, by + br, fill=(74, 178, 92, 255),
        outline=(52, 140, 70, 255), width=p(4))
for bx, by in [(668, 500), (712, 478), (738, 530), (690, 540)]:
    ell(bx - 8, by - 8, bx + 8, by + 8, fill=(120, 215, 130, 255))
face(696, 522, 0.9, "wow")

note(300, 452, 0.9, (255, 209, 102, 255))
note(716, 448, 0.8, (255, 140, 170, 255), flip=-1)
note(612, 664, 0.75, (140, 220, 200, 255))

# ------------------------------------------------------------ bottom shelf
# cupcake with a party hat, left
limb([(330, 782), (292, 748), (282, 708)], width=8)
limb([(402, 782), (442, 752), (446, 712)], width=8)
poly([(322, 786), (410, 786), (394, 852), (338, 852)], fill=(120, 170, 235, 255),
     outline=(80, 125, 190, 255))
for lx in (344, 366, 388):
    line([(lx, 790), (lx - 4, 848)], (90, 145, 215, 255), 5)
for fx, fy, fr in [(330, 772, 34), (366, 748, 40), (402, 772, 34), (366, 782, 38)]:
    ell(fx - fr, fy - fr, fx + fr, fy + fr, fill=(255, 170, 200, 255),
        outline=(225, 125, 160, 255), width=p(4))
ell(350, 700, 382, 732, fill=(225, 55, 80, 255))
line([(366, 702), (380, 682)], (110, 70, 45, 255), 5)
poly([(366, 650), (392, 706), (340, 706)], fill=(255, 209, 102, 255),
     outline=(220, 165, 60, 255))
for hx, hy in [(360, 680), (374, 692)]:
    ell(hx - 5, hy - 5, hx + 5, hy + 5, fill=(238, 105, 125, 255))
face(366, 776, 0.8, "happy")

# pickle limbo-ing under a spaghetti strand held by two olives, centre
line([(452, 700), (452, 850)], (90, 160, 80, 255), 7)
line([(640, 700), (640, 850)], (90, 160, 80, 255), 7)
d.arc(box(452, 662, 640, 766), 180, 360, fill=(240, 190, 90, 255), width=p(10))
d.arc(box(452, 674, 640, 772), 180, 360, fill=(255, 220, 150, 255), width=p(6))
for ox in (452, 640):
    ell(ox - 26, 668, ox + 26, 720, fill=(110, 170, 80, 255),
        outline=(80, 135, 60, 255), width=p(4))
    ell(ox - 8, 682, ox + 8, 698, fill=(200, 70, 70, 255))
    face(ox, 704, 0.55, "happy")
# leaning pickle
pickle = Image.new("RGBA", (p(90), p(230)), (0, 0, 0, 0))
pd = ImageDraw.Draw(pickle)
pd.rounded_rectangle([p(8), p(8), p(82), p(222)], radius=p(36),
                     fill=(96, 190, 96, 255), outline=(62, 145, 66, 255), width=p(5))
for bx, by in [(28, 50), (58, 84), (30, 128), (56, 166), (34, 196)]:
    pd.ellipse([p(bx - 6), p(by - 6), p(bx + 6), p(by + 6)], fill=(140, 220, 130, 255))
pickle = pickle.rotate(38, expand=True, resample=Image.BICUBIC)
img.paste(pickle, (p(492), p(690)), pickle)
d = ImageDraw.Draw(img, "RGBA")
face(566, 742, 0.8, "wow", look=2)
limb([(540, 800), (500, 830), (478, 846)], width=8)
limb([(592, 786), (630, 812), (650, 844)], width=8)

# sleepy yogurt in a nightcap, far right, unimpressed by the party
rr(664, 744, 756, 852, 18, fill=(245, 240, 255, 255),
   outline=(160, 150, 200, 255), width=p(5))
rr(656, 726, 764, 756, 14, fill=(170, 150, 235, 255),
   outline=(130, 112, 200, 255), width=p(4))
ell(688, 776, 732, 820, fill=(215, 205, 250, 255))
# nightcap
poly([(676, 730), (744, 730), (776, 664), (716, 686), (700, 706)],
     fill=(120, 140, 235, 255), outline=(90, 108, 200, 255))
ell(762, 648, 792, 678, fill=(255, 240, 190, 255))
star(722, 706, 10, (255, 240, 170, 255))
face(710, 794, 0.85, "sleepy")
limb([(668, 806), (640, 826), (628, 846)], width=8)
zzz(606, 742, 0.72)

# confetti everywhere inside the fridge
for _ in range(90):
    x = random.uniform(275, 740)
    y = random.uniform(200, 840)
    col = random.choice(bulb_colors) + (220,)
    if random.random() < 0.5:
        ell(x - 4, y - 4, x + 4, y + 4, fill=col)
    else:
        a = random.uniform(0, math.pi)
        line([(x - 8 * math.cos(a), y - 8 * math.sin(a)),
              (x + 8 * math.cos(a), y + 8 * math.sin(a))], col, 5)

# cat silhouette peeking from the dark, bottom left: the only witness
ell(52, 884, 176, 990, fill=(24, 26, 52, 255))
poly([(66, 908), (78, 856), (104, 892)], fill=(24, 26, 52, 255))
poly([(124, 892), (152, 856), (162, 908)], fill=(24, 26, 52, 255))
ell(84, 922, 102, 944, fill=(255, 214, 120, 255))
ell(126, 922, 144, 944, fill=(255, 214, 120, 255))
ell(90, 926, 96, 940, fill=(30, 30, 45, 255))
ell(132, 926, 138, 940, fill=(30, 30, 45, 255))

# gentle vignette
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-260, -260, 1284, 1284), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(p(120)))
dark = Image.new("RGB", (W, H), (6, 8, 26))
img = Image.composite(img, dark, vig)

img = img.resize((1024, 1024), Image.LANCZOS)
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print(f"wrote {OUT} ({img.width}x{img.height})")
