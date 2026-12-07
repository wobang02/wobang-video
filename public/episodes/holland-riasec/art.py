"""Episode art: 내 성격에 맞는 직업, 정말 따로 있을까? (홀랜드 RIASEC)  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/holland-riasec/art.py

No letters, initials or words are baked into any image (R I A S E C, 현실형, 만들기, SAE, 진로 활동 ... are all
engine text, white or yellow, size >= 12). Panels meant to carry text are dark (N/K/d) so white text reads.
All sprites are padded to even width/height so `translate(-50%,-50%)` lands on whole pixels.

Hexagon geometry (hex_*.png, edge_*.png, diag_*.png are all HEX_SIZE and share the same centre):
  place every hex overlay at the same (x, y) = HEX_AT -> vertices on canvas are VERTS (printed at run time):
  R top, I upper-right, A lower-right, S bottom, E lower-left, C upper-left (clockwise R-I-A-S-E-C).
  Neighbours: R-I, I-A, A-S, S-E, E-C, C-R.  Opposites (dashed diagonals): R-S, I-E, A-C.
  node_*.png (28x28) are centred on a vertex; node_empty.png is the blank slot for basics.
Type colours: R orange, I blue, A purple, S magenta, E red, C green (node_/plate_/chip_ share them).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, disc, from_ascii, save, rgba  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

A = HERE / "assets"

BOARD = (6, 46, 263, 270)    # outer frame box of the cork board in bg_corkboard.png
FLOOR_Y = 282                # floor line: Nuri (scale 2) centre y ~ 258 puts feet on it
TAG = (14, 54, 79, 69)       # dark tag plate baked into the board (engine writes 진로 활동, size 12, centre below)
HEX_R = 70                   # vertex radius
HEX_SIZE = (136, 154)
HEX_C = (68, 77)             # hex centre inside the hex images
HEX_AT = (135, 165)          # recommended canvas position of the hex images
TYPES = "RIASEC"
# fill, highlight, shade
TC = {"R": ("o", "Y", "r"), "I": ("B", "b", "N"), "A": ("P", "w", "d"),
      "S": ("p", "R", "r"), "E": ("R", "o", "r"), "C": ("G", "c", "e")}


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


def outlined(img, color="K"):
    """Add a 1px 4-neighbour outline around every opaque pixel (canvas grows by 1px each side)."""
    out = canvas(img.width + 2, img.height + 2)
    out.alpha_composite(img, (1, 1))
    src, px = out.copy().load(), out.load()
    for y in range(out.height):
        for x in range(out.width):
            if not src[x, y][3] and any(0 <= x + dx < out.width and 0 <= y + dy < out.height and src[x + dx, y + dy][3]
                                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                px[x, y] = rgba(color)
    return out


def outline_in(img, color="K"):
    """Same as outlined() but keeps the canvas size (draw with a 1px margin)."""
    return outlined(img, color).crop((1, 1, img.width + 1, img.height + 1))


def even(img):
    """Pad right/bottom to even dimensions."""
    w, h = img.width + img.width % 2, img.height + img.height % 2
    if (w, h) == img.size:
        return img
    out = canvas(w, h)
    out.alpha_composite(img)
    return out


def disc_k(img, cx, cy, r, color):
    """Filled disc with a clean 1px K outline (no single-pixel spikes at the cardinal points)."""
    lay = canvas(img.width, img.height)
    px = lay.load()
    for y in range(max(0, cy - r), min(img.height, cy + r + 1)):
        for x in range(max(0, cx - r), min(img.width, cx + r + 1)):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + r * 0.8:
                px[x, y] = rgba(color)
    img.alpha_composite(outline_in(lay))
    return img


def sprite(rows, pal=None):
    return outlined(from_ascii(rows, pal))


def comp(size, *parts):
    img = canvas(*size)
    for part, xy in parts:
        img.alpha_composite(part, xy)
    return img


# ------------------------------------------------------------ hexagon geometry
def hex_pts(r=HEX_R, c=HEX_C):
    import math
    pts = []
    for i in range(6):
        a = math.radians(-90 + 60 * i)
        pts.append((c[0] + round(r * math.cos(a)), c[1] + round(r * math.sin(a))))
    return pts


VERTS = {t: (HEX_AT[0] - HEX_C[0] + x, HEX_AT[1] - HEX_C[1] + y) for t, (x, y) in zip(TYPES, hex_pts())}


def hex_lines(pairs, color, width, r=HEX_R, size=HEX_SIZE, c=HEX_C, joints=True):
    img = canvas(*size)
    d = ImageDraw.Draw(img)
    p = hex_pts(r, c)
    for i, j in pairs:
        d.line([p[i], p[j]], fill=rgba(color), width=width)
    if joints:
        for i in {k for pr in pairs for k in pr}:
            disc(img, p[i][0], p[i][1], width // 2 + 1, color)
    return outline_in(img)


RING = [(i, (i + 1) % 6) for i in range(6)]


def hex_empty():
    """White hexagon outline (3px + K) — the board's frame for basics/explain."""
    return hex_lines(RING, "W", 3)


