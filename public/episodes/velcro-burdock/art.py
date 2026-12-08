"""Episode art: 강아지 털에 붙은 잡초 열매가 발명품이 되었다고?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/velcro-burdock/art.py

Content rules baked into the set (storyboard 그림 주의):
- Burrs stick only to trousers (bg_closeup pant leg) and dog fur. No shoes drawn anywhere near burrs.
- Hooks sit on the burr's outer bracts (lens_*.png: spiny bracts rise from the burr's outer shell); no seeds shown with hooks.
- velcro_hook.png (light grey, J pattern) and velcro_loop.png (blue, o pattern) are visibly different faces. No glue/drip art.
- No NASA, rockets or spacecraft. No mountain-range names, no years except the engine label "1941 · 스위스".
- All labels are engine text on plate_*.png / checklist.png.

Scene backdrops: bg_trail (hook, explain③, answer②), bg_classroom (basics, explain④⑤, answer①),
bg_mountain (twist①), bg_closeup (twist②: trouser leg on the left; put fur_closeup.png at x≈195,y≈170),
bg_lab (explain①②: dark backdrop for microscope + lens_*.png). Faded in as 270x480 sprites when needed.
Ground lines (canvas y):
  bg_trail    : grass top y=256 (hero scale 3 centre y=220, dog scale 2 centre y=236).
  bg_mountain : grass top y=256.
  bg_classroom: board inner area x 24..245, y 74..214; floor y=262.
  bg_closeup  : trouser leg x 22..112, y 44..250; free fur area on the right.
Sprite feet: dog*.png feet on the last row; engineer.png feet on the last row.
Burr anchors on dog.png (facing RIGHT, 32x22), for burr_small.png overlays: (9,7), (15,6), (20,9), (11,11).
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


def disc(img, cx, cy, r, color, outline=None):
    """Filled circle without the single-pixel nubs pixel.disc leaves at the 4 compass points."""
    px = img.load()
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            if 0 <= x < img.width and 0 <= y < img.height:
                dd = (x - cx) ** 2 + (y - cy) ** 2
                if dd <= r * r + r:
                    px[x, y] = rgba(color)
                elif outline and dd <= (r + 1) ** 2 + r + 1:
                    px[x, y] = rgba(outline)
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


# ------------------------------------------------------------ shared drawing bits
def burr_ball(img, cx, cy, r, spikes=True):
    """Burdock burr: round head of hooked bracts. Brown body, banded shade, spiky rim."""
    def draw(l):
        if spikes:
            for i in range(0, 360, 30):
                a = math.radians(i)
                line(l, [(cx, cy), (round(cx + (r + 2) * math.cos(a)), round(cy + (r + 2) * math.sin(a)))], "H")
        disc(l, cx, cy, r, "H")
        disc(l, cx - max(1, r // 4), cy - max(1, r // 4), max(1, r * 2 // 3), "o" if r > 3 else "H")
        if r > 3:
            px = l.load()
            for y in range(cy - r, cy + r + 1):  # lower-right shadow band
                for x in range(cx - r, cx + r + 1):
                    if px[x, y][3] and (x - cx) + (y - cy) > r * 0.8:
                        px[x, y] = rgba("h")
    layer(img, draw)
    if r > 5:  # bract tips texture
        dots(img, [(cx - 2, cy - 3), (cx + 2, cy - 1), (cx - 3, cy + 1), (cx + 1, cy + 3), (cx + 4, cy + 2)], "h")


def hook(l, x, base, top, color="H", w=2):
    """One bract spine rising from base to top, tip curled into a J (crook opens downward-right)."""
    line(l, [(x, base), (x, top)], color, w)
    line(l, [(x, top), (x + 2, top - 2), (x + 5, top - 2), (x + 7, top)], color, w)
    line(l, [(x + 7, top), (x + 7, top + 3)], color, w)


def grass_ground(img, y0, rnd):
    rect(img, [0, y0, W, H], "G")
    rect(img, [0, y0, W, y0], "K")
    rect(img, [0, y0 + 40, W, H], "e")
    px = img.load()
    for x in range(0, W, 5):
        px[x + 2, y0 - 1] = rgba("G")
        px[x + 2, y0 - 2] = rgba("K") if x % 15 == 0 else rgba("G")
    for _ in range(140):
        x, y = rnd.randrange(W), rnd.randrange(y0 + 6, y0 + 38)
        px[x, y] = rgba("e")
        px[x, y + 1] = rgba("e")
    for _ in range(80):
        px[rnd.randrange(W), rnd.randrange(y0 + 42, H)] = rgba("G")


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


def burdock_plant(img, x, ground, h):
    """Tall roadside burdock: stalk, big low leaves, burr heads on top."""
    def draw(l):
        line(l, [(x, ground), (x, ground - h)], "e", 2)
        line(l, [(x, ground - h + 12), (x - 8, ground - h + 2)], "e", 1)
        line(l, [(x + 1, ground - h + 18), (x + 9, ground - h + 8)], "e", 1)
        oval(l, [x - 16, ground - 14, x - 1, ground - 2], "G")
        oval(l, [x + 1, ground - 18, x + 14, ground - 4], "G")
    layer(img, draw)
    for bx, by in ((x, ground - h - 2), (x - 8, ground - h), (x + 9, ground - h + 6)):
        burr_ball(img, bx, by, 2)


# ------------------------------------------------------------ backgrounds (270x480)
def bg_trail():
    img = vgradient(canvas(), "b", "c", 0, 256, bands=7)
    cloud(img, 30, 70)
    cloud(img, 190, 110)
    hills = canvas(W, H)
    for x in range(W):
        top = 200 + abs((x % 120) - 60) // 3 + (5 if (x // 14) % 3 == 0 else 0)
        rect(hills, [x, top, x, 256], "e")
    outline(hills)
    img.alpha_composite(hills)
    grass_ground(img, 256, random.Random(4))
    path = canvas(W, H)  # dirt path widening toward the viewer
    ImageDraw.Draw(path).polygon([(120, 257), (150, 257), (215, H), (60, H)], fill=rgba("Y"))
    ImageDraw.Draw(path).polygon([(140, 257), (150, 257), (215, H), (170, H)], fill=rgba("s"))
    img.alpha_composite(path)
    rect(img, [120, 256, 150, 256], "K")
    burdock_plant(img, 18, 258, 40)
    burdock_plant(img, 250, 258, 46)
    return img


def bg_mountain():
    img = vgradient(canvas(), "B", "c", 0, 256, bands=7)
    cloud(img, 200, 60)
    peaks = canvas(W, H)
    pd = ImageDraw.Draw(peaks)
    for px0, top, half in ((70, 90, 90), (185, 70, 100), (265, 120, 60)):
        pd.polygon([(px0 - half, 240), (px0, top), (px0 + half, 240)], fill=rgba("g"))
        pd.polygon([(px0, top), (px0 + half, 240), (px0 + half // 3, 240)], fill=rgba("d"))
        pd.polygon([(px0 - half // 3, top + 34), (px0, top), (px0 + half // 3, top + 34),
                    (px0 + 6, top + 28), (px0, top + 36), (px0 - 8, top + 28)], fill=rgba("W"))
    outline(peaks)
    img.alpha_composite(peaks)
    slope = canvas(W, H)
    for x in range(W):
        top = 226 + abs((x % 90) - 45) // 4
        rect(slope, [x, top, x, 256], "e")
    outline(slope)
    img.alpha_composite(slope)
    for tx in (30, 48, 220, 240):  # small conifers on the slope
        layer(img, lambda l, tx=tx: ImageDraw.Draw(l).polygon([(tx - 6, 250), (tx, 228), (tx + 6, 250)], fill=rgba("e")))
    grass_ground(img, 256, random.Random(8))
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
    rect(img, [40, 224, 230, 229], "H", "K")  # chalk tray
    rect(img, [60, 222, 70, 223], "W")
    rect(img, [80, 222, 86, 223], "y")
    rect(img, [0, 262, W, H], "H")
    rect(img, [0, 262, W, 262], "K")
    for y in range(270, H, 14):  # floor boards
        rect(img, [0, y, W, y], "h")
    for x in range(0, W, 46):
        rect(img, [x, 263, x, H], "h")
    return img


def bg_closeup():
    img = vgradient(canvas(), "b", "c", 0, 230, bands=6)
    rect(img, [0, 230, W, H], "G")
    rect(img, [0, 230, W, 230], "K")
    rect(img, [0, 270, W, H], "e")
    rnd, px = random.Random(6), img.load()
    for _ in range(100):
        px[rnd.randrange(W), rnd.randrange(234, H)] = rgba("e")
    # trouser leg (grey wool), banded folds, cuffed hem — no shoe drawn
    rect(img, [22, 30, 112, 250], "w", "K")
    rect(img, [23, 30, 40, 249], "W")
    rect(img, [92, 30, 111, 249], "g")
    for y in (90, 150, 205):  # fold creases
        line(img, [(45, y), (70, y + 6), (88, y + 2)], "g")
    rect(img, [22, 236, 112, 250], "g", "K")  # cuff
    rect(img, [23, 237, 111, 238], "w")
    for _ in range(160):  # wool weave
        x, y = rnd.randrange(42, 90), rnd.randrange(32, 234)
        px[x, y] = rgba("W" if (x + y) % 2 else "g")
    blades = canvas(W, H)  # tall grass in front of the hem: the foot stays out of frame
    for x in range(4, W, 6):
        hgt = 14 + (x * 7) % 11
        line(blades, [(x, 252), (x + (x % 3) - 1, 252 - hgt)], "G", 2)
    rect(blades, [0, 246, W, 256], "G")
    outline(blades)
    img.alpha_composite(blades)
    return img


def bg_lab():
    img = vgradient(canvas(), "N", "K", 0, 300, bands=5)
    rect(img, [0, 262, W, H], "d")
    rect(img, [0, 262, W, 262], "K")
    rect(img, [0, 263, W, 264], "g")
    px, rnd = img.load(), random.Random(11)
    for _ in range(40):
        px[rnd.randrange(W), rnd.randrange(46, 250)] = rgba("B")
    return img


# ------------------------------------------------------------ characters
def dog(step=0):
    """Light-brown dog facing RIGHT, 32x22, feet on the last row. step 0 stand, 1 stride (walk/run cycle)."""
    img = canvas(32, 22)
    line(img, [(4, 9), (1, 4)], "s", 2)  # tail up
    oval(img, [3, 6, 24, 16], "s")
    rect(img, [5, 8, 23, 12], "s")
    legs = ((6, 16), (10, 16), (18, 16), (22, 16)) if step == 0 else ((4, 15), (12, 16), (16, 16), (24, 15))
    for i, (lx, ly) in enumerate(legs):
        dx = 0 if step == 0 else (-1 if i % 2 == 0 else 1)
        line(img, [(lx, ly - 2), (lx + dx, 20)], "s", 3)
    oval(img, [20, 1, 31, 11], "s")  # head
    oval(img, [26, 5, 31, 10], "Y")  # muzzle
    oval(img, [19, 2, 23, 10], "H")  # floppy ear
    outline(img)
    oval(img, [7, 13, 22, 15], "o")  # belly shade band
    rect(img, [7, 13, 22, 13], "s")
    dots(img, [(27, 4), (31, 6)], "K")  # eye, nose
    dots(img, [(28, 9), (29, 9)], "h")
    return img


def engineer():
    """Generic 1940s hiker-engineer (not Nuri), walking RIGHT, 18x32: brown hat, teal jacket, grey trousers."""
    img = canvas(18, 32)
    rect(img, [1, 5, 16, 6], "H")  # hat brim
    rect(img, [4, 0, 13, 5], "H")
    rect(img, [4, 3, 13, 3], "h")  # band
    oval(img, [5, 6, 13, 13], "S")
    rect(img, [3, 13, 14, 22], "e")
    rect(img, [13, 14, 15, 20], "e")  # arm swing forward
    rect(img, [3, 14, 4, 21], "N")
    line(img, [(6, 23), (4, 29)], "w", 3)  # trousers, striding
    line(img, [(11, 23), (13, 29)], "w", 3)
    rect(img, [2, 29, 6, 31], "h")  # boots
    rect(img, [11, 29, 15, 31], "h")
    outline(img)
    dots(img, [(11, 9)], "K")
    rect(img, [10, 11, 12, 11], "H")  # moustache
    dots(img, [(14, 21), (15, 21)], "S")  # hand
    rect(img, [7, 14, 8, 21], "N")  # jacket placket
    return img


# ------------------------------------------------------------ burr, lens, invention
def burr_small():
    img = canvas(9, 9)
    burr_ball(img, 4, 4, 2)
    return img


def burr_big():
    img = canvas(30, 30)
    burr_ball(img, 15, 15, 10)
    return img


def fur_closeup():
    """Big patch of the dog's flank (close-up), 130x170, banded fur strands. Right edge is cut: use x=205 (scale 1)."""
    img = canvas(130, 170)
    rnd = random.Random(21)
    def draw(l):
        oval(l, [4, 4, 170, 166], "s")  # right side runs off the canvas: place it flush with the screen edge
    layer(img, draw)
    px = img.load()
    for _ in range(90):  # fur strands: short diagonal dashes
        x, y = rnd.randrange(16, 126), rnd.randrange(8, 166)
        if px[x, y][3] == 255 and px[x, y][:3] != rgba("K")[:3]:
            for k in range(4):
                if 0 <= x + k < 130 and y + k < 170 and px[x + k, y + k][:3] == rgba("s")[:3]:
                    px[x + k, y + k] = rgba(rnd.choice("oH"))
    for y in range(0, 170):  # right side shadow band
        for x in range(104, 130):
            if px[x, y][3] == 255 and px[x, y][:3] == rgba("s")[:3]:
                px[x, y] = rgba("o")
    return img


