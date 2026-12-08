"""Episode art: 나비는 발로 맛을 느낀다고?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/butterfly-taste-feet/art.py

Content rules baked into the set (storyboard 그림 주의):
- 배추흰나비 only: white wings, grey forewing tip, black forewing spots. No swallowtail/monarch patterns.
- Every butterfly sprite shows all 6 legs (3 near legs dark 'd', 3 far legs grey 'g'), all walking legs;
  no folded brush forelegs. Leg ends are thin jointed tips with a claw pixel, never a sole.
- bfly_tap.png raises ONLY the front pair (near + far front leg); middle and hind legs stay planted.
- Proboscis shown tasting in bfly_sip.png (uncoiled into the flower); bfly_coil.png has it coiled.
- No numbers, skulls, poison marks, hearts or smiling butterflies; antennae are plain anatomy (no smell waves).
- All labels ("배추흰나비", "맛 감각털", "닿아야 느껴요", "배추의 쓴맛 성분", "다른 잎 + 성분 → 알 O",
  "입으로도 맛봐요", checklist rows, lifecycle words) are engine text on plate_*.png / checklist.png.

Backdrops (270x480):
  bg_garden    : hook, twist②, explain②⑤, answer②. Soil/grass ground line y=256
                 (hero scale 3 centre y=220). Cabbage rows sit in the band y 214..256.
  bg_classroom : basics①, answer①. Board inner x 24..245, y 74..214. Desk top y=236 (x 124..260):
                 rear_box.png bottom row on y=236 -> centre y=211 at scale 1, y=186 at scale 2.
                 Floor y=262 (hero scale 3 centre y=226).
  bg_soft      : basics②, twist①, explain①③④⑤ close-ups. Plain banded green, free area y 44..290.

Butterfly sprites (all 44x40, facing RIGHT, same body position so frames swap in place):
  bfly_up / bfly_mid : flight frames (wings closed-up / half-open), legs dangling. Swap every ~0.12s to flap.
  bfly_perch         : standing, feet on the LAST row (y=39). Sprite centre y = feet_line_y - 19*scale.
  bfly_perch_glow    : same, leg tips yellow (hook landing flash, explain③ signal).
  bfly_tap           : front pair lifted 4px; swap with bfly_perch 2~3 times for 톡톡.
                       Front-foot tap point in sprite coords: (35,39) near / (38,39) far; ripple.png centre goes there.
  bfly_coil / bfly_sip : perched on a flower, proboscis coiled / uncoiled. Proboscis tip (sip) = (41,39)
                       in sprite coords: icon_spark goes there.
Perch surfaces (feet line = top surface row):
  leaf_perch.png (cabbage, 84x20) and leaf_perch_other.png (other leaf, 84x20): surface row y=3
    -> feet line y = leaf_top + 3*scale (e.g. leaf scale 2 centre 240 -> feet 226 -> bfly scale 2 centre 188).
    Underside row y=14 (egg hangs below: egg.png rot 180).
  leaf_paint.png: yellow brush dots overlay, same size as leaf_perch_other (same x,y).
  flower.png (48x60): disc top row y=10, centre x=24. Butterfly feet on that row.
Lens (150x150, centre 75,75, inner r 66): lens_leg.png (hairs grey) / lens_leg_on.png (hairs yellow).
  Leg tip touches the leaf surface at (98,113). Hair tips (for hair_glow.png blinks, lens coords):
  (31,47) (38,52) (49,71) (57,76) (65,92) (73,97) (82,110) (90,114) (50,24) (66,49) (82,74) (97,96). Leaf surface y=113 inside the lens:
  taste_dot.png particles rise from y≈118 to the hair tips.
Close-up leaf: leaf_big.png / leaf_big_eaten1.png / leaf_big_eaten2.png (150x110, same frame, swap).
  Bite 1 centre (134,32), bite 2 centre (140,64) (r 14), both cut into the right edge. Caterpillar mouth goes on the bite.
  Egg spot on leaf_big: (80,70).
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, vgradient, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def oval(img, box, fill):
    ImageDraw.Draw(img).ellipse(box, fill=rgba(fill))  # PIL primitives are aliased: crisp pixels


def poly(img, pts, fill):
    ImageDraw.Draw(img).polygon(pts, fill=rgba(fill))


def line(img, pts, color, width=1):
    ImageDraw.Draw(img).line(pts, fill=rgba(color), width=width)


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour)."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


def disc(img, cx, cy, r, color):
    """Filled circle without the single-pixel nubs pixel.disc leaves at the 4 compass points."""
    px = img.load()
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            if 0 <= x < img.width and 0 <= y < img.height and (x - cx) ** 2 + (y - cy) ** 2 <= r * r + r:
                px[x, y] = rgba(color)
    return img


def dots(img, pts, color, a=255):
    px = img.load()
    for p in pts:
        px[p] = rgba(color, a)


def layer(img, draw):
    """Draw on a transparent layer, outline it, composite: keeps outlines off the background."""
    lay = canvas(img.width, img.height)
    draw(lay)
    outline(lay)
    img.alpha_composite(lay)


def recolor(img, src, dst, box=None):
    px = img.load()
    x0, y0, x1, y1 = box or (0, 0, img.width, img.height)
    for y in range(y0, y1):
        for x in range(x0, x1):
            if px[x, y][3] == 255 and px[x, y][:3] == rgba(src)[:3]:
                px[x, y] = rgba(dst)


# ------------------------------------------------------------ backgrounds (270x480)
def cloud(img, x, y):
    img.alpha_composite(from_ascii([
        "....KKKK..........",
        "..KKWWWWKK.KKKK...",
        ".KWWWWWWWWKWWWWK..",
        "KWWWWWWWWWWWWWWWKK",
        "KwWWWWWWWWWWWWWWWK",
        ".KwwwwwwwwwwwwwwK.",
        "..KKKKKKKKKKKKKK..",
    ]), (x, y))


def small_cabbage(img, cx, by, r):
    """Background cabbage head: round pale-green ball with darker outer leaves."""
    def draw(l):
        oval(l, [cx - r - 4, by - r, cx + r + 4, by], "e")
        disc(l, cx, by - r, r, "G")
    layer(img, draw)
    line(img, [(cx, by - r - r + 2), (cx, by - 2)], "e")
    dots(img, [(cx - r // 2, by - r - r // 2)], "W")


def bg_garden():
    img = vgradient(canvas(), "b", "c", 0, 214, bands=7)
    cloud(img, 26, 66)
    cloud(img, 196, 104)
    hedge = canvas(W, H)
    for x in range(W):
        top = 186 + abs((x % 36) - 18) // 3 + (3 if (x // 12) % 3 == 0 else 0)
        rect(hedge, [x, top, x, 214], "e")
    outline(hedge)
    img.alpha_composite(hedge)
    rect(img, [0, 214, W, 256], "H")  # tilled field band behind the front grass
    rect(img, [0, 214, W, 214], "K")
    for y in (224, 238, 252):
        rect(img, [0, y, W, y], "h")
    for row, (y, r) in enumerate(((224, 4), (238, 5), (253, 6))):
        for x in range(10 + row * 9, W, 30 + row * 4):
            small_cabbage(img, x, y, r)
    rect(img, [0, 256, W, H], "G")
    rect(img, [0, 256, W, 256], "K")
    rect(img, [0, 300, W, H], "e")
    rnd, px = random.Random(3), img.load()
    for x in range(0, W, 5):
        px[x + 2, 255] = rgba("G")
        px[x + 2, 254] = rgba("K") if x % 15 == 0 else rgba("G")
    for _ in range(150):
        x, y = rnd.randrange(W), rnd.randrange(262, 296)
        px[x, y] = rgba("e")
        px[x, y + 1] = rgba("e")
    for _ in range(90):
        px[rnd.randrange(W), rnd.randrange(304, H)] = rgba("G")
    for fx in (14, 60, 228, 258):  # tiny wild flowers in the grass
        dots(img, [(fx, 268), (fx - 1, 269), (fx + 1, 269), (fx, 270)], "W")
        dots(img, [(fx, 269)], "y")
    return img


def bg_classroom():
    img = vgradient(canvas(), "Y", "o", 0, 262, bands=4)
    rect(img, [0, 0, W, 40], "s")
    rect(img, [14, 64, 255, 224], "H", "K")  # wooden frame
    rect(img, [15, 65, 254, 66], "Y")
    rect(img, [24, 74, 245, 214], "e", "K")  # green board
    rect(img, [25, 75, 244, 76], "G")
    px, rnd = img.load(), random.Random(2)
    for _ in range(50):  # faint chalk dust
        px[rnd.randrange(30, 240), rnd.randrange(80, 210)] = rgba("w", 90)
    rect(img, [40, 224, 120, 229], "H", "K")  # chalk tray (left part; desk covers the right)
    rect(img, [60, 222, 70, 223], "W")
    rect(img, [0, 262, W, H], "H")
    rect(img, [0, 262, W, 262], "K")
    for y in range(270, H, 14):  # floor boards
        rect(img, [0, y, W, y], "h")
    for x in range(0, W, 46):
        rect(img, [x, 263, x, H], "h")
    # science desk the rearing box sits on: top y=236
    rect(img, [124, 236, 260, 243], "H", "K")
    rect(img, [125, 237, 259, 238], "Y")
    rect(img, [130, 244, 135, 270], "h", "K")
    rect(img, [249, 244, 254, 270], "h", "K")
    return img


def bg_soft():
    img = vgradient(canvas(), "c", "G", 0, 300, bands=6)
    rect(img, [0, 300, W, H], "e")
    big = canvas(W, H)  # large out-of-focus leaf shapes, flat darker band (no blur)
    poly(big, [(0, 70), (40, 50), (70, 80), (40, 120), (0, 130)], "G")
    poly(big, [(270, 200), (220, 230), (210, 280), (250, 300), (270, 300)], "G")
    poly(big, [(0, 240), (30, 250), (40, 290), (0, 300)], "e")
    img.alpha_composite(big)
    px, rnd = img.load(), random.Random(9)
    for _ in range(60):
        px[rnd.randrange(W), rnd.randrange(46, 296)] = rgba("W", 120)
    return img


# ------------------------------------------------------------ butterfly (배추흰나비), side view
# Leg polylines (near side), sprite 44x40, feet on y=39. Far legs = same shifted +3,0 in grey.
LEGS_STAND = [[(28, 30), (32, 33), (34, 37), (35, 39)],   # front
              [(25, 31), (28, 34), (27, 37), (27, 39)],   # middle
              [(23, 31), (19, 34), (17, 37), (16, 39)]]   # hind
LEGS_TAP_FRONT = [(28, 30), (33, 31), (35, 33), (36, 35)]  # front pair lifted 4px
LEGS_FLY = [[(28, 30), (31, 33), (33, 36)],
            [(25, 31), (27, 34), (26, 37)],
            [(23, 31), (20, 34), (19, 37)]]


def bfly(wings="up", legs="stand", glow=False, tongue=None):
    """배추흰나비 side view facing RIGHT, 44x40. Fore- and hindwing are separate outlined layers."""
    img = canvas(44, 40)
    if wings == "up":  # closed above the back: underside view
        fore = [(20, 27), (27, 27), (34, 6), (33, 2), (29, 1), (24, 2), (17, 9), (14, 16), (14, 22)]
        hind = [(9, 27), (24, 27), (25, 19), (21, 13), (15, 13), (10, 17), (8, 23)]
    else:  # half-open downstroke
        fore = [(20, 27), (27, 27), (41, 17), (40, 13), (35, 11), (26, 12), (17, 16), (15, 22)]
        hind = [(8, 28), (24, 28), (22, 21), (16, 19), (9, 20), (5, 24)]
    layer(img, lambda l: poly(l, fore, "W"))
    if wings == "up":  # grey-black apex + two black spots (female 배추흰나비)
        poly(img, [(29, 2), (33, 3), (33, 7), (31, 8), (28, 4)], "g")
        dots(img, [(30, 2), (31, 2), (32, 3), (33, 4)], "d")
        rect(img, [27, 9, 28, 10], "K")
        rect(img, [27, 15, 28, 16], "K")
        line(img, [(26, 25), (30, 10)], "w")  # front-edge shade band
    else:
        poly(img, [(36, 12), (40, 14), (40, 17), (37, 16)], "g")
        dots(img, [(38, 12), (39, 13), (40, 14)], "d")
        rect(img, [31, 14, 32, 15], "K")
        rect(img, [26, 17, 27, 18], "K")
    layer(img, lambda l: poly(l, hind, "W"))
    if wings == "up":
        poly(img, [(10, 23), (24, 23), (24, 26), (10, 26)], "w")
    else:
        poly(img, [(8, 25), (22, 25), (23, 27), (9, 27)], "w")
    def body(l):
        oval(l, [8, 27, 25, 30], "d")  # slender abdomen
        oval(l, [22, 25, 30, 31], "d")  # thorax
        disc(l, 33, 27, 2, "d")  # head
    layer(img, body)
    rect(img, [11, 28, 22, 28], "g")  # body highlight band
    rect(img, [24, 26, 28, 26], "g")
    dots(img, [(34, 26)], "K")  # eye
    dots(img, [(32, 26)], "g")
    for k in (0, 1):  # antennae with clubbed tips (anatomy only)
        x0 = 33 + k
        line(img, [(x0, 24), (x0 + 6, 15 - k * 2)], "d")
        rect(img, [x0 + 6, 14 - k * 2, x0 + 7, 15 - k * 2], "K")
    if legs == "fly":
        sets = LEGS_FLY
    elif legs == "tap":
        sets = [LEGS_TAP_FRONT] + LEGS_STAND[1:]
    else:
        sets = LEGS_STAND
    for color, dx in (("g", 3), ("d", 0)):  # far side first (grey), then near side (dark)
        for leg in sets:
            pts = [(x + dx, y) for x, y in leg]
            line(img, pts, color)
            dots(img, pts[1:-1], "K" if color == "d" else "d")  # joints
            dots(img, [pts[-1]], "y" if glow else "K")  # claw tip
            if glow:  # last segment lit
                a, b = pts[-2], pts[-1]
                dots(img, [((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)], "y")
    if tongue == "coil":
        dots(img, [(34, 29), (35, 30), (36, 30), (37, 31), (37, 32), (36, 33), (35, 33), (34, 32), (35, 31)], "H")
    elif tongue == "out":
        line(img, [(34, 29), (37, 31), (39, 35), (41, 39)], "H")
    return img


# ------------------------------------------------------------ leaves, eggs, caterpillar
def leaf_perch(kind="cabbage"):
    """Leaf seen at a low angle, 84x20: top surface row y=3, underside row y=14, stem on the left."""
    img = canvas(84, 20)
    base, shade, vein = ("G", "e", "W") if kind == "cabbage" else ("e", "N", "G")
    def draw(l):
        line(l, [(0, 10), (8, 9)], "e", 2)
        if kind == "cabbage":  # broad wavy blade
            oval(l, [6, 3, 83, 14], base)
            for x in range(10, 80, 9):
                disc(l, x, 4, 1, base)
        else:  # narrow pointed blade
            poly(l, [(6, 9), (20, 4), (60, 3), (83, 8), (60, 13), (20, 14)], base)
    layer(img, draw)
    recolor(img, base, shade, (0, 10, 84, 20))  # lower band (underside in shadow)
    line(img, [(9, 9), (78, 8)], vein)  # midrib
    if kind == "cabbage":
        for x in range(20, 76, 12):
            line(img, [(x, 9), (x + 5, 5)], vein)
    else:
        for x in range(20, 70, 10):
            line(img, [(x, 9), (x + 6, 6)], "G")
    return img


def leaf_paint():
    """Yellow brush dabs for leaf_perch_other (same 84x20 frame)."""
    img = canvas(84, 20)
    for x, y in ((26, 6), (38, 5), (50, 6), (62, 5), (44, 9), (32, 9), (56, 9)):
        rect(img, [x, y, x + 2, y + 1], "y")
        dots(img, [(x, y)], "Y")
    return img


def leaf_top(kind):
    """Top-view leaf icons, 48x48: 'cabbage' (crinkled round, pale midrib), 'round' (smooth oval, teal),
    'long' (narrow pointed, dark). Shapes clearly differ so the cabbage reads as the right one."""
    img = canvas(48, 48)
    def draw(l):
        line(l, [(24, 47), (24, 38)], "e", 2)
        if kind == "cabbage":
            disc(l, 24, 20, 17, "G")
            for i in range(0, 360, 30):
                a = math.radians(i)
                disc(l, round(24 + 17 * math.cos(a)), round(20 + 17 * math.sin(a)), 3, "G")
        elif kind == "round":
            oval(l, [9, 2, 39, 40], "e")
        else:
            poly(l, [(24, 1), (31, 14), (30, 30), (24, 40), (18, 30), (17, 14)], "B")
    layer(img, draw)
    if kind == "cabbage":
        recolor(img, "G", "e", (0, 26, 48, 48))
        disc(img, 24, 14, 6, "c")  # pale crinkle highlight
        recolor(img, "c", "G")
        line(img, [(24, 38), (24, 6)], "W", 2)
        for y in (14, 22, 30):
            line(img, [(24, y + 4), (13, y - 2)], "W")
            line(img, [(25, y + 4), (35, y - 2)], "W")
    elif kind == "round":
        recolor(img, "e", "N", (25, 0, 48, 48))
        line(img, [(24, 38), (24, 4)], "G")
        for y in (12, 20, 28):
            line(img, [(24, y + 3), (14, y - 3)], "G")
            line(img, [(24, y + 3), (34, y - 3)], "G")
    else:
        recolor(img, "B", "N", (25, 0, 48, 48))
        line(img, [(24, 39), (24, 3)], "b")
    return img


def leaf_big(bites=0):
    """Close-up cabbage leaf, 150x110 (underside view, midrib diagonal). bites: 0/1/2 half-moon holes."""
    img = canvas(150, 110)
    def draw(l):
        line(l, [(0, 104), (14, 92)], "e", 4)
        oval(l, [8, 6, 146, 104], "G")
        for i in range(0, 360, 24):
            a = math.radians(i)
            disc(l, round(77 + 69 * math.cos(a)), round(55 + 49 * math.sin(a)), 5, "G")
    lay = canvas(150, 110)
    draw(lay)
    if bites:  # punch half-moon holes out of the right edge
        px = lay.load()
        for (bx, by) in [(134, 32), (140, 64)][:bites]:
            for y in range(by - 15, by + 16):
                for x in range(bx - 15, min(150, bx + 16)):
                    if 0 <= y < 110 and (x - bx) ** 2 + (y - by) ** 2 <= 196:
                        px[x, y] = (0, 0, 0, 0)
    outline(lay)
    img.alpha_composite(lay)
    recolor(img, "G", "e", (0, 70, 150, 110))
    line(img, [(14, 92), (134, 22)], "W", 2)  # midrib
    for t in (0.25, 0.45, 0.65, 0.85):
        x, y = round(14 + 120 * t), round(92 - 70 * t)
        line(img, [(x, y), (x - 10, y - 24)], "W")
        line(img, [(x, y), (x + 22, y + 14)], "W")
    return img


def egg(big=False):
    """배추흰나비 egg: upright bottle shape, yellow, ribbed. 5x9 (small) or 9x16 (close-up)."""
    if not big:
        return from_ascii([
            "..K..",
            ".KyK.",
            ".KYK.",
            "KyYyK",
            "KyYyK",
            "KyYyK",
            "KyyyK",
            ".KoK.",
            "..K..",
        ])
    return from_ascii([
        "...KKK...",
        "...KyK...",
        "..KyYyK..",
        "..KyYyK..",
        ".KyoYoyK.",
        ".KyoYoyK.",
        ".KyoYoyK.",
        "KyyoYoyyK",
        "KyyoYoyyK",
        "KyyoYoyyK",
        "KyyoyoyyK",
        "KoyoyoyoK",
        ".KoyyyoK.",
        ".KooooK..",
        "..KKKKK..",
        ".........",
    ])


def caterpillar(scrunch=False):
    """Green 배추흰나비 caterpillar facing RIGHT, 28x10, feet on the last row. scrunch=True arches the middle."""
    img = canvas(28, 10)
    def draw(l):
        if scrunch:
            for i, x in enumerate(range(3, 22, 3)):
                y = 6 - [0, 1, 3, 4, 3, 1, 0][i]
                disc(l, x + 2, y, 2, "G")
            disc(l, 23, 6, 3, "G")
        else:
            rect(l, [1, 4, 22, 8], "G")
            disc(l, 23, 6, 3, "G")
    layer(img, draw)
    px = img.load()
    for x in range(4, 22, 3):  # segment bands
        for y in range(0, 10):
            if px[x, y][3] == 255 and px[x, y][:3] == rgba("G")[:3]:
                px[x, y] = rgba("e")
    for x in range(1, 23):  # lower shade + yellow side line
        for y in range(10):
            if px[x, y][3] == 255 and px[x, y][:3] in (rgba("G")[:3], rgba("e")[:3]):
                if y + 1 < 10 and px[x, y + 1][:3] == rgba("K")[:3] and px[x, y + 1][3]:
                    px[x, y] = rgba("e")
    dots(img, [(25, 5)], "K")
    if not scrunch:
        for x in range(3, 22, 2):
            dots(img, [(x, 6)], "Y") if x % 4 == 1 else None
    return img


def larva_icon():
    return from_ascii([
        "..............KK.",
        ".KKKKKKKKKKKKKGGK",
        "KGeGeGeGeGeGeGGKK",
        "KGGGGGGGGGGGGGGGK",
        ".KKKKKKKKKKKKKKK.",
    ])


def pupa():
    return from_ascii([
        "....KK....",
        "...KGGK...",
        "..KGGGGK..",
        ".KGGYGGeK.",
        "KGGGYGGeK.",
        ".KGGYGeK..",
        ".KGGGGeK..",
        "..KGGeK...",
        "..KGeK....",
        "...KK.....",
    ])


def adult_icon():
    """Tiny top-view 배추흰나비 for the lifecycle row, 15x11."""
    return from_ascii([
        "...K.....K.....",
        "KKKgK...KgKKK..",
        "KWWgK.K.KgWWK..",
        "KWKWWKdKWWKWK..",
        "KWWWWKdKWWWWK..",
        ".KWWWKdKWWWK...",
        "..KWWKdKWWK....",
        ".KWWWKdKWWWK...",
        ".KWWK.K.KWWK...",
        "..KK.....KK....",
        "...............",
    ])


def icon_frame(sprite):
    """Lifecycle icon, 20x20 dark tile with the sprite centred."""
    img = canvas(20, 20)
    rect(img, [0, 0, 19, 19], "N", "K")
    rect(img, [1, 1, 18, 1], "B")
    img.alpha_composite(sprite, ((20 - sprite.width) // 2, (20 - sprite.height) // 2))
    return img


def mini_arrow():
    return from_ascii([
        "...K...",
        "KKKWK..",
        "KWWWWK.",
        "KKKWK..",
        "...K...",
    ])


# ------------------------------------------------------------ lens: leg tip with taste hairs
SEGS = [(30, 20, 46, 46), (48, 48, 64, 70), (66, 72, 80, 92), (82, 94, 96, 110)]  # tarsus segments (x0,y0,x1,y1)
LENS_HAIRS = [((36, 42), (31, 47)), ((42, 46), (38, 52)), ((54, 66), (49, 71)), ((60, 70), (57, 76)),
              ((70, 88), (65, 92)), ((76, 91), (73, 97)), ((86, 106), (82, 110)), ((92, 109), (90, 114)),
              ((44, 28), (50, 24)), ((60, 52), (66, 49)), ((76, 76), (82, 74)), ((92, 98), (97, 96))]


def lens(on=False):
    """Magnified leg tip in a round lens, 150x150 (centre 75,75, inner r 66). Thin jointed tarsus comes
    from the top-left, ends in two small claws touching the leaf at (98,113); short hairs stick out."""
    img = canvas(150, 150)
    inner = vgradient(canvas(150, 150), "W", "c", 0, 150, bands=5)
    rect(inner, [0, 113, 150, 150], "G")  # leaf surface
    rect(inner, [0, 113, 150, 113], "e")
    rect(inner, [0, 128, 150, 150], "e")
    rnd, ip = random.Random(5), inner.load()
    for _ in range(60):
        ip[rnd.randrange(150), rnd.randrange(116, 127)] = rgba("W")
    leg = canvas(150, 150)
    line(leg, [(0, 0), (34, 26)], "d", 9)  # tibia end entering the lens
    for x0, y0, x1, y1 in SEGS:
        line(leg, [(x0 + 3, y0 + 3), (x1 - 3, y1 - 3)], "d", 7 if x0 < 60 else 5)
    for (x0, y0, x1, y1), nxt in zip(SEGS, SEGS[1:] + [None]):  # thin joints link the segments
        if nxt:
            line(leg, [(x1 - 3, y1 - 3), (nxt[0] + 3, nxt[1] + 3)], "d", 3)
    line(leg, [(94, 108), (96, 113), (99, 112)], "d", 2)  # claws
    line(leg, [(94, 108), (101, 110), (102, 113)], "d", 2)
    outline(leg)
    hairs = canvas(150, 150)
    for a, b in LENS_HAIRS:
        line(hairs, [a, b], "y" if on else "w")
        dots(hairs, [b], "y" if on else "W")
    inner.alpha_composite(leg)
    for x0, y0, x1, y1 in SEGS:  # highlight band along the top of each segment
        line(inner, [(x0 + 5, y0 + 2), (x1 - 4, y1 - 6)], "g")
    inner.alpha_composite(hairs)
    px, ipx = img.load(), inner.load()
    for y in range(150):
        for x in range(150):
            if (x - 75) ** 2 + (y - 75) ** 2 <= 66 * 66 + 66:
                px[x, y] = ipx[x, y]
    ring = canvas(150, 150)
    rp = ring.load()
    for y in range(150):
        for x in range(150):
            dd = (x - 75) ** 2 + (y - 75) ** 2
            if 67 * 67 <= dd <= 72 * 72 + 72:
                rp[x, y] = rgba("g" if dd > 70 * 70 else "w")
    outline(ring)
    img.alpha_composite(ring)
    dots(img, [(36, 30), (35, 31), (34, 32), (33, 33)], "W")
    return img


def hair_glow():
    return from_ascii([".y.", "yWy", ".y."])


def taste_dot():
    """Taste particle (green-yellow), 4x4."""
    return from_ascii([
        ".KK.",
        "KGyK",
        "KyGK",
        ".KK.",
    ])


# ------------------------------------------------------------ props
def flower():
    """Side-view garden flower, 48x60: magenta petals, yellow disc; disc top row y=10, centre x=24."""
    img = canvas(48, 60)
    def draw(l):
        line(l, [(24, 16), (24, 59)], "e", 3)
        oval(l, [8, 36, 23, 44], "G")
        oval(l, [26, 44, 41, 52], "G")
        oval(l, [2, 9, 45, 20], "p")
        for x in range(4, 45, 6):
            disc(l, x, 18, 2, "p")
    layer(img, draw)
    rect(img, [12, 10, 36, 12], "y")
    rect(img, [14, 13, 34, 13], "o")
    recolor(img, "p", "r", (0, 17, 48, 22))
    line(img, [(11, 40), (22, 40)], "e")
    line(img, [(28, 48), (39, 48)], "e")
    return img


def rear_box():
    """Clear rearing box with a cabbage leaf inside, 70x50; bottom row sits on the desk."""
    img = canvas(70, 50)
    rect(img, [1, 6, 68, 49], None, "K")
    glass = canvas(70, 50)
    rect(glass, [2, 7, 67, 48], "c")
    glass.putalpha(glass.getchannel("A").point(lambda a: 80 if a else 0))
    img.alpha_composite(glass)
    img.alpha_composite(leaf_top("cabbage").crop((0, 0, 48, 42)), (11, 7))
    rect(img, [0, 0, 69, 6], "w", "K")  # lid with air holes
    rect(img, [1, 1, 68, 1], "W")
    for x in range(8, 64, 8):
        dots(img, [(x, 3), (x + 1, 3)], "d")
    line(img, [(5, 10), (5, 44)], "W")  # glass glints
    line(img, [(8, 10), (8, 20)], "W")
    rect(img, [1, 48, 68, 49], "K")
    return img


def brush():
    """Paint brush, 30x30, bristles bottom-right dipped in yellow."""
    img = canvas(30, 30)
    def draw(l):
        line(l, [(2, 2), (18, 18)], "H", 3)
        line(l, [(18, 18), (21, 21)], "w", 4)
        line(l, [(21, 21), (26, 26)], "y", 4)
    layer(img, draw)
    dots(img, [(3, 2), (6, 5), (9, 8)], "o")
    dots(img, [(27, 27)], "o")
    return img


def ripple():
    """Tap ripple dots on the leaf surface, 15x5 (centre (7,2) under the foot)."""
    return from_ascii([
        "...............",
        ".W...........W.",
        "..W..W...W..W..",
        "...W..W.W..W...",
        "...............",
    ])


def red_x():
    img = canvas(17, 17)
    px = img.load()
    for i in range(17):
        for j in (i, 16 - i):
            for dx in (-2, -1, 0, 1, 2):
                x = j + dx
                if 0 <= x < 17:
                    px[x, i] = rgba("K" if abs(dx) == 2 else "R")
    return img


def check_green():
    return from_ascii([
        "........KKK",
        ".......KGGK",
        "......KGGK.",
        "KKK..KGGK..",
        "KGGKKGGK...",
        ".KGGGGK....",
        "..KGGK.....",
        "...KK......",
    ])


def plate(w, fill="N"):
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def checklist():
    """Paper panel 180x58 for two engine-text rows at y≈15, 42 (text includes '+')."""
    img = canvas(180, 58)
    rect(img, [1, 1, 179, 57], "K")
    rect(img, [0, 0, 178, 56], "W", "K")
    rect(img, [1, 1, 177, 3], "Y")
    rect(img, [1, 54, 177, 55], "w")
    rect(img, [8, 29, 170, 29], "w")
    return img


if __name__ == "__main__":
    out = {
        "bg_garden.png": bg_garden(), "bg_classroom.png": bg_classroom(), "bg_soft.png": bg_soft(),
        "bfly_up.png": bfly("up", "fly"), "bfly_mid.png": bfly("mid", "fly"),
        "bfly_perch.png": bfly("up", "stand"), "bfly_perch_glow.png": bfly("up", "stand", glow=True),
        "bfly_tap.png": bfly("up", "tap"),
        "bfly_coil.png": bfly("up", "stand", tongue="coil"), "bfly_sip.png": bfly("up", "stand", tongue="out"),
        "leaf_perch.png": leaf_perch("cabbage"), "leaf_perch_other.png": leaf_perch("other"),
        "leaf_paint.png": leaf_paint(),
        "leaf_cabbage.png": leaf_top("cabbage"), "leaf_round.png": leaf_top("round"), "leaf_long.png": leaf_top("long"),
        "leaf_big.png": leaf_big(0), "leaf_big_eaten1.png": leaf_big(1), "leaf_big_eaten2.png": leaf_big(2),
        "egg.png": egg(False), "egg_big.png": egg(True),
        "caterpillar.png": caterpillar(False), "caterpillar_b.png": caterpillar(True),
        "icon_egg.png": icon_frame(egg(False)), "icon_larva.png": icon_frame(larva_icon()),
        "icon_pupa.png": icon_frame(pupa()), "icon_adult.png": icon_frame(adult_icon()),
        "mini_arrow.png": mini_arrow(),
        "lens_leg.png": lens(False), "lens_leg_on.png": lens(True),
        "hair_glow.png": hair_glow(), "taste_dot.png": taste_dot(),
        "flower.png": flower(), "rear_box.png": rear_box(), "brush.png": brush(), "ripple.png": ripple(),
        "red_x.png": red_x(), "check_green.png": check_green(),
        "plate_wide.png": plate(170), "plate_small.png": plate(96), "checklist.png": checklist(),
    }
    allowed = {rgba(v)[:3] for v in PAL}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or name.startswith("lens_") or not bad, (name, bad)  # bg/lens interiors use banded blends
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
    print("LENS_HAIRS tips:", [b for _, b in LENS_HAIRS])
