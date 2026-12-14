"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

A tiny, earnest kitchen robot, apron and face dusted white with flour,
proudly hoists a hilariously lopsided sourdough loaf that leans like it
might slide off the board. One glowing eye squints with pride.
Pure-Python rasterizer + PNG writer, drawn at 2x and downsampled.
"""
import math
import os
import struct
import zlib

S = 2
W = H = 1024 * S
px = bytearray(W * H * 3)


def rect(x0, y0, x1, y1, c):
    x0, y0, x1, y1 = x0 * S, y0 * S, x1 * S, y1 * S
    row = bytes(c) * max(x1 - x0, 0)
    for y in range(max(y0, 0), min(y1, H)):
        i = (y * W + max(x0, 0)) * 3
        px[i:i + len(row)] = row


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        dx = int(rx * math.sqrt(max(0.0, 1 - t * t)))
        rect(cx - dx, y, cx + dx + 1, y + 1, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(int(x0 + (y - y0) * (x1 - x0) / (y1 - y0)))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(xs[i], y, xs[i + 1] + 1, y + 1, c)


def line(x0, y0, x1, y1, w, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        circle(int(x0 + (x1 - x0) * i / steps),
               int(y0 + (y1 - y0) * i / steps), w // 2, c)


def capsule(x0, y0, x1, y1, w, c, hi=None):
    line(x0, y0, x1, y1, w, c)
    if hi:
        line(x0 - w // 5, y0 - w // 5, x1 - w // 5, y1 - w // 5, w // 3, hi)


def arc(cx, cy, rx, ry, a0, a1, w, c):
    steps = 90
    prev = None
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        p = (int(cx + rx * math.cos(a)), int(cy + ry * math.sin(a)))
        if prev:
            line(prev[0], prev[1], p[0], p[1], w, c)
        prev = p


def rrect(x0, y0, x1, y1, r, c):
    rect(x0 + r, y0, x1 - r, y1, c)
    rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)):
        circle(cx, cy, r, c)


# palette
WALL = (250, 231, 199)
WALL_D = (243, 214, 175)
WOOD = (176, 116, 66)
WOOD_D = (146, 90, 48)
TEAL = (64, 160, 158)
TEAL_D = (42, 116, 118)
TEAL_HI = (128, 205, 198)
MINT = (196, 232, 218)
FACE = (38, 52, 64)
EYE = (255, 214, 92)
CREAM = (255, 248, 232)
FLOUR = (255, 253, 247)
CRUST = (196, 124, 52)
CRUST_D = (154, 88, 34)
CRUST_HI = (232, 168, 92)
INK = (74, 52, 38)
PINK = (248, 164, 150)
RED = (214, 92, 74)

# --- warm kitchen ---
rect(0, 0, 1024, 1024, WALL)
for y in range(0, 760, 96):  # soft tile lines
    rect(0, y, 1024, y + 4, WALL_D)
for x in range(48, 1024, 128):
    rect(x, 0, x + 4, 760, WALL_D)
# window with morning sun, left
rrect(64, 96, 292, 372, 26, WOOD_D)
rrect(84, 116, 272, 352, 18, (188, 228, 238))
circle(196, 196, 46, (255, 220, 110))
ellipse(150, 306, 86, 30, (168, 214, 170))
ellipse(238, 322, 70, 26, (140, 198, 152))
rect(172, 116, 184, 352, WOOD_D)
rect(84, 226, 272, 238, WOOD_D)
# shelf with jars, right
rect(742, 300, 968, 320, WOOD)
rect(742, 320, 968, 330, WOOD_D)
for jx, jc in ((776, RED), (846, TEAL), (916, (240, 178, 84))):
    rrect(jx - 26, 226, jx + 26, 300, 10, (238, 246, 244))
    rect(jx - 26, 252, jx + 26, 292, jc)
    rect(jx - 20, 212, jx + 20, 228, WOOD_D)
# hanging lamp
line(512, 0, 512, 44, 8, INK)
poly([(452, 96), (572, 96), (536, 40), (488, 40)], RED)
circle(512, 104, 20, (255, 226, 130))
# counter / floor
rect(0, 756, 1024, 1024, WOOD)
rect(0, 756, 1024, 776, WOOD_D)
for x in range(0, 1024, 170):
    rect(x, 776, x + 5, 1024, WOOD_D)
ellipse(512, 948, 300, 44, (150, 94, 52))  # soft shadow under robot
# spilled flour on the counter
ellipse(238, 902, 130, 30, FLOUR)
ellipse(806, 918, 110, 26, FLOUR)
circle(300, 884, 22, FLOUR)
circle(748, 898, 18, FLOUR)
# tipped flour sack, left of the robot
poly([(150, 872), (196, 760), (286, 748), (318, 872)], (232, 210, 170))
poly([(196, 760), (286, 748), (300, 800), (206, 812)], (246, 230, 196))
ellipse(246, 786, 44, 18, FLOUR)
line(196, 830, 300, 822, 6, (206, 178, 134))

# --- robot legs and feet ---
capsule(452, 838, 444, 912, 44, TEAL_D)
capsule(572, 838, 580, 912, 44, TEAL_D)
ellipse(430, 930, 66, 26, TEAL_D)
ellipse(594, 930, 66, 26, TEAL_D)
ellipse(414, 920, 34, 14, TEAL_HI)
ellipse(578, 920, 34, 14, TEAL_HI)

# --- arms raised, hoisting the board (drawn before body so shoulders tuck) ---
capsule(392, 690, 300, 520, 52, TEAL, TEAL_HI)
capsule(300, 520, 268, 356, 48, TEAL, TEAL_HI)
capsule(632, 690, 724, 520, 52, TEAL, TEAL_HI)
capsule(724, 520, 756, 356, 48, TEAL, TEAL_HI)
circle(392, 690, 40, TEAL_D)   # shoulder joints
circle(632, 690, 40, TEAL_D)
circle(300, 520, 30, TEAL_D)   # elbows
circle(724, 520, 30, TEAL_D)

# --- body ---
rrect(386, 622, 638, 872, 84, TEAL_D)
rrect(398, 610, 626, 860, 80, TEAL)
ellipse(462, 668, 44, 84, TEAL_HI)  # sheen
# apron, dusted with flour
poly([(448, 640), (576, 640), (612, 852), (412, 852)], CREAM)
poly([(448, 640), (576, 640), (588, 716), (436, 716)], (255, 240, 214))
rect(436, 706, 588, 722, RED)  # apron strap band
for fx, fy, fr in ((470, 770, 36), (540, 806, 30), (500, 836, 24),
                   (566, 748, 20), (452, 820, 18)):
    ellipse(fx, fy, fr, fr * 2 // 3, FLOUR)
circle(512, 664, 17, RED)      # one proud button
circle(506, 658, 6, (255, 190, 170))

# --- head ---
capsule(512, 612, 512, 574, 40, TEAL_D)          # neck
circle(356, 486, 34, TEAL_D)                     # ear knobs
circle(668, 486, 34, TEAL_D)
circle(356, 486, 16, EYE)
circle(668, 486, 16, EYE)
rrect(360, 372, 664, 612, 92, TEAL_D)
rrect(372, 360, 652, 600, 88, MINT)
ellipse(446, 420, 52, 30, (226, 246, 236))       # head sheen
# antenna with a flour puff on top
line(512, 362, 512, 322, 12, TEAL_D)
circle(512, 310, 20, RED)
circle(496, 296, 16, FLOUR)
circle(528, 298, 13, FLOUR)
# face screen
rrect(408, 408, 616, 564, 64, FACE)
# one big glowing eye, wide with hope
circle(472, 472, 42, (120, 92, 40))
circle(472, 472, 34, EYE)
circle(460, 458, 12, (255, 250, 224))
circle(486, 488, 7, (255, 250, 224))
# the other eye squinting with pride
arc(562, 478, 34, 22, math.radians(200), math.radians(340), 13, EYE)
# tiny open smile of disbelief
arc(512, 512, 30, 24, math.radians(15), math.radians(165), 11, EYE)
ellipse(438, 528, 26, 15, PINK)   # cheeks
ellipse(586, 528, 26, 15, PINK)
# flour dusted across the face and head
for fx, fy, fr in ((404, 396, 26), (620, 404, 22), (588, 372, 16),
                   (424, 560, 18), (606, 548, 15), (512, 378, 14)):
    circle(fx, fy, fr, FLOUR)
circle(446, 500, 10, FLOUR)
circle(592, 452, 9, FLOUR)

# --- the board, tilted, and the lopsided loaf ---
poly([(196, 372), (828, 316), (840, 352), (208, 410)], WOOD_D)
poly([(196, 362), (828, 306), (840, 342), (208, 400)], WOOD)
line(250, 372, 780, 322, 5, WOOD_D)
# hands gripping the board ends, floury fingers
for hx, hy in ((252, 368), (772, 322)):
    circle(hx, hy, 34, TEAL_D)
    circle(hx, hy, 26, TEAL)
    for dx in (-18, 0, 18):
        circle(hx + dx, hy - 22, 11, FLOUR)
# loaf: high proud left side, sagging droop sliding right
ellipse(496, 244, 222, 130, CRUST_D)
ellipse(706, 296, 98, 82, CRUST_D)       # the droop
ellipse(486, 230, 214, 124, CRUST)
ellipse(698, 284, 90, 74, CRUST)
ellipse(408, 186, 112, 50, CRUST_HI)     # baked sheen
ellipse(620, 232, 68, 32, CRUST_HI)
# scoring slashes, one sliding off with the droop
for sx, sy in ((372, 206), (478, 182), (584, 196)):
    arc(sx, sy, 44, 20, math.radians(200), math.radians(330), 13, CREAM)
arc(706, 262, 38, 18, math.radians(190), math.radians(320), 12, CREAM)
# flour dusting on the crust, flat patches rather than blobs
for fx, fy, fr in ((330, 168, 30), (520, 140, 34), (640, 172, 24),
                   (438, 146, 22), (742, 238, 18)):
    ellipse(fx, fy, fr, fr // 3, FLOUR)
# a drip of dough about to escape
capsule(792, 318, 798, 366, 26, CRUST)
circle(798, 376, 17, CRUST_HI)

# --- flour cloud and falling dust ---
for fx, fy, fr in ((238, 452, 30), (282, 420, 22), (786, 452, 28),
                   (742, 416, 20), (196, 540, 18), (828, 540, 18)):
    circle(fx, fy, fr, FLOUR)
for fx, fy in ((320, 600), (700, 606), (262, 660), (762, 668),
               (356, 300), (672, 150), (180, 300), (856, 240)):
    circle(fx, fy, 8, FLOUR)
# proud sparkles
for cx, cy, r in ((150, 150, 20), (884, 140, 17), (872, 640, 14),
                  (140, 650, 13)):
    poly([(cx, cy - r), (cx + r // 4, cy - r // 4), (cx + r, cy),
          (cx + r // 4, cy + r // 4), (cx, cy + r), (cx - r // 4, cy + r // 4),
          (cx - r, cy), (cx - r // 4, cy - r // 4)], (255, 196, 84))


def chunk(kind, data):
    return (struct.pack(">I", len(data)) + kind + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))


# downsample 2x for smooth edges
out = bytearray(1024 * 1024 * 3)
for y in range(1024):
    for x in range(1024):
        i = ((2 * y) * W + 2 * x) * 3
        j = (y * 1024 + x) * 3
        for ch in range(3):
            out[j + ch] = (px[i + ch] + px[i + 3 + ch]
                           + px[i + W * 3 + ch] + px[i + W * 3 + 3 + ch]) // 4

raw = b"".join(b"\x00" + bytes(out[y * 3072:(y + 1) * 3072]) for y in range(1024))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", 1024, 1024, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as fh:
    fh.write(png)
