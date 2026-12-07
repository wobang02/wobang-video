"""Episode art: 강원도와 전라북도의 이름이 바뀌었다?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/region-renaming/art.py

Map: a simplified, symbolic South Korea (not official boundaries). All map_*/region_*/gwangju_* layers share one
canvas size, so stack them at the same x, y, scale. Region shapes are rough blocks, only meant to be recognisable.
No text is baked in: sign names, years, '도', '특별자치도', '특별법', labels are all engine text on blank plates.
There is deliberately no '전라남도' sign; the Jeonnam layer is only ever shown merged with Gwangju (answer ②).
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


# ------------------------------------------------------------ map geometry (symbolic)
KX, KY, PAD, TOP = 16, 19.5, 3, 38.95


def pt(lon, lat):
    return (round((lon - 125.9) * KX) + PAD, round((TOP - lat) * KY) + PAD)


MW, MH = pt(129.75, 33.0)[0] + PAD, pt(129.75, 33.0)[1] + PAD

SOUTH = [
    (126.55, 37.75), (126.68, 37.96), (127.2, 38.25), (127.6, 38.3), (128.0, 38.32), (128.36, 38.61),
    (128.6, 38.2), (128.9, 37.75), (129.2, 37.3), (129.35, 36.9), (129.4, 36.4), (129.38, 36.05), (129.57, 36.08),
    (129.45, 35.8), (129.35, 35.5), (129.1, 35.1), (128.7, 35.05), (128.6, 34.85), (128.4, 34.82), (128.15, 34.92),
    (127.9, 34.85), (127.7, 34.7), (127.45, 34.72), (127.35, 34.5), (127.1, 34.6), (126.85, 34.45), (126.53, 34.3),
    (126.4, 34.55), (126.3, 34.75), (126.4, 35.05), (126.45, 35.4), (126.62, 35.6), (126.5, 35.72), (126.72, 36.0),
    (126.55, 36.35), (126.48, 36.55), (126.15, 36.75), (126.35, 36.95), (126.7, 37.0), (126.62, 37.25),
    (126.6, 37.45),
]
NORTH = [(126.55, 37.75), (126.3, 37.8), (126.1, 38.0), (126.0, 38.15), (126.05, TOP), (128.12, TOP), (128.36, 38.61),
         (128.0, 38.32), (127.6, 38.3), (127.2, 38.25), (126.68, 37.96)]
JEJU = pt(126.55, 33.38)
GWANGJU = pt(126.85, 35.16)
# Rough region blocks, clipped by the land mask. Shared edges use identical points.
JB_JN = [(127.75, 35.3), (127.0, 35.36), (126.6, 35.45), (126.0, 35.4)]
REGIONS = {
    "gangwon": [(127.1, 38.7), (129.6, 38.7), (129.6, 37.05), (128.9, 37.05), (128.4, 37.15), (127.9, 37.25),
                (127.6, 37.45), (127.45, 37.7), (127.15, 37.95)],
    "jeonbuk": [(126.0, 36.12), (126.9, 36.05), (127.3, 36.15), (127.65, 36.0), (127.95, 35.85), (127.85, 35.55)]
               + JB_JN,
    "jeonnam": JB_JN[::-1] + [(127.75, 35.3), (127.9, 35.0), (127.85, 34.3), (125.9, 34.0)],
}
COLORS = {  # (fill, edge band): settled colour per region; "hi" = yellow blink/highlight
    "gangwon": ("b", "B"), "jeonbuk": ("o", "R"), "jeonnam": ("p", "r"), "jeju": ("c", "b"), "hi": ("y", "o"),
}


def poly_mask(poly):
    m = Image.new("1", (MW, MH), 0)
    ImageDraw.Draw(m).polygon([pt(*p) for p in poly], fill=1)
    return m.load()


SOUTH_M, NORTH_M = poly_mask(SOUTH), poly_mask(NORTH)
JEJU_PX = {(JEJU[0] + dx, JEJU[1] + dy) for dx in range(-5, 6) for dy in range(-3, 4)
           if (dx / 5.5) ** 2 + (dy / 3.2) ** 2 <= 1}
LAND = {(x, y) for y in range(MH) for x in range(MW) if SOUTH_M[x, y]} | JEJU_PX

LABEL = {p: "jeju" for p in JEJU_PX}
for name, poly in REGIONS.items():  # later regions win shared border pixels
    m = poly_mask(poly)
    for p in LAND - JEJU_PX:
        if m[p]:
            LABEL[p] = name


def nb4(x, y):
    return ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))


def nb8(x, y):
    return [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]


def outline(img, pixels):
    px = img.load()
    for x, y in {n for p in pixels for n in nb8(*p)} - set(pixels):
        if 0 <= x < MW and 0 <= y < MH and not px[x, y][3]:
            px[x, y] = rgba("K")


def map_base():
    """South land green with region border lines (e), grey strip north of the MDL, Jeju, 1px K coast."""
    img = canvas(MW, MH)
    px = img.load()
    for y in range(MH):
        for x in range(MW):
            if NORTH_M[x, y] and not SOUTH_M[x, y]:
                px[x, y] = rgba("w")
    for (x, y) in LAND:
        border = any(n in LAND and LABEL.get(n) != LABEL.get((x, y)) for n in nb4(x, y))
        px[x, y] = rgba("e" if border else "G")
    for x, y in LAND:  # sparse field dots for texture
        if x % 7 == 0 and y % 6 == 0 and all(n in LAND for n in nb8(x, y)):
            px[x, y] = rgba("e")
    outline(img, LAND)
    for x in range(MW):  # MDL line on the grey side
        for y in range(MH):
            if NORTH_M[x, y] and not SOUTH_M[x, y] and any(0 <= n[0] < MW and 0 <= n[1] < MH and SOUTH_M[n]
                                                           for n in nb4(x, y)):
                px[x, y] = rgba("K")
    return img


def region(names, colors, with_gwangju=False):
    """Coloured overlay for one or more regions: fill + 1px darker inner edge band (banded shading)."""
    fill, edge = COLORS[colors]
    pix = {p for p, n in LABEL.items() if n in names}
    img = canvas(MW, MH)
    px = img.load()
    for p in pix:
        px[p] = rgba(edge if any(n not in pix for n in nb4(*p)) else fill)
    if with_gwangju:  # merged: Gwangju painted the same colour, no separate dot
        disc(img, GWANGJU[0], GWANGJU[1], 2, fill)
    return img


def gwangju_dot():
    img = canvas(MW, MH)
    disc(img, GWANGJU[0], GWANGJU[1], 2, "R", outline="K")
    img.load()[GWANGJU[0] - 1, GWANGJU[1] - 1] = rgba("W")
    return img


def centroid(name):
    pix = [p for p, n in LABEL.items() if n == name]
    return (sum(x for x, _ in pix) // len(pix), sum(y for _, y in pix) // len(pix))


# ------------------------------------------------------------ backgrounds
def bg_sea():
    """Sky-blue banded sea for the map scenes, with sparse wave glints."""
    img = vgradient(canvas(), "b", "c", 0, H, bands=8)
    px, rnd = img.load(), random.Random(11)
    for _ in range(45):
        x, y = rnd.randrange(W - 4), rnd.randrange(50, H)
        for k in range(4):
            px[x + k, y] = rgba("W" if k in (1, 2) else "c")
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


# ------------------------------------------------------------ sprites
def sign(w):
    """Wooden name sign on two posts; name is engine text centred on the board (board centre y = 11)."""
    img = canvas(w, 34)
    for x in (w // 4, 3 * w // 4):
        rect(img, [x - 2, 18, x + 2, 33], "H", "K")
        rect(img, [x - 1, 19, x - 1, 32], "o")
    rect(img, [0, 0, w - 1, 22], "H", "K")
    rect(img, [1, 1, w - 2, 2], "o")
    rect(img, [1, 20, w - 2, 21], "h")
    for x, y in ((3, 4), (w - 4, 4), (3, 18), (w - 4, 18)):  # nails
        img.load()[x, y] = rgba("w")
    return img


def block(w, fill, light, dark):
    """Letter block for the '도' / '특별자치도' swap; letters are engine text."""
    img = canvas(w, 18)
    rect(img, [0, 0, w - 1, 17], fill, "K")
    rect(img, [1, 1, w - 2, 2], light)
    rect(img, [1, 15, w - 2, 16], dark)
    return img


def year_card():
    """Falling number card (2023 / 2024 / 2026.7.1 are engine text)."""
    img = canvas(64, 22)
    rect(img, [1, 1, 63, 21], "K")
    rect(img, [0, 0, 62, 20], "W", "K")
    rect(img, [1, 1, 61, 4], "R")
    rect(img, [1, 18, 61, 19], "w")
    for x in (10, 52):  # binder rings
        rect(img, [x, 0, x + 1, 3], "d")
    return img


def plate(w, fill="N"):
    """Label backing for engine text (628년, 특별자치도 ×3 ...)."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def house(roof):
    return from_ascii([
        ".......KK.......",
        "......KrrK......",
        ".....KrRRrK.....",
        "....KrRRRRrK....",
        "...KrRRRRRRrK...",
        "..KrRRRRRRRRrK..",
        ".KKKKKKKKKKKKKK.",
        "..KWWWWWWWWWwK..",
        "..KWKKKWWKKKwK..",
        "..KWKcKWWKcKwK..",
        "..KWKKKWWKKKwK..",
        "..KWWWWKKWWWwK..",
        "..KWWWKHHKWWwK..",
        "..KwwwKHHKwwwK..",
        "..KKKKKKKKKKKK..",
    ], {"R": roof[0], "r": roof[1]})


