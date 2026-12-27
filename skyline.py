"""Night shift — a 12-second pixel city loop.

Run `python skyline.py` with Python 3.10+ and Pillow installed.
The animated banner and reduced-motion still are written to ./assets.
The city, train, cat and lettering are drawn entirely with pixel primitives.
"""

from pathlib import Path
from PIL import Image, ImageDraw
import math
import random
from math import sin, pi

# Only city lights, the ticker, clouds, train, stars and cat need to move.
# Work at half resolution and double the pixels before GIF encoding.
N_FRAMES = 180


def ease(progress):
    """Symmetric quadratic easing for typing and erasing the subtitle."""
    distance = min(progress, 1 - progress)
    return (2 * distance**2) if progress <= 0.5 else (1 - 2 * distance**2)


W, H = 480, 166
tau = 2 * pi


def color(c):
    if isinstance(c, tuple):
        return c
    return tuple(bytes.fromhex(c))


def mix(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(color(a), color(b)))


def at(a, b, c):
    d.point((round(a), round(b)), color(c))


def rect(x, y, w, h, c):
    if w >= 1 and h >= 1:
        d.rectangle((round(x), round(y), round(x + w - 1), round(y + h - 1)), color(c))


def line(x, y, a, b, c, w=1):
    d.line((round(x), round(y), round(a), round(b)), color(c), w)


def poly(ps, c):
    d.polygon([(round(x), round(y)) for x, y in ps], color(c))


def disk(x, y, r, c):
    d.ellipse((x - r, y - r, x + r, y + r), color(c))


def star(x, y, r, c):
    if r < 0:
        return
    if r > 1:
        disk(x, y, 1, c)
    if r >= 3:
        rect(x - 1, y - 1, 3, 3, c)
    rect(x - r, y, 2 * r + 1, 1, c)
    rect(x, y - r, 1, 2 * r + 1, c)
    if r > 0:
        at(x, y, "ffffff")


def new(w, h, c):
    global im, d
    im = Image.new("RGB", (w, h), color(c))
    d = ImageDraw.Draw(im)


def typeface():
    """Each hex byte describes one five-pixel row of a 5 by 7 glyph."""
    return dict(
        zip(
            "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789./+>_#-",
            [
                "0e11111f111111",
                "1e11111e11111e",
                "0f10101010100f",
                "1e11111111111e",
                "1f10101e10101f",
                "1f10101e101010",
                "0f10101711110f",
                "1111111f111111",
                "0e04040404040e",
                "0702020212120c",
                "11121418141211",
                "1010101010101f",
                "111b1515111111",
                "11191513111111",
                "0e11111111110e",
                "1e11111e101010",
                "0e11111115120d",
                "1e11111e141211",
                "0f10100e01011e",
                "1f040404040404",
                "1111111111110e",
                "11111111110a04",
                "1111111515150a",
                "11110a040a1111",
                "11110a04040404",
                "1f01020408101f",
                "0e11131519110e",
                "040c040404040e",
                "0e11010204081f",
                "1e01010e01011e",
                "02060a121f0202",
                "1f10101e01011e",
                "0f10101e11110e",
                "1f010102040808",
                "0e11110e11110e",
                "0e11110f01011e",
                "00000000000004",
                "00010204081000",
                "0004041f040400",
                "00100804081000",
                "0000000000001f",
                "000a1f0a1f0a00",
                "0000001f000000",
            ],
        )
    )


face = typeface()


def label(s, x, y, c, k=1):
    for ch in s:
        if ch in face:
            for j, n in enumerate(bytes.fromhex(face[ch])):
                for i in range(5):
                    if n & (16 >> i):
                        rect(x + i * k, y + j * k, k, k, c)
        x += k * (4 if ch == " " else 6)
    return x