def microscope():
    """Simple lab microscope, 26x36, eyepiece top-left."""
    img = canvas(26, 36)
    line(img, [(6, 1), (12, 15)], "w", 5)  # tube
    rect(img, [3, 0, 9, 2], "d")  # eyepiece
    line(img, [(18, 8), (18, 26)], "g", 4)  # arm
    line(img, [(12, 12), (18, 8)], "g", 3)
    rect(img, [8, 19, 22, 21], "d")  # stage
    rect(img, [12, 15, 14, 18], "d")  # objective
    rect(img, [3, 30, 23, 35], "g")  # base
    rect(img, [15, 26, 21, 30], "g")
    outline(img)
    rect(img, [4, 31, 22, 31], "w")
    dots(img, [(7, 3), (8, 5), (9, 7)], "W")
    dots(img, [(11, 18)], "y")  # sample glint
    return img


LENS_HOOKS = [(18, 112, 64), (32, 116, 48), (46, 118, 60), (60, 119, 40), (74, 119, 56),
              (88, 118, 44), (102, 116, 62), (116, 112, 50), (128, 106, 70)]


def lens(caught=False):
    """Magnified burr surface in a round lens, 150x150 (centre 75,75, inner r 66).
    Spiny outer bracts rise from the burr's shell and end in J hooks. caught=True adds fabric
    thread loops (blue) and a fur strand (tan) hooked in the crooks."""
    img = canvas(150, 150)
    inner = vgradient(canvas(150, 150), "W", "c", 0, 150, bands=5)
    # burr outer shell (bract bases) along the bottom, banded
    oval(inner, [-30, 108, 180, 220], "H")
    oval(inner, [-30, 116, 180, 220], "h")
    line(inner, [(0, 112), (150, 112)], "o")
    spines = canvas(150, 150)
    for x, base, top in LENS_HOOKS:
        hook(spines, x, base, top)
    outline(spines)
    inner.alpha_composite(spines)
    for x, base, top in LENS_HOOKS:  # light edge on each stalk
        line(inner, [(x, base - 2), (x, top + 2)], "o")
    if caught:
        thr = canvas(150, 150)
        d = ImageDraw.Draw(thr)
        d.line([(0, 22), (150, 30)], fill=rgba("B"), width=3)  # fabric thread overhead
        caught_hooks = LENS_HOOKS[1::2]
        for x, _, top in caught_hooks:  # narrow loops hang from it; each loop's bottom sits in a hook's crook
            ty = 22 + 8 * (x + 4) // 150
            d.ellipse([x - 1, ty, x + 9, top + 3], outline=rgba("B"), width=2)
        x, _, top = LENS_HOOKS[4]  # one fur strand draped through a crook
        d.line([(0, 70), (x + 3, top + 2), (x + 5, top + 2), (150, 84)], fill=rgba("s"), width=2)
        outline(thr)
        under = canvas(150, 150)  # hook curls back on top: loops read as passing under the crook
        for x, base, top in caught_hooks + [LENS_HOOKS[4]]:
            hook(under, x, top + 6, top)
        inner.alpha_composite(thr)
        inner.alpha_composite(under)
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


