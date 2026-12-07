"""Episode art: 다트 한 개 최고점, 가운데일까? (dart-scoring)  ->  assets/*.png (1x, brand palette).
No numbers/text inside images: the engine draws every label.
Run: python public/episodes/dart-scoring/art.py

Board geometry (sprite 185x185, centre pixel (92,92); engine centres sprites, so place board
and every hl_*.png overlay at the SAME x,y,scale and they line up):
  angle a = degrees clockwise from 12 o'clock; sector k (0..19) spans k*18-9 .. k*18+9, ORDER[k] is its number.
  radii (px from centre, inclusive outer edge): see RINGS.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"

ORDER = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]
SIZE, C = 185, 92
# outer radius of each ring, inner -> outer (r compared as pixel distance from centre)
RINGS = [("bull50", 3.5), ("bull25", 9.5), ("single_in", 40.5), ("triple", 46.5),
         ("single_out", 66.5), ("double", 72.5), ("numbers", 88.5), ("rim", 91.5)]
NUM_R = 81  # number-ring label radius


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


def bands(img, keys, y0, y1):
    for i, k in enumerate(keys):
        rect(img, [0, y0 + (y1 - y0) * i // len(keys), img.width - 1, y0 + (y1 - y0) * (i + 1) // len(keys) - 1], k)


# ------------------------------------------------------------------ board
def where(x, y):
    """(ring, sector number, angle) of a board pixel, or (None, ...) outside."""
    dx, dy = x - C, y - C
    r = math.hypot(dx, dy)
    a = math.degrees(math.atan2(dx, -dy)) % 360
    num = ORDER[int(((a + 9) % 360) // 18)]
    for ring, ro in RINGS:
        if r <= ro:
            return ring, num, a
    return None, num, a


def board():
    img = canvas(SIZE, SIZE)
    px = img.load()
    for y in range(SIZE):
        for x in range(SIZE):
            ring, num, a = where(x, y)
            if ring is None:
                continue
            dark = ORDER.index(num) % 2 == 0          # 20 is a dark sector with red rings
            col = {
                "bull50": "R", "bull25": "G",
                "single_in": "d" if dark else "S", "single_out": "d" if dark else "S",
                "triple": "R" if dark else "G", "double": "R" if dark else "G",
                "numbers": "K",
                "rim": "g" if 200 <= a or a < 20 else "d",   # banded rim: lit upper-left
            }[ring]
            px[x, y] = rgba(col)
    # thin wire circles at ring edges, and outer outline
    for ro, col in ((9.5, "w"), (40.5, "w"), (46.5, "w"), (66.5, "w"), (72.5, "w")):
        ring_line(img, ro, col)
    ring_line(img, 92.5, "K", inner=91.5)
    return img


def ring_line(img, ro, col, inner=None):
    """Pixels with ro-1 < r <= ro (or inner < r <= ro)."""
    inner = ro - 1 if inner is None else inner
    px = img.load()
    for y in range(SIZE):
        for x in range(SIZE):
            if inner < math.hypot(x - C, y - C) <= ro:
                px[x, y] = rgba(col)


def highlight(pred, fill_a=150):
    """Board-sized overlay: translucent yellow fill, 1px yellow inner edge, 1px navy outer edge."""
    inside = {(x, y) for y in range(SIZE) for x in range(SIZE) if pred(*where(x, y)[:2])}
    img = canvas(SIZE, SIZE)
    px = img.load()
    n4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
    for x, y in inside:
        edge = any((x + dx, y + dy) not in inside for dx, dy in n4)
        px[x, y] = rgba("y") if edge else rgba("y", fill_a)
        for dx, dy in n4:
            q = (x + dx, y + dy)
            if q not in inside and 0 <= q[0] < SIZE and 0 <= q[1] < SIZE:
                px[q] = rgba("K")
    return img


# ------------------------------------------------------------------ darts
DART_SIDE = [  # flying, pointing right; tip at (29,4)
    "KKKK..........................",
    "KbbbKK........................",
    ".KbbbBKK......................",
    "..KBBBBKKKKKKKKKKKKKKK........",
    "..KbBBBddddKwWgwWgwWgKwwwwwwwW",
    "..KBBBBKKKKKKKKKKKKKKK........",
    ".KbbbBKK......................",
    "KbbbKK........................",
    "KKKK..........................",
]

def dart_stuck():
    """Stuck dart seen nearly head-on, 21x21: point at the centre pixel (10,10), short tail up-left."""
    img = canvas(21, 21)
    px = img.load()
    for x0, x1, y0, y1, col in ((5, 6, 0, 5, "B"), (0, 5, 5, 6, "B"), (5, 5, 1, 4, "b"), (1, 4, 5, 5, "b")):
        for y in range(y0, y1 + 1):                    # two flights, crossed
            for x in range(x0, x1 + 1):
                px[x, y] = rgba(col)
    for k, col in ((6, "d"), (7, "g"), (8, "w"), (9, "g"), (10, "W")):
        px[k, k] = rgba(col)
        if k < 10:
            px[k + 1, k] = rgba("g" if k > 6 else "d")
    body = [(x, y) for y in range(21) for x in range(21) if px[x, y][3]]
    for x, y in body:                                  # 1px outline
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= x + dx < 21 and 0 <= y + dy < 21 and not px[x + dx, y + dy][3]:
                px[x + dx, y + dy] = rgba("K")
    return img


def chalkboard():
    """Blank 72x52 chalkboard on legs-less frame; engine writes ×2 / ×3."""
    img = canvas(72, 52)
    rect(img, [0, 0, 71, 45], "H", "K")
    rect(img, [1, 1, 70, 1], "o")                       # lit top edge of frame
    rect(img, [1, 44, 70, 44], "h")
    rect(img, [4, 4, 67, 41], "e", "K")
    rect(img, [5, 5, 66, 12], "G")                      # banded board surface, lighter at top
    rect(img, [5, 5, 66, 5], "e")
    rect(img, [5, 13, 66, 40], "e")
    rect(img, [10, 30, 22, 30], "w")                    # old chalk smudges
    rect(img, [48, 18, 60, 18], "w")
    rect(img, [8, 46, 63, 51], "H", "K")                # chalk tray
    rect(img, [9, 47, 62, 47], "o")
    rect(img, [14, 44, 21, 46], "W", "K")               # chalk stick
    return img


def bg_wall():
    """Banded navy wall, wood wainscot rail, plank floor with a throw line. No signs/logos."""
    img = canvas()
    bands(img, "KKddNNN", 0, 232)
    for x in range(14, W, 54):                          # faint vertical panel seams
        rect(img, [x, 44, x, 231], "d")
    rect(img, [0, 232, W - 1, 247], "H", "K")           # wainscot rail
    rect(img, [0, 233, W - 1, 233], "o")
    rect(img, [0, 246, W - 1, 246], "h")
    rect(img, [0, 248, W - 1, 251], "K")                # shadow under rail
    bands(img, "hHHH", 252, 330)                        # floor, lighter toward viewer
    rect(img, [0, 330, W - 1, H - 1], "H")
    d = ImageDraw.Draw(img)
    for i, y in enumerate(range(259, H, 11)):           # plank joints
        d.line([0, y, W, y], fill=rgba("h"))
        for x in range((i * 37) % 70, W, 70):
            d.line([x, y - 10, x, y], fill=rgba("h"))
    rect(img, [0, 282, W - 1, 284], "w")                # throw line (oche)
    rect(img, [0, 285, W - 1, 285], "g")
    return img


if __name__ == "__main__":
    out = {
        "board.png": board(),
        "hl_single20.png": highlight(lambda ring, n: n == 20 and ring in ("single_in", "single_out")),
        "hl_double20.png": highlight(lambda ring, n: n == 20 and ring == "double"),
        "hl_triple20.png": highlight(lambda ring, n: n == 20 and ring == "triple"),
        "hl_bull25.png": highlight(lambda ring, n: ring == "bull25"),
        "hl_bull50.png": highlight(lambda ring, n: ring == "bull50"),
        "dart_side.png": from_ascii(DART_SIDE),
        "dart_stuck.png": dart_stuck(),
        "chalkboard.png": chalkboard(),
        "bg_wall.png": bg_wall(),
    }
    for n in (20, 1, 5):                                # whole scoring sector (explain 5)
        out[f"hl_sector{n}.png"] = highlight(
            lambda ring, m, n=n: m == n and ring in ("single_in", "triple", "single_out", "double"))
    for n in ORDER:                                     # number-ring cell (basics 1), avoids rotating pixel art
        out[f"hl_num{n}.png"] = highlight(lambda ring, m, n=n: m == n and ring == "numbers")
    # self-check: brand colours only, and ring order on the 20 axis (straight up from centre)
    brand = {rgba(v)[:3] for v in PAL.values()}
    for name, img in out.items():
        bad = {p[:3] for _, p in img.getcolors(1 << 16) if p[3] and p[:3] not in brand}
        assert not bad, (name, list(bad)[:3])
    up = [where(C, C - r)[0] for r in (0, 6, 30, 44, 60, 70, 80)]
    assert up == ["bull50", "bull25", "single_in", "triple", "single_out", "double", "numbers"], up
    assert where(C + 50, C - 5)[1] == 6 and where(C - 50, C - 5)[1] == 11 and where(C + 10, C - 60)[1] == 1
    for name, img in out.items():
        save(img, A / name)
        print(f"{name} {img.width}x{img.height}")