large = {
    "R": (
        "1111110",
        "1100011",
        "1100011",
        "1100011",
        "1111110",
        "1111000",
        "1101100",
        "1100110",
        "1100011",
    ),
    "o": (
        "0000000",
        "0000000",
        "0111110",
        "1100011",
        "1100011",
        "1100011",
        "1100011",
        "1100011",
        "0111110",
    ),
    "n": (
        "0000000",
        "0000000",
        "1101110",
        "1110011",
        "1100011",
        "1100011",
        "1100011",
        "1100011",
        "1100011",
    ),
    "i": ("11", "00", "11", "11", "11", "11", "11", "11", "11"),
    "t": (
        "01100",
        "01100",
        "11111",
        "01100",
        "01100",
        "01100",
        "01100",
        "01100",
        "00111",
    ),
    "M": (
        "110000011",
        "111000111",
        "111101111",
        "110111011",
        "110010011",
        "110000011",
        "110000011",
        "110000011",
        "110000011",
    ),
    "e": (
        "0000000",
        "0000000",
        "0111110",
        "1100011",
        "1100011",
        "1111111",
        "1100000",
        "1100000",
        "0111111",
    ),
    "h": (
        "1100000",
        "1100000",
        "1101110",
        "1110011",
        "1100011",
        "1100011",
        "1100011",
        "1100011",
        "1100011",
    ),
    "a": (
        "0000000",
        "0000000",
        "0111110",
        "0000011",
        "0111111",
        "1100011",
        "1100011",
        "1100111",
        "0111011",
    ),
}


def title(x, y, phase):
    for ch in "Ronit Mehta":
        if ch == " ":
            x += 11
            continue
        for j, row in enumerate(large[ch]):
            for i, on in enumerate(row):
                if on == "0":
                    continue
                X = x + 3 * i
                Y = y + 3 * j
                if phase == 0:
                    rect(X - 1, Y - 1, 6, 9, "171044")
                if phase == 1:
                    rect(X, Y + 1, 4, 5, "7851c5")
                if phase == 2:
                    rect(
                        X,
                        Y,
                        3,
                        3,
                        [
                            "ffffff",
                            "ffffff",
                            "ffffff",
                            "ffffff",
                            "ffffff",
                            "f9f6ff",
                            "f9f6ff",
                            "e8e4ff",
                            "d9d0ff",
                        ][j],
                    )
        x += len(row) * 3 + 4


def sky():
    """Paint the fixed sky and three passes of hand-lettered pixel type."""
    new(W, H, "0c0c2d")
    ramps = [
        (0, "090c2c"),
        (30, "191653"),
        (65, "403193"),
        (86, "6850cb"),
        (106, "bb6be0"),
        (126, "ff93da"),
        (166, "8d65dd"),
    ]
    for (u, a), (v, b) in zip(ramps, ramps[1:]):
        for y in range(u, v):
            rect(0, y, W, 1, mix(a, b, (y - u) / (v - u)))
    x0, y0 = 360, 53
    for y in range(127):
        for x in range(x0 - 135, W):
            r = math.hypot(x - x0, y - y0)
            t = max(0, 1 - r / 128) ** 3
            if t > 0.015:
                at(x, y, mix(im.getpixel((x, y)), "6590ff", t))
    rng = random.Random(19)
    for _ in range(270):
        x = rng.randrange(480)
        y = rng.randrange(0, 101)
        if (22 < x < 270 and 29 < y < 92) or (x - x0) ** 2 + (y - y0) ** 2 < 36**2:
            continue
        at(x, y, rng.choice(["665ec6", "4a4d9c", "6669cc", "c4abfa", "9c8fff"]))
    for r, c in [
        (37, "5561d6"),
        (34, "8289ff"),
        (32, "b6c4ff"),
        (31, "e5faff"),
        (30, "f1faff"),
    ]:
        disk(x0, y0, r, c)
    for y in range(-30, 31):
        dx = int(math.sqrt(900 - y * y))
        rect(x0 - dx, y0 + y, dx * 2 + 1, 1, mix("fbffff", "a4d2ff", (y + 30) / 60))
    for cx, cy, r in [
        (347, 39, 6),
        (356, 43, 5),
        (339, 48, 4),
        (375, 58, 9),
        (363, 65, 4),
        (381, 48, 3),
        (348, 62, 3),
        (367, 31, 2),
        (343, 54, 2),
        (371, 71, 3),
        (373, 50, 1),
        (345, 44, 7),
        (342, 43, 4),
    ]:
        for _ in range(r * 5):
            dx = rng.randint(-r, r)
            dy = rng.randint(-r, r)
            if dx * dx + dy * dy <= r * r:
                rect(
                    cx + dx,
                    cy + dy,
                    rng.randint(1, 3),
                    1,
                    mix(im.getpixel((cx + dx, cy + dy)), "87b5ff", 0.24),
                )
    for p in range(3):
        title(32, 37, p)
    return im.copy()


