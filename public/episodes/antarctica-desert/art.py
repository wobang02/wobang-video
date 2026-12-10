"""Episode art: 남극은 눈으로 덮여 있는데 왜 사막일까?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/antarctica-desert/art.py

Storyboard rules baked into the set:
- No bowl / cup / sponge air. Vapour is only sparse dots on sky panels (sky_cold few, sky_warm many - place vapor.png).
- No numbers / words baked in. 사막, 250mm, 50mm 미만, 거의 다 얼음, 가장 큰 사막 ... are engine text (plate_*.png).
- antarctica.png has no place names; inland.png marks ONLY the inner plateau (put the 50mm label there, never continent-wide).
- No penguins, fish, sea, dry valleys, wind-blown snow, snow close-up sections. Melting marks: none anywhere.

Coordinates (sprite px; multiply offsets by the engine scale):
- bg_ice (270x480): sky to y=178, far plateau ridge top ~y158..170, horizon line y=178.
  Snow surface where Nuri stands: y=258 (Nuri 16x24 top-left y=234). Below it a cut face of thick layered
  blue ice y=260..296 ("발밑의 두꺼운 얼음" in twist②). Low flat drifts only, no flakes.
- sign (56x48): blank board x4..51, y4..17 (text centre (28,11)); stake tip at (28,47). Drop it so the tip lands
  on the snow, e.g. top-left (107, 146) -> tip y=193 sticks in the far ice field.
- desert (120x84): framed mini desert, cactus at x86..97; sky area y3..44 for cloud.png (36x18) + raindrop.png (5x7).
- gauge (28x164): glass tube. Inner floor y=155, inner x 3..24. Scale 1px = 250/120 mm:
    250mm line at y=35 -> put line_250 (44x3) top-left at gauge (-8, 34).
    water_desert (22x8): top-left at gauge (3, 148)  (almost empty, basics).
    water_inland (22x20): top-left at gauge (3, 136) -> ~42mm, i.e. "50mm 미만", far below the 250 line.
  Major ticks every 24px (=50mm) from the floor: y=131,107,83,59,35. For "눈금이 올라가며" reveal the gauge
  bottom-up (clip) or slide line_250 from y=155 up to y=34.
- antarctica (150x128) / antarctica_empty (same size, grey, unfilled): crossfade empty -> antarctica (twist①,
  answer①). inland (150x128) overlays at the same x, y; blink it in explain③. crown (30x20) top-left at
  antarctica (60, -14).
- ice_thick (100x64): left half of explain①; x_grey (24x24) over its centre. frame_yellow (120x150) wraps the right
  half (snowflake.png 7x7 falling from cloud.png). panel (120x150) is the dark backing for either half.
- sky_cold (110x130) dark banded sky, put 2-3 vapor.png (5x5) inside; sky_warm (72x72) bright, put ~10 vapor.png.
- layer_snow / layer_ice (120x8): stack from bedrock (130x10) upward, 7px step (1px overlap = shared outline).
  Crossfade lower layer_snow -> layer_ice. arrow_up (11x12) left of the pile for "오랫동안".
- check (11x8), checklist (210x60, rows at y≈10 and 34), plate_wide (170x16), plate_small (90x16).
  '?' : use public/brand/icon_question.png.
"""
import math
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


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour), drawn on transparent pixels."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


def ell(x, y, cx, cy, rx, ry):
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1


def strip(top, bottom, w, h, bands):
    return vgradient(canvas(w, h), top, bottom, 0, h, bands=bands)


# ------------------------------------------------------------ background (270x480)
def bg_ice():
    img = canvas()
    img.alpha_composite(strip("b", "c", W, 178, 6))
    px = img.load()
    for x in range(W):  # far flat ice plateau: long low table, lit top, cyan face
        top = 160 + round(3 * math.sin(x / 41) + 1.5 * math.sin(x / 13 + 2))
        for y in range(top, 178):
            px[x, y] = rgba("W" if y < top + 3 else "c")
        px[x, top] = rgba("w")
    img.alpha_composite(strip("W", "w", W, 82, 4), (0, 178))  # ice field y178..259
    rect(img, [0, 176, W, 177], "w")
    rnd = random.Random(11)
    for _ in range(18):  # low flat drifts
        x, y = rnd.randrange(-10, W), rnd.randrange(188, 250)
        L = rnd.randrange(8, 24)
        rect(img, [x, y, x + L, y], "w")
        rect(img, [x + 2, y - 1, x + L - 2, y - 1], "W")
    rect(img, [0, 258, W, 259], "W")  # surface lip
    # cut face of thick ice under the snow: banded layers getting bluer with depth
    for y0, y1, c in ((260, 265, "W"), (266, 273, "c"), (274, 283, "b"), (284, 296, "B"), (297, 340, "N"), (341, H - 1, "K")):
        rect(img, [0, y0, W, y1], c)
    for y in (265, 273, 283, 296):  # thin layer lines
        for x in range(W):
            px[x, y] = rgba("w" if y < 280 else "N" if y < 290 else "K")
    for x in range(0, W, 2):
        px[x, 260] = rgba("w")
    for x, y in ((30, 278), (96, 288), (150, 276), (210, 290), (244, 279), (66, 268), (188, 269)):
        rect(img, [x, y, x + 5, y], "c" if y > 274 else "W")  # glints in the ice
    return img


