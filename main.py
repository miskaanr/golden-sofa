"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Stdlib-only editorial cartoon drawn pixel by pixel at 2x and downsampled.
A golden retriever sits proudly in the exploded middle cushion, fluff
everywhere, calmly insisting the cushion did it by itself.
Writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), 1024x1024.
"""
import math
import os
import struct
import sys
import zlib

S = 2            # supersample factor
W = H = 1024
CW = W * S
px = bytearray(CW * CW * 3)

CREAM = (246, 231, 199)
WALL = (250, 238, 210)
FLOOR = (196, 138, 92)
FLOOR_D = (170, 112, 70)
TEAL = (31, 122, 122)
TEAL_D = (20, 88, 92)
TEAL_L = (64, 155, 150)
INK = (43, 36, 32)
WHITE = (255, 253, 248)
FLUFF_SH = (214, 205, 190)
GOLD = (232, 164, 62)
GOLD_D = (196, 124, 38)
GOLD_L = (247, 196, 106)
MUZZLE = (252, 226, 178)
PINK = (226, 120, 110)
RED = (198, 62, 52)


def _span(y, x0, x1, c):
    if y < 0 or y >= CW:
        return
    x0 = max(0, x0); x1 = min(CW - 1, x1)
    if x1 < x0:
        return
    i = (y * CW + x0) * 3
    px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def rect(x, y, w, h, c):
    for yy in range(int(y * S), int((y + h) * S)):
        _span(yy, int(x * S), int((x + w) * S) - 1, c)


def ellipse(cx, cy, rx, ry, c):
    cx, cy, rx, ry = cx * S, cy * S, rx * S, ry * S
    for yy in range(int(cy - ry), int(cy + ry) + 1):
        t = (yy - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        _span(yy, int(cx - dx), int(cx + dx), c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def poly(pts, c):
    pts = [(x * S, y * S) for x, y in pts]
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)), int(max(ys)) + 1):
        xs = []
        n = len(pts)
        for i in range(n):
            x0, y0 = pts[i]; x1, y1 = pts[(i + 1) % n]
            if (y0 <= yy < y1) or (y1 <= yy < y0):
                xs.append(x0 + (yy - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            _span(yy, int(xs[i]), int(xs[i + 1]), c)


def line(x0, y0, x1, y1, wdt, c):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * 2))
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, wdt / 2, c)


def rounded(x, y, w, h, r, c):
    rect(x + r, y, w - 2 * r, h, c)
    rect(x, y + r, w, h - 2 * r, c)
    for cx, cy in ((x + r, y + r), (x + w - r, y + r),
                   (x + r, y + h - r), (x + w - r, y + h - r)):
        circle(cx, cy, r, c)


def cloud(cx, cy, scale, c=WHITE, shadow=True):
    blobs = [(-46, 8, 34), (-18, -14, 40), (16, -18, 44), (46, 6, 34),
             (0, 14, 42), (-34, 22, 30), (34, 22, 30)]
    if shadow:
        for dx, dy, r in blobs:
            circle(cx + dx * scale, cy + dy * scale + 5 * scale,
                   r * scale, FLUFF_SH)
    for dx, dy, r in blobs:
        circle(cx + dx * scale, cy + dy * scale, r * scale, c)


# 5x7 bitmap font, only glyphs the cartoon needs
FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11100 10010 10001 10001 10001 10010 11100",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110",
    "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 10101 01010",
    "X": "10001 01010 00100 00100 00100 01010 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100",
    ".": "00000 00000 00000 00000 00000 01100 01100",
    "!": "00100 00100 00100 00100 00100 00000 00100",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def text(x, y, s, scale, c):
    cx = x
    for ch in s.upper():
        rows = FONT.get(ch, FONT[" "]).split()
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    rect(cx + rx * scale, y + ry * scale, scale, scale, c)
        cx += 6 * scale
    return cx - x


def text_centered(cx, y, s, scale, c):
    wdt = len(s) * 6 * scale - scale
    text(cx - wdt / 2, y, s, scale, c)


def draw():
    # room
    rect(0, 0, W, H, WALL)
    rect(0, 800, W, 224, FLOOR)
    for i in range(6):
        line(0, 838 + i * 34, W, 838 + i * 34, 3, FLOOR_D)
    # picture frame, knocked crooked by the blast
    poly([(96, 92), (268, 66), (282, 196), (110, 222)], INK)
    poly([(112, 104), (254, 82), (266, 184), (124, 206)], CREAM)
    ellipse(160, 140, 14, 34, GOLD_D)     # framed portrait of the suspect
    ellipse(216, 140, 14, 34, GOLD_D)
    circle(188, 128, 26, GOLD_L)
    ellipse(188, 176, 42, 26, GOLD)
    text_centered(190, 238, "GOOD BOY", 3, INK)

    # sofa back + arms
    rounded(92, 300, 840, 420, 70, INK)
    rounded(104, 312, 816, 396, 62, TEAL)
    for x in (300, 512, 724):             # back cushion seams
        line(x, 330, x, 560, 6, TEAL_D)
    rounded(64, 470, 150, 330, 56, INK)
    rounded(76, 482, 126, 306, 48, TEAL_L)
    rounded(810, 470, 150, 330, 56, INK)
    rounded(822, 482, 126, 306, 48, TEAL_L)
    # intact side seat cushions
    rounded(196, 610, 230, 150, 34, INK)
    rounded(206, 620, 210, 130, 28, TEAL_L)
    rounded(598, 610, 230, 150, 34, INK)
    rounded(608, 620, 210, 130, 28, TEAL_L)
    # exploded centre cushion: jagged dark crater
    burst = []
    for i in range(28):
        a = i / 28 * 2 * math.pi
        r = 172 if i % 2 == 0 else 108
        burst.append((512 + r * 1.45 * math.cos(a), 672 + r * 0.66 * math.sin(a)))
    poly(burst, INK)
    burst2 = [(512 + (x - 512) * 0.88, 672 + (y - 672) * 0.85) for x, y in burst]
    poly(burst2, (70, 52, 44))
    # torn fabric flaps
    poly([(356, 640), (300, 560), (392, 596)], TEAL_D)
    poly([(668, 640), (728, 552), (636, 594)], TEAL_D)
    poly([(430, 742), (398, 820), (486, 776)], TEAL_D)
    for x0, y0, x1, y1 in [(330, 620, 252, 566), (694, 620, 776, 560),
                           (300, 712, 214, 730), (724, 712, 814, 726)]:
        line(x0, y0, x1, y1, 9, WHITE)
        circle(x1, y1, 15, WHITE)

    # fluff explosion behind / around the dog
    for cx, cy, sc in [(300, 560, 1.0), (724, 548, 1.05), (238, 680, 0.9),
                       (790, 676, 0.95), (392, 468, 0.8), (636, 462, 0.85)]:
        cloud(cx, cy, sc)
    for cx, cy, r in [(180, 420, 26), (852, 404, 30), (150, 300, 18),
                      (884, 286, 20), (512, 330, 22), (330, 352, 16),
                      (700, 340, 17)]:
        cloud(cx, cy, r / 42)

    # ---- the dog, planted proudly in the crater ----
    # tail curled out, tip buried in fluff
    line(618, 742, 724, 700, 52, GOLD_D)
    line(724, 700, 756, 640, 44, GOLD)
    cloud(762, 628, 0.55)
    # haunches + body
    ellipse(398, 742, 96, 82, INK)
    ellipse(626, 742, 96, 82, INK)
    ellipse(398, 736, 86, 74, GOLD)
    ellipse(626, 736, 86, 74, GOLD)
    poly([(410, 470), (614, 470), (668, 790), (356, 790)], INK)
    poly([(422, 478), (602, 478), (652, 782), (372, 782)], GOLD)
    ellipse(512, 640, 104, 150, MUZZLE)   # cream chest
    # front legs, perfectly straight, innocent
    for x in (448, 548):
        rounded(x, 640, 52, 168, 24, INK)
        rounded(x + 7, 648, 38, 152, 18, GOLD_L)
        ellipse(x + 26, 812, 40, 22, INK)
        ellipse(x + 26, 808, 34, 18, MUZZLE)
        for dx in (-14, 0, 14):
            line(x + 26 + dx, 796, x + 26 + dx, 812, 4, GOLD_D)
    # ears
    ellipse(392, 392, 58, 118, INK)
    ellipse(632, 392, 58, 118, INK)
    ellipse(396, 396, 46, 104, GOLD_D)
    ellipse(628, 396, 46, 104, GOLD_D)
    # head
    ellipse(512, 386, 142, 128, INK)
    ellipse(512, 382, 132, 118, GOLD)
    ellipse(512, 330, 96, 62, GOLD_L)
    # muzzle
    ellipse(512, 452, 84, 58, INK)
    ellipse(512, 448, 76, 51, MUZZLE)
    ellipse(512, 424, 34, 24, INK)        # nose
    circle(500, 416, 8, WHITE)
    line(512, 446, 512, 468, 6, INK)
    line(512, 468, 472, 484, 6, INK)      # smug little smirk
    line(512, 468, 556, 478, 6, INK)
    # half-lidded eyes looking sideways, one brow raised
    for cx in (452, 572):
        ellipse(cx, 366, 30, 26, WHITE)
        circle(cx + 12, 370, 13, INK)     # pupils slid to the side
        circle(cx + 16, 364, 4, WHITE)
        rect(cx - 32, 332, 64, 22, GOLD)  # heavy lids
        line(cx - 30, 356, cx + 30, 356, 7, INK)
    line(420, 318, 484, 306, 10, GOLD_D)  # brow up
    line(542, 326, 604, 326, 10, GOLD_D)  # brow flat
    circle(404, 438, 20, PINK)            # blush
    circle(620, 438, 20, PINK)
    # the evidence he forgot: a scrap of the cushion still in his mouth
    poly([(548, 478), (624, 500), (596, 562), (556, 522)], INK)
    poly([(552, 486), (612, 504), (590, 550), (558, 518)], TEAL)
    for t in (0.2, 0.45, 0.7):
        circle(552 + 52 * t, 492 + 34 * t, 4, WHITE)
    cloud(438, 262, 0.62)                 # fluff wig, worn with dignity
    cloud(640, 300, 0.4)

    # fluff throne in front + drifts on the floor
    cloud(512, 862, 1.12)
    cloud(300, 852, 0.95)
    cloud(724, 852, 1.0)
    cloud(150, 902, 0.9)
    cloud(874, 902, 0.95)
    cloud(512, 930, 1.2)
    for cx, cy, r in [(96, 820, 16), (928, 812, 18), (240, 952, 14),
                      (792, 956, 15), (512, 872, 13)]:
        cloud(cx, cy, r / 42)

    # speech bubble: the denial
    poly([(648, 238), (596, 330), (712, 262)], INK)
    poly([(652, 244), (612, 316), (700, 260)], WHITE)
    rounded(560, 64, 424, 184, 44, INK)
    rounded(570, 74, 404, 164, 38, WHITE)
    text_centered(772, 100, "IT JUST", 8, INK)
    text_centered(772, 172, "EXPLODED.", 7, RED)


def png_bytes():
    # downsample 2x2 box
    out = bytearray(W * H * 3)
    for y in range(H):
        r0 = (2 * y) * CW * 3
        r1 = (2 * y + 1) * CW * 3
        o = y * W * 3
        for x in range(W):
            i0 = r0 + 6 * x; i1 = r1 + 6 * x; j = o + 3 * x
            out[j] = (px[i0] + px[i0 + 3] + px[i1] + px[i1 + 3]) // 4
            out[j + 1] = (px[i0 + 1] + px[i0 + 4] + px[i1 + 1] + px[i1 + 4]) // 4
            out[j + 2] = (px[i0 + 2] + px[i0 + 5] + px[i1 + 2] + px[i1 + 5]) // 4
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += out[y * W * 3:(y + 1) * W * 3]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def main():
    draw()
    data = png_bytes()
    if len(data) > 1048576:
        print("image over 1 MiB gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(f"wrote {W}x{H} PNG, {len(data)} bytes, to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
