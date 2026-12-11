"""Episode art: 심장이 무려 3개나 있는 동물의 정체는?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/octopus-three-hearts/art.py

Science rules baked into the set:
- Hearts are separate sprites so the engine can pulse / grey them: heart_big (몸 심장, red, 15x14 incl. white rim -> scale 2 = 30px)
  and heart_small (아가미 심장, coral-pink, 9x8 -> scale 2 = 18px). Never draw 3 identical hearts.
- heart_big_grey is for answer② ONLY on the big heart; small hearts keep beating.
- Octopus blood = blue (dot_blue, drop_blue), human blood = red. No other animals' blood.
- Trucks: truck_red_load carries 4 o2 boxes, truck_blue_load 3 (difference of one box, no numbers baked in).
- No text is baked in. Labels go on plate_*.png / bubble.png as engine text.

Octopus sprites are 48x48 (octopus_a/b wiggle, crawl_1..4, jet, shadow). Mantle interior spans sprite x 12..36,
y 4..22. Heart anchors (sprite px, use the octopus scale): big (24,11), small (13,14) and (35,14). Crawl frames: arm tips touch sprite y 38 (stand that on the sand).
  e.g. octopus at scale 2 centred at (135,170): big heart at (135,144), small at (113,150) / (157,150).
section.png (210x170, use scale 1): gills at x 14..47 and 163..196 (y 40..116); small-heart anchors (62,56) and
  (148,56), big-heart anchor (105,92), arm stubs exit at the bottom (x 54..142, y 140..169). Blue dots path:
  small heart -> gill (30,78)/(180,78) -> big heart -> arm stubs (62|86|110|134, 164).
human.png (44x96): chest heart anchor (27,30); head (22,10), hands (7,58)/(37,58), feet (16,94)/(28,94).
bg_sea: sand top y=262 (stand Nuri / crawling octopus on it). bg_dark: dark panel x 12..257, y 46..293.
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"
SAND = 262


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


def recolor(img, mapping):
    img = img.copy()
    px = img.load()
    src = {rgba(k)[:3]: rgba(v) for k, v in mapping.items()}
    for y in range(img.height):
        for x in range(img.width):
            if px[x, y][3] and px[x, y][:3] in src:
                px[x, y] = src[px[x, y][:3]]
    return img


# ------------------------------------------------------------ backgrounds (270x480)
def bg_sea():
    img = canvas()
    for (y0, y1), c in zip(((0, 44), (44, 120), (120, 196), (196, SAND)), "cbBN"):  # palette bands, no blends
        rect(img, [0, y0, W, y1 - 1], c)
    px = img.load()
    for y0, c in ((44, "c"), (120, "b"), (196, "B")):  # dithered seam between bands
        for x in range(0, W, 2):
            px[x + (y0 // 2) % 2, y0] = rgba(c)
    lighter = {rgba(a)[:3]: rgba(b) for a, b in (("b", "c"), ("B", "b"), ("N", "B"))}
    for x0 in (30, 110, 190):  # light shafts: checkerboard of the next-lighter band colour
        for y in range(44, 150):
            for x in range(x0 + y // 4, min(W, x0 + y // 4 + 10)):
                if (x + y) % 2 == 0 and px[x, y][:3] in lighter:
                    px[x, y] = lighter[px[x, y][:3]]
    rnd = random.Random(5)
    for _ in range(26):  # bubbles
        x, y = rnd.randrange(8, W - 8), rnd.randrange(60, 250)
        if rnd.random() < 0.4:
            px[x, y] = rgba("c")
        else:
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                px[x + dx, y + dy] = rgba("c")
    # sand floor
    for x in range(W):
        top = SAND - (1 if (x // 14) % 3 == 1 else 0) - (2 if (x // 14) % 6 == 4 else 0)
        px[x, top - 1] = rgba("K")
        for y in range(top, H):
            px[x, y] = rgba("Y" if y < top + 3 else "S" if y < 300 else "s")
    for _ in range(140):
        x, y = rnd.randrange(W), rnd.randrange(SAND + 4, H)
        px[x, y] = rgba("s" if y < 300 else "H")
    for x, y, w in ((70, 268, 5), (200, 274, 7), (130, 284, 4), (20, 290, 6)):  # pebbles
        rect(img, [x, y, x + w, y + 2], "w", "K")
        rect(img, [x + 1, y + 1, x + w - 1, y + 1], "W" if w < 6 else "w")
    rock(img, 214, SAND - 14, 34, 16)
    for x, h, ph in ((8, 70, 0), (16, 48, 2), (246, 60, 1), (258, 84, 3), (228, 38, 2)):
        kelp(img, x, SAND - 1, h, ph)
    return img


def rock(img, x, y, w, h):
    rect(img, [x, y + 3, x + w, y + h], "g", "K")
    rect(img, [x + 3, y, x + w - 4, y + 3], "g", "K")
    rect(img, [x + 4, y + 1, x + w - 5, y + 3], "g")
    rect(img, [x + 1, y + 4, x + w - 1, y + 5], "w")
    rect(img, [x + 1, y + h - 3, x + w - 1, y + h - 1], "d")


def kelp(img, x0, base, h, ph):
    px = img.load()
    for i in range(h):
        x = x0 + round(2 * math.sin(i / 7 + ph))
        y = base - i
        for dx, c in ((-2, "K"), (-1, "e"), (0, "G"), (1, "e"), (2, "K")):
            if 0 <= x + dx < W:
                px[x + dx, y] = rgba(c)
        if i % 9 == 4 and 0 <= x + 3 < W - 1:  # little leaf
            px[x + 3, y] = rgba("G")
            px[x + 3, y - 1] = rgba("K")
    px[x0 + round(2 * math.sin((h - 1) / 7 + ph)), base - h] = rgba("K")


def bg_dark():
    img = canvas(fill="K")
    rect(img, [12, 46, 257, 293], "N", "d")
    rect(img, [13, 47, 256, 48], "B")
    px = img.load()
    for y in range(60, 290, 12):  # subtle grid like a medical chart
        for x in range(20, 252, 3):
            px[x, y] = rgba("B")
    return img


# ------------------------------------------------------------ octopus (original design: round red mantle,
# yellow eyes with slit pupils, curled arm tips with pale suckers)
def octopus(mode="a", phase=0.0):
    img = canvas(48, 48)
    for i in (0, 7, 1, 6, 2, 5, 3, 4):  # outer arms behind, inner arms in front
        img.alpha_composite(arm(i, mode, phase))
    img.alpha_composite(mantle(mode))
    return img


def arm(i, mode, phase):
    """One outlined tentacle layer so the 8 arms read separately."""
    lay = canvas(48, 48)
    px = lay.load()
    cx = 24
    base = 14 + i * 20 / 7  # 14..34
    side = (base - cx) / 10  # -1..1
    pts = []
    for s in range(40):
        t = s / 39
        if mode == "jet":  # arms trail together behind the mantle
            x = base + (cx - base) * t * 0.6 + 0.9 * math.sin(t * 5 + i)
            y = 24 + t * 22
        elif mode == "crawl":  # arms spread flat on the sand, stepping
            x = base + side * t * 13 + 1.8 * math.sin(t * 4 + phase + i * 1.7)
            y = 24 + t * 14 - abs(side) * t * t * 4 - max(0.0, math.sin(phase + i * 1.7)) * t * 2.5
        else:  # floating, gentle wiggle
            x = base + side * t * 9 + 2.0 * math.sin(t * 4.2 + phase + i * 0.9)
            y = 24 + t * 19
        pts.append((x, y, 2.3 * (1 - t) + 0.5))
    for x, y, th in pts:
        r = int(th) + 1
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                X, Y = round(x + dx), round(y + dy)
                if dx * dx + dy * dy <= th * th and 0 < X < 47 and 0 < Y < 47:
                    px[X, Y] = rgba("R")
    for x in range(48):  # underside band
        ys = [y for y in range(48) if px[x, y][3]]
        if len(ys) > 2:
            px[x, max(ys)] = rgba("r")
    outline(lay)
    for k, (x, y, th) in enumerate(pts):  # a few pale suckers
        X, Y = round(x), round(y + th * 0.5)
        if k % 8 == 4 and th > 1.2 and px[X, Y][:3] == rgba("R")[:3]:
            px[X, Y] = rgba("Y")
    return lay


def mantle(mode):
    lay = canvas(48, 48)
    px = lay.load()
    cx, st = 24, (2 if mode == "jet" else 0)
    for y in range(48):
        for x in range(48):
            dome = ((x - cx) / 12.5) ** 2 + ((y - 13 + st) / (11 + st)) ** 2 <= 1 and y <= 24
            band = 19 <= y <= 25 and abs(x - cx) <= 10 - max(0, y - 23) * 2
            if dome or band:
                inner = ((x - cx + 3) / 12.5) ** 2 + ((y - 12 + st) / (11 + st)) ** 2 <= 1
                px[x, y] = rgba("R" if inner and y < 24 else "r")
    outline(lay)
    for x, y in ((17, 5), (18, 5), (19, 4), (20, 4), (16, 6), (17, 6), (16, 7)):  # banded highlight
        px[x, y - st] = rgba("o")
    px[15, 9 - st] = rgba("W")
    for x, y in ((29, 6), (32, 11), (27, 15), (20, 13)):  # skin spots
        px[x, y] = rgba("r")
    eye = from_ascii([".KKK.", "KYYWK", "KKKKK", "KYYYK", ".KKK."])  # slit pupil
    lay.alpha_composite(eye, (15, 18))
    lay.alpha_composite(eye, (28, 18))
    return lay


def shadow(img):
    return recolor(img, {k: "K" for k in "RroYW"})


def octo_icon():
    """16x14 tiny octopus for the blood comparison."""
    return from_ascii([
        "....KKKKKK......",
        "...KRoRRRRK.....",
        "..KRoRRRRRrK....",
        "..KRRRRRRRrK....",
        "..KRKYRRYKrK....",
        "..KRRRRRRRrK....",
        "...KRRRRRrK.....",
        "..KRKRKRKRKK....",
        ".KRKKRKRKKRK....",
        ".KRK.KRK.KRK....",
        "KRK..KRK..KRK...",
        "KRK.KRK...KRK...",
        ".KK.KK.....KK...",
        "................",
    ])


def human_icon():
    """12x16 tiny person (Nuri's colours avoided on purpose: generic grey-blue)."""
    return from_ascii([
        "....KKKK....",
        "...KSSSSK...",
        "...KSKKSK...",
        "...KSSSSK...",
        "....KssK....",
        "..KKKKKKKK..",
        ".KbbbbbbbbK.",
        "KSKbbbbbbKSK",
        "KSKbbbbbbKSK",
        "KSKbbbbbbKSK",
        ".KKBBBBBBKK.",
        "..KBBKKBBK..",
        "..KBBKKBBK..",
        "..KBBKKBBK..",
        "..KddKKddK..",
        "..KKK..KKK..",
    ])


# ------------------------------------------------------------ hearts, blood
HEART_BIG = [
    "..KKK...KKK..",
    ".KRRRK.KRRRK.",
    "KRWWRRKRRRRrK",
    "KRWRRRRRRRRrK",
    "KRRRRRRRRRRrK",
    "KRRRRRRRRRrrK",
    ".KRRRRRRRRrK.",
    "..KRRRRRRrK..",
    "...KRRRRrK...",
    "....KRRrK....",
    ".....KrK.....",
    "......K......",
]


def halo(img):
    """Pad by 1px and add a white rim outside the dark outline so hearts pop on the red mantle."""
    out = canvas(img.width + 2, img.height + 2)
    out.alpha_composite(img, (1, 1))
    return outline(out, "W")


def heart_small():
    return from_ascii([".KK.KK.", "KWoKopK", "KYooopK", ".KoopK.", "..KpK..", "...K..."])  # coral-pink, distinct from red


def dot(c, hi, lo):
    return from_ascii([".KK.", f"K{hi}{c}K", f"K{c}{lo}K", ".KK."])


def arrow(c, hi, lo):
    """17x9 dashed arrow pointing RIGHT (engine rotates)."""
    rows = [
        "..........K......",
        "..........KK.....",
        "..........KhK....",
        "KKKK.KKKK.KhcK...",
        "KhcK.KhcK.KccccK.",
        "KKKK.KKKK.KclK...",
        "..........KlK....",
        "..........KK.....",
        "..........K......",
    ]
    return from_ascii(rows, {"h": PAL[hi], "c": PAL[c], "l": PAL[lo]})


def drop(c, hi, lo):
    """16x22 blood drop."""
    img = canvas(16, 22)
    px = img.load()
    for y in range(1, 21):
        for x in range(16):
            if y < 12:
                inside = abs(x - 7.5) <= (y - 1) * 0.62
            else:
                inside = (x - 7.5) ** 2 + (y - 13.5) ** 2 <= 6.6 ** 2
            if inside:
                px[x, y] = rgba(lo if x > 9 or y > 17 else c)
    outline(img)
    for x, y in ((4, 11), (4, 12), (4, 13), (5, 10), (5, 14), (5, 11)):
        px[x, y] = rgba(hi)
    px[4, 15] = rgba("W")
    return img


def nugget(c, hi, lo, dk):
    """18x16 element chunk with bevel (Fe grey / Cu orange). Symbol text is engine label."""
    img = canvas(18, 16)
    rect(img, [1, 2, 16, 14], c, "K")
    rect(img, [3, 1, 14, 1], "K")
    rect(img, [3, 15, 14, 15], "K")
    rect(img, [2, 3, 15, 3], hi)
    rect(img, [2, 3, 2, 12], hi)
    rect(img, [3, 13, 15, 13], lo)
    rect(img, [15, 4, 15, 13], lo)
    rect(img, [5, 6, 7, 7], hi)
    rect(img, [10, 9, 12, 10], dk)
    px = img.load()
    for p in ((1, 2), (16, 2), (1, 14), (16, 14)):
        px[p] = (0, 0, 0, 0)
    return img


# ------------------------------------------------------------ section diagram
def section():
    """210x170 cut-away of the mantle (see module docstring for anchors)."""
    img = canvas(210, 170)
    px = img.load()
    for y in range(170):
        for x in range(210):
            dd = ((x - 105) / 100) ** 2 + ((y - 78) / 72) ** 2
            if dd <= 1:
                px[x, y] = rgba("R" if dd > 0.84 else "o" if dd > 0.78 else "S")
    for ax in (54, 78, 102, 126):  # arm stubs leaving the bottom
        for y in range(140, 169):
            for x in range(ax, ax + 16 - (y - 140) // 4):
                px[x + (y - 140) // 8, y] = rgba("R" if x < ax + 12 - (y - 140) // 4 else "r")
    outline(img)
    for gx, sp in ((14, 46), (164, 164)):  # comb gills: grey spine + white teeth
        rect(img, [sp - 1, 40, sp + 1, 116], "g", "K")
        for y in range(42, 115, 4):
            x0, x1 = (gx, sp - 2) if gx < 100 else (sp + 2, sp + 32)
            rect(img, [x0, y, x1, y + 2], "w", "K")
            rect(img, [x0 + 1, y + 1, x1 - 1, y + 1], "W")
    for y in range(12, 148, 2):  # faint centre seam
        if px[105, y][:3] == rgba("S")[:3]:
            px[105, y] = rgba("s")
    return img


# ------------------------------------------------------------ trucks & cargo
def o2_box():
    return from_ascii([
        "KKKKKKKKK",
        "KWWWWWWcK",
        "KWccWccbK",
        "KcWKKWcbK",
        "KcKcbKcbK",
        "KcWKKWcbK",
        "KcccccbbK",
        "KbbbbbbbK",
        "KKKKKKKKK",
    ])


def truck(c, hi, lo, boxes=0):
    """64x40 delivery truck facing RIGHT. Bed top y=24, boxes stack 2 per row from x 6."""
    img = canvas(64, 40)
    rect(img, [2, 24, 44, 32], c, "K")  # bed
    rect(img, [3, 25, 43, 25], hi)
    rect(img, [3, 31, 43, 31], lo)
    rect(img, [44, 12, 60, 32], c, "K")  # cab
    rect(img, [45, 13, 59, 13], hi)
    rect(img, [50, 15, 58, 22], "c", "K")  # window
    rect(img, [51, 16, 53, 17], "W")
    rect(img, [45, 31, 59, 31], lo)
    rect(img, [58, 27, 61, 28], "Y", "K")  # headlight
    rect(img, [1, 32, 62, 33], "d", "K")  # chassis
    for wx in (12, 50):
        disc(img, wx, 34, 4, "K")
        disc(img, wx, 34, 2, "g")
        img.load()[wx, 34] = rgba("w")
    b = o2_box()
    slots = [(6, 16), (16, 16), (6, 8), (16, 8)]  # bottom row first
    for x, y in slots[:boxes]:
        img.alpha_composite(b, (x, y))
    return img


def water_jet():
    """9x28 three trailing columns of water dots, pointing DOWN (behind an octopus moving up)."""
    img = canvas(9, 28)
    for x, off in ((0, 0), (4, 3), (7, 1)):
        for y in range(off, 26, 6):
            rect(img, [x, y, x + 1, y + 1], "W" if y < 14 else "c")
    return img


# ------------------------------------------------------------ human body diagram
def human():
    img = canvas(44, 96)
    px = img.load()
    for y in range(96):
        for x in range(44):
            head = (x - 22) ** 2 + (y - 10) ** 2 <= 64
            neck = 19 <= x <= 25 and 17 <= y <= 21
            torso = 12 <= x <= 32 and 21 <= y <= 56 and not (y < 24 and (x < 14 or x > 30))
            arm = (4 <= x <= 10 or 34 <= x <= 40) and 23 <= y <= 60
            sh = 9 <= x <= 35 and 22 <= y <= 27
            leg = (13 <= x <= 20 or 24 <= x <= 31) and 56 <= y <= 93
            if head or neck or torso or arm or sh or leg:
                px[x, y] = rgba("d")
    outline(img, "W")
    for y in range(28, 58):  # gap between arms and torso
        for x in (11, 33):
            if px[x, y][3]:
                px[x, y] = rgba("W")
    return img


# ------------------------------------------------------------ panels
def plate(w, fill="N"):
    """Label backing for engine text (w x 16)."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def bubble():
    """110x24 speech bubble, tail bottom-left; text area y 2..15."""
    img = canvas(110, 24)
    rect(img, [0, 0, 109, 17], "W", "K")
    rect(img, [1, 16, 108, 16], "w")
    img.alpha_composite(from_ascii(["KWWWWK", ".KWWK.", ".KWK..", "KK...."]), (10, 17))
    img.load()[11, 17] = rgba("W")
    return img


if __name__ == "__main__":
    oa = octopus("a", 0.0)
    out = {
        "bg_sea.png": bg_sea(), "bg_dark.png": bg_dark(),
        "octopus_a.png": oa, "octopus_b.png": octopus("b", math.pi),
        "octopus_shadow.png": shadow(oa), "octopus_jet.png": octopus("jet"),
        **{f"octopus_crawl_{i + 1}.png": octopus("crawl", i * math.pi / 2) for i in range(4)},
        "octo_icon.png": octo_icon(), "human_icon.png": human_icon(), "human.png": human(),
        "heart_big.png": halo(from_ascii(HEART_BIG)), "heart_big_grey.png": halo(from_ascii(HEART_BIG, {"R": "#94b0c2", "r": "#566c86"})),
        "heart_small.png": halo(heart_small()),
        "dot_red.png": dot("R", "o", "r"), "dot_blue.png": dot("b", "c", "B"),
        "arrow_red.png": arrow("R", "o", "r"), "arrow_blue.png": arrow("b", "c", "B"),
        "drop_red.png": drop("R", "o", "r"), "drop_blue.png": drop("b", "c", "B"),
        "elem_fe.png": nugget("w", "W", "g", "d"), "elem_cu.png": nugget("o", "Y", "H", "h"),
        "section.png": section(), "o2_box.png": o2_box(),
        "truck_red.png": truck("R", "o", "r"), "truck_blue.png": truck("b", "c", "B"),
        "truck_red_load.png": truck("R", "o", "r", 4), "truck_blue_load.png": truck("b", "c", "B", 3),
        "water_jet.png": water_jet(), "bubble.png": bubble(),
        "plate_wide.png": plate(170), "plate_small.png": plate(90),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert not bad, (name, bad)
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
