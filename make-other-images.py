#!/usr/bin/env python3
"""Pure-graphic (no writings) companions for the OpenSSL series.

Deliberately imports no fonts and defines no text helper: any accidental
d.text() call must fail loudly rather than ship text into a 'no writings' image.
"""
import os
import math
from PIL import Image, ImageDraw

OUT = "/mnt/d/k/internetworking/owlman/OpenSSL/other_images"
os.makedirs(OUT, exist_ok=True)
W, H = 1200, 675
BG = (13, 15, 20); PANEL = (24, 28, 40); PANEL2 = (32, 37, 54); GRID = (28, 33, 47)
BLUE = (96, 165, 250); CYAN = (80, 200, 230); RED = (240, 72, 62)
AMBER = (245, 184, 61); GREEN = (74, 222, 128); VIOLET = (139, 124, 246)
WHITE = (240, 242, 248); GREY = (150, 158, 178)


def new():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rectangle([0, 0, W, 12], fill=(20, 22, 30)); d.rectangle([0, H - 12, W, H], fill=(20, 22, 30))
    return img, d


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=16):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill, outline=outline, width=width)


def arrow(d, x1, y1, x2, y2, col=BLUE, w=4, size=12):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - math.pi / 6), y2 - size * math.sin(a - math.pi / 6))
    p2 = (x2 - size * math.cos(a + math.pi / 6), y2 - size * math.sin(a + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def save(img, n): img.save(os.path.join(OUT, n), quality=92)


# p1 — padlock with a three-layer core
img, d = new()
panel(d, 60, 90, 1080, 490)
d.arc([400, 150, 800, 470], 180, 360, fill=CYAN, width=16)
d.rectangle([400, 300, 424, 400], fill=CYAN); d.rectangle([776, 300, 800, 400], fill=CYAN)
d.rounded_rectangle([320, 380, 880, 540], radius=24, fill=PANEL2, outline=CYAN, width=6)
for i, c in enumerate([GREEN, BLUE, VIOLET]):
    d.rounded_rectangle([370, 405 + i * 42, 830, 437 + i * 42], radius=6, outline=c, width=3)
save(img, "part1.jpg")

# p2 — three population clusters feeding one core
img, d = new()
panel(d, 60, 90, 1080, 490)
clusters = [(220, 180), (220, 400), (970, 290)]
for ci, (cx, cy) in enumerate(clusters):
    for k in range(4):
        x = cx - 90 + (k % 2) * 110
        y = cy - 60 + (k // 2) * 80
        col = [GREEN, AMBER, RED][ci]
        d.rounded_rectangle([x, y, x + 80, y + 55], radius=6, outline=col, width=3)
d.ellipse([500, 250, 700, 420], outline=BLUE, width=6, fill=PANEL2)
d.line([(310, 220), (520, 310)], fill=GREY, width=2)
d.line([(310, 420), (520, 360)], fill=GREY, width=2)
d.line([(880, 310), (680, 330)], fill=GREY, width=2)
save(img, "part2.jpg")

# p3 — four conduits into one hexagonal core
img, d = new()
panel(d, 60, 90, 1080, 490)
cx, cy = 600, 335
pts = [(cx, cy - 90), (cx + 95, cy - 40), (cx + 95, cy + 40), (cx, cy + 90), (cx - 95, cy + 40), (cx - 95, cy - 40)]
d.polygon(pts, fill=PANEL2, outline=AMBER, width=6)
for sx, sy in [(170, 170), (1030, 170), (170, 500), (1030, 500)]:
    d.rounded_rectangle([sx - 80, sy - 42, sx + 80, sy + 42], radius=10, outline=GREY, width=3, fill=PANEL)
    arrow(d, sx + (80 if sx < cx else -80), sy, cx + (-120 if sx < cx else 120), cy + (-45 if sy < cy else 45), col=GREY, w=2, size=8)
save(img, "part3.jpg")

# p4 — balance with five pillars and one certification ring
img, d = new()
panel(d, 60, 90, 1080, 490)
d.line([(600, 150), (600, 500)], fill=GREY, width=7)
d.line([(250, 220), (950, 220)], fill=BLUE, width=6)
d.polygon([(600, 500), (530, 540), (670, 540)], fill=GREY)
for i in range(5):
    x = 300 + i * 90
    h = 90 + i * 18
    col = [GREEN, BLUE, CYAN, AMBER, VIOLET][i]
    d.rectangle([x, 220 + h - 60, x + 50, 220 + h], outline=col, width=3, fill=PANEL2)
d.arc([240, 260, 420, 380], 0, 180, fill=GREEN, width=6)
d.arc([820, 260, 1000, 380], 0, 180, fill=AMBER, width=6)
d.ellipse([880, 300, 940, 360], outline=GREEN, width=4)
save(img, "part4.jpg")

# p5 — nested TLV boxes and a size gauge
img, d = new()
panel(d, 60, 90, 520, 490)
for i in range(4):
    x = 90 + i * 40; y = 120 + i * 40
    d.rectangle([x, y, 550 - i * 40, 550 - i * 40], outline=[BLUE, VIOLET, GREEN, AMBER][i], width=4)
d.rectangle([120, 150, 300, 190], outline=WHITE, width=2)
panel(d, 620, 90, 520, 490)
for i in range(6):
    h = 40 + i * 34
    d.rectangle([660 + i * 72, 520 - h, 700 + i * 72, 520], outline=RED if i == 5 else GREY, width=3, fill=PANEL2)
d.line([(650, 540), (1110, 540)], fill=GREY, width=3)
save(img, "part5.jpg")

# p6 — four doors into one block
img, d = new()
panel(d, 60, 90, 1080, 490)
for i in range(4):
    x = 120 + i * 250
    d.rounded_rectangle([x, 150, x + 170, 420], radius=8, outline=[RED, AMBER, AMBER, RED][i], width=5, fill=PANEL2)
    d.ellipse([x + 135, 270, x + 155, 290], outline=GREY, width=3)
d.rounded_rectangle([120, 460, 1040, 520], radius=8, outline=WHITE, width=3)
d.line([(760, 420), (900, 470)], fill=RED, width=6)
save(img, "part6.jpg")

# p7 — 32-bit wheel, small buffer, huge spill
img, d = new()
panel(d, 60, 90, 1080, 490)
d.ellipse([220, 110, 620, 510], outline=GREY, width=8)
for a in range(0, 360, 20):
    x = 420 + 200 * math.cos(math.radians(a))
    y = 310 + 200 * math.sin(math.radians(a))
    d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=GREY)
d.ellipse([410, 90, 450, 130], fill=RED)
d.rectangle([780, 380, 820, 420], outline=AMBER, width=5, fill=PANEL2)
d.polygon([(820, 400), (1100, 300), (1100, 520), (820, 430)], fill=(120, 40, 40), outline=RED)
for k in range(5):
    d.line([(860 + k * 45, 350), (900 + k * 45, 470)], fill=RED, width=3)
save(img, "part7.jpg")

# p8 — timeline with a red band and two green fix nodes
img, d = new()
panel(d, 60, 90, 1080, 490)
d.line([(120, 340), (1080, 340)], fill=GREY, width=5)
d.rectangle([220, 320, 740, 360], fill=(90, 30, 30))
for i, c in enumerate([RED, RED, AMBER, GREEN, GREEN]):
    x = 200 + i * 210
    d.ellipse([x - 22, 318, x + 22, 362], fill=c, outline=BG, width=3)
    d.rectangle([x - 5, 380, x + 5, 450], fill=c)
d.line([(830, 450), (980, 450)], fill=GREEN, width=5)
d.ellipse([975, 438, 1000, 462], fill=GREEN)
save(img, "part8.jpg")

# p9 — seven-node snake, last node burst
img, d = new()
panel(d, 60, 90, 1080, 490)
pts = [(180, 180), (400, 180), (620, 180), (840, 180), (940, 330), (720, 330), (500, 330)]
for i, (x, y) in enumerate(pts):
    c = RED if i >= 4 else BLUE
    d.ellipse([x - 34, y - 34, x + 34, y + 34], outline=c, width=5, fill=PANEL2)
    if i < len(pts) - 1:
        arrow(d, x + 36, y, pts[i + 1][0] - 36, pts[i + 1][1], col=GREY, w=2, size=9)
for k in range(0, 360, 25):
    d.arc([440, 270, 560, 390], k, k + 14, fill=RED, width=4)
save(img, "part9.jpg")

# p10 — ladder, shield and device silhouettes
img, d = new()
panel(d, 60, 90, 1080, 490)
for i in range(5):
    y = 500 - i * 70; x = 200 - i * 8
    d.rounded_rectangle([x, y, x + 340 + i * 16, y + 38], radius=8, fill=PANEL2,
                        outline=GREEN if i == 0 else GREY, width=3)
d.polygon([(900, 140), (1010, 180), (1010, 290), (900, 350), (790, 290), (790, 180)],
          fill=PANEL2, outline=GREEN, width=5)
d.line([(855, 235), (890, 275), (950, 195)], fill=GREEN, width=9)
for i in range(3):
    d.rectangle([760 + i * 70, 430, 810 + i * 70, 500], outline=AMBER, width=3)
save(img, "part10.jpg")

print("wrote", len(os.listdir(OUT)), "companions")