"""Tiny loops for the project gallery. Coordinates are on a 192 x 60 tile."""

import random
from math import cos, pi, sin, tau
from pathlib import Path

import skyline as g
from PIL import Image
from skyline import at as dot
from skyline import disk as o
from skyline import label, mix, star
from skyline import line as l
from skyline import poly as p
from skyline import rect as r

out = Path(__file__).resolve().parent / "assets"
ink = "0a0b2c"
white = "f8f7ff"
ice = "90f8ff"
purple = "ab89ff"


def grad(y0, y1, a, b):
    for y in range(y0, y1):
        r(0, y, 192, 1, mix(a, b, (y - y0) / max(y1 - y0 - 1, 1)))


def base(a, b, h=60):
    g.new(192, 60, ink)
    grad(0, h, a, b)


def stars(t, n=43):
    rng = random.Random(451)
    for i in range(n):
        x, y = rng.randrange(192), rng.randrange(30)
        star(
            x,
            y,
            round(1 + sin(t * tau * 2 + i * 0.6)) if i % 12 == 0 else 0,
            rng.choice(["a7d2fe", "a084ea", "7962c1"]),
        )


def oval(x, y, w, h, c):
    g.d.ellipse((round(x - w), round(y - h), round(x + w), round(y + h)), g.color(c))


def panel(x, y, w, h, c, rad=2):
    g.d.rounded_rectangle((x, y, x + w - 1, y + h - 1), radius=rad, fill=g.color(c))


def boxes(x, y, rows):
    for a, b, w, h, c in rows:
        r(x + a, y + b, w, h, c)


def dusk(t):
    base("23134f", "c4499d", 26)
    grad(26, 46, "c4499d", "ffbc7e")
    stars(t)
    for rr, c in [(16, "e5719c"), (14, "ffa382"), (13, "ffe1b0")]:
        o(142, 25, rr, c)
    for i in range(3):
        r(124, 28 + i * 3, 36, 1, "fa85a5")
    rng = random.Random(3)
    for j in range(30):
        x = rng.randrange(192)
        y = rng.randrange(12, 34)
        r(x, y, rng.randrange(3, 19), 1, mix(g.im.getpixel((x, y)), "ff95b2", 0.35))