def sprout():
    return from_ascii([
        "..KK...KK..",
        ".KGGK.KGGK.",
        "KGGGGKGGeK.",
        ".KGGeKGeK..",
        "..KKKGKK...",
        "....KGK....",
        "....KGK....",
        "...KKeKK...",
        "..KHHHHHK..",
        "..KKKKKKK..",
    ])


def velcro(kind):
    """Top view of a fastener strip, 120x20. 'hook': light grey with dark J glyphs; 'loop': blue with cyan o glyphs."""
    img = canvas(120, 20)
    base, hi, glyph = ("w", "W", "d") if kind == "hook" else ("B", "b", "c")
    rect(img, [0, 0, 119, 19], base, "K")
    rect(img, [1, 1, 118, 2], hi)
    rect(img, [1, 17, 118, 18], "g" if kind == "hook" else "N")
    J = ["KKK", "..K", "..K", "K.K", ".K."]
    O = [".K.", "K.K", "K.K", ".K."]
    g = J if kind == "hook" else O
    px = img.load()
    for row, gy in enumerate((4, 11)):
        for gx in range(5 + row * 4, 114, 8):
            for dy, r in enumerate(g):
                for dx, ch in enumerate(r):
                    if ch == "K":
                        px[gx + dx, gy + dy] = rgba(glyph)
    return img


