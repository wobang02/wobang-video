"""Episode art: 크레파스는 두 가지 미술도구를 합친 말이다?  ->  assets/*.png (1x, brand palette only).
Run: python public/episodes/crayon-pastel/art.py

Texture rules (storyboard 질감표), identical in every scene:
- crayon  : sharp 1-2px line, 1px paper holes, 1px W dashed wax gloss. Stick = thin cylinder, pointed tip, paper wrapper.
- pastel  : NO outline/gloss on marks. Velvet tones are PAL colour + W ordered dither (pink=p+W, sky=b+W, lilac=P+W),
            3 dither steps 50/25/12% = soft smudge; 1px dust dots. Stick = square, chipped corners.
- crepas  : thick 6px strokes filling a face, blunt ends with 1px lumps, 2px oily gloss streak.
            Blue over yellow turns ONLY the overlap green (G), boundary = 2px checker y/G or G/B.
Staged sprites (_1.._3) replace a wipe: the engine has no clip, so cross-fade them at the same x,y.
Same-size sets that must share x,y: stroke_crayon_*, crayon_gloss | smudge_* | fill_yellow_*, fill_blue_*.
No text is baked in: labels go on plate_*/block_* as engine text. Crayon and pastel sticks are never merged here.
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

A = HERE / "assets"
BAYER = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))  # 4x4 ordered dither


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def on(x, y, level):
    """Ordered-dither test: True on `level` (0..1, 1/16 steps) of the pixels."""
    return BAYER[y % 4][x % 4] < round(level * 16)


def tone(x, y, level, ink, paper="W"):
    return ink if on(x, y, level) else paper


def shape(w, h, fn):
    """Paint fn(x,y)->key|None into a (w+2)x(h+2) sprite, then wrap it in a 1px K outline."""
    img = canvas(w + 2, h + 2)
    px = img.load()
    for y in range(h):
        for x in range(w):
            k = fn(x, y)
            if k:
                px[x + 1, y + 1] = rgba(k)
    return outline(img)


def outline(img):
    px = img.load()
    edge = [(x, y) for y in range(img.height) for x in range(img.width) if px[x, y][3] == 0 and any(
        0 <= x + dx < img.width and 0 <= y + dy < img.height and px[x + dx, y + dy][3]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for x, y in edge:
        px[x, y] = rgba("K")
    return img


def paper_grain(img, box, n, seed, key="w"):
    px, rnd = img.load(), random.Random(seed)
    x0, y0, x1, y1 = box
    for _ in range(n):
        px[rnd.randrange(x0, x1), rnd.randrange(y0, y1)] = rgba(key)


# ------------------------------------------------------------ backgrounds (270x480)
def desk(img, y0):
    """Wooden art-room desk from y0 down: plank grain, K top edge."""
    rect(img, [0, y0, W - 1, H - 1], "H")
    rect(img, [0, y0, W - 1, y0], "K")
    rect(img, [0, y0 + 1, W - 1, y0 + 1], "s")
    rnd = random.Random(11)
    for y in range(y0 + 6, H, 7):
        x = 0
        while x < W:  # broken grain lines
            ln = rnd.randrange(14, 46)
            rect(img, [x, y, min(W - 1, x + ln), y], "h")
            x += ln + rnd.randrange(6, 20)


def bg_artroom():
    """Art room: banded cream wall (Y/S via dither step), pin board with kids' drawings, desk from y=236."""
    img = canvas(fill="Y")
    px = img.load()
    for y in range(150, 236):  # banded wall shade: Y -> 50% -> S
        for x in range(W):
            px[x, y] = rgba(tone(x, y, 0.5, "S", "Y") if y < 166 else "S")
    rect(img, [0, 226, W - 1, 235], "s")  # skirting
    rect(img, [0, 226, W - 1, 226], "K")
    # pin board
    rect(img, [20, 62, 250, 160], "H", "K")
    rect(img, [24, 66, 246, 156], "o", "K")
    paper_grain(img, (25, 67, 246, 156), 160, 4, "s")
    for i, (x, y) in enumerate(((36, 76), (106, 84), (176, 74))):  # three drawings, no text
        rect(img, [x + 1, y + 1, x + 59, y + 61], "h")
        rect(img, [x, y, x + 58, y + 60], "W", "K")
        paper_grain(img, (x + 1, y + 1, x + 58, y + 60), 18, 20 + i)
        disc(img, x + 29, y - 1, 2, "R", "K")  # pin
    d = ImageDraw.Draw(img)
    # drawing 1: sun + hills (crayon lines)
    disc(img, 50, 92, 7, "y")
    for a, b in ((50, 81), (50, 103), (39, 92), (61, 92)):
        px[a, b] = rgba("o")
    d.line([38, 126, 56, 112, 72, 126, 92, 114], fill=rgba("G"), width=2)
    d.line([38, 132, 92, 132], fill=rgba("e"), width=1)
    # drawing 2: house
    rect(img, [120, 116, 150, 136], "R", "K")
    d.polygon([(116, 116), (135, 100), (154, 116)], fill=rgba("B"), outline=rgba("K"))
    rect(img, [131, 124, 138, 136], "H", "K")
    # drawing 3: flower (pastel dither petals)
    for y in range(80, 132):
        for x in range(178, 232):
            if (x - 205) ** 2 + (y - 98) ** 2 <= 110 and not (x - 205) ** 2 + (y - 98) ** 2 <= 16:
                px[x, y] = rgba(tone(x, y, 0.5, "p"))
    disc(img, 205, 98, 3, "y")
    d.line([205, 110, 205, 132], fill=rgba("G"), width=2)
    desk(img, 236)
    return img