def care(t):
    dusk(t)
    rng = random.Random(22)
    for h in range(2):
        for n in range(17):
            offset = round(t * (12 if not h else 24))
            x = 12 * n - offset % 12 - 2
            y = rng.randint(27, 40) + 4 * h
            c = ["773975", "331d55"][h]
            r(x, y, 12, 47 - y, c)
            r(x + 3, y - 4, 5, 7, c)
            for j in range(4):
                r(x + 2 + j * 3, y + 2, 1, 2, ["c86796", "ef8a99"][h])
    r(0, 45, 192, 15, "2c1848")
    r(0, 45, 192, 2, "ef6a96")
    r(0, 52, 192, 1, "643065")
    for n in range(8):
        x = n * 32 - round(192 * t) % 32
        r(x, 56, 13, 1, "fd9b8b")
        r(x - 9, 50, 5, 1, "e75b8a")
    for i in range(2):
        x = (i * 96 + 43 - round(192 * t)) % 192
        y = 13
        r(x, 16, 2, 31, "211439")
        r(x, y + 3, 12, 2, "241939")
        r(x + 7, y + 4, 8, 2, "311a4a")
        r(x + 8, y + 6, 6, 1, "ffdb99")
        r(x + 9, y + 7, 4, 1, "ffac8e")
        for a in range(0, 95):
            if x + a < 192:
                dot(x + a, 17 + 6 * sin(pi * a / 96), "391f54")
        if x > 96:
            for a in range(96 - x % 96, 96):
                dot(x - 96 + a, 17 + 6 * sin(pi * a / 96), "391f54")
    # The courier rocks gently while the painted road scrolls.
    x = 94 + round(6 * sin(t * tau))
    y = 44
    oval(x, 52, 27, 2, "1c1236")
    for j in [-14, 12]:
        for rr, c in [(7, ink), (5, "535581"), (4, "222142"), (2, "b6c3ee")]:
            o(x + j, y + 2, rr, c)
        for a in [0, 2.1, 4.2]:
            b = tau * t * 4 + a
            l(
                x + j + 3 * cos(b),
                y + 2 + 3 * sin(b),
                x + j + 4 * cos(b),
                y + 2 + 4 * sin(b),
                "a282de",
            )
    p(
        [
            (x - 23, 44),
            (x - 18, 34),
            (x - 8, 34),
            (x, 42),
            (x + 6, 41),
            (x + 10, 28),
            (x + 16, 31),
            (x + 16, 37),
            (x + 7, 45),
            (x - 4, 45),
            (x - 7, 41),
            (x - 22, 44),
        ],
        ink,
    )
    p(
        [
            (x - 21, 42),
            (x - 17, 35),
            (x - 9, 35),
            (x - 2, 42),
            (x + 5, 42),
            (x + 11, 29),
            (x + 14, 31),
            (x + 13, 37),
            (x + 6, 43),
            (x - 4, 43),
            (x - 7, 40),
        ],
        "f74f7b",
    )
    boxes(
        x,
        0,
        [
            (-22, 38, 4, 2, "ffe1ae"),
            (-18, 36, 9, 1, "ffa381"),
            (-18, 32, 18, 3, ink),
            (12, 30, 4, 4, ink),
            (13, 30, 3, 3, "fff5c7"),
            (17, 32, 14, 1, "ffb380"),
        ],
    )
    a = round(0.56 * sin(t * tau * 4))
    panel(x - 25, 17 + a, 16, 16, ink)
    boxes(
        x,
        17 + a,
        [
            (-24, 1, 14, 13, "ff805a"),
            (-24, 2, 11, 10, "fb4158"),
            (-24, 3, 14, 2, "ffb363"),
            (-20, 7, 5, 1, "fff6cf"),
            (-19, 8, 3, 2, "fff6cf"),
        ],
    )
    y = 17 + a
    p(
        [
            (x - 6, y),
            (x + 1, y + 1),
            (x + 3, 28),
            (x + 8, 29),
            (x + 7, 37),
            (x + 2, 37),
            (x + 1, 34),
            (x - 11, 33),
            (x - 10, 25),
        ],
        ink,
    )
    p([(x - 5, y + 3), (x - 1, y + 3), (x + 2, 30), (x - 9, 29)], "5a4fcc")
    l(x - 4, y + 6, x + 3, 28, "ae89fe", 3)
    l(x + 2, 28, x + 9, 27, "9184ed", 2)
    l(x - 6, y + 4, x - 15, y + 2 * sin(t * tau * 4), "80edfd", 2)
    o(x, y - 2, 8, ink)
    o(x, y - 3, 7, "fa4b60")
    r(x - 2, y - 9, 5, 1, "ffab75")
    r(x - 7, y - 5, 4, 2, "ffd39b")
    panel(x, y - 5, 9, 6, ink)
    r(x + 2, y - 4, 6, 2, "64d7fd")
    r(x + 5, y - 4, 2, 1, white)
    r(x - 7, y + 3, 9, 2, ink)
    r(x - 7, y + 3, 6, 1, "ff8c7c")
    for i in range(5):
        r(
            x - 30 - int((t * 100 + i * 17) % 50),
            31 + i * 4,
            4 + i * 2,
            1,
            ["ff8d95", "cb5d96", "fe97a1"][i % 3],
        )