# ------------------------------------------------------------ hook / basics
def sign():
    """56x48 wooden sign on a stake, blank board for engine text."""
    img = canvas(56, 48)
    rect(img, [26, 20, 30, 44], "H")
    rect(img, [29, 20, 30, 44], "h")
    rect(img, [27, 45, 29, 46], "H")
    img.load()[28, 47] = rgba("H")
    rect(img, [1, 1, 54, 20], "H")
    rect(img, [2, 2, 53, 2], "Y")  # lit top edge
    rect(img, [2, 18, 53, 19], "h")
    rect(img, [3, 4, 52, 17], "h")  # dark board face: engine text is W/y with K rim
    for x, y in ((8, 5), (44, 16), (4, 16), (48, 5)):
        rect(img, [x, y, x + 3, y], "H")  # faint grain kept to the edges, clear of text
    outline(img)
    return img


def desert():
    """120x84 framed mini scene: banded sky, sand dunes, one cactus."""
    img = canvas(120, 84)
    img.alpha_composite(strip("b", "c", 120, 84, 4))
    px = img.load()
    for x in range(120):
        far = 50 + round(5 * math.sin(x / 14 + 1))
        near = 62 + round(6 * math.sin(x / 19 + 3))
        for y in range(far, 84):
            px[x, y] = rgba("Y" if y < near else "o" if y < near + 3 else "Y")
        px[x, far] = rgba("o")
        for y in range(near + 8, 84):
            px[x, y] = rgba("o" if y > 76 else "Y")
    cac = from_ascii([
        "....KKK.....",
        "...KGGeK....",
        "...KGGeK....",
        "KK.KGGeK....",
        "GeKKGGeK.KK.",
        "GeKKGGeK.KeK",
        "GeGGGGeK.KeK",
        "KeeeGGeKKGeK",
        ".KKKGGeGGGeK",
        "...KGGeeeeK.",
        "...KGGeKKK..",
        "...KGGeK....",
        "...KGGeK....",
        "...KGGeK....",
        "...KGGeK....",
        "...KGGeK....",
    ])
    img.alpha_composite(cac, (86, 48))
    rect(img, [0, 0, 119, 83], None, "K")
    rect(img, [1, 1, 118, 82], None, "W")
    rect(img, [2, 2, 117, 81], None, "K")
    return img


def cloud():
    img = canvas(36, 18)
    px = img.load()
    for y in range(18):
        for x in range(36):
            if ell(x, y, 11, 11, 9, 5.5) or ell(x, y, 20, 8, 9, 7) or ell(x, y, 27, 11, 7, 5):
                px[x, y] = rgba("w" if y >= 13 else "W")
    outline(img)
    return img


def raindrop():
    return from_ascii([
        "..K..",
        ".KcK.",
        ".KcK.",
        "KcbcK",
        "KbbbK",
        ".KKK.",
        ".....",
    ])


def snowflake():
    return from_ascii([
        "..KKK..",
        ".KKWKK.",
        "KKWWWKK",
        "KWWwWWK",
        "KKWWWKK",
        ".KKWKK.",
        "..KKK..",
    ])


# ------------------------------------------------------------ gauge (rain height)
def gauge():
    """28x164 clear measuring tube, empty. Inner floor y=155, major ticks every 24px."""
    img = canvas(28, 164)
    rect(img, [0, 0, 27, 3], "w", "K")  # rim lip
    rect(img, [2, 4, 25, 155], None, "K")
    px = img.load()
    for y in range(4, 156):
        for x in range(3, 25):
            px[x, y] = rgba("c", 50)
        px[4, y] = rgba("W", 150)  # glass shine
        px[5, y] = rgba("W", 70)
    for k, y in enumerate(range(155, 30, -12)):
        L = 6 if k % 2 == 0 else 3
        if k:
            rect(img, [25 - L, y, 24, y], "g" if k % 2 == 0 else "w")
    rect(img, [0, 156, 27, 163], "g", "K")  # base
    rect(img, [1, 157, 26, 157], "w")
    return img


