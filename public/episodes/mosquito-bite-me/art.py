"""Episode art: 모기는 왜 나만 물까?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/mosquito-bite-me/art.py

Content rules baked into the set (storyboard 작화 주의):
- ONE generic mosquito design for every sprite (grey-brown body, plain darker segment bands, clear wings).
  No species markings (no white leg/body stripes); no species name anywhere.
- Male vs female differ only by antennae: male = bushy feathery, female = sparse short hairs. Same body.
- CO2 reaction = antennae lit (mosq_ant_*). Odor reaction = short palps beside the proboscis lit (mosq_palp_*).
- Friends are ordinary kids (not 누리, who is the fixed brand sprite: use type "hero"). Bites are separate
  bite.png overlays so the animator can give 누리 3 and each friend 0~1 (never "nobody but me").
- No numbers, X marks, skulls. "근거 약함" is a stamp (no '거짓'). Other labels are engine text on plate_*.png.

Backdrops (270x480):
  bg_room : hook, twist, explain①②③⑤, answer①. Summer-night bedroom, window+moon top right
            (window x 168..246, y 64..150). Floor line y=256 -> hero/friend scale 3 centre y=220.
  bg_soft : basics, explain④, answer② close-ups. Plain banded night blue, free area y 44..290.

People (16x24, same grid as hero; place at scale 3, centre y=220 on bg_room):
  friend_a.png (dark hair, green shirt), friend_b.png (brown hair, orange shirt), *_sil.png = dark silhouettes.
  Bite spots in 16x24 sprite coords (same for hero and friends): left arm (2,16), right arm (13,16),
  cheek (3,10), neck (8,12). At scale 3 centre (cx,cy): screen = (cx + (px-7.5)*3, cy + (py-11.5)*3).
  bite.png (5x5) placed at scale 2 on those points.

Mosquito, big (36x28, facing RIGHT; every *_l.png is the mirrored facing-LEFT copy, same size):
  mosq_up / mosq_mid : flight frames, swap every ~0.1s. mosq_land: standing, feet on the last row (y=27)
  mosq_female (= land, sparse antennae) / mosq_male (bushy antennae, standing).
  mosq_ant  : flying, antennae lit yellow (CO2).  mosq_palp: flying, palps lit yellow (odor).
  Proboscis tip at (35,18) (facing right) / (0,18) (left).
Mosquito, small (13x9) for room shots: mosq_s_up / mosq_s_mid (+ _l). Proboscis tip (12,5) / (0,5).
Props: flower.png (32x44, flower top row y=8, centre x=16: male feet line), blood_drop (9x12), eggs (24x14),
  arrow (16x9, points right), heart (9x8), co2_puff (22x14 grey dotted puff), heat_wave (15x22),
  smell_green / smell_purple (26x22), icon_breath / icon_heat / icon_smell (24x24 tiles),
  skin_big (200x100: skin surface row y=40, oil spots on it at x 40/100/160), oil_drop (12x7), germ_a / germ_b (9x6),
  bar_chart (130x96, bars: left green = 누리 (x 30..54), right purple = 친구 (x 76..100); label under each at y≈88),
  checklist (200x58: text rows at y≈15, 42), card_o (64x72, "O형?" baked), stamp (78x28, "근거 약함" baked),
  plate_small (64x16), plate_wide (170x16).
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, vgradient, from_ascii, save, rgba, text  # noqa: E402
from PIL import ImageDraw, ImageOps  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def oval(img, box, fill):
    ImageDraw.Draw(img).ellipse(box, fill=rgba(fill))  # PIL primitives are aliased: crisp pixels


def poly(img, pts, fill):
    ImageDraw.Draw(img).polygon(pts, fill=rgba(fill))


def line(img, pts, color, width=1):
    ImageDraw.Draw(img).line(pts, fill=rgba(color), width=width)


def dots(img, pts, color, a=255):
    px = img.load()
    for p in pts:
        px[p] = rgba(color, a)


def disc(img, cx, cy, r, color):
    px = img.load()
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            if 0 <= x < img.width and 0 <= y < img.height and (x - cx) ** 2 + (y - cy) ** 2 <= r * r + r:
                px[x, y] = rgba(color)
    return img


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour)."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


def layer(img, draw):
    lay = canvas(img.width, img.height)
    draw(lay)
    outline(lay)
    img.alpha_composite(lay)


# ------------------------------------------------------------ backgrounds
def bg_room():
    img = vgradient(canvas(), "K", "N", 0, 256, bands=6)
    # window with night sky and moon
    rect(img, [164, 60, 250, 154], "H", "K")
    rect(img, [168, 64, 246, 150], "K")
    vgradient_box(img, [169, 65, 245, 149], "K", "N")
    disc(img, 222, 88, 9, "Y")
    disc(img, 218, 85, 3, "W")
    dots(img, [(184, 76), (200, 110), (178, 130), (236, 124), (192, 96)], "W")
    rect(img, [206, 64, 207, 150], "H")  # mullion
    rect(img, [168, 106, 246, 107], "H")
    rect(img, [162, 150, 252, 156], "H", "K")  # sill
    # curtains
    for x0 in (150, 246):
        def cur(l, x0=x0):
            rect(l, [x0, 54, x0 + 14, 176], "p")
        layer(img, cur)
        for x in range(x0 + 3, x0 + 14, 4):
            line(img, [(x, 56), (x, 175)], "r")
    rect(img, [146, 50, 266, 53], "w", "K")  # rod
    # wall poster (plain, no text) and a night light
    rect(img, [24, 84, 74, 134], "d", "K")
    rect(img, [28, 88, 70, 130], "N")
    disc(img, 49, 105, 9, "e")
    poly(img, [(28, 130), (46, 112), (58, 122), (70, 108), (70, 130)], "G")
    # floor
    rect(img, [0, 244, W, 255], "d")
    rect(img, [0, 244, W, 244], "K")
    rect(img, [0, 256, W, H], "H")
    rect(img, [0, 256, W, 256], "K")
    for y in range(266, H, 14):
        rect(img, [0, y, W, y], "h")
    for i, y in enumerate(range(257, H, 14)):
        for x in range((i * 23) % 60, W, 60):
            rect(img, [x, y, x, y + 8], "h")
    # moonlight patch on the floor (translucent, banded)
    patch = canvas()
    poly(patch, [(150, 262), (236, 262), (250, 296), (140, 296)], "Y")
    patch.putalpha(patch.getchannel("A").point(lambda a: 40 if a else 0))
    img.alpha_composite(patch)
    return img


def vgradient_box(img, box, top, bottom, bands=4):
    x0, y0, x1, y1 = box
    sub = vgradient(canvas(x1 - x0 + 1, y1 - y0 + 1), top, bottom, bands=bands)
    img.alpha_composite(sub, (x0, y0))


def bg_soft():
    img = vgradient(canvas(), "N", "B", 0, 300, bands=6)
    rect(img, [0, 300, W, H], "K")
    px, rnd = img.load(), random.Random(4)
    for _ in range(50):
        px[rnd.randrange(W), rnd.randrange(46, 296)] = rgba("c", 110)
    return img


# ------------------------------------------------------------ people
FRIEND = [
    "................",
    "....KKKKKKKK....",
    "...KhhhhhhhhK...",
    "..KhhhhhhhhhhK..",
    "..KhhhhhhhhhhK..",
    "..KhhhhhhhhhhK..",
    "..KhSSSSSShhhK..",
    "..KSSSSSSSSShK..",
    "..KSSKSSSSKSSK..",
    "..KSSKSSSSKSSK..",
    "..KsSSSSSSSSsK..",
    "...KsSSKKSSsK...",
    "....KKSSSSKK....",
    "...KTTTTTTTTK...",
    "..KTTTTTTTTTTK..",
    ".KTTTTTTTTTTTTK.",
    ".KSKTTTTTTTTKSK.",
    ".KSKtttttttKKSK.",
    "..KKNNNNNNNNKK..",
    "...KNNNKKNNNK...",
    "...KNNNKKNNNK...",
    "...KSSSKKSSSK...",
    "..KWWWWKKWWWWK..",
    "..KKKKK..KKKKK..",
]


def friend(hair, shirt, shade, pony=False):
    rows = [r.replace("h", "1").replace("T", "2").replace("t", "3") for r in FRIEND]
    if pony:  # side ponytail
        rows[4] = rows[4][:13] + "K1K"
        rows[5] = rows[5][:13] + "K1K"
        rows[6] = rows[6][:13] + "KK."
    return from_ascii(rows, {"1": PAL[hair], "2": PAL[shirt], "3": PAL[shade]})


def silhouette(img):
    out = img.copy()
    px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            if px[x, y][3] and px[x, y][:3] != rgba("K")[:3]:
                px[x, y] = rgba("d")
    return out


def bite():
    return from_ascii([
        ".KKK.",
        "KRRRK",
        "KRpRK",
        "KRRRK",
        ".KKK.",
    ])


# ------------------------------------------------------------ mosquito (one design)
LEG_STAND = [[(25, 17), (29, 20), (32, 24), (34, 27)],   # front
             [(22, 17), (23, 21), (22, 24), (21, 27)],   # middle
             [(20, 17), (15, 13), (10, 20), (6, 27)]]    # hind (high knee)
LEG_FLY = [[(25, 17), (28, 21), (29, 26)],
           [(22, 17), (21, 21), (19, 26)],
           [(20, 17), (14, 20), (8, 24)]]


def mosq(wing="up", legs="fly", ant="female", lit=None):
    img = canvas(36, 28)
    # wing first so the translucent pixels never blend over body/legs
    wl = canvas(36, 28)
    if wing == "up":
        pts = [(20, 11), (15, 4), (9, 1), (6, 2), (9, 6), (17, 11)]
    else:
        pts = [(20, 11), (11, 9), (2, 8), (1, 10), (6, 12), (17, 12)]
    poly(wl, pts, "c")
    wl.putalpha(wl.getchannel("A").point(lambda a: 120 if a else 0))
    edge = canvas(36, 28)
    poly(edge, pts, "c")
    outline(edge, "w")
    ep = edge.load()
    for y in range(28):
        for x in range(36):
            if ep[x, y][:3] == rgba("c")[:3]:
                ep[x, y] = (0, 0, 0, 0)
    img.alpha_composite(wl)
    img.alpha_composite(edge)
    # far-side legs first (grey), shifted
    sets = LEG_STAND if legs == "stand" else LEG_FLY
    for leg in sets:
        line(img, [(x - 2, y) for x, y in leg], "d")
    # slim abdomen + humped thorax, then the head as its own outlined layer so it reads separately
    def body(l):
        poly(l, [(18, 13), (18, 17), (10, 18), (3, 17), (2, 16), (4, 14), (10, 13)], "g")
        oval(l, [15, 8, 23, 17], "g")
    layer(img, body)
    for x in (5, 8, 11, 14):  # plain darker segment bands (no species striping)
        line(img, [(x, 14), (x, 17)], "d")
    line(img, [(17, 9), (21, 9)], "w")  # thorax highlight
    line(img, [(16, 16), (22, 16)], "d")  # thorax shade
    layer(img, lambda l: disc(l, 26, 13, 2, "g"))
    dots(img, [(27, 12), (27, 13), (28, 13), (26, 12)], "K")  # big compound eye
    dots(img, [(25, 12)], "w")
    # proboscis (long) + palps (short, just under it)
    line(img, [(29, 14), (35, 18)], "w")
    line(img, [(29, 15), (31, 17)], "y" if lit == "palp" else "H")
    # antennae
    ac = "y" if lit == "ant" else "w"
    tips = [(29, 3), (33, 6)] if ant == "male" else [(29, 5), (32, 7)]
    for tx, ty in tips:
        line(img, [(27, 10), (tx, ty)], ac)
    for tx, ty in tips:
        for t in ((0.35, 0.65, 0.95) if ant == "male" else (0.6,)):
            x, y = round(27 + (tx - 27) * t), round(10 + (ty - 10) * t)
            if ant == "male":  # feathery whorls
                dots(img, [(x - 2, y - 1), (x - 1, y - 1), (x + 1, y + 1), (x + 2, y + 1)], "W")
            else:  # sparse short hairs
                dots(img, [(x - 1, y), (x + 1, y)], ac)
    # near-side legs, feet
    for leg in sets:
        line(img, leg, "w")
        dots(img, [leg[-1]], "K")
    if lit:  # small spark next to the lit organ
        sx, sy = (33, 3) if lit == "ant" else (33, 20)
        dots(img, [(sx, sy - 1), (sx - 1, sy), (sx + 1, sy), (sx, sy + 1)], "Y")
    return img


def mosq_small(wing="up"):
    """Room-shot mosquito: light body/legs with a light cyan rim so it reads on the navy night wall."""
    top = [
        ".....cc......",
        "....cWWc.....",
        "...cWWc...c..",
        "cc.cWc...c...",
        "cwcccccccwc..",
    ] if wing == "up" else [
        ".............",
        ".............",
        "..........c..",
        "cccccc...c...",
        "cWWWWWcccwc..",
    ]
    return from_ascii(top + [
        ".cwgwgwwwKcww",
        "..ccccccccw..",
        "....w.w.w....",
        "...w..w..w...",
    ])


# ------------------------------------------------------------ props
def flower():
    img = canvas(32, 44)
    def draw(l):
        line(l, [(16, 12), (16, 43)], "e", 2)
        oval(l, [4, 26, 15, 32], "G")
        oval(l, [18, 33, 29, 39], "G")
        oval(l, [1, 8, 30, 16], "W")
        for x in range(3, 30, 5):
            disc(l, x, 14, 2, "W")
    layer(img, draw)
    rect(img, [10, 8, 22, 10], "y")
    rect(img, [11, 11, 21, 11], "o")
    for x in range(4, 30, 5):
        dots(img, [(x, 16)], "w")
    return img


def blood_drop():
    return from_ascii([
        "....K....",
        "...KRK...",
        "...KRK...",
        "..KRRRK..",
        "..KRRRK..",
        ".KRWRRRK.",
        ".KWRRRRK.",
        "KRWRRRRRK",
        "KRRRRRRrK",
        "KRRRRRrrK",
        ".KrRRrrK.",
        "..KKKKK..",
    ])


def eggs():
    img = canvas(24, 14)
    def draw(l):
        for i, (x, y) in enumerate([(3, 8), (7, 9), (11, 8), (15, 9), (19, 8), (5, 4), (9, 5), (13, 4), (17, 5), (11, 1)]):
            oval(l, [x - 2, y - 1, x + 2, y + 2], "g")
    layer(img, draw)
    for x, y in [(3, 8), (7, 9), (11, 8), (15, 9), (19, 8), (5, 4), (9, 5), (13, 4), (17, 5), (11, 1)]:
        dots(img, [(x - 1, y)], "w")
    return img


def arrow():
    return from_ascii([
        ".........K......",
        ".........KK.....",
        "KKKKKKKKKKyK....",
        "KyyyyyyyyyyyK...",
        "KyyyyyyyyyyyyK..",
        "KoooooooooooK...",
        "KKKKKKKKKKoK....",
        ".........KK.....",
        ".........K......",
    ])


def heart():
    return from_ascii([
        ".KK.KK...",
        "KpWKppK..",
        "KpppppK..",
        "KpppppK..",
        ".KpppK...",
        "..KpK....",
        "...K.....",
        ".........",
    ])


def co2_puff():
    """Grey dotted puff: dashed outline only, light translucent fill."""
    img = canvas(22, 14)
    fill = canvas(22, 14)
    for cx, cy, r in ((6, 8, 4), (11, 6, 5), (16, 8, 4)):
        disc(fill, cx, cy, r, "w")
    fill.putalpha(fill.getchannel("A").point(lambda a: 70 if a else 0))
    img.alpha_composite(fill)
    edge = canvas(22, 14)
    for cx, cy, r in ((6, 8, 4), (11, 6, 5), (16, 8, 4)):
        disc(edge, cx, cy, r, "w")
    outline(edge, "W")
    px, ep = img.load(), edge.load()
    for y in range(14):
        for x in range(22):
            if ep[x, y][:3] == rgba("W")[:3] and ep[x, y][3] and (x + y) % 2 == 0:
                px[x, y] = rgba("W")
    return img


def heat_wave():
    img = canvas(15, 22)
    for x0, col in ((2, "o"), (7, "y"), (12, "o")):
        pts = [(x0 + (1 if (y // 3) % 2 else -1), y) for y in range(1, 21, 3)]
        line(img, pts, col)
    return img


def smell(col, hi):
    img = canvas(26, 22)
    haze = canvas(26, 22)
    for cx, cy, r in ((8, 13, 6), (14, 9, 7), (19, 13, 5)):
        disc(haze, cx, cy, r, col)
    haze.putalpha(haze.getchannel("A").point(lambda a: 60 if a else 0))
    img.alpha_composite(haze)
    def draw(l):
        for x, y in ((5, 12), (10, 6), (15, 11), (20, 7), (8, 17), (17, 16), (13, 2), (21, 13)):
            rect(l, [x, y, x + 1, y + 1], col)
    layer(img, draw)
    px = img.load()
    for y in range(22):
        for x in range(26):
            if px[x, y][:3] == rgba(col)[:3] and px[x, y][3] == 255 and px[x - 1, y][:3] == rgba("K")[:3] and px[x, y - 1][:3] == rgba("K")[:3]:
                px[x, y] = rgba(hi)
    return img


def tile(draw):
    img = canvas(24, 24)
    rect(img, [0, 0, 23, 23], "N", "K")
    rect(img, [1, 1, 22, 1], "B")
    draw(img)
    return img


def icon_breath(img):  # mouth + three breath lines
    rect(img, [4, 9, 7, 14], "S", "K")
    for y, w in ((8, 10), (11, 13), (14, 9)):
        line(img, [(10, y), (10 + w, y)], "W")
    dots(img, [(20, 8), (21, 14)], "w")


def icon_heat(img):  # thermometer
    rect(img, [10, 3, 14, 15], "W", "K")
    disc(img, 12, 17, 4, "K")
    disc(img, 12, 17, 3, "R")
    rect(img, [11, 8, 13, 15], "R")
    for y in (6, 9, 12):
        dots(img, [(15, y), (16, y)], "w")


def icon_smell(img):  # green dot cloud
    for x, y in ((6, 14), (10, 9), (14, 13), (17, 7), (8, 18), (16, 17), (12, 4)):
        rect(img, [x, y, x + 1, y + 1], "G")
        dots(img, [(x, y)], "c")


def skin_big():
    img = canvas(200, 100)
    def draw(l):
        poly(l, [(0, 42)] + [(x, 40 + (1 if (x // 10) % 2 else 0)) for x in range(0, 200, 10)] + [(199, 41), (199, 99), (0, 99)], "S")
    layer(img, draw)
    rect(img, [1, 58, 198, 76], "s")
    rect(img, [1, 77, 198, 98], "o")
    rect(img, [1, 98, 198, 98], "K")
    for x in range(8, 200, 18):  # skin texture lines
        line(img, [(x, 46), (x + 6, 50)], "s")
    for x0 in (40, 100, 160):  # pores with oil glands below
        line(img, [(x0, 42), (x0, 70)], "s", 2)
        oval(img, [x0 - 6, 68, x0 + 6, 80], "y")
        dots(img, [(x0 - 3, 70)], "Y")
    return img


def oil_drop():
    return from_ascii([
        "..KKKKKK..K.",
        ".KYWyyyyKK..",
        "KyWyyyyyyyK.",
        "KyyyyyyyyoK.",
        ".KyyyyyyooK.",
        "..KKKKKKKK..",
        "............",
    ])


def germ(frame):
    if frame == 0:
        return from_ascii([
            ".KKKKKK..",
            "KGcGGGGK.",
            "KGGGeGGKK",
            "KGGGGGeK.",
            ".KKKKKK..",
            ".........",
        ])
    return from_ascii([
        "..KKKKKK.",
        ".KGcGGGGK",
        "KKGGeGGGK",
        ".KGGGGeGK",
        "..KKKKKK.",
        ".........",
    ])


def bar_chart():
    img = canvas(130, 96)
    rect(img, [0, 0, 129, 95], "W", "K")
    rect(img, [1, 1, 128, 3], "Y")
    line(img, [(14, 12), (14, 80), (120, 80)], "d", 2)
    for x0, top, col, hi in ((30, 30, "G", "c"), (76, 42, "p", "W")):  # 누리 a bit higher, not dramatic
        rect(img, [x0, top, x0 + 24, 80], col, "K")
        rect(img, [x0 + 1, top + 1, x0 + 23, top + 2], hi)
    return img


def checklist():
    img = canvas(200, 58)
    rect(img, [1, 1, 199, 57], "K")
    rect(img, [0, 0, 198, 56], "W", "K")
    rect(img, [1, 1, 197, 3], "Y")
    rect(img, [1, 54, 197, 55], "w")
    rect(img, [8, 29, 190, 29], "w")
    return img


def card_o():
    img = canvas(64, 72)
    rect(img, [2, 2, 63, 71], "K")
    rect(img, [0, 0, 61, 69], "W", "K")
    rect(img, [1, 1, 60, 4], "w")
    b = blood_drop()
    img.alpha_composite(b, (26, 12))
    text(img, (31, 48), "O형?", 12, "R", anchor="mm")
    return img


def stamp():
    img = canvas(78, 28)
    rect(img, [0, 0, 77, 27], None, "K")
    rect(img, [1, 1, 76, 26], None, "R")
    rect(img, [2, 2, 75, 25], None, "R")
    rect(img, [3, 3, 74, 24], None, "K")
    text(img, (39, 14), "근거 약함", 12, "R", anchor="mm")
    return img


def plate(w):
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], "N", "K")
    rect(img, [1, 1, w - 2, 1], "b")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


if __name__ == "__main__":
    fa, fb = friend("h", "G", "e"), friend("H", "o", "r", pony=True)
    out = {
        "bg_room.png": bg_room(), "bg_soft.png": bg_soft(),
        "friend_a.png": fa, "friend_b.png": fb,
        "friend_a_sil.png": silhouette(fa), "friend_b_sil.png": silhouette(fb),
        "bite.png": bite(),
        "mosq_up.png": mosq("up"), "mosq_mid.png": mosq("mid"),
        "mosq_land.png": mosq("up", "stand"),
        "mosq_female.png": mosq("up", "stand", "female"), "mosq_male.png": mosq("up", "stand", "male"),
        "mosq_ant.png": mosq("mid", lit="ant"), "mosq_palp.png": mosq("mid", lit="palp"),
        "mosq_s_up.png": mosq_small("up"), "mosq_s_mid.png": mosq_small("mid"),
        "flower.png": flower(), "blood_drop.png": blood_drop(), "eggs.png": eggs(), "arrow.png": arrow(),
        "heart.png": heart(), "co2_puff.png": co2_puff(), "heat_wave.png": heat_wave(),
        "smell_green.png": smell("G", "c"), "smell_purple.png": smell("p", "W"),
        "icon_breath.png": tile(icon_breath), "icon_heat.png": tile(icon_heat), "icon_smell.png": tile(icon_smell),
        "skin_big.png": skin_big(), "oil_drop.png": oil_drop(), "germ_a.png": germ(0), "germ_b.png": germ(1),
        "bar_chart.png": bar_chart(), "checklist.png": checklist(), "card_o.png": card_o(), "stamp.png": stamp(),
        "plate_small.png": plate(64), "plate_wide.png": plate(170),
    }
    for n in [k for k in out if k.startswith("mosq_")]:
        out[n.replace(".png", "_l.png")] = ImageOps.mirror(out[n])
    allowed = {rgba(v)[:3] for v in PAL}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # bg gradients use banded blends
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
