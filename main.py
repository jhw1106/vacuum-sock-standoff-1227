#!/usr/bin/env python3
"""Wordless western standoff: robot vacuum vs one stubborn sock.

Draws a 1024x1024 PNG with PIL only. No text anywhere in the picture:
the joke is told by staging alone -- high-noon sun through blinds,
long shadows, a dust-bunny tumbleweed, and two rivals who refuse to blink.
"""
import math
import os
import random

from PIL import Image, ImageDraw

W = H = 1024
random.seed(1227)

img = Image.new("RGB", (W, H), (243, 214, 170))
d = ImageDraw.Draw(img, "RGBA")

# ---- room: warm wall, floorboards, baseboard ----
for y in range(0, 560):
    t = y / 560
    d.line([(0, y), (W, y)], fill=(int(246 - 28 * t), int(219 - 34 * t), int(178 - 40 * t)))
for y in range(560, H):
    t = (y - 560) / (H - 560)
    d.line([(0, y), (W, y)], fill=(int(176 - 40 * t), int(122 - 30 * t), int(78 - 22 * t)))
for i in range(9):  # floorboard seams converging to vanishing point
    x0 = -300 + i * 205
    d.line([(x0, H), (512 + (x0 - 512) * 0.28, 560)], fill=(120, 80, 48), width=3)
for y in (640, 730, 845, 985):
    d.line([(0, y), (W, y)], fill=(128, 86, 52), width=3)
d.rectangle([0, 540, W, 566], fill=(250, 240, 220))
d.rectangle([0, 560, W, 566], fill=(190, 160, 125))

# ---- window with blinds + high-noon sun shaft (left) ----
d.rectangle([70, 60, 350, 470], fill=(255, 246, 205), outline=(150, 105, 65), width=10)
d.ellipse([105, 95, 225, 215], fill=(255, 205, 70))
for i in range(11):
    y = 78 + i * 36
    d.polygon([(78, y), (342, y), (342, y + 14), (78, y + 14)], fill=(235, 205, 160, 235))
d.line([(210, 60), (210, 470)], fill=(150, 105, 65), width=8)
# sun shaft slanting across the rug
d.polygon([(90, 470), (340, 470), (760, 940), (300, 940)], fill=(255, 230, 150, 70))
d.polygon([(150, 470), (260, 470), (620, 940), (430, 940)], fill=(255, 238, 175, 60))

# ---- picture frame + cactus in a pot (right, saloon-desert wink) ----
d.rectangle([700, 80, 950, 300], fill=(250, 238, 210), outline=(140, 95, 55), width=10)
d.ellipse([840, 110, 905, 175], fill=(245, 180, 80))
d.polygon([(715, 285), (800, 185), (860, 285)], fill=(205, 140, 95))
d.polygon([(800, 285), (875, 205), (935, 285)], fill=(185, 120, 80))
# potted cactus
d.polygon([(895, 560), (985, 560), (965, 660), (915, 660)], fill=(185, 95, 60))
d.rectangle([888, 535, 992, 568], fill=(205, 112, 70))
d.rounded_rectangle([925, 400, 958, 545], 16, fill=(70, 140, 85))
d.rounded_rectangle([888, 445, 918, 520], 14, fill=(70, 140, 85))
d.rectangle([888, 500, 940, 522], fill=(70, 140, 85))
d.rounded_rectangle([962, 430, 992, 505], 14, fill=(80, 150, 92))
d.rectangle([940, 485, 992, 507], fill=(80, 150, 92))
for _ in range(26):
    x, y = random.randint(895, 985), random.randint(410, 535)
    d.line([(x, y), (x + random.randint(-6, 6), y - 7)], fill=(230, 240, 210), width=2)
d.ellipse([932, 382, 952, 402], fill=(235, 110, 130))

