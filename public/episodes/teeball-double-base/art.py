"""Episode art: 티볼 루 베이스는 왜 4장일까? (teeball-double-base)  ->  assets/*.png (1x, brand palette).
No text inside images: every label/number is drawn by the engine.
Run: python public/episodes/teeball-double-base/art.py

Engine centres sprites on (x, y). Geometry for placing sprites:

bg_diamond.png (top-down, home at bottom, 2nd base at top, so 1st base is on the RIGHT):
  home point (135,262); 1B corner (211,186); 2B (135,110); 3B (59,186).
  right (1B) foul line = pixels x+y in {396,397}, from home up-right to (269,~128).
  left  (3B) foul line = pixels y-x in {127,128}.  Fair = above/between the lines.
  bases are sprites (bg has none): see DIAMOND below for centres.
  1B white base_w.png at (204,185): fair side, its lower-right edge hugs the line.
  1B red   base_r.png at (212,192): foul side, its upper-left edge hugs the line.

bg_first.png (1B close-up, home is DOWN the screen, foul line vertical at x 134..135):
  left of the line = fair (inside), right = foul (outside).  1B-2B basepath runs left.
  base_w_big.png (34x34) centre (116,172), base_r_big.png centre (153,172): line shows between.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw, ImageOps  # noqa: E402

A = HERE / "assets"

HOME = (135, 262)
DIAMOND = {  # sprite centres on bg_diamond
    "home": (135, 257), "b1w": (204, 185), "b1r": (212, 192), "b2": (135, 112), "b3": (66, 185),
}
FOUL_X = (134, 135)            # close-up foul line columns
BIG_W, BIG_R = (116, 172), (153, 172)


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


# ------------------------------------------------------------------ backgrounds
def bg_diamond():
    img = canvas()
    px = img.load()
    hx, hy = HOME
    for y in range(H):
        for x in range(W):
            r = (x - hx) + (hy - y)      # 0 on the 3B foul line, 152 at 1B..2B edge
            l = (hx - x) + (hy - y)      # 0 on the 1B foul line
            fair = r >= 0 and l >= 0
            infield = -10 <= r <= 162 and -10 <= l <= 162
            grass_in = 16 <= r <= 136 and 16 <= l <= 136
            near = any((x - bx) ** 2 + (y - by) ** 2 <= 16 ** 2
                       for bx, by in ((211, 186), (135, 110), (59, 186)))
            dirt = (infield and not grass_in) or near or (x - hx) ** 2 + (y - hy - 4) ** 2 <= 22 ** 2
            if dirt:
                c = "s" if (x * 7 + y * 13) % 23 else "H"
                # banded edge shade on the dirt next to the grass
                if grass_in is False and infield and (r in (17 - 2, 137) or l in (15, 137)):
                    c = "H"
            elif fair:
                c = "G" if ((r + l) // 24) % 2 == 0 or (x + y) % 2 else "G"
                if (x * 5 + y * 11) % 37 == 0:
                    c = "e"
            else:
                c = "e"
                if (x * 3 + y * 7) % 29 == 0:
                    c = "G"
            px[x, y] = rgba(c)
    # mowing bands on the fair grass (palette-only: every other band gets an 'e' dither row)
    for y in range(H):
        for x in range(W):
            r, l = (x - hx) + (hy - y), (hx - x) + (hy - y)
            if px[x, y][:3] == rgba("G")[:3] and ((r + l) // 20) % 2 and (x + y) % 4 == 0 and y % 2 == 0:
                px[x, y] = rgba("e")
    # foul lines (white chalk, 2px staircase) from home outwards
    for y in range(H):
        for x in range(W):
            r, l = (x - hx) + (hy - y), (hx - x) + (hy - y)
            if (l in (0, 1) and r >= 0) or (r in (0, 1) and l >= 0):
                px[x, y] = rgba("W")
    # batter's boxes (chalk outlines) beside home
    for bx in (113, 145):
        ImageDraw.Draw(img).rectangle([bx, 246, bx + 12, 268], outline=rgba("W"))
    return img


def bg_first():
    """1B close-up. Fair (left of the foul line) grass G, foul grass e; dirt around the bag."""
    img = canvas()
    px = img.load()
    bx, by = 135, 172
    for y in range(H):
        for x in range(W):
            fair = x <= FOUL_X[1]
            dirt = ((x - bx) ** 2 + (y - by) ** 2 <= 78 ** 2
                    or (y > by and 92 <= x <= 180)              # home -> 1B basepath (from the bottom)
                    or (x < bx and 140 <= y <= 204))            # 1B -> 2B basepath (to the left)
            if dirt:
                c = "H" if (x * 7 + y * 13) % 31 == 0 else "s"
            else:
                c = "G" if fair else "e"
                if (x * 5 + y * 11) % 41 == 0:
                    c = "e" if fair else "G"
            px[x, y] = rgba(c)
    # banded shadow on the dirt edge (one H ring) for a 16-bit look
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if px[x, y][:3] == rgba("s")[:3]:
                if any(px[x + dx, y + dy][:3] in (rgba("G")[:3], rgba("e")[:3])
                       for dx, dy in ((0, -1), (-1, 0))):
                    px[x, y] = rgba("H")
    rect(img, [FOUL_X[0], 0, FOUL_X[1], H - 1], "W")             # foul line, full height
    rect(img, [FOUL_X[1] + 1, 0, FOUL_X[1] + 1, H - 1], "w")     # 1px chalk shade
    return img


# ------------------------------------------------------------------ bases
def base_diamond(fill, hi, lo, h=6):
    """Top-down base turned 45 deg (as on the diamond), (2h+1) square sprite."""
    n = 2 * h + 1
    img = canvas(n, n)
    px = img.load()
    for y in range(n):
        for x in range(n):
            d = abs(x - h) + abs(y - h)
            if d == h:
                px[x, y] = rgba("K")
            elif d < h:
                c = fill
                if d == h - 1:
                    c = hi if y < h or (y == h and x < h) else lo
                px[x, y] = rgba(c)
    return img


def home_plate(fill="W", hi="W", lo="w"):
    """Pentagon 13x11: flat edge up (toward the pitcher area), point down at the home corner."""
    rows = [
        "KKKKKKKKKKKKK",
        "KWWWWWWWWWWWK",
        "KWWWWWWWWWWwK",
        "KWWWWWWWWWWwK",
        "KWWWWWWWWWWwK",
        "KWWWWWWWWWWwK",
        ".KWWWWWWWWwK.",
        "..KWWWWWWwK..",
        "...KWWWWwK...",
        "....KWwwK....",
        ".....KKK.....",
    ]
    return from_ascii(rows, {"W": PAL[fill], "w": PAL[lo]})


def base_big(fill, hi, lo, s=34):
    """Close-up base, square seen from above with a banded raised edge."""
    img = canvas(s, s)
    rect(img, [0, 0, s - 1, s - 1], "K")
    rect(img, [1, 1, s - 2, s - 2], fill)
    rect(img, [1, 1, s - 2, 2], hi)
    rect(img, [1, 1, 2, s - 2], hi)
    rect(img, [1, s - 4, s - 2, s - 2], lo)
    rect(img, [s - 3, 1, s - 2, s - 2], lo)
    rect(img, [5, 5, s - 6, s - 6], fill)
    for x, y in ((0, 0), (s - 1, 0), (0, s - 1), (s - 1, s - 1)):
        img.load()[x, y] = (0, 0, 0, 0)
    return img


def double_icon():
    """Small upright icon 24x13: white | red bag side by side (answer② under each ball)."""
    img = canvas(24, 13)
    rect(img, [0, 0, 11, 12], "K")
    rect(img, [1, 1, 10, 11], "W")
    rect(img, [1, 10, 10, 11], "w")
    rect(img, [12, 0, 23, 12], "K")
    rect(img, [13, 1, 22, 11], "R")
    rect(img, [13, 10, 22, 11], "r")
    rect(img, [13, 1, 22, 1], "p")
    return img


# ------------------------------------------------------------------ props
def tee():
    """Batting tee with ball, 13x24 (side view). Ball centre (6,4)."""
    return from_ascii([
        "....KKKKK....",
        "...KWWWWwK...",
        "..KWWWWWWwK..",
        "..KWWRWWWwK..",
        "..KWWWRWWwK..",
        "..KwWWWWwwK..",
        "...KwwwwwK...",
        "....KKdKK....",
        ".....KdK.....",
        ".....KdK.....",
        ".....KdK.....",
        ".....KdK.....",
        ".....KdK.....",
        ".....KdK.....",
        ".....KdK.....",
        ".....KdK.....",
        ".....KdK.....",
        "....KddgK....",
        "...KddddgK...",
        ".KKddddddgKK.",
        "KddddddddddgK",
        "KdddddddddddK",
        "KKKKKKKKKKKKK",
        ".............",
    ])


def ball(fill, seam, shade):
    """12x12 ball with two seams."""
    img = canvas(12, 12)
    disc(img, 5, 5, 5, fill, outline=None)
    px = img.load()
    for y in range(12):
        for x in range(12):
            dd = (x - 5) ** 2 + (y - 5) ** 2
            if 16 < dd <= 25 and (x > 6 or y > 6):
                px[x, y] = rgba(shade)
    disc_outline(img, 5, 5, 5)
    for y in range(2, 9):                                      # seams
        px[2 + (y in (2, 8)), y] = rgba(seam)
        px[8 - (y in (2, 8)), y] = rgba(seam)
    px[3, 3] = rgba("W")
    return img


def disc_outline(img, cx, cy, r):
    px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            dd = (x - cx) ** 2 + (y - cy) ** 2
            if r * r < dd <= (r + 1) ** 2 and px[x, y][3] == 0:
                px[x, y] = rgba("K")


def bat():
    """Diagonal bat 28x28, knob bottom-left, barrel top-right."""
    img = canvas(28, 28)
    d = ImageDraw.Draw(img)
    for o, col in ((-2, "K"), (-1, "Y"), (0, "H"), (1, "H"), (2, "K")):
        d.line([24 + o, 1, 9 + o, 16], fill=rgba(col))          # barrel
    for o, col in ((-1, "K"), (0, "H"), (1, "K")):
        d.line([10 + o, 16, 3 + o, 23], fill=rgba(col))         # handle
    for o, col in ((-1, "K"), (0, "d"), (1, "K")):
        d.line([6 + o, 20, 3 + o, 23], fill=rgba(col))          # grip tape
    disc(img, 2, 25, 1, "h", outline="K")                      # knob
    d.line([24, 0, 26, 2], fill=rgba("K"))
    return img


def glove():
    return from_ascii([
        "..KK.KK.KK...",
        ".KHHKHHKHHK..",
        ".KHHKHHKHHKK.",
        ".KHHHHHHHHKHK",
        "KHHHhhhHHHKHK",
        "KHHhhhhhHHHHK",
        "KHHhhhhhHHHK.",
        ".KHHhhhHHHK..",
        ".KHHHHHHHK...",
        "..KHHHHHK....",
        "..KYYYYYK....",
        "...KKKKK.....",
    ])


def bang():
    """Red '!' on a yellow burst, 27x27 (collision warning, nobody falls)."""
    img = canvas(27, 27)
    d = ImageDraw.Draw(img)
    c = 13
    pts = []
    import math
    for i in range(16):
        rr = 13 if i % 2 == 0 else 8
        a = math.pi * 2 * i / 16 - math.pi / 2
        pts.append((round(c + rr * math.cos(a)), round(c + rr * math.sin(a))))
    d.polygon(pts, fill=rgba("y"), outline=rgba("K"))
    rect(img, [11, 5, 15, 15], "R", "K")                       # bar
    rect(img, [12, 6, 12, 14], "p")
    rect(img, [11, 17, 15, 21], "R", "K")                      # dot
    return img


def arrow(direction, col="y", dotted=False, length=24):
    """Arrow sprite pointing 'r' / 'l' / 'u' / 'd'. Shaft 3px with K outline, head 9px wide."""
    L = length
    img = canvas(L, 11)
    for x in range(0, L - 6):
        if dotted and (x // 3) % 2:
            continue
        rect(img, [x, 4, x, 6], col)
        img.putpixel((x, 3), rgba("K"))
        img.putpixel((x, 7), rgba("K"))
    if not dotted:
        rect(img, [0, 3, 0, 7], "K")
    for i in range(6):                                         # head
        x = L - 7 + i
        half = 5 - i
        rect(img, [x, 5 - half, x, 5 + half], col)
        img.putpixel((x, 5 - half - 0), rgba("K")) if half else None
        img.putpixel((x, 5 + half), rgba("K")) if half else None
    img.putpixel((L - 1, 5), rgba("K"))
    rect(img, [L - 7, 0, L - 7, 10], "K")
    return {"r": img, "l": ImageOps.mirror(img),
            "u": img.rotate(90, expand=True), "d": img.rotate(-90, expand=True)}[direction]


def plate(w, h=16, edge="W"):
    """Dark label plate with a coloured 1px frame (engine writes the label on it)."""
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], "K")
    rect(img, [1, 1, w - 2, h - 2], edge)
    rect(img, [2, 2, w - 3, h - 3], "N")
    rect(img, [2, 2, w - 3, 2], "B")
    for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        img.load()[x, y] = (0, 0, 0, 0)
    return img


# ------------------------------------------------------------------ people (20x26, not 누리)
# T/t = team colour / shade. Fielder: green team, cap. Runner: blue team, batting helmet.
FIELDER = {"T": PAL["G"], "t": PAL["e"]}
RUNNER = {"T": PAL["B"], "t": PAL["N"]}

F_FRONT = [
    "....................",
    ".......KKKKKK.......",
    "......KTTTTTTK......",
    ".....KTTTTTTttK.....",
    ".....KTTTTTTTtK.....",
    "....KKKKKKKKKKKK....",
    ".....KhSSSSSShK.....",
    ".....KSKSSSSKSK.....",
    ".....KSKSSSSKSK.....",
    ".....KsSSSSSSsK.....",
    "......KsSSSSsK......",
    ".......KKSSKK.......",
    ".....KKTTTTTTKK.....",
    "....KTTTTTTTTTtK....",
    "...KTKTTTTTTTTKtK...",
    "...KTKTTTTTTTTKtK...",
    "...KSKTTTTTTTTKHHK..",
    "...KKKTTTTTTTTKHhHK.",
    ".....KWWWWWWWWKKKK..",
    ".....KWWWKKWWWK.....",
    ".....KWWwKKWWwK.....",
    ".....KwwwKKwwwK.....",
    ".....KwwwKKwwwK.....",
    "....KddddKKddddK....",
    "....KKKKK..KKKKK....",
    "....................",
]
F_REACH = [  # glove raised up and to the right (to catch a throw)
    "....................",
    "................KK..",
    ".......KKKKKK..KHHK.",
    "......KTTTTTTK.KHhHK",
    ".....KTTTTTTttKKHhHK",
    ".....KTTTTTTTtK.KHK.",
    "....KKKKKKKKKKKKKSK.",
    ".....KhSSSSSShK.KTK.",
    ".....KSKSSSSKSK.KTK.",
    ".....KSKSSSSKSK.KTK.",
    ".....KsSSSSSSsK.KTK.",
    "......KsSSSSsK..KTK.",
    ".......KKSSKK..KtK..",
    ".....KKTTTTTTKKtK...",
    "....KTTTTTTTTTtK....",
    "...KTKTTTTTTTTK.....",
    "...KTKTTTTTTTTK.....",
    "...KSKTTTTTTTTK.....",
    "...KKKTTTTTTTTK.....",
    ".....KWWWWWWWWK.....",
    ".....KWWWKKWWWK.....",
    ".....KwwwKKwwwK.....",
    ".....KwwwKKwwwK.....",
    "....KddddKKddddK....",
    "....KKKKK..KKKKK....",
    "....................",
]
F_THUMB = [  # glove on left hand, right fist with thumb up
    "....................",
    ".......KKKKKK.......",
    "......KTTTTTTK..KK..",
    ".....KTTTTTTttKKSK..",
    ".....KTTTTTTTtKKSKK.",
    "....KKKKKKKKKKKKSSSK",
    ".....KhSSSSSShKKSSsK",
    ".....KSKSSSSKSK.KKK.",
    ".....KSKSSSSKSK.KTK.",
    ".....KsSSSSSSsK.KTK.",
    "......KsSSSSsK..KTK.",
    ".......KKSSKK..KtK..",
    ".....KKTTTTTTKKtK...",
    "....KTTTTTTTTTtK....",
    "..KKKTTTTTTTTTK.....",
    ".KHHKKTTTTTTTTK.....",
    "KHhHHKTTTTTTTTK.....",
    "KHhHHKTTTTTTTTK.....",
    ".KHHKKTTTTTTTTK.....",
    "..KK.KWWWWWWWWK.....",
    ".....KWWWKKWWWK.....",
    ".....KwwwKKwwwK.....",
    ".....KwwwKKwwwK.....",
    "....KddddKKddddK....",
    "....KKKKK..KKKKK....",
    "....................",
]
R_FRONT = [
    "....................",
    "......KKKKKKK.......",
    ".....KTTWTTTTK......",
    "....KTTWTTTTTtK.....",
    "....KTTTTTTTTtK.....",
    "....KTKKKKKKKtK.....",
    "....KtKSSSSSKtK.....",
    "....KtSKSSSKSKK.....",
    ".....KSKSSSKSK......",
    ".....KsSSSSSsK......",
    "......KsSSSsK.......",
    ".......KKSKK........",
    ".....KKTTTTTKK......",
    "....KTTTTTTTTtK.....",
    "...KTKTTTTTTKtK.....",
    "...KTKTTTTTTKtK.....",
    "...KSKTTTTTTKSK.....",
    "...KKKTTTTTTKKK.....",
    ".....KddddddddK.....",
    ".....KdddKKdddK.....",
    ".....KdddKKdddK.....",
    ".....KdddKKdddK.....",
    ".....KWWWKKWWWK.....",
    "....KKKKKKKKKKKK....",
    "....................",
    "....................",
]
R_RUN = [  # running right (side), helmet flap at the back
    "....................",
    ".......KKKKKK.......",
    "......KTTWTTTK......",
    ".....KTTWTTTTTK.....",
    ".....KTTTTTTTTKKK...",
    ".....KtTTTKKKKKKKK..",
    ".....KtTKSSSSSK.....",
    ".....KtTKSSSKSK.....",
    "......KKSSSSSSK.....",
    ".......KsSSSSK......",
    "........KKSSK.......",
    "......KKTTTTTK......",
    ".....KTTTTTTTTKKK...",
    "....KtTTTTTTTTTSSK..",
    "...KtKKTTTTTKKKKK...",
    "..KSK.KTTTTTK.......",
    "..KK..KTTTTtK.......",
    "......KddddddK......",
    ".....KddddKddddK....",
    "....KdddK..KdddK....",
    "...KdddK....KddK....",
    "..KddK.......KddK...",
    "..KWWK.......KWWWK..",
    "..KKKK.......KKKKK..",
    "....................",
    "....................",
]
R_BACK = [  # running away from the viewer (up the screen)
    "....................",
    "......KKKKKKK.......",
    ".....KTTTTTTTK......",
    "....KTTTTTTTTtK.....",
    "....KTTTTTTTTtK.....",
    "....KtTTTTTTTtK.....",
    "....KtTTTTTTTtK.....",
    "....KKtttttttKK.....",
    ".....KhhhhhhhK......",
    "......KsSSSsK.......",
    ".......KKKKK........",
    ".....KKTTTTTKK......",
    "...KKTTTTTTTTtKK....",
    "..KSKTTTTTTTTKtSK...",
    "..KKKTTTTTTTTK.KK...",
    ".....KTTTTTTtK......",
    ".....KTTTTTTtK......",
    ".....KddddddddK.....",
    ".....KdddKKdddK.....",
    ".....KdddK.KddK.....",
    ".....KddK..KdddK....",
    ".....KWWK..KdddK....",
    ".....KKKK..KWWWK....",
    "...........KKKKK....",
    "....................",
    "....................",
]
R_THUMB = [
    "....................",
    "......KKKKKKK.......",
    ".....KTTWTTTTK..KK..",
    "....KTTWTTTTTtKKSK..",
    "....KTTTTTTTTtKKSKK.",
    "....KTKKKKKKKtKSSSSK",
    "....KtKSSSSSKtKSSssK",
    "....KtSKSSSKSKKKKKK.",
    ".....KSKSSSKSK.KTK..",
    ".....KsSSSSSsK.KTK..",
    "......KsSSSsK..KTK..",
    ".......KKSKK..KtK...",
    ".....KKTTTTTKKtK....",
    "....KTTTTTTTTtK.....",
    "...KTKTTTTTTKK......",
    "...KTKTTTTTTK.......",
    "...KSKTTTTTTK.......",
    "...KKKTTTTTTK.......",
    ".....KddddddddK.....",
    ".....KdddKKdddK.....",
    ".....KdddKKdddK.....",
    ".....KdddKKdddK.....",
    ".....KWWWKKWWWK.....",
    "....KKKKKKKKKKKK....",
    "....................",
    "....................",
]


if __name__ == "__main__":
    out = {
        "bg_diamond.png": bg_diamond(), "bg_first.png": bg_first(),
        "base_w.png": base_diamond("W", "W", "w"), "base_r.png": base_diamond("R", "p", "r"),
        "base_grey.png": base_diamond("w", "w", "g"),
        "home.png": home_plate(), "home_grey.png": home_plate("g", "g", "d"),
        "base_w_big.png": base_big("W", "W", "w"), "base_r_big.png": base_big("R", "p", "r"),
        "double_icon.png": double_icon(),
        "tee.png": tee(), "ball_tee.png": ball("W", "R", "w"), "ball_soft.png": ball("y", "R", "o"),
        "ball_base.png": ball("W", "R", "w"), "bat.png": bat(), "bat_l.png": ImageOps.mirror(bat()),
        "glove.png": glove(), "bang.png": bang(),
        "arrow_r.png": arrow("r"), "arrow_l.png": arrow("l"), "arrow_u.png": arrow("u"), "arrow_d.png": arrow("d"),
        "arrow_dot_r.png": arrow("r", "W", True, 36), "arrow_dot_u.png": arrow("u", "W", True, 36),
        "arrow_dot_l.png": arrow("l", "W", True, 36),
        "chip.png": plate(15, 15), "chip_y.png": plate(15, 15, "y"),
        "plate_s.png": plate(40), "plate_m.png": plate(72), "plate_l.png": plate(128), "plate_y.png": plate(72, 16, "y"),
    }
    for name, rows, pal in (("fielder", F_FRONT, FIELDER), ("fielder_reach", F_REACH, FIELDER),
                            ("fielder_thumb", F_THUMB, FIELDER), ("runner", R_FRONT, RUNNER),
                            ("runner_run", R_RUN, RUNNER), ("runner_back", R_BACK, RUNNER),
                            ("runner_thumb", R_THUMB, RUNNER)):
        img = from_ascii(rows, pal)
        out[f"{name}.png"] = img
        if name in ("fielder_reach", "fielder_thumb", "runner_run", "runner_thumb"):
            out[f"{name}_l.png"] = ImageOps.mirror(img)            # pixel-exact facing copy
    # self-check: every opaque pixel is a brand colour; foul-line geometry is as documented
    brand = {rgba(v)[:3] for v in PAL.values()}
    for name, img in out.items():
        bad = {p[:3] for _, p in img.getcolors(1 << 16) if p[3] and p[:3] not in brand}
        assert not bad, (name, list(bad)[:3])
    d = out["bg_diamond.png"]
    assert d.getpixel((211, 186))[:3] == rgba("W")[:3]                     # 1B corner on the right foul line
    wx, wy = DIAMOND["b1w"]; rx, ry = DIAMOND["b1r"]
    assert wx + wy + 6 < 396 and rx + ry - 6 > 397                         # white fair side, red foul side
    assert BIG_W[0] + 17 < FOUL_X[0] and BIG_R[0] - 17 > FOUL_X[1]
    for name, img in out.items():
        save(img, A / name)
        print(f"{name} {img.width}x{img.height}")