VILLAGER = [
    "..KKK..",
    ".KhhhK.",
    ".KSSSK.",
    ".KSKSK.",
    "..KKK..",
    ".KTTTK.",
    "KSTTTSK",
    "KKTTTKK",
    ".KTTTK.",
    ".KK.KK.",
]
VILLAGER_UP = [
    ".....KS",
    "..KKKKS",
    ".KhhhKS",
    ".KSSSKT",
    ".KSKSKT",
    "..KKKKT",
    ".KTTTTK",
    "KSTTTK.",
    "KKTTTK.",
    ".KTTTK.",
    ".KK.KK.",
]


def villager(shirt, up=False):
    rows = VILLAGER_UP if up else [VILLAGER[0]] + VILLAGER  # same height in both poses
    return from_ascii(rows, {"T": shirt})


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


def key():
    """Yellow key = 권한 (authority)."""
    return from_ascii([
        "..KKKK..........",
        ".KYyyoK.........",
        "KYyKKyoKKKKKKKKK",
        "KyK..KoYYYYYYYyK",
        "KyK..KoyyyyyyyyK",
        "KyoKKooKKKKoKoKK",
        ".KoooK.....KoKoK",
        "..KKKK......K.K.",
    ])


def star_badge():
    img = canvas(17, 17)
    disc(img, 8, 8, 7, "R", outline="K")
    disc(img, 8, 8, 6, "p")
    disc(img, 8, 8, 5, "R")
    img.alpha_composite(from_ascii([
        "....K....",
        "...KyK...",
        "KKKKyKKKK",
        "KyyyyyyyK",
        ".KyyyyyK.",
        "..KyyyK..",
        ".KyyKyyK.",
        "KyK...KyK",
        "KK.....KK",
    ]), (4, 4))
    return img