def hex_full():
    """Completed hexagon: each vertex's region tinted in its type colour (2 bands), faint spokes, white rim."""
    img = canvas(*HEX_SIZE)
    p = hex_pts()
    c = HEX_C
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)  # noqa: E731
    scl = lambda q, k: (c[0] + (q[0] - c[0]) * k, c[1] + (q[1] - c[1]) * k)  # noqa: E731
    d = ImageDraw.Draw(img)
    for i, t in enumerate(TYPES):
        poly = [c, mid(p[i - 1], p[i]), p[i], mid(p[i], p[(i + 1) % 6])]
        d.polygon(poly, fill=rgba(TC[t][0], 200))
        d.polygon([scl(q, .55) for q in poly], fill=rgba(TC[t][0], 110))
    for i in range(6):
        d.line([c, p[i]], fill=rgba("W", 90), width=1)
    img.alpha_composite(hex_empty())
    return img


def edge(i):
    """Yellow thick highlight over one neighbour edge (vertex i -> i+1)."""
    return hex_lines([(i, (i + 1) % 6)], "y", 5)


def diag(i):
    """Dashed yellow diagonal between opposite vertices i and i+3, stopping short of the nodes, ↔ heads."""
    import math
    img = canvas(*HEX_SIZE)
    px = img.load()
    p = hex_pts()
    (x0, y0), (x1, y1) = p[i], p[i + 3]
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    gap = 22
    n = int(L - 2 * gap)
    for s in range(n):
        if s % 8 < 5:
            x, y = round(x0 + ux * (gap + s)), round(y0 + uy * (gap + s))
            for dx in (0, 1):
                for dy in (0, 1):
                    px[x + dx, y + dy] = rgba("y")
    d = ImageDraw.Draw(img)
    for sgn, (bx, by) in ((-1, (x0 + ux * (gap - 1), y0 + uy * (gap - 1))), (1, (x1 - ux * (gap - 1), y1 - uy * (gap - 1)))):
        bx, by = bx - sgn * ux * 2, by - sgn * uy * 2
        tip = (bx + sgn * ux * 10, by + sgn * uy * 10)
        nx, ny = -uy, ux
        base = [(bx + nx * 5, by + ny * 5), (bx - nx * 5, by - ny * 5)]
        d.polygon([tip] + base, fill=rgba("y"))
    return outline_in(img)