def bg_paper():
    """Close-up: big drawing paper (W, w grain) on the desk. Paper x 10..259, y 50..292."""
    img = canvas()
    desk(img, 0)
    rect(img, [12, 52, 261, 294], "h")  # hard drop shadow (no blur)
    rect(img, [10, 50, 259, 292], "W", "K")
    paper_grain(img, (11, 51, 259, 292), 260, 9)
    return img


def bg_board():
    """Plain art-room wall for diagrams (explain ②③, answer ①): cream wall, desk strip at the bottom."""
    img = canvas(fill="Y")
    px = img.load()
    for y in range(46, 292):
        for x in range(W):
            if (x // 2 + y // 2) % 12 == 0 and on(x, y, 0.25):  # faint diagonal wall texture
                px[x, y] = rgba("S")
    desk(img, 296)
    return img


# ------------------------------------------------------------ crayon
def crayon(c, dk):
    """10x44 thin crayon, tip DOWN. 1px dashed W wax gloss, paper wrapper with K border."""
    iw, h = 6, 42

    def fn(x, y):
        if y < 10:  # cone tip (drawn tip-up, flipped below)
            hw = 0.5 + 2.5 * y / 9
            if abs(x + 0.5 - iw / 2) > hw:
                return None
            row = [i for i in range(iw) if abs(i + 0.5 - iw / 2) <= hw]
            return dk if x == row[-1] else c
        if 16 <= y <= 31:  # wrapper
            if y in (16, 31):
                return "K"
            if y in (20, 27):
                return c if x < iw - 1 else dk
            if y == 23:
                return "K" if x in (1, 2, 4) else "W"
            return "w" if x == iw - 1 else "W"
        if x == iw - 1:
            return dk
        if x == 1 and y % 3 != 2:
            return "W"  # wax gloss dashes
        return c

    return shape(iw, h, fn).transpose(Image.FLIP_TOP_BOTTOM)


def crayon_path():
    """Zigzag polyline for basics ① (sprite 110x120)."""
    pts = [(6, 14), (40, 104), (56, 24), (76, 104), (94, 20), (104, 60)]
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        out += [(round(x0 + (x1 - x0) * t / n), round(y0 + (y1 - y0) * t / n)) for t in range(n)]
    return out


def stroke_crayon(frac, gloss_only=False, shift=0):
    """Sharp 2px red line. Holes = paper showing through, W dashes on the upper pixel = wax gloss."""
    img = canvas(110, 120)
    px = img.load()
    path = crayon_path()
    path = path[:max(2, int(len(path) * frac))]
    rnd = random.Random(2)
    holes = {p for p in path if rnd.random() < 0.09}
    if not gloss_only:
        for x, y in path:
            for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
                px[x + dx, y + dy] = rgba("R")
        for x, y in path:  # lower/right edge = r shade, keeps the line crisp
            for dx, dy in ((1, 1), (0, 1)):
                if y + dy + 1 >= img.height or px[x + dx, y + dy + 1][3] == 0:
                    px[x + dx, y + dy] = rgba("r")
        for x, y in holes:
            px[x + 1, y] = (0, 0, 0, 0)
    for i, (x, y) in enumerate(path):
        if ((i + shift) // 2) % 4 == 0 and (x, y) not in holes:
            px[x, y] = rgba("W")
    return img


# ------------------------------------------------------------ pastel
VELVET = {"pink": "p", "sky": "b", "lilac": "P"}


def pastel(name, chipped=False):
    """12x28 square pastel stick: velvet dither (ink+W), lighter top face, darker right side, chipped corners."""
    ink = VELVET[name]
    iw, h = 10, 26
    gone = {(0, 0), (1, 0), (0, 1), (9, 0), (9, 25), (8, 25), (0, 25), (9, 12), (9, 13)}
    if chipped:
        gone |= {(2, 0), (3, 0), (0, 2), (1, 1), (8, 0), (9, 1), (0, 24), (1, 25), (9, 14)}

    def fn(x, y):
        if (x, y) in gone:
            return None
        if y < 3:
            return tone(x, y, 0.25, ink)
        if x >= iw - 2:
            return tone(x, y, 0.75, ink)
        return tone(x, y, 0.5, ink)

    return shape(iw, h, fn)


def smudge(stage, ink="p", seed=5):
    """Pastel mark 120x80, no outline. stage 1..3: the 50/25/12% dither rings widen one step each time."""
    img = canvas(120, 80)
    px = img.load()
    pts = [(14 + i, 40 + int(10 * __import__("math").sin(i / 14))) for i in range(0, 92)]
    core, ring = 5, 2 + 2 * stage
    for y in range(img.height):
        for x in range(img.width):
            dd = min((x - a) ** 2 + (y - b) ** 2 for a, b in pts[::3]) ** 0.5
            if dd <= core:  # velvet: never solid ink, paper always shows through
                lvl = 0.5
            elif dd <= core + ring:
                lvl = 0.25
            elif dd <= core + 2 * ring:
                lvl = 0.125
            else:
                continue
            if on(x, y, lvl):
                px[x, y] = rgba(ink)
    rnd = random.Random(seed + stage)
    for _ in range(14 + 4 * stage):  # loose dust dots around the mark
        x, y = rnd.randrange(4, 116), rnd.randrange(6, 76)
        if px[x, y][3] == 0:
            px[x, y] = rgba(ink)
    return img


def dust(ink):
    return from_ascii([ink])


# ------------------------------------------------------------ crepas (oil pastel)
CREPAS = {"red": ("R", "r"), "orange": ("o", "r"), "yellow": ("y", "o"),
          "green": ("G", "e"), "blue": ("B", "N"), "purple": ("P", "d")}


def crepas(color, flat=False, h=40):
    """16x(h+2) thick crayon-pastel, ROUND tip up (flat=True: tip squashed and bulged). 2px W oily gloss."""
    c, dk = CREPAS[color]
    iw = 12

    def fn(x, y):
        if flat:
            if y < 3:
                return None
            if y < 6:  # squashed tip bulges 1px past the body
                if x in (0, iw + 1) and y == 3:
                    return None
                return dk if x >= iw else c
            x -= 1
            if not 0 <= x < iw:
                return None
        elif y < 6 and (x + 0.5 - iw / 2) ** 2 + (6 - y) ** 2 > 37:
            return None  # dome
        if 18 <= y <= 31:
            if y in (18, 31):
                return "K"
            if y in (21, 22, 27, 28):
                return dk if x >= iw - 2 else c
            return "w" if x >= iw - 2 else "W"
        if x >= iw - 2:
            return dk
        if x in (2, 3) and 2 <= y <= h - 3 and not (y < 6 and flat):
            return "W"  # oily gloss: 2px band (wider than crayon's 1px dashes)
        return c

    return shape(iw + 2 if flat else iw, h, fn)


def crepas_fill(stage, top=False):
    """Crepas face 200x140. top=False: yellow bands y 8..79. top=True: blue bands y 50..115 drawn as an overlay:
    over yellow it becomes G, boundaries are a 2px y/G or G/B checker. stage 1..3 = wipe left -> right."""
    img = canvas(200, 140)
    px = img.load()
    rnd = random.Random(31 if top else 17)
    y0, y1 = (50, 116) if top else (8, 80)
    cut = (70, 136, 200)[stage - 1]
    ink, dk, glo = ("B", "N", "b") if top else ("y", "o", "Y")
    ypx = crepas_fill(3).load() if top else None  # blue is laid over the finished yellow face

    def put(x, y, k):
        if not top:
            px[x, y] = rgba(k)
            return
        if ypx[x, y][3] == 0:  # blue on bare paper
            px[x, y] = rgba(k)
            return
        g = {"B": "G", "N": "e", "b": "G", "W": "W"}[k]
        if y in (50, 51):  # top seam: yellow below shows through as checker
            g = g if (x + y) % 2 else "y"
        elif ypx[x, min(y + 2, 139)][3] == 0 or ypx[x, min(y + 1, 139)][3] == 0:  # bottom seam: G/B checker
            g = g if (x + y) % 2 else "B"
        px[x, y] = rgba(g)

    for i, by in enumerate(range(y0, y1, 6)):
        xa = 4 + rnd.randrange(5)
        xb = min(cut, 196 - rnd.randrange(7)) - rnd.randrange(4)
        for y in range(by, min(by + 6, y1)):
            r = y - by
            inset = 1 if r in (0, 5) else 0  # blunt rounded ends
            for x in range(xa + inset, xb - inset):
                k = ink
                if r == 5 and rnd.random() < 0.5:
                    k = dk  # streaky stroke seam
                if i % 2 == 0 and r in (1, 2) and xa + 20 < x < xb - 30:
                    k = glo  # 2px oily gloss streak
                if r in (1, 2) and i % 2 == 0 and (x - xa) % 17 == 0:
                    k = "W"
                put(x, y, k)
        for x in (xa - 1, xb):  # 1px lumps poking out of the blunt ends
            put(x, by + 2 + rnd.randrange(2), ink)
        for _ in range(3):
            x = rnd.randrange(xa + 4, max(xa + 5, xb - 4))
            yy = by - 1 if rnd.random() < 0.5 else by + 6
            if y0 <= yy < y1 and px[x, yy][3] == 0:
                put(x, yy, ink)
    return img


def crepas_box(open_):
    """96x74 box. open: six crepas (R o y G B P) stand in it. Front label (W) is for engine text '크레파스'."""
    img = canvas(96, 74)
    if open_:
        rect(img, [4, 14, 91, 40], "N", "K")
        for i, col in enumerate(CREPAS):
            st = crepas(col, h=28).crop((0, 0, 14, 26))
            img.alpha_composite(st, (7 + i * 14, 4 + (i % 2) * 2))
    else:
        rect(img, [2, 24, 93, 40], "B", "K")  # lid
        rect(img, [3, 25, 92, 25], "b")
        rect(img, [3, 33, 92, 34], "y")
    rect(img, [2, 38, 93, 72], "B", "K")
    rect(img, [3, 39, 92, 39], "b")
    rect(img, [3, 66, 92, 68], "y")
    rect(img, [3, 69, 92, 71], "N")
    rect(img, [14, 44, 81, 60], "W", "K")
    rect(img, [15, 59, 80, 59], "w")
    for i, col in enumerate(CREPAS):  # colour chips along the bottom stripe
        rect(img, [10 + i * 13, 63, 17 + i * 13, 64], CREPAS[col][0])
    return img


# ------------------------------------------------------------ diagram parts
def block(chars, face):
    """Letter tile for engine text. chars=1 -> 22x22, chars=2 -> 36x22. face: W | gray | yellow."""
    w = 22 if chars == 1 else 36
    f, top, bot = {"W": ("W", "W", "w"), "gray": ("w", "w", "g"), "yellow": ("y", "Y", "o")}[face]
    img = canvas(w, 22)
    rect(img, [0, 0, w - 1, 21], f, "K")
    rect(img, [1, 1, w - 2, 1], top)
    rect(img, [1, 18, w - 2, 20], bot)
    return img


def glow_frame(w=76, h=26):
    """1px W frame that flashes around the merged '크레파스' blocks (inner size w-2 x h-2)."""
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], None, "W")
    for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        img.putpixel((x, y), (0, 0, 0, 0))
    return img


