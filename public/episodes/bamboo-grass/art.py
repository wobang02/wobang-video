"""Episode art: 대나무는 나무일까, 풀일까?  ->  assets/*.png (1x, brand palette keys only).
Run: python public/episodes/bamboo-grass/art.py

Engine sprites are centre-anchored. Same-canvas sets (swap/crossfade at one x,y):
- bamboo_h1..h4   40x236  stalk bottom = canvas bottom; centre y = GY-118 puts the base on the ground line
- tree_ring_0..3  64x64   tree cross-section, 0..3 annual rings, radius +1px per ring; tree_rings_glow = rings only (y)
- bamboo_cut / bamboo_cut_glow  64x64  hollow ring, NO rings (storyboard rule); glow = 1px y ring outside
- stem_long_1..3 / cambium_1..3 / bamboo_long  96x150  vertical sections; cambium = W overlay of the y band
hill_front.png is the ground of bg_hill as a top layer, so a stalk placed before it can rise from behind the ground.
No text is baked in (labels are engine text).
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
GY = 262  # ground surface row (backgrounds)
CLEAR = (0, 0, 0, 0)


def rect(px, x0, y0, x1, y1, key):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px[x, y] = rgba(key)


def bands(img, keys, y0, y1):
    """Banded vertical gradient from palette keys only; a 2-letter key is a 50% checker of the two colours."""
    px = img.load()
    n = len(keys)
    for y in range(y0, y1):
        k = keys[(y - y0) * n // (y1 - y0)]
        for x in range(img.width):
            px[x, y] = rgba(k[(x + y) % len(k)])
    return img


def outline(img, key="K"):
    """Add a 1px outline on transparent pixels 4-adjacent to opaque ones."""
    p = img.load()
    edge = [(x, y) for y in range(img.height) for x in range(img.width) if not p[x, y][3] and any(
        0 <= x + a < img.width and 0 <= y + b < img.height and p[x + a, y + b][3]
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for x, y in edge:
        p[x, y] = rgba(key)
    return img


# ------------------------------------------------------------------ bamboo stalk
STALK = "cGGGGGGeeee"  # 11 interior columns: highlight / body / shade bands
LEAF = [
    "......KKK.",
    "...KKKGGGK",
    ".KKGGGGeK.",
    "KeeeeKKK..",
    ".KKK......",
]


def stalk(img, cx, bottom, h, node=24, leaves=True):
    """Bamboo stalk (13px incl. outline) standing on row `bottom`, nodes every `node` px with a 1px bulge."""
    px = img.load()
    x0 = cx - len(STALK) // 2
    top = bottom - h + 1
    for y in range(top, bottom + 1):
        px[x0 - 1, y] = px[x0 + len(STALK), y] = rgba("K")
        for i, k in enumerate(STALK):
            px[x0 + i, y] = rgba(k)
    for x in range(x0 - 1, x0 + len(STALK) + 1):
        px[x, top] = rgba("K")
    for y in range(bottom - node, top + 3, -node):  # node ring: dark line + light line above, bulge outside
        for i in range(len(STALK)):
            px[x0 + i, y] = rgba("e")
            px[x0 + i, y - 1] = rgba("c" if i < 7 else "G")
        px[x0 - 2, y] = px[x0 + len(STALK) + 1, y] = rgba("K")
    if leaves:
        leaf = from_ascii(LEAF)
        mirror = leaf.transpose(0)  # FLIP_LEFT_RIGHT
        img.alpha_composite(leaf, (x0 + len(STALK) - 1, top + 2))
        img.alpha_composite(mirror, (x0 - 9, top + 7))
        img.alpha_composite(leaf, (x0 + len(STALK) - 2, top + 12))


def bamboo(h):
    img = canvas(40, 236)
    stalk(img, 20, 235, h)
    return img


# ------------------------------------------------------------------ backgrounds
def ground(img, top_rows=("G",) * 4 + ("e",) * 8):
    px = img.load()
    for y in range(GY, H):
        k = top_rows[y - GY] if y - GY < len(top_rows) else ("H" if y < 300 else "h")
        for x in range(W):
            px[x, y] = rgba(k)
    rnd = random.Random(5)
    for _ in range(50):
        x, y = rnd.randrange(W), rnd.randrange(GY + 14, 296)
        px[x, y] = rgba("h")
    for x in range(3, W - 1, 7):  # grass tufts on the edge
        px[x, GY - 1] = rgba("G")
        px[x + 1, GY - 2] = rgba("G")


def bg_hill():
    img = bands(canvas(), ["b", "b", "bc", "c", "c"], 0, GY)
    px = img.load()
    for x in range(W):  # rolling green hills
        h = 22 + int(9 * math.sin(x / 37) + 4 * math.sin(x / 13 + 2))
        for y in range(GY - h, GY):
            px[x, y] = rgba("K" if y == GY - h else "e" if y > GY - h + 6 else "G")
    for cx, cy in ((48, 92), (200, 74)):  # pixel clouds
        for dx, dy, r in ((0, 0, 7), (9, -3, 8), (18, 0, 6)):
            disc(img, cx + dx, cy + dy, r, "W")
        rect(px, cx - 6, cy + 4, cx + 23, cy + 6, "W")
    ground(img)
    return img


def hill_front():
    img = canvas()
    ground(img)
    return img


def bg_note():
    img = canvas(fill="W")
    px = img.load()
    for y in range(60, H, 12):  # ruled lines
        for x in range(W):
            px[x, y] = rgba("w")
    for y in range(H):  # margin line
        px[22, y] = rgba("R")
    for y in range(44, H, 40):  # binder holes
        disc(img, 9, y + 20, 3, "w", outline="g")
    return img


def bg_lab():
    img = bands(canvas(), ["N", "NK", "K"], 0, H)
    px = img.load()
    for y in range(4, H, 10):
        for x in range(4, W, 10):
            px[x, y] = rgba("d")
    return img


def bg_bamboo():
    img = bands(canvas(), ["c", "c", "cG", "G"], 0, GY)
    px = img.load()
    rnd = random.Random(9)
    for x in range(-4, W, 17):  # far stalks, flat teal silhouettes
        if 112 < x < 160:
            continue
        w = 5
        for y in range(0, GY):
            for i in range(w):
                if 0 <= x + i < W:
                    px[x + i, y] = rgba("e" if (y + x) % 26 else "d")
    for x in (22, 70, 200, 248):  # near stalks (tapped stalk is the bamboo_h4 sprite, gap kept around x 112-160)
        stalk(img, x, GY - 1, GY + 10, node=26, leaves=False)
    for _ in range(140):  # canopy leaves along the top
        x, y = rnd.randrange(-8, W), rnd.randrange(30, 96)
        leaf = from_ascii(LEAF)
        img.alpha_composite(leaf if rnd.random() < 0.5 else leaf.transpose(0), (x, y))
    ground(img, ("G",) * 3 + ("e",) * 9)
    return img


# --------------------------------------------------------------------- icons
def icon_tree():
    img = canvas(26, 30)
    px = img.load()
    rect(px, 11, 18, 14, 28, "H")
    for y in range(18, 29):
        px[13, y] = px[14, y] = rgba("h")
    disc(img, 13, 11, 10, "e")
    disc(img, 12, 10, 8, "G")
    px[9, 6] = px[10, 6] = px[9, 7] = rgba("c")
    return outline(img)


GRASS = [
    "......G.......",
    ".G....G.......",
    ".G....GG....G.",
    ".GG...GG...G..",
    "..G...eG...G..",
    "..GG..eG..GG..",
    "..eG..eG..Ge..",
    "...G..eG..G...",
    "...eG.eG.eG...",
    "...eG.eG.eG...",
    "....eGeGeG....",
    "....eGeGeG....",
    ".....eGeG.....",
    ".....eGeG.....",
]


def icon_grass():
    g = from_ascii(GRASS)
    img = canvas(g.width + 2, g.height + 2)
    img.alpha_composite(g, (1, 1))
    return outline(img)


# ------------------------------------------------------------- cross-sections
def tree_ring(n):
    """Tree trunk cross-section: bark h, wood S, n annual rings H (concentric), radius 24+n."""
    img = canvas(64, 64)
    R = 24 + n
    disc(img, 32, 32, R, "h", outline="K")
    disc(img, 32, 32, R - 2, "S")
    disc(img, 32, 32, 2, "s")
    px = img.load()
    for i in range(1, n + 1):
        r = 6 * i
        for y in range(64):
            for x in range(64):
                d = math.hypot(x - 32, y - 32)
                if r - 0.5 <= d < r + 0.5:
                    px[x, y] = rgba("H")
    return img


def tree_rings_glow():
    img = tree_ring(3)
    p = img.load()
    for y in range(64):
        for x in range(64):
            p[x, y] = rgba("y") if p[x, y] == rgba("H") else CLEAR
    return img


def bamboo_cut():
    """Bamboo culm cross-section: one plain ring around an empty hollow. No concentric rings inside the wall."""
    img = canvas(64, 64)
    disc(img, 32, 32, 26, "e", outline="K")   # 1px dark skin edge
    disc(img, 32, 32, 25, "G")                # green skin
    disc(img, 32, 32, 23, "Y")                # plain pale wall
    disc(img, 32, 32, 15, "K")                # inner rim
    disc(img, 32, 32, 14, "d")                # empty hollow
    return img


def bamboo_cut_glow():
    img = canvas(64, 64)
    p = img.load()
    for y in range(64):
        for x in range(64):
            dd = (x - 32) ** 2 + (y - 32) ** 2
            if 27 ** 2 < dd <= 28 ** 2:
                p[x, y] = rgba("y")
    return img


# ------------------------------------------------------------ vertical sections
def stem_long(hw, overlay=False):
    """Tree stem vertical section (96x150): grain wood S/s, cambium band y, bark h/H. overlay=True -> band only, W."""
    img = canvas(96, 150)
    px = img.load()
    for x in range(48 - hw, 48 + hw):
        d = abs(x + 0.5 - 48)  # distance from centre line
        k = "K" if d > hw - 1 else "h" if d > hw - 2 else "H" if d > hw - 3 else "y" if d > hw - 5 else \
            ("s" if int(d) % 4 == 0 else "S")
        if overlay:
            k = "W" if k == "y" else None
        for y in range(150):
            if k:
                px[x, y] = rgba(k)
    return img


def bamboo_long():
    """Bamboo vertical section, same frame as stem_long_2: skin, wall, hollow with node walls; dotted w where a cambium would be."""
    img = canvas(96, 150)
    px = img.load()
    hw = 18
    for x in range(48 - hw, 48 + hw):
        d = abs(x + 0.5 - 48)
        k = "K" if d > hw - 1 else "e" if d > hw - 2 else "G" if d > hw - 3 else "Y" if d > hw - 8 else \
            "K" if d > hw - 9 else "d"
        for y in range(150):
            px[x, y] = rgba(k)
    for ny in (36, 110):  # node walls (diaphragms)
        for x in range(48 - hw + 8, 48 + hw - 8):
            for y in (ny - 2, ny + 2):
                px[x, y] = rgba("K")
            for y in range(ny - 1, ny + 2):
                px[x, y] = rgba("Y")
    for x in (48 - hw + 3, 48 + hw - 4):  # empty dotted line in the band's place (the y band sits at d=hw-4..hw-3)
        for y in range(150):
            px[x, y] = rgba("W" if y % 4 < 2 else "Y")
    return img


# --------------------------------------------------------------------- sprites
SHOOT = [  # bamboo shoot 죽순, base width = stalk width (13)
    "......K......",
    ".....KHK.....",
    ".....KHK.....",
    "....KHhHK....",
    "....KHhhK....",
    "...KHHhhHK...",
    "...KoHhhhK...",
    "..KHoHHhhhK..",
    "..KHHhHhhHK..",
    "..KoHhhHHhK..",
    ".KHoHhhhHhhK.",
    ".KHHHHhhhHhK.",
    ".KoHHhHhhhhK.",
    "KHoHhhHHhhhhK",
    "KHHHHhhhhHhhK",
    "KoHHhhHhhhhhK",
    "KHoHHhhhhhhhK",
    "KKKKKKKKKKKKK",
]
XMARK = [
    "KKK........KKK",
    "KRRK......KRRK",
    "KRRRK....KRRRK",
    ".KRRRK..KRRRK.",
    "..KRRRKKRRRK..",
    "...KRRRRRRK...",
    "....KRRRRK....",
    "....KRRRRK....",
    "...KRRRRRRK...",
    "..KRRRKKRRRK..",
    ".KRRRK..KRRRK.",
    "KRRRK....KRRRK",
    "KRRK......KRRK",
    "KKK........KKK",
]
CELL = ["KKKK", "KYYK", "KYyK", "KKKK"]


def ruler_w(w=17):
    """|<->| width marker; inner gap 15 = stalk 13 incl. outline + 1px air each side."""
    img = canvas(w + 2, 9)
    px = img.load()
    for y in range(1, 8):
        px[1, y] = px[w, y] = rgba("y")
    for x in range(2, w):
        px[x, 4] = rgba("y")
    for a in ((3, 3), (3, 5), (w - 2, 3), (w - 2, 5)):
        px[a] = rgba("y")
    return outline(img)


def ruler_v(h=81):
    """Vertical measuring stick, ticks every 8px, long tick every 40px. No numbers."""
    img = canvas(9, h + 2)
    px = img.load()
    rect(px, 1, 1, 7, h, "W")
    for y in range(1, h + 1, 8):
        for x in range(1, 4 if (y - 1) % 40 else 6):
            px[x, y] = rgba("K")
    return outline(img)


def arrow_up(h=40):
    img = canvas(13, h)
    px = img.load()
    rect(px, 5, 6, 7, h - 2, "y")
    for i in range(6):
        for x in range(6 - i, 7 + i):
            px[x, 1 + i] = rgba("y")
    for y in range(7, h - 1):
        px[7, y] = rgba("o")
    return outline(img)


def calendar():
    img = canvas(24, 24)
    px = img.load()
    rect(px, 1, 3, 22, 22, "W")
    rect(px, 1, 3, 22, 7, "R")
    for y in range(10, 21, 3):
        for x in range(4, 21, 4):
            px[x, y] = px[x + 1, y] = rgba("w")
    for x in (6, 17):  # binder rings
        rect(px, x, 1, x + 1, 4, "g")
    return outline(img)


def calendar_page():
    """Loose page that flips off the calendar (same position as calendar's page area)."""
    img = canvas(24, 24)
    px = img.load()
    rect(px, 1, 8, 22, 22, "W")
    for y in range(10, 21, 3):
        for x in range(4, 21, 4):
            px[x, y] = px[x + 1, y] = rgba("w")
    return outline(img)


def rice():
    """Rice plant 벼: a few green stalks and a drooping golden head of grains."""
    img = canvas(34, 84)
    d = ImageDraw.Draw(img)
    for x0, x1, top in ((16, 15, 14), (14, 9, 30), (18, 25, 28)):
        d.line([(x0, 82), (x1, top)], fill=rgba("G"))
        d.line([(x0 + 1, 82), (x1 + 1, top)], fill=rgba("e"))
    d.line([(15, 14), (17, 8), (21, 6), (25, 9), (27, 15), (28, 24)], fill=rgba("e"))  # main stalk bends over
    for t in range(14):  # grains along the drooping head
        u = t / 13
        x = round(19 + 9 * math.sin(u * 1.7))
        y = round(6 + 20 * u)
        for gx, gy in ((x - 2, y), (x + 1, y)):
            d.rectangle([gx, gy, gx + 1, gy + 1], fill=rgba("y" if t % 2 else "Y"))
    return outline(img)


def house_frame(w=200, h=150, roof=46):
    """House-shaped outline (roof + walls), 2px y line, empty inside; the roof hosts the engine label."""
    img = canvas(w, h)
    d = ImageDraw.Draw(img)
    pts = [(2, roof), (w // 2, 2), (w - 3, roof), (w - 3, h - 3), (2, h - 3), (2, roof)]
    d.line(pts, fill=rgba("y"), width=2)
    d.line([(2, roof), (w - 3, roof)], fill=rgba("y"), width=1)
    return outline(img)


def cut_line(w=56):
    img = canvas(w, 3)
    rect(img.load(), 1, 1, w - 2, 1, "W")
    return outline(img)


def panel(w=110, h=120):
    img = canvas(w, h)
    px = img.load()
    rect(px, 0, 0, w - 1, h - 1, "K")
    rect(px, 1, 1, w - 2, h - 2, "w")
    rect(px, 2, 2, w - 3, h - 3, "W")
    return img


if __name__ == "__main__":
    out = {
        "bg_hill.png": bg_hill(), "hill_front.png": hill_front(), "bg_note.png": bg_note(),
        "bg_lab.png": bg_lab(), "bg_bamboo.png": bg_bamboo(),
        "icon_tree.png": icon_tree(), "icon_grass.png": icon_grass(), "panel.png": panel(),
        "tree_rings_glow.png": tree_rings_glow(),
        "bamboo_cut.png": bamboo_cut(), "bamboo_cut_glow.png": bamboo_cut_glow(),
        "bamboo_long.png": bamboo_long(), "cell.png": from_ascii(CELL), "x_mark.png": from_ascii(XMARK),
        "shoot.png": from_ascii(SHOOT), "ruler_w.png": ruler_w(), "ruler_v.png": ruler_v(),
        "arrow_up.png": arrow_up(), "calendar.png": calendar(), "calendar_page.png": calendar_page(),
        "rice.png": rice(), "house_frame.png": house_frame(), "cut_line.png": cut_line(),
    }
    for n in range(4):
        out[f"tree_ring_{n}.png"] = tree_ring(n)
    for i, h in enumerate((50, 100, 160, 222), 1):
        out[f"bamboo_h{i}.png"] = bamboo(h)
    for i, hw in enumerate((14, 18, 22), 1):
        out[f"stem_long_{i}.png"], out[f"cambium_{i}.png"] = stem_long(hw), stem_long(hw, overlay=True)

    # self-check: palette only (opaque pixels), and the bamboo cut has exactly one wall band (no rings)
    pal = {rgba(k) for k in "KNBbcWwgdYyoRrGeSsHhPp"}
    for n, img in out.items():
        bad = {c for c in img.get_flattened_data() if c[3] and c not in pal}
        assert not bad, (n, list(bad)[:3])
    row = [out["bamboo_cut.png"].getpixel((x, 32)) for x in range(32, 64)]
    assert [k for i, k in enumerate(row) if i == 0 or k != row[i - 1]] == [rgba(k) for k in "dKYGeK"] + [CLEAR], row
    for n, img in out.items():
        save(img, A / n)
    print("wrote", ", ".join(f"{n} {img.size}" for n, img in out.items()))
    print("ground row GY", GY, "-> bamboo_h* centre y", GY - 118, "| stalk width 13 (ruler_w gap 15)")
