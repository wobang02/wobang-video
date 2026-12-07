"""Episode art: 우리나라 가장자리를 걸어서 이을 수 있을까? (코리아둘레길)  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/korea-dulle-trail/art.py
All map layers (map_*.png, ring_*.png, seg_*.png, route_*.png) share one canvas size, so stack them at the
same x, y, scale. Text (sea names, route names, years, 두루누비 ...) is engine text, never baked in.
No official logos/marks. Islands (Jeju) are drawn without any route line. North of the MDL is a grey cut-off strip."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill), outline=rgba(outline) if outline else None)


# ------------------------------------------------------------ map geometry
# Simplified lon/lat outline of South Korea (~5.6 km per px). Order: clockwise from the west end of the MDL.
KX, KY, PAD, TOP = 16, 19.5, 3, 38.95


def pt(lon, lat):
    return (round((lon - 125.9) * KX) + PAD, round((TOP - lat) * KY) + PAD)


MW, MH = pt(129.75, 33.0)[0] + PAD, pt(129.75, 33.0)[1] + PAD

# (lon, lat, tag of the edge that starts here)
OUTLINE = [
    (126.55, 37.75, "dmz"), (126.68, 37.96, "dmz"), (127.2, 38.25, "dmz"), (127.6, 38.3, "dmz"), (128.0, 38.32, "dmz"),
    (128.36, 38.61, "east"),  # Goseong: DMZ trail ends, Haeparang starts
    (128.6, 38.2, "east"), (128.9, 37.75, "east"), (129.2, 37.3, "east"), (129.35, 36.9, "east"),
    (129.4, 36.4, "east"), (129.38, 36.05, "east"), (129.57, 36.08, "east"), (129.45, 35.8, "east"),
    (129.35, 35.5, "east"),
    (129.1, 35.1, "south"),  # Busan: Haeparang/Namparang meet
    (128.7, 35.05, "south"), (128.6, 34.85, "south"), (128.4, 34.82, "south"), (128.15, 34.92, "south"),
    (127.9, 34.85, "south"), (127.7, 34.7, "south"), (127.45, 34.72, "south"), (127.35, 34.5, "south"),
    (127.1, 34.6, "south"), (126.85, 34.45, "south"),
    (126.53, 34.3, "west"),  # Haenam Ttangkkeut: Namparang/Seohaerang meet
    (126.4, 34.55, "west"), (126.3, 34.75, "west"), (126.4, 35.05, "west"), (126.45, 35.4, "west"),
    (126.62, 35.6, "west"), (126.5, 35.72, "west"), (126.72, 36.0, "west"), (126.55, 36.35, "west"),
    (126.48, 36.55, "west"), (126.15, 36.75, "west"), (126.35, 36.95, "west"), (126.7, 37.0, "west"),
    (126.62, 37.25, "west"), (126.6, 37.45, "west"),
]
# Grey strip north of the MDL, cut flat at the top of the map (north continues as land, not sea).
NORTH = [(126.55, 37.75), (126.3, 37.8), (126.1, 38.0), (126.0, 38.15), (126.05, TOP), (128.12, TOP), (128.36, 38.61),
         (128.0, 38.32), (127.6, 38.3), (127.2, 38.25), (126.68, 37.96)]
JEJU = pt(126.55, 33.38)
SEG_COLOR = {"east": "B", "south": "e", "west": "o", "dmz": "P"}  # 해파랑, 남파랑, 서해랑, DMZ 평화의 길
SEG_FILE = {"east": "haeparang", "south": "namparang", "west": "seohaerang", "dmz": "dmz"}


def mask(poly):
    m = Image.new("1", (MW, MH), 0)
    ImageDraw.Draw(m).polygon([pt(lo, la) for lo, la, *_ in poly], fill=1)
    return m.load()


SOUTH_M, NORTH_M = mask(OUTLINE), mask(NORTH)
for _y in range(MH):  # MDL pixels belong to the south polygon only
    for _x in range(MW):
        if SOUTH_M[_x, _y]:
            NORTH_M[_x, _y] = 0


def inset_depth():
    """Chebyshev distance (1 = edge pixel) of each south-land pixel from anything that is not south land."""
    depth = {}
    for y in range(MH):
        for x in range(MW):
            if SOUTH_M[x, y]:
                depth[(x, y)] = min((max(abs(dx), abs(dy)) for dy in range(-5, 6) for dx in range(-5, 6)
                                     if not (0 <= x + dx < MW and 0 <= y + dy < MH and SOUTH_M[x + dx, y + dy])),
                                    default=6)
    return depth


DEPTH = inset_depth()
EDGES = [(pt(*OUTLINE[i][:2]), pt(*OUTLINE[(i + 1) % len(OUTLINE)][:2]), OUTLINE[i][2]) for i in range(len(OUTLINE))]


def seg_of(x, y):
    def d2(a, b):
        (ax, ay), (bx, by) = a, b
        vx, vy = bx - ax, by - ay
        t = max(0, min(1, ((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy or 1)))
        return (ax + t * vx - x) ** 2 + (ay + t * vy - y) ** 2
    return min(EDGES, key=lambda e: d2(e[0], e[1]))[2]


# Route band: 2 px wide, 1 px of land between it and the coast; DMZ band therefore sits south of the MDL.
ROUTE = {p: seg_of(*p) for p, d in DEPTH.items() if d in (2, 3)}
# Islands are deliberately not in ROUTE: the trail does not loop round Jeju.
assert all(not (abs(x - JEJU[0]) < 9 and abs(y - JEJU[1]) < 6) for x, y in ROUTE)
assert set(ROUTE.values()) == set(SEG_COLOR)


def neighbours(x, y):
    return [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx or dy) and 0 <= x + dx < MW and 0 <= y + dy < MH]


def map_land():
    """Base map: south land green, north strip grey, Jeju without route, 1px K coast + MDL line."""
    img = canvas(MW, MH)
    px = img.load()
    for y in range(MH):
        for x in range(MW):
            if SOUTH_M[x, y]:
                d = DEPTH[(x, y)]
                px[x, y] = rgba("e" if d >= 6 and x % 6 == 0 and y % 5 == 0 else "G")  # sparse field dots inland
            elif NORTH_M[x, y]:
                px[x, y] = rgba("w")
    disc(img, JEJU[0], JEJU[1], 3, "G")
    for dx in (-5, -4, 4, 5):  # stretch the disc into an oval
        for dy in (-1, 0, 1):
            px[JEJU[0] + dx, JEJU[1] + dy] = rgba("G")
    px[JEJU[0], JEJU[1]] = rgba("e")
    land = img.copy().load()
    for y in range(MH):
        for x in range(MW):
            if not land[x, y][3] and any(land[n][3] for n in neighbours(x, y)):
                px[x, y] = rgba("K")  # coast outline on the sea side
            elif NORTH_M[x, y] and any(SOUTH_M[n] for n in neighbours(x, y)):
                px[x, y] = rgba("K")  # MDL line (grey side)
    for lon, lat in ((128.7, 37.6), (128.95, 37.15), (128.45, 37.0), (128.1, 36.3), (127.75, 35.4)):  # ridges
        x, y = pt(lon, lat)
        img.alpha_composite(from_ascii(["..e..", ".eGe.", "eGGGe"], {"G": "G"}), (x - 2, y - 1))
    return img


def route_layer(segs, color, dash=False):
    img = canvas(MW, MH)
    px = img.load()
    for (x, y), s in ROUTE.items():
        if s in segs and (not dash or (x + y) // 3 % 2 == 0):
            px[x, y] = rgba(color)
    return img


def route_colour(seg):
    """Solid coloured route with a 1px K casing on the inland side so it reads on green land."""
    img = route_layer({seg}, SEG_COLOR[seg])
    px = img.load()
    for (x, y), d in DEPTH.items():
        if d == 4 and any(ROUTE.get(n) == seg for n in neighbours(x, y)):
            px[x, y] = rgba("K")
    return img


# ------------------------------------------------------------ backgrounds
def bg_sea():
    """Open sea, banded b->c, with sparse wave glints. The map sprite sits on top."""
    img = vgradient(canvas(), "B", "c", 0, H, bands=8)
    px = img.load()
    for i in range(70):
        x, y = (i * 97) % (W - 6), 50 + (i * 53) % 420
        for k in range(4):
            px[x + k, y] = rgba("W" if k in (1, 2) else "c")
    return img


def bg_dusk():
    """Calmer dark-sea variant for the timeline / app beat (text contrast)."""
    img = vgradient(canvas(), "K", "B", 0, H, bands=7)
    px = img.load()
    for i in range(50):
        x, y = (i * 89) % (W - 4), 60 + (i * 61) % 400
        for k in range(3):
            px[x + k, y] = rgba("b")
    return img


# ------------------------------------------------------------ sprites
def wave():
    return from_ascii([
        "....KKK.......KKK...",
        "..KKWWcK....KKWWcK..",
        "KKccbbbbKKKKccbbbbKK",
        "bbbbbbbbbbbbbbbbbbbb",
    ])


def observatory():
    """Generic lookout tower (not a real building)."""
    return from_ascii([
        "..KKKKKKKKKK..",
        ".KRRRRRRRRRRK.",
        "KrrrrrrrrrrrrK",
        ".KKKKKKKKKKKK.",
        ".KWcKWcKWcKWK.",
        ".KccKccKccKcK.",
        ".KKKKKKKKKKKK.",
        "...KWWWWwwK...",
        "...KWWWWwwK...",
        "...KWWKKwwK...",
        "...KWWKKwwK...",
        "..KWWWWWwwwK..",
        "..KKKKKKKKKK..",
    ])


def cell(fill, top):
    """Timeline box; year/caption are engine text."""
    img = canvas(44, 22)
    rect(img, [0, 0, 43, 21], fill, "K")
    rect(img, [1, 1, 42, 2], top)
    rect(img, [1, 19, 42, 20], "K" if fill == "d" else "s" if fill in "yY" else "N")
    return img


def arrow():
    return from_ascii(["..K..", "..KK.", "KKKyK", "..KK.", "..K.."], {"y": "W"})


def pin():
    return from_ascii([
        ".KKKKK.",
        "KRRRRRK",
        "KRWWRrK",
        "KRWWRrK",
        "KRRRRrK",
        ".KRRrK.",
        "..KrK..",
        "...K...",
    ])


def stamp():
    """Wooden hand stamp (Nuri holds it)."""
    return from_ascii([
        "...KKKK...",
        "..KHHHhK..",
        "..KHHHhK..",
        "...KHhK...",
        "...KHhK...",
        ".KKKKKKKK.",
        "KHHHHHHHhK",
        "KhhhhhhhhK",
        "KRRRRRRRRK",
        ".KKKKKKKK.",
    ])


def stamp_mark():
    """Generic red ink imprint: a ring with a mountain and waves, no text or real mark."""
    img = canvas(17, 17)
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, 16, 16], outline=rgba("R"), width=2)
    img.alpha_composite(from_ascii([  # mountain over waves
        "...R...",
        "..RRR..",
        ".RR.RR.",
        "RR...RR",
        ".......",
        "RR.RR.R",
        ".RR.RR.",
    ]), (5, 5))
    return img


def phone():
    """Phone with a map screen: mini coast, pin, stamp-card dots. Service name is engine text."""
    img = canvas(40, 66)
    rect(img, [0, 0, 39, 65], "d", "K")
    rect(img, [1, 1, 38, 2], "g")
    rect(img, [3, 6, 36, 56], "b", "K")                    # screen
    rect(img, [4, 7, 35, 12], "N")                         # title bar (engine text)
    rect(img, [4, 13, 35, 34], "c")
    land = from_ascii([
        "....KKKKK...",
        "...KGGGGGK..",
        "..KGGGGGGK..",
        "..KGGGGGGGK.",
        ".KGGGGGGGGK.",
        ".KGGGGGGGK..",
        "KGGGGGGGGK..",
        ".KKGGGGGK...",
        "...KKKKK....",
    ])
    img.alpha_composite(land, (12, 18))
    img.alpha_composite(pin(), (20, 14))
    rect(img, [4, 35, 35, 55], "W")                        # stamp card area
    for i in range(4):
        x = 6 + i * 7
        rect(img, [x, 40, x + 5, 45], "w", "K")
        rect(img, [x, 48, x + 5, 53], "w", "K")
    for i, c in enumerate("RRB"):                          # a few collected stamps
        rect(img, [7 + i * 7, 41, 10 + i * 7, 44], c)
    rect(img, [16, 59, 23, 61], "g", "K")                  # home button
    return img


def plate(w, fill="N"):
    """Label backing for engine text."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