def bowl(kind):
    """36x26 bowl cross-section icon: powder (colour grains) | wax (white lump) | oil (yellow pool + drop)."""
    img = canvas(36, 26)
    px = img.load()
    for y in range(8, 25):
        for x in range(36):
            if (x - 17.5) ** 2 / 17.5 ** 2 + (y - 8) ** 2 / 16 ** 2 <= 1:
                px[x, y] = rgba("w" if x < 26 else "g")
    rect(img, [1, 8, 34, 9], "W")
    if kind == "powder":
        rnd = random.Random(8)
        for y in range(3, 9):
            for x in range(8 - y + 3, 28 + y - 3):
                if rnd.random() < 0.7:
                    px[x, y] = rgba(rnd.choice("RyBGo"))
    elif kind == "wax":
        lump = shape(16, 7, lambda x, y: None if (x, y) in {(0, 0), (15, 0), (0, 6), (15, 6)}
                     else ("w" if y >= 5 or x >= 13 else "W"))
        img.alpha_composite(lump, (9, 1))
    else:
        rect(img, [5, 7, 30, 9], "y")
        rect(img, [8, 7, 24, 7], "Y")
    return outline(img)


def oil_drop():
    return from_ascii([
        "...K...",
        "..KYK..",
        "..KyK..",
        ".KYyyK.",
        "KYyyyoK",
        "KyyyyoK",
        "KyyyooK",
        ".KoooK.",
        "..KKK..",
    ])