# ------------------------------------------------------------ background
def bg_corkboard():
    """Wall, big light cork board (wood frame, 2 bands, speckles, two blank pinned notes, dark tag), wooden floor."""
    img = canvas(fill="w")
    x0, y0, x1, y1 = BOARD
    ov = canvas()
    o = ImageDraw.Draw(ov)
    for x in range(0, W, 45):
        o.line([(x, 0), (x, FLOOR_Y - 15)], fill=rgba("g", 60))
    img.alpha_composite(ov)
    rect(img, [0, FLOOR_Y - 14, W - 1, FLOOR_Y - 1], "g")
    rect(img, [0, FLOOR_Y - 14, W - 1, FLOOR_Y - 14], "W")
    for i, c in enumerate(("H", "H", "h", "h", "K")):
        ya = FLOOR_Y + (H - FLOOR_Y) * i // 5
        rect(img, [0, ya, W - 1, H - 1], c)
    rect(img, [0, FLOOR_Y, W - 1, FLOOR_Y], "K")
    rect(img, [0, FLOOR_Y + 1, W - 1, FLOOR_Y + 1], "o")
    ov = canvas()
    o = ImageDraw.Draw(ov)
    for j, y in enumerate(range(FLOOR_Y + 10, H, 12)):
        o.line([(0, y), (W, y)], fill=rgba("K", 90))
        x = 20 + (j * 97) % 150
        o.line([(x, y - 11), (x, y - 1)], fill=rgba("K", 60))
    img.alpha_composite(ov)
    # frame
    rect(img, [x0, y0, x1, y1], "H", "K")
    rect(img, [x0 + 1, y0 + 1, x1 - 1, y0 + 1], "o")
    rect(img, [x0 + 1, y1 - 1, x1 - 1, y1 - 1], "h")
    bx0, by0, bx1, by1 = x0 + 5, y0 + 5, x1 - 5, y1 - 5
    rect(img, [bx0 - 1, by0 - 1, bx1 + 1, by1 + 1], "K")
    rect(img, [bx0, by0, bx1, by1], "s")
    shade = canvas()
    rect(shade, [bx0, by0 + (by1 - by0) * 3 // 5, bx1, by1], "K")
    shade.putalpha(shade.getchannel("A").point(lambda a: 40 if a else 0))
    img.alpha_composite(shade)
    rect(img, [bx0, by0, bx1, by0], "S")
    # cork speckles (crisp single pixels, translucent)
    ov = canvas()
    px = ov.load()
    for i in range(420):
        x = bx0 + 2 + (i * 53 + i * i * 7) % (bx1 - bx0 - 4)
        y = by0 + 2 + (i * 31 + i * i * 3) % (by1 - by0 - 4)
        px[x, y] = rgba("H", 90) if i % 3 else rgba("Y", 110)
    img.alpha_composite(ov)
    # blank pinned notes (no writing) away from the hexagon and Nuri's corner
    for (nx, ny, c, pin) in ((222, 58, "Y", "R"), (16, 224, "c", "B")):
        rect(img, [nx + 1, ny + 1, nx + 30, ny + 26], "K")           # drop shadow is just an offset K block
        rect(img, [nx, ny, nx + 29, ny + 25], c, "K")
        for k in range(3):
            rect(img, [nx + 5, ny + 9 + 5 * k, nx + 24 - 4 * k, ny + 9 + 5 * k], "g")
        disc(img, nx + 15, ny + 3, 2, pin, "K")
        img.load()[nx + 14, ny + 2] = rgba("W")
    # tag plate (engine text 진로 활동)
    tx0, ty0, tx1, ty1 = TAG
    rect(img, [tx0, ty0, tx1, ty1], "N", "K")
    rect(img, [tx0 + 1, ty0 + 1, tx1 - 1, ty0 + 1], "b")
    rect(img, [tx0 + 1, ty1 - 1, tx1 - 1, ty1 - 1], "K")
    disc(img, tx0 + 3, ty0 - 1, 2, "y", "K")
    return img


# ------------------------------------------------------------ type icons (16x16-ish, K outline included)
HAMMER = [
    ".KKKKKKKK.",
    "KWWWWWWwwK",
    "KwwwwwwwgK",
    "KggggggggK",
    ".KKKHHKKK.",
    "...KHhK...",
    "...KHhK...",
    "...KHhK...",
    "...KHhK...",
    "...KHhK...",
    "...KHhK...",
    "...KHhK...",
    "...KhhK...",
    "....KK....",
]
GEAR = [
    "..K.K.K..",
    ".KWKWKwK.",
    "KWWwwwwwK",
    ".KwwKwwK.",
    "KwwK.KwgK",
    ".KwwKwgK.",
    "KwwwwwggK",
    ".KwKgKgK.",
    "..K.K.K..",
]
FLASK = [
    "..KKKKK..",
    "...KWK...",
    "...KWK...",
    "...KWK...",
    "..KWWWK..",
    ".KWWWWWK.",
    "KccWcccbK",
    "KcccccbbK",
    ".KKKKKKK.",
]
LENS = [
    "..KKKK.....",
    ".KcWccK....",
    "KcWccccK...",
    "KcccccbK...",
    "KccccbbK...",
    ".KcbbbK....",
    "..KKKKHK...",
    "......KHK..",
    ".......KHK.",
    "........KHK",
    ".........KK",
]
PALETTE = [
    "...KKKKKK....",
    ".KKYYYYYYKK..",
    "KYYRYYYBYYYK.",
    "KYYYYYYYYYYYK",
    "KYGYYKKYYYYYK",
    "KYYYK..KYoYK.",
    "KYYYYKKYYYK..",
    ".KKYYYYYYK...",
    "...KKKKKK....",
]
BRUSH = [
    ".......KK",
    "......KHK",
    ".....KHK.",
    "....KHK..",
    "...KwK...",
    "..KccK...",
    ".KccK....",
    "KccK.....",
    "KKK......",
]
HEART = [
    ".KK...KK.",
    "KRWK.KRRK",
    "KRRRKRRRK",
    "KRRRRRRrK",
    ".KRRRRrK.",
    "..KRRrK..",
    "...KrK...",
    "....K....",
]
HANDS = [
    "KK............KK",
    "KSK..........KSK",
    "KSSK........KSSK",
    ".KSSKKKKKKKKSSK.",
    "..KsSSSSSSSSsK..",
    "...KKKKKKKKKK...",
]
FLAG = [
    "KK..........",
    "KWKKKKKK....",
    "KwKyyyyyKKK.",
    "KwKyYYyyyyyK",
    "KwKyyyyyyyyK",
    "KwKyyyyyyyK.",
    "KwKoyyyyyyK.",
    "KwKKooyyyyyK",
    "KwK.KKoooooK",
    "KwK...KKKKK.",
    "KwK.........",
    "KwK.........",
    "KwK.........",
    "KwK.........",
    "KwK.........",
    "KKK.........",
]
MEGAPHONE = [
    "......KK",
    "....KKWK",
    "KKKKwwWK",
    "KgKwwwWK",
    "KKKKwwWK",
    "....KKWK",
    "......KK",
]
CLIPBOARD = [
    "....KKKKK....",
    "KKKKwKKKwKKKK",
    "KHHKwwwwwKHHK",
    "KHWWWWWWWWWHK",
    "KHWWWGWWWWWHK",
    "KHGWGWWgggWHK",
    "KHWGWWWWWWWHK",
    "KHWWWWWWWWWHK",
    "KHWWWGWWWWWHK",
    "KHGWGWWgggWHK",
    "KHWGWWWWWWWHK",
    "KHWWWWWWWWWHK",
    "KHKKKWWWWWWHK",
    "KHKWKWWgggWHK",
    "KHKKKWWWWWWHK",
    "KKKKKKKKKKKKK",
]


def icon(t):
    f = from_ascii
    return {
        "R": comp((16, 16), (f(HAMMER), (0, 0)), (f(GEAR), (7, 7))),
        "I": comp((16, 16), (f(FLASK), (0, 0)), (f(LENS), (5, 5))),
        "A": comp((16, 16), (f(PALETTE), (0, 5)), (f(BRUSH), (7, 0))),
        "S": comp((16, 16), (f(HEART), (3, 1)), (f(HANDS), (0, 9))),
        "E": comp((16, 16), (f(FLAG), (0, 0)), (f(MEGAPHONE), (8, 8))),
        "C": comp((16, 16), (f(CLIPBOARD), (1, 0))),
    }[t]


# ------------------------------------------------------------ nodes / plates / chips
def node(t=None):
    """28x28 vertex badge: coloured disc (top highlight band, bottom shade band) + type icon. None = empty slot."""
    img = canvas(28, 28)
    if t is None:
        disc_k(img, 14, 14, 12, "W")
        disc_k(img, 14, 14, 9, "d")
        ov = canvas(28, 28)
        disc(ov, 14, 14, 9, "N")
        ov = ov.crop((0, 0, 28, 14))
        img.alpha_composite(ov)
        return img
    fill, hi, lo = TC[t]
    disc_k(img, 14, 14, 12, fill)
    band = canvas(28, 28)
    disc_k(band, 14, 14, 12, lo)
    img.alpha_composite(band.crop((0, 20, 28, 28)), (0, 20))
    band = canvas(28, 28)
    disc_k(band, 14, 14, 12, hi)
    img.alpha_composite(band.crop((0, 0, 28, 6)))
    disc(img, 14, 14, 9, fill)
    img.alpha_composite(icon(t), (6, 6))
    return img


def plate(w, frame="N", h=16):
    """Dark text plate. frame = type colour key or N/K/y. Inside stays dark (N) for white engine text."""
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], "K")
    rect(img, [1, 1, w - 2, h - 2], frame)
    rect(img, [2, 2, w - 3, h - 3], "K")
    rect(img, [3, 3, w - 4, h - 4], "N")
    rect(img, [3, 3, w - 4, 3], "B")
    return img


