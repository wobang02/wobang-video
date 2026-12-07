"""Episode art: 열처럼 차가운 기운도 이동한다?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/cold-heat-flow/art.py

Science rule baked into the set: the only thing that ever moves is heat (heat_dot / heat_arrow, red-orange).
heat_arrow points RIGHT; turn it with rot so it always goes warm -> cold (except explain⑤ after the bolt is on).
snowflake_dotted is the one-time 'feels like it' snowflake for twist①; nothing here depicts cold air or wind,
and the fridge is closed. No text is baked in: every label goes on plate_*.png as engine text.
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


# ------------------------------------------------------------ backgrounds (270x480)
def bg_playground():
    """Winter playground: banded sky, snowy ground from y=250, bare trees. The bar is a separate sprite."""
    img = vgradient(canvas(), "b", "c", 0, 250, bands=7)
    rect(img, [0, 250, W, H], "W")
    rect(img, [0, 250, W, 250], "K")
    rect(img, [0, 251, W, 253], "w")
    px, rnd = img.load(), random.Random(5)
    for _ in range(70):  # snow sparkle / footprints on the ground
        px[rnd.randrange(W), rnd.randrange(258, H)] = rgba("w")
    for _ in range(40):  # falling-snow specks in the sky (static, not cold air)
        px[rnd.randrange(W), rnd.randrange(46, 240)] = rgba("W")
    for tx in (22, 238):  # bare trees
        rect(img, [tx - 2, 196, tx + 2, 250], "H", "K")
        for dy, dx in ((200, -10), (212, 9), (222, -8)):
            d = ImageDraw.Draw(img)
            d.line([tx, dy + 8, tx + dx, dy], fill=rgba("h"), width=2)
        rect(img, [tx - 6, 194, tx + 6, 196], "W")
    for x in range(0, W, 40):  # distant fence
        rect(img, [x + 60 if x + 60 < W else x, 236, x + 62 if x + 62 < W else x + 2, 249], "w", "g")
    rect(img, [0, 240, W, 241], "g")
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
    rect(img, [26, 58, 244, 196], "H", "K")
    rect(img, [31, 63, 239, 191], "e", "K")
    rect(img, [32, 64, 238, 72], "G")
    px, rnd = img.load(), random.Random(3)
    for _ in range(60):
        px[rnd.randrange(34, 236), rnd.randrange(76, 188)] = rgba("w", 90)
    rect(img, [24, 197, 246, 201], "H", "K")
    rect(img, [60, 195, 68, 196], "W")
    rect(img, [200, 195, 205, 196], "Y")
    return img


def bg_panel():
    """Dark banded diagram board for close-ups (explain ①②③⑤); red heat dots read well on it."""
    img = vgradient(canvas(), "K", "N", 0, H, bands=6)
    px = img.load()
    for y in range(52, 292, 12):  # faint grid
        for x in range(6, W, 12):
            px[x, y] = rgba("d")
    return img


def bg_kitchen():
    """Kitchen: tiled wall, counter on the left, floor from y=262. Fridge is a sprite (place it right of centre)."""
    img = vgradient(canvas(), "W", "w", 0, 262, bands=4)
    for y in range(60, 262, 14):
        rect(img, [0, y, W, y], "w")
        for x in range((y // 14) % 2 * 7, W, 14):
            rect(img, [x, y, x, y + 13], "w")
    rect(img, [0, 262, W, H], "H")
    for y in range(270, H, 12):
        rect(img, [0, y, W, y], "h")
    rect(img, [0, 262, W, 262], "K")
    # counter + cabinet (left)
    rect(img, [-1, 200, 100, 262], "H", "K")
    rect(img, [-1, 196, 104, 202], "g", "K")
    rect(img, [0, 197, 103, 197], "w")
    for x0 in (6, 54):
        rect(img, [x0, 208, x0 + 40, 256], "o", "K")
        rect(img, [x0 + 34, 228, x0 + 36, 236], "K")
    # window
    rect(img, [24, 90, 84, 150], "b", "K")
    rect(img, [25, 91, 83, 108], "c")
    rect(img, [54, 90, 54, 150], "K")
    rect(img, [24, 120, 84, 120], "K")
    rect(img, [20, 150, 88, 154], "W", "K")
    return img


# ------------------------------------------------------------ sprites
def pullup_bar():
    """철봉: two posts and a silver bar. Bar centre is at y=6 of the sprite (scale 1)."""
    img = canvas(120, 92)
    for x in (4, 108):
        rect(img, [x, 0, x + 7, 91], "B", "K")
        rect(img, [x + 1, 1, x + 2, 90], "b")
        rect(img, [x + 6, 1, x + 6, 90], "N")
        rect(img, [x, 0, x + 7, 3], "W", "K")  # snow cap
    rect(img, [11, 3, 108, 9], "w", "K")
    rect(img, [12, 4, 107, 4], "W")
    rect(img, [12, 7, 107, 8], "g")
    return img


def rod(kind):
    """Horizontal close-up rod (100x10): metal = silver bands, wood = brown with 2 grain lines."""
    img = canvas(100, 10)
    if kind == "metal":
        rect(img, [0, 0, 99, 9], "w", "K")
        rect(img, [1, 1, 98, 2], "W")
        rect(img, [1, 6, 98, 7], "g")
        rect(img, [1, 8, 98, 8], "d")
        for x in (20, 62):
            img.load()[x, 1] = rgba("c")
    else:
        rect(img, [0, 0, 99, 9], "H", "K")
        rect(img, [1, 1, 98, 1], "o")
        rect(img, [1, 8, 98, 8], "h")
        px = img.load()
        for x in range(2, 98):  # two wavy grain lines
            px[x, 3 + (x // 9) % 2] = rgba("h")
            px[x, 6 - (x // 13) % 2] = rgba("h")
    return img


HAND = [
    "......KKKKKKKKKKKK....",
    ".....KSSSSSSSSSSSSK...",
    "....KSSSSSSSSSSSSSSK..",
    "...KSSSSSSSSSSSSSSSSK.",
    "...KSSSSSSSSSSSSSSSSK.",
    "...KsSSSSSSSSSSSSSSsK.",
    "...KKKKKKKKKKKKKKKKKK.",
    "...KSSSKSSSKSSSKSSSK..",
    "...KSSSKSSSKSSSKSSSK..",
    "...KsSsKsSsKsSsKsSsK..",
    "...KKKKKKKKKKKKKKKK...",
    "......................",
]
# cuff + wrist going down-left; fingers (rows 6-10) wrap IN FRONT of the rod, rod passes ~rows 4-9.
WRIST = [
    "..KBBBBBBBK...........",
    ".KBBBBBBBBK...........",
    "KBBBBBBBBK............",
    "KKKKKKKKKK............",
]


def hand(pale=False):
    """Close-up gripping fist (22x16). Place over rod_*.png so rod centre is at sprite y≈7.
    pale=True: skin one step lighter (shadow s->S, knuckle tops W) for 'heat left the hand'."""
    rows = HAND[:10] + [
        "...KSSSSSSSSSSSSSSK...",
        "..KSSSSSSSSSSSSSSK....",
    ] + WRIST
    if pale:
        rows = [r.replace("s", "S") for r in rows]
        for i in (1, 2, 7):
            rows[i] = rows[i].replace("S", "W")
    return from_ascii(rows)


def snowflake():
    return from_ascii([
        "....KKK....",
        "..KKKbKKK..",
        "..KcKbKcK..",
        "KKKKcbcKKKK",
        "KbKKKbKKKbK",
        "KbbbbWbbbbK",
        "KbKKKbKKKbK",
        "KKKKcbcKKKK",
        "..KcKbKcK..",
        "..KKKbKKK..",
        "....KKK....",
    ])


def snowflake_dotted():
    """Dashed, half-transparent 'feels like' snowflake (twist① only)."""
    img = canvas(11, 11)
    px = img.load()
    for x, y in [(5, 0), (5, 2), (5, 4), (5, 6), (5, 8), (5, 10), (0, 5), (2, 5), (4, 5), (6, 5), (8, 5), (10, 5),
                 (1, 1), (3, 3), (7, 7), (9, 9), (9, 1), (7, 3), (3, 7), (1, 9)]:
        px[x, y] = rgba("c" if (x + y) % 4 else "W", 150)
    return img


def flame():
    return from_ascii([
        "....K......",
        "...KRK.....",
        "...KRRK..K.",
        "..KRRRK.KRK",
        ".KRRoRRKKRK",
        ".KRooRRRRRK",
        "KRRoyoRRoRK",
        "KRoyyyooRRK",
        "KRoyYyyoRRK",
        "KRoyYYyoRK.",
        ".KRoyyoRRK.",
        "..KKRRRKK..",
        "....KKK....",
    ])


def swap_arrows():
    """'⇄' between the snowflake and the flame (hook); the '?' is brand/icon_question.png."""
    return from_ascii([
        "........K.....",
        "KKKKKKKKyK....",
        "KyyyyyyyyyK...",
        "KKKKKKKKyK....",
        "........K.....",
        ".....K........",
        "....KbKKKKKKKK",
        "...KbbbbbbbbbK",
        "....KbKKKKKKKK",
        ".....K........",
    ])


def heat_dot():
    """Single heat particle (4x4, no outline so clusters read as a flow)."""
    return from_ascii([
        ".oo.",
        "oyRR",
        "oRRr",
        ".Rr.",
    ])


def heat_arrow():
    """Wavy heat arrow pointing RIGHT (28x11). Use rot to aim it warm -> cold."""
    return from_ascii([
        "....................KK......",
        ".....KK......KK.....KoK.....",
        "...KKooKK..KKooKK...KooK....",
        "KKKoooooooKooRRRooKKKoooK...",
        "KoooKKooooooRRKKRRRRRRRRRK..",
        "KooK..KKooRRRK..KKRRRRRRRRK.",
        "KKK.....KKKKK.....KKKRRRRK..",
        "....................KRRK....",
        "....................KRK.....",
        "....................KK......",
        "............................",
    ])


def heat_icon():
    """Big 'this is what moves' heat icon (explain①): round badge with three rising heat waves."""
    img = canvas(25, 25)
    disc(img, 12, 12, 11, "R", outline="K")
    disc(img, 12, 12, 9, "o")
    px = img.load()
    for cx in (7, 12, 17):
        for y in range(6, 19):
            px[cx + (1 if (y // 3) % 2 else 0), y] = rgba("y")
            px[cx + (1 if (y // 3) % 2 else 0) + 1, y] = rgba("Y")
    return img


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


def cup(hot):
    """Mug 30x28. hot: red-orange drink with steam wisps; cold: blue drink with an ice cube."""
    img = canvas(30, 30)
    top, mid, low = ("y", "o", "R") if hot else ("c", "b", "B")
    rect(img, [3, 6, 22, 29], "W", "K")
    rect(img, [4, 7, 21, 9], top)
    rect(img, [4, 10, 21, 10], mid)
    rect(img, [19, 11, 21, 28], "w")
    rect(img, [22, 11, 28, 23], None, "K")
    rect(img, [23, 12, 27, 22], None, "W")
    rect(img, [24, 13, 26, 21], None, "K")
    rect(img, [4, 26, 18, 28], "w")
    px = img.load()
    if hot:
        for x0 in (8, 15):
            for y in range(0, 5):
                px[x0 + (y % 2), y] = rgba("W", 170)
    else:
        rect(img, [9, 4, 15, 9], "c", "K")
        rect(img, [10, 5, 11, 6], "W")
    for x in range(5, 18, 4):
        px[x, 16] = rgba(low)
    return img


def thermo(color, level):
    """Thermometer 11x48. level 0..1 = liquid height. color R (hot) or B (cold)."""
    img = canvas(11, 48)
    rect(img, [3, 0, 7, 39], "W", "K")
    disc(img, 5, 42, 4, color, outline=None)
    px = img.load()
    for y in range(37, 48):  # bulb outline
        for x in range(11):
            if px[x, y][3] == 0 and any(0 <= x + dx < 11 and 0 <= y + dy < 48 and px[x + dx, y + dy][3]
                                        and px[x + dx, y + dy][:3] == rgba(color)[:3]
                                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                px[x, y] = rgba("K")
    top = 38 - round(34 * level)
    rect(img, [4, top, 6, 39], color)
    for y in range(4, 36, 6):  # tick marks
        px[7, y] = rgba("K")
        px[8, y] = rgba("K")
    px[4, 41] = rgba("W")
    return img


def fridge():
    """Closed fridge, front view (60x110). Rear coil sticks out on the right (heat exits there).
    Inside-centre for heat dots ≈ (28, 70); coil ≈ (57, 20..100)."""
    img = canvas(62, 110)
    rect(img, [54, 6, 61, 104], "d", "K")  # rear condenser coil peeking out
    for y in range(10, 102, 4):
        rect(img, [55, y, 60, y], "g")
    rect(img, [0, 0, 55, 109], "W", "K")
    rect(img, [1, 1, 54, 2], "W")
    rect(img, [49, 1, 54, 108], "w")  # banded right side
    rect(img, [1, 107, 54, 108], "w")
    rect(img, [0, 38, 55, 39], "K")  # freezer / fridge door split
    for y0, y1 in ((10, 30), (48, 80)):  # handles
        rect(img, [42, y0, 45, y1], "g", "K")
        rect(img, [43, y0 + 1, 43, y1 - 1], "W")
    rect(img, [4, 100, 51, 104], "d", "K")  # kick plate vent
    for x in range(7, 50, 4):
        rect(img, [x, 101, x + 1, 103], "K")
    return img


def hill():
    """Diagram hill 200x120: cold flat bottom-left (blue), warm plateau top-right (red), stepped slope between.
    Slope runs from about (40, 104) up to (160, 24) in sprite px; plateau y≈20, bottom y≈106."""
    img = canvas(200, 120)
    px = img.load()
    surf = []
    for x in range(200):
        if x < 40:
            s = 106
        elif x > 160:
            s = 20
        else:
            s = 106 - (x - 40) * 86 // 120
        surf.append(s)
    bands = ["B", "b", "c", "Y", "o", "R"]  # cold (bottom) -> warm (top), banded
    for x in range(200):
        for y in range(surf[x], 120):
            if y == surf[x] or y == 119 or x in (0, 199):
                px[x, y] = rgba("K")
            else:
                band = bands[min(5, max(0, (106 - y + 8) * 6 // 100))] if y < 108 else "B"
                px[x, y] = rgba(band)
    for x in range(1, 199):  # fill steps of outline on the slope
        for y in range(min(surf[x], surf[x - 1]), max(surf[x], surf[x - 1])):
            px[x, y] = rgba("K")
    for x in range(1, 199):  # light top edge
        y = surf[x] + 1
        if y < 119:
            px[x, y] = rgba("W")
    return img


def plug():
    return from_ascii([
        "..KK....KK..",
        "..KwK..KwK..",
        "..KwK..KwK..",
        "KKKKKKKKKKKK",
        "KgwwwwwwwwgK",
        "KgwWWwwwwwgK",
        "KgwwwwwwwwgK",
        "KggggggggggK",
        ".KggggggggK.",
        "..KKddddKK..",
        "....KddK....",
        "....KddK....",
        "....KddK....",
        "....KddK....",
    ])


def bolt():
    return from_ascii([
        "....KKKK",
        "...KyyyK",
        "..KyyyK.",
        ".KyyyK..",
        "KyyyyKKK",
        "KKKyyyyK",
        "..KyyyK.",
        ".KyyK...",
        ".KyK....",
        "KyK.....",
        "KK......",
    ])


def plate(w, fill="N"):
    """Label backing for engine text."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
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