def assembly():
    """Generic domed parliament-style building (not a copy of any real building)."""
    dome = disc(canvas(64, 46), 32, 18, 13, "w", outline="K")
    img = canvas(64, 46)
    img.alpha_composite(dome.crop((0, 0, 64, 18)), (0, 0))  # upper half of the dome only
    px = img.load()
    for y in range(4, 18):                          # banded dome shading: right third darker
        for x in range(32, 46):
            if px[x, y][:3] == rgba("w")[:3] and x > 38:
                px[x, y] = rgba("g")
    for x in range(22, 44, 5):                      # dome ribs
        for y in range(8, 18):
            if px[x, y][:3] in (rgba("w")[:3], rgba("g")[:3]):
                px[x, y] = rgba("g")
    rect(img, [31, 0, 33, 4], "y", "K")             # finial
    rect(img, [10, 17, 53, 21], "W", "K")           # entablature
    rect(img, [11, 18, 52, 18], "w")
    for x in range(12, 52, 6):                      # columns
        rect(img, [x, 22, x + 3, 38], "W", "K")
        rect(img, [x + 3, 23, x + 3, 37], "w")
    for x in range(16, 52, 6):                      # shadowed gaps between columns
        rect(img, [x, 22, x + 1, 37], "d")
    rect(img, [4, 39, 59, 42], "w", "K")            # steps
    rect(img, [0, 42, 63, 45], "g", "K")
    rect(img, [1, 43, 62, 43], "w")
    return img


