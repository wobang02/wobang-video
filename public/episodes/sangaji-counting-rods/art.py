"""Episode art: 조선 시대에도 계산기가 있었다고? (산가지)  ->  assets/*.png (1x, brand palette only).
Run: python public/episodes/sangaji-counting-rods/art.py

Rod rules (storyboard 공통 그리기 규칙):
- ONE rod sprite: vertical 3x16 (body Y, border H, H bamboo nodes), horizontal = the same rotated 90deg (16x3).
  Rods in a numeral sit 2px apart. rod_*_hl = flashing 'y' version, rod_*_flash = W landing flash.
- Numerals (num_*.png) are built only from that rod:  vertical form v1..v5 = 1..5 rods side by side (5 = |||||, F2),
  horizontal form h1..h4 = 1..4 rods stacked, six = '⊤' (horizontal 5-rod on top + 1 vertical rod below).
  six_top_hl.png overlays num_six.png at the same x,y to flash only the '5' rod.
  Counting flash on num_v5: overlay rod_v_hl.png at (num_v5.x + i*5, num_v5.y), i = 0..4.
- Boards: cells are 24x24 inner, pitch 25. board_N cell k centre = (BX + k*25, BY) relative to the sprite
  left/top: BX=14, BY=14 (k=0 is the leftmost cell). 0 = the cell is left EMPTY, never a symbol.
- arr_*.png are the answer-table numbers already placed in a board (same size as board_3 / board_4).
No text is baked in: 천·백·십·일, 3/12/21/111, 산가지, 셈판, 5, 0 are engine text.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, save, rgba, from_ascii  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

A = HERE / "assets"
CELL, PITCH, GAP = 24, 25, 2


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


# ------------------------------------------------------------ rod
def rod_v(body="Y", edge="H", node="s"):
    """3x16 bamboo rod: 1px interior with two faint bamboo nodes (s) so the rod still reads as one solid stick."""
    img = canvas(3, 16)
    rect(img, [0, 0, 2, 15], body, edge)
    for y in (5, 10):
        img.putpixel((1, y), rgba(node))
    return img


def rod_h(**kw):
    return rod_v(**kw).transpose(Image.ROTATE_90)


def flash(img):
    """Same silhouette, all W (2-frame landing flash)."""
    out = img.copy()
    px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            if px[x, y][3]:
                px[x, y] = rgba("W")
    return out


# ------------------------------------------------------------ numerals
def numeral(kind, n=0):
    """kind 'v' (일·백 자리) | 'h' (십·천 자리) with n=1..5 rods, or 'six' (⊤)."""
    if kind == "v":
        img = canvas(3 * n + GAP * (n - 1), 16)
        for i in range(n):
            img.alpha_composite(rod_v(), (i * (3 + GAP), 0))
    elif kind == "h":
        img = canvas(16, 3 * n + GAP * (n - 1))
        for i in range(n):
            img.alpha_composite(rod_h(), (0, i * (3 + GAP)))
    else:  # six: 5-rod (other direction) on top, one unit rod hanging from its middle
        img = canvas(16, 3 + 1 + 16)
        img.alpha_composite(rod_h(), (0, 0))
        img.alpha_composite(rod_v(), (6, 4))
    return img


def six_top_hl():
    img = canvas(16, 20)
    img.alpha_composite(rod_h(body="y", edge="K", node="o"), (0, 0))
    return img


# ------------------------------------------------------------ board
def board(n):
    """Wooden counting board, n cells of 24x24 (h), H frame/dividers, K outline. size (n*25+3) x 28."""
    w, h = n * PITCH + 3, CELL + 4
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], "H", "K")
    rect(img, [1, 1, w - 2, 1], "s")  # top light edge
    rect(img, [1, h - 2, w - 2, h - 2], "h")
    for k in range(n):
        x0 = 2 + k * PITCH
        rect(img, [x0, 2, x0 + CELL - 1, 2 + CELL - 1], "h")
        rect(img, [x0, 2, x0 + CELL - 1, 2], "K")  # inner shadow on top edge of each cell
    return img


def cell_center(k):
    return 2 + k * PITCH + CELL // 2, 2 + CELL // 2


def put_in_cell(img, k, spr):
    cx, cy = cell_center(k)
    img.alpha_composite(spr, (cx - spr.width // 2, cy - spr.height // 2))


DIGIT_SPR = {"v": lambda d: numeral("v", d), "h": lambda d: numeral("h", d)}


def arrangement(digits):
    """digits most-significant first; position from the right decides the form (일=v, 십=h, 백=v, 천=h)."""
    n = len(digits)
    img = board(n)
    for k, d in enumerate(digits):
        form = "v" if (n - 1 - k) % 2 == 0 else "h"
        if d == 0:
            continue  # 0 = empty cell
        if d == 6:
            assert form == "v", "six is only drawn in vertical form here (storyboard)"
            spr = numeral("six")
        else:
            assert 1 <= d <= 5, d  # 1-5 = rod count (F2); 7-9 are not drawn in this episode
            spr = numeral(form, d)
        put_in_cell(img, k, spr)
    return img


def cell_frame(key, dashed=False):
    """26x26 frame that sits exactly on one cell's 24x24 inside (place at the cell centre)."""
    img = canvas(CELL + 2, CELL + 2)
    px = img.load()
    for i in range(CELL + 2):
        for x, y in ((i, 0), (i, CELL + 1), (0, i), (CELL + 1, i)):
            if not dashed or (i // 2) % 2 == 0:
                px[x, y] = rgba(key)
    return img


def ghost_h():
    """'원래 여기는 가로' icon: w dashed outline of a horizontal rod (16x3), solid pixels only."""
    img = canvas(16, 3)
    px = img.load()
    for x in range(16):
        if x % 3 != 2:
            px[x, 0] = px[x, 2] = rgba("w")
    px[0, 1] = px[15, 1] = rgba("w")
    return img


# ------------------------------------------------------------ backgrounds (270x480)
def bg_room():
    """Hanok room: N wall in 2 bands (N / d), paper lattice window, maru floor (h, H planks) from y=236."""
    img = canvas(fill="N")
    rect(img, [0, 150, W - 1, 235], "d")
    rect(img, [0, 150, W - 1, 150], "K")
    # changhoji window: W hanji with H lattice
    x0, y0, x1, y1 = 79, 64, 190, 140
    rect(img, [x0 - 3, y0 - 3, x1 + 3, y1 + 3], "H", "K")
    rect(img, [x0, y0, x1, y1], "W", "K")
    for x in range(x0 + 14, x1, 14):
        rect(img, [x, y0, x, y1], "H")
    for y in range(y0 + 13, y1, 13):
        rect(img, [x0, y, x1, y], "H")
    rect(img, [x0 + 1, y1 - 1, x1 - 1, y1 - 1], "w")
    # floor
    rect(img, [0, 236, W - 1, H - 1], "h")
    rect(img, [0, 236, W - 1, 236], "K")
    rect(img, [0, 237, W - 1, 237], "H")
    for i, y in enumerate(range(250, H, 16)):
        rect(img, [0, y, W - 1, y], "K")
        for x in range(30 + (i % 2) * 45, W, 90):
            rect(img, [x, y - 15, x, y - 1], "K")
        rect(img, [0, y + 1, W - 1, y + 1], "H")
    return img


def bg_dark():
    """Explain backdrop: K with a 2-band N/d desk strip at the bottom (below the subtitle box)."""
    img = canvas(fill="K")
    rect(img, [0, 380, W - 1, 429], "d")
    rect(img, [0, 430, W - 1, H - 1], "N")
    return img


# ------------------------------------------------------------ props
def bundle():
    """15x16: 7 vertical rods packed edge to edge, tied with an R string."""
    img = canvas(15, 16)
    for i in range(7):
        img.alpha_composite(rod_v(), (i * 2, 0))
    rect(img, [0, 7, 14, 8], "R")
    rect(img, [0, 8, 14, 8], "r")
    return img


def fan(count):
    """35x20 rods spread like a fan around a pivot at the bottom centre; count = rods shown (1..7)."""
    import math
    img = canvas(35, 20)
    px = img.load()
    cx, cy, L = 17, 18, 16
    angles = [-54, -36, -18, 0, 18, 36, 54]
    order = [3, 2, 4, 1, 5, 0, 6]  # centre first, then outward
    for idx in sorted(order[:count]):
        a = math.radians(angles[idx])
        ux, uy = math.sin(a), -math.cos(a)
        for y in range(20):
            for x in range(35):
                dx, dy = x + 0.5 - cx, y + 0.5 - cy
                t, s = dx * ux + dy * uy, abs(dx * -uy + dy * ux)
                if -0.5 <= t <= L and s <= 1.5:
                    edge = s > 0.6 or t > L - 1 or t < 0.5
                    px[x, y] = rgba("H" if edge else "Y")
    return img


def calculator():
    """22x28 grey calculator icon (no text)."""
    img = canvas(22, 28)
    rect(img, [0, 0, 21, 27], "g", "K")
    rect(img, [1, 1, 20, 1], "w")
    rect(img, [3, 3, 18, 9], "d", "K")
    rect(img, [4, 4, 17, 4], "e")
    for r in range(4):
        for c in range(4):
            x, y = 3 + c * 4, 12 + r * 4
            rect(img, [x, y, x + 2, y + 2], "y" if (r, c) == (3, 3) else "w", None)
            rect(img, [x, y + 2, x + 2, y + 2], "g")
    return img


def red_x():
    img = canvas(17, 17)
    px = img.load()
    for y in range(17):
        for x in range(17):
            if abs(x - y) <= 1 or abs(x + y - 16) <= 1:
                px[x, y] = rgba("R" if y < 9 else "r")
    from_outline(img)
    return img


def from_outline(img):
    px = img.load()
    edge = [(x, y) for y in range(img.height) for x in range(img.width) if px[x, y][3] == 0 and any(
        0 <= x + dx < img.width and 0 <= y + dy < img.height and px[x + dx, y + dy][3]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for x, y in edge:
        px[x, y] = rgba("K")
    return img


def question(key):
    rows = [r.replace("W", "x") for r in [
        "..KKKKK..",
        ".KWWWWWK.",
        "KWWKKKWWK",
        "KKK..KWWK",
        "....KWWK.",
        "...KWWK..",
        "...KWWK..",
        "....KK...",
        "...KWWK..",
        "...KKKK..",
    ]]
    return from_ascii(rows, {"x": key})


def check():
    return from_ascii([
        "........KK",
        ".......KGK",
        "KK....KGK.",
        "KGK..KGK..",
        ".KGKKGK...",
        "..KGGK....",
        "...KK.....",
    ])


def arrow_left():
    """12x7 arrow pointing left (from the engine '5' label to the top rod of the six)."""
    return from_ascii([
        "..KK........",
        ".KyK........",
        "KyyKKKKKKKKK",
        "KyyyyyyyyyyK",
        "KyyKKKKKKKKK",
        ".KyK........",
        "..KK........",
    ])


def bubble(cuts, hl=False):
    """60x46 speech bubble, tail up. Top half: three rods with c dashed cell borders at `cuts`
    (gap index 0 = between rod1/rod2, 1 = between rod2/rod3). Bottom strip y 26..41 is for engine text."""
    img = canvas(60, 46)
    rim = "y" if hl else "K"
    rect(img, [0, 4, 59, 45], "W", rim)
    if hl:
        rect(img, [1, 5, 58, 44], None, "y")
    for x, y in ((0, 4), (59, 4), (0, 45), (59, 45)):
        img.putpixel((x, y), (0, 0, 0, 0))
    tail = from_ascii(["..K..", ".KWK.", "KWWWK"], {"K": rim})
    img.alpha_composite(tail, (27, 1))
    rect(img, [26, 4, 32, 5], "W")
    rect(img, [1, 44, 58, 44], "w")
    # rods: 5px gaps so a divider sits centred with 2px air on each side
    xs = [21, 29, 37]
    for x in xs:
        img.alpha_composite(rod_v(), (x - 1, 8))
    px = img.load()
    for g in cuts:
        gx = xs[g] + 4
        for y in range(7, 25):
            if y % 3 != 2:
                px[gx, y] = rgba("c")
    return img


if __name__ == "__main__":
    out = {
        "bg_room.png": bg_room(), "bg_dark.png": bg_dark(),
        "rod_v.png": rod_v(), "rod_h.png": rod_h(),
        "rod_v_hl.png": rod_v(body="y", edge="K", node="o"), "rod_h_hl.png": rod_h(body="y", edge="K", node="o"),
        "rod_v_flash.png": flash(rod_v()), "rod_h_flash.png": flash(rod_h()),
        "bundle.png": bundle(), "bundle_flash.png": flash(bundle()),
        **{f"fan_{i}.png": fan(i) for i in range(1, 8)},
        **{f"num_v{n}.png": numeral("v", n) for n in range(1, 6)},
        **{f"num_h{n}.png": numeral("h", n) for n in range(1, 5)},
        "num_six.png": numeral("six"), "six_top_hl.png": six_top_hl(),
        "board_3.png": board(3), "board_4.png": board(4),
        "arr_3.png": arrangement([0, 0, 3]), "arr_12.png": arrangement([0, 1, 2]),
        "arr_21.png": arrangement([0, 2, 1]), "arr_111.png": arrangement([1, 1, 1]),
        "arr_302.png": arrangement([3, 0, 2]), "arr_2026.png": arrangement([2, 0, 2, 6]),
        "cell_hl.png": cell_frame("y"), "cell_empty.png": cell_frame("c", dashed=True),
        "ghost_h.png": ghost_h(),
        "calculator.png": calculator(), "red_x.png": red_x(),
        "q_yellow.png": question("y"), "q_red.png": question("R"),
        "check.png": check(), "arrow_left.png": arrow_left(),
        "bubble_3.png": bubble([]), "bubble_12.png": bubble([0]), "bubble_21.png": bubble([1]),
        "bubble_111.png": bubble([0, 1]), "bubble_111_hl.png": bubble([0, 1], hl=True),
    }
    # answer-table self-check: count rods per cell from pixels (Y body columns/rows)
    def rods_in_cell(img, k):
        cx, cy = cell_center(k)
        sub = img.crop((cx - 12, cy - 12, cx + 12, cy + 12)).load()
        Yc = rgba("Y")
        cols = {x for x in range(24) for y in range(24) if sub[x, y] == Yc and sub[x, (y + 1) % 24] == Yc}
        rows = {y for x in range(24) for y in range(24) if sub[x, y] == Yc and sub[(x + 1) % 24, y] == Yc}
        return len(cols), len(rows)  # (vertical rods, horizontal rods)
    expect = {"arr_3.png": [(0, 0), (0, 0), (3, 0)], "arr_12.png": [(0, 0), (0, 1), (2, 0)],
              "arr_21.png": [(0, 0), (0, 2), (1, 0)], "arr_111.png": [(1, 0), (0, 1), (1, 0)],
              "arr_302.png": [(3, 0), (0, 0), (2, 0)], "arr_2026.png": [(0, 2), (0, 0), (0, 2), (1, 1)]}
    v5 = out["num_v5.png"]  # 5 = five separate vertical rods, fits a 24px cell
    assert v5.size == (23, 16) and sum(v5.getpixel((x, 8)) == rgba("Y") for x in range(23)) == 5, v5.size
    for name, cells in expect.items():
        got = [rods_in_cell(out[name], k) for k in range(len(cells))]
        assert got == cells, (name, got)
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert not bad, (name, bad)  # PAL keys only
        assert {c[3] for _, c in img.getcolors(1 << 16)} <= {0, 255}, name  # no AA / translucency
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