def velcro_zoom():
    """Side-view zoom, 120x72: hook strip on top (J hooks hang down), loop strip below (o loops rise); each J sits in an o."""
    img = canvas(120, 72)
    rect(img, [0, 0, 119, 9], "w", "K")
    rect(img, [1, 1, 118, 2], "W")
    rect(img, [0, 62, 119, 71], "B", "K")
    rect(img, [1, 63, 118, 64], "b")
    loops = canvas(120, 72)
    hooks = canvas(120, 72)
    for i, x in enumerate(range(12, 112, 20)):
        ImageDraw.Draw(loops).ellipse([x - 2, 24 + (i % 2) * 4, x + 12, 62], outline=rgba("c"), width=2)
        # hook hangs down, then curls up-and-back to catch the top of the loop
        line(hooks, [(x + 8, 9), (x + 8, 36 + (i % 2) * 4)], "d", 2)
        line(hooks, [(x + 8, 36 + (i % 2) * 4), (x + 6, 39 + (i % 2) * 4), (x + 3, 39 + (i % 2) * 4),
                     (x + 1, 36 + (i % 2) * 4), (x + 1, 32 + (i % 2) * 4)], "d", 2)
    outline(loops)
    outline(hooks)
    img.alpha_composite(loops)
    img.alpha_composite(hooks)
    for i, x in enumerate(range(12, 112, 20)):  # loop's front stroke over the hook tip: it passes through
        line(img, [(x - 1, 34 + (i % 2) * 4), (x - 1, 46)], "c", 2)
    return img