WALKER = [
    "...KKKKKK...",
    "..KhhhhhhK..",
    "..KSSSSSSK..",
    "..KSKSSKSK..",
    "..KsSSSSsK..",
    "...KKSSKK...",
    "..KTTTTTTKK.",
    ".KTTTTTTTKHK",
    ".KSKTTTTKKHK",
    ".KSKTTTTK.HK",
    "..KTTTTTTK..",
    "..KPPKKPPK..",
    ".KPPK..KPPK.",
    ".KhhK..KhhK.",
    ".KKK....KKK.",
]


def walker(shirt, hair, pants="P", skin="S"):
    """Hiker silhouette with a walking stick; mid-stride."""
    return from_ascii(WALKER, {"T": shirt, "h": hair, "P": pants, "S": skin})


def card(icon):
    """Value card: icon on top, blank strip at the bottom for the engine word."""
    img = canvas(30, 36)
    rect(img, [1, 1, 29, 35], "K")                         # drop shadow
    rect(img, [0, 0, 28, 34], "W", "K")
    rect(img, [1, 1, 27, 2], "Y")
    rect(img, [2, 4, 26, 24], "c")
    rect(img, [2, 18, 26, 24], "b")                        # banded backdrop
    rect(img, [1, 26, 27, 26], "w")
    img.alpha_composite(icon, (14 - icon.width // 2, 14 - icon.height // 2))
    return img


ICON_DOVE = from_ascii([  # dove in flight, wings raised, olive sprig in beak
    ".........KK.....",
    "........KWWK....",
    ".......KWWwK....",
    "......KWWwK.....",
    "..KK.KWWwK......",
    ".KWWKWWWK.......",
    "GKoWWWWWWKKK....",
    ".GKWWWWWWWWWKK..",
    "..KKwWWWWWWWWWK.",
    "....KKwwwWWKKWWK",
    "......KKKKK..KK.",
])
ICON_HANDS = from_ascii([
    "..KKK......KKK..",
    ".KSSSK....KsssK.",
    ".KSSSSKKKKssssK.",
    "KSSSSSSSsssssssK",
    "KSSSKSSSsssKsssK",
    "KSSSSKSSssKssssK",
    ".KSSSSKKKKssssK.",
    "..KBBBK..KoooK..",
    "..KBBBK..KoooK..",
    "..KKKKK..KKKKK..",
])
ICON_LEAF = from_ascii([
    "..........KKK",
    "........KKGGK",
    "......KKGGGeK",
    ".....KGGGGeGK",
    "....KGGGGeGGK",
    "...KGGGGeGGK.",
    "..KGGGGeGGGK.",
    "..KGGGeGGGK..",
    "..KGGeGGKK...",
    "...KeKKK.....",
    "..KeK........",
    ".KeK.........",
    ".KK..........",
])
ICON_TOGETHER = from_ascii([
    ".......KK.KK.......",
    "......KRRKRRK......",
    "......KRRRRRK......",
    ".......KRRRK.......",
    "..KKKK..KRK..KKKK..",
    ".KhhhhK..K..KHHHHK.",
    ".KSKSKK.....KKSKSK.",
    ".KSSSSK.....KSSSSK.",
    "..KKKK.......KKKK..",
    ".KBBBBKKK.KKKooooK.",
    "KBBBBBSSK.KSSooooK.",
    "KBBBBBKK...KKoooooK",
    ".KBBBBK.....KooooK.",
    ".KKKKKK.....KKKKKK.",
])


if __name__ == "__main__":
    out = {
        "bg_sea.png": bg_sea(), "bg_dusk.png": bg_dusk(),
        "map_land.png": map_land(),
        "ring_white.png": route_layer(set(SEG_COLOR), "W", dash=True),
        "ring_grey.png": route_layer(set(SEG_COLOR), "d", dash=True),
        "ring_glow.png": route_layer(set(SEG_COLOR), "y"),
        **{f"seg_grey_{SEG_FILE[s]}.png": route_layer({s}, "d", dash=True) for s in SEG_COLOR},
        **{f"route_{SEG_FILE[s]}.png": route_colour(s) for s in SEG_COLOR},
        "wave.png": wave(), "observatory.png": observatory(),
        "cell_off.png": cell("d", "g"), "cell_on.png": cell("B", "b"), "cell_hi.png": cell("y", "Y"),
        "arrow.png": arrow(), "pin.png": pin(), "stamp.png": stamp(), "stamp_mark.png": stamp_mark(),
        "phone.png": phone(), "plate_wide.png": plate(120), "plate_small.png": plate(60),
        "walker_G.png": walker("G", "h"), "walker_R.png": walker("R", "K", "N"),
        "walker_c.png": walker("c", "H", skin="s"), "walker_p.png": walker("p", "w"),
        "walker_o.png": walker("o", "K", "B", skin="s"),
        "card_peace.png": card(ICON_DOVE), "card_meet.png": card(ICON_HANDS),
        "card_heal.png": card(ICON_LEAF), "card_together.png": card(ICON_TOGETHER),
    }
    for name, img in out.items():
        assert name.startswith("bg_") <= (img.size == (W, H)), name  # backgrounds must be full canvas
        if name.startswith(("map_", "ring_", "seg_", "route_")):
            assert img.size == (MW, MH), name                        # map layers must stack exactly
        save(img, A / name)
    print("map layer size", (MW, MH), "| wrote", len(out), "files:", ", ".join(out))