# ---- the rug: a dusty arena ----
rug = [(120, 620), (904, 620), (1010, 985), (14, 985)]
d.polygon(rug, fill=(168, 62, 58))
inner = [(165, 652), (859, 652), (945, 952), (79, 952)]
d.polygon(inner, fill=(190, 84, 70))
inner2 = [(215, 688), (809, 688), (880, 918), (144, 918)]
d.polygon(inner2, fill=(214, 150, 96))
# rug diamond pattern
for cx in range(260, 820, 110):
    for cy, s in ((730, 20), (800, 26), (875, 32)):
        d.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)],
                  outline=(150, 70, 60), width=4)
# fringe
for x in range(30, 1000, 26):
    d.line([(x, 985), (x - 6, 1014)], fill=(235, 215, 175), width=5)

# ---- long noon shadows stretching toward each other ----
d.polygon([(180, 800), (430, 800), (640, 905), (300, 905)], fill=(90, 40, 35, 110))
d.polygon([(700, 800), (820, 800), (640, 905), (560, 905)], fill=(90, 40, 35, 110))

# ---- dust-bunny tumbleweed rolling between them ----
tx, ty = 515, 820
for _ in range(140):
    a = random.uniform(0, math.tau)
    r = random.uniform(10, 62)
    x, y = tx + r * math.cos(a), ty + r * 0.72 * math.sin(a)
    d.line([(x, y), (x + random.uniform(-16, 16), y + random.uniform(-10, 10))],
           fill=(205, 190, 165), width=3)
d.ellipse([tx - 16, ty - 12, tx + 16, ty + 12], outline=(175, 158, 130), width=3)
for i in range(4):  # motion arcs
    d.arc([tx - 95 - i * 26, ty - 40, tx - 35 - i * 26, ty + 40], 100, 260,
          fill=(200, 175, 140), width=4)

# ============================================================ VACUUM (left)
vx, vy = 300, 745  # centre of the disc
# side brush bristles splayed like spurs
for a_deg in range(-50, 235, 18):
    a = math.radians(a_deg)
    x1, y1 = vx + 150 * math.cos(a), vy + 62 * math.sin(a)
    x2, y2 = vx + 185 * math.cos(a), vy + 80 * math.sin(a)
    d.line([(x1, y1), (x2, y2)], fill=(250, 240, 215), width=6)
# body: squat disc with a bumper
d.ellipse([vx - 165, vy - 78, vx + 165, vy + 82], fill=(52, 58, 72))
d.ellipse([vx - 165, vy - 95, vx + 165, vy + 62], fill=(88, 98, 118))
d.ellipse([vx - 140, vy - 88, vx + 140, vy + 40], fill=(112, 124, 146))
d.ellipse([vx - 140, vy - 88, vx + 140, vy + 40], outline=(60, 68, 86), width=4)
# front bumper stripe facing the sock
d.arc([vx - 158, vy - 88, vx + 158, vy + 68], -52, 52, fill=(35, 40, 54), width=20)
# sensor turret
d.ellipse([vx - 52, vy - 118, vx + 52, vy - 58], fill=(64, 72, 90))
d.ellipse([vx - 40, vy - 112, vx + 40, vy - 66], fill=(84, 94, 114))
d.ellipse([vx - 14, vy - 104, vx + 14, vy - 78], fill=(40, 46, 60))
d.ellipse([vx - 6, vy - 100, vx + 4, vy - 90], fill=(140, 220, 255))
# glowing status ring + buttons
d.arc([vx - 95, vy - 70, vx + 95, vy + 22], 200, 340, fill=(90, 220, 200), width=6)
d.ellipse([vx - 105, vy - 62, vx - 82, vy - 42], fill=(52, 60, 76))
d.ellipse([vx + 82, vy - 62, vx + 105, vy - 42], fill=(52, 60, 76))
# angry narrowed eyes glaring right
for ex in (vx + 38, vx + 92):
    d.polygon([(ex - 24, vy - 38), (ex + 24, vy - 30), (ex + 24, vy - 6), (ex - 24, vy - 14)],
              fill=(255, 250, 240))
    d.ellipse([ex + 4, vy - 30, ex + 22, vy - 10], fill=(25, 25, 30))
    d.line([(ex - 28, vy - 48), (ex + 26, vy - 36)], fill=(30, 32, 40), width=9)