def tone(t):
    base("111238", "4d2379")
    stars(t)
    for x in range(0, 192, 3):
        a = 4 + abs(sin(x * 0.085 + tau * t) + sin(x * 0.19 - t * tau)) ** 2 * 3
        a *= 1.12 + 0.4 * sin(x * 0.15 + tau * t)
        c = mix("36f2fc", "fe72dc", x / 192)
        r(
            x,
            30 - int(a),
            1,
            2 * int(a) + 1,
            mix("412661", c, 0.48 if 36 < x < 161 else 0.8),
        )
        r(x, 30 - int(a * 0.54), 1, 2 * int(a * 0.54) + 1, c)
    for j in range(2):
        x = 41 + j * 66
        y = 11 + j * 12 + round(2 * sin(t * tau + j * pi))
        flip = 1 if j else -1
        c = ["5ee5ff", "ff93de"][j]
        shade = ["2876d2", "aa42ae"][j]
        u = x + 10 if not j else x + 35
        for dy, col in [(3, ink), (1, shade), (-1, c)]:
            panel(x, y + dy, 44, 21, col, 5)
            p(
                [
                    (u, y + dy + 18),
                    (u + 7 * flip, y + dy + 25),
                    (u + 5 * flip, y + dy + 16),
                ],
                col,
            )
        r(x + 5, y, 25, 1, white)
        r(x + 2, y + 3, 1, 5, white)
        if not j:
            for a in range(3):
                v = y + 10 - round(3 * max(0, sin(2 * t * tau - a * 0.9)))
                o(x + 13 + 9 * a, v, 2, "2a2c66")
        else:
            for a in range(9):
                h = round(1 + 4 * abs(sin(a * 0.78 - t * tau * 2)))
                r(x + 9 + a * 3, y + 10 - h, 2, h * 2, "672270")
    for x, y in [(34, 15), (159, 27), (94, 44), (119, 9), (62, 47)]:
        star(x, y, round(1 + 1.3 * sin(t * tau + x)), white)


def router(x, y, a):
    p(
        [
            (x - 16, y),
            (x, y - 7),
            (x + 16, y),
            (x + 16, y + 7),
            (x, y + 14),
            (x - 16, y + 7),
        ],
        ink,
    )
    p([(x - 15, y), (x, y - 6), (x + 15, y), (x, y + 7)], "5edbce")
    p([(x - 14, y), (x, y - 5), (x + 12, y), (x, y + 5)], "3879a8")
    p([(x - 15, y + 2), (x, y + 8), (x, y + 12), (x - 15, y + 6)], "214579")
    p([(x + 1, y + 8), (x + 15, y + 2), (x + 15, y + 6), (x + 1, y + 12)], "182b60")
    for j in range(4):
        r(x + 3 + 3 * j, y + 8 - j, 2, 2, "78ffe3" if sin(a + j) > 0 else "277584")
        r(x - 13 + 3 * j, y + 4 + j, 2, 2, "0d1537")
    for j in [-1, 1]:
        l(x - 5, y + j * 2, x + 5, y - j * 2, "86fff7")


def praman(t):
    base("060e29", "153d5b")
    for i in range(-150, 244, 24):
        l(i, 60, i + 132, 0, "195070")
        l(i, 0, i + 132, 60, "195070")
    for i in range(7):
        for j in range(4):
            dot(i * 36 + 18 * j, 8 + 12 * j, "27819a")
    a = t * tau
    for j in range(2):
        for k in range(2):
            x = 25 if not j else 59
            y = 13 + j * 24
            if k:
                x = 191 - x
            l(x, y + 4, 96, 34, "1e8798", 2)
            u = (t * 2 + j * 0.5) % 1
            star(round(x * (1 - u) + 96 * u), round((y + 4) * (1 - u) + 34 * u), 2, ice)
            router(x, y, a * 4 + j * 2)
    oval(96, 50, 19, 4, "0c1738")
    oval(96, 49, 16, 2, "22a998")
    oval(96, 49, 12, 1, "115271")
    y = 23 + round(2 * sin(a))
    pts = [
        (-16, -10),
        (0, -17),
        (16, -10),
        (16, 2),
        (12, 11),
        (0, 20),
        (-12, 11),
        (-16, 2),
    ]
    for scale, col in [
        (1.1, "0c1336"),
        (1, "75ffe3"),
        (0.87, "13868c"),
        (0.79, "103965"),
    ]:
        p([(96 + u * scale, y + v * scale) for u, v in pts], col)
    p([(96, y - 12), (107, y - 7), (107, y + 4), (96, y + 14)], "162657")
    l(88, y, 94, y + 6, "63ffcb", 3)
    l(93, y + 6, 104, y - 5, "63ffcb", 3)
    star(107, y - 9, round(2 + sin(2 * a)), white)
    for x in [46, 145, 14, 178]:
        star(x, 29 + (x % 3) * 9, round(1 + sin(a + x)), ice)