def arrow(color="y"):
    """Chunky right arrow, 30x16."""
    img = canvas(30, 16)
    rect(img, [1, 5, 18, 10], color)
    ImageDraw.Draw(img).polygon([(18, 1), (28, 8), (18, 14)], fill=rgba(color))
    outline(img)
    return img


def plant_icon():
    """Burdock sprig icon for the board: stem, leaf, one burr, 28x30."""
    img = canvas(28, 30)
    def draw(l):
        line(l, [(14, 29), (14, 10)], "e", 2)
        oval(l, [1, 14, 14, 24], "G")
        oval(l, [15, 18, 26, 26], "G")
    layer(img, draw)
    line(img, [(5, 19), (13, 19)], "e")
    burr_ball(img, 14, 7, 4)
    return img


def box_icon():
    """Everyday-goods box icon, 28x26."""
    img = canvas(28, 26)
    rect(img, [1, 8, 26, 25], "o")
    ImageDraw.Draw(img).polygon([(1, 8), (6, 1), (31, 1), (26, 8)], fill=rgba("Y"))
    outline(img)
    rect(img, [11, 1, 16, 14], "y")  # tape
    rect(img, [2, 22, 25, 24], "H")
    line(img, [(1, 8), (26, 8)], "K")
    return img


def bulb(on):
    """Light bulb, 24x28 (same size on/off for swapping)."""
    img = canvas(24, 28)
    disc(img, 12, 10, 7, "y" if on else "w")
    rect(img, [9, 15, 15, 19], "y" if on else "w")
    rect(img, [9, 20, 15, 24], "g")
    outline(img)
    rect(img, [9, 22, 15, 22], "d")
    dots(img, [(9, 7), (9, 8), (10, 6)], "W")
    if on:
        dots(img, [(1, 2), (2, 3), (22, 2), (21, 3), (0, 11), (23, 11)], "y")
    return img


