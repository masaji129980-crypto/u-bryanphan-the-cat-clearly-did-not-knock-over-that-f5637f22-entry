#!/usr/bin/env python3
"""Draw the entry image: a calm house cat sitting beside a freshly
knocked-over coffee mug, acting completely innocent.

Original artwork drawn entirely in code with Pillow. Output: entry.png,
1024x1024 square PNG.
"""
import math
from PIL import Image, ImageDraw

S = 2  # supersample factor; draw at 2048, downscale to 1024 for smooth edges
W = 1024 * S


def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def poly(d, pts, fill=None, outline=None):
    d.polygon(pts, fill=fill, outline=outline)


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def arc(d, box, start, end, fill=None, width=1):
    d.arc(box, start, end, fill=fill, width=width)


img = Image.new("RGB", (W, W), (246, 231, 206))
d = ImageDraw.Draw(img, "RGBA")

# ---------- background: warm kitchen wall + wooden table ----------
d.rectangle([0, 0, W, 640 * S], fill=(247, 232, 205))          # wall
d.rectangle([0, 640 * S, W, W], fill=(176, 123, 79))           # table top
# soft light glow behind the cat
for r, a in [(520, 26), (430, 30), (340, 34)]:
    ellipse(d, [512 * S - r * S, 430 * S - r * S, 512 * S + r * S, 430 * S + r * S],
            fill=(255, 244, 214, a))
# wall baseboard
d.rectangle([0, 620 * S, W, 640 * S], fill=(214, 178, 138))
# table planks
for y in (700, 790, 880, 965):
    d.line([(0, y * S), (W, y * S)], fill=(150, 100, 60), width=3 * S)
# a sunny window, top left
rrect(d, [70 * S, 70 * S, 330 * S, 330 * S], 18 * S, fill=(255, 255, 255))
rrect(d, [88 * S, 88 * S, 312 * S, 312 * S], 10 * S, fill=(168, 214, 240))
ellipse(d, [110 * S, 100 * S, 190 * S, 180 * S], fill=(255, 236, 150))
d.line([(200 * S, 88 * S), (200 * S, 312 * S)], fill=(255, 255, 255), width=8 * S)
d.line([(88 * S, 200 * S), (312 * S, 200 * S)], fill=(255, 255, 255), width=8 * S)
# a small framed picture on the wall, top right (a fish, the cat's alibi)
rrect(d, [700 * S, 80 * S, 950 * S, 300 * S], 12 * S, fill=(122, 84, 52))
rrect(d, [716 * S, 96 * S, 934 * S, 284 * S], 8 * S, fill=(190, 224, 238))
poly(d, [(760 * S, 190 * S), (830 * S, 150 * S), (900 * S, 190 * S), (830 * S, 230 * S)],
     fill=(255, 150, 80))
poly(d, [(900 * S, 190 * S), (930 * S, 165 * S), (930 * S, 215 * S)], fill=(255, 150, 80))
ellipse(d, [778 * S, 178 * S, 794 * S, 194 * S], fill=(40, 40, 40))
for x in (760, 800, 840, 880):
    arc(d, [x * S, 240 * S, (x + 26) * S, 268 * S], 200, 340, fill=(90, 140, 170), width=4 * S)

# ---------- coffee spill puddle (under and around the tipped mug) ----------
# big smooth puddle: overlapping ellipses, dark coffee brown
ellipse(d, [560 * S, 845 * S, 925 * S, 975 * S], fill=(94, 58, 28))
ellipse(d, [600 * S, 862 * S, 880 * S, 958 * S], fill=(94, 58, 28))
ellipse(d, [640 * S, 858 * S, 860 * S, 940 * S], fill=(122, 76, 38))
# shine streaks on the puddle
for (x0, y0, x1, y1) in [(650, 885, 740, 878), (700, 920, 800, 912), (620, 915, 680, 928)]:
    d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=(190, 130, 80), width=6 * S)
