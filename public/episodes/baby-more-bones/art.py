"""Episode art: 아기는 어른보다 뼈가 많다고?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/baby-more-bones/art.py

Science rules baked into the set:
- Bones never vanish: every "join" is a before/after pair. Piece sprites share the canvas of the joined
  sprite, so placing them at the SAME xy shows the assembled-but-seamed bone; offset them and slide to 0
  to "snap", then swap to the *_joined sprite (+ snap.png burst, ding).
    bone_piece_1/2/3.png -> bone_joined.png   (60x16, long bone in 3 interlocking pieces)
    hip_piece_1/2/3.png  -> hip_joined.png    (40x46, 1 ilium cyan, 2 ischium yellow, 3 pubis green -> white)
- 숫구멍 is a soft apricot (S) membrane gap between skull plates, never a black hole.
  skull_0 (wide gap) / skull_0b (pulse, gap +1) / skull_1 (narrow) / skull_2 (closed, faint seams). 52x60, same canvas,
  top view, face side = top of image. Anterior fontanel centre at sprite (26,22). Scale 2 -> 104x120, e.g. top-left (83,80).
- No spine discs, no growth plates, no height charts. No text or digits baked in: labels go on plate_*.png.

Sizes (1x) and suggested placement (scale is integer, centre x unless noted):
- bg_room.png 270x480: light nursery wall, wood floor top y=262 (stand Nuri / skeletons / baby on it).
- bg_lab.png 270x480: dark navy lab, panel x 12..257, y 46..293, counter top y=262.
- skeleton_adult.png 40x101: scale 2 -> 80x202, top-left (95,60) so feet hit y=262. Skull centre sprite (20,8).
  Reveal top->bottom with a clip for basics.
- skeleton_baby.png 32x64: scale 2 -> 64x128, feet at y=262 -> top y=134. Pieces split by apricot cartilage seams.
- baby.png 24x30: swaddled baby, scale 2 -> 48x60; floor y=262 -> top y=202. Head centre sprite (12,10).
- bone_icon.png 12x7: popping bones above the baby (scale 2).
- bar_adult.png 62x10 (solid white, 206) and bar_baby.png 90x10 (yellow, solid to x=81 then dithered to 88
  = range 270~300). Left-align both at the same x, scale 2 -> max 180 wide; labels on plate_small to the left/right.
- arrow.png 17x9 pointing RIGHT (baby -> adult).
- cart_0..cart_5.png 20x42: cartilage bar (cyan) with k bottom cells turned white bone; cart_squish.png same
  canvas (pressed, same bottom). Scale 3 -> 60x126.
- brain_s.png / brain_l.png 32x26 same canvas (pink brain, small/large). Scale 2.
- snap.png 15x15 yellow burst for the "딱" moment.
- check.png 12x12 checkbox with green tick (answer checklist).
- timeline_bar.png 180x14: knobs at sprite x 8 / 90 / 172 (아기 / 10대 / 20대), y centre 7. Scale 1,
  place at (45,230); reveal left->right with a clip. Labels on plate_small above each knob.
- plate_wide.png 170x16, plate_small.png 90x16: dark label backing for engine text (W / y text).
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, disc, from_ascii, save, rgba  # noqa: E402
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


# ------------------------------------------------------------ pixel-set primitives
def E(cx, cy, rx, ry):
    return {(x, y) for y in range(int(cy - ry) - 1, int(cy + ry) + 2) for x in range(int(cx - rx) - 1, int(cx + rx) + 2)
            if ((x - cx) / (rx + .4)) ** 2 + ((y - cy) / (ry + .4)) ** 2 <= 1}  # +.4: no 1px nubs at the poles


def R(x0, y0, x1, y1):
    return {(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}


def L(x0, y0, x1, y1, r):
    out, n = set(), max(abs(x1 - x0), abs(y1 - y0)) * 2 + 1
    for i in range(n + 1):
        t = i / n
        cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        out |= {(x, y) for y in range(int(cy - r) - 1, int(cy + r) + 2) for x in range(int(cx - r) - 1, int(cx + r) + 2)
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r}
    return out


def mirror(s, w):
    return {(w - 1 - x, y) for x, y in s}


def render(size, pieces, seam="K", only=None):
    """pieces: [(pixelset, fill, shade)], later pieces win. Pixels touching another piece become `seam`
    (K = joint line, S = soft cartilage). `only` renders one piece on the shared canvas (seams outlined)."""
    w, h = size
    own = {}
    for i, (s, _, _) in enumerate(pieces):
        for p in s:
            if 0 < p[0] < w - 1 and 0 < p[1] < h - 1:
                own[p] = i
    img = canvas(w, h)
    px = img.load()
    for (x, y), i in own.items():
        if only is not None and i != only:
            continue
        nb = [own.get((x + dx, y + dy)) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        if any(n is not None and n != i for n in nb):
            px[x, y] = rgba(seam if only is None else "K")  # lone piece: its seam edge is its outline
            continue
        _, fill, shade = pieces[i]
        px[x, y] = rgba(shade if own.get((x + 1, y)) is None or own.get((x, y + 1)) is None else fill)
    return outline(img)


def dots(img, pts, c):
    px = img.load()
    for p in pts:
        px[p] = rgba(c)


# ------------------------------------------------------------ backgrounds (270x480)
def bg_room():
    img = bands(canvas(), [(0, 120, "c"), (120, 214, "b")])
    px = img.load()
    for y in range(18, 214, 22):  # soft nursery wallpaper: tiny stars
        for x in range(10 + (y // 22) % 2 * 18, W, 36):
            c = "W" if y < 120 else "c"
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                px[x + dx, y + dy] = rgba(c)
    rect(img, [0, 214, W, FLOOR - 1], "w")  # wainscot
    rect(img, [0, 214, W, 215], "W")
    rect(img, [0, 213, W, 213], "K")
    for x in range(14, W, 34):
        rect(img, [x, 221, x + 26, FLOOR - 8], None, "g")
    rect(img, [0, FLOOR - 3, W, FLOOR - 1], "g")
    rect(img, [0, FLOOR - 1, W, FLOOR - 1], "K")
    for y0 in range(FLOOR, H, 9):  # wood planks
        rect(img, [0, y0, W, y0 + 8], "H" if y0 < 330 else "h")
        rect(img, [0, y0, W, y0], "h" if y0 < 330 else "K")
        for x in range((y0 * 7) % 40, W, 58):
            px[x, min(H - 1, y0 + 1 + x % 3)] = rgba("h" if y0 < 330 else "K")
    rect(img, [0, FLOOR, W, FLOOR], "o")
    # window, top-left (kept out of the centre stage)
    rect(img, [14, 52, 62, 104], "W", "K")
    rect(img, [17, 55, 59, 101], "b", "K")
    rect(img, [18, 56, 58, 70], "c")
    rect(img, [38, 55, 38, 101], "W")
    rect(img, [17, 78, 59, 78], "W")
    rect(img, [12, 105, 64, 107], "w", "K")
    rect(img, [22, 62, 30, 64], "W")
    rect(img, [44, 84, 54, 86], "W")
    # mobile, top-right
    rect(img, [214, 44, 214, 60], "K")
    rect(img, [196, 60, 232, 61], "H", "K")
    for x, c, l in ((198, "y", 8), (214, "R", 14), (230, "b", 6)):
        rect(img, [x, 62, x, 62 + l], "K")
        disc(img, x, 66 + l, 3, c, "K")
        px[x - 1, 65 + l] = rgba("W")
    return img


def bg_lab():
    img = bands(canvas(), [(0, 44, "K"), (44, 150, "N"), (150, FLOOR, "d")])
    rect(img, [12, 46, 257, 293], None, "B")
    px = img.load()
    for y in range(58, FLOOR, 12):  # faint blueprint grid dots
        for x in range(20, 252, 4):
            px[x, y] = rgba("B" if y < 150 else "N")
    rect(img, [0, FLOOR, W, H], "g")  # lab counter
    rect(img, [0, FLOOR, W, FLOOR + 1], "w")
    rect(img, [0, FLOOR - 1, W, FLOOR - 1], "K")
    rect(img, [0, 300, W, H], "d")
    rect(img, [0, 300, W, 300], "K")
    rnd = random.Random(3)
    for _ in range(18):  # little sparkles in the dark
        x, y = rnd.randrange(16, 254), rnd.randrange(50, 140)
        px[x, y] = rgba("b")
    # beakers on the counter, edges of the stage
    for x, c in ((20, "G"), (232, "b")):
        rect(img, [x, FLOOR - 22, x + 16, FLOOR - 2], "w", "K")
        rect(img, [x + 1, FLOOR - 12, x + 15, FLOOR - 2], c)
        rect(img, [x - 1, FLOOR - 23, x + 17, FLOOR - 22], "W", "K")
        rect(img, [x + 3, FLOOR - 19, x + 3, FLOOR - 14], "W")
    return img


# ------------------------------------------------------------ skeletons (front view, cute & simple)
def skull_face(img, cx, cy, eye_dy=0):
    for ex in (cx - 4, cx + 2):
        rect(img, [ex, cy + eye_dy, ex + 2, cy + eye_dy + 2], "d")
        img.load()[ex, cy + eye_dy] = rgba("g")
    rect(img, [cx, cy + eye_dy + 4, cx, cy + eye_dy + 5], "d")


def skeleton_adult():
    w = 40
    rib = set()
    for i in range(4):
        y = 25 + i * 5
        rib |= L(18, y, 11 + i, y + 2, 0.9)
    arm = L(9, 23, 7, 40, 1.3) , L(7, 42, 6, 57, 1.2), E(6, 61, 2.2, 2.6)
    leg = L(15, 68, 14, 83, 1.4), L(14, 86, 14, 95, 1.2), R(10, 97, 15, 98)
    pieces = [(R(10, 20, 30, 21), "W", "w")]
    pieces += [(rib | mirror(rib, w), "W", "w")]
    pieces += [(R(19, 19, 21, 57), "W", "w")]
    pieces += [(E(20, 61, 9, 5) - E(20, 63, 3, 3), "W", "w")]
    for s in arm + leg:
        pieces += [(s, "W", "w"), (mirror(s, w), "W", "w")]
    pieces += [(E(20, 8.5, 7.5, 7.5), "W", "w"), (R(15, 15, 25, 18), "W", "w")]
    img = render((w, 101), pieces)
    skull_face(img, 18, 7)
    dots(img, [(x, 17) for x in range(16, 25, 2)], "w")  # teeth
    return img


def split(s, cuts):
    """Split a pixel set into horizontal slices at the given y cuts (baby bones = more, smaller pieces)."""
    edges = [-1] + cuts + [999]
    return [{p for p in s if a < p[1] <= b} for a, b in zip(edges, edges[1:])]


def skeleton_baby():
    w = 32
    head = E(16, 11, 10, 10)
    plates = [{p for p in head if p[1] < 7}, {p for p in head if p[1] >= 7 and p[0] < 16},
              {p for p in head if p[1] >= 7 and p[0] >= 16}]
    rib = set()
    for i in range(3):
        y = 27 + i * 5
        rib |= L(14, y, 9 + i, y + 2, 0.9)
    pieces = [(R(9, 24, 23, 25), "W", "w"), (rib | mirror(rib, w), "W", "w")]
    pieces += [(s, "W", "w") for s in split(R(15, 23, 17, 42), [29, 36])]
    pelvis = E(16, 45, 7, 4) - E(16, 46, 2, 2)
    pieces += [({p for p in pelvis if p[0] < 16}, "W", "w"), ({p for p in pelvis if p[0] >= 16}, "W", "w")]
    limbs = [(L(7, 26, 5, 34, 1.1), [27, 32]), (L(5, 36, 5, 42, 1.0), [37, 41]), (E(5, 45, 1.6, 2), []),
             (L(12, 49, 11, 55, 1.2), [50, 54]), (L(11, 57, 11, 61, 1.0), [58]), (R(8, 62, 12, 62), [])]
    for s, cuts in limbs:
        for part in split(s, cuts):
            pieces += [(part, "W", "w"), (mirror(part, w), "W", "w")]
    pieces += [(s, "W", "w") for s in plates] + [(R(12, 20, 20, 22), "W", "w")]
    img = render((w, 64), pieces, seam="S")
    skull_face(img, 14, 11, 0)
    return img


# ------------------------------------------------------------ baby, icons
def baby():
    w, h = 24, 30
    img = canvas(w, h)
    px = img.load()
    for p in E(11.5, 17, 10, 12) | E(11.5, 10, 10, 9):  # swaddle + hood
        if 0 < p[0] < w - 1 and 0 < p[1] < h - 1:
            px[p] = rgba("Y")
    for x, y in E(11.5, 17, 10, 12):  # blanket shading
        if 0 < x < w - 1 and y < h - 1 and (x > 16 or y > 25):
            px[x, y] = rgba("o")
    outline(img)
    face = canvas(w, h)
    for p in E(11.5, 11, 6.5, 6):
        face.load()[p] = rgba("S")
    outline(face)
    img.alpha_composite(face)
    for p in ((7, 11), (8, 10), (9, 11), (14, 11), (15, 10), (16, 11)):  # happy closed eyes
        px[p] = rgba("K")
    dots(img, [(6, 13), (7, 13), (16, 13), (17, 13)], "o")  # blush
    dots(img, [(11, 14), (12, 14)], "s")
    dots(img, [(9, 7), (10, 6), (11, 7)], "s")  # tiny hair curl
    for i in range(7):  # blanket fold
        px[5 + i, 19 + i] = rgba("o")
    px[4, 6], px[5, 5] = rgba("W"), rgba("W")
    return img


BONE_ICON = [
    ".KK......KK.",
    "KWWK....KWWK",
    "KWWWKKKKWWwK",
    ".KWWWWWWWwK.",
    "KWWwKKKKKwwK",
    "KWwK....KwwK",
    ".KK......KK.",
]

ARROW = [
    "..........K......",
    "..........KK.....",
    "..........KWK....",
    "KKKKKKKKKKKWWK...",
    "KWWWWWWWWWWWWWK..",
    "KwwwwwwwwwwwwK...",
    "KKKKKKKKKKKwK....",
    "..........KK.....",
    "..........K......",
]

CHECK = [
    "KKKKKKKKKKKK",
    "KWWWWWWWWWGK",
    "KWWWWWWWWGGK",
    "KWWWWWWWGGeK",
    "KWWWWWWGGewK",
    "KWGWWWGGewwK",
    "KWGGWGGewwwK",
    "KWwGGGewwwwK",
    "KWwweewwwwwK",
    "KWwwwwwwwwwK",
    "KwwwwwwwwwwK",
    "KKKKKKKKKKKK",
]


def snap():
    img = canvas(15, 15)
    px = img.load()
    for a in range(8):
        dx, dy = round(math.cos(a * math.pi / 4) * 10) / 10, round(math.sin(a * math.pi / 4) * 10) / 10
        for r in range(3, 7 if a % 2 == 0 else 6):
            px[7 + round(dx * r), 7 + round(dy * r)] = rgba("y" if r < 5 else "W")
    for p in ((7, 7), (6, 7), (8, 7), (7, 6), (7, 8)):
        px[p] = rgba("W")
    return img


def bar(w, fill, shade, solid=None):
    img = canvas(w, 10)
    rect(img, [1, 1, w - 2, 8], fill)
    rect(img, [1, 6, w - 2, 8], shade)
    rect(img, [1, 1, w - 2, 1], "W" if fill != "W" else "W")
    px = img.load()
    if solid:  # dithered tail = the 270~300 range
        for y in range(1, 9):
            for x in range(solid, w - 1):
                if (x + y) % 2:
                    px[x, y] = (0, 0, 0, 0)
    outline(img)
    if solid:
        rect(img, [solid, 0, solid, 9], "K")
    return img


# ------------------------------------------------------------ explain sprites
def long_bone(only=None, joined=False):
    """60x16 long bone (horizontal). 3 interlocking pieces: tab of piece 1 sits in a notch of piece 2, etc."""
    shape = E(6, 5, 5, 4.5) | E(6, 10, 5, 4.5) | R(8, 5, 51, 10) | E(53, 5, 5, 4.5) | E(53, 10, 5, 4.5)
    if joined:
        img = render((60, 16), [(shape, "W", "w")])
    else:
        def owner(x, y):
            if x < 18 or (x < 22 and 6 <= y <= 9):
                return 0
            if x < 41 or (x < 45 and 6 <= y <= 9):
                return 1
            return 2
        pieces = [({p for p in shape if owner(*p) == i}, "W", "w") for i in range(3)]
        img = render((60, 16), pieces, only=only)
    dots(img, [(x, 6) for x in range(10, 50, 3)], "W") if joined else None
    px = img.load()
    for p in ((3, 3), (4, 2), (54, 3), (55, 2)):
        if px[p][3] and px[p][:3] == rgba("W")[:3]:
            px[p] = rgba("c")  # shine
    return img


def hip(only=None, joined=False):
    """40x46 one hip bone (os coxae), front view. Pieces meet at the socket."""
    w = 40
    wing = (E(20, 12, 15, 11) - E(20, -5, 8, 9)) & R(0, 2, 39, 24)
    body = wing | L(20, 18, 20, 26, 7) | E(20, 27, 7, 7) | L(16, 30, 9, 41, 4.2) | L(24, 30, 33, 37, 3.6) | L(11, 41, 31, 38, 2.6)
    body -= E(21, 37, 4.5, 2.6)  # natural opening between ischium and pubis (a real hole, not a fontanel)

    def owner(x, y):
        return 0 if y <= 23 else 1 if x < 21 else 2

    cols = [("c", "b"), ("Y", "o"), ("G", "e")]
    if joined:
        img = render((w, 46), [(body, "W", "w")])
    else:
        img = render((w, 46), [({p for p in body if owner(*p) == i}, *cols[i]) for i in range(3)], only=only)
    px = img.load()
    for p in E(20, 26, 3.5, 3.5):  # shallow socket, shaded (not a hole)
        if px[p][3] and px[p][:3] != rgba("K")[:3]:
            px[p] = rgba({rgba(a)[:3]: b for a, b in (("W", "w"), ("w", "g"), ("c", "b"), ("b", "B"), ("Y", "o"),
                                                       ("o", "r"), ("G", "e"), ("e", "d"))}.get(px[p][:3], "g"))
    return img


def cart(k=0, squish=False):
    """20x42 cartilage bar: 5 cells, the bottom k cells are hard bone (W)."""
    img = canvas(20, 42)
    x0, x1, y0 = (1, 18, 10) if squish else (3, 16, 1)
    y1 = 40
    cells = 5
    ch = (y1 - y0 + 1) / cells
    rect(img, [x0, y0, x1, y1], "c")
    px = img.load()
    for i in range(cells):
        a, b = y0 + round(i * ch), y0 + round((i + 1) * ch) - 1
        hard = (cells - 1 - i) < k
        rect(img, [x0, a, x1, b], "W" if hard else "c")
        rect(img, [x1 - 2, a, x1, b], "w" if hard else "b")
        if not hard:  # soft, wobbly highlight
            rect(img, [x0 + 2, a + 2, x0 + 3, a + 2], "W")
        if i:
            rect(img, [x0, a, x1, a], "g" if hard else "b")
    for p in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):  # rounded corners
        px[p] = (0, 0, 0, 0)
    return outline(img)


def skull_top(gap, d, closed=False, grow=0):
    """52x60 baby skull seen from above (face side at the top). gap = suture width, d = fontanel radius."""
    w, h = 52, 60
    cx, cy, rx, ry = 26, 30, 19 + grow, 25 + grow
    ya, yp = 22, 46  # anterior / posterior fontanel centres
    img = canvas(w, h)
    px = img.load()
    for y in range(h):
        for x in range(w):
            if ((x - cx + .5) / (rx + .4)) ** 2 + ((y - cy) / (ry + .4)) ** 2 > 1:
                continue
            dx = abs(x - cx + 0.5)
            soft = (abs(dx) + abs(y - ya) <= d or abs(dx) + abs(y - yp) <= d * 0.5
                    or (dx < gap / 2 and y < yp)  # metopic + sagittal
                    or (abs(y - ya - dx * 0.25) < gap / 2)  # coronal
                    or (y > ya and abs(y - yp + dx * 0.7) < gap / 2))  # lambdoid
            if closed:
                seam = (dx < 0.6 and ya - 8 < y < yp) or abs(y - ya - dx * 0.25) < 0.5 or (y > ya and abs(y - yp + dx * 0.7) < 0.5)
                px[x, y] = rgba("w" if seam else "W")
            else:
                px[x, y] = rgba("S" if soft else "W")
    for y in range(h):  # plate depth: plate pixels next to the soft gap or the right/bottom rim get shade
        for x in range(w):
            if px[x, y][:3] == rgba("W")[:3]:
                nb = [px[x + a, y + b] for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1)) if 0 <= x + a < w and 0 <= y + b < h]
                if any(n[3] == 0 for n in nb[:2]) or any(n[:3] == rgba("S")[:3] for n in nb):
                    px[x, y] = rgba("w")
    if not closed:  # soft membrane sheen (apricot, never black)
        for p in ((cx - 1, ya - 1), (cx, ya - 2), (cx - 2, ya)):
            if px[p][:3] == rgba("S")[:3]:
                px[p] = rgba("Y")
    return outline(img)


def brain(big):
    w, h = 32, 26
    rx, ry = (14, 11) if big else (10, 8)
    img = canvas(w, h)
    px = img.load()
    for p in E(16, 13, rx, ry):  # coral-pink brain: o body, p folds, Y top-left light
        px[p] = rgba("o")
    for x, y in E(16, 13, rx, ry):
        if y < 13 - ry * 0.4 and x < 14:
            px[x, y] = rgba("Y")
    for i in range(-rx + 3, rx - 2, 4):  # folds
        for t in range(-2, 3):
            x, y = 16 + i + t // 2, 13 + t * 2 - (i % 8 == 0) * 2
            if (x, y) in E(16, 13, rx - 2, ry - 2):
                px[x, y] = rgba("p")
    for y in range(13 - ry + 2, 13 + ry - 1):
        px[16, y] = rgba("p")
    outline(img)
    px[16 - rx // 2, 13 - ry // 2] = rgba("W")
    return img


def timeline_bar():
    img = canvas(180, 14)
    rect(img, [6, 5, 173, 8], "w", "K")
    rect(img, [7, 6, 172, 6], "W")
    for x, c in ((8, "Y"), (90, "o"), (172, "y")):
        disc(img, x, 7, 5, c, "K")
        img.load()[x - 2, 5] = rgba("W")
    return img


def plate(w, fill="N"):
    """Label backing for engine text (w x 16)."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