def scroll_open():
    """Law scroll; seal_red.png goes on it, title '특별법' is engine text."""
    img = canvas(62, 72)
    rect(img, [4, 5, 57, 66], "Y", "K")
    rect(img, [5, 6, 56, 10], "W")
    for y in range(18, 50, 5):
        rect(img, [10, y, 51 - (y % 3) * 4, y], "o")
    for y0 in (0, 64):
        rect(img, [0, y0, 61, y0 + 7], "H", "K")
        rect(img, [1, y0 + 1, 60, y0 + 2], "o")
        rect(img, [0, y0 + 2, 1, y0 + 5], "y")
        rect(img, [60, y0 + 2, 61, y0 + 5], "y")
    return img


def scroll_closed():
    img = canvas(62, 12)
    rect(img, [3, 1, 58, 10], "Y", "K")
    rect(img, [4, 2, 57, 3], "W")
    rect(img, [0, 2, 3, 9], "H", "K")
    rect(img, [58, 2, 61, 9], "H", "K")
    rect(img, [28, 1, 33, 10], "R", "K")
    return img


def seal():
    """Red square seal imprint; '특별법' engine text (white, size 12) sits on it."""
    img = canvas(46, 20)
    rect(img, [0, 0, 45, 19], "R", "K")
    rect(img, [2, 2, 43, 17], None, "W")
    rect(img, [3, 3, 42, 16], "R")
    px = img.load()
    for x, y in ((5, 15), (40, 4), (22, 16), (9, 4)):  # worn ink specks
        px[x, y] = rgba("p")
    return img


def checklist():
    """Paper panel with two empty tick boxes; item text is engine text to the right of each box."""
    img = canvas(150, 52)
    rect(img, [1, 1, 149, 51], "K")
    rect(img, [0, 0, 148, 50], "W", "K")
    rect(img, [1, 1, 147, 3], "Y")
    rect(img, [1, 48, 147, 49], "w")
    for y in (10, 30):
        rect(img, [8, y, 19, y + 11], "W", "K")
        rect(img, [9, y + 10, 18, y + 10], "w")
    return img


if __name__ == "__main__":
    out = {
        "bg_sea.png": bg_sea(), "bg_classroom.png": bg_classroom(),
        "map_base.png": map_base(),
        "region_gangwon.png": region({"gangwon"}, "gangwon"),
        "region_gangwon_hi.png": region({"gangwon"}, "hi"),
        "region_jeonbuk.png": region({"jeonbuk"}, "jeonbuk"),
        "region_jeonbuk_hi.png": region({"jeonbuk"}, "hi"),
        "region_jeju.png": region({"jeju"}, "jeju"),
        "region_jeju_hi.png": region({"jeju"}, "hi"),
        "region_jeonnam_gwangju.png": region({"jeonnam"}, "jeonnam", with_gwangju=True),
        "region_jeonnam_gwangju_hi.png": region({"jeonnam"}, "hi", with_gwangju=True),
        "gwangju_dot.png": gwangju_dot(),
        "sign_wide.png": sign(124), "sign.png": sign(80),
        "block_do.png": block(18, "w", "W", "g"), "block_special.png": block(68, "y", "Y", "o"),
        "year_card.png": year_card(), "plate_wide.png": plate(110), "plate_small.png": plate(56),
        "house_red.png": house("Rr"), "house_blue.png": house("BN"), "house_teal.png": house("Ge"),
        "villager_b.png": villager("b"), "villager_b_up.png": villager("b", True),
        "villager_o.png": villager("o"), "villager_o_up.png": villager("o", True),
        "villager_G.png": villager("G"), "villager_G_up.png": villager("G", True),
        "check.png": check(), "key.png": key(), "star_badge.png": star_badge(),
        "assembly.png": assembly(), "scroll_open.png": scroll_open(), "scroll_closed.png": scroll_closed(),
        "seal.png": seal(), "checklist.png": checklist(),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        if name.startswith(("map_", "region_", "gwangju_")):
            assert img.size == (MW, MH), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # sprites palette-only (bg gradients are banded blends)
        save(img, A / name)
    assert {"gangwon", "jeonbuk", "jeonnam", "jeju"} <= set(LABEL.values())
    print("map layer size", (MW, MH), "| region centroids (map px):",
          {n: centroid(n) for n in ("gangwon", "jeonbuk", "jeonnam", "jeju")}, "| gwangju", GWANGJU)
    print("wrote", len(out), "files:", ", ".join(out))
