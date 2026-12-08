"""Episode art: 동물 세계에도 스파이가 있다고?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/robot-spy-animals/art.py

Content rules baked into the set (storyboard 주의):
- rover.png is a plain grey box on wheels: no animal/penguin disguise, no face (king penguin rover study, F8).
- langur_bow.png only lowers the head. No tears, hearts or sad-face icons anywhere in the langur scene.
- Robots have no smile / speech bubble; remote.png (held by Nuri behind bush.png) shows people steer them.
- Labels (관찰!, SPY ROBOT, REC, ...처럼 보였어요, 사람/로봇차, checklist rows) are engine text on plate_*.png / checklist.png.

Scene backdrops: the engine has one bg per scene id, so bg_forest / bg_tree / bg_snow are full 270x480
images meant to be faded in as sprites (x=135, y=240, scale 1) inside the explain scene.
Ground / perch lines (canvas y):
  bg_meadow : grass top y=256 (hero scale 2 centre y≈232); tree on the left x≈20..70.
  bg_forest : ground y=258.
  bg_tree   : branch top y=168, x 0..236 (sprite feet go on it); ground grass y=270 for the fall.
  bg_snow   : snow surface y=250.
Sprite foot rows: langur*.png feet at row 29 of 40 (tail hangs below); robot_monkey*.png feet at row 25 of 26.
"""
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


def strip_gradient(img, top, bottom, y0, y1, bands):
    img.alpha_composite(vgradient(canvas(W, y1 - y0), top, bottom, 0, y1 - y0, bands=bands), (0, y0))


# ------------------------------------------------------------ backgrounds (270x480)
def grass_ground(img, y0, rnd):
    rect(img, [0, y0, W, H], "G")
    rect(img, [0, y0, W, y0], "K")
    rect(img, [0, y0 + 1, W, y0 + 2], "G")
    rect(img, [0, y0 + 40, W, H], "e")
    px = img.load()
    for x in range(0, W, 5):  # tufts poke above the edge
        px[x + 2, y0 - 1] = rgba("G")
        px[x + 2, y0 - 2] = rgba("K") if x % 15 == 0 else rgba("G")
    for _ in range(140):
        x, y = rnd.randrange(W), rnd.randrange(y0 + 6, y0 + 38)
        px[x, y] = rgba("e")
        if y + 1 < H:
            px[x, y + 1] = rgba("e")
    for _ in range(80):
        px[rnd.randrange(W), rnd.randrange(y0 + 42, H)] = rgba("G")


def tree(img, x, ground, h=70):
    rect(img, [x - 4, ground - h, x + 4, ground], "H", "K")
    rect(img, [x + 1, ground - h + 1, x + 3, ground - 1], "h")
    crown = canvas(W, H)
    for cx, cy, r in ((x, ground - h - 10, 22), (x - 18, ground - h + 2, 15), (x + 18, ground - h + 2, 15)):
        disc(crown, cx, cy, r, "e")
    for cx, cy, r in ((x - 4, ground - h - 16, 14), (x - 20, ground - h - 2, 8), (x + 14, ground - h - 4, 9)):
        disc(crown, cx, cy, r, "G")
    outline(crown)
    img.alpha_composite(crown)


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


def bg_meadow():
    img = vgradient(canvas(), "b", "c", 0, 256, bands=7)
    cloud(img, 150, 64)
    cloud(img, 200, 120)
    hills = canvas(W, H)
    for x in range(W):  # far hills, stepped
        top = 222 + (4 if (x // 30) % 2 else 0) + (3 if (x // 11) % 3 == 0 else 0)
        rect(hills, [x, top, x, 256], "e")
    img.alpha_composite(hills)
    tree(img, 42, 256, 80)
    grass_ground(img, 256, random.Random(3))
    return img


def bg_forest():
    img = vgradient(canvas(), "e", "K", 0, 258, bands=5)
    rnd = random.Random(5)
    for x in (18, 70, 205, 252):  # far trunks
        rect(img, [x, 0, x + 9, 258], "h")
        rect(img, [x, 0, x, 258], "K")
    for x in (40, 236):  # near trunks
        rect(img, [x - 7, 0, x + 7, 258], "H", "K")
        rect(img, [x + 2, 1, x + 5, 257], "h")
    leaves = canvas(W, H)
    for _ in range(26):
        disc(leaves, rnd.randrange(-10, W + 10), rnd.randrange(-10, 60), rnd.randrange(12, 22), "e")
    for _ in range(14):
        disc(leaves, rnd.randrange(0, W), rnd.randrange(-8, 40), rnd.randrange(6, 12), "G")
    outline(leaves)
    img.alpha_composite(leaves)
    rect(img, [0, 258, W, H], "H")
    rect(img, [0, 258, W, 258], "K")
    rect(img, [0, 259, W, 261], "G")
    px = img.load()
    for _ in range(160):
        px[rnd.randrange(W), rnd.randrange(264, H)] = rgba(rnd.choice("he"))
    for x in range(0, W, 7):  # ferns along the edge
        for dy in range(1, 4 + (x % 3)):
            px[x + 3, 258 - dy] = rgba("G")
    return img


def bg_tree():
    img = vgradient(canvas(), "b", "c", 0, 270, bands=6)
    rnd = random.Random(9)
    leaves = canvas(W, H)
    for _ in range(30):
        disc(leaves, rnd.randrange(-10, W + 10), rnd.randrange(-14, 70), rnd.randrange(12, 24), "e")
    for _ in range(16):
        disc(leaves, rnd.randrange(0, W), rnd.randrange(-6, 50), rnd.randrange(6, 12), "G")
    outline(leaves)
    img.alpha_composite(leaves)
    rect(img, [238, 0, 262, 270], "H", "K")  # trunk on the right
    rect(img, [252, 1, 258, 269], "h")
    # main branch: top y=168, thick, banded shading
    rect(img, [-1, 168, 240, 180], "H", "K")
    rect(img, [0, 169, 239, 170], "Y")
    rect(img, [0, 176, 239, 179], "h")
    px = img.load()
    for x in range(10, 236, 23):  # bark knots
        px[x, 173] = rgba("h")
        px[x + 1, 173] = rgba("h")
    sub = canvas(W, H)  # small twig with leaves under the branch
    rect(sub, [60, 180, 62, 192], "H")
    disc(sub, 61, 196, 6, "G")
    rect(sub, [170, 180, 172, 188], "H")
    disc(sub, 171, 192, 5, "e")
    outline(sub)
    img.alpha_composite(sub)
    grass_ground(img, 270, rnd)
    return img


def bg_snow():
    img = vgradient(canvas(), "b", "c", 0, 250, bands=6)
    far = canvas(W, H)
    for x in range(W):  # distant ice ridges
        top = 214 + abs((x % 60) - 30) // 3 + (6 if x > 150 else 0)
        rect(far, [x, top, x, 250], "W")
        if top + 3 <= 250:
            rect(far, [x, top + 3, x, 250], "c")
    outline(far)
    img.alpha_composite(far)
    rect(img, [0, 250, W, H], "W")
    rect(img, [0, 250, W, 250], "K")
    rect(img, [0, 290, W, H], "w")
    rect(img, [0, 270, W, 270], "w")
    rnd, px = random.Random(13), img.load()
    for _ in range(120):
        px[rnd.randrange(W), rnd.randrange(254, H)] = rgba(rnd.choice("cw"))
    for _ in range(40):  # falling snow flecks
        px[rnd.randrange(W), rnd.randrange(46, 240)] = rgba("W")
    return img


# ------------------------------------------------------------ animals
def bird(fly=False):
    """Small songbird facing LEFT, 14x12."""
    img = canvas(14, 12)
    oval(img, [3, 4, 11, 10], "H")  # wing goes on top in the fly frame
    oval(img, [4, 6, 9, 10], "Y")
    oval(img, [2, 2, 7, 7], "H")
    rect(img, [11, 6, 13, 7], "h")  # tail
    if fly:
        ImageDraw.Draw(img).polygon([(5, 6), (11, 0), (12, 1), (10, 6)], fill=rgba("h"))
    else:
        rect(img, [6, 6, 9, 7], "h")
        dots(img, [(6, 11), (8, 11)], "o")
    outline(img)
    dots(img, [(0, 4), (1, 4)], "o")  # beak drawn after outline so it sticks out
    dots(img, [(4, 4)], "K")
    return img


def monkey_peek():
    """Dark head silhouette peeking over grass, 18x10. Eyes are white so the lens glint reads."""
    img = canvas(18, 10)
    oval(img, [3, 1, 14, 12], "d")
    oval(img, [0, 3, 4, 7], "d")
    oval(img, [13, 3, 17, 7], "d")
    outline(img)
    dots(img, [(6, 5), (11, 5)], "W")
    dots(img, [(7, 5), (10, 5)], "K")
    return img


def herd_far():
    """Tiny distant animal silhouettes (monkey, deer-ish, bird), 64x16, one colour."""
    img = canvas(64, 16)
    oval(img, [2, 6, 12, 14], "d")  # crouched monkey
    oval(img, [8, 2, 14, 8], "d")
    rect(img, [0, 10, 1, 15], "d")
    oval(img, [22, 5, 38, 11], "d")  # four-legged animal
    for x in (23, 26, 33, 36):
        rect(img, [x, 11, x, 15], "d")
    rect(img, [37, 1, 39, 6], "d")
    oval(img, [36, 0, 42, 4], "d")
    oval(img, [50, 8, 58, 14], "d")  # monkey 2
    oval(img, [53, 4, 59, 9], "d")
    rect(img, [48, 12, 50, 13], "d")
    outline(img)
    return img


def langur(bow=False):
    """Grey langur, black face/hands/feet, sitting facing viewer, 28x40. Feet at row 29, tail hangs below.
    bow=True: head lowered (face hidden). No emotion marks."""
    img = canvas(28, 40)
    ImageDraw.Draw(img).line([(19, 26), (22, 30), (22, 38)], fill=rgba("g"), width=2)  # long tail
    oval(img, [7, 12, 21, 29], "w")
    oval(img, [10, 16, 18, 28], "W")
    rect(img, [5, 14, 7, 25], "w")
    rect(img, [21, 14, 23, 25], "w")
    oval(img, [4, 24, 8, 27], "d")  # hands
    oval(img, [20, 24, 24, 27], "d")
    oval(img, [8, 26, 12, 29], "d")  # feet
    oval(img, [16, 26, 20, 29], "d")
    if not bow:
        oval(img, [8, 2, 20, 14], "w")
        oval(img, [10, 1, 18, 5], "W")  # pale crown tuft
    if not bow:
        oval(img, [10, 5, 18, 13], "d")
    outline(img)
    if bow:  # head dropped in front of the chest, own outline; crown faces the viewer, face hidden
        head = canvas(28, 40)
        oval(head, [9, 9, 19, 19], "w")
        oval(head, [11, 9, 17, 12], "W")
        outline(head)
        img.alpha_composite(head)
    if not bow:
        dots(img, [(12, 8), (16, 8)], "K")
        dots(img, [(11, 7), (12, 7), (16, 7), (17, 7)], "g")  # brow ridge
        dots(img, [(13, 11), (14, 11), (15, 11)], "K")
    return img


def robot_monkey(arm_up=False):
    """Baby monkey robot, 20x26 (feet at row 25). Same grey fur as langurs but smaller with a big head;
    an open chest hatch shows a grey gear. Neutral face (no smile)."""
    img = canvas(20, 26)
    oval(img, [5, 12, 15, 25], "w")
    oval(img, [3, 22, 7, 25], "d")
    oval(img, [13, 22, 17, 25], "d")
    rect(img, [3, 13, 5, 21], "w")
    if arm_up:
        rect(img, [15, 4, 17, 14], "w")
        oval(img, [15, 2, 18, 5], "d")
    else:
        rect(img, [15, 13, 17, 21], "w")
    oval(img, [4, 1, 16, 13], "w")
    oval(img, [6, 0, 14, 4], "W")
    oval(img, [6, 4, 14, 12], "d")
    outline(img)
    rect(img, [7, 15, 12, 20], "K")  # open hatch
    rect(img, [8, 16, 11, 19], "d")
    dots(img, [(9, 16), (10, 16), (8, 17), (11, 17), (8, 18), (11, 18), (9, 19), (10, 19)], "w")  # gear ring
    dots(img, [(9, 17), (10, 18)], "g")
    dots(img, [(9, 15), (10, 15), (12, 17), (12, 18), (7, 17), (9, 20)], "w")  # gear teeth
    rect(img, [5, 15, 6, 20], "g")  # hatch door swung open
    dots(img, [(8, 7), (12, 7)], "K")
    dots(img, [(8, 6), (12, 6)], "W")  # tiny glint = hidden lens
    dots(img, [(9, 10), (10, 10), (11, 10)], "K")
    return img


def robot_face():
    """Close-up of the robot's face, 72x60: eyes are camera lenses (black, grey ring, white glints)."""
    img = canvas(72, 60)
    oval(img, [0, 18, 12, 32], "w")  # ears
    oval(img, [60, 18, 72, 32], "w")
    oval(img, [6, 2, 66, 60], "w")
    oval(img, [16, 2, 56, 14], "W")
    oval(img, [14, 12, 58, 58], "d")
    rect(img, [3, 22, 8, 28], "d")
    rect(img, [63, 22, 68, 28], "d")
    outline(img)
    for cx in (26, 46):  # lenses
        disc(img, cx, 30, 8, "K")
        disc(img, cx, 30, 6, "g")
        disc(img, cx, 30, 4, "K")
        disc(img, cx, 30, 2, "N")
        dots(img, [(cx - 2, 27), (cx - 1, 27), (cx - 2, 28)], "W")
        dots(img, [(cx + 2, 32)], "W")
    rect(img, [32, 46, 40, 46], "K")  # neutral mouth line
    rect(img, [24, 15, 48, 15], "g")  # faint panel seam across the brow
    return img


def rec_dot():
    img = canvas(8, 8)
    disc(img, 4, 4, 3, "R", outline="K")
    dots(img, [(3, 3)], "W")
    return img


def gorilla_shadow():
    """Adult silverback silhouette, knuckle-walking facing RIGHT (shoulders high, hips low), 46x40."""
    img = canvas(46, 40)
    oval(img, [2, 14, 22, 32], "d")  # hips
    oval(img, [10, 4, 38, 28], "d")  # massive shoulders/chest
    oval(img, [5, 15, 20, 24], "g")  # silver saddle on the lower back
    oval(img, [31, 6, 43, 19], "d")  # head, set low and forward
    oval(img, [32, 2, 38, 9], "d")  # sagittal crest
    rect(img, [30, 18, 38, 38], "d")  # thick front arm on knuckles
    rect(img, [24, 20, 30, 37], "d")  # far arm
    rect(img, [5, 28, 11, 38], "d")  # hind leg
    rect(img, [14, 28, 19, 38], "d")
    outline(img)
    rect(img, [37, 10, 42, 10], "K")  # brow ridge
    dots(img, [(40, 12)], "K")
    rect(img, [24, 20, 24, 37], "K")  # separate far arm
    return img


def robot_gorilla():
    """Small round baby-gorilla robot sitting, 24x24. Dark fur, grey face, neutral face, one seam line."""
    img = canvas(24, 24)
    oval(img, [3, 9, 20, 23], "d")
    oval(img, [1, 14, 6, 21], "d")
    oval(img, [17, 14, 22, 21], "d")
    oval(img, [5, 0, 18, 13], "d")
    oval(img, [7, 4, 16, 12], "g")
    oval(img, [8, 13, 15, 21], "g")  # belly
    outline(img)
    dots(img, [(9, 7), (14, 7)], "K")
    dots(img, [(9, 6), (14, 6)], "W")
    dots(img, [(11, 10), (12, 10)], "K")
    rect(img, [6, 3, 17, 3], "K")  # brow ridge
    rect(img, [8, 17, 15, 17], "w")  # seam: it's a machine
    return img


def king_penguin():
    """King penguin facing LEFT, 20x36: orange ear patch + throat, orange stripe on the bill."""
    img = canvas(20, 36)
    oval(img, [3, 8, 18, 34], "d")
    oval(img, [3, 12, 13, 33], "W")
    oval(img, [6, 0, 17, 11], "K")
    rect(img, [5, 30, 9, 35], "o")  # feet
    rect(img, [12, 30, 16, 35], "o")
    oval(img, [15, 10, 19, 26], "d")  # flipper
    outline(img)
    oval(img, [5, 9, 11, 15], "Y")  # throat
    rect(img, [5, 12, 8, 14], "y")
    oval(img, [12, 5, 15, 9], "o")  # ear patch
    rect(img, [1, 5, 6, 6], "K")  # long bill
    dots(img, [(3, 6), (4, 6)], "o")
    dots(img, [(9, 4)], "W")
    dots(img, [(18, 20), (18, 22)], "K")
    return img


def heart():
    return from_ascii([
        ".KK...KK.",
        "KRRK.KRRK",
        "KRWRKRRRK",
        "KRRRRRRRK",
        ".KRRRRrK.",
        "..KRRrK..",
        "...KrK...",
        "....K....",
    ])


def person():
    """Generic researcher (not Nuri) in a green parka walking RIGHT, 16x26."""
    img = canvas(16, 26)
    oval(img, [3, 0, 13, 10], "e")  # hood
    oval(img, [5, 2, 12, 9], "S")
    rect(img, [3, 9, 12, 19], "G")
    rect(img, [3, 17, 12, 19], "e")
    rect(img, [11, 11, 14, 14], "G")  # arm forward
    rect(img, [4, 20, 6, 24], "P")
    rect(img, [9, 20, 11, 24], "P")
    rect(img, [3, 24, 7, 25], "h")
    rect(img, [9, 24, 13, 25], "h")
    outline(img)
    dots(img, [(10, 5)], "K")
    rect(img, [3, 10, 12, 10], "W")  # fur trim
    return img


def rover():
    """Plain undisguised rover: grey box on 4 wheels + antenna, 32x24. No face, no animal shape."""
    img = canvas(32, 24)
    rect(img, [2, 6, 29, 16], "w")
    rect(img, [2, 6, 29, 7], "W")
    rect(img, [2, 14, 29, 16], "g")
    rect(img, [22, 1, 22, 6], "g")  # antenna
    outline(img)
    dots(img, [(22, 0)], "R")
    for cx in (6, 13, 19, 25):
        disc(img, cx, 19, 3, "d", outline="K")
        dots(img, [(cx, 19)], "g")
    rect(img, [8, 10, 23, 10], "g")  # panel seam
    return img


# ------------------------------------------------------------ props & marks
def magnifier():
    """Magnifying glass, 28x28: lens centre (11,11), handle to bottom-right. Lens is see-through cyan."""
    img = canvas(28, 28)
    ImageDraw.Draw(img).line([(18, 18), (25, 25)], fill=rgba("H"), width=4)
    disc(img, 11, 11, 10, "g")
    disc(img, 11, 11, 8, "K")
    px = img.load()
    for y in range(28):
        for x in range(28):
            if (x - 11) ** 2 + (y - 11) ** 2 <= 49:
                px[x, y] = (0, 0, 0, 0)
    outline(img)
    disc(img, 11, 11, 7, "c")
    for y in range(28):
        for x in range(28):
            if (x - 11) ** 2 + (y - 11) ** 2 <= 49:
                px[x, y] = rgba("c", 70)
    dots(img, [(8, 6), (7, 7), (6, 8)], "W", 200)
    return img


def pop():
    """Appearance burst, 25x25 (white rays, yellow core)."""
    img = canvas(25, 25)
    d = ImageDraw.Draw(img)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1), (-1, 1), (1, -1)):
        r0, r1 = (5, 11) if dx and dy else (5, 12)
        d.line([12 + dx * r0, 12 + dy * r0, 12 + dx * r1, 12 + dy * r1], fill=rgba("W"), width=1)
    disc(img, 12, 12, 3, "y")
    outline(img)
    return img


def exclaim():
    return from_ascii([
        ".KKK.", "KWWWK", "KWWWK", "KWWWK", ".KWK.", ".KWK.", "..K..", ".KKK.", "KWWWK", ".KKK.",
    ])


def mark_x():
    return from_ascii([
        "KKK...KKK",
        "KwwK.KwwK",
        ".KwwKwwK.",
        "..KwwwK..",
        "..KwwwK..",
        ".KwwKwwK.",
        "KwwK.KwwK",
        "KKK...KKK",
    ])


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


def remote():
    """Hand-held remote with antenna, 10x18."""
    img = canvas(10, 18)
    rect(img, [1, 5, 8, 16], "d")
    rect(img, [7, 0, 7, 5], "w")
    outline(img)
    dots(img, [(7, 0)], "R")
    rect(img, [2, 6, 7, 6], "g")
    dots(img, [(3, 9), (6, 9)], "R")
    dots(img, [(3, 12), (6, 12)], "G")
    rect(img, [4, 14, 5, 14], "y")
    return img


def bush():
    """Foreground bush 52x28 (Nuri hides behind it; monkey_peek pops over it)."""
    img = canvas(52, 28)
    for cx, cy, r in ((12, 16, 10), (26, 13, 12), (40, 16, 10)):
        disc(img, cx, cy, r, "e")
    rect(img, [2, 18, 49, 26], "e")
    for cx, cy, r in ((10, 13, 6), (24, 8, 7), (38, 12, 6)):
        disc(img, cx, cy, r, "G")
    outline(img)
    dots(img, [(22, 5), (23, 5), (8, 11), (36, 10)], "Y")
    return img


