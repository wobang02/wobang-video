"""Episode art: 조선 시대에도 출산휴가가 있었다고?  ->  assets/*.png (1x, brand palette only).
Run: python public/episodes/joseon-maternity-leave/art.py

People are plain working clothes (관청 노비): W/w cotton, H/h brown skirt, W head cloth, straw shoes (Y).
Faceless 16-wide silhouettes; no chains, no punishment, no yangban silk.
No text or digits are baked in: 관청 / 1426 / 1430 / 1434 / 7일 / +100일 / 산전 한 달 / 남편 30일 are engine text
(W or y) on plate_*.png. The gate signboard on bg_yard is a blank N plate at x 111..158, y 167..178.

Sizes (1x) and suggested placement (ground = FLOOR y=262; feet rows are the sprite's last row):
- bg_yard.png 270x480: 관청 마당 (sky bands, tiled wall, wooden gate centre x=135, dirt yard from y=262).
- bg_room.png / bg_room_gray.png 270x480: inside a thatched house (earth wall, hanji window, oiled floor from y=262).
  Gray = the "엄마 혼자" 0.5s beat of explain⑤; cut to bg_room.png when the husband enters.
- bg_dark.png 270x480: timeline backdrop (explain ①②④).
- mom_idle / mom_walk_1 / mom_walk_2 16x24, mom_baby 16x24 (standing, baby in arms).
- mom_jar_walk_1/2 16x29 (물동이 on head, basics), mom_preg_jar_walk_1/2 16x29 and mom_preg_jar_hold 16x29
  (explain③: stops and holds her belly). Jar sprites: place top at FLOOR-29.
- mom_sit_baby 16x15 (sitting, baby in arms), mom_lying / mom_lying_gray 34x14 (on a yo, under a blanket, head left).
- husband_idle / husband_walk_1 / husband_walk_2 16x24, husband_broom 20x24 (works outside the gate),
  husband_sit_care 16x17 (kneels, holds a soup bowl toward the mother on his LEFT: put him right of mom_lying).
- baby.png 8x8 swaddled (timeline centre icon, set down on the ground in basics).
- cal.png 10x10 (white paper, red top band), cal_flip.png 10x10 (page lifting = flip frame),
  cal_stack_1/2/3.png 10x10 / 10x26 / 10x54 (twist①: swap 1->2->3, bottom-aligned).
- hut.png 64x50 thatched hut, open doorway (x 24..39, y 30..47); hut_rest.png = same with mom_sit_baby inside.
- house_icon.png 20x16 far-away hut; path_dots.png 100x3 dotted road (explain③, between mom and house_icon).
- tl_axis.png 240x7: timeline axis, centre tick at sprite x=120 (birth). Place at (15,247) -> birth x=135, centre y=250.
- bar_100.png 100x8 (y), bar_month_dash.png 30x8 (c dashed = 1430 proposal), bar_month.png 30x8 (c solid = 1434 law),
  bar_30.png 30x8 (G, husband row). 1px = 1 day: bar_100 left edge at birth x, bar_month RIGHT edge at birth x.
  Grow them with a left->right (or right->left) clip. Swap bar_month_dash -> bar_month at explain④.
- heart.png 9x8, exclaim.png 5x10, dots_bubble.png 22x15 ('…' bubble, tail bottom-left), check.png 10x10.
- plate_small.png 90x16, plate_wide.png 170x16, panel.png 230x84: dark N backings for engine text.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"
FLOOR = 262


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour)."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


def bands(img, spec):
    """Flat palette bands [(y0, y1, key)] with a 1px checkerboard seam -> 16-bit banded gradient."""
    px = img.load()
    for y0, y1, c in spec:
        rect(img, [0, y0, img.width - 1, y1 - 1], c)
    for y, _, c in spec[1:]:
        for x in range(0, img.width, 2):
            px[x + (y // 2) % 2, y - 1] = rgba(c)
    return img


def swap(rows, changes):
    rows = list(rows)
    for i, r in changes.items():
        rows[i] = r
    return rows


GRAYS = "KdgwW"


def gray(img):
    """Same picture in the K/d/g/w/W ramp (by luminance) for the lonely 'colour drained' beat."""
    out = img.copy()
    px = out.load()
    lum = {k: sum(rgba(k)[:3]) for k in GRAYS}
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, a = px[x, y]
            if a:
                k = min(GRAYS, key=lambda k: abs(lum[k] - (r + g + b)))
                px[x, y] = rgba(k)
    return out


# ------------------------------------------------------------ people (16x24, faceless)
MOM = [
    "................",
    "................",
    ".....KKKKKK.....",
    "....KWWWWWWK....",
    "...KWWWWWWWWK...",
    "...KHwwwwwwHK...",
    "...KHSSSSSSHK...",
    "...KHSSSSSSHK...",
    "...KHsSSSSsHK...",
    "....KKSSSSKK....",
    "...KWWWWWWWWK...",
    "..KWWWWHHWWWWK..",
    "..KWWWWWHWWWWK..",
    "..KwWWWWWWWWwK..",
    "..KSKwwwwwwKSK..",
    "..KKHHHHHHHHKK..",
    "...KHHHHHHHHK...",
    "...KHHHHHHHHK...",
    "..KHHHHhHHHHHK..",
    "..KHHHHhHHHHHK..",
    "..KhHHHhHHHHhK..",
    "..KhhhhhhhhhhK..",
    "...KYYK..KYYK...",
    "...KKKK..KKKK...",
]
MOM_WALK = swap(MOM, {
    20: "..KhHHHhHHHHhK..",
    21: "..KhhhhhhhhhhK..",
    22: "..KYYK....KYYK..",
    23: "..KKKK....KKKK..",
})
MOM_WALK2 = swap(MOM, {22: "....KYYKKYYK....", 23: "....KKKKKKKK...."})
# pregnant: high skirt rounds out in front (shorter jeogori, wider middle)
PREG = {
    13: "..KSKwwwwwwKSK..",
    14: "..KKHHHHHHHHKK..",
    15: "..KHHHHHHHHHHK..",
    16: ".KHHHHHHHHHHHHK.",
    17: ".KHHHHHHHHHHHhK.",
    18: "..KHHHHhHHHHhK..",
}
PREG_HOLD = {**PREG,
             13: "..KWWWWWWWWWWK..",
             14: "..KKWSSSSSSWKK..",
             15: "..KHHKSSSSKHHK.."}

HUSB = [
    "................",
    ".....KKKKKK.....",
    "....KhhhhhhK....",
    "...KWWWWWWWWK...",
    "...KwwwwwwwwK...",
    "...KSSSSSSSSK...",
    "...KSSSSSSSSK...",
    "...KsSSSSSSsK...",
    "....KKSSSSKK....",
    "...KWWWWWWWWK...",
    "..KWWWWHHWWWWK..",
    ".KWWWWWHWWWWWWK.",
    ".KWKwWWWWWWwKWK.",
    ".KSKWWWWWWWWKSK.",
    ".KKKHHHHHHHHKKK.",
    "...KWWWWWWWWK...",
    "...KWWWWWWWWK...",
    "..KWWWWKKWWWWK..",
    "..KwWWWKKWWWwK..",
    "..KwwwK..KwwwK..",
    "...KHK....KHK...",
    "..KWWK....KWWK..",
    "..KYYYK..KYYYK..",
    "..KKKKK..KKKKK..",
]
HUSB_WALK = swap(HUSB, {
    17: "..KWWWWKKWWWWK..",
    18: "..KwWWK..KWWwK..",
    19: ".KwwwK....KwwwK.",
    20: ".KHHK......KHHK.",
    21: ".KWWK......KWWK.",
    22: "KYYYK......KYYK.",
    23: "KKKKK......KKKK.",
})

BABY = [
    "..KKKK..",
    ".KbbbbK.",
    "KbSSSSbK",
    "KbSsSSbK",
    "KbbbbbbK",
    "KBbbbbBK",
    ".KBBBBK.",
    "..KKKK..",
]

JAR = [
    "..KKKKKK..",
    ".KHHHHHHK.",
    "KHYHHHHHhK",
    "KHHHHHHHhK",
    "KhHHHHHHhK",
    ".KhhhhhhK.",
    "..KKKKKK..",
]


def person(rows):
    return from_ascii(rows)


def with_baby(base_rows):
    img = person(base_rows)
    img.alpha_composite(from_ascii(BABY), (4, 10))
    return img


def with_jar(rows):
    img = canvas(16, 29)
    img.alpha_composite(person(rows), (0, 5))
    img.alpha_composite(from_ascii(JAR), (3, 0))
    return img


def mom_sit_baby():
    """Sitting on the floor (skirt spread), baby in arms. 16x17."""
    rows = MOM[2:15] + [
        ".KHHHHHHHHHHHHK.",
        ".KKKKKKKKKKKKKK.",
    ]
    rows[12] = "..KHHHHHHHHHHK.."
    img = from_ascii(rows)
    img.alpha_composite(from_ascii(BABY), (4, 8))
    return img


def husband_sit_care():
    """Kneeling, holding a soup bowl out to the left (toward the mother). 16x17."""
    rows = HUSB[1:12] + [
        ".KWKwWWWWWWwKWK.",
        "..KKHHHHHHHHKK..",
        ".KWWWWWWWWWWWWK.",
        ".KwWWWWWWWWWWwK.",
        ".KwwwwwwwwwwwwK.",
        ".KKKKKKKKKKKKKK.",
    ]
    img = from_ascii(rows)
    bowl = from_ascii([
        "KKKKKKK",
        "KWWWWWK",
        "KwWWWwK",
        ".KwwwK.",
        "..KKK..",
    ])
    img.alpha_composite(bowl, (0, 9))
    img.putpixel((1, 9), rgba("e"))  # a little seaweed soup showing
    img.putpixel((3, 9), rgba("G"))
    return img


def husband_broom():
    img = canvas(20, 24)
    img.alpha_composite(person(HUSB), (0, 0))
    px = img.load()
    for i, y in enumerate(range(6, 19)):  # handle from shoulder height down-right
        px[15 + i // 5, y] = rgba("H")
    for y in range(19, 23):
        for x in range(15, 20):
            if (x + y) % 2 == 0 or y > 20:
                px[x, y] = rgba("Y")
    outline(img)
    px[14, 13] = rgba("S")  # hand on the handle
    return img


def mom_lying(grey=False):
    """34x14: yo mattress (W/w), pillow (R/r) left, head S, blanket (b/B) over the body."""
    img = canvas(34, 14)
    rect(img, [0, 9, 33, 13], "W", "K")
    rect(img, [1, 12, 32, 12], "w")
    rect(img, [1, 4, 7, 9], "r", "K")
    rect(img, [2, 5, 6, 5], "R")
    rect(img, [5, 1, 11, 7], "S", "K")
    rect(img, [5, 1, 11, 2], "W", "K")  # head cloth
    rect(img, [6, 6, 10, 6], "s")
    rect(img, [11, 3, 32, 10], "b", "K")
    rect(img, [12, 4, 31, 4], "c")
    rect(img, [12, 9, 31, 9], "B")
    rect(img, [11, 3, 14, 10], "W", "K")  # folded blanket edge at the chest
    return gray(img) if grey else img


# ------------------------------------------------------------ objects
def cal(flip=False):
    rows = [
        "KKKKKKKKKK",
        "KRRRRRRRRK",
        "KrKrrrrKrK",
        "KWWWWWWWWK",
        "KWwWwWwWWK",
        "KWWWWWWWWK",
        "KWwWwWwWWK",
        "KWWWWWWWWK",
        "KwwwwwwwwK",
        "KKKKKKKKKK",
    ]
    if flip:  # bottom page corner curling up
        rows[6] = "KWwWwWwKKK"
        rows[7] = "KWWWWWKWWK"
        rows[8] = "KwwwwKWWK."
        rows[9] = "KKKKKKKK.."
    return from_ascii(rows)


def cal_stack(n):
    img = canvas(10, 10 + 4 * (n - 1))
    for i in range(n):
        img.alpha_composite(cal(), (0, 4 * (n - 1 - i)))
    return img


def hut(rest=False):
    """64x50 thatched hut, open doorway."""
    img = canvas(64, 50)
    px = img.load()
    # walls
    rect(img, [6, 24, 57, 48], "S", "K")
    rect(img, [7, 44, 56, 47], "s")
    for x in (6, 23, 40, 57):
        rect(img, [x, 24, x + 1, 48], "H")
    rect(img, [4, 47, 59, 49], "w", "K")  # stone base
    # doorway
    rect(img, [24, 30, 39, 47], "d", "K")
    rect(img, [25, 31, 38, 32], "K")
    # small window
    rect(img, [45, 30, 52, 37], "W", "K")
    rect(img, [48, 30, 48, 37], "H")
    # thatched roof: rounded mound
    for y in range(0, 27):
        half = int(30 * (1 - ((26 - y) / 27) ** 2) ** 0.5) + 2
        for x in range(32 - half, 32 + half):
            if 0 <= x < 64:
                px[x, y] = rgba("Y" if y < 12 else "o" if y > 21 else "Y")
    for y in (8, 15, 21):
        for x in range(64):
            if px[x, y][3] and (x + y) % 3:
                px[x, y] = rgba("o" if y < 21 else "H")
    for x in range(64):  # rope net over the thatch
        for y in range(27):
            if px[x, y][3] and (x - y) % 11 == 0:
                px[x, y] = rgba("H")
    outline(img)
    if rest:
        img.alpha_composite(mom_sit_baby(), (24, 31))
    return img


def house_icon():
    return from_ascii([
        "......KKKKKKKK......",
        "....KKYYYYYYYYKK....",
        "...KYYHYYYYHYYYYK...",
        "..KYYYYYYHYYYYYYYK..",
        ".KoYYYYYYYYYYHYYYoK.",
        ".KooooooooooooooooK.",
        "..KKKKKKKKKKKKKKKK..",
        "...KSSSSSSSSSSSSK...",
        "...KSKKKKSSSSSSSK...",
        "...KSKddKSSKKKSSK...",
        "...KSKddKSSKWKSSK...",
        "...KSKddKSSKKKSSK...",
        "...KsKddKsssssssK...",
        "..KwwwwwwwwwwwwwwK..",
        "..KKKKKKKKKKKKKKKK..",
        "....................",
    ])


def path_dots():
    img = canvas(100, 3)
    for x in range(0, 100, 6):
        rect(img, [x, 0, x + 2, 2], "K")
        rect(img, [x + 1, 1, x + 1, 1], "Y")
    return img


def tl_axis():
    img = canvas(240, 7)
    rect(img, [0, 2, 239, 4], "w", "K")
    rect(img, [1, 3, 238, 3], "W")
    rect(img, [118, 0, 121, 6], "W", "K")
    return img


def bar(w, fill, shade, dashed=False):
    img = canvas(w, 8)
    if dashed:  # proposal only: dashed rim, no fill
        px = img.load()
        for x in range(w):
            if x % 4 < 2:
                px[x, 0] = px[x, 7] = rgba(fill)
        for y in range(8):
            if y % 4 < 2:
                px[0, y] = px[w - 1, y] = rgba(fill)
        return img
    rect(img, [0, 0, w - 1, 7], fill, "K")
    rect(img, [1, 1, w - 2, 1], "W")
    rect(img, [1, 6, w - 2, 6], shade)
    return img


HEART = [
    ".KK...KK.",
    "KRRK.KRRK",
    "KRWRKRRrK",
    "KRRRRRRrK",
    ".KRRRRrK.",
    "..KRRrK..",
    "...KrK...",
    "....K....",
]
EXCLAIM = [
    "KKKKK",
    "KyyyK",
    "KyyyK",
    "KyyyK",
    "KyyyK",
    ".KyK.",
    ".KKK.",
    "KKKKK",
    "KyyyK",
    "KKKKK",
]
CHECK = [
    "KKKKKKKKKK",
    "KWWWWWWWGK",
    "KWWWWWWGGK",
    "KWWWWWGGWK",
    "KGWWWGGWWK",
    "KGGWGGWWWK",
    "KWGGGWWWWK",
    "KWWGWWWWWK",
    "KwwwwwwwwK",
    "KKKKKKKKKK",
]


def dots_bubble():
    img = canvas(22, 15)
    rect(img, [0, 0, 21, 10], "W", "K")
    for p in ((0, 0), (21, 0), (0, 10), (21, 10)):
        img.putpixel(p, (0, 0, 0, 0))
    rect(img, [1, 9, 20, 9], "w")
    for x in (5, 10, 15):
        rect(img, [x, 4, x + 1, 5], "K")
    img.alpha_composite(from_ascii(["KWWK", "KWK.", "KK..", "K..."]), (3, 10))
    img.putpixel((4, 10), rgba("W"))
    return img


def plate(w, h=16):
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], "N", "K")
    rect(img, [1, 1, w - 2, 1], "B")
    rect(img, [1, h - 2, w - 2, h - 2], "K")
    return img


def panel():
    img = plate(230, 84)
    rect(img, [2, 2, 227, 81], None, "w")
    for p in ((0, 0), (229, 0), (0, 83), (229, 83)):
        img.putpixel(p, (0, 0, 0, 0))
    return img


# ------------------------------------------------------------ backgrounds (270x480)
def tiled_roof(img, x0, x1, y0, rows=3):
    """Giwa roof strip: K ridge, d/g alternating tile columns, rows deep, slight flared ends."""
    rect(img, [x0, y0, x1, y0 + 2], "K")
    for r in range(rows):
        y = y0 + 3 + r * 4
        rect(img, [x0 - r - 1, y, x1 + r + 1, y + 3], "d")
        for x in range(x0 - r - 1, x1 + r + 2, 4):
            rect(img, [x, y, x + 1, y + 3], "g")
        rect(img, [x0 - r - 1, y + 3, x1 + r + 1, y + 3], "K")


def bg_yard():
    img = bands(canvas(), [(0, 60, "b"), (60, 110, "c"), (110, 170, "W")])
    px = img.load()
    # distant hills
    for x in range(W):
        top = 150 + int(10 * abs(((x / 70) % 2) - 1))
        rect(img, [x, top, x, 199], "e")
        if (x // 3) % 2 == 0:
            px[x, top] = rgba("G")
    # main hall roof peeking behind the wall (left)
    tiled_roof(img, 10, 86, 150, rows=4)
    rect(img, [14, 170, 82, 199], "H")
    for x in range(18, 82, 12):
        rect(img, [x, 170, x + 1, 199], "h")
    # wall: tiled cap + earth/stone body
    tiled_roof(img, 0, W - 1, 186, rows=2)
    rect(img, [0, 197, W - 1, FLOOR - 1], "S")
    for y in range(203, FLOOR - 4, 10):
        rect(img, [0, y, W - 1, y], "s")
        for x in range((y // 10 % 2) * 11, W, 22):
            rect(img, [x, y + 1, x + 9, y + 7], "w", "s")
    rect(img, [0, FLOOR - 4, W - 1, FLOOR - 1], "s")
    # gate: roof, posts, two plank doors, blank signboard
    tiled_roof(img, 98, 171, 150, rows=3)
    rect(img, [101, 165, 168, FLOOR - 1], "h")
    rect(img, [101, 165, 106, FLOOR - 1], "H", "K")
    rect(img, [163, 165, 168, FLOOR - 1], "H", "K")
    rect(img, [107, 180, 162, FLOOR - 1], "H", "K")
    rect(img, [134, 180, 135, FLOOR - 1], "K")
    for x in range(112, 162, 6):
        if x not in (130, 136):
            rect(img, [x, 181, x, FLOOR - 2], "h")
    for y in (195, 225):
        rect(img, [108, y, 161, y + 1], "h")
        for x in range(110, 162, 8):
            px[x, y] = rgba("Y")
    rect(img, [129, 215, 132, 217], "K")
    rect(img, [137, 215, 140, 217], "K")
    rect(img, [110, 166, 159, 179], "K")
    rect(img, [111, 167, 158, 178], "N")
    rect(img, [111, 167, 158, 167], "B")
    # yard: banded dirt
    rect(img, [0, FLOOR, W - 1, FLOOR], "K")
    for y0, y1, c in ((FLOOR + 1, FLOOR + 28, "s"), (FLOOR + 28, FLOOR + 90, "H"), (FLOOR + 90, H, "h")):
        rect(img, [0, y0, W - 1, y1 - 1], c)
        for x in range(0, W, 2):
            px[x + (y0 // 2) % 2, y0] = rgba(c) if y0 == FLOOR + 1 else px[x + (y0 // 2) % 2, y0 - 2]
    for i in range(40):  # pebbles
        x, y = (i * 53) % W, FLOOR + 6 + (i * 29) % 160
        px[x, y] = rgba("w" if y < FLOOR + 28 else "s")
    return img


def bg_room():
    img = canvas(fill="S")
    px = img.load()
    rect(img, [0, 0, W - 1, 60], "H")  # ceiling beam
    rect(img, [0, 60, W - 1, 61], "K")
    rect(img, [0, 62, W - 1, 63], "h")
    for y in range(80, FLOOR - 20, 26):  # earth wall texture: short s strokes
        for x in range((y // 26 % 2) * 17, W, 34):
            rect(img, [x, y, x + 6, y], "s")
    for x in (0, 266):
        rect(img, [x, 62, x + 3, FLOOR], "H", "K")
    # hanji window with lattice
    x0, y0, x1, y1 = 90, 90, 180, 170
    rect(img, [x0 - 3, y0 - 3, x1 + 3, y1 + 3], "H", "K")
    rect(img, [x0, y0, x1, y1], "W", "K")
    for x in range(x0 + 15, x1, 15):
        rect(img, [x, y0, x, y1], "H")
    for y in range(y0 + 16, y1, 16):
        rect(img, [x0, y, x1, y], "H")
    rect(img, [x0 + 1, y1 - 1, x1 - 1, y1 - 1], "w")
    # wall base strip
    rect(img, [0, FLOOR - 8, W - 1, FLOOR - 1], "s")
    rect(img, [0, FLOOR - 8, W - 1, FLOOR - 8], "H")
    # oiled-paper floor (jangpan): Y/o squares
    rect(img, [0, FLOOR, W - 1, FLOOR], "K")
    rect(img, [0, FLOOR + 1, W - 1, H - 1], "Y")
    for y in range(FLOOR + 1, H, 24):
        rect(img, [0, y, W - 1, y], "o")
        for x in range((y // 24 % 2) * 22, W, 44):
            rect(img, [x, y, x, y + 23], "o")
    return img


def bg_dark():
    img = canvas(fill="K")
    rect(img, [0, 380, W - 1, 429], "d")
    rect(img, [0, 430, W - 1, H - 1], "N")
    return img


if __name__ == "__main__":
    room = bg_room()
    out = {
        "bg_yard.png": bg_yard(), "bg_room.png": room, "bg_room_gray.png": gray(room), "bg_dark.png": bg_dark(),
        "mom_idle.png": person(MOM), "mom_walk_1.png": person(MOM_WALK), "mom_walk_2.png": person(MOM_WALK2),
        "mom_baby.png": with_baby(MOM),
        "mom_jar_walk_1.png": with_jar(MOM_WALK), "mom_jar_walk_2.png": with_jar(MOM_WALK2),
        "mom_preg_jar_walk_1.png": with_jar(swap(MOM_WALK, PREG)),
        "mom_preg_jar_walk_2.png": with_jar(swap(MOM_WALK2, PREG)),
        "mom_preg_jar_hold.png": with_jar(swap(MOM, PREG_HOLD)),
        "mom_sit_baby.png": mom_sit_baby(), "mom_lying.png": mom_lying(), "mom_lying_gray.png": mom_lying(True),
        "husband_idle.png": person(HUSB), "husband_walk_1.png": person(HUSB_WALK),
        "husband_walk_2.png": person(swap(HUSB, {22: "...KYYYKKYYYK...", 21: "...KWWKKKWWK...."})),
        "husband_broom.png": husband_broom(), "husband_sit_care.png": husband_sit_care(),
        "baby.png": from_ascii(BABY),
        "cal.png": cal(), "cal_flip.png": cal(True),
        "cal_stack_1.png": cal_stack(1), "cal_stack_2.png": cal_stack(5), "cal_stack_3.png": cal_stack(12),
        "hut.png": hut(), "hut_rest.png": hut(True), "house_icon.png": house_icon(), "path_dots.png": path_dots(),
        "tl_axis.png": tl_axis(),
        "bar_100.png": bar(100, "y", "o"), "bar_month.png": bar(30, "c", "b"),
        "bar_month_dash.png": bar(30, "c", "b", dashed=True), "bar_30.png": bar(30, "G", "e"),
        "heart.png": from_ascii(HEART), "exclaim.png": from_ascii(EXCLAIM), "check.png": from_ascii(CHECK),
        "dots_bubble.png": dots_bubble(),
        "plate_small.png": plate(90), "plate_wide.png": plate(170), "panel.png": panel(),
    }
    # self-checks: sizes the animator relies on, day-scale bars, palette-only, no AA
    assert out["bar_100.png"].width == 100 and out["bar_30.png"].width == out["bar_month.png"].width == 30
    assert out["tl_axis.png"].getpixel((120, 0)) != (0, 0, 0, 0)
    for k in ("mom_idle", "husband_idle", "mom_baby", "husband_walk_1"):
        assert out[k + ".png"].size == (16, 24), k
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert not bad, (name, bad)
        assert {c[3] for _, c in img.getcolors(1 << 16)} <= {0, 255}, name
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
