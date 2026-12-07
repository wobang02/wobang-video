"""Episode art: 컵쌓기에도 이름이 있다? (스포츠 스태킹)  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/sport-stacking/art.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"
CW, CH = 12, 14      # one cup
DX, DY = 12, 11      # pyramid step: cups side by side, upper row nests 3px into the lower one


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


# ------------------------------------------------------------------ cups
def cup(grey=False):
    """Upside-down stacking cup: narrow top, wide mouth with a 1px white rim."""
    body, shade, light, rim = ("g", "d", "w", "w") if grey else ("R", "r", "o", "W")
    img = canvas(CW, CH)
    px = img.load()
    for y in range(CH):
        l = round(3 - 3 * y / (CH - 1))
        r = CW - 1 - l
        for x in range(l, r + 1):
            if y == 0 or y == CH - 1 or x in (l, r):
                c = "K"
            elif y == CH - 2:
                c = rim
            elif y == 1:
                c = shade
            elif x >= r - 2:
                c = shade
            elif x == l + 2:
                c = light
            else:
                c = body
            px[x, y] = rgba(c)
    return img


def pyramid(n_base, grey=False):
    """Pyramid with n_base cups on the bottom row (3 -> 3 cups, 3 rows -> 6, 4 rows -> 10)."""
    c = cup(grey)
    img = canvas(n_base * DX, CH + (n_base - 1) * DY)
    for row in range(n_base):          # bottom row first so upper cups sit on top
        y = img.height - CH - row * DY
        for i in range(n_base - row):
            img.alpha_composite(c, (row * DX // 2 + i * DX, y))
    return img


def nest(n):
    """n cups down-stacked into one column; the outermost (bottom) cup is drawn last."""
    c = cup()
    img = canvas(CW, CH + (n - 1) * 3)
    for i in range(n - 1, -1, -1):
        img.alpha_composite(c, (0, img.height - CH - i * 3))
    return img


# ------------------------------------------------------------------ scenery
def bg_gym():
    img = vgradient(canvas(), "w", "g", 0, 250, bands=6)       # painted wall
    d = ImageDraw.Draw(img)
    for x in range(0, W, 30):                                  # wall panel seams
        d.line([x, 0, x, 205], fill=rgba("g"))
    rect(img, [0, 206, W - 1, 217], "e")                        # teal wainscot stripe
    rect(img, [0, 206, W - 1, 206], "K")
    rect(img, [0, 218, W - 1, 249], "d")
    rect(img, [0, 218, W - 1, 218], "K")
    # bunting across the top (plain triangles, alternating brand colours)
    d.line([0, 52, W, 52], fill=rgba("K"))
    for i, x in enumerate(range(4, W, 18)):
        col = "RyBG"[i % 4]
        d.polygon([(x, 53), (x + 12, 53), (x + 6, 63)], fill=rgba(col), outline=rgba("K"))
    # wooden floor, banded, with plank seams and a court line
    vgradient(img, "H", "h", 250, H, bands=4)
    rect(img, [0, 250, W - 1, 250], "K")
    for i, y in enumerate(range(262, H, 12)):                  # long planks, staggered butt joints
        d.line([0, y, W, y], fill=rgba("h" if y < 330 else "K"))
        for x in range((i * 37) % 97, W, 97):
            d.line([x, y - 11, x, y - 1], fill=rgba("h" if y < 330 else "K"))
    rect(img, [0, 290, W - 1, 291], "Y")
    return img


def table(w=232):
    img = canvas(w, 40)
    rect(img, [0, 0, w - 1, 7], "H", "K")                      # top
    rect(img, [1, 1, w - 2, 1], "o")
    rect(img, [1, 6, w - 2, 6], "h")
    rect(img, [3, 8, w - 4, 11], "h", "K")                     # apron
    for x in (10, w - 16):
        rect(img, [x, 11, x + 5, 39], "H", "K")
        rect(img, [x + 4, 12, x + 4, 38], "h")
    return img


# ------------------------------------------------------------------ props
def timer():
    img = canvas(96, 40)
    rect(img, [30, 0, 41, 4], "g", "K")                        # start buttons
    rect(img, [54, 0, 65, 4], "R", "K")
    rect(img, [0, 4, 95, 39], "g", "K")
    rect(img, [1, 5, 94, 5], "w")
    rect(img, [1, 38, 94, 38], "d")
    rect(img, [5, 9, 90, 34], "K", "d")                        # display; engine draws the digits
    rect(img, [7, 11, 88, 11], "N")
    return img


def medal():
    img = canvas(24, 38)
    d = ImageDraw.Draw(img)
    d.polygon([(3, 0), (10, 0), (14, 18), (8, 18)], fill=rgba("R"), outline=rgba("K"))
    d.polygon([(13, 0), (20, 0), (15, 18), (9, 18)], fill=rgba("B"), outline=rgba("K"))
    rect(img, [8, 16, 15, 19], "o", "K")
    disc(img, 12, 27, 9, "y", outline="K")
    disc(img, 12, 27, 6, "Y")
    disc(img, 12, 27, 4, "y")
    img.alpha_composite(from_ascii(["..W..", ".WWW.", "..W.."]), (8, 22))   # glint
    return img


def globe():
    img = canvas(34, 34)
    disc(img, 17, 17, 15, "B", outline="K")
    for x, y, r in ((11, 11, 5), (22, 21, 6), (24, 9, 3), (9, 23, 3)):
        disc(img, x, y, r, "G")
    px = img.load()
    for y in range(34):                                         # banded shade on the right
        for x in range(23, 34):
            if px[x, y][3] and px[x, y][:3] != rgba("K")[:3]:
                px[x, y] = rgba("N" if px[x, y][:3] == rgba("B")[:3] else "e")
    for y in range(4, 31):                                      # meridian / equator, pixel lines
        if px[17, y][:3] != rgba("K")[:3]:
            px[17, y] = rgba("c")
    for x in range(3, 31):
        if px[x, 17][:3] != rgba("K")[:3]:
            px[x, 17] = rgba("c")
    return img


def doc(header=None):
    img = canvas(30, 38)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 0), (22, 0), (29, 7), (29, 37), (0, 37)], fill=rgba("W"), outline=rgba("K"))
    d.polygon([(22, 0), (22, 7), (29, 7)], fill=rgba("w"), outline=rgba("K"))
    rect(img, [1, 34, 28, 36], "w")
    y0 = 5
    if header:
        rect(img, [4, 4, 18, 8], header, "K")
        y0 = 13
    for i, y in enumerate(range(y0, 31, 4)):
        if header:                                              # checklist rows
            rect(img, [4, y, 6, y + 2], "G", "K")
            d.line([9, y + 1, 24, y + 1], fill=rgba("g"))
        else:
            d.line([4, y, 24 if i % 3 != 2 else 16, y], fill=rgba("g"))
    return img


def trophy():
    return from_ascii([
        "....KKKKKKKKKKKKK.....",
        "KKKKYYYYyyyyyyyooKKKK.",
        "KyyKYYyyyyyyyyyooKyyK.",
        "Ky.KYYyyyyyyyyyooK.yK.",
        "Ky.KYYyyyyyyyyyooK.yK.",
        ".KyKKYyyyyyyyyyoKKyK..",
        "..KyKYyyyyyyyyyoKyK...",
        "...KKKYyyyyyyyoKKK....",
        ".....KKYyyyyyoKK......",
        ".......KKyyyKK........",
        "........KyyoK.........",
        "........KyyoK.........",
        ".......KKyyoKK........",
        ".....KKYyyyyyoKK......",
        ".....KHHHHHHHHHK......",
        ".....KHhhhhhhhHK......",
        ".....KKKKKKKKKKK......",
    ])


def balance():
    img = canvas(60, 42)
    d = ImageDraw.Draw(img)
    rect(img, [27, 6, 32, 37], "g", "K")                        # post
    rect(img, [28, 7, 28, 36], "w")
    rect(img, [18, 36, 41, 41], "d", "K")                       # base
    rect(img, [2, 5, 57, 8], "y", "K")                          # beam (level)
    disc(img, 30, 5, 3, "y", outline="K")
    for cx in (8, 51):
        d.line([cx - 5, 9, cx - 5, 22], fill=rgba("K"))
        d.line([cx + 5, 9, cx + 5, 22], fill=rgba("K"))
        d.polygon([(cx - 8, 22), (cx + 8, 22), (cx + 5, 27), (cx - 5, 27)], fill=rgba("y"), outline=rgba("K"))
        rect(img, [cx - 6, 23, cx + 6, 23], "Y")
    return img


def arrow_up():
    return from_ascii([
        ".....KK.....",
        "....KGGK....",
        "...KGGGGK...",
        "..KGGGGGGK..",
        ".KGGGGGGGeK.",
        "KKKKGGGeKKKK",
        "...KGGGeK...",
        "...KGGGeK...",
        "...KGGGeK...",
        "...KGGGeK...",
        "...KKKKKK...",
    ])


def equal():
    return from_ascii([
        "KKKKKKKKKKKKKK",
        "KWWWWWWWWWWWwK",
        "KKKKKKKKKKKKKK",
        "..............",
        "..............",
        "KKKKKKKKKKKKKK",
        "KWWWWWWWWWWWwK",
        "KKKKKKKKKKKKKK",
    ])


def check():
    return from_ascii([
        "............KK",
        "...........KGK",
        "..........KGeK",
        ".KK......KGeK.",
        "KGGK....KGeK..",
        "KeGGK..KGeK...",
        ".KeGGKKGeK....",
        "..KeGGGeK.....",
        "...KeGeK......",
        "....KKK.......",
    ])


def plate(w, fill="N"):
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K" if fill == "N" else "w")
    return img


if __name__ == "__main__":
    out = {
        "bg_gym.png": bg_gym(), "table.png": table(),
        "cup.png": cup(), "cup_grey.png": cup(grey=True), "nest3.png": nest(3),
        "stack3.png": pyramid(2), "stack6.png": pyramid(3), "stack10.png": pyramid(4),
        "stack3_grey.png": pyramid(2, grey=True), "stack6_grey.png": pyramid(3, grey=True),
        "timer.png": timer(), "medal.png": medal(), "globe.png": globe(),
        "doc.png": doc(), "doc_rules.png": doc(header="R"), "trophy.png": trophy(),
        "balance.png": balance(), "arrow_up.png": arrow_up(), "equal.png": equal(), "check.png": check(),
        "plate_wide.png": plate(160), "plate_mid.png": plate(110), "plate_small.png": plate(60),
        "plate_light.png": plate(110, "Y"),
    }
    # self-check: cup counts per pyramid row structure (2 rows=3, 3 rows=6, 4 rows=10)
    assert [n * (n + 1) // 2 for n in (2, 3, 4)] == [3, 6, 10]
    for name, img in out.items():
        save(img, A / name)
        print(f"{name} {img.width}x{img.height}")