def plate(w, fill="N"):
    """Label backing for engine text (w x 16)."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def checklist():
    """Paper panel 210x84 for three engine-text rows at y≈14, 40, 66 (text includes '+')."""
    img = canvas(210, 84)
    rect(img, [1, 1, 209, 83], "K")
    rect(img, [0, 0, 208, 82], "W", "K")
    rect(img, [1, 1, 207, 3], "Y")
    rect(img, [1, 80, 207, 81], "w")
    for y in (27, 53):
        rect(img, [8, y, 200, y], "w")
    return img


if __name__ == "__main__":
    out = {
        "bg_meadow.png": bg_meadow(), "bg_forest.png": bg_forest(), "bg_tree.png": bg_tree(), "bg_snow.png": bg_snow(),
        "bird.png": bird(), "bird_fly.png": bird(fly=True), "monkey_peek.png": monkey_peek(), "herd_far.png": herd_far(),
        "langur.png": langur(), "langur_bow.png": langur(bow=True),
        "robot_monkey.png": robot_monkey(), "robot_monkey_arm.png": robot_monkey(arm_up=True),
        "robot_face.png": robot_face(), "rec_dot.png": rec_dot(),
        "gorilla_shadow.png": gorilla_shadow(), "robot_gorilla.png": robot_gorilla(),
        "king_penguin.png": king_penguin(), "heart.png": heart(), "person.png": person(), "rover.png": rover(),
        "magnifier.png": magnifier(), "pop.png": pop(), "exclaim.png": exclaim(), "mark_x.png": mark_x(),
        "check_green.png": check_green(), "remote.png": remote(), "bush.png": bush(),
        "plate_wide.png": plate(170), "plate_small.png": plate(96), "checklist.png": checklist(),
    }
    allowed = {rgba(v)[:3] for v in PAL}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # sprites palette-only (bg gradients are banded blends)
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