def rad(t):
    base("192047", "409ed3")
    for j in range(10):
        x = j * 22
        r(x, 1, 1, 43, "273772")
        r(x + 1, 1, 1, 43, "5083be")
        r(x, 7, 20, 2, "6899cd")
    grad(0, 5, "171433", "293e79")
    grad(44, 60, "315188", "162847")
    for j in range(13):
        l(96 + (j - 6) * 24, 60, 96 + (j - 6) * 17, 44, "536baa")
    for y in [45, 50, 57]:
        r(0, y, 192, 1, "223662")
    r(0, 39, 192, 5, "232356")
    r(0, 40, 192, 1, "31619e")
    for x in [18, 124]:
        r(x, 2, 38, 1, "fcfcff")
        r(x + 1, 3, 36, 1, "9cdfff")
    # softly-lit room, observation window and monitor
    panel(11, 12, 42, 23, "11204c")
    r(13, 14, 38, 19, "284a8a")
    for j in range(3):
        x = 14 + 12 * j
        r(x, 15, 11, 17, "588dbe")
        oval(x + 5, 21, 4, 6, "2d4784")
        oval(x + 5, 23, 3, 4, "a9d7fc")
        r(x + 5, 20, 1, 9, "5d84c0")
    r(10, 35, 42, 9, "456494")
    r(8, 34, 46, 2, "acdfff")
    for j in [12, 25, 38]:
        r(j, 37, 11, 6, "32457d")
        r(j + 3, 38, 6, 1, "83bfed")
    boxes(
        140,
        17,
        [
            (11, 18, 4, 15, "17305a"),
            (-2, 20, 31, 3, "9fbbf6"),
            (2, 23, 4, 11, "375691"),
            (19, 23, 4, 11, "34558d"),
            (0, 33, 29, 2, ink),
        ],
    )
    panel(136, 13, 39, 23, ink)
    r(138, 15, 35, 18, "112451")
    prev = 0
    for i in range(34):
        q = (i - int(t * 40)) % 20
        v = {5: -2, 6: -2, 9: 2, 10: -6, 11: 5, 12: 1, 14: -1, 15: -1}.get(q, 0)
        if i:
            l(138 + i, 24 + prev, 139 + i, 24 + v, "60fbdb")
        prev = v
    # MRI gantry and moving table
    oval(89, 50, 36, 5, "19234d")
    panel(67, 7, 48, 43, "202c65", 14)
    panel(64, 6, 50, 42, "98bbef", 15)
    panel(62, 7, 48, 41, "eaf4ff", 16)
    r(68, 44, 39, 4, "a4c6f3")
    for rr, c in [
        (17, "779ed3"),
        (16, "91edff"),
        (15, "edfeff"),
        (14, "4d77bd"),
        (12, "364782"),
        (10, "101433"),
    ]:
        o(86, 26, rr, c)
    for k in range(6):
        a = (t + k * 0.023) * tau
        o(round(86 + 16 * cos(a)), round(26 + 16 * sin(a)), 1, "64f7fe")
    for x in [64, 103]:
        r(x, 24, 5, 6, "2d518c")
        r(x + 1, 25, 3, 2, ice)
    r(83, 38, 8, 14, "273779")
    r(80, 51, 14, 2, "9ad6fa")
    y = 43 + round(5 * sin(t * tau))
    p([(80, 32), (92, 32), (99, y), (73, y)], "c8fcff")
    r(73, y, 27, 4, "46588a")
    r(73, y, 27, 2, "8bbcf7")
    r(79, y - 3, 15, 2, white)