def plate_type(t, w=52):
    img = plate(w, TC[t][0])
    rect(img, [1, 1, w - 2, 1], TC[t][1])
    return img


def chip(t, s=24):
    """Square chip for one Holland-code letter (engine text size 12-16, white)."""
    fill, hi, lo = TC[t]
    img = canvas(s, s)
    rect(img, [0, 0, s - 1, s - 1], "K")
    rect(img, [1, 1, s - 2, s - 2], fill)
    rect(img, [1, 1, s - 2, 1], hi)
    rect(img, [1, s - 2, s - 2, s - 2], lo)
    rect(img, [3, 3, s - 4, s - 4], "K")
    rect(img, [4, 4, s - 5, s - 5], "d")
    rect(img, [4, 4, s - 5, 4], "g")
    for x, y in ((0, 0), (s - 1, 0), (0, s - 1), (s - 1, s - 1)):
        img.load()[x, y] = (0, 0, 0, 0)
    return img


def code_card(w, h):
    """Holland-code card: yellow double frame, dark inside (engine writes SAE / AS, size 24 or 16)."""
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], "K")
    rect(img, [1, 1, w - 2, h - 2], "y")
    rect(img, [1, 1, w - 2, 1], "Y")
    rect(img, [2, h - 2, w - 3, h - 2], "o")
    rect(img, [3, 3, w - 4, h - 4], "K")
    rect(img, [4, 4, w - 5, h - 5], "N")
    rect(img, [4, 4, w - 5, 4], "B")
    for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        img.load()[x, y] = (0, 0, 0, 0)
    return img