def graph(cells):
    """Stacked composition column 22 wide, 10px per cell, bottom-up. cells: list of 'R'(powder)|'W'(wax)|'y'(oil)."""
    n = len(cells)
    img = canvas(22, n * 10 + 1)
    for i, k in enumerate(cells):
        y = (n - 1 - i) * 10
        rect(img, [0, y, 21, y + 10], k, "K")
        rect(img, [1, y + 1, 20, y + 1], {"R": "o", "W": "W", "y": "Y"}[k])
        rect(img, [18, y + 1, 20, y + 9], {"R": "r", "W": "w", "y": "o"}[k])
        if k == "R":  # powder grains
            for x in range(3, 17, 4):
                img.putpixel((x, y + 5), rgba("y"))
        if k == "y":  # oil droplet mark
            img.putpixel((9, y + 4), rgba("W"))
            img.putpixel((10, y + 4), rgba("W"))
    return img


def red_x():
    return shape(15, 15, lambda x, y: ("r" if y > x and x + y > 14 else "R")
                 if abs(x - y) <= 1 or abs(x + y - 14) <= 1 else None)


def hand():
    """Nuri's pointing finger (rubs the pastel mark). 18x8, points left."""
    return from_ascii([
        "......KKKK........",
        ".KKKKKSSSSKKKKK...",
        "KSSSSSSSSSSSSKBBK.",
        ".KKKKSSSSSSSSKBBBK",
        "....KSSSSSSSSKBBBK",
        "....KsSSSSSSsKBBBK",
        ".....KssssssKKNNK.",
        "......KKKKKK..KK..",
    ])


