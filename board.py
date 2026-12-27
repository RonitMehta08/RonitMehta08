"""Draw a floating single-board computer and animate its indicator lights."""

from math import sin, tau
from pathlib import Path

import skyline as g
from PIL import Image
from skyline import disk, line, poly, rect, star

OUT = Path(__file__).resolve().parent / "assets"
TRANSPARENT = "ff00ff"
EDGE = "171441"


def board(t):
    g.new(82, 64, TRANSPARENT)
    h = 14 + round(1.6 * sin(t * tau))

    def xy(x, y, z):
        return 31 + x - y, h + (x + y) * 0.5 - z

    def path(route, z, c):
        a = xy(*route[0], z)
        for b in route[1:]:
            b = xy(*b, z)
            line(*a, *b, c)
            a = b

    def box(x, y, z, dx, dy, dz, top, left, right, edge=EDGE):
        a, b, c, d = q = [(x, y), (x + dx, y), (x + dx, y + dy), (x, y + dy)]
        for i in range(dz + 1):
            path([b, c, d], z + i, edge)
        for i in range(1, dz):
            path([b, c], z + i, right)
            path([c, d], z + i, left)
        v = [xy(*j, z + dz) for j in q]
        poly(v, top)
        path(q + [a], z + dz, edge)

    box(0, 0, 0, 44, 28, 3, "206a79", "174061", "102c56")
    path([(0, 28), (0, 0), (44, 0)], 3, "89fff3")
    path([(1, 28), (44, 28), (44, 1)], 3, "4ecbd8")
    for x, y in ((3, 3), (41, 3), (3, 25), (41, 25)):
        a, b = xy(x, y, 3)
        disk(round(a), round(b), 2, "ffcd7e")
        disk(round(a), round(b), 1, EDGE)
    for j in range(4):
        path(
            [(9, 13 + 2 * j), (15, 13 + 2 * j), (19, 9 + 2 * j), (35, 9 + 2 * j)],
            3,
            "35b2b9",
        )
        path([(24 + 2 * j, 17), (24 + 2 * j, 20), (29 + 2 * j, 25)], 3, "369797")
        path([(6 + 3 * j, 6), (6 + 3 * j, 11)], 3, "72d0b8")
    # GPIO header
    box(5, 1, 3, 32, 4, 3, "36365a", "0a1238", "181248")
    for x in range(6, 37, 2):
        for y in (2, 4):
            a, b = xy(x, y, 6)
            line(a, b, a, b - 3, "feac52")
            rect(a, b - 3, 1, 1, "fff4b7")
    for x, y, dx, dy in ((5, 9, 5, 7), (27, 8, 5, 9), (8, 19, 4, 4)):
        box(x, y, 3, dx, dy, 3, "423c83", "34275b", "181248")
        path([(x + 1, y + 1), (x + dx - 1, y + 1)], 6, "928ad6")
    for x in [5, 8, 11]:
        box(x, 7, 3, 1, 2, 1, "dfecff", "36577f", "81b9c4", "a8d8d5")
    # Processor and a tiny cat on the die
    for i in range(12, 25, 2):
        path([(i, 6), (i, 23)], 3, "fff5c4")
        path([(10, i - 4), (27, i - 4)], 3, "ffd782")
    box(11, 7, 3, 15, 15, 4, "201951", "302361", "29235c")
    path([(11, 22), (11, 7), (26, 7)], 7, "a899ff")
    path([(11, 22), (26, 22), (26, 7)], 7, "7e5cfe")
    a, b = xy(19, 15, 7)
    poly(
        [
            (a - 5, b - 4),
            (a - 2, b - 2),
            (a + 1, b - 2),
            (a + 4, b - 4),
            (a + 4, b + 1),
            (a + 2, b + 3),
            (a - 3, b + 3),
            (a - 5, b + 1),
        ],
        "99f6ff",
    )
    for i in (-3, 2):
        rect(a + i, b, 1, 1 if 0.48 < t < 0.54 else 2, EDGE)
    # Ethernet, USB and power sockets
    for y, dy, dz in ((4, 8, 10), (14, 8, 8)):
        box(35, y, 3, 11, dy, dz, "cbc3ff", "766bc2", "877bd6")
        path([(35, y + dy), (35, y), (46, y)], 3 + dz, "fafaff")
        for k in range(5, 2 + dz):
            path([(46, y + 1), (46, y + dy - 1)], k, EDGE)
        for k in (6, 7) if dz == 10 else (5, 8):
            path([(46, y + 2), (46, y + dy - 2)], k, "21eda7" if dz == 10 else "5facef")
    for x in (8, 20, 28):
        box(x, 24, 3, 7, 5, 4, "d5ddff", "8478c6", "8381bd")
        path([(x + 1, 29), (x + 6, 29)], 5, "120840")
        path([(x, 29), (x, 24), (x + 6, 24)], 7, "ecf8ff")
    for i in range(3):
        a, b = xy(35 + 2 * i, 25, 4)
        c = ["30ffd1", "ffd561", "ff6d96"][i]
        disk(round(a), round(b), 1, c if (3 * t + i * 0.25) % 1 < 0.66 else "29496d")
    for x, y, ph, c in [
        (9, 21, 0.25, "ac8cff"),
        (55, 9, 0.04, "fa83cb"),
        (67, 46, 0.72, "4ccce9"),
        (19, 11, 0.16, "74dae3"),
    ]:
        star(x, y, round(1.3 + 1.4 * sin(tau * (ph + t))), c)
    return g.im.resize((246, 192), Image.Resampling.NEAREST)


def main():
    fs = [board(i / 40) for i in range(40)]
    colors = sorted(
        set().union(*({color for count, color in f.getcolors()} for f in fs))
        - {g.color(TRANSPARENT)}
    )
    palette = Image.new("P", (1, 1))
    palette.putpalette(bytes(v for c in [g.color(TRANSPARENT), *colors] for v in c))
    frames = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in fs]
    frames[0].save(OUT / "board.png", transparency=0)
    frames[0].save(
        OUT / "board.gif",
        save_all=True,
        append_images=frames[1:],
        transparency=0,
        background=0,
        disposal=2,
        optimize=False,
        loop=0,
        duration=100,
    )


if __name__ == "__main__":
    main()
