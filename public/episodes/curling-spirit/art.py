"""Episode art: 컬링 규칙서 첫 장엔 뭐가 있을까? (컬링 정신)  ->  assets/*.png (1x, brand palette).
No text inside images: every label/title is drawn by the engine.
Run: python public/episodes/curling-spirit/art.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw, ImageOps  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


# ------------------------------------------------------------------ scenery
def bands(img, keys, y0, y1):
    for i, k in enumerate(keys):
        rect(img, [0, y0 + (y1 - y0) * i // len(keys), img.width - 1, y0 + (y1 - y0) * (i + 1) // len(keys) - 1], k)


def bg_arena():
    """Side view: banded grey stands with a faceless crowd, boards, white ice sheet."""
    img = canvas()
    bands(img, "Kddgdg", 0, 172)                               # palette-only bands (vgradient would mix off-palette tints)
    d = ImageDraw.Draw(img)
    for i, y in enumerate(range(60, 166, 14)):                 # crowd rows: plain head+shoulder blobs
        rect(img, [0, y + 9, W - 1, y + 13], "d")              # bench step
        for x in range(4 + (i % 2) * 7, W, 14):
            col = "wgPNeH"[(x // 14 + i) % 6]
            rect(img, [x, y + 4, x + 7, y + 9], col)           # shoulders
            rect(img, [x + 2, y, x + 5, y + 3], "s" if (x + i) % 3 else "h")   # head
    rect(img, [0, 172, W - 1, 185], "N", "K")                  # boards
    rect(img, [0, 173, W - 1, 174], "B")
    for x in range(20, W, 60):                                 # plain colour panels, no logos
        rect(img, [x, 177, x + 30, 181], "b")
    bands(img, "wwWW", 186, 300)                               # ice, banded toward the viewer
    rect(img, [0, 300, W - 1, H - 1], "W")
    rect(img, [0, 186, W - 1, 186], "K")
    # far house in perspective (flattened rings) and lines
    for rx, ry, col in ((60, 12, "B"), (44, 9, "W"), (28, 6, "R"), (10, 2, "W")):
        d.ellipse([135 - rx, 204 - ry, 135 + rx, 204 + ry], fill=rgba(col))
    d.line([0, 204, W, 204], fill=rgba("K"))                   # tee line
    d.line([135, 187, 135, 299], fill=rgba("w"))               # centre line
    rect(img, [0, 236, W - 1, 237], "B")                       # hog line
    for i, y in enumerate(range(250, H, 9)):                   # pebble flecks
        for x in range((i * 23) % 41, W, 41):
            img.putpixel((x, y), rgba("c" if i % 2 else "w"))
    return img


def bg_sheet():
    """Top-down sheet around the house (centre 135,140)."""
    img = canvas(fill="W")
    d = ImageDraw.Draw(img)
    for i, y in enumerate(range(3, H, 8)):                     # pebble flecks
        for x in range(20 + (i * 17) % 29, W - 20, 29):
            img.putpixel((x, y), rgba("w"))
    for r, col in ((62, "B"), (46, "W"), (30, "R"), (12, "W")):
        disc(img, 135, 140, r, col, outline="K" if r == 62 else None)
    d.line([18, 140, W - 19, 140], fill=rgba("K"))             # tee line
    d.line([135, 0, 135, H], fill=rgba("K"))                   # centre line
    rect(img, [18, 46, W - 19, 46], "K")                       # back line
    rect(img, [18, 262, W - 19, 264], "R")                     # hog line
    for x0, x1 in ((0, 17), (W - 18, W - 1)):                  # side boards
        vgradient_box(img, x0, x1)
    return img


def vgradient_box(img, x0, x1):
    rect(img, [x0, 0, x1, H - 1], "N")
    inner = x1 if x0 == 0 else x0
    rect(img, [inner, 0, inner, H - 1], "K")
    rect(img, [x0 + 3, 0, x0 + 5, H - 1], "B")


# ------------------------------------------------------------------ stones & broom
def stone_top(handle):
    """Top view, 18x18: granite disc with coloured handle."""
    img = canvas(18, 18)
    disc(img, 8, 8, 7, "g", outline="K")
    disc(img, 8, 8, 5, "w")
    disc(img, 8, 8, 4, handle)
    shade = {"R": "r", "y": "o"}[handle]
    rect(img, [5, 7, 13, 9], handle, "K")                      # handle bar
    rect(img, [6, 9, 12, 9], shade)
    img.putpixel((4, 4), rgba("W"))
    return img


def stone_side(handle):
    shade = {"R": "r", "y": "o"}[handle]
    return from_ascii([
        "......KKKKKKK.........",
        ".....KhhhhhhhK........",
        ".....KhhKKKKhhKKKK....",
        ".....KKK....KHHHHhK...",
        "...KKKKKKKKKKKKKKKKK..",
        "..KhhhhhhhhhhhhhhhhhK.",
        ".KwwwwwwwwwwwwwwwwwwgK",
        "KwWWwwwwwwwwwwwwwwwwgK",
        "KwwwwwwwwwwwwwwwwwwggK",
        "KggggggggggggggggggddK",
        ".KdddddddddddddddddddK",
        "..KKKKKKKKKKKKKKKKKKK.",
    ], pal={"h": PAL[handle], "H": PAL[shade]})


def broom():
    """Diagonal broom 34x34, pad at bottom-left."""
    img = canvas(34, 34)
    d = ImageDraw.Draw(img)
    for o, col in ((-1, "K"), (0, "d"), (1, "K")):             # handle
        d.line([31 + o, 1, 10 + o, 22], fill=rgba(col))
    d.line([31, 0, 32, 1], fill=rgba("K"))
    rect(img, [27, 3, 28, 4], "R")                             # grip tape
    d.polygon([(0, 26), (8, 18), (17, 27), (9, 33)], fill=rgba("N"), outline=rgba("K"))   # pad
    d.line([3, 26, 9, 20], fill=rgba("B"))
    return img


# ------------------------------------------------------------------ rule book
def book_closed():
    img = canvas(42, 54)
    rect(img, [4, 3, 41, 53], "W", "K")                        # page block
    for y in range(6, 52, 3):
        rect(img, [36, y, 40, y], "w")
    rect(img, [0, 0, 37, 50], "R", "K")                        # cover
    rect(img, [1, 1, 5, 49], "r")                              # spine band
    rect(img, [6, 1, 36, 1], "o")
    rect(img, [6, 49, 36, 49], "r")
    disc(img, 22, 30, 9, "Y", outline="K")                     # emblem: target rings, no text
    disc(img, 22, 30, 6, "y")
    disc(img, 22, 30, 3, "o")
    rect(img, [10, 8, 33, 16], "r")                            # blank title plate (engine writes "RULES")
    rect(img, [10, 8, 33, 8], "K")
    return img


def book_ajar():
    """Cover hinged on the left, swung half open toward the viewer."""
    img = canvas(42, 58)
    d = ImageDraw.Draw(img)
    rect(img, [4, 5, 41, 57], "W", "K")
    for y in range(12, 54, 6):
        d.line([10, y, 36, y], fill=rgba("w"))
    d.polygon([(0, 4), (20, 0), (20, 51), (0, 54)], fill=rgba("R"), outline=rgba("K"))
    d.line([1, 5, 1, 53], fill=rgba("r"))
    d.line([3, 5, 3, 53], fill=rgba("r"))
    d.line([2, 4, 18, 1], fill=rgba("o"))
    disc(img, 11, 30, 4, "y", outline="K")
    return img


def book_open():
    """120x76 spread. Left page top (x 12..56, y 8..18) is left blank for the engine title."""
    img = canvas(120, 76)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 6), (59, 4), (60, 75), (0, 75)], fill=rgba("r"), outline=rgba("K"))     # cover rim
    d.polygon([(119, 6), (60, 4), (60, 75), (119, 75)], fill=rgba("r"), outline=rgba("K"))
    rect(img, [3, 3, 58, 71], "W", "K")                        # left page
    rect(img, [61, 3, 116, 71], "W", "K")                      # right page
    rect(img, [55, 4, 58, 70], "w")                            # gutter shade (banded)
    rect(img, [61, 4, 63, 70], "w")
    rect(img, [59, 2, 60, 72], "K")
    rect(img, [10, 20, 52, 21], "y")                           # title underline
    for y in range(28, 66, 6):                                 # left: a few short lines
        d.line([10, y, 46 if y % 12 else 38, y], fill=rgba("w"))
    for y in range(10, 66, 5):                                 # right: dense grey rules text
        d.line([67, y, 110 if y % 15 else 96, y], fill=rgba("g"))
    rect(img, [6, 0, 9, 9], "y", "K")                          # ribbon bookmark on page 1
    return img


def page_spirit():
    """150x116 page pinned at the top in explain. Header y 3..17 is blank for the title;
    four check rows with empty boxes; box centres at (12, 32/52/72/92), labels start x 22."""
    img = canvas(150, 116)
    rect(img, [0, 0, 149, 115], "W", "K")
    rect(img, [1, 110, 148, 114], "w")                         # bottom band shade
    rect(img, [145, 1, 148, 109], "w")
    rect(img, [6, 19, 143, 20], "y")
    for cy in (32, 52, 72, 92):
        rect(img, [8, cy - 4, 16, cy + 4], "W", "K")
        rect(img, [9, cy + 3, 15, cy + 3], "w")
        ImageDraw.Draw(img).line([22, cy + 7, 140, cy + 7], fill=rgba("w"))
    return img


def book_icon():
    return from_ascii([
        "..KKKKKKKKKKKKK.",
        ".KrRRRRRRRRRRRK.",
        ".KrRoooooooooRK.",
        ".KrRRRRRRRRRRRK.",
        ".KrRRRRKKKRRRRK.",
        ".KrRRRKyyyKRRRK.",
        ".KrRRRKyoyKRRRK.",
        ".KrRRRKyyyKRRRK.",
        ".KrRRRRKKKRRRRK.",
        ".KrRRRRRRRRRRRK.",
        ".KrRRRRRRRRRRRK.",
        ".KrrrrrrrrrrrrK.",
        ".KWWWWWWWWWWWWWK",
        ".KwwwwwwwwwwwwwK",
        "..KKKKKKKKKKKKKK",
    ])


# ------------------------------------------------------------------ players (not 누리: beanie, no hat brim/scarf)
P_FRONT = [
    "................",
    "......KKKK......",
    ".....KTTTTK.....",
    "....KTTTTTtK....",
    "...KTTTTTTTtK...",
    "...KWWWWWWWWK...",
    "...KHSSSSSSHK...",
    "...KSSKSSKSSK...",
    "...KSSSSSSSsK...",
    "...KsSSSSSSsK...",
    "....KKSSSSKK....",
    "...KTTTWWTTtK...",
    "..KTTTTWWTTTtK..",
    "..KTKTTWWTTKtK..",
    "..KTKTTWWTTKtK..",
    "..KTKTTWWTTKtK..",
    "..KSKTTTTTtKSK..",
    "...KKddddddKK...",
    "....KddKKddK....",
    "....KddKKddK....",
    "....KddKKddK....",
    "....KddKKddK....",
    "...KKKKKKKKKK...",
    "................",
]
P_BACK = [
    "................",
    "......KKKK......",
    ".....KTTTTK.....",
    "....KTTTTTtK....",
    "...KTTTTTTTtK...",
    "...KWWWWWWWWK...",
    "...KHHHHHHHHK...",
    "...KHHHHHHHhK...",
    "...KHHHHHHHhK...",
    "...KhHHHHHHhK...",
    "....KKhhhhKK....",
    "...KTTTTTTTtK...",
    "..KTTTTTTTTTtK..",
    "..KTKWWWWWWKtK..",
    "..KTKTTTTTTKtK..",
    "..KTKTTTTTTKtK..",
    "..KSKTTTTTtKSK..",
    "...KKddddddKK...",
    "....KddKKddK....",
    "....KddKKddK....",
    "....KddKKddK....",
    "....KddKKddK....",
    "...KKKKKKKKKK...",
    "................",
]
P_RAISE = [
    ".KSK............",
    "KSSSK.KKKK......",
    "KSSSKKTTTTK.....",
    ".KTKKTTTTTtK....",
    ".KTKTTTTTTTtK...",
    ".KTKWWWWWWWWK...",
    ".KTKHSSSSSSHK...",
    ".KTKSSKSSKSSK...",
    ".KTKSSSSSSSsK...",
    ".KTKsSSRRSSsK...",
    ".KTKKKSSSSKK....",
    ".KTKTTTWWTTtK...",
    "..KTTTTWWTTTtK..",
    "...KTTTWWTTKtK..",
    "...KTTTWWTTKtK..",
    "...KTTTWWTTKtK..",
    "...KTTTTTTtKSK..",
    "...KKddddddKK...",
    "....KddKKddK....",
    "....KddKKddK....",
    "....KddKKddK....",
    "....KddKKddK....",
    "...KKKKKKKKKK...",
    "................",
]
P_SIDE = [  # facing right, arm out for a handshake
    "................",
    "....KKKK........",
    "...KTTTTK.......",
    "..KTTTTTtK......",
    "..KTTTTTTtK.....",
    "..KWWWWWWWK.....",
    "..KHHHSSSSK.....",
    "..KHHSSSKSSK....",
    "..KHHSSSSSSK....",
    "..KhsSSSSSK.....",
    "...KKsSSSK......",
    "...KTTTTTK......",
    "..KTTTTTTtK.....",
    "..KTTTTTTTKKKKK.",
    "..KTTTTTTTTTTSSK",
    "..KTTTTTtKKKKKK.",
    "..KTTTTTTtK.....",
    "...KddddddK.....",
    "...KddKKddK.....",
    "...KddKKddK.....",
    "...KddKKddK.....",
    "...KddKKddK.....",
    "..KKKKKKKKKKK...",
    "................",
]
P_CROUCH = [  # facing right, bent over peering down at the stones
    "....................",
    "....................",
    "....................",
    "....................",
    "............KKKK....",
    "...........KTTTtK...",
    "....KKKKK.KTTTTTtK..",
    "...KTTTTTKKWWWWWWK..",
    "..KTTTTTTTTKHHSSSK..",
    "..KTTTTTTTTKHSSKSSK.",
    "..KTTTTTTTTtKSSSSSK.",
    "..KTTTTTTTtKKKsSSK..",
    "..KTTTTTtKKSSK.KK...",
    "...KKTTTtKSSSK......",
    "...KddddKKKKK.......",
    "..KddddddK..........",
    "..KddKKddK..........",
    ".KddK.KddK..........",
    ".KddK..KddK.........",
    ".KddK..KddK.........",
    "KKKKK.KKKKK.........",
    "....................",
    "....................",
    "....................",
]
TEAMS = {"a": {"T": PAL["G"], "t": PAL["e"]}, "b": {"T": PAL["p"], "t": PAL["r"]}}


def delivery():
    """Throwing-pose silhouette (sliding lunge, facing right) 48x22: dark body, red-handled stone."""
    img = canvas(48, 22)
    d = ImageDraw.Draw(img)
    f = rgba("d")
    disc(img, 32, 5, 3, "d")                                   # head
    d.line([20, 13, 30, 8], fill=f, width=5)                   # torso
    d.line([2, 17, 20, 14], fill=f, width=3)                   # trailing leg on the ice
    d.line([21, 14, 30, 14], fill=f, width=3)                  # front thigh
    d.line([30, 14, 29, 18], fill=f, width=3)                  # shin
    d.line([27, 19, 33, 19], fill=f, width=1)                  # slider foot
    d.line([30, 9, 38, 14], fill=f, width=2)                   # throwing arm
    px = img.load()
    body = [(x, y) for y in range(22) for x in range(48) if px[x, y][3]]
    for x, y in body:                                          # 1px outline around the silhouette
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= x + dx < 48 and 0 <= y + dy < 22 and not px[x + dx, y + dy][3]:
                px[x + dx, y + dy] = rgba("K")
    img.alpha_composite(from_ascii([
        "...KKK....",
        "..KRRrK...",
        ".KKKKKKKK.",
        "KwWwwwwwgK",
        "KggggggddK",
        ".KKKKKKKK.",
    ]), (37, 14))
    img.putpixel((33, 4), rgba("g"))                           # eye-side highlight, keeps head readable
    return img


# ------------------------------------------------------------------ icons
def handshake():
    return from_ascii([
        "KKKKKK....................KKKKKK",
        "KGGGeK....................KpppK.",
        "KGGGeKKKKK........KKKKKKKKKpprK.",
        "KGGGeKSSSSKKKK..KKsssssssKpprK..",
        "KGGGeKSSSSSSSSKKsssKKKsssKpprK..",
        "KGGGeKSSSSKKSSSSKssKSSKKsKpprK..",
        "KGGGeKSSSKSSKSSSSKKSSSSKsKpprK..",
        "KGGGeKSSSSKSSKSSSSSSSSKsKKpprK..",
        "KGGGeKSSSSSKSSKSSSSSSKssKKpprK..",
        "KGGGeKsSSSSSKSSKSSSSKsssKKpprK..",
        "KGGGeKKsSSSSSKKSSSSKsssKKKpprK..",
        "KGGGeK.KKsSSSSSSSSKKKKKK.KpprK..",
        "KGGGeK...KKKKKKKKKK......KpprK..",
        "KKKKKK...................KKKKK..",
    ])


def hand():
    """Pointing hand reaching right toward a stone, 18x10."""
    return from_ascii([
        "......KKKKKKKKKK..",
        "KKKKKKSSSSSSSSSSK.",
        "KBBBKSSSSSSSSSSSsK",
        "KBBBKSSKKKKKKKKKK.",
        "KBBBKSSSSSSK......",
        "KBBBKSSKKKKK......",
        "KBBBKSSSSSsK......",
        "KBBBKsSKKKKK......",
        "KKKKKKsssK........",
        "......KKKK........",
    ])


def x_mark():
    return from_ascii([
        "KKK.....KKK",
        "KRRK...KRrK",
        "KRRRK.KRRrK",
        ".KRRRKRRrK.",
        "..KRRRRrK..",
        "...KRRrK...",
        "..KRRRRrK..",
        ".KRRRKRRrK.",
        "KRRrK.KRRrK",
        "KRrK...KRrK",
        "KKK.....KKK",
    ])


def check():
    return from_ascii([
        "............KK",
        "...........KGK",
        "..........KGeK",
        ".KK......KGeK.",
        "KGGK....KGeK..",
        "KeGGK..KGeK...",
        ".KeGGKKGeK....",
        "..KeGGGeK.....",
        "...KeGeK......",
        "....KKK.......",
    ])


def heart():
    return from_ascii([
        ".KKK...KKK.",
        "KRWRK.KRRrK",
        "KRRRRKRRRrK",
        "KRRRRRRRRrK",
        ".KRRRRRRrK.",
        "..KRRRRrK..",
        "...KRRrK...",
        "....KrK....",
        ".....K.....",
    ])


def trophy():
    return from_ascii([
        "....KKKKKKKKKKKKK.....",
        "KKKKYYYYyyyyyyyooKKKK.",
        "KyyKYYyyyyyyyyyooKyyK.",
        "Ky.KYYyyyyyyyyyooK.yK.",
        "Ky.KYYyyyyyyyyyooK.yK.",
        ".KyKKYyyyyyyyyyoKKyK..",
        "..KyKYyyyyyyyyyoKyK...",
        "...KKKYyyyyyyyoKKK....",
        ".....KKYyyyyyoKK......",
        ".......KKyyyKK........",
        "........KyyoK.........",
        "........KyyoK.........",
        ".......KKyyoKK........",
        ".....KKYyyyyyoKK......",
        ".....KHHHHHHHHHK......",
        ".....KHhhhhhhhHK......",
        ".....KKKKKKKKKKK......",
    ])


def sparkle():
    return from_ascii([
        "....K....",
        "...KWK...",
        "...KyK...",
        ".KKyWyKK.",
        "KWyWWWyWK",
        ".KKyWyKK.",
        "...KyK...",
        "...KWK...",
        "....K....",
    ])


def scale(tilt):
    """Balance 72x56. tilt=0 level; tilt>0: left pan lifted, right pan sunk by `tilt` px."""
    img = canvas(72, 56)
    d = ImageDraw.Draw(img)
    rect(img, [33, 10, 38, 49], "g", "K")                      # post
    rect(img, [34, 11, 34, 48], "w")
    rect(img, [22, 49, 49, 55], "d", "K")                      # base
    lx, rx, cy = 8, 63, 12
    ly, ry = cy - tilt, cy + tilt
    for o, col in ((-2, "K"), (-1, "y"), (0, "y"), (1, "o"), (2, "K")):   # beam, thick aliased line
        d.line([lx - 4, ly + o, rx + 4, ry + o], fill=rgba(col))
    disc(img, 36, cy, 3, "y", outline="K")
    for cx, top in ((lx, ly), (rx, ry)):
        bot = top + 18
        d.line([cx - 6, top + 2, cx - 6, bot], fill=rgba("K"))
        d.line([cx + 6, top + 2, cx + 6, bot], fill=rgba("K"))
        d.polygon([(cx - 8, bot), (cx + 8, bot), (cx + 5, bot + 5), (cx - 5, bot + 5)], fill=rgba("y"), outline=rgba("K"))
        rect(img, [cx - 6, bot + 1, cx + 6, bot + 1], "Y")
    return img


def bubble():
    """Speech bubble 116x30, tail at bottom-left; engine writes the line inside (centre 58,12)."""
    img = canvas(116, 30)
    d = ImageDraw.Draw(img)
    rect(img, [0, 0, 115, 23], "W", "K")
    rect(img, [1, 22, 114, 22], "w")
    for x, y in ((0, 0), (115, 0), (0, 23), (115, 23)):
        img.putpixel((x, y), (0, 0, 0, 0))
    d.polygon([(14, 23), (24, 23), (12, 29)], fill=rgba("W"), outline=rgba("K"))
    d.line([15, 23, 23, 23], fill=rgba("w"))
    return img


if __name__ == "__main__":
    out = {
        "bg_arena.png": bg_arena(), "bg_sheet.png": bg_sheet(),
        "stone_red.png": stone_top("R"), "stone_yellow.png": stone_top("y"),
        "stone_red_side.png": stone_side("R"), "stone_yellow_side.png": stone_side("y"),
        "broom.png": broom(),
        "book_closed.png": book_closed(), "book_ajar.png": book_ajar(), "book_open.png": book_open(),
        "page_spirit.png": page_spirit(), "book_icon.png": book_icon(),
        "delivery.png": delivery(), "handshake.png": handshake(), "hand.png": hand(),
        "x_mark.png": x_mark(), "check.png": check(), "heart.png": heart(), "trophy.png": trophy(),
        "sparkle.png": sparkle(), "scale_level.png": scale(0), "scale_tilt.png": scale(7),
        "bubble.png": bubble(),
    }
    for t, pal in TEAMS.items():
        for pose, rows in (("front", P_FRONT), ("back", P_BACK), ("raise", P_RAISE),
                           ("side", P_SIDE), ("crouch", P_CROUCH)):
            img = from_ascii(rows, pal)
            out[f"player_{t}_{pose}.png"] = img
            if pose in ("side", "crouch"):                     # left-facing copy (pixel-exact mirror)
                out[f"player_{t}_{pose}_l.png"] = ImageOps.mirror(img)
    # self-check: every opaque pixel is a brand colour
    brand = {rgba(v)[:3] for v in PAL.values()}
    for name, img in out.items():
        bad = {p[:3] for _, p in img.getcolors(1 << 16) if p[3] and p[:3] not in brand}
        assert not bad, (name, list(bad)[:3])
        save(img, A / name)
        print(f"{name} {img.width}x{img.height}")
