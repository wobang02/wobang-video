"""Episode art: 모두를 위한 디자인이 있다?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/universal-design/art.py

Rules baked into the set:
- No text in any image; every label is engine text on plate_*.png / checklist.png.
- The lift is drawn as a tidy, working device (no X, no warning colours): it only shows 'separate'.
- Exactly two shampoo bottles, identical except shampoo_grooved has side grooves.
- People are respectful, upright, smiling everyday figures; the wheelchair user moves on their own.
- People face RIGHT; *_l.png are mirrored copies for walking in from the right.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import Image, ImageDraw, ImageOps  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def outline(img, color="K"):
    """Add a 1px outline around every opaque pixel (4-neighbour)."""
    src = img.copy()
    sp, px = src.load(), img.load()
    for y in range(img.height):
        for x in range(img.width):
            if sp[x, y][3] == 0 and any(0 <= x + dx < img.width and 0 <= y + dy < img.height and sp[x + dx, y + dy][3]
                                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                px[x, y] = rgba(color)
    return img


# ------------------------------------------------------------ backgrounds (270x480)
GROUND = 270  # street/blueprint ground line (y). Stand sprites on it.


def bg_street():
    """Banded sky, two clouds, grey sidewalk tiles from y=270. The entrance is a sprite."""
    img = vgradient(canvas(), "b", "c", 0, GROUND, bands=7)
    for cx, cy in ((48, 92), (214, 70)):
        for dx, r in ((-9, 6), (0, 9), (10, 7)):
            disc(img, cx + dx, cy, r, "W")
        rect(img, [cx - 15, cy + 3, cx + 17, cy + 6], "W")
        rect(img, [cx - 15, cy + 6, cx + 17, cy + 7], "w")
    rect(img, [0, GROUND - 22, W, GROUND - 1], "G")  # low hedge behind the sidewalk
    for x in range(0, W, 8):
        disc(img, x + 4, GROUND - 22, 4, "G")
    rect(img, [0, GROUND - 14, W, GROUND - 1], "e")
    rect(img, [0, GROUND, W, H], "w")
    rect(img, [0, GROUND, W, GROUND + 1], "K")
    for y in range(GROUND + 12, H, 14):
        rect(img, [0, y, W, y], "g")
        for x in range((y // 14) % 2 * 15, W, 30):
            rect(img, [x, y, x, y + 13], "g")
    rect(img, [0, GROUND + 2, W, GROUND + 3], "W")
    return img


def bg_classroom():
    """Classroom wall, chalkboard (label is engine text), wooden floor from y=272."""
    img = vgradient(canvas(), "Y", "S", 0, 230, bands=5)
    rect(img, [0, 230, W, 271], "H")
    for x in range(0, W, 18):
        rect(img, [x, 232, x, 269], "h")
    rect(img, [0, 229, W, 230], "K")
    rect(img, [0, 272, W, H], "h")
    for y in range(276, H, 10):
        rect(img, [0, y, W, y], "K")
        for x in range((y // 10) % 2 * 20, W, 40):
            rect(img, [x, y, x, y + 9], "K")
    rect(img, [0, 272, W, 273], "K")
    rect(img, [26, 58, 244, 150], "H", "K")
    rect(img, [31, 63, 239, 145], "e", "K")
    rect(img, [32, 64, 238, 70], "G")
    rect(img, [24, 151, 246, 155], "H", "K")
    rect(img, [60, 149, 68, 150], "W")
    rect(img, [200, 149, 205, 150], "Y")
    return img


def bg_blueprint():
    """Blueprint: blue board, light grid every 10px, stronger every 50px, ground line at y=270."""
    img = vgradient(canvas(), "B", "N", 0, H, bands=4)
    px = img.load()
    for y in range(0, H):
        for x in range(0, W):
            if x % 50 == 10 or y % 50 == 20:
                px[x, y] = rgba("b")
            elif x % 10 == 0 or y % 10 == 0:
                px[x, y] = rgba("b", 110)
    rect(img, [0, GROUND, W, GROUND], "W")
    return img


def bg_doors():
    """Split close-up for the door handles: two door panels (left x 12..128, right x 142..258, y 52..290)."""
    img = vgradient(canvas(), "d", "K", 0, H, bands=4)
    for x0 in (12, 142):
        rect(img, [x0, 52, x0 + 116, 290], "H", "K")
        rect(img, [x0 + 1, 53, x0 + 115, 54], "o")
        rect(img, [x0 + 110, 55, x0 + 115, 289], "h")
        rect(img, [x0 + 12, 68, x0 + 98, 150], "h", "K")  # upper inset panel
        rect(img, [x0 + 13, 69, x0 + 97, 70], "H")
        rect(img, [x0 + 12, 222, x0 + 98, 280], "h", "K")  # lower inset panel
        rect(img, [x0 + 13, 223, x0 + 97, 224], "H")
    rect(img, [133, 44, 136, 292], "y", "K")  # divider between the halves
    return img


def bg_bathroom():
    """Bathroom tiles with a shelf: shelf top at y=230 (stand bottles on it). Floor from y=292."""
    img = vgradient(canvas(), "W", "c", 0, 292, bands=4)
    for y in range(44, 292, 16):
        rect(img, [0, y, W, y], "w")
    for x in range(0, W, 16):
        rect(img, [x, 0, x, 291], "w")
    rect(img, [30, 230, 240, 236], "W", "K")  # shelf
    rect(img, [31, 235, 239, 235], "w")
    for x in (50, 220):
        rect(img, [x - 3, 237, x + 3, 248], "w", "K")
    rect(img, [0, 292, W, H], "b")
    rect(img, [0, 292, W, 293], "K")
    for y in range(306, H, 14):
        rect(img, [0, y, W, y], "B")
    return img


def dim():
    """Half-transparent night overlay (270x480) for 'eyes closed'."""
    return Image.new("RGBA", (W, H), rgba("K", 150))


# ------------------------------------------------------------ building
def entrance(kind):
    """Front view 120x84, ground = bottom row. kind: 'stairs' (3 steps, raised floor) or 'ramp' (low floor,
    gentle ramps both sides with rails). Door centre ≈ (60, 62). For the lift, leave x 84..101 free (stairs)."""
    img = canvas(120, 84)
    floor = 74 if kind == "stairs" else 78
    rect(img, [22, 8, 98, floor], "W", "K")  # facade
    rect(img, [23, 9, 97, 11], "w")
    rect(img, [18, 4, 102, 9], "B", "K")  # roof band
    rect(img, [19, 5, 101, 5], "b")
    for y in range(16, floor, 6):  # brick bands on the facade
        rect(img, [23, y, 97, y], "w")
    for wx in (28, 78):  # windows
        rect(img, [wx, 18, wx + 14, 34], "b", "K")
        rect(img, [wx + 1, 19, wx + 13, 23], "c")
        rect(img, [wx + 7, 18, wx + 7, 34], "K")
        rect(img, [wx - 1, 34, wx + 15, 36], "w", "K")
    rect(img, [48, 40, 72, 44], "y", "K")  # awning
    rect(img, [49, 43, 71, 43], "o")
    dt = floor - 28
    rect(img, [51, dt, 69, floor], "H", "K")  # door
    rect(img, [54, dt + 3, 66, dt + 12], "c", "K")
    rect(img, [55, dt + 4, 65, dt + 5], "W")
    rect(img, [60, dt, 60, floor], "K")
    rect(img, [57, dt + 16, 58, dt + 17], "y")
    rect(img, [62, dt + 16, 63, dt + 17], "y")
    rect(img, [18, floor, 102, 83], "g", "K")  # plinth / floor slab
    rect(img, [19, floor + 1, 101, floor + 1], "w")
    if kind == "stairs":
        for i, (x0, x1) in enumerate(((49, 71), (46, 74), (43, 77))):
            y0 = 75 + 3 * i
            rect(img, [x0, y0, x1, y0 + 2 if i < 2 else 83], "w", "K")
            rect(img, [x0 + 1, y0 + 1, x1 - 1, y0 + 1], "W")
    else:
        px = img.load()
        for side in (0, 1):
            for i in range(19):
                x = i if side == 0 else 119 - i
                top = 83 - (i * 5) // 19
                for y in range(top, 84):
                    px[x, y] = rgba("K" if y in (top, 83) else ("W" if y == top + 1 else "w"))
                rail = top - 7
                px[x, rail] = rgba("y")
                px[x, rail - 1] = rgba("K")
                px[x, rail + 1] = rgba("K")
                if i % 9 == 2:
                    for y in range(rail + 2, top):
                        px[x, y] = rgba("g")
        rect(img, [19, 72, 22, 72], "y")  # rails continue along the landing
        rect(img, [98, 72, 101, 72], "y")
    return img


def blueprint(img):
    """White-line blueprint version of a sprite: outlines -> W, fills -> faint cyan."""
    out = img.copy()
    px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            c = px[x, y]
            if c[3]:
                px[x, y] = rgba("W") if c[:3] == rgba("K")[:3] else rgba("c", 50)
    return out


def lift():
    """Separate platform lift (18x40) that stands beside the stairs. Friendly blue, glass door, call button."""
    img = canvas(18, 40)
    rect(img, [0, 0, 17, 39], "B", "K")
    rect(img, [1, 1, 16, 2], "b")
    rect(img, [3, 5, 14, 34], "c", "K")  # glass door
    rect(img, [4, 6, 13, 9], "W")
    rect(img, [8, 5, 8, 34], "b")
    rect(img, [0, 35, 17, 39], "g", "K")  # platform base
    rect(img, [1, 36, 16, 36], "w")
    rect(img, [15, 18, 16, 20], "y")  # call button
    return img


def barrier():
    """Red brick block (14x10) placed on the steps; it fades out in front of the wheelchair. Not an X."""
    img = canvas(14, 10)
    rect(img, [0, 0, 13, 9], "R", "K")
    rect(img, [1, 1, 12, 1], "o")
    rect(img, [1, 8, 12, 8], "r")
    rect(img, [1, 4, 12, 4], "r")
    for x in (4, 10):
        rect(img, [x, 2, x, 3], "r")
    rect(img, [7, 5, 7, 7], "r")
    return img


# ------------------------------------------------------------ people (face right, 1x)
def wheelchair_user(scroll=False):
    """Seated person in a manual wheelchair (24x26), hands on the push rims.
    scroll=True: the architect version holding up a rolled blueprint (no hard hat, no text)."""
    img = canvas(26, 28)
    o = 2  # top padding for the scroll
    # chair back + push handle
    rect(img, [3, o + 8, 5, o + 18], "g", "K")
    rect(img, [1, o + 7, 5, o + 9], "d", "K")
    # body
    rect(img, [7, o + 9, 13, o + 17], "e", "K")  # torso
    rect(img, [8, o + 10, 9, o + 16], "G")
    rect(img, [10, o + 15, 19, o + 18], "N", "K")  # thighs
    rect(img, [16, o + 18, 19, o + 22], "N", "K")  # shins
    rect(img, [16, o + 22, 22, o + 24], "h", "K")  # shoes
    rect(img, [15, o + 24, 22, o + 24], "d")  # footrest
    # head
    disc(img, 10, o + 5, 4, "S", outline="K")
    rect(img, [6, o + 0, 14, o + 3], "h", "K")
    rect(img, [6, o + 3, 7, o + 6], "h")
    img.load()[12, o + 5] = rgba("K")
    img.load()[13, o + 7] = rgba("R")
    img.load()[12, o + 7] = rgba("s")
    # wheel (ring so the body stays visible)
    disc(img, 9, o + 18, 7, "d", outline="K")
    disc(img, 9, o + 18, 5, "w")
    disc(img, 9, o + 18, 4, "g")
    disc(img, 9, o + 18, 3, "w")
    disc(img, 9, o + 18, 1, "K")
    disc(img, 21, o + 25, 1, "d", outline="K")  # caster
    # arm to the rim
    if scroll:
        rect(img, [12, o + 0, 14, o + 10], "e", "K")  # raised arm
        rect(img, [12, o - 2, 14, o + 0], "S", "K")
        rect(img, [15, o - 2, 24, o + 1], "b", "K")  # rolled blueprint held up
        rect(img, [16, o - 1, 23, o - 1], "W")
        rect(img, [24, o - 2, 25, o + 1], "W", "K")
    else:
        rect(img, [11, o + 10, 13, o + 14], "e", "K")
        rect(img, [11, o + 14, 13, o + 15], "S", "K")
    return img


def stroller_adult():
    """Adult pushing a baby stroller (32x26)."""
    rows = [
        "...KKKKKK.......................",
        "..KHHHHHHK......................",
        ".KHHSSSSHHK.....................",
        ".KHSKSSKSHK.....................",
        ".KHSSSSSSHK.....................",
        "..KsSRRSsK......................",
        "...KKSSKK.......................",
        "..KppppppKKKKK..................",
        ".KppppppppSSSKK.................",
        ".KpKppppKKKKKKK.................",
        ".KSKppppK.....K.................",
        "..KKppppK......K....KKKKKKKK....",
        "...KNNNNK......K...KyyyyyyyyK...",
        "...KNNNNK.......KKKyYYYYYyyyyK..",
        "...KNNKNK.......KWWWWWWWKyyyyK..",
        "...KNNKNK.......KWWWWWWWWKyyyK..",
        "...KNNKNK.......KWWWWWWWWWKKKK..",
        "...KNNKNK.......KyyyyyyyyyyyyK..",
        "...KNNKNK........KyyyyyyyyyyK...",
        "...KNNKNK.........KKKKKKKKKK....",
        "...KNNKNK..........K......K.....",
        "...KNNKNK.........K........K....",
        "..KHHKKHHK.......KKK......KKK...",
        "..KKKKKKKK......KdgdK....KdgdK..",
        "................KgwgK....KgwgK..",
        ".................KKK......KKK...",
    ]
    return from_ascii(rows)


def elder():
    """Older person with a cane (16x24)."""
    return from_ascii([
        "....KKKKKK......",
        "...KwwwwwwK.....",
        "..KwwSSSSwwK....",
        "..KwSKSSKSwK....",
        "..KwSSSSSSwK....",
        "...KsSwwSsK.....",
        "....KKSSKK......",
        "...KppppppK.KK..",
        "..KppppppppKhhK.",
        "..KpKppppKpK.hK.",
        "..KpKppppKKSKh..",
        "..KSKppppK.KKh..",
        "...KKPPPPK...h..",
        "....KPPPPK...h..",
        "....KPPKPK...h..",
        "....KPPKPK...h..",
        "....KPPKPK...h..",
        "....KPPKPK...h..",
        "....KPPKPK...h..",
        "....KPPKPK...h..",
        "...KHHKKHHK..h..",
        "...KKKKKKKK..K..",
    ])


def child():
    """Child (12x18), shorter than the adults."""
    return from_ascii([
        "...KKKKKK...",
        "..KHHHHHHK..",
        ".KHHSSSSHHK.",
        ".KHSKSSKSHK.",
        ".KHSSSSSSHK.",
        "..KsSRRSsK..",
        "...KKSSKK...",
        "..KGGGGGGK..",
        ".KGGGGGGGGK.",
        ".KSKGGGGKSK.",
        ".KSKGGGGKSK.",
        "..KKBBBBKK..",
        "...KBBBBK...",
        "...KBKKBK...",
        "...KSKKSK...",
        "..KooKKooK..",
        "..KKKKKKKK..",
    ])


# ------------------------------------------------------------ door handles (close-up, 1x)
def knob():
    """Round door knob (18x18) with a backplate."""
    img = canvas(18, 18)
    disc(img, 9, 9, 8, "g", outline=None)
    disc(img, 9, 9, 7, "w")
    disc(img, 9, 9, 5, "W")
    disc(img, 8, 8, 2, "W")
    disc(img, 10, 10, 3, "w")
    disc(img, 9, 9, 1, "w")
    return outline(img)


def lever():
    """Lever handle 60x14, pivot (rosette) at the sprite CENTRE (30,7) so engine rot turns it around the pivot.
    rot 0 = level; rot +25 = pressed down (open)."""
    img = canvas(60, 14)
    disc(img, 30, 7, 6, "w", outline="K")
    disc(img, 30, 7, 4, "W")
    rect(img, [30, 4, 57, 9], "w", "K")
    rect(img, [31, 5, 56, 5], "W")
    rect(img, [31, 8, 56, 8], "g")
    rect(img, [55, 3, 58, 10], "w", "K")
    disc(img, 30, 7, 2, "g")
    return img


def hand_grip():
    """Fist wrapped around the knob (22x16), wrist going down-right; centre it on the knob, rot ±25 to twist."""
    return from_ascii([
        "....KKKKKKKKKKKK......",
        "...KSSSSSSSSSSSSK.....",
        "..KSSSSSSSSSSSSSSK....",
        "..KSSSSSSSSSSSSSSK....",
        "..KKKKKKKKKKKKKKKK....",
        "..KSSSKSSSKSSSKSSK....",
        "..KSSSKSSSKSSSKSSK....",
        "..KsSsKsSsKsSsKsSK....",
        "..KKKKKKKKKKKKKKSK....",
        "...KsSSSSSSSSSSSSK....",
        "....KKKSSSSSSSSSSKK...",
        "......KKoooooooooooK..",
        ".......KoooooooooooK..",
        "........KoooooooooooK.",
        ".........KoooooooooooK",
        "..........KKKKKKKKKKKK",
    ])


def sweat():
    return from_ascii([
        "..K..",
        ".KcK.",
        "KcWcK",
        "KccbK",
        ".KKK.",
    ])


def elbow_arm():
    """Bent arm (40x34) carrying a bag: upper arm comes from the top, ELBOW TIP at bottom-left (≈ (5,33)).
    Place so the elbow lands on the lever end, then move both down together."""
    img = canvas(40, 34)
    rect(img, [2, 0, 13, 28], "o", "K")  # upper arm sleeve
    rect(img, [3, 0, 4, 27], "Y")
    disc(img, 7, 27, 5, "o", outline="K")  # elbow
    rect(img, [8, 20, 30, 30], "o", "K")  # forearm
    rect(img, [3, 24, 12, 29], "o")
    rect(img, [9, 21, 29, 22], "Y")
    rect(img, [30, 20, 34, 30], "S", "K")  # hand
    rect(img, [27, 6, 39, 24], "H", "K")  # paper bag held in the hand
    rect(img, [28, 7, 38, 8], "o")
    rect(img, [30, 3, 36, 6], None, "K")
    rect(img, [30, 20, 34, 24], "S", "K")
    img.load()[6, 32] = rgba("s")
    return img


# ------------------------------------------------------------ shampoo
def bottle(grooves):
    """Pump bottle 30x60 in 3/4 view: front face x 2..20, side face x 21..28.
    grooves=True adds 4 short vertical ridges on the side face (x 22,24,26 + 28? -> see GROOVES)."""
    img = canvas(30, 62)
    rect(img, [12, 0, 22, 3], "W", "K")  # pump nozzle
    rect(img, [13, 3, 15, 10], "w", "K")
    rect(img, [10, 9, 18, 14], "W", "K")  # cap
    rect(img, [11, 13, 17, 13], "w")
    rect(img, [2, 14, 28, 61], "c", "K")  # body
    rect(img, [21, 15, 27, 60], "b")  # side face (banded shade)
    rect(img, [21, 14, 21, 61], "K")
    rect(img, [3, 15, 5, 58], "W")  # highlight
    rect(img, [3, 30, 20, 46], "W", "K")  # label band (colour only, no text)
    rect(img, [4, 36, 19, 39], "e")
    rect(img, [3, 58, 27, 60], "B")
    if grooves:
        for x, y0, y1 in GROOVES:
            rect(img, [x, y0, x, y1], "N")
    return img


GROOVES = [(23, 18, 25), (25, 18, 25), (27, 18, 25), (23, 27, 34), (25, 27, 34)]  # (x, y0, y1) in bottle px


def groove_glow():
    """Yellow overlay for the grooves, same size as the bottle (30x62): place it exactly on shampoo_grooved."""
    img = canvas(30, 62)
    for x, y0, y1 in GROOVES:
        rect(img, [x - 1, y0 - 1, x + 1, y1 + 1], "y")
    for x, y0, y1 in GROOVES:
        rect(img, [x, y0, x, y1], "W")
    return img


def finger():
    """Pointing hand from the right (24x8), fingertip at the left edge (0,2)."""
    return from_ascii([
        "..........KKKKKKKK..KKKK",
        "KKKKKKKKKKSSSSSSSSKKBBBB",
        "KSSSSSSSSSSSSSSSSSSKBBBB",
        "KsssssssssKSSSSSSSSKBBBB",
        "KKKKKKKKKKKSSSSSSSSKBBBB",
        "..........KSSKSSKSSKBBBB",
        "..........KsSKsSKsSKBBBB",
        "...........KKKKKKKKKKKKK",
    ])


# ------------------------------------------------------------ basics (classroom)
def sketchbook():
    """Open sketchbook 80x52 on a slight angle-free front view; drawing area x 44..74, y 6..44 (right page)."""
    img = canvas(80, 52)
    rect(img, [1, 3, 78, 51], "d", "K")  # cover
    rect(img, [3, 1, 39, 47], "W", "K")
    rect(img, [40, 1, 76, 47], "W", "K")
    rect(img, [4, 44, 38, 46], "w")
    rect(img, [41, 44, 75, 46], "w")
    for y in range(8, 44, 8):  # faint lines on the left page
        rect(img, [7, y, 35, y], "w")
    for y in range(4, 46, 4):
        rect(img, [38, y, 42, y + 1], "g", "K")
    return img


def cup_sketch(step):
    """Pencil line drawing of a cup (30x30), drawn in 3 steps: 1 body, 2 + handle, 3 + steam/shading."""
    img = canvas(30, 30)
    c = "d"
    rect(img, [4, 6, 20, 26], None, c)
    rect(img, [4, 6, 20, 6], c)
    if step >= 2:
        rect(img, [21, 10, 26, 20], None, c)
    if step >= 3:
        px = img.load()
        for y in range(0, 5):
            px[9 + y % 2, y] = rgba("g")
            px[15 + (y + 1) % 2, y] = rgba("g")
        for y in range(8, 26, 3):
            rect(img, [16, y, 18, y], "w")
        rect(img, [2, 27, 22, 27], "g")
    return img


def pencil():
    """Diagonal pencil (22x22), lead tip at bottom-left (1,20)."""
    img = canvas(22, 22)
    px = img.load()
    for y in range(22):
        for x in range(22):
            s, u = x + y, x - y  # s across the pencil, u along it (tip at low u)
            if u < -19 or u > 15:
                continue
            half = 2 if u > -12 else (u + 19) * 2 // 7
            if abs(s - 21) > half + 1:
                continue
            if abs(s - 21) == half + 1:
                col = "K"
            elif u < -16:
                col = "K"  # graphite
            elif u < -11:
                col = "S"  # sharpened wood
            elif u > 10:
                col = "p"  # eraser
            elif u > 7:
                col = "w"  # ferrule
            else:
                col = {-2: "Y", -1: "y", 0: "y", 1: "o", 2: "o"}.get(s - 21, "y")
            px[x, y] = rgba(col)
    return outline(img)


def exclaim():
    return from_ascii([
        "..KKKK..",
        ".KyyyyK.",
        ".KyyyyK.",
        ".KyyyyK.",
        "..KyyK..",
        "..KyyK..",
        "..KyyK..",
        "...KK...",
        "..KKKK..",
        "..KyyK..",
        "..KKKK..",
    ])


# ------------------------------------------------------------ labels & summary
def plate(w, fill="N"):
    """Label backing for engine text: navy box with brand-yellow border (h 18)."""
    img = canvas(w, 18)
    rect(img, [0, 0, w - 1, 17], "K")
    rect(img, [1, 1, w - 2, 16], "y")
    rect(img, [2, 2, w - 3, 15], fill)
    rect(img, [3, 3, w - 4, 3], "B")
    return img


def check():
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


def checklist():
    """Paper panel (200x60) with two tick boxes at (8,10) and (8,34); item text is engine text."""
    img = canvas(200, 60)
    rect(img, [1, 1, 199, 59], "K")
    rect(img, [0, 0, 198, 58], "W", "K")
    rect(img, [1, 1, 197, 3], "Y")
    rect(img, [1, 56, 197, 57], "w")
    for y in (10, 34):
        rect(img, [8, y, 19, y + 11], "W", "K")
        rect(img, [9, y + 10, 18, y + 10], "w")
    return img


def badge(kind):
    """Summary icon 28x28 (explain⑤): white card + mini picture. kind: ramp | lever | groove."""
    img = canvas(28, 28)
    rect(img, [0, 0, 27, 27], "W", "K")
    rect(img, [1, 25, 26, 26], "w")
    px = img.load()
    if kind == "ramp":
        for x in range(3, 25):
            top = 21 - (x - 3) * 8 // 21
            for y in range(top, 22):
                px[x, y] = rgba("K" if y == top else "g")
            px[x, top - 4] = rgba("y")
        rect(img, [3, 22, 24, 22], "K")
    elif kind == "lever":
        disc(img, 9, 14, 4, "w", outline="K")
        rect(img, [9, 12, 23, 16], "w", "K")
        rect(img, [10, 13, 22, 13], "W")
        disc(img, 9, 14, 1, "g")
    else:
        rect(img, [7, 5, 20, 23], "c", "K")
        rect(img, [16, 6, 19, 22], "b")
        rect(img, [11, 2, 15, 5], "W", "K")
        for x in (17, 19):
            rect(img, [x, 8, x, 13], "N")
    return img


if __name__ == "__main__":
    wc = wheelchair_user()
    people = {"wheelchair": wc, "stroller": stroller_adult(), "elder": elder(), "child": child(),
              "architect": wheelchair_user(scroll=True)}
    out = {
        "bg_street.png": bg_street(), "bg_classroom.png": bg_classroom(), "bg_blueprint.png": bg_blueprint(),
        "bg_doors.png": bg_doors(), "bg_bathroom.png": bg_bathroom(),
        "dim.png": dim(),
        "entrance_stairs.png": entrance("stairs"), "entrance_ramp.png": entrance("ramp"),
        "blueprint_ramp.png": blueprint(entrance("ramp")),
        "lift.png": lift(), "barrier.png": barrier(),
        "knob.png": knob(), "lever.png": lever(), "hand_grip.png": hand_grip(), "sweat.png": sweat(),
        "elbow_arm.png": elbow_arm(),
        "shampoo_grooved.png": bottle(True), "shampoo_smooth.png": bottle(False), "groove_glow.png": groove_glow(),
        "finger.png": finger(),
        "sketchbook.png": sketchbook(), "pencil.png": pencil(), "exclaim.png": exclaim(),
        "cup_sketch_1.png": cup_sketch(1), "cup_sketch_2.png": cup_sketch(2), "cup_sketch_3.png": cup_sketch(3),
        "plate_wide.png": plate(170), "plate_small.png": plate(96),
        "check.png": check(), "checklist.png": checklist(),
        "badge_ramp.png": badge("ramp"), "badge_lever.png": badge("lever"), "badge_groove.png": badge("groove"),
    }
    for n, img in people.items():
        out[f"person_{n}.png"] = img
        out[f"person_{n}_l.png"] = ImageOps.mirror(img)
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_") or name == "dim.png":
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # sprites palette-only (bg gradients are banded blends)
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