# gritted grille mouth
d.rounded_rectangle([vx + 30, vy + 16, vx + 128, vy + 40], 10, fill=(40, 46, 60))
for i in range(6):
    x = vx + 42 + i * 15
    d.line([(x, vy + 18), (x, vy + 38)], fill=(200, 210, 225), width=4)
# cowboy hat tilted low over the turret, brim resting on the body
d.ellipse([vx - 145, vy - 122, vx + 125, vy - 76], fill=(150, 100, 55))
d.ellipse([vx - 145, vy - 122, vx + 125, vy - 76], outline=(115, 74, 38), width=5)
d.pieslice([vx - 82, vy - 196, vx + 58, vy - 84], 180, 360, fill=(172, 118, 66))
d.rectangle([vx - 82, vy - 124, vx + 58, vy - 100], fill=(105, 66, 34))
d.ellipse([vx - 20, vy - 122, vx + 4, vy - 100], fill=(240, 195, 80))
# sweat drop of tension
d.polygon([(vx - 128, vy - 70), (vx - 112, vy - 38), (vx - 144, vy - 38)], fill=(140, 205, 245))
d.ellipse([vx - 144, vy - 52, vx - 112, vy - 26], fill=(140, 205, 245))
# dust kicked up behind it
for _ in range(40):
    x, y = random.randint(vx - 230, vx - 150), random.randint(vy + 30, vy + 85)
    r = random.randint(3, 10)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 195, 155, 150))

# ============================================================ SOCK (right)
# One lone sock standing upright on its heel, toe pointed like a boot.
sx, sy = 735, 800  # heel contact point
# classic L-shaped sock: narrow leg, heel bulge at back-left, long foot right
sock = [(sx - 40, sy - 250), (sx + 38, sy - 250), (sx + 36, sy - 88),
        (sx + 96, sy - 66), (sx + 138, sy - 40), (sx + 140, sy - 8),
        (sx + 112, sy + 4), (sx - 18, sy + 4), (sx - 52, sy - 22),
        (sx - 54, sy - 66), (sx - 42, sy - 110)]
d.polygon(sock, fill=(245, 242, 235), outline=(110, 104, 95))
d.line(sock + [sock[0]], fill=(110, 104, 95), width=4, joint="curve")
# heel patch
d.polygon([(sx - 52, sy - 66), (sx - 14, sy - 52), (sx - 16, sy - 4),
           (sx - 18, sy + 4), (sx - 52, sy - 22)], fill=(222, 214, 200))
# toe cap
d.polygon([(sx + 92, sy - 64), (sx + 138, sy - 40), (sx + 140, sy - 8),
           (sx + 112, sy + 4), (sx + 92, sy + 4)], fill=(205, 70, 65))
d.line([(sx + 92, sy - 64), (sx + 92, sy + 4)], fill=(160, 48, 45), width=4)
# striped cuff at the very top of the leg
for i, col in enumerate([(205, 70, 65), (245, 242, 235), (70, 110, 170)]):
    y = sy - 252 + i * 15
    d.rectangle([sx - 44, y, sx + 42, y + 15], fill=col, outline=(110, 104, 95))
# red bandana knotted at the ankle
d.polygon([(sx - 48, sy - 202), (sx + 46, sy - 202), (sx + 40, sy - 172), (sx - 42, sy - 172)],
          fill=(190, 45, 50))
d.polygon([(sx + 40, sy - 196), (sx + 82, sy - 160), (sx + 44, sy - 154)], fill=(170, 38, 44))
d.ellipse([sx + 32, sy - 202, sx + 52, sy - 182], fill=(150, 32, 38))
# defiant face: one raised brow, eyes locked left, flat mouth
for ex in (sx - 22, sx + 20):
    d.ellipse([ex - 13, sy - 112, ex + 13, sy - 84], fill=(255, 255, 255),
              outline=(90, 85, 78), width=3)
    d.ellipse([ex - 12, sy - 104, ex + 1, sy - 90], fill=(25, 25, 30))