def label_plate(w, h=16):
    """Yellow-edged dark label (가까워요 / 가장 멀어요 / 딱 하나? / 탐색 도구)."""
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], "K")
    rect(img, [1, 1, w - 2, h - 2], "y")
    rect(img, [2, 2, w - 3, h - 3], "K")
    for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        img.load()[x, y] = (0, 0, 0, 0)
    return img


# ------------------------------------------------------------ radar (Holland code shape)
def radar(vals=None):
    """Small hexagon radar on a dark panel, 64x64. vals: dict type -> 0..1 (None = empty grid)."""
    img = canvas(64, 64)
    rect(img, [0, 0, 63, 63], "K")
    rect(img, [1, 1, 62, 62], "w")
    rect(img, [2, 2, 61, 61], "K")
    rect(img, [3, 3, 60, 60], "N")
    rect(img, [3, 3, 60, 3], "B")
    c, r = (32, 33), 24
    grid = canvas(64, 64)
    d = ImageDraw.Draw(grid)
    outer = hex_pts(r, c)
    d.polygon(hex_pts(r // 2, c), outline=rgba("g"))
    for q in outer:
        d.line([c, q], fill=rgba("g"))
    d.polygon(outer, outline=rgba("w"))
    img.alpha_composite(grid)
    if vals:
        import math
        pts = []
        for i, t in enumerate(TYPES):
            a = math.radians(-90 + 60 * i)
            k = vals[t] * r
            pts.append((round(c[0] + k * math.cos(a)), round(c[1] + k * math.sin(a))))
        lay = canvas(64, 64)
        d = ImageDraw.Draw(lay)
        d.polygon(pts, fill=rgba("y"), outline=rgba("W"))
        img.alpha_composite(lay)
    for t, q in zip(TYPES, outer):
        disc_k(img, q[0], q[1], 2, TC[t][0])
    return img


# ------------------------------------------------------------ people (diverse, never identical)
HEADS = {
    "short": ["............", "...111111...", "..11111111..", "..11222211..", "..2K2222K2..",
              "..22222222..", "...222222...", "....2222....", "....3333...."],
    "long": ["............", "...111111...", "..11111111..", ".1112222111.", ".12K2222K21.",
             ".1222222221.", ".1122222211.", ".11.2222.11.", ".11.3333.11."],
    "bun": [".....11.....", "....1111....", "..11111111..", "..12222221..", "..2K2222K2..",
            "..22222222..", "...222222...", "....2222....", "....3333...."],
    "curly": ["...1.11.1...", "..11111111..", ".1111111111.", ".1122222211.", "..2K2222K2..",
              "..22222222..", "...222222...", "....2222....", "....3333...."],
    "buzz": ["............", "............", "...111111...", "..21222212..", "..2K2222K2..",
             "..22222222..", "...222222...", "....2222....", "....3333...."],
    "helmet": ["............", "...999999...", "..99999999..", ".9999999999.", ".12K2222K21.",
               ".1222222221.", ".1122222211.", ".11.2222.11.", ".11.3333.11."],
}
BODY = [
    "..44488444..",
    ".4444884444.",
    ".4444884444.",
    ".4444884444.",
    ".4544884454.",
    ".2444444442.",
    "..66666666..",
    "..666..666..",
    "..666..666..",
    "..666..666..",
    "..777..777..",
]
APRON = {1: ".4494444944.", 2: ".4449999444.", 3: ".4449999444.", 4: ".4549999454.", 5: ".2449999442."}
SKIN = {"S": ("S", "s"), "s": ("s", "H"), "H": ("H", "h")}


def person(head, hair, skin, top, top_lo, inner, pants, apron=None, helmet=None):
    body = list(BODY)
    if apron:
        for i, row in APRON.items():
            body[i] = row
        body[0] = "..49444494.."
    pal = {"1": hair, "2": SKIN[skin][0], "3": SKIN[skin][1], "4": top, "5": top_lo, "6": pants, "7": "K",
           "8": inner, "9": apron or helmet or "y"}
    return even(sprite(HEADS[head] + body, pal))


PEOPLE = {
    # twist①: lab-coat group (same job, similar look, but not identical)
    "person_coat1.png": ("short", "K", "S", "W", "w", "b", "N"),
    "person_coat2.png": ("long", "H", "s", "W", "w", "G", "P"),
    "person_coat3.png": ("bun", "w", "H", "W", "w", "R", "d"),
    # twist①: apron group (art studio)
    "person_apron1.png": ("curly", "K", "H", "G", "e", "G", "N", "o"),
    "person_apron2.png": ("buzz", "h", "S", "B", "N", "B", "P", "o"),
    "person_apron3.png": ("long", "Y", "s", "p", "r", "p", "d", "o"),
    # extra workers
    "person_helmet.png": ("helmet", "h", "s", "o", "r", "o", "N", None, "y"),
    "person_suit.png": ("short", "K", "H", "N", "K", "W", "N"),
}


# ------------------------------------------------------------ hook / twist props
CHEF_HAT = [
    "..KKK.KKK...",
    ".KWWWKWWWKK.",
    "KWWWWWWWWWWK",
    "KWWWWWWWWWwK",
    ".KWWWWWWWwK.",
    "..KWWWWWwK..",
    "..KwwwwwwK..",
    "..KWWWWWWK..",
    "..KKKKKKKK..",
]
STETHO = [
    "w.......w..",
    "w.......w..",
    ".w.....w...",
    "..w...w....",
    "...www.....",
    "....g......",
    "....g...ww.",
    "....g..wccw",
    "....g..wccw",
    ".....g..ww.",
    "......ggg..",
]


def job_card(kind):
    """32x42 job card for hook/twist②: dark face + coloured header band + simple icon. 'blank' = no icon."""
    img = canvas(32, 42)
    band = {"chef": "o", "doctor": "G", "art": "P", "blank": "B"}[kind]
    rect(img, [0, 0, 31, 41], "K")
    rect(img, [1, 1, 30, 40], "W")
    rect(img, [2, 2, 29, 39], "K")
    rect(img, [3, 3, 28, 38], "N")
    rect(img, [3, 3, 28, 8], band)
    rect(img, [3, 3, 28, 3], {"o": "Y", "G": "c", "P": "w", "B": "b"}[band])
    rect(img, [3, 9, 28, 9], "K")
    ic = {"chef": from_ascii(CHEF_HAT), "doctor": sprite(STETHO),
          "art": comp((16, 16), (from_ascii(PALETTE), (0, 5)), (from_ascii(BRUSH), (7, 0)))}.get(kind)
    if ic:
        img.alpha_composite(ic, ((32 - ic.width) // 2, 12 + (26 - ic.height) // 2))
    return img


def bubble(t):
    """Speech bubble (26x24 + tail) holding a type icon (I = magnifier/flask, A = brush/palette)."""
    img = canvas(28, 28)
    rect(img, [1, 0, 26, 21], "W")
    rect(img, [0, 1, 27, 20], "W")
    for k in range(4):
        rect(img, [6 + k, 21 + k, 9, 21 + k], "W")
    img = outline_in(img)
    img.alpha_composite(icon(t), (6, 3))
    return img


def silhouette_card():
    """Name card for basics: generic grey silhouette (no face) + dark space for engine name text. 128x40."""
    img = canvas(128, 40)
    rect(img, [0, 0, 127, 39], "K")
    rect(img, [1, 1, 126, 38], "w")
    rect(img, [1, 1, 126, 1], "W")
    rect(img, [3, 3, 124, 36], "K")
    rect(img, [4, 4, 123, 35], "N")
    rect(img, [4, 4, 123, 4], "B")
    rect(img, [6, 6, 33, 33], "K")
    rect(img, [7, 7, 32, 32], "d")
    disc(img, 19, 16, 5, "g")
    sil = canvas(128, 40)
    ImageDraw.Draw(sil).ellipse([10, 23, 28, 44], fill=rgba("g"))
    img.alpha_composite(sil.crop((7, 7, 33, 33)), (7, 7))
    disc(img, 120, 2, 2, "R", "K")                  # pushpin
    return img


# ------------------------------------------------------------ answer props
def scale(tilt=0):
    """Balance scale 68x56. tilt>0 lowers the LEFT pan by tilt px (keep it small: 2)."""
    img = canvas(68, 56)
    d = ImageDraw.Draw(img)
    cx, by = 34, 12
    lx, rx = 6, 62
    ly, ry = by + tilt, by - tilt
    # stand
    rect(img, [cx - 1, by, cx + 1, 48], "H")
    rect(img, [cx - 12, 49, cx + 12, 52], "H")
    rect(img, [cx - 12, 49, cx + 12, 49], "o")
    rect(img, [cx - 6, 46, cx + 6, 48], "h")
    # beam
    d.line([(lx, ly), (rx, ry)], fill=rgba("y"), width=3)
    disc(img, cx, by, 3, "y")
    img.load()[cx, by] = rgba("o")
    # strings + pans
    for x, y in ((lx, ly), (rx, ry)):
        d.line([(x, y), (x - 6, y + 16)], fill=rgba("w"))
        d.line([(x, y), (x + 6, y + 16)], fill=rgba("w"))
        rect(img, [x - 9, y + 17, x + 9, y + 18], "y")
        rect(img, [x - 7, y + 19, x + 7, y + 20], "o")
    return even(outline_in(img))


COIN = None


def coin():
    img = canvas(14, 14)
    disc(img, 7, 7, 5, "y")
    disc(img, 7, 7, 3, "Y")
    disc(img, 7, 7, 2, "y")
    img.load()[5, 4] = rgba("W")
    for y in range(9, 13):
        img.load()[11 - (y - 9) // 2, y - 1] = rgba("o")
    return even(outline_in(img))


COMPANY = [
    "gggggggg....",
    "wbwbwbww....",
    "wwwwwwww....",
    "wbwbwbwwgggg",
    "wwwwwwwwwwww",
    "wbwbwbwwbwbw",
    "wwwwwwwwwwww",
    "wbwbwbwwbwbw",
    "wwwwwwwwwwww",
    "wbwHHwwwbwbw",
    "wwwHHwwwwwww",
]
COWORKERS = [
    "..22....33..",
    ".2222..3333.",
    ".2222..3333.",
    "..22....33..",
    ".4444..5555.",
    "444444555555",
    "444444555555",
]
TEST_SHEET = [
    "BBBBBBBBBBBBBBBBBBBBBB",
    "bbbbbbbbbbbbbbbbbbbbbb",
    "WWWWWWWWWWWWWWWWWWWWWW",
    "WWggggggggggggWWWWWWWW",
    "WWWWWWWWWWWWWWWWWWWWWW",
    "WKKKWggggggggggggggWWW",
    "WKWKWWWWWWWWWWWWWWWWWW",
    "WKKKWgggggggggWWWWWWWW",
    "WWWWWWWWWWWWWWWWWWWWWW",
    "WKKKWggggggggggggggggW",
    "WKWKWWWWWWWWWWWWWWWWWW",
    "WKKKWgggggggggggWWWWWW",
    "WWWWWWWWWWWWWWWWWWWWWW",
    "WKKKWggggggggggggggWWW",
    "WKWKWWWWWWWWWWWWWWWWWW",
    "WKKKWggggggggggWWWWWWW",
    "WWWWWWWWWWWWWWWWWWWWWW",
    "WKKKWggggggggggggggggW",
    "WKWKWWWWWWWWWWWWWWWWWW",
    "WKKKWgggggggggggggWWWW",
    "WWWWWWWWWWWWWWWWWWWWWW",
    "wwwwwwwwwwwwwwwwwwwwww",
]


def test_sheet():
    """Generic questionnaire sheet (blank lines + tick boxes, no real form/text). 24x24 -> 26x26 padded."""
    img = sprite(TEST_SHEET)
    return even(img)


def compass():
    img = canvas(26, 26)
    disc(img, 13, 13, 11, "y")
    disc(img, 13, 13, 9, "W")
    disc(img, 13, 13, 9, "W")
    px = img.load()
    for t in (13 - 9, 13 + 9):
        px[13, t] = rgba("g")
        px[t, 13] = rgba("g")
    d = ImageDraw.Draw(img)
    d.polygon([(13, 5), (10, 13), (16, 13)], fill=rgba("R"))
    d.polygon([(13, 21), (10, 13), (16, 13)], fill=rgba("w"))
    px[13, 13] = rgba("K")
    rect(img, [12, 0, 14, 1], "y")
    return even(outline_in(img))


def map_open():
    """Unfolded map (3 panels, banded), river, path dashes, a tree, a goal flag. 34x22."""
    img = canvas(34, 22)
    for k, c in enumerate(("Y", "S", "Y")):
        rect(img, [1 + 11 * k, 1 + (k % 2), 11 + 11 * k, 20 - ((k + 1) % 2)], c)
    px = img.load()
    for x in range(2, 33):                      # river
        y = 15 + (x // 5) % 2
        if px[x, y][3]:
            px[x, y] = rgba("b")
            px[x, y + 1] = rgba("B")
    for i, (x, y) in enumerate(((4, 5), (7, 6), (10, 8), (13, 9), (16, 9), (19, 8), (22, 7), (25, 6))):
        px[x, y] = rgba("R")
        px[x + 1, y] = rgba("R")
    rect(img, [27, 3, 27, 8], "h")                # goal flag
    rect(img, [28, 3, 30, 5], "R")
    disc(img, 6, 11, 2, "G")
    px[6, 13] = rgba("H")
    for k in (11, 22):                            # folds
        rect(img, [k + 1, 2, k + 1, 19], "s")
    return even(outline_in(img))


MARK_X = [
    "RR.......RR",
    "RRR.....RRR",
    ".RRR...RRR.",
    "..RRR.RRR..",
    "...RRRRR...",
    "....RRR....",
    "...RRRRR...",
    "..RRR.RRR..",
    ".RRR...RRR.",
    "RRR.....RRR",
    "RR.......RR",
]


def mark_o(r=8, c="R"):
    s = 2 * r + 6
    img = canvas(s, s)
    px = img.load()
    cx = cy = s // 2
    for y in range(s):
        for x in range(s):
            dd = ((x - cx) ** 2 + (y - cy) ** 2) ** .5
            if r - 2 < dd <= r + .5:
                px[x, y] = rgba(c)
            elif r - 3 < dd <= r - 2 or r + .5 < dd <= r + 1.5:
                px[x, y] = rgba("K")
    return img


DOTS = [  # small 3-dot "thinking" trail
    "...........KK",
    "..........KWWK",
    "....KK....KWWK",
    "...KWWK....KK.",
    "...KWWK.......",
    "KK..KK........",
    "KK............",
]


if __name__ == "__main__":
    out = {"bg_corkboard.png": bg_corkboard(),
           "hex_empty.png": hex_empty(), "hex_full.png": hex_full(),
           "node_empty.png": node(None)}
    for i, t in enumerate(TYPES):
        out[f"node_{t}.png"] = node(t)
        out[f"icon_{t}.png"] = icon(t)
        out[f"plate_{t}.png"] = plate_type(t)
        out[f"chip_{t}.png"] = chip(t)
        out[f"edge_{t}{TYPES[(i + 1) % 6]}.png"] = edge(i)
    for i in range(3):
        out[f"diag_{TYPES[i]}{TYPES[i + 3]}.png"] = diag(i)
    for name, args in PEOPLE.items():
        out[name] = person(*args)
    DOTS[:] = [r.ljust(14, ".") for r in DOTS]
    out.update({
        "radar_empty.png": radar(), "radar_SAE.png": radar({"R": .25, "I": .3, "A": .85, "S": 1, "E": .7, "C": .3}),
        "code_card.png": code_card(80, 36), "code_card_small.png": code_card(56, 30),
        "plate_small.png": plate(52), "plate_mid.png": plate(90), "plate_wide.png": plate(150),
        "plate_tall.png": plate(120, "N", 30),
        "label_small.png": label_plate(64), "label_mid.png": label_plate(96),
        "card_chef.png": job_card("chef"), "card_doctor.png": job_card("doctor"),
        "card_art.png": job_card("art"), "card_blank.png": job_card("blank"),
        "bubble_I.png": bubble("I"), "bubble_A.png": bubble("A"),
        "name_card.png": silhouette_card(),
        "scale_level.png": scale(0), "scale_tilt.png": scale(2),
        "heart.png": even(from_ascii(HEART)), "coin.png": coin(),
        "icon_company.png": even(sprite(COMPANY)),
        "icon_coworkers.png": even(sprite(COWORKERS, {"2": "S", "3": "H", "4": "B", "5": "G"})),
        "test_sheet.png": test_sheet(), "compass.png": compass(), "map_open.png": map_open(),
        "mark_o.png": even(mark_o(12)), "mark_x.png": even(sprite(MARK_X)),
        "think_dots.png": even(from_ascii(DOTS)),
    })
    for name, img in out.items():
        assert name.startswith("bg_") <= (img.size == (W, H)), name
        save(img, A / name)
    print("board", BOARD, "floor", FLOOR_Y, "tag", TAG, "hex at", HEX_AT, "size", HEX_SIZE)
    print("vertices", VERTS)
    print("wrote", len(out), "files")
    for name, img in out.items():
        print(f"  {name} {img.size}")