def water(h):
    img = canvas(22, h, fill="c")
    rect(img, [0, 0, 21, 0], "W")
    rect(img, [0, h // 2 + 1, 21, h - 1], "b") if h > 6 else None
    return img


def line_250():
    img = canvas(44, 3, fill="y")
    rect(img, [0, 0, 43, 2], None, "K")
    rect(img, [1, 1, 42, 1], "y")
    return img


# ------------------------------------------------------------ continent
def _land(x, y):
    a = math.atan2(y - 66, x - 78)
    r = 1 + 0.06 * math.sin(3 * a + 1) + 0.04 * math.sin(7 * a)  # lumpy coast
    body = ((x - 78) / (64 * r)) ** 2 + ((y - 66) / (54 * r)) ** 2 <= 1
    t = (x - 12) / 34  # peninsula: tapering arm from (46, 40) toward upper-left (12, 6)
    pen = 0 <= t <= 1 and abs((y - 6) - t * 34) <= 2 + 6 * t
    bay1 = ell(x, y, 56, 22, 11, 9)  # bay right of the peninsula
    bay2 = ell(x, y, 36, 102, 15, 10)  # bay at bottom-left
    return (body or pen) and not bay1 and not bay2


def antarctica(empty=False):
    """150x128 simple blocky continent silhouette, no names. empty=True: grey unfilled version."""
    img = canvas(150, 128)
    px = img.load()
    for y in range(128):
        for x in range(150):
            if _land(x, y):
                if empty:
                    px[x, y] = rgba("g")
                else:  # banded light: lit upper-left, shaded lower-right
                    shade = not _land(x + 6, y + 6)  # rim facing lower-right
                    px[x, y] = rgba("w" if shade else "W")
    outline(img)
    if not empty:
        rnd = random.Random(4)
        edge = [(x, y) for y in range(128) for x in range(150)
                if px[x, y][:3] == rgba("K")[:3] and px[x, y][3]]
        for x, y in rnd.sample(edge, 14):  # a few rocky points on the coast
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= x + dx < 150 and 0 <= y + dy < 128 and px[x + dx, y + dy][3] == 255 \
                        and px[x + dx, y + dy][:3] != rgba("K")[:3]:
                    px[x + dx, y + dy] = rgba("g")
                    break
    return img


def inland():
    """150x128 translucent yellow highlight over the inner high plateau only."""
    img = canvas(150, 128)
    px = img.load()
    for y in range(128):
        for x in range(150):
            if ell(x, y, 94, 66, 34, 28):
                edge = not ell(x, y, 94, 66, 33, 27)
                if edge:
                    px[x, y] = rgba("y") if (x + y) % 3 else (0, 0, 0, 0)  # dashed border
                else:
                    px[x, y] = rgba("y", 90)
    return img


def crown():
    return from_ascii([
        "..............................",
        "..KK..........KK..........KK..",
        ".KYYK........KYYK........KYYK.",
        ".KYyK........KYyK........KYyK.",
        "..KyK...KK...KyyK...KK...KyK..",
        "..KyyK.KYYK..KyyK..KYYK.KyyK..",
        "..KyyK.KyyK.KyyyyK.KyyK.KyyK..",
        "..KyyyKyyyyKyyyyyyKyyyyKyyyK..",
        "..KyyyyyyyyyyyyyyyyyyyyyyyyK..",
        "..KyyyyyyyyyyyyyyyyyyyyyyyyK..",
        "..KyyyyyyyyyyyyyyyyyyyyyyyyK..",
        "..KYYYYYYYYYYYYYYYYYYYYYYYYK..",
        "..KyyyKKyyyyyKKKyyyyyKKyyyyK..",
        "..KyyKRRKyyyKbbbKyyyKRRKyyyK..",
        "..KyyKRRKyyyKbbbKyyyKRRKyyyK..",
        "..KyyyKKyyyyyKKKyyyyyKKyyyyK..",
        "..KooooooooooooooooooooooooK..",
        "..KooooooooooooooooooooooooK..",
        "..KKKKKKKKKKKKKKKKKKKKKKKKKK..",
        "..............................",
    ])


# ------------------------------------------------------------ explain panels
def ice_thick():
    """100x64 block of piled ice: rough snowy top, bands getting bluer downward."""
    img = canvas(100, 64)
    px = img.load()
    for x in range(100):
        top = 4 + round(2 * math.sin(x / 7) + math.sin(x / 3))
        for y in range(top, 64):
            d = y - top
            px[x, y] = rgba("W" if d < 8 else "c" if d < 22 else "b" if d < 40 else "B")
    for y in (20, 34, 48):
        for x in range(1, 99):
            if px[x, y][3]:
                px[x, y] = rgba("w" if y < 30 else "N")
    outline(img)
    return img


def x_grey():
    img = canvas(24, 24)
    px = img.load()
    for y in range(2, 22):
        for x in range(2, 22):
            if abs(x - y) <= 1 or abs(x + y - 23) <= 1:
                px[x, y] = rgba("g")
    outline(img)
    return img


def panel(w, h):
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], "N", "K")
    rect(img, [1, 1, w - 2, 1], "b")
    rect(img, [1, h - 2, w - 2, h - 2], "K")
    return img