d.line([(sx - 38, sy - 122), (sx - 6, sy - 114)], fill=(60, 55, 50), width=7)
d.line([(sx + 6, sy - 118), (sx + 36, sy - 126)], fill=(60, 55, 50), width=7)
d.line([(sx - 18, sy - 62), (sx + 16, sy - 62)], fill=(90, 60, 55), width=6)
# little arms: one hovering over an imaginary holster
d.line([(sx - 42, sy - 100), (sx - 88, sy - 62)], fill=(235, 230, 220), width=15)
d.ellipse([sx - 102, sy - 76, sx - 76, sy - 50], fill=(245, 242, 235), outline=(120, 115, 105), width=3)
d.line([(sx + 44, sy - 100), (sx + 84, sy - 128)], fill=(235, 230, 220), width=15)
d.ellipse([sx + 72, sy - 144, sx + 98, sy - 118], fill=(245, 242, 235), outline=(120, 115, 105), width=3)
# holster + water pistol on its hip
d.polygon([(sx - 96, sy - 58), (sx - 64, sy - 58), (sx - 70, sy - 6), (sx - 92, sy - 6)],
          fill=(130, 85, 45))
d.rectangle([sx - 92, sy - 78, sx - 66, sy - 56], fill=(90, 180, 220))
d.rectangle([sx - 104, sy - 74, sx - 90, sy - 64], fill=(70, 150, 195))
# a hole with toes peeking out -- this sock has seen things
d.ellipse([sx + 102, sy - 42, sx + 130, sy - 20], fill=(120, 80, 70))
d.ellipse([sx + 108, sy - 45, sx + 122, sy - 31], fill=(240, 195, 170))
# lint and dust at its feet
for _ in range(26):
    x, y = random.randint(sx - 70, sx + 130), random.randint(sy - 4, sy + 26)
    r = random.randint(2, 6)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(225, 205, 175, 170))

# ---- wall clock: both hands straight up. High noon. ----
d.ellipse([452, 66, 572, 186], fill=(252, 248, 238), outline=(120, 82, 48), width=9)
for i in range(12):
    a = math.radians(i * 30)
    d.line([(512 + 44 * math.sin(a), 126 - 44 * math.cos(a)),
            (512 + 52 * math.sin(a), 126 - 52 * math.cos(a))], fill=(90, 70, 50), width=4)
d.line([(512, 126), (512, 84)], fill=(40, 36, 32), width=8)
d.line([(512, 126), (512, 94)], fill=(40, 36, 32), width=11)
d.ellipse([504, 118, 520, 134], fill=(190, 60, 55))
# one nervous fly circling the vacuum, the only witness
fx, fy = vx + 195, vy - 165
d.ellipse([fx - 7, fy - 5, fx + 7, fy + 5], fill=(45, 42, 40))
d.ellipse([fx - 16, fy - 14, fx - 1, fy - 3], fill=(255, 255, 255, 170))
d.ellipse([fx + 1, fy - 14, fx + 16, fy - 3], fill=(255, 255, 255, 170))
d.arc([fx - 42, fy - 22, fx + 34, fy + 26], 40, 290, fill=(170, 145, 110), width=3)

# ---- tension marks between the rivals ----
for i, (x, y) in enumerate([(478, 610), (512, 585), (546, 610)]):
    d.line([(x, y), (x + (14 if i != 1 else 0), y + 34)], fill=(120, 70, 40), width=7)
    d.ellipse([x - 5, y + 44, x + 7, y + 56], fill=(120, 70, 40))

# ---- vignette ----
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-260, -260, W + 260, H + 260], fill=255)
img = Image.composite(img, Image.new("RGB", (W, H), (120, 75, 45)), vig.point(lambda v: 90 + v * 165 // 255))

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
img.save(out, "PNG", optimize=True)
print(f"wrote {out} ({os.path.getsize(out)} bytes)")