# a few drips trailing from the mug mouth toward the cat
for (x, y, r) in [(545, 905, 12), (520, 922, 8), (498, 938, 6)]:
    ellipse(d, [(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=(94, 58, 28))

# ---------- cat shadow ----------
ellipse(d, [180 * S, 905 * S, 560 * S, 975 * S], fill=(120, 78, 45, 110))

# ---------- the cat: sitting upright, deadpan innocent ----------
ORANGE = (232, 149, 74)
ORANGE_D = (206, 120, 52)
CREAM = (250, 232, 205)
PINK = (244, 160, 165)

# tail curled around the base, tip pointing at the mug (as if to say "not me")
tail_pts = []
for t in range(0, 101):
    ang = math.radians(200 + t * 1.9)
    cx = 430 * S + 150 * S * math.cos(ang) * 1.05
    cy = 905 * S + 42 * S * math.sin(ang)
    tail_pts.append((cx, cy))
d.line(tail_pts, fill=ORANGE_D, width=34 * S, joint="curve")
tail_pts2 = []
for t in range(0, 101):
    ang = math.radians(200 + t * 1.9)
    cx = 430 * S + 150 * S * math.cos(ang) * 1.05
    cy = 905 * S + 42 * S * math.sin(ang)
    tail_pts2.append((cx, cy))
d.line(tail_pts2, fill=ORANGE, width=24 * S, joint="curve")
# tail tip flicked up beside the cat's haunch
ellipse(d, [545 * S, 845 * S, 585 * S, 905 * S], fill=ORANGE)

# body: sitting haunches, wide at the bottom
ellipse(d, [215 * S, 560 * S, 545 * S, 930 * S], fill=ORANGE)
# haunch shading
ellipse(d, [215 * S, 700 * S, 330 * S, 930 * S], fill=ORANGE_D)
ellipse(d, [430 * S, 700 * S, 545 * S, 930 * S], fill=ORANGE_D)
# cream chest / belly
ellipse(d, [300 * S, 640 * S, 460 * S, 920 * S], fill=CREAM)
# tabby stripes on the body
for (x0, y0, x1, y1) in [(250, 640, 300, 700), (255, 720, 305, 780), (470, 640, 420, 700),
                         (465, 720, 415, 780), (330, 600, 360, 640), (400, 600, 430, 640)]:
    d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=ORANGE_D, width=10 * S)
# front legs, straight down, paws neatly together
rrect(d, [305 * S, 700 * S, 355 * S, 905 * S], 22 * S, fill=ORANGE)
rrect(d, [405 * S, 700 * S, 455 * S, 905 * S], 22 * S, fill=ORANGE)
ellipse(d, [300 * S, 880 * S, 360 * S, 925 * S], fill=CREAM)   # left paw
ellipse(d, [400 * S, 880 * S, 460 * S, 925 * S], fill=CREAM)   # right paw
d.line([(330 * S, 895 * S), (330 * S, 918 * S)], fill=(200, 170, 140), width=3 * S)
d.line([(430 * S, 895 * S), (430 * S, 918 * S)], fill=(200, 170, 140), width=3 * S)

# head
ellipse(d, [255 * S, 330 * S, 505 * S, 580 * S], fill=ORANGE)
# ears
poly(d, [(272 * S, 385 * S), (290 * S, 268 * S), (368 * S, 350 * S)], fill=ORANGE)
poly(d, [(392 * S, 350 * S), (470 * S, 268 * S), (488 * S, 385 * S)], fill=ORANGE)
poly(d, [(292 * S, 360 * S), (303 * S, 300 * S), (345 * S, 340 * S)], fill=PINK)
poly(d, [(415 * S, 340 * S), (457 * S, 300 * S), (468 * S, 360 * S)], fill=PINK)
# forehead stripes
for (x0, x1) in [(330, 352), (368, 392), (408, 430)]:
    d.line([(x0 * S, 345 * S), (x1 * S, 385 * S)], fill=ORANGE_D, width=9 * S)
# cheek fluff
ellipse(d, [250 * S, 470 * S, 300 * S, 530 * S], fill=CREAM)
ellipse(d, [460 * S, 470 * S, 510 * S, 530 * S], fill=CREAM)

# the innocent stare: huge round white eyes, pupils looking up and away
ellipse(d, [300 * S, 415 * S, 372 * S, 487 * S], fill=(255, 255, 255))
ellipse(d, [388 * S, 415 * S, 460 * S, 487 * S], fill=(255, 255, 255))
# pupils shifted up-right: "I was looking at the ceiling the whole time"
ellipse(d, [330 * S, 428 * S, 362 * S, 460 * S], fill=(35, 28, 22))
ellipse(d, [418 * S, 428 * S, 450 * S, 460 * S], fill=(35, 28, 22))
ellipse(d, [340 * S, 434 * S, 352 * S, 446 * S], fill=(255, 255, 255))
ellipse(d, [428 * S, 434 * S, 440 * S, 446 * S], fill=(255, 255, 255))
# raised innocent eyebrows
arc(d, [298 * S, 392 * S, 374 * S, 440 * S], 200, 340, fill=ORANGE_D, width=7 * S)
arc(d, [386 * S, 392 * S, 462 * S, 440 * S], 200, 340, fill=ORANGE_D, width=7 * S)

# muzzle, nose, tiny straight mouth (deadpan)
ellipse(d, [330 * S, 490 * S, 430 * S, 560 * S], fill=CREAM)
poly(d, [(362 * S, 498 * S), (398 * S, 498 * S), (380 * S, 522 * S)], fill=(226, 110, 120))
d.line([(380 * S, 522 * S), (380 * S, 542 * S)], fill=(120, 80, 60), width=4 * S)
# whiskers, neat and unbothered
for (x0, y0, x1, y1) in [(330, 520, 235, 495), (330, 535, 240, 530), (330, 548, 245, 565),
                         (430, 520, 525, 495), (430, 535, 520, 530), (430, 548, 515, 565)]:
    d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=(90, 70, 55), width=3 * S)