def cloud(x, y, w, h, seed, base, edge):
    rng = random.Random(seed)
    pts = [(0, 0)]
    a = 0
    while a < w:
        size = rng.randint(3, 9)
        v = int(
            (sin(pi * a / w) ** 1.4) * h * (0.6 + 0.4 * sin(2 * pi * a / w + seed))
        ) + rng.randrange(0, h // 3 + 1)
        pts.extend([(a, -v), (a + size, -v)])
        a += size
    pts.extend([(a, 0), (w * 0.55, 1), (w * 0.2, 1)])
    for inc, c in [(1, edge), (0, base)]:
        poly([(x + i, y + j + inc) for i, j in pts], c)
    for _ in range(6):
        xx = x + rng.randint(-13, w + 4)
        v = rng.randint(2, 4)
        rect(xx, y + v, rng.randint(3, 13), 1, edge if v == 2 else base)


def skyline():
    """Cache the city layers. Keep antenna coordinates for the blinking lights."""
    new(W, H, "000000")
    rng = random.Random(418)
    lights = []
    for n, (base, side, top, win, y0, y1) in enumerate(
        [
            ("7352c3", "9060d7", "e297ff", ["ddaaff", "ae86fc"], 87, 113),
            ("493aa3", "6044bd", "b983f1", ["aa87ed", "dd94ff", "8293ff"], 95, 122),
            (
                "252369",
                "443694",
                "9077fa",
                ["718aff", "c58dfa", "7272e9", "e59aff"],
                86,
                137,
            ),
            (
                "101238",
                "22215b",
                "5e50b7",
                ["6562d6", "a878ec", "50baf5", "ff8ecc", "8195fa"],
                104,
                149,
            ),
        ]
    ):
        x = -13
        while x < W:
            w = rng.randint(7 + 2 * n, 14 + 4 * n)
            y = rng.randint(y0, y1)
            if x < 262:
                y = max(95, y + 9)
            if x > 409:
                y -= rng.randint(4, 23)
            if 270 < x < 314:
                y -= rng.randint(6, 24)
            if rng.random() < 0.5:
                rect(x + 3, y - 5, w - 6, 5, base)
                ht = rng.randint(5, 17)
                rect(x + w // 2, y - ht, 1, ht, base)
                if n > 1:
                    lights.append((x + w // 2, y - ht))
            rect(x, y, w, 166 - y, base)
            rect(x, y, w, 1, top)
            rect(x + (0 if x > 360 else w - 3), y + 1, 3, 166 - y, side)
            dx = rng.randint(3, 5)
            dy = rng.randint(4, 6)
            c = rng.choice(win)
            for j in range(y + 3, 152, dy):
                for i in range(x + 2, x + w - dx + 1, dx):
                    if rng.random() < 0.42:
                        cc = c if rng.random() < 0.61 else rng.choice(win)
                        rect(i, j, dx - 1, 1 if n < 2 else 2, cc)
            if w >= 16 and rng.random() < 0.45:
                r = rng.randint(6, 16)
                rect(x + w - 4, y + 3, 2, r, c)
            x += w + rng.randrange(0, 4)
    # rooftop observation tower
    for x, y in [(306, 29), (451, 10)]:
        b = "151644"
        rim_light = "7560d7"
        line(x, y, x, 131, b)
        lights.append((x, y))
        for k in range(3):
            rect(x - k - 1, y + 10 + k * 9, k * 2 + 3, 12, b)
            rect(x - k - 1, y + 10 + k * 9, 1, 9, rim_light)
            rect(x - k - 1, y + 13 + k * 9, k * 2 + 3, 2, "ff84c4")
        poly(
            [
                (x - 3, y + 31),
                (x + 3, y + 31),
                (x + 6, y + 57),
                (x + 12, 132),
                (x - 12, 132),
                (x - 6, y + 57),
            ],
            b,
        )
        for k in range(6):
            Y = y + 40 + 11 * k
            line(x - 4 - k, Y, x + 4 + k, Y + 10, rim_light)
            line(x + 4 + k, Y, x - 4 - k, Y + 10, "5552a8")
        for j, w in [(34, 7), (36, 11), (39, 9), (41, 7), (55, 9), (58, 11)]:
            rect(x - w, y + j, 2 * w + 1, 3, b)
            rect(x - w, y + j, 2 * w + 1, 1, "8472ff" if j != 36 else "ff91c8")
        for a in range(-9, 10, 3):
            rect(x + a, y + 37, 2, 1, "67e4ff")
    return im.copy(), lights


def metro(x, y):
    for k in range(4):
        a = x + k * 70
        v = "1d1b4b"
        h = "9baeff"
        rect(a - 1, y + 5, 3, 9, v)
        rect(a + 5, y - 1, 51, 2, "242357")
        rect(a + 2, y, 66, 16, v)
        rect(a + 2, y, 66, 1, h)
        rect(a + 2, y + 1, 66, 2, "5455b1")
        rect(a + 2, y + 10, 66, 3, "616ac8")
        rect(a + 2, y + 11, 66, 1, "fd74c2")
        for j in range(3):
            b = a + 4 + j * 23
            rect(b, y + 2, 6, 12, "36387a")
            rect(b + 1, y + 4, 4, 5, "c6daff")
            rect(b + 2, y + 4, 1, 6, "505595")
            if j == 2:
                continue
            for t in range(3):
                rect(b + 7 + t * 5, y + 4, 4, 5, "8ce8ff")
                rect(b + 7 + t * 5, y + 5, 4, 2, "d0faff")
                if (j + k + t) % 3 == 0:
                    rect(b + 8 + t * 5, y + 7, 2, 2, "5474b9")
        if k == 3:
            poly(
                [
                    (a + 55, y),
                    (a + 64, y),
                    (a + 72, y + 9),
                    (a + 72, y + 13),
                    (a + 55, y + 13),
                ],
                "707bdb",
            )
            poly(
                [(a + 58, y + 3), (a + 65, y + 3), (a + 70, y + 9), (a + 58, y + 9)], v
            )
            rect(a + 67, y + 10, 6, 2, "daffff")
            line(a + 72, y + 11, a + 99, y + 11, "88cbff")
        if k == 0:
            rect(a + 2, y + 10, 3, 2, "ff5096")


def bridge():
    b = "0a0c27"
    rect(0, 145, W, 8, b)
    rect(0, 144, W, 1, "7a6ecd")
    rect(0, 147, W, 1, "464582")
    for i in range(0, W, 8):
        rect(i, 146, 4, 2, "343068")
    for i in range(-40, W, 57):
        rect(i, 152, 7, 14, b)
        line(i + 3, 162, i + 15, 151, b, 4)
        line(i + 3, 162, i - 9, 151, b, 4)
    for x in range(0, W, 82):
        rect(x + 7, 119, 2, 26, "161435")
        rect(x + 4, 119, 11, 2, "161435")
        for n in range(82):
            at(x + 8 + n, 120 + 3 * sin(pi * n / 82), "24204a")


def cat(x, y, fr, turn=False):
    shade = "0a0b26"
    rim = "9c8aff"
    t = tau * fr / 45
    path = []
    for n in range(22):
        a = n / 21
        px = x + 4 + 15 * a + 2 * sin(t) * a
        py = y - 1 - 5 * sin(pi * a) + 5 * a + 5 * sin(t - 2 * a) * a * a
        path.append((round(px), round(py)))
    d.line(path, fill=color(shade), width=4)
    for a, b in path:
        rect(a - 1, b - 1, 3, 3, shade)
    poly(
        [
            (x - 7, y),
            (x - 7, y - 5),
            (x - 4, y - 15),
            (x + 3, y - 15),
            (x + 7, y - 6),
            (x + 7, y),
        ],
        shade,
    )
    h = y - 19 + round(0.65 * sin(t))
    for a, c in [(-1, rim), (0, shade)]:
        z = h + a
        poly(
            [
                (x - 7, z - 7),
                (x - 3, z - 4),
                (x + 2, z - 4),
                (x + 6, z - 7),
                (x + 6, z + 2),
                (x + 4, z + 5),
                (x - 5, z + 5),
                (x - 7, z + 2),
            ],
            c,
        )
    rect(x - 5, h + 5, 10, 2, "aa6dff")
    rect(x - 5, h + 5, 7, 1, "64e2ff")
    line(x - 4, h + 7, x - 7, y - 4, "6c61c6")
    if turn:
        rect(x - 5, h, 2, 2, "99fbff")
        rect(x + 1, h, 2, 2, "99fbff")
    for a in range(10):
        yy = h + 6 - 2 * sin(t + a * 0.7) + a * 0.24
        rect(x + 5 + a, yy, 2, 2, "a57aff")


def foreground(fr):
    b = "090920"
    for x, y, w in [(380, 130, 100), (414, 115, 66), (467, 109, 13), (-1, 149, 55)]:
        rect(x, y, w, 168 - y, b)
        rect(x - 2, y - 4, w + 3, 5, b)
        rect(x - 2, y - 4, w + 3, 1, "5953ad")
        rect(x, y + 2, w, 1, "252557")
        for i in range(x + 6, x + w, 10):
            rect(i, y + 8, 5, 8, "191a44")
            if i % 7 < 3:
                rect(i + 1, y + 9, 3, 3, "6664ce")
    # Water tank and its supports
    for x in [346, 372]:
        rect(x, 108, 3, 56, b)
    for yy in range(112, 160, 22):
        line(346, yy, 373, yy + 22, b, 2)
        line(346, yy + 22, 373, yy, b, 2)
    rect(342, 77, 38, 34, b)
    rect(340, 77, 42, 2, "161237")
    rect(340, 76, 42, 1, "b7a4ff")
    for x in range(345, 378, 4):
        rect(x, 81, 2, 28, "131138")
    for y in [84, 99, 107]:
        rect(341, y, 40, 2, "0b0a27")
    for y in range(82, 110, 4):
        rect(376, y, 5, 1, "2b255a")
    rect(375, 81, 1, 30, "34296b")
    rect(380, 81, 1, 30, "34296b")
    cat(359, 76, fr, fr % 90 in range(20, 51))
    x = 12
    rect(x, 79, 5, 91, b)
    rect(x - 13, 84, 28, 3, b)
    rect(x - 8, 95, 22, 3, b)
    for i in [-9, -3, 8, 13]:
        rect(x + i, 80, 2, 5, b)
    for i in range(4):
        for a in range(201):
            at(
                13 + a,
                83 + 6 * i + (41 - 4 * i) * a / 200 + (10 + 2 * i) * sin(pi * a / 200),
                b,
            )
    rect(212, 113, 3, 53, b)
    rect(208, 114, 13, 2, b)
    for a in range(200):
        at(213 + a, 115 - 43 * a / 200 + 22 * sin(pi * a / 200), b)
    for x, y in [(408, 69), (466, 43)]:
        rect(x, y, 3, 61, b)
        rect(x - 6, y + 3, 15, 2, b)
        for i in range(87):
            at(x + i, y + 4 - 0.43 * i + 9 * sin(pi * i / 87), b)
            at(x + i, y + 6 - 0.41 * i + 11 * sin(pi * i / 87), b)


def render(fr):
    """Draw a frame from back to front using the two cached layers."""
    global im, d
    im = bg.copy()
    d = ImageDraw.Draw(im)
    t = fr / N_FRAMES
    for k, (x, y) in enumerate(
        [
            (28, 19),
            (93, 11),
            (187, 23),
            (271, 62),
            (329, 17),
            (206, 80),
            (280, 37),
            (399, 31),
            (421, 10),
            (453, 80),
            (137, 24),
            (466, 19),
        ]
    ):
        star(x, y, round(1 + 1.75 * sin(tau * (t * 3 + k * 0.18))), "b9caff")
    for start, x, y in [(12, 297, 3), (72, 174, 1), (108, 448, 3), (130, 312, 15)]:
        a = (fr - start) % 180
        if a >= 19:
            continue
        for j in range(37):
            dx = 4 * a - j
            if dx >= 0:
                px = x - dx
                py = y + dx * 0.4
                v = (1 - a / 19) * (1 - j / 37)
                at(px, py, mix(im.getpixel((px, round(py))), "aafaff", v))
        star(x - a * 4, y + a * 1.6, 1 if a < 13 else 0, "adf6ff")
    for k, (x, y, w, h) in enumerate(
        [
            (217, 84, 85, 10),
            (322, 80, 53, 6),
            (376, 60, 54, 8),
            (390, 74, 109, 14),
            (-32, 90, 73, 11),
            (25, 103, 127, 9),
            (199, 97, 119, 11),
        ]
    ):
        cloud(
            x + round(4 * sin(tau * t + k)),
            y,
            w,
            h,
            k,
            "5649af" if k < 4 else "8561cb",
            "9889ff" if k < 4 else "ed97f7",
        )
    im.paste(city, (0, 0), mask)
    for k, (x, y) in enumerate(lamps):
        if sin(tau * (t * 5 + k * 0.1)) > 0.4:
            rect(x - 1, y, 3, 1, "ff639f")
            at(x, y, "ffc2ef")
    # Prompt types and erases without moving the headline.
    word = ["EMBEDDED SYSTEMS", "EDGE AI", "MACHINE LEARNING"][fr // 60]
    a = fr % 60
    n = round(len(word) * min(ease(min(a / 17, 1)), 1 - ease(max(0, (a - 49) / 11))))
    for o, c in [(1, "382172"), (0, "f4f5ff")]:
        label(">", 31, 75 + o, "68faff" if not o else c, 2)
        xx = label(word[:n], 47, 75 + o, c, 2)
    if fr % 12 < 7:
        rect(xx + 2, 75, 7, 14, "87faff")
    metro(round((fr + 15) % 90 * 10) - 340, 128)
    bridge()
    foreground(fr)
    return im


def main():
    global bg, city, lamps, mask
    bg = sky()
    city, lamps = skyline()
    mask = city.convert("L").point(lambda a: 255 if a else 0)

    def frame(number):
        return render(number).resize((W * 2, H * 2), Image.Resampling.NEAREST)

    # Use the same palette in every frame. A consistent sky lets the GIF
    # encoder save only the pixels that change as the train goes by.
    samples = (25, 38, 81, 119, 143, 178)
    template = Image.new("RGB", (W * 2, H * 2 * len(samples)))
    for j, k in enumerate(samples):
        template.paste(frame(k), (0, H * 2 * j))
    palette = template.quantize(
        256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    )

    # Start on a frame with the full subtitle, train and cat all in view.
    frames = [
        frame((i + 25) % N_FRAMES).quantize(palette=palette, dither=Image.Dither.NONE)
        for i in range(N_FRAMES)
    ]
    assets = Path(__file__).resolve().parent / "assets"
    assets.mkdir(exist_ok=True)
    frames[0].convert("RGB").save(assets / "night-shift.png")
    # GIF stores time in hundredths of a second. Three frames in 200 ms
    # gives exactly 15 fps on average.
    frames[0].save(
        assets / "night-shift.gif",
        save_all=True,
        append_images=frames[1:],
        duration=[70, 70, 60] * (N_FRAMES // 3),
        loop=0,
        disposal=1,
        optimize=True,
        palette=palette.getpalette(),
    )


if __name__ == "__main__":
    main()
