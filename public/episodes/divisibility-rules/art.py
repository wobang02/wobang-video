"""Episode art: 3의 배수는 왜 자리 숫자를 더할까? (배수 판정법)  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/divisibility-rules/art.py

No digits, operators or words are baked into any image: 738, 10 = 9 + 1, 백/십/일, BONUS, ÷3 OK ... are all
engine text (white or yellow, size >= 12). Panels meant to carry text are dark (N/K/r) so white text reads.

Digit-card geometry (card_row*.png, all at the same scale s):
  a row of n cells is (21n+1) x 30 px; cell i (0-based) centre x = left + 21i + 11, centre y = top + 15.
  hl_cell1.png (26x34) / hl_cell2.png (47x34) are centred on one cell / the last two cells (no fill inside).
  Engine digit text: size 24 at s=1, size 48 at s=2 (text is not scaled with the sprite).
Block units: cube = 5px pitch (+1 outline). rod10 = 10 cubes, rod9 = 9, flat99 = 10x10 minus one corner cube.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"

BOARD = (8, 48, 261, 256)   # outer frame box of the chalkboard in bg_chalkboard.png
FLOOR_Y = 282               # floor line: Nuri (scale 2) centre y ~ 258 puts feet on it


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


def outlined(img, color="K"):
    """Add a 1px 4-neighbour outline around every opaque pixel (canvas grows by 1px each side)."""
    out = canvas(img.width + 2, img.height + 2)
    out.alpha_composite(img, (1, 1))
    src, px = out.copy().load(), out.load()
    for y in range(out.height):
        for x in range(out.width):
            if not src[x, y][3] and any(0 <= x + dx < out.width and 0 <= y + dy < out.height and src[x + dx, y + dy][3]
                                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                px[x, y] = rgba(color)
    return out


def sprite(rows, pal=None):
    return outlined(from_ascii(rows, pal))


# ------------------------------------------------------------ background
def bg_chalkboard():
    """Classroom wall, big green chalkboard (wood frame + chalk tray), wooden floor from FLOOR_Y."""
    img = canvas(fill="w")
    x0, y0, x1, y1 = BOARD
    ov = canvas()                 # translucent details go on an overlay, then alpha-composite (no holes)
    o = ImageDraw.Draw(ov)
    # wall: light grey with faint vertical panel seams and a darker skirting band near the floor
    for x in range(0, W, 45):
        o.line([(x, 0), (x, FLOOR_Y - 15)], fill=rgba("g", 60))
    img.alpha_composite(ov)
    rect(img, [0, FLOOR_Y - 14, W - 1, FLOOR_Y - 1], "g")
    rect(img, [0, FLOOR_Y - 14, W - 1, FLOOR_Y - 14], "W")
    # floor: banded wood, long horizontal planks with sparse joints
    for i, c in enumerate(("H", "H", "h", "h", "K")):
        ya = FLOOR_Y + (H - FLOOR_Y) * i // 5
        rect(img, [0, ya, W - 1, H - 1], c)
    rect(img, [0, FLOOR_Y, W - 1, FLOOR_Y], "K")
    rect(img, [0, FLOOR_Y + 1, W - 1, FLOOR_Y + 1], "o")
    ov = canvas()
    o = ImageDraw.Draw(ov)
    for j, y in enumerate(range(FLOOR_Y + 10, H, 12)):
        o.line([(0, y), (W, y)], fill=rgba("K", 90))
        x = 20 + (j * 97) % 150
        o.line([(x, y - 11), (x, y - 1)], fill=rgba("K", 60))
    img.alpha_composite(ov)
    # board frame (wood)
    rect(img, [x0, y0, x1, y1], "H", "K")
    rect(img, [x0 + 1, y0 + 1, x1 - 1, y0 + 1], "o")
    rect(img, [x0 + 1, y1 - 1, x1 - 1, y1 - 1], "h")
    # board surface: two bands of dark green (lower band darkened by a translucent navy layer)
    bx0, by0, bx1, by1 = x0 + 5, y0 + 5, x1 - 5, y1 - 5
    rect(img, [bx0 - 1, by0 - 1, bx1 + 1, by1 + 1], "K")
    rect(img, [bx0, by0, bx1, by1], "e")
    shade = canvas()
    rect(shade, [bx0, by0 + (by1 - by0) * 3 // 5, bx1, by1], "K", None)
    shade.putalpha(shade.getchannel("A").point(lambda a: 70 if a else 0))
    img.alpha_composite(shade)
    rect(img, [bx0, by0, bx1, by0], "G")
    # faint chalk-dust strokes (semi-transparent white, crisp 1px)
    ov = canvas()
    o = ImageDraw.Draw(ov)
    for i in range(14):
        sx = bx0 + 8 + (i * 71) % (bx1 - bx0 - 40)
        sy = by0 + 10 + (i * 43) % (by1 - by0 - 20)
        ln = 10 + (i * 13) % 22
        o.line([(sx, sy), (sx + ln, sy)], fill=rgba("W", 30))
    img.alpha_composite(ov)
    # chalk tray + chalk pieces + eraser
    rect(img, [x0 - 2, y1 + 1, x1 + 2, y1 + 6], "H", "K")
    rect(img, [x0 - 1, y1 + 2, x1 + 1, y1 + 2], "o")
    for cx, c in ((30, "W"), (40, "Y"), (48, "W")):
        rect(img, [cx, y1 - 1, cx + 6, y1 + 1], c, "K")
    rect(img, [200, y1 - 3, 218, y1 + 1], "N", "K")      # eraser
    rect(img, [201, y1 - 2, 217, y1 - 2], "B")
    return img


# ------------------------------------------------------------ digit cards / highlight frames
def card_row(n, on=False):
    """n joined digit cells (dark, for white engine digits). on=True: yellow cell borders (all cells)."""
    w = 21 * n + 1
    img = canvas(w, 30)
    for i in range(n):
        x = 21 * i
        rect(img, [x, 0, x + 21, 29], "K")
        rect(img, [x + 1, 1, x + 20, 28], "y" if on else "w")
        rect(img, [x + 2, 2, x + 19, 27], "N")
        rect(img, [x + 2, 2, x + 19, 2], "B")
        rect(img, [x + 2, 27, x + 19, 27], "K")
    return img


def hl_cells(n):
    """Yellow 2px highlight ring (K outline in/out) around n adjacent cells; hollow."""
    w = 21 * n + 1 + 4
    img = canvas(w, 34)
    rect(img, [0, 0, w - 1, 33], "K")
    rect(img, [1, 1, w - 2, 32], "y")
    rect(img, [2, 2, w - 3, 31], "Y")
    rect(img, [3, 3, w - 4, 30], "K")
    ImageDraw.Draw(img).rectangle([4, 4, w - 5, 29], fill=(0, 0, 0, 0))
    return img


def place_card(head):
    """Place-value card: coloured header (engine writes 백/십/일, size 12 white) over a dark digit body.
    36x48; header centre y = 8, body centre y = 29 (digit text size 24)."""
    img = canvas(36, 48)
    rect(img, [0, 0, 35, 47], "K")
    rect(img, [1, 1, 34, 15], head)
    rect(img, [1, 1, 34, 1], {"R": "o", "B": "b", "e": "G"}[head])
    rect(img, [1, 15, 34, 15], {"R": "r", "B": "N", "e": "K"}[head])
    rect(img, [1, 16, 34, 46], "w")
    rect(img, [2, 17, 33, 45], "N")
    rect(img, [2, 17, 33, 17], "B")
    return img


# ------------------------------------------------------------ blocks (divisible chunks)
CUBE_C = {"B": ("b", "N"), "y": ("Y", "o"), "W": ("W", "w"), "G": ("G", "e"), "R": ("o", "r")}


def cube_at(img, x, y, c):
    """One 6x6 cube cell with K outline at (x, y); neighbours share the outline (pitch 5)."""
    hi, lo = CUBE_C[c]
    rect(img, [x, y, x + 5, y + 5], "K")
    rect(img, [x + 1, y + 1, x + 4, y + 4], c)
    rect(img, [x + 1, y + 1, x + 4, y + 1], hi)
    rect(img, [x + 4, y + 2, x + 4, y + 4], lo)


def rod(n, c="B", gap_every=0):
    """Horizontal bar of n cubes; gap_every=3 splits it into groups of 3 with 2px gaps (shows ÷3)."""
    gaps = (n - 1) // gap_every if gap_every else 0
    img = canvas(5 * n + 1 + 2 * gaps, 6)
    x = 0
    for i in range(n):
        cube_at(img, x, 0, c)
        x += 5
        if gap_every and (i + 1) % gap_every == 0 and i < n - 1:
            x += 2
    return img


def rod_split():
    """10-rod drawn as 9 blue + 1 yellow (still touching) — first frame of 10 = 9 + 1."""
    img = rod(10, "B")
    cube_at(img, 45, 0, "y")
    return img


def flat(n=100, c="B", last="y"):
    """10x10 flat. n=99: top-right cube missing; last=colour of that 100th cube if n=100 (None = same)."""
    img = canvas(51, 51)
    for r in range(10):
        for k in range(10):
            corner = r == 0 and k == 9
            if corner and n == 99:
                continue
            cube_at(img, 5 * k, 5 * r, last if corner and last else c)
    return img


def cube(c="y"):
    img = canvas(6, 6)
    cube_at(img, 0, 0, c)
    return img


def bead_row(n, c="B", gap_every=0):
    """Row of n 7px beads on a string; optional grouping gaps (e.g. 9 beads as 3|3|3)."""
    gaps = (n - 1) // gap_every if gap_every else 0
    w = 8 * n + 4 * gaps + 5
    img = canvas(w, 11)
    rect(img, [0, 5, w - 1, 5], "H")
    x = 3
    for i in range(n):
        disc(img, x + 3, 5, 3, c, "K")
        img.load()[x + 2, 3] = rgba("W")
        x += 8
        if gap_every and (i + 1) % gap_every == 0 and i < n - 1:
            x += 4
    return img


def group_box(w, h, c="b"):
    """Dashed bracket box drawn around a block group (hollow)."""
    img = canvas(w, h)
    px = img.load()
    for x in range(w):
        for y in (0, h - 1):
            if (x // 3) % 2 == 0:
                px[x, y] = rgba(c)
    for y in range(h):
        for x in (0, w - 1):
            if (y // 3) % 2 == 0:
                px[x, y] = rgba(c)
    return img


# ------------------------------------------------------------ panels / plates
def box(w, h, kind):
    """Equation box. kind 'blue': B frame, N inside (7×99 + 3×9). 'yellow': y frame, K/d inside (7 + 3 + 8).
    Inside stays dark so white/yellow engine text reads."""
    img = canvas(w, h)
    frame, hi, inner, inner_hi = {"blue": ("B", "b", "N", "B"), "yellow": ("y", "Y", "d", "g")}[kind]
    rect(img, [0, 0, w - 1, h - 1], "K")
    rect(img, [1, 1, w - 2, h - 2], frame)
    rect(img, [1, 1, w - 2, 1], hi)
    rect(img, [3, 3, w - 4, h - 4], "K")
    rect(img, [4, 4, w - 5, h - 5], inner)
    rect(img, [4, 4, w - 5, 4], inner_hi)
    return img


def plate(w, fill="N", h=16):
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], fill, "K")
    rect(img, [1, 1, w - 2, 1], {"N": "b", "K": "d", "Y": "W", "r": "R"}[fill])
    rect(img, [1, h - 2, w - 2, h - 2], "K" if fill in ("N", "K", "r") else "y")
    return img


def tag_bonus():
    """Small yellow-edged tag for the BONUS corner (engine writes BONUS in yellow, size 12)."""
    img = canvas(52, 16)
    rect(img, [0, 0, 51, 15], "K")
    rect(img, [1, 1, 50, 14], "y")
    rect(img, [3, 3, 48, 12], "K")
    for x, y in ((1, 1), (50, 1), (1, 14), (50, 14)):
        img.load()[x, y] = (0, 0, 0, 0)
    return img


def bonus_panel():
    """Smaller inset board for answer② (316 / 16 = 4 × 4 / 14 → ✕). 150x64, dark inside."""
    img = canvas(150, 64)
    rect(img, [0, 0, 149, 63], "K")
    rect(img, [1, 1, 148, 62], "y")
    rect(img, [2, 2, 147, 61], "o")
    rect(img, [3, 3, 146, 60], "K")
    rect(img, [4, 4, 145, 59], "N")
    rect(img, [4, 4, 145, 4], "B")
    return img


def stamp(ok=True):
    """Rubber-stamp label (3의 배수 ○ ...). Red frame, dark-red inside for white engine text. 72x22."""
    img = canvas(72, 22)
    rect(img, [0, 0, 71, 21], "R" if ok else "g")
    rect(img, [2, 2, 69, 19], "K")
    rect(img, [3, 3, 68, 18], "r" if ok else "d")
    for x in range(4, 70, 11):  # worn-ink gaps
        img.load()[x, 0] = (0, 0, 0, 0)
        img.load()[x + 5, 21] = (0, 0, 0, 0)
    return img


# ------------------------------------------------------------ marks / icons
def mark_o(r=8, c="R"):
    """Hollow 'correct' circle (○): 2px ring with 1px K outline inside and out."""
    s = 2 * r + 5
    img = canvas(s, s)
    px = img.load()
    cx = cy = s // 2
    for y in range(s):
        for x in range(s):
            dd = ((x - cx) ** 2 + (y - cy) ** 2) ** .5
            if r - 2 < dd <= r + .5:
                px[x, y] = rgba(c)
            elif r - 3 < dd <= r - 2 or r + .5 < dd <= r + 1.5:
                px[x, y] = rgba("K")
    return img


MARK_X = [
    "RR.......RR",
    "RRR.....RRR",
    ".RRR...RRR.",
    "..RRR.RRR..",
    "...RRRRR...",
    "....RRR....",
    "...RRRRR...",
    "..RRR.RRR..",
    ".RRR...RRR.",
    "RRR.....RRR",
    "RR.......RR",
]

MARK_CHECK = [
    "...........GG",
    "..........GGG",
    ".........GGG.",
    "........GGG..",
    "GG.....GGG...",
    "GGG...GGG....",
    ".GGG.GGG.....",
    "..GGGGG......",
    "...GGG.......",
    "....G........",
]

MAGNIFIER = [
    "...KKKK.......",
    "..KccccK......",
    ".KcWccccK.....",
    "KcWccccccK....",
    "KcccccccbK....",
    "KcccccccbK....",
    ".KccccbbK.....",
    "..KbbbbKHH....",
    "...KKKKHHHH...",
    ".......hHHHH..",
    "........hHHHH.",
    ".........hHHH.",
    "..........hh..",
]

ARROW = [
    "........K....",
    "........KK...",
    "KKKKKKKKKyK..",
    "KyyyyyyyyyyK.",
    "KyyyyyyyyyyyK",
    "KyyyyyyyyyyK.",
    "KKKKKKKKKyK..",
    "........KK...",
    "........K....",
]

ARROW_DOWN = [
    "..KKKKK..",
    "..KyyyK..",
    "..KyyyK..",
    "..KyyyK..",
    "..KyyyK..",
    "KKKyyyKKK",
    ".KyyyyyK.",
    "..KyyyK..",
    "...KyK...",
    "....K....",
]

POINTER = [  # wooden teacher's pointer stick, tip at right
    "HH......................",
    "hHHHHH..................",
    ".hhhHHHHHHH.............",
    "....hhhhHHHHHHHH........",
    "........hhhhhHHHHHHYY...",
    ".............hhhhhhWWYW.",
]

CHALK = [
    "WWWWWWW",
    "wwwwwwW",
]

SPARK_SPLIT = [  # little 'snap' burst where a rod splits
    "..Y...Y..",
    "...Y.Y...",
    "Y..WWW..Y",
    "..WWWWW..",
    "YYWWWWWYY",
    "..WWWWW..",
    "Y..WWW..Y",
    "...Y.Y...",
    "..Y...Y..",
]


def underline(w, c="y"):
    """Chalk underline bar (2px + K outline)."""
    img = canvas(w, 2)
    rect(img, [0, 0, w - 1, 1], c)
    return outlined(img)


if __name__ == "__main__":
    out = {
        "bg_chalkboard.png": bg_chalkboard(),
        # digit cells (engine writes digits)
        "card_row1.png": card_row(1), "card_row2.png": card_row(2),
        "card_row3.png": card_row(3), "card_row4.png": card_row(4),
        "card_row3_on.png": card_row(3, True),
        "hl_cell1.png": hl_cells(1), "hl_cell2.png": hl_cells(2),
        "place_100.png": place_card("R"), "place_10.png": place_card("B"), "place_1.png": place_card("e"),
        # chunks
        "cube_y.png": cube("y"), "cube_b.png": cube("B"), "cube_w.png": cube("W"),
        "rod10.png": rod(10, "W"), "rod10_split.png": rod_split(),
        "rod9.png": rod(9, "B"), "rod9_g3.png": rod(9, "B", 3),
        "flat100.png": flat(100, "W", None), "flat100_split.png": flat(100, "B", "y"), "flat99.png": flat(99, "B"),
        "beads9_g3.png": bead_row(9, "B", 3), "beads99_row.png": bead_row(11, "B"),
        "bead_y.png": bead_row(1, "y"),
        "group_box_rod.png": group_box(60, 14, "b"), "group_box_flat.png": group_box(60, 60, "b"),
        # panels / plates
        "box_blue.png": box(124, 34, "blue"), "box_yellow.png": box(124, 34, "yellow"),
        "box_yellow_small.png": box(84, 30, "yellow"),
        "plate_wide.png": plate(180), "plate_mid.png": plate(110), "plate_small.png": plate(64),
        "plate_dark_wide.png": plate(180, "K"), "plate_tall.png": plate(150, "N", 30),
        "plate_light.png": plate(110, "Y"),
        "tag_bonus.png": tag_bonus(), "bonus_panel.png": bonus_panel(),
        "stamp_ok.png": stamp(True), "stamp_grey.png": stamp(False),
        # marks / icons
        "mark_o.png": mark_o(8), "mark_o_big.png": mark_o(13), "mark_x.png": sprite(MARK_X),
        "mark_check.png": sprite(MARK_CHECK), "magnifier.png": from_ascii(MAGNIFIER),
        "arrow.png": from_ascii(ARROW), "arrow_down.png": from_ascii(ARROW_DOWN),
        "pointer.png": sprite(POINTER), "chalk.png": sprite(CHALK), "spark_split.png": from_ascii(SPARK_SPLIT),
        "underline_y.png": underline(60), "underline_w.png": underline(60, "W"),
    }
    for name, img in out.items():
        assert name.startswith("bg_") <= (img.size == (W, H)), name
        save(img, A / name)
    print("board", BOARD, "floor", FLOOR_Y, "| wrote", len(out), "files")
    for name, img in out.items():
        print(f"  {name} {img.size}")