def pop():
    img = canvas(25, 25)
    d = ImageDraw.Draw(img)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1), (-1, 1), (1, -1)):
        r0, r1 = (5, 11) if dx and dy else (5, 12)
        d.line([12 + dx * r0, 12 + dy * r0, 12 + dx * r1, 12 + dy * r1], fill=rgba("W"), width=1)
    disc(img, 12, 12, 3, "y")
    outline(img)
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
        "bg_trail.png": bg_trail(), "bg_mountain.png": bg_mountain(), "bg_classroom.png": bg_classroom(),
        "bg_closeup.png": bg_closeup(), "bg_lab.png": bg_lab(),
        "dog.png": dog(0), "dog_walk.png": dog(1), "engineer.png": engineer(),
        "burr_small.png": burr_small(), "burr_big.png": burr_big(), "fur_closeup.png": fur_closeup(),
        "microscope.png": microscope(), "lens_hooks.png": lens(False), "lens_caught.png": lens(True),
        "sprout.png": sprout(), "velcro_hook.png": velcro("hook"), "velcro_loop.png": velcro("loop"),
        "velcro_zoom.png": velcro_zoom(), "arrow.png": arrow("y"), "arrow_chalk.png": arrow("W"),
        "plant_icon.png": plant_icon(), "box_icon.png": box_icon(),
        "bulb_off.png": bulb(False), "bulb_on.png": bulb(True), "pop.png": pop(), "check_green.png": check_green(),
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
