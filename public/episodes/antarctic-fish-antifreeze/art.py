"""Episode art: 남극의 물고기가 얼지 않는 이유는?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/antarctic-fish-antifreeze/art.py

Science rules baked into the set:
- Fish are cold blue-grey with red-blooded lens art; no warm glow/steam, no white blood (icefish is off-topic).
- Ice inside the body never disappears: ice_stopped / fish_ice keep a SMALL crystal with yellow proteins stuck on.
- No numbers are baked in. Labels (0℃, 약 -1.9℃, "더 낮다" ...) go on plate_*.png as engine text.
- explain②: use 4x check.png + 1x qmark_grey.png over 5 fish (most, not all).

Thermometers (24x120) share one scale: mercury top y = 50 - 14*t (sprite px), t in ℃.
  thermo_warm +2 -> y22, thermo_zero 0 -> y50, thermo_blood -1 -> y64, thermo_sea -1.9 -> y77,
  thermo_body (no number, just "lower than sea") -> y86. Tick at 0℃ is the long cyan one.
bg_sea: ice floes top at y=86 (left floe x 6..96, right floe x 160..264) -> stand Nuri on y≈86.
        Open water gap x 97..159 (ice grains fall there). Seafloor from y≈268.
bg_lab: bench top at y=222 (cups/thermometer stand on it).
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, ICONS, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def ring(img, cx, cy, r, color):
    """Filled circle without the single-pixel nubs pixel.disc leaves at the 4 compass points."""
    px = img.load()
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + r:
                px[x, y] = rgba(color)


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour)."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


# ------------------------------------------------------------ backgrounds (270x480)
def floe(img, x0, x1, top):
    rect(img, [x0, top, x1, top + 14], "c", "K")
    rect(img, [x0 + 1, top + 1, x1 - 1, top + 3], "W")
    rect(img, [x0 + 1, top + 11, x1 - 1, top + 13], "b")  # submerged part
    px = img.load()
    for x in range(x0 + 6, x1 - 4, 11):
        px[x, top + 6] = rgba("W")
        px[x + 1, top + 6] = rgba("W")


def bg_sea():
    img = vgradient(canvas(), "b", "c", 0, 96, bands=4)  # polar sky
    vgradient_part(img, "b", "N", 96, 268, 5)
    rect(img, [0, 96, W, 96], "c")  # water line
    floe(img, 6, 96, 86)
    floe(img, 160, 264, 86)
    floe(img, 112, 140, 92)  # small drifting piece
    rnd, px = random.Random(11), img.load()
    for _ in range(40):  # faint suspended ice specks
        px[rnd.randrange(W), rnd.randrange(110, 260)] = rgba("c", 120)
    # seafloor: grey gravel, darker below (bottom area is covered by subtitles/UI)
    rect(img, [0, 268, W, H], "d")
    for x in range(W):
        y = 268 - (2 if (x // 9) % 3 == 0 else 0)
        px[x, y] = rgba("K")
        for yy in range(y + 1, 272):
            px[x, yy] = rgba("g")
    for _ in range(90):  # pebbles
        x, y = rnd.randrange(2, W - 4), rnd.randrange(272, 300)
        rect(img, [x, y, x + rnd.choice((2, 3)), y + 1], rnd.choice("wgg"), "K")
    for _ in range(60):
        px[rnd.randrange(W), rnd.randrange(300, H)] = rgba("g")
    return img


def vgradient_part(img, top, bottom, y0, y1, bands):
    # vgradient paints full width; reuse it on a strip so the sky above stays
    strip = vgradient(canvas(W, y1 - y0), top, bottom, 0, y1 - y0, bands=bands)
    img.alpha_composite(strip, (0, y0))


def bg_lab():
    img = vgradient(canvas(), "W", "w", 0, 222, bands=4)
    for x in range(0, W, 30):  # wall tiles
        rect(img, [x, 60, x, 221], "w")
    rect(img, [0, 222, W, 230], "w", "K")  # bench top
    rect(img, [1, 223, W - 1, 224], "W")
    rect(img, [0, 231, W, H], "H")
    rect(img, [0, 231, W, 231], "K")
    for y in range(240, H, 12):
        rect(img, [0, y, W, y], "h")
    return img


# ------------------------------------------------------------ fish
def fish(ice=False):
    """Notothenioid-ish fish facing RIGHT (36x20): big head, fan pectoral fin, spiny dorsal. Blue-grey, red-blooded.
    ice=True: tiny crystal with stuck proteins inside the body at sprite (8..12, 7..11)."""
    img = canvas(36, 20)
    px = img.load()
    cy = 10
    for x in range(36):
        for y in range(20):
            dy = y - cy
            body = ((x - 17) / 11) ** 2 + (dy / 4.5) ** 2 <= 1
            head = (x - 25) ** 2 + dy ** 2 <= 36 + 6 and x <= 31
            stalk = 4 <= x <= 7 and abs(dy) <= 1
            tail = 1 <= x <= 4 and abs(dy) <= 1 + (5 - x) * 1.3 and not (x == 1 and abs(dy) <= 1)
            if tail or stalk:
                px[x, y] = rgba("d")
            elif body or head:
                px[x, y] = rgba("d" if dy <= -4 else "w" if dy >= 2 else "g")
    for x in range(10, 21):  # spiny dorsal fin
        for y in range(cy - 6 - (1 if x % 3 == 0 else 0), cy - 4):
            if px[x, y][3] == 0:
                px[x, y] = rgba("d")
    outline(img)
    for x in range(22, 28):  # head highlight
        px[x, cy - 4] = rgba("w")
    for y in range(cy - 3, cy + 3):  # gill line
        px[21 - (1 if abs(y - cy) > 1 else 0), y] = rgba("K")
    rect(img, [26, cy - 3, 28, cy - 1], "W")  # eye
    rect(img, [27, cy - 2, 28, cy - 1], "K")
    rect(img, [28, cy + 2, 31, cy + 2], "K")  # mouth
    fin = from_ascii([  # big fan pectoral fin, behind the gill, reaching below the belly
        "....KKKK",
        "..KKwwwK",
        ".KwgwgwK",
        "KwgwgwwK",
        "KwgwgwK.",
        ".KKKKK..",
    ])
    img.alpha_composite(fin, (13, cy))
    if ice:
        img.alpha_composite(ice_small(), (8, cy - 3))
    return img


def ice_small():
    """5x5 tiny crystal with two protein pixels stuck on it (goes inside fish_ice)."""
    return from_ascii([
        ".yK..",
        "KWcK.",
        "KcWKy",
        ".KcK.",
        "..y..",
    ])


# ------------------------------------------------------------ ice & protein
def ice_grain():
    """3x3 drifting ice grain (no outline, reads on blue)."""
    return from_ascii([".W.", "WcW", ".c."])


def ice_seed():
    """9x9 hex ice crystal (the small one that enters the body)."""
    return from_ascii([
        "..KKKKK..",
        ".KWWWccK.",
        "KWWccccbK",
        "KWccccbbK",
        "KcccccbbK",
        "KccccbbbK",
        "KcccbbbbK",
        ".KcbbbbK.",
        "..KKKKK..",
    ])


def _branches(img, c, n):
    px = img.load()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for i in range(5, 5 + n):
            x, y = c + dx * i, c + dy * i
            px[x, y] = rgba("W")
            for ox, oy in ((dy, dx), (-dy, -dx)):
                if px[x + ox, y + oy][3] == 0:
                    px[x + ox, y + oy] = rgba("K")
        px[c + dx * (5 + n), c + dy * (5 + n)] = rgba("K")


def ice_branch():
    """21x21: the seed starting to sprout 4 short branches (explain③, '조금 뻗으려 한다')."""
    img = canvas(21, 21)
    img.alpha_composite(ice_seed(), (6, 6))
    _branches(img, 10, 3)
    return img


def ice_stopped():
    """21x21: same crystal, branches stopped short, yellow proteins stuck on all sides (explain④, answer②)."""
    img = canvas(21, 21)
    img.alpha_composite(ice_seed(), (6, 6))
    _branches(img, 10, 1)
    p = protein()
    for x, y in ((8, 1), (16, 6), (14, 15), (2, 12), (1, 4), (9, 16)):
        img.alpha_composite(p, (x, y))
    return img


def protein():
    """4x4 yellow protein dot."""
    return from_ascii([".yy.", "yYyy", "yyyo", ".yo."])


def protein_bar():
    """7x4 rod-shaped protein."""
    return from_ascii([".yyyyy.", "yYYyyyo", "yyyyyoo", ".oooo.."])


# ------------------------------------------------------------ lab / gauges
def thermo(t):
    """Thermometer 24x120, red mercury. Mercury top y = 50 - 14*t."""
    img = canvas(24, 120)
    rect(img, [7, 2, 13, 104], "W", "K")
    rect(img, [12, 3, 12, 103], "w")
    ring(img, 10, 109, 8, "K")
    ring(img, 10, 109, 7, "R")
    disc(img, 8, 107, 2, "o")
    top = round(50 - 14 * t)
    rect(img, [9, top, 11, 104], "R")
    rect(img, [9, top, 9, 104], "o")
    for i in range(-6, 7):  # half-degree ticks from +3 to -3
        y = 50 - 7 * i
        rect(img, [14, y, 15 if i % 2 else 17, y], "K")
    rect(img, [14, 50, 19, 50], "b")  # 0℃ long tick
    rect(img, [14, 49, 19, 49], "K")
    return img


def cup(sea, frozen):
    """Glass 36x44. sea: salt grains; frozen: water turned into a banded ice block."""
    img = canvas(36, 44)
    rect(img, [2, 4, 33, 43], "W", "K")
    rect(img, [3, 5, 32, 13], "W")
    if frozen:
        rect(img, [3, 12, 32, 42], "c")
        rect(img, [3, 12, 32, 14], "W")
        rect(img, [3, 34, 32, 42], "b")
        d = ImageDraw.Draw(img)
        d.line([10, 18, 16, 26, 14, 32], fill=rgba("W"))
        d.line([24, 20, 22, 28], fill=rgba("W"))
    else:
        rect(img, [3, 14, 32, 42], "b")
        rect(img, [3, 14, 32, 15], "c")
        rect(img, [3, 34, 32, 42], "B")
    if sea:
        px = img.load()
        for x, y in ((8, 20), (18, 25), (27, 19), (12, 31), (24, 37), (6, 38), (29, 29)):
            px[x, y] = rgba("W")
            px[x + 1, y] = rgba("W")
            px[x, y + 1] = rgba("w")
            px[x + 1, y + 1] = rgba("w")
    rect(img, [4, 5, 5, 41], "W")  # glass shine
    rect(img, [0, 2, 35, 4], "w", "K")  # rim
    return img


def salt():
    return from_ascii([".KKK.", "KWWwK", "KWwwK", "KwwgK", ".KKK."])


def lens():
    """Round magnifier view inside a blood vessel (96x96). Red background, sparse red cells near the edge;
    the centre (≈ 30..66) is left clear for proteins / ice."""
    img = canvas(96, 96)
    ring(img, 48, 48, 46, "K")
    ring(img, 48, 48, 45, "w")
    ring(img, 48, 48, 43, "g")
    ring(img, 48, 48, 41, "K")
    ring(img, 48, 48, 40, "R")
    px = img.load()
    for y in range(96):  # banded vessel walls top & bottom
        for x in range(96):
            if px[x, y][:3] == rgba("R")[:3] and abs(y - 48) > 28:
                px[x, y] = rgba("r")
    for x, y in ((22, 34), (70, 30), (24, 64), (72, 62), (48, 24), (46, 74), (16, 48), (80, 46)):
        ring(img, x, y, 4, "r")
        ring(img, x, y, 3, "p")
        disc(img, x, y, 1, "r")
    for x, y in ((26, 30), (66, 28), (40, 18)):  # glass glare
        px[x, y] = rgba("W", 170)
    rect(img, [24, 14, 30, 14], "W")
    rect(img, [20, 16, 22, 16], "W")
    return img


def calendar():
    """24x28 wall calendar; flip calendar_page.png (22x18) over it for '1년 내내'."""
    img = canvas(24, 28)
    rect(img, [0, 3, 23, 27], "W", "K")
    rect(img, [1, 4, 22, 9], "R")
    rect(img, [1, 9, 22, 9], "r")
    for x in (5, 17):
        rect(img, [x, 0, x + 1, 5], "g", "K")
    img.alpha_composite(calendar_page(), (1, 9))
    return img


def calendar_page():
    img = canvas(22, 18)
    rect(img, [0, 0, 21, 17], "W")
    rect(img, [0, 17, 21, 17], "w")
    px = img.load()
    for y in range(3, 16, 4):
        for x in range(2, 21, 4):
            px[x, y] = rgba("g")
            px[x + 1, y] = rgba("g")
    return img


# ------------------------------------------------------------ marks & panels
def check():
    return from_ascii([
        "........KKK",
        ".......KyyK",
        "......KyyK.",
        "KKK..KyyK..",
        "KyyKKyyK...",
        ".KyyyyK....",
        "..KyyK.....",
        "...KK......",
    ])


def qmark_grey():
    return from_ascii(ICONS["question"], {"W": PAL["w"]})




def exclaim():
    return from_ascii([
        ".KKK.",
        "KWWWK",
        "KWWWK",
        "KWWWK",
        ".KWK.",
        ".KWK.",
        "..K..",
        ".KKK.",
        "KWWWK",
        ".KKK.",
    ])


def arrow_down():
    return from_ascii([
        "...KKKKK...",
        "...KyyyK...",
        "...KyyyK...",
        "...KyyyK...",
        "...KyyyK...",
        "KKKKyyyKKKK",
        "KyyyyyyyyyK",
        ".KyyyyyyyK.",
        "..KyyyyyK..",
        "...KyyyK...",
        "....KyK....",
        ".....K.....",
    ])


def plate(w, fill="N"):
    """Label backing for engine text (w x 16)."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def checklist():
    """Paper panel 210x60 for two engine-text rows at y≈10 and y≈34 (text includes '+')."""
    img = canvas(210, 60)
    rect(img, [1, 1, 209, 59], "K")
    rect(img, [0, 0, 208, 58], "W", "K")
    rect(img, [1, 1, 207, 3], "Y")
    rect(img, [1, 56, 207, 57], "w")
    rect(img, [8, 30, 200, 30], "w")
    return img


if __name__ == "__main__":
    out = {
        "bg_sea.png": bg_sea(), "bg_lab.png": bg_lab(),
        "fish.png": fish(), "fish_ice.png": fish(ice=True),
        "ice_grain.png": ice_grain(), "ice_seed.png": ice_seed(), "ice_branch.png": ice_branch(),
        "ice_stopped.png": ice_stopped(), "protein.png": protein(), "protein_bar.png": protein_bar(),
        "thermo_warm.png": thermo(2), "thermo_zero.png": thermo(0), "thermo_blood.png": thermo(-1),
        "thermo_sea.png": thermo(-1.9), "thermo_body.png": thermo(-2.6),
        "cup_water.png": cup(False, False), "cup_water_ice.png": cup(False, True),
        "cup_sea.png": cup(True, False), "cup_sea_ice.png": cup(True, True),
        "salt.png": salt(), "lens.png": lens(), "calendar.png": calendar(), "calendar_page.png": calendar_page(),
        "check.png": check(), "qmark_grey.png": qmark_grey(), "exclaim.png": exclaim(),
        "arrow_down.png": arrow_down(), "plate_wide.png": plate(170), "plate_small.png": plate(90),
        "checklist.png": checklist(),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # sprites palette-only (bg gradients are banded blends)
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
