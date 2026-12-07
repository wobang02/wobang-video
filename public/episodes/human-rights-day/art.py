"""Episode art: 인권의 날은 왜 12월 10일일까?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/human-rights-day/art.py
Text labels (12월, 인권, 의장, 세계인권선언 ...) are engine text objects, not baked in.
No real flags, portraits or UN emblem: people are simple silhouettes, markers are plain colour squares."""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


def stars(img, n, y1, seed):
    rnd, px = random.Random(seed), img.load()
    for _ in range(n):
        px[rnd.randrange(W), rnd.randrange(y1)] = rgba(rnd.choice(["W", "w", "Y", "c"]))


# ------------------------------------------------------------ backgrounds
def room():
    """Classroom wall + wooden floor. Floor line at y=272 (hero stands ~y 240 at scale 3)."""
    img = vgradient(canvas(), "Y", "S", 0, 230, bands=5)
    rect(img, [0, 230, W, 271], "H")          # wainscot
    for x in range(0, W, 18):
        rect(img, [x, 232, x, 269], "h")
    rect(img, [0, 229, W, 230], "K")
    rect(img, [0, 272, W, H], "h")            # floor boards
    for y in range(276, H, 10):
        rect(img, [0, y, W, y], "K")
        off = (y // 10) % 2 * 20
        for x in range(off, W, 40):
            rect(img, [x, y, x, y + 9], "K")
    rect(img, [0, 272, W, 273], "K")
    return img


def window(img, x, y, w=60, h=70):
    rect(img, [x - 2, y - 2, x + w + 2, y + h + 2], "H", "K")
    vgradient_box(img, x, y, w, h, "b", "c", 4)
    rect(img, [x + w // 2 - 1, y, x + w // 2, y + h], "H")
    rect(img, [x, y + h // 2 - 1, x + w, y + h // 2], "H")
    rect(img, [x - 4, y + h + 2, x + w + 4, y + h + 5], "w", "K")  # sill


def vgradient_box(img, x, y, w, h, top, bottom, bands):
    sub = vgradient(canvas(w, h), top, bottom, bands=bands)
    img.alpha_composite(sub, (x, y))


def bg_classroom():
    img = room()
    window(img, 24, 70)
    window(img, 186, 70)
    # small pinned notes on the wall, no text
    for x, y, c in ((112, 84, "W"), (138, 96, "Y"), (118, 120, "c")):
        rect(img, [x, y, x + 16, y + 18], c, "K")
        rect(img, [x + 7, y + 1, x + 9, y + 2], "R")
    return img


def bg_chalkboard():
    img = room()
    rect(img, [26, 58, 244, 196], "H", "K")      # frame
    rect(img, [31, 63, 239, 191], "e", "K")      # board
    rect(img, [32, 64, 238, 72], "G")            # top highlight band
    px = img.load()
    rnd = random.Random(3)
    for _ in range(60):                          # faint chalk dust
        px[rnd.randrange(34, 236), rnd.randrange(76, 188)] = rgba("w", 90)
    rect(img, [24, 197, 246, 201], "H", "K")     # chalk tray
    rect(img, [60, 195, 68, 196], "W")
    rect(img, [200, 195, 205, 196], "Y")
    return img


def bg_world():
    img = vgradient(canvas(), "K", "N", 0, H, bands=6)
    stars(img, 110, H, 11)
    return img


def skyline(img, base, rnd, color, broken):
    d = ImageDraw.Draw(img)
    x = -4
    while x < W:
        bw, bh = rnd.randrange(18, 34), rnd.randrange(40, 120)
        top = base - bh
        d.rectangle([x, top, x + bw, base], fill=rgba(color))
        if broken:  # jagged collapsed roof: stepped notches
            for sx in range(x, x + bw, 4):
                cut = rnd.choice((0, 0, 4, 8, 12, 20))
                d.rectangle([sx, top, sx + 3, top + cut], fill=(0, 0, 0, 0))
        for wy in range(top + 24, base - 8, 12):     # window holes
            for wx in range(x + 4, x + bw - 4, 8):
                if rnd.random() < 0.6:
                    d.rectangle([wx, wy, wx + 2, wy + 4], fill=rgba("K" if broken else "Y"))
        x += bw + rnd.randrange(0, 6)


def smoke_column(img, cx, y_bottom, rnd):
    for i, y in enumerate(range(y_bottom, 50, -14)):
        r = 6 + i * 2
        disc(img, cx + int(6 * math.sin(i)), y, r, "w" if i % 2 else "g")


def bg_war():
    """Symbolic WWII aftermath: dark sky, smoke, ruined buildings. No people, no weapons."""
    img = vgradient(canvas(), "K", "g", 0, 272, bands=6)
    rnd = random.Random(19)
    layer = canvas()
    for cx in (60, 170, 235):
        smoke_column(layer, cx, 220, rnd)
    for y in range(H):  # smoke is semi-transparent so the sky bands show through
        for x in range(W):
            p = layer.getpixel((x, y))
            if p[3]:
                layer.putpixel((x, y), p[:3] + (110,))
    img.alpha_composite(layer)
    far = canvas()
    skyline(far, 272, rnd, "d", True)
    img.alpha_composite(far)
    near = canvas()
    skyline(near, 272, random.Random(5), "K", True)
    img.alpha_composite(near, (13, 0))
    rect(img, [0, 272, W, H], "d")
    d = ImageDraw.Draw(img)
    for _ in range(40):  # rubble blocks
        x, y = rnd.randrange(W), rnd.randrange(266, 300)
        s = rnd.randrange(3, 8)
        d.rectangle([x, y, x + s, y + s // 2 + 1], fill=rgba(rnd.choice("gwK")), outline=rgba("K"))
    return img


def bg_dawn():
    """Same horizon, morning after: intact low skyline, warm banded sky. Fades over bg_war."""
    img = vgradient(canvas(), "b", "Y", 0, 272, bands=7)
    disc(img, 210, 230, 26, "y")
    rnd = random.Random(23)
    far = canvas()
    skyline(far, 272, rnd, "w", False)
    img.alpha_composite(far)
    rect(img, [0, 272, W, H], "e")
    rect(img, [0, 272, W, 274], "G")
    return img


def bg_hall():
    """Generic assembly hall: tiered curved seat rows, blank stage panel (no emblem)."""
    img = vgradient(canvas(), "K", "N", 0, H, bands=5)
    rect(img, [85, 60, 185, 130], "B", "K")       # blank backdrop panel
    rect(img, [89, 64, 181, 126], "N")
    rect(img, [89, 64, 181, 66], "y")
    rect(img, [89, 124, 181, 126], "y")
    rect(img, [110, 136, 160, 160], "H", "K")     # podium
    rect(img, [112, 138, 158, 141], "o")
    d = ImageDraw.Draw(img)
    for i, y in enumerate(range(176, 296, 16)):   # tiers: bands get lighter toward camera
        sag = 10 + i * 3
        col = ("d", "P", "g", "P", "d", "g", "P", "d")[i]
        for x in range(W):
            yy = y + int(sag * (1 - ((x - W / 2) / (W / 2)) ** 2))
            d.line([x, yy, x, yy + 13], fill=rgba(col))
            d.point((x, yy), fill=rgba("K"))
            if x % 9 < 6:  # seat backs
                d.line([x, yy + 2, x, yy + 6], fill=rgba("B" if i % 2 else "N"))
    rect(img, [0, 300, W, H], "K")
    return img


# ------------------------------------------------------------ sprites
def calendar():
    img = canvas(46, 54)
    rect(img, [0, 4, 45, 53], "W", "K")
    rect(img, [1, 5, 44, 16], "R")                # header band for engine text "12월"
    rect(img, [1, 15, 44, 16], "r")
    rect(img, [1, 48, 44, 52], "w")               # bottom shade band
    for x in (10, 35):                            # binder rings
        rect(img, [x, 0, x + 1, 7], "g", "K")
    big10 = [
        "..KK...KKKKK.",
        ".KKK..KK...KK",
        "KKKK..KK...KK",
        "..KK..KK...KK",
        "..KK..KK...KK",
        "..KK..KK...KK",
        "..KK..KK...KK",
        "..KK..KK...KK",
        "..KK..KK...KK",
        "KKKKKK.KKKKK.",
    ]
    img.alpha_composite(from_ascii(big10), (16, 27))
    for x in range(4, 42, 6):                      # tiny day dots row
        rect(img, [x, 20, x + 1, 21], "w")
    return img


def ring_red():
    img = canvas(26, 20)
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 25, 19], outline=rgba("R"), width=2)
    return img


def cal_glow():
    img = canvas(17, 14)
    ImageDraw.Draw(img).rectangle([0, 0, 16, 13], fill=rgba("y", 150))
    return img


def sticker():
    img = canvas(46, 16)
    rect(img, [1, 1, 45, 15], "o")                # drop shadow
    rect(img, [0, 0, 44, 14], "y", "K")
    rect(img, [1, 1, 43, 2], "Y")
    return img


def person(hair, shirt, pants, height, extra=None):
    """Simple townsfolk figure, 12 px wide; height 18 (child) .. 24 (adult)."""
    head = [
        "...KKKKKK...",
        "..KhhhhhhK..",
        "..KSSSSSSK..",
        "..KSKSSKSK..",
        "..KsSSSSsK..",
        "...KKSSKK...",
    ]
    body_n = height - 6 - 4
    body = ["..KTTTTTTK..", ".KTTTTTTTTK."] + [".KSKTTTTKSK."] * max(0, body_n - 3) + ["..KTTTTTTK.."]
    legs = ["..KPPKKPPK..", "..KPPKKPPK..", "..KhhKKhhK..", "..KKK..KKK.."]
    rows = head + body + legs
    pal = {"h": hair, "T": shirt, "P": pants}
    img = from_ascii(rows, pal)
    if extra == "cane":
        img2 = canvas(15, img.height)
        img2.alpha_composite(img, (0, 0))
        rect(img2, [13, 10, 13, img.height - 1], "H")
        rect(img2, [12, 10, 13, 10], "H")
        return img2
    return img


def heart():
    return from_ascii([
        ".KK...KK.",
        "KyyK.KyYK",
        "KyyyKyyYK",
        "KyyyyyyyK",
        ".KyyyyyK.",
        "..KyyyK..",
        "...KyK...",
        "....K....",
    ])


def globe():
    img = canvas(52, 52)
    disc(img, 26, 26, 23, "B", outline="K")
    for x, y, r in ((16, 16, 7), (32, 30, 8), (36, 14, 4), (14, 34, 4), (26, 42, 3)):
        disc(img, x, y, r, "G")
    for x, y, r in ((15, 15, 3), (31, 29, 3)):
        disc(img, x, y, r, "e")
    px = img.load()
    for y in range(52):  # banded shading: right-hand third darker
        for x in range(34, 52):
            p = px[x, y]
            if p[3] and p[:3] != rgba("K")[:3]:
                px[x, y] = rgba("N") if p[:3] == rgba("B")[:3] else rgba("e")
    disc(img, 17, 12, 2, "c")  # highlight
    return img


def marker(c):
    """Neutral colour flag-square (not a real flag)."""
    img = canvas(10, 16)
    rect(img, [0, 0, 9, 8], c, "K")
    rect(img, [1, 1, 8, 1], "W")
    rect(img, [0, 8, 1, 15], "g", None)
    rect(img, [0, 15, 1, 15], "K")
    return img


def scroll_open():
    img = canvas(62, 72)
    rect(img, [4, 5, 57, 66], "Y", "K")
    rect(img, [5, 6, 56, 10], "W")
    for y in range(26, 62, 5):                    # text lines (title is engine text)
        rect(img, [10, y, 51 - (y % 3) * 4, y], "o")
    for y0 in (0, 64):                            # wooden rolls
        rect(img, [0, y0, 61, y0 + 7], "H", "K")
        rect(img, [1, y0 + 1, 60, y0 + 2], "o")
        rect(img, [0, y0 + 2, 1, y0 + 5], "y")
        rect(img, [60, y0 + 2, 61, y0 + 5], "y")
    return img


def scroll_closed():
    img = canvas(62, 12)
    rect(img, [3, 1, 58, 10], "Y", "K")
    rect(img, [4, 2, 57, 3], "W")
    rect(img, [0, 2, 3, 9], "H", "K")
    rect(img, [58, 2, 61, 9], "H", "K")
    rect(img, [28, 1, 33, 10], "R", "K")          # ribbon
    return img


def smoke():
    img = canvas(28, 24)
    disc(img, 9, 14, 8, "g")
    disc(img, 18, 10, 8, "w")
    disc(img, 14, 16, 6, "w")
    px = img.load()
    for y in range(24):
        for x in range(28):
            if px[x, y][3]:
                px[x, y] = px[x, y][:3] + (150,)
    return img


def table():
    img = canvas(140, 34)
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 139, 22], fill=rgba("H"), outline=rgba("K"))
    d.ellipse([6, 2, 133, 16], fill=rgba("o"))
    d.ellipse([8, 3, 131, 14], fill=rgba("H"))
    rect(img, [20, 18, 119, 26], "h", "K")        # front skirt band
    rect(img, [30, 26, 34, 33], "h", "K")
    rect(img, [105, 26, 109, 33], "h", "K")
    return img


def paper():
    img = canvas(34, 14)
    rect(img, [0, 0, 33, 13], "W", "K")
    rect(img, [1, 11, 32, 12], "w")
    return img


DELEGATE = [
    "...KKKKKK...",
    "..KhhhhhhK..",
    "..KhSSSShK..",
    "..KSKSSKSK..",
    "..KsSSSSsK..",
    "...KKSSKK...",
    "..KTTWWTTK..",
    ".KTTTWWTTTK.",
    ".KTTTTTTTTK.",
    "KTTTTTTTTTTK",
    "KTTTTTTTTTTK",
    "KKKKKKKKKKKK",
]


def delegate(shirt, hair="h", skin="S"):
    return from_ascii(DELEGATE, {"T": shirt, "h": hair, "S": skin})


def chair_person():
    """Chairperson: symbolic silhouette holding a document. Not a portrait."""
    rows = [
        "....KKKKKK......",
        "...KwwwwwwK.....",
        "..KwwSSSSwwK....",
        "..KwSKSSKSwK....",
        "..KwsSSSSswK....",
        "...KKKSSKKK.....",
        "..KpppWWpppK....",
        ".KpppppppppKKKKK",
        ".KppppppppKWWWWK",
        "KppppppppKSWggWK",
        "KppppppppKSWWWWK",
        "KppppppppKKWggWK",
        "KppppppppppKWWWK",
        "KKKKKKKKKKKKKKKK",
    ]
    return from_ascii(rows)


def nameplate():
    img = canvas(26, 10)
    rect(img, [0, 0, 25, 8], "y", "K")
    rect(img, [1, 1, 24, 1], "Y")
    rect(img, [3, 9, 22, 9], "K")
    return img


def pen():
    return from_ascii(["KK", "BK", "BK", "BK", "BK", "WK", "KK", ".K"])


def gavel():
    return from_ascii([
        "KKKKKKKKKK..............",
        "KHHHHHHHHK..............",
        "KoooooooHKKKKKKKKKKKKKK.",
        "KHHHHHHHHKHHHHHHHHHHHHHK",
        "KHHHHHHHHKhhhhhhhhhhhhhK",
        "KhhhhhhhhKKKKKKKKKKKKKK.",
        "KhhhhhhhhK..............",
        "KKKKKKKKKK..............",
    ])


def gavel_block():
    return from_ascii([
        ".KKKKKKKKKKKKKK.",
        "KoooooooooooooHK",
        "KHHHHHHHHHHHHHHK",
        "KhhhhhhhhhhhhhhK",
        ".KKKKKKKKKKKKKK.",
    ])


LANG_GLYPHS = [  # invented symbol patterns standing in for many scripts
    ["K.K.KK", "......", "KK.K.K", "......", "K.KK.K"],
    ["KKK.KK", "......", "K.KKK.", "......", "KK.KKK"],
    [".K..K.", "KKK.KK", "......", "K..K.K", "KK.KKK"],
    ["K..K..", "K.KK.K", "......", "KK..KK", "..K..K"],
]


def lang_paper(i, color):
    img = canvas(12, 14)
    rect(img, [0, 0, 11, 13], "W", "K")
    rect(img, [1, 1, 10, 2], color)
    glyph = from_ascii(LANG_GLYPHS[i], {"K": "d"})
    img.alpha_composite(glyph, (3, 5))
    return img


if __name__ == "__main__":
    out = {
        "bg_classroom.png": bg_classroom(), "bg_chalkboard.png": bg_chalkboard(), "bg_world.png": bg_world(),
        "bg_war.png": bg_war(), "bg_dawn.png": bg_dawn(), "bg_hall.png": bg_hall(),
        "calendar.png": calendar(), "ring_red.png": ring_red(), "cal_glow.png": cal_glow(), "sticker.png": sticker(),
        "person_child.png": person("H", "G", "B", 18), "person_adult.png": person("h", "o", "P", 24),
        "person_grandma.png": person("w", "p", "P", 22, extra="cane"), "person_youth.png": person("K", "c", "N", 21),
        "heart.png": heart(), "globe.png": globe(),
        **{f"marker_{c}.png": marker(c) for c in "RGopyc"},
        "scroll_open.png": scroll_open(), "scroll_closed.png": scroll_closed(), "smoke.png": smoke(),
        "table.png": table(), "paper.png": paper(),
        "delegate_B.png": delegate("B"), "delegate_G.png": delegate("G", hair="K"),
        "delegate_o.png": delegate("o", hair="H", skin="s"), "delegate_e.png": delegate("e", hair="w"),
        "delegate_r.png": delegate("r", hair="K", skin="s"), "delegate_g.png": delegate("g", hair="H"),
        "chair_person.png": chair_person(), "nameplate.png": nameplate(), "pen.png": pen(),
        "gavel.png": gavel(), "gavel_block.png": gavel_block(),
        **{f"lang_{i}.png": lang_paper(i, c) for i, c in enumerate("RBGo")},
    }
    for name, img in out.items():
        assert name.startswith("bg_") <= (img.size == (W, H)), name  # backgrounds must be full canvas
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(out))