def bridge(t):
    base("3f428d", "ed8cba", 23)
    grad(23, 44, "ed8cba", "ffcf9e")
    grad(43, 60, "bd6ca4", "49347b")
    stars(t, 11)
    o(97, 23, 15, "ff9a9b")
    o(97, 23, 13, "ffdfa0")
    o(97, 23, 11, "fff2bb")
    for i in range(5):
        r(88 + i % 2 * 8, 24 + 3 * i, 23, 1, "ffceaa")
    rng = random.Random(29)
    for j in range(20):
        x = rng.randint(0, 192)
        y = rng.randint(5, 30)
        r(
            x + 3 * sin(t * tau),
            y,
            rng.randint(4, 17),
            1,
            "f6a1b6" if y > 18 else "b280bc",
        )
    for j in range(2):
        for i in range(-10, 200, 13):
            h = rng.randint(7, 14) if abs(96 - i) > 44 else rng.randint(2, 7)
            c = ["a05093", "673c80"][j]
            r(i, 42 - h, 13, h, c)
            p([(i, 42 - h), (i + 7, 37 - h), (i + 13, 42 - h)], c)
            for k in range(3):
                r(i + 1 + k * 4, 44 - h, 2, 2, "f2a4af")
    for i in range(65):
        x = rng.randint(0, 192)
        y = rng.randint(44, 59)
        r(
            x + 3 * sin(i + t * tau),
            y,
            rng.randint(2, 10),
            1,
            "f8aab0" if abs(x - 96) < 32 else "bd76bb",
        )
    for i in range(9):
        r(82 + int(8 * sin(i * 5 + t * tau)), 43 + i * 2, 28 - i * 2, 1, "ffd3a9")
    for s in [55, 136]:
        r(s - 4, 14, 7, 31, "2d214f")
        r(s - 1, 14, 2, 31, "7f4680")
        r(s - 2, 11, 3, 5, "31214f")
        r(s - 5, 18, 9, 2, "e395ae")
        r(s - 6, 44, 11, 2, "331c51")
        star(s - 1, 11, round(1.5 + sin(2 * t * tau)), white)
    for x in range(192):
        y = (
            15 + 13 * (1 - ((x - 95.5) / 40.5) ** 2)
            if 55 <= x <= 136
            else 15 + abs(x - (55 if x < 55 else 136)) * 0.37
        )
        if x % 5 == 0:
            l(x, y, x, 34, "514172")
        r(x, y, 1, 2, "342154")
    r(0, 35, 192, 4, ink)
    r(0, 35, 192, 1, "ffd785")
    r(0, 37, 192, 1, "784376")
    for j in range(3):
        x = (round(192 * t) - j * 16) % 192
        r(x - 10, 30, 14, 5, "472764")
        r(x - 9, 30, 12, 1, "fff7cb")
        for k in range(4):
            r(x - 9 + k * 3, 31, 2, 2, "ffb672")
    for i in range(14):
        x = rng.randint(0, 22)
        y = rng.randint(31, 46)
        for a in [x, 191 - x]:
            o(a, y, 7, "271948")
            o(a, y, 4, "391a56")
            r(a, y, 3, 16, ink)
    for j in range(3):
        x = 68 + j * 9 + round(5 * sin(t * tau))
        y = 7 + j % 2 * 4
        l(x - 2, y - 1, x, y, "4b386f")
        l(x, y, x + 2, y - 1, "4b386f")