# ---------- the tipped-over mug, lying on its side ----------
# mug shadow
ellipse(d, [640 * S, 800 * S, 900 * S, 850 * S], fill=(120, 78, 45, 90))
# mug body (horizontal rounded cylinder)
rrect(d, [655 * S, 780 * S, 875 * S, 880 * S], 42 * S, fill=(255, 255, 255))
# mug rim opening on the left (the open mouth, coffee still dripping out)
ellipse(d, [640 * S, 782 * S, 690 * S, 878 * S], fill=(210, 210, 210))
ellipse(d, [650 * S, 792 * S, 680 * S, 868 * S], fill=(94, 58, 28))
# blue stripe band around the mug
d.rectangle([730 * S, 780 * S, 770 * S, 880 * S], fill=(70, 130, 190))
d.rectangle([800 * S, 780 * S, 815 * S, 880 * S], fill=(70, 130, 190))
# handle, now sticking up in the air
arc(d, [845 * S, 745 * S, 930 * S, 830 * S], 270, 90, fill=(255, 255, 255), width=16 * S)
arc(d, [845 * S, 745 * S, 930 * S, 830 * S], 270, 90, fill=(200, 200, 200), width=4 * S)
# a last drip falling from the mug's mouth
ellipse(d, [636 * S, 884 * S, 652 * S, 906 * S], fill=(94, 58, 28))
# coffee already pooling out of the mouth, joining the puddle
ellipse(d, [600 * S, 872 * S, 660 * S, 920 * S], fill=(94, 58, 28))

# a spoon flung beside the mug
d.line([(880 * S, 905 * S), (960 * S, 940 * S)], fill=(200, 200, 205), width=8 * S)
ellipse(d, [945 * S, 925 * S, 985 * S, 960 * S], fill=(215, 215, 220))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