if __name__ == "__main__":
    out = {
        "bg_room.png": bg_room(), "bg_lab.png": bg_lab(),
        "skeleton_adult.png": skeleton_adult(), "skeleton_baby.png": skeleton_baby(), "baby.png": baby(),
        "bone_icon.png": from_ascii(BONE_ICON), "arrow.png": from_ascii(ARROW), "check.png": from_ascii(CHECK),
        "bar_adult.png": bar(62, "W", "w"), "bar_baby.png": bar(90, "Y", "o", solid=81),
        **{f"bone_piece_{i + 1}.png": long_bone(only=i) for i in range(3)}, "bone_joined.png": long_bone(joined=True),
        **{f"hip_piece_{i + 1}.png": hip(only=i) for i in range(3)}, "hip_joined.png": hip(joined=True),
        **{f"cart_{k}.png": cart(k) for k in range(6)}, "cart_squish.png": cart(0, squish=True),
        "skull_0.png": skull_top(3, 7), "skull_0b.png": skull_top(4, 8), "skull_1.png": skull_top(2, 3, grow=1),
        "skull_2.png": skull_top(0, 0, closed=True, grow=2),
        "brain_s.png": brain(False), "brain_l.png": brain(True),
        "snap.png": snap(), "timeline_bar.png": timeline_bar(),
        "plate_wide.png": plate(170), "plate_small.png": plate(90),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert not bad, (name, bad)
        save(img, A / name)
    # pieces must tile the joined sprite's footprint (nothing vanishes, nothing extra)
    for stem in ("bone", "hip"):
        joined = {p for p in ((x, y) for x in range(out[f"{stem}_joined.png"].width) for y in range(out[f"{stem}_joined.png"].height))
                  if out[f"{stem}_joined.png"].getpixel(p)[3]}
        parts = set().union(*({p for p in joined if out[f"{stem}_piece_{i}.png"].getpixel(p)[3]} for i in (1, 2, 3)))
        assert parts == joined, (stem, len(joined - parts))
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