def sales(t):
    base("201243", "5f397c")
    stars(t, 40)
    rng = random.Random(6)
    for i in range(-2, 200, 10):
        y = rng.randrange(15, 44)
        r(i, y, 10, 54 - y, "291847")
        for j in range(0, 10, 3):
            for k in range(y + 2, 49, 5):
                r(i + j, k, 2, 2, rng.choice(["47295e", "a8497c", "7f3e85"]))
    r(0, 50, 192, 10, "282045")
    r(0, 52, 192, 1, "925694")
    for i in range(35):
        x = rng.randrange(192)
        y = rng.randrange(53, 60)
        r(
            x + sin(tau * t + i),
            y,
            rng.randrange(2, 13),
            1,
            rng.choice(["633770", "3f2b64", "9d507e"]),
        )
    r(35, 12, 121, 39, ink)
    r(36, 14, 119, 35, "b45574")
    r(39, 16, 113, 32, "562452")
    for x in [42, 111]:
        r(x, 23, 39, 24, "ffb28b")
        r(x + 1, 24, 37, 20, "331b49")
        r(x + 2, 25, 35, 18, "4d2754")
        r(x + 1, 44, 37, 2, "ff7e75")
    for i in range(5):
        h = round(4 + i * 1.8 + 2 * sin(tau * t + i))
        r(
            46 + 7 * i,
            42 - h,
            4,
            h,
            ["ff739e", "ffa98c", "ffe398", "97e5dc", "70e9f3"][i],
        )
    for i in range(3):
        y = 28 + i * 6
        r(113, y + 3, 35, 1, "eac095")
        for j in range(8):
            r(
                114 + j * 4,
                y,
                3,
                3,
                rng.choice(["ffd483", "ff8165", "ff85aa", "7cc3ee"]),
            )
            r(114 + j * 4, y - 1, 2, 1, "ffedc1")
    r(84, 23, 23, 26, ink)
    for x in [86, 96]:
        r(x, 24, 9, 22, "ffcc93")
        r(x, 32, 9, 12, "713665")
        r(x + 4, 33, 1, 6, "ffca94")
    for i in range(15):
        c = "ff5d77" if i % 2 == 0 else "fff2b7"
        x = 35 + i * 8
        p([(x, 13), (x + 7, 13), (x + 8, 18), (x - 1, 18)], c)
        r(x, 18, 8, 3, c)
        r(x + 1, 21, 6, 1, c)
    panel(72, 1, 47, 13, ink)
    panel(74, 2, 43, 11, "7f3566")
    label("MARKET", 78, 4, "fff4b0" if sin(tau * t) > -0.98 else "d675a0")
    for x in [26, 164]:
        r(x, 28, 2, 22, ink)
        o(x + 1, 27, 5, "ba4e71")
        o(x + 1, 27, 3, "fff7bf")
        r(x - 3, 23, 9, 2, ink)
    for j in range(3):
        x = (round(t * 192) + j * 62) % 192
        star(x, 54 + j * 2, 1, "fc90aa")


scenes = [care, tone, praman, rad, bridge, sales]


def render(scene):
    fs = []
    n = 48
    for i in range(n):
        scene(i / n)
        fs.append(g.im.resize((576, 180), 0))
    template = Image.new("RGB", (576, 6 * 180))
    for i in range(6):
        template.paste(fs[i * 8], (0, i * 180))
    pal = template.quantize(192, dither=0)
    frames = [f.quantize(palette=pal, dither=0) for f in fs]
    path = out / scene.__name__
    frames[0].convert("RGB").save(path.with_suffix(".png"))
    gif = path.with_suffix(".gif")
    frames[0].save(
        gif,
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0,
        disposal=1,
        optimize=True,
        palette=pal.getpalette(),
    )
    print(gif.name, gif.stat().st_size)


if __name__ == "__main__":
    for scene in scenes:
        render(scene)