def frame_yellow(w, h):
    img = canvas(w, h)
    rect(img, [0, 0, w - 1, h - 1], None, "K")
    rect(img, [1, 1, w - 2, h - 2], None, "y")
    rect(img, [2, 2, w - 3, h - 3], None, "y")
    rect(img, [3, 3, w - 4, h - 4], None, "K")
    return img


def sky(w, h, top, bottom, bands):
    img = strip(top, bottom, w, h, bands)
    rect(img, [0, 0, w - 1, h - 1], None, "K")
    rect(img, [1, 1, w - 2, h - 2], None, "W")
    rect(img, [2, 2, w - 3, h - 3], None, "K")
    return img


def vapor():
    return from_ascii([
        ".KKK.",
        "KcWcK",
        "KccbK",
        "KcbbK",
        ".KKK.",
    ])


def layer(ice):
    """120x8 one season's snow layer (or the same layer turned to blue ice)."""
    img = canvas(120, 8, fill="b" if ice else "W")
    rect(img, [0, 0, 119, 7], None, "K")
    rect(img, [1, 1, 118, 1], "c" if ice else "W")
    rect(img, [1, 5, 118, 6], "B" if ice else "w")
    px = img.load()
    for x in range(6, 114, 17):
        px[x, 3] = rgba("c" if ice else "w")
        px[x + 1, 3] = rgba("c" if ice else "w")
    return img


def bedrock():
    img = canvas(130, 10, fill="d")
    rect(img, [0, 0, 129, 9], None, "K")
    rect(img, [1, 1, 128, 1], "g")
    for x in range(8, 124, 19):
        rect(img, [x, 5, x + 3, 5], "K")
    return img


def arrow_up():
    return from_ascii([
        ".....K.....",
        "....KyK....",
        "...KyyyK...",
        "..KyyyyyK..",
        ".KyyyyyyyK.",
        "KyyyyyyyyyK",
        "KKKKyyyKKKK",
        "...KyyyK...",
        "...KyyyK...",
        "...KyyyK...",
        "...KyyyK...",
        "...KKKKK...",
    ])


# ------------------------------------------------------------ answer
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


def plate(w, fill="N"):
    """Label backing for engine text (w x 16)."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def checklist():
    """Dark panel 210x60 for two engine-text rows at y≈10 and y≈34 (text includes '+')."""
    img = canvas(210, 60)
    rect(img, [1, 1, 209, 59], "K")
    rect(img, [0, 0, 208, 58], "N", "K")  # dark board: engine text is W/y with K rim
    rect(img, [1, 1, 207, 1], "b")
    rect(img, [1, 57, 207, 57], "K")
    rect(img, [8, 30, 200, 30], "B")
    return img


if __name__ == "__main__":
    out = {
        "bg_ice.png": bg_ice(),
        "sign.png": sign(), "desert.png": desert(), "cloud.png": cloud(),
        "raindrop.png": raindrop(), "snowflake.png": snowflake(),
        "gauge.png": gauge(), "water_desert.png": water(8), "water_inland.png": water(20), "line_250.png": line_250(),
        "antarctica.png": antarctica(), "antarctica_empty.png": antarctica(True), "inland.png": inland(),
        "crown.png": crown(),
        "ice_thick.png": ice_thick(), "x_grey.png": x_grey(), "panel.png": panel(120, 150),
        "frame_yellow.png": frame_yellow(120, 150),
        "sky_cold.png": sky(110, 130, "K", "N", 4), "sky_warm.png": sky(72, 72, "b", "c", 3), "vapor.png": vapor(),
        "layer_snow.png": layer(False), "layer_ice.png": layer(True), "bedrock.png": bedrock(),
        "arrow_up.png": arrow_up(),
        "check.png": check(), "checklist.png": checklist(), "plate_wide.png": plate(170), "plate_small.png": plate(90),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    banded = {"bg_ice.png", "desert.png", "sky_cold.png", "sky_warm.png"}  # vgradient band blends
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name in banded or not bad, (name, bad)
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
