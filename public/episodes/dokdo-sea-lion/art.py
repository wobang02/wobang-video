"""Episode art: 독도에 바다사자가 살았을까? (독도 강치)  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/dokdo-sea-lion/art.py
All text (동해, 울릉도, 독도, 가제바위, 1951, EXTINCT/멸종 ...) is engine text, never baked in.
No people, weapons, blood, flags, borders or real logos/emblems. Skeleton layers skel_*.png share one canvas
size: stack them at the same x, y, scale. bg_map.png puts Dokdo ESE of Ulleungdo (real bearing)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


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


# ------------------------------------------------------------ rocks / islands
def rock_fill(img, poly, ridge_x, grass=()):
    """Grey-brown rock: lit left of the ridge, shaded right; banded by height; surf line at the base."""
    m = canvas(img.width, img.height)
    ImageDraw.Draw(m).polygon(poly, fill=(255, 255, 255, 255))
    mp, px = m.load(), img.load()
    top = min(p[1] for p in poly)
    bot = max(p[1] for p in poly)
    for y in range(img.height):
        for x in range(img.width):
            if mp[x, y][3]:
                t = (y - top) / max(1, bot - top)
                lit = x <= ridge_x + (y - top) // 6
                band = "w" if t < .3 else "g" if t < .7 else "H"
                if not lit:
                    band = {"w": "g", "g": "d", "H": "h"}[band]
                if y % 7 == 3 and x % 5 in (0, 1) and t > .2:  # strata dashes
                    band = {"w": "g", "g": "d", "d": "h", "H": "h", "h": "K"}[band]
                px[x, y] = rgba(band)
    for gx0, gx1, gy in grass:  # grass patches hug the rock surface
        for x in range(gx0, gx1):
            ys = [y for y in range(img.height) if mp[x, y][3]]
            if ys:
                px[x, ys[0]] = rgba("G")
                px[x, ys[0] + 1] = rgba("G" if x % 3 else "e")
    for x in range(img.width):  # white surf where rock meets water
        if mp[x, bot][3]:
            px[x, bot] = rgba("W" if x % 4 else "c")
    return img


def dokdo():
    """Seen from the south: 서도 (west, tall peak) on the left, 동도 (east, lower, flatter) on the right, small rocks."""
    img = canvas(130, 60)
    rock_fill(img, [(6, 59), (13, 50), (20, 38), (28, 24), (34, 12), (38, 4), (41, 2), (44, 7), (49, 18), (55, 31),
                    (59, 43), (63, 52), (68, 59)], 40, grass=[(30, 36, 0), (44, 47, 0)])
    rock_fill(img, [(70, 59), (75, 48), (79, 38), (84, 30), (90, 25), (96, 28), (101, 23), (107, 25), (111, 32),
                    (115, 43), (119, 52), (123, 59)], 100, grass=[(86, 96, 0), (102, 108, 0)])
    rock_fill(img, [(64, 59), (66, 55), (69, 54), (71, 59)], 66)          # rock in the channel
    rock_fill(img, [(122, 59), (124, 53), (127, 52), (129, 59)], 125)    # outlying rocks
    rock_fill(img, [(0, 59), (2, 55), (5, 56), (6, 59)], 2)
    return outlined(img)


def rock(w, h):
    """Low flat-top rock for sea lions / Nuri to stand on."""
    img = canvas(w, h)
    rock_fill(img, [(0, h - 1), (2, 3), (6, 1), (w - 8, 0), (w - 3, 2), (w - 1, h - 1)], w * 2 // 3)
    return outlined(img)


# ------------------------------------------------------------ backgrounds
def bg_sea():
    """Sky over open sea. Horizon at y=170 (put island bases there or lower); sea gets darker downward."""
    img = vgradient(canvas(), "b", "c", 0, 170, bands=6)
    vgradient(img, "b", "N", 170, H, bands=8)
    px = img.load()
    for i in range(60):
        x, y = (i * 97) % (W - 6), 176 + (i * 53) % 300
        for k in range(4):
            px[x + k, y] = rgba("W" if k in (1, 2) else "c")
    for x0, y0, n in ((30, 70, 18), (180, 100, 24), (110, 50, 12)):  # flat pixel clouds
        rect(img, [x0, y0, x0 + n, y0 + 3], "W")
        rect(img, [x0 + 4, y0 - 3, x0 + n - 5, y0 - 1], "W")
        rect(img, [x0, y0 + 3, x0 + n, y0 + 3], "w")
    return img


# Map projection for bg_map: ~1 px/km, islands exaggerated so they read.
def mp(lon, lat):
    return round(45 + (lon - 129.4) * 75), round(165 - (lat - 37.4) * 95)


ULLEUNG, DOKDO = mp(130.87, 37.50), mp(131.87, 37.24)
COAST = [(128.35, 39.0), (128.65, 38.4), (128.9, 37.9), (129.15, 37.55), (129.35, 37.1), (129.42, 36.6),
         (129.38, 36.05), (129.55, 36.0), (129.45, 35.6), (129.3, 35.2), (129.05, 35.0)]


def bg_map():
    """Top-down East Sea: Korean east coast (left edge), Ulleungdo, Dokdo (two islets). No borders/flags/text."""
    img = vgradient(canvas(), "b", "B", 0, H, bands=8)
    px = img.load()
    land = [(-5, -5)] + [mp(*p) for p in COAST] + [(-5, H + 5)]
    m = canvas()
    ImageDraw.Draw(m).polygon(land, fill=(255, 255, 255, 255))
    mpx = m.load()
    for y in range(H):
        for x in range(W):
            if mpx[x, y][3]:
                px[x, y] = rgba("e" if x % 7 == 0 and y % 6 == 0 else "G")
    for i in range(50):
        x, y = 60 + (i * 137 + i * i * 7) % (W - 66), 50 + (i * 211 + i * i * 13) % 420
        if abs(x - ULLEUNG[0]) > 14 or abs(y - ULLEUNG[1]) > 12:
            for k in range(3):
                px[x + k, y] = rgba("c")
    isl = canvas()
    disc(isl, *ULLEUNG, 6, "G")
    disc(isl, ULLEUNG[0], ULLEUNG[1] - 1, 2, "g")       # central peak
    isl.load()[ULLEUNG[0], ULLEUNG[1] - 2] = rgba("w")
    disc(isl, DOKDO[0] - 3, DOKDO[1], 2, "g")            # 서도 (exaggerated)
    disc(isl, DOKDO[0] + 3, DOKDO[1], 2, "w")            # 동도
    img.alpha_composite(outlined(isl).crop((1, 1, W + 1, H + 1)))
    # coast outline on the sea side
    for y in range(H):
        for x in range(W):
            if not mpx[x, y][3] and any(0 <= x + dx < W and 0 <= y + dy < H and mpx[x + dx, y + dy][3]
                                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                px[x, y] = rgba("K")
    return img


def bg_museum():
    """Exhibition hall: dark wall, banded spotlight, grey floor, pedestal top at y=PED_TOP centred on x=135."""
    img = vgradient(canvas(), "K", "d", 0, 236, bands=6)
    vgradient(img, "g", "d", 236, H, bands=6)
    d = ImageDraw.Draw(img)
    for i, a in enumerate((28, 22, 16)):  # banded spotlight cone (semi-transparent, no blur)
        sp = canvas()
        ImageDraw.Draw(sp).polygon([(115 - i * 14, 44), (155 + i * 14, 44), (190 + i * 18, 236), (80 - i * 18, 236)],
                                   fill=rgba("Y", a))
        img.alpha_composite(sp)
    rect(img, [105, 40, 165, 44], "w", "K")                 # ceiling lamp
    rect(img, [0, 236, W - 1, 237], "w")                    # skirting highlight
    for x in range(0, W, 30):                               # floor tile seams
        d.line([(x, 238), (x - 20, H)], fill=rgba("d"))
    for y in (262, 300, 350, 410):
        d.line([(0, y), (W, y)], fill=rgba("d"))
    # pedestal
    rect(img, [80, PED_TOP, 190, PED_TOP + 6], "w", "K")
    rect(img, [81, PED_TOP + 1, 189, PED_TOP + 1], "W")
    rect(img, [86, PED_TOP + 7, 184, PED_TOP + 30], "g", "K")
    rect(img, [87, PED_TOP + 8, 120, PED_TOP + 29], "w")
    rect(img, [86, PED_TOP + 31, 184, PED_TOP + 31], "K")
    return img


PED_TOP = 226


def frame_sepia():
    """Past-time overlay: brown banded border + light sepia tint inside (semi-transparent)."""
    img = canvas(fill=None)
    rect(img, [0, 0, W - 1, H - 1], "H")
    for i, c in enumerate(("h", "H", "o", "H", "h")):
        rect(img, [i * 2, i * 2, W - 1 - i * 2, H - 1 - i * 2], c)
    rect(img, [10, 10, W - 11, H - 11], "K")
    img.paste(rgba("s", 46), (11, 11, W - 11, H - 11))
    for x, y in ((3, 3), (W - 8, 3), (3, H - 8), (W - 8, H - 8)):  # corner studs
        rect(img, [x, y, x + 4, y + 4], "Y", "h")
    return img


# ------------------------------------------------------------ sea lion (Japanese sea lion, Zalophus japonicus)
SEALION = [  # facing right, propped up on fore-flippers; e = small outer ear
    "................e.............",
    "...............eHHHHH.........",
    "...............hHHHHHHH.......",
    "...............hHHHHKWHH......",
    "................HHHHHKHsss....",
    "................hHHHHHsssKs...",
    "................hHHHHHssss....",
    "...............hHHHHHss.......",
    "...............hHHHHsss.......",
    "..............hHHHHHsss.......",
    ".............hHHHHHHsss.......",
    "............hHHHHHHHsss.......",
    "..........hhHHHHHHHHss........",
    "........hhHHHHHHHHHHss........",
    "......hhHHHHHHHHHHHHsH........",
    "....hhHHHHHHHHHHHHHhHHH.......",
    "...hHHHHHHHHHHHHHHh.hHHH......",
    "..hHHHHHhhhhhhhhh....hHHH.....",
    ".hHHHHh...............hHHHh...",
    "hhHh..................hhhhhh..",
]
SEALION_PAL = {"e": "h"}
GREY_PAL = {"H": "g", "h": "d", "s": "w", "e": "d"}

PUP = [
    "........e.....",
    ".......ehhhh..",
    ".......hhKhhs.",
    "........hhsssK",
    ".......hhhss..",
    ".....hhhhhss..",
    "...hhhhhhhs...",
    ".hhhhhhhhhhh..",
    "hhh.......hhh.",
]
PUP_PAL = {"e": "H", "h": "H", "H": "h"}

HEAD = [  # head + neck above the water line (hook)
    "....e.......",
    "...eHHHHH...",
    "...hHHHKWH..",
    "...hHHHHKHss",
    "...hHHHHsssK",
    "...hHHHHss..",
    "..hHHHHss...",
    "..hHHHHss...",
    ".hHHHHHss...",
    "bbbbbbbbbbbb",
]


def icon_sealion():
    """Tiny 12px icon for the count row: same pose, less detail."""
    return [
        "......eHH...",
        "......HHKHs.",
        "......HHHss.",
        ".....HHHs...",
        "...HHHHHs...",
        ".HHHHHHHHH..",
        "HH.....HHH..",
    ]


def splash():
    return sprite([
        "..W....W..",
        ".W.c..c.W.",
        "W..c..c..W",
        ".cc.cc.cc.",
        "cbbbbbbbbc",
    ])


def wave():
    return from_ascii([
        "....KKK.......KKK...",
        "..KKWWcK....KKWWcK..",
        "KKccbbbbKKKKccbbbbKK",
        "bbbbbbbbbbbbbbbbbbbb",
    ])


def boat():
    """Plain wooden sailing boat, empty deck (no people, no gear)."""
    return sprite([
        "..........W.............",
        "..........WW............",
        "..........WWW...........",
        "..........WWWW..........",
        "..........WWWWW.........",
        "..........WWWWWW........",
        "..........wwwwwww.......",
        "..........H.............",
        "..........H.............",
        "HHHHHHHHHHHHHHHHHHHHHHHH",
        ".HoHHHHHHHHHHHHHHHHHHHH.",
        "..hhhhhhhhhhhhhhhhhhhh..",
        "...hhhhhhhhhhhhhhhhhh...",
    ])


def telescope():
    return sprite([
        "........YYYY",
        "yyyyyyyyYWYY",
        "ooooooooYYYY",
        "...hh.......",
    ])


def chalkboard():
    """Blank board; engine writes 사회 시간 on it (white text)."""
    img = canvas(72, 30)
    rect(img, [0, 0, 71, 25], "H", "K")
    rect(img, [3, 3, 68, 22], "e", "K")
    rect(img, [4, 4, 67, 4], "G")
    rect(img, [10, 23, 22, 24], "W")                      # chalk on the tray
    rect(img, [14, 26, 16, 29], "h")                      # legs
    rect(img, [55, 26, 57, 29], "h")
    return img


def signpost(w=70):
    """Wooden sign on a post; engine writes the rock name in white."""
    img = canvas(w, 34)
    rect(img, [w // 2 - 2, 16, w // 2 + 1, 33], "h", "K")
    rect(img, [0, 0, w - 1, 17], "H", "K")
    rect(img, [1, 1, w - 2, 1], "o")
    rect(img, [1, 16, w - 2, 16], "h")
    for x in (3, w - 4):
        img.load()[x, 4] = rgba("Y")
    return img


def bubble(w=160):
    """Dark speech bubble (tail bottom-left) so white engine text with a K outline stays readable."""
    img = canvas(w, 30)
    rect(img, [0, 0, w - 1, 23], "N", "K")
    rect(img, [1, 1, w - 2, 1], "b")
    tail = ["KNNNNK", ".KNNK.", ".KNK..", "KK...."]
    img.alpha_composite(from_ascii(tail), (12, 23))
    return img


def plate(w, fill="N"):
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K" if fill == "N" else "w")
    return img


def memo(on):
    """Record card for 1951; on = lit yellow frame. Panel is dark for white engine text."""
    img = canvas(96, 40)
    rect(img, [2, 2, 95, 39], "K")
    rect(img, [0, 0, 93, 37], "y" if on else "w", "K")
    rect(img, [1, 1, 92, 1], "Y" if on else "W")
    rect(img, [4, 5, 89, 33], "N" if on else "d", "K")
    return img


def stamp_extinct():
    """Red rubber-stamp frame; inner area semi-white for red (or white-outlined) engine text."""
    img = canvas(120, 46)
    rect(img, [0, 0, 119, 45], "R")
    rect(img, [2, 2, 117, 43], "r")
    rect(img, [3, 3, 116, 42], "R")
    img.paste(rgba("W", 210), (5, 5, 115, 41))
    for x in range(5, 115, 9):  # worn-ink gaps
        img.load()[x, 0] = (0, 0, 0, 0)
        img.load()[x + 4, 45] = (0, 0, 0, 0)
    return img


def minimap():
    """Inset map of the East Sea region; returns (frame, dots). Dots = historical range examples."""
    w, h = 72, 84
    def p(lon, lat):
        return round((lon - 124) * 3.2), round((50 - lat) * 4.1)
    polys = [
        [(124, 39.8), (124.6, 38), (126.5, 37.6), (126.3, 35), (126.5, 34.3), (128.5, 34.8), (129.4, 35.5),
         (129.45, 36.5), (128.5, 38.5), (127.6, 39.8), (129.8, 41), (130.7, 42.3), (131.8, 43), (133, 42.8),
         (135.2, 43.8), (138, 46.3), (140.4, 48.5), (140.6, 50.5), (123, 50.5)],                    # Korea + mainland
        [(129.8, 33.5), (131, 34.4), (132.5, 35.5), (135, 35.7), (136.3, 36.6), (137.2, 37.1), (138.6, 38),
         (139.9, 40), (140, 41.4), (141.5, 41.3), (142, 39.5), (141, 38), (140.8, 36), (140, 35), (138.5, 34.6),
         (136.5, 34), (135, 33.5), (132, 33), (131, 31), (130.2, 31.2)],                             # Honshu-Kyushu
        [(140, 41.6), (139.9, 43), (141.6, 45.4), (143, 44.3), (145.5, 43.3), (143.4, 42), (141, 41.8)],  # Hokkaido
        [(141.8, 46), (141.9, 48), (142.1, 50.5), (143.1, 50.5), (143.2, 49), (142.6, 46.4)],              # Sakhalin
    ]
    land = canvas(w, h)
    for poly in polys:
        ImageDraw.Draw(land).polygon([p(*q) for q in poly], fill=rgba("G"))
    lp = land.load()
    for y in range(h):
        for x in range(w):
            if lp[x, y][3] and x % 5 == 0 and y % 4 == 0:
                lp[x, y] = rgba("e")
    frame = canvas(w + 4, h + 4)
    rect(frame, [0, 0, w + 3, h + 3], "b", "K")
    rect(frame, [1, 1, w + 2, h + 2], "W")
    rect(frame, [2, 2, w + 1, h + 1], "b")
    lo = outlined(land).crop((1, 1, w + 1, h + 1))
    frame.alpha_composite(lo, (2, 2))
    dots = canvas(w + 4, h + 4)
    dp = dots.load()
    rng = [(130.87, 37.5, "y"), (131.87, 37.24, "y"), (129.6, 36.2, "o"), (133.2, 35.9, "o"), (137.0, 37.6, "o"),
           (139.6, 40.3, "o"), (141.2, 45.5, "o"), (142.4, 47.2, "o"), (141.0, 35.6, "o"), (130.4, 33.9, "o")]
    for lon, lat, c in rng:
        x, y = p(lon, lat)
        x, y = x + 2, y + 2
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
            dp[x + dx, y + dy] = rgba(c)
        for dx, dy in ((-1, 0), (-1, 1), (2, 0), (2, 1), (0, -1), (1, -1), (0, 2), (1, 2)):
            dp[x + dx, y + dy] = rgba("K")
    return frame, dots


# ------------------------------------------------------------ skeleton (form restoration, bones only)
SK = (44, 34)


def skel_layers():
    """Four same-size layers: skull, spine+ribs, fore-limb, hind-limb. White bones, no flesh/eyes."""
    def layer(draw_fn):
        img = canvas(*SK)
        d = ImageDraw.Draw(img)
        draw_fn(d, img.load())
        return outlined(img).crop((0, 0, SK[0] + 2, SK[1] + 2))

    def skull(d, px):
        d.polygon([(30, 5), (32, 3), (36, 3), (39, 5), (41, 6), (41, 7), (36, 8), (31, 8)], fill=rgba("W"))
        d.line([(33, 10), (40, 9)], fill=rgba("w"))                      # lower jaw
        px[34, 5], px[35, 5] = rgba("d"), rgba("d")                     # empty eye socket

    def spine(d, px):
        pts = [(30, 9), (29, 12), (27, 15), (23, 19), (17, 22), (11, 24), (6, 26), (2, 28)]
        d.line(pts, fill=rgba("W"))
        for x, y in pts[1:-1]:  # vertebra knobs
            px[x, y - 1] = rgba("w")
        for x0, y0, ln in ((25, 17, 6), (21, 20, 6), (17, 22, 5), (13, 23, 4)):  # ribs
            d.line([(x0, y0 + 1), (x0, y0 + ln - 1), (x0 + 1, y0 + ln)], fill=rgba("W"))
        d.line([(5, 26), (9, 24)], fill=rgba("w"))                       # pelvis

    def fore(d, px):
        d.line([(28, 12), (27, 16)], fill=rgba("w"))                     # scapula
        d.line([(28, 16), (29, 22), (30, 26)], fill=rgba("W"))           # arm
        for dx in (2, 4, 6):                                             # flipper digits
            d.line([(30, 26), (30 + dx, 30)], fill=rgba("W"))

    def hind(d, px):
        d.line([(7, 25), (8, 28)], fill=rgba("W"))
        for dx in (0, 3, 6):
            d.line([(8, 28), (3 + dx, 32)], fill=rgba("W"))

    return [layer(f) for f in (skull, spine, fore, hind)]


if __name__ == "__main__":
    sk = skel_layers()
    skel_all = canvas(*sk[0].size)
    for s in sk:
        skel_all.alpha_composite(s)
    mini, dots = minimap()
    out = {
        "bg_sea.png": bg_sea(), "bg_map.png": bg_map(), "bg_museum.png": bg_museum(),
        "frame_sepia.png": frame_sepia(),
        "dokdo.png": dokdo(), "rock.png": rock(46, 14), "rock_small.png": rock(28, 10),
        "gaje_big.png": rock(30, 12), "gaje_small.png": rock(18, 8),
        "sealion.png": sprite(SEALION, SEALION_PAL), "sealion_grey.png": sprite(SEALION, GREY_PAL),
        "sealion_pup.png": sprite(PUP, PUP_PAL), "sealion_head.png": sprite(HEAD, SEALION_PAL),
        "icon_sealion.png": sprite(icon_sealion(), SEALION_PAL),
        "icon_sealion_off.png": sprite(icon_sealion(), GREY_PAL),
        "splash.png": splash(), "wave.png": wave(), "boat.png": boat(), "telescope.png": telescope(),
        "chalkboard.png": chalkboard(), "signpost.png": signpost(), "bubble.png": bubble(),
        "plate_wide.png": plate(150), "plate_mid.png": plate(100), "plate_small.png": plate(60),
        "plate_light.png": plate(100, "Y"),
        "memo_off.png": memo(False), "memo_on.png": memo(True), "stamp_extinct.png": stamp_extinct(),
        "minimap.png": mini, "minimap_dots.png": dots,
        "skel_skull.png": sk[0], "skel_spine.png": sk[1], "skel_fore.png": sk[2], "skel_hind.png": sk[3],
        "skeleton.png": skel_all,
    }
    for name, img in out.items():
        assert name.startswith("bg_") <= (img.size == (W, H)), name
        save(img, A / name)
    assert DOKDO[0] > ULLEUNG[0] and DOKDO[1] > ULLEUNG[1], "Dokdo must be ESE of Ulleungdo"
    print("ulleung", ULLEUNG, "dokdo", DOKDO, "pedestal top", PED_TOP, "| wrote", len(out), "files")
    for name, img in out.items():
        print(f"  {name} {img.size}")