if __name__ == "__main__":
    out = {
        "bg_playground.png": bg_playground(), "bg_classroom.png": bg_classroom(),
        "bg_panel.png": bg_panel(), "bg_kitchen.png": bg_kitchen(),
        "pullup_bar.png": pullup_bar(), "rod_metal.png": rod("metal"), "rod_wood.png": rod("wood"),
        "hand.png": hand(), "hand_pale.png": hand(pale=True),
        "snowflake.png": snowflake(), "snowflake_dotted.png": snowflake_dotted(), "flame.png": flame(),
        "swap_arrows.png": swap_arrows(), "heat_dot.png": heat_dot(), "heat_arrow.png": heat_arrow(),
        "heat_icon.png": heat_icon(), "red_x.png": red_x(),
        "cup_hot.png": cup(True), "cup_cold.png": cup(False),
        "thermo_hot.png": thermo("R", 0.85), "thermo_cold.png": thermo("B", 0.15),
        "thermo_mid_red.png": thermo("R", 0.5), "thermo_mid_blue.png": thermo("B", 0.5),
        "fridge.png": fridge(), "hill.png": hill(), "plug.png": plug(), "bolt.png": bolt(),
        "plate_wide.png": plate(150), "plate_small.png": plate(90),
        "check.png": check(), "checklist.png": checklist(),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # sprites palette-only (bg gradients are banded blends)
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