def compare_card():
    """252x150 card, 3 columns (x 4..83 | 86..165 | 168..247, y 4..145): crayon | crepas | pastel.
    Header strip y 4..19 is for engine text; samples drawn below. card_hl.png frames the middle column."""
    img = canvas(252, 150)
    rect(img, [2, 2, 251, 149], "h")
    rect(img, [0, 0, 249, 147], "W", "K")
    paper_grain(img, (1, 1, 249, 147), 90, 13)
    for x in (84, 166):
        rect(img, [x, 4, x + 1, 143], "w")
    for x0 in (4, 86, 168):
        rect(img, [x0, 4, x0 + 77, 19], "S")
        rect(img, [x0, 19, x0 + 77, 19], "s")
    px = img.load()
    # crayon: stick + sharp zigzag with gloss
    img.alpha_composite(crayon("R", "r").transpose(Image.ROTATE_270), (14, 26))
    d = ImageDraw.Draw(img)
    zz = [(12, 60), (24, 130), (38, 64), (52, 130), (66, 66), (74, 96)]
    d.line(zz, fill=rgba("R"), width=2)
    rnd = random.Random(1)
    for y in range(56, 136):
        for x in range(8, 80):
            if px[x, y][:3] == rgba("R")[:3]:
                if rnd.random() < 0.08:
                    px[x, y] = rgba("W")  # paper holes
                elif px[x, y + 1][:3] == rgba("W")[:3] or px[x, y + 1][:3] == rgba("w")[:3]:
                    px[x, y] = rgba("r")
    for (x0, y0), (x1, y1) in zip(zz, zz[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for t in range(0, n, 6):
            px[round(x0 + (x1 - x0) * t / n), round(y0 + (y1 - y0) * t / n)] = rgba("W")
    # crepas: stick + thick yellow/blue face with green overlap
    img.alpha_composite(crepas("yellow").transpose(Image.ROTATE_270), (104, 24))
    fy, fb = crepas_fill(3), crepas_fill(3, top=True)
    fy.alpha_composite(fb)
    img.alpha_composite(fy.crop((4, 8, 74, 132)).crop((0, 0, 70, 104)), (90, 42))
    # pastel: stick + velvet smudge with dust
    img.alpha_composite(pastel("pink").transpose(Image.ROTATE_270), (188, 26))
    sm = smudge(3)
    img.alpha_composite(sm.crop((8, 0, 84, 80)), (170, 56))
    rnd = random.Random(6)
    for _ in range(10):
        px[rnd.randrange(176, 244), rnd.randrange(124, 142)] = rgba("p")
    return img


def card_hl():
    """Yellow 2px frame for the middle column of compare_card (place at card_x+84, card_y+2)."""
    img = canvas(84, 146)
    rect(img, [0, 0, 83, 145], None, "K")
    rect(img, [1, 1, 82, 144], None, "y")
    rect(img, [2, 2, 81, 143], None, "y")
    return img


def plate(w, fill="N"):
    """Label backing for engine text."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def year_board():
    """64x30 wooden plaque for engine text '1925' (y)."""
    img = canvas(64, 30)
    rect(img, [0, 0, 63, 27], "H", "K")
    rect(img, [3, 3, 60, 24], "h", "K")
    rect(img, [1, 1, 62, 1], "s")
    rect(img, [0, 28, 63, 29], "K")
    for x, y in ((1, 13), (62, 13)):
        img.putpixel((x, y), rgba("w"))
    return img


if __name__ == "__main__":
    out = {
        "bg_artroom.png": bg_artroom(), "bg_paper.png": bg_paper(), "bg_board.png": bg_board(),
        "crepas_box_closed.png": crepas_box(False), "crepas_box_open.png": crepas_box(True),
        "crayon_red.png": crayon("R", "r"), "crayon_blue.png": crayon("B", "N"),
        "stroke_crayon_1.png": stroke_crayon(1 / 3), "stroke_crayon_2.png": stroke_crayon(2 / 3),
        "stroke_crayon_3.png": stroke_crayon(1.0), "crayon_gloss.png": stroke_crayon(1.0, gloss_only=True, shift=4),
        "pastel_pink.png": pastel("pink"), "pastel_pink_chipped.png": pastel("pink", True),
        "pastel_sky.png": pastel("sky"), "pastel_lilac.png": pastel("lilac"),
        "smudge_1.png": smudge(1), "smudge_2.png": smudge(2), "smudge_3.png": smudge(3),
        "dust_pink.png": dust("p"), "dust_lilac.png": dust("P"), "hand.png": hand(),
        "block_2_white.png": block(2, "W"), "block_2_gray.png": block(2, "gray"), "block_2_yellow.png": block(2, "yellow"),
        "block_1_white.png": block(1, "W"), "block_1_gray.png": block(1, "gray"),
        "glow_frame.png": glow_frame(), "red_x.png": red_x(),
        "bowl_powder.png": bowl("powder"), "bowl_wax.png": bowl("wax"), "bowl_oil.png": bowl("oil"),
        "oil_drop.png": oil_drop(),
        "crepas_yellow.png": crepas("yellow"), "crepas_blue.png": crepas("blue"),
        "crepas_red.png": crepas("red"), "crepas_yellow_flat.png": crepas("yellow", flat=True),
        "fill_yellow_1.png": crepas_fill(1), "fill_yellow_2.png": crepas_fill(2), "fill_yellow_3.png": crepas_fill(3),
        "fill_blue_1.png": crepas_fill(1, True), "fill_blue_2.png": crepas_fill(2, True),
        "fill_blue_3.png": crepas_fill(3, True),
        "graph_crayon.png": graph(["R", "W", "W", "W", "W", "y"]), "graph_crepas.png": graph(["R", "W", "W", "y", "y", "y"]),
        "compare_card.png": compare_card(), "card_hl.png": card_hl(),
        "plate_wide.png": plate(150), "plate_small.png": plate(90), "year_board.png": year_board(),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert not bad, (name, bad)  # PD: PAL keys only, backgrounds included
        assert {c[3] for _, c in img.getcolors(1 << 16)} <= {0, 255}, name  # no AA edges
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
