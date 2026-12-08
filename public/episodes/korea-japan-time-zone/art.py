"""Episode art: 한국과 일본은 왜 시차가 없을까?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/korea-japan-time-zone/art.py

No text or numbers are drawn into any image; labels (서울, 도쿄, 일본, 127°, 135°, UTC+9, 연표 칸 등)
are engine text objects over the blank plates.

bg_map.png is a full canvas (place at x=135, y=240). Map projection, in canvas pixels:
    x = 10 + (lon - 121) * 10        127° -> 70, 127.5° -> 75, 135° -> 150 (8° = 80 px)
    y = 56 + (45 - lat) * 10         Seoul (126.98E, 37.57N) -> (70, 130)
Below y ~200 the map is open sea, left free for clocks / the timeline bar.
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

A = HERE / "assets"
GY = 262  # ground row for street backgrounds


def MX(lon):
    return 10 + (lon - 121) * 10


def MY(lat):
    return 56 + (45 - lat) * 10


def rect(px, x0, y0, x1, y1, key):
    c = rgba(key)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px[x, y] = c


def stars(img, n, y1, seed):
    rnd = random.Random(seed)
    px = img.load()
    for _ in range(n):
        px[rnd.randrange(W), rnd.randrange(y1)] = rgba(rnd.choice(["W", "w", "Y", "c"]))


def skyline(img, body, win, seed):
    """Generic low-rise city silhouette (no real landmarks) standing on GY."""
    px = img.load()
    rnd = random.Random(seed)
    x = 0
    while x < W:
        w, h = rnd.randrange(14, 30), rnd.randrange(18, 58)
        x1 = min(W - 1, x + w - 1)
        rect(px, x, GY - h, x1, GY - 1, body)
        for xx in range(x, x1 + 1):
            px[xx, GY - h] = rgba("K")
        for yy in range(GY - h, GY):
            px[x, yy] = rgba("K")
        if win:
            for yy in range(GY - h + 4, GY - 4, 6):
                for xx in range(x + 3, x1 - 2, 5):
                    if rnd.random() < 0.55:
                        px[xx, yy] = px[xx + 1, yy] = rgba(win)
        x += w + rnd.randrange(0, 4)


def ground(img, rows):
    px = img.load()
    for y in range(GY, H):
        k = rows[y - GY] if y - GY < len(rows) else rows[-1]
        for x in range(W):
            px[x, y] = rgba(k)


# ------------------------------------------------------------------ backgrounds
def bg_night():
    img = vgradient(canvas(), "K", "N", 0, GY, bands=6)
    stars(img, 90, 220, 11)
    skyline(img, "d", "Y", 5)
    ground(img, ["g"] * 2 + ["d"] * 6 + ["K"] * 12 + ["d"] * 2 + ["g"] * 2 + ["d"])
    return img


def bg_space():
    img = vgradient(canvas(), "K", "N", 0, H, bands=6)
    stars(img, 130, H, 7)
    return img


def bg_seoul():
    img = vgradient(canvas(), "b", "c", 0, GY, bands=7)
    px = img.load()
    for x in range(W):  # distant hills behind the city
        h = 34 + int(10 * math.sin(x / 29) + 5 * math.sin(x / 9 + 1))
        for y in range(GY - h, GY):
            px[x, y] = rgba("K" if y == GY - h else "e")
    skyline(img, "w", "W", 9)
    ground(img, ["g"] * 2 + ["d"] * 10 + ["K"])
    return img


# ---------------------------------------------------------------------- map
LAND = {
    "mainland": [  # Liaodong, Korean peninsula, Russian Far East coast; closed along the top edge
        (119.0, 40.6), (120.5, 40.6), (121.0, 40.9), (122.1, 40.5), (121.5, 39.9), (121.0, 39.4), (121.3, 38.9),
        (122.2, 39.3), (123.0, 39.6), (124.3, 39.9), (125.0, 39.6), (125.4, 39.2), (125.1, 38.7), (124.7, 38.1),
        (125.5, 37.7), (126.6, 37.4), (126.8, 36.9), (126.2, 36.6), (126.5, 36.0), (126.6, 35.4), (126.3, 34.8),
        (126.5, 34.3), (127.4, 34.6), (128.0, 34.8), (128.6, 34.9), (129.1, 35.1), (129.4, 35.5), (129.5, 36.0),
        (129.4, 36.8), (129.1, 37.6), (128.6, 38.3), (128.2, 38.8), (127.5, 39.2), (127.5, 39.8), (128.4, 40.0),
        (129.0, 40.6), (129.7, 41.0), (129.8, 41.8), (130.4, 42.3), (130.7, 42.6), (131.3, 42.9), (132.0, 43.2),
        (133.0, 42.8), (134.0, 43.3), (135.5, 44.2), (137.0, 45.4), (138.0, 46.2), (139.5, 48.0), (140.5, 51.0), (119.0, 51.0),
    ],
    "shandong": [(119.0, 37.6), (120.0, 37.6), (121.0, 37.8), (122.0, 37.5), (122.7, 37.4), (122.4, 36.9),
                 (121.0, 36.6), (120.3, 36.1), (119.5, 35.5), (119.0, 35.3)],
    "jeju": [(126.2, 33.45), (126.6, 33.6), (126.95, 33.45), (126.6, 33.2)],
    "tsushima": [(129.25, 34.2), (129.45, 34.25), (129.5, 34.7), (129.3, 34.65)],
    "kyushu": [(130.0, 33.9), (130.9, 33.95), (131.6, 33.3), (131.9, 32.8), (131.5, 31.6), (131.1, 31.2),
               (130.7, 31.0), (130.2, 31.3), (130.4, 32.0), (130.2, 32.5), (129.9, 32.7), (129.6, 33.2)],
    "shikoku": [(132.0, 33.4), (132.5, 33.0), (133.0, 32.7), (133.6, 33.4), (134.2, 33.25), (134.7, 33.8),
                (134.6, 34.2), (133.6, 34.4), (132.9, 34.1)],
    "honshu": [(130.9, 34.0), (131.4, 34.5), (132.3, 35.1), (133.2, 35.6), (134.3, 35.6), (135.3, 35.7),
               (136.0, 35.7), (136.7, 36.6), (136.8, 37.1), (137.3, 37.5), (137.0, 36.8), (138.3, 37.2),
               (139.0, 37.9), (139.6, 38.6), (140.0, 39.8), (139.9, 40.6), (140.3, 41.2), (141.0, 41.0),
               (141.5, 41.4), (141.5, 40.4), (142.0, 39.5), (141.6, 38.4), (141.0, 38.2), (141.0, 37.0),
               (140.6, 36.2), (140.9, 35.7), (140.4, 35.1), (139.85, 34.9), (139.1, 35.2), (138.8, 34.6),
               (138.4, 34.9), (137.4, 34.6), (136.9, 34.3), (136.3, 33.7), (135.8, 33.45), (135.1, 33.9),
               (135.2, 34.6), (134.2, 34.7), (133.0, 34.4), (132.2, 34.0), (131.6, 34.0)],
    "hokkaido": [(140.1, 41.4), (140.9, 41.75), (141.1, 42.3), (141.6, 42.6), (143.2, 41.95), (143.6, 42.6),
                 (144.4, 42.95), (145.6, 43.3), (145.2, 44.0), (145.3, 44.3), (144.0, 44.1), (142.9, 44.7),
                 (141.9, 45.5), (141.7, 44.3), (141.4, 43.3), (140.4, 43.3), (139.9, 42.2)],
    "sakhalin": [(141.8, 46.0), (142.1, 45.9), (142.3, 46.6), (143.5, 46.6), (143.2, 51.0), (142.0, 51.0)],
}


def bg_map():
    img = vgradient(canvas(), "B", "N", 0, H, bands=6)
    mask = Image.new("1", (W, H), 0)
    d = ImageDraw.Draw(mask)
    for pts in LAND.values():
        d.polygon([(round(MX(lo)), round(MY(la))) for lo, la in pts], fill=1)
    m, px = mask.load(), img.load()
    for y in range(H):
        for x in range(W):
            if not m[x, y]:
                continue
            edge = any(not (0 <= x + dx < W and 0 <= y + dy < H and m[x + dx, y + dy])
                       for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            south = y + 2 < H and not m[x, y + 2]  # shaded band on the south-facing shore
            px[x, y] = rgba("K" if edge and y > 0 and x not in (0, W - 1) else ("e" if south else "G"))
    for y in range(H):  # shallow-water ring around coasts
        for x in range(W):
            if not m[x, y] and any(0 <= x + dx < W and 0 <= y + dy < H and m[x + dx, y + dy]
                                   for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)):
                if px[x, y][:3] != rgba("K")[:3]:
                    px[x, y] = rgba("b")
    rnd = random.Random(4)
    for _ in range(40):  # little wave ticks out at sea
        x, y = rnd.randrange(4, W - 4), rnd.randrange(150, 290)
        if not any(m[x + i, y] for i in range(-3, 4)):
            for i in range(3):
                px[x + i, y] = rgba("b")
    return img


# ------------------------------------------------------------------ globe
CONTINENTS = ((-20, 35, 28), (10, -5, 22), (60, 40, 30), (110, -25, 18), (160, 20, 20), (-100, 10, 26), (-60, -30, 18))


def land_at(lon, lat):
    """Invented blob continents (not a real map): within angular radius of a few centres."""
    p1, l1 = math.radians(lat), math.radians(lon)
    for clon, clat, rad in CONTINENTS:
        p2, l2 = math.radians(clat), math.radians(clon)
        cosd = math.sin(p1) * math.sin(p2) + math.cos(p1) * math.cos(p2) * math.cos(l1 - l2)
        if cosd > math.cos(math.radians(rad + 6 * math.sin(3 * lon / 57 + lat / 23))):
            return True
    return False


def globe(offset, band=False, r=40):
    """Orthographic globe, meridians every 15 deg. offset shifts longitudes (eastward spin)."""
    s = 2 * r + 4
    img = canvas(s, s)
    px = img.load()
    c = r + 2
    for y in range(s):
        for x in range(s):
            dx, dy = (x - c) / r, (y - c) / r
            if dx * dx + dy * dy > 1:
                if (x - c) ** 2 + (y - c) ** 2 <= (r + 1) ** 2 and not band:
                    px[x, y] = rgba("K")
                continue
            lat = math.degrees(math.asin(-dy))
            lon = math.degrees(math.asin(max(-1, min(1, dx / max(1e-6, math.cos(math.radians(lat))))))) - offset
            if band:
                if 0 <= lon + offset < 15:
                    px[x, y] = rgba("y", 150)
                continue
            light = dx + dy * 0.6  # band-shaded: lit from upper-left
            key = ("G" if light < 0.2 else "e") if land_at(lon, lat) else ("b" if light < -0.4 else "B" if light < 0.45 else "N")
            px[x, y] = rgba(key)
    if band:
        return img
    for m in range(-180, 181, 15):  # meridians
        for py in range(s):
            dy = (py - c) / r
            if abs(dy) >= 1:
                continue
            lat = math.asin(-dy)
            lo = m + offset
            if abs(lo) > 60:  # skip crowded limb lines
                continue
            x = round(c + r * math.cos(lat) * math.sin(math.radians(lo)))
            if px[x, py][3] and px[x, py][:3] != rgba("K")[:3]:
                px[x, py] = rgba("c" if abs(lo) < 45 else "b")
    for py in (c,):  # equator
        for x in range(s):
            if px[x, py][3] and px[x, py][:3] != rgba("K")[:3]:
                px[x, py] = rgba("w")
    return img


# ------------------------------------------------------------------ props
def clock(h, m, r=14):
    s = 2 * r + 4
    img = canvas(s, s)
    c = r + 2
    disc(img, c, c, r, "H", outline="K")
    disc(img, c, c, r - 2, "K")
    disc(img, c, c, r - 3, "W")
    px = img.load()
    for i in range(12):
        a = math.radians(i * 30)
        rr = r - 5
        px[round(c + rr * math.sin(a)), round(c - rr * math.cos(a))] = rgba("K" if i % 3 == 0 else "w")
    d = ImageDraw.Draw(img)
    for ang, ln in (((h % 12 + m / 60) * 30, 6), (m * 6, 9)):
        a = math.radians(ang)
        d.line([c, c, round(c + ln * math.sin(a)), round(c - ln * math.cos(a))], fill=rgba("K"))
    px[c, c] = rgba("R")
    px[c - 3, c - r + 1] = px[c - 2, c - r + 1] = rgba("o")  # frame glint
    return img


def sun():
    img = canvas(40, 40)
    d = ImageDraw.Draw(img)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1), (-1, 1), (1, -1)):
        d.line([20 + dx * 14, 20 + dy * 14, 20 + dx * 18, 20 + dy * 18], fill=rgba("y"), width=2)
    disc(img, 20, 20, 11, "y", outline="o")
    disc(img, 17, 17, 5, "Y")
    return img


def sun_path(w=200, h=90):
    """Dotted arc of the sun's daily path; apex (due south, highest) at top centre."""
    img = canvas(w, h)
    px = img.load()
    for i in range(0, 181, 3):
        a = math.radians(i)
        x, y = round(w / 2 - (w / 2 - 2) * math.cos(a)), round(h - 2 - (h - 4) * math.sin(a))
        px[x, y] = rgba("W")
        px[x, y + 1] = rgba("w")
    return img


def dot_red():
    return from_ascii([".KKK.", "KRRRK", "KRWRK", "KRRRK", ".KKK."])


def arrow_r(w=24):
    rows = [
        "." * (w - 4) + "KK..",
        "K" * (w - 3) + "yK.",
        "K" + "y" * (w - 2) + "K",
        "K" * (w - 3) + "yK.",
        "." * (w - 4) + "KK..",
    ]
    return from_ascii(rows)


def arrow_lr(w=80):
    """Double-headed span arrow; tips sit exactly at x=0 and x=w-1."""
    mid = "K" + "W" * (w - 2) + "K"
    rows = [
        "..KK" + "." * (w - 8) + "KK..",
        ".KWK" + "K" * (w - 8) + "KWK.",
        mid,
        ".KWK" + "K" * (w - 8) + "KWK.",
        "..KK" + "." * (w - 8) + "KK..",
    ]
    return from_ascii(rows)


def plate(w, h, fill="d", border="W"):
    img = canvas(w, h)
    px = img.load()
    rect(px, 0, 0, w - 1, h - 1, "K")
    rect(px, 1, 1, w - 2, h - 2, border)
    rect(px, 2, 2, w - 3, h - 3, fill)
    for x in range(2, w - 2):  # bottom inner shade band
        px[x, h - 3] = rgba({"d": "K", "y": "o", "N": "K"}.get(fill, "g"))
    for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        px[p] = (0, 0, 0, 0)
    return img


def tz_bands(n=7, bw=14, h=110):
    """Vertical 1-hour time-zone stripes; middle stripe is the highlighted one."""
    img = canvas(n * bw + 2, h + 2)
    px = img.load()
    rect(px, 0, 0, n * bw + 1, h + 1, "K")
    for i in range(n):
        k = "y" if i == n // 2 else ("b" if i % 2 else "B")
        for y in range(1, h + 1):
            for x in range(1 + i * bw, 1 + (i + 1) * bw):
                px[x, y] = rgba(k, 255 if k == "y" else 170)
        if i:
            for y in range(1, h + 1):
                px[1 + i * bw, y] = rgba("K")
    return img


def doc():
    return from_ascii([
        "KKKKKKKKKKKKK...",
        "KWWWWWWWWWWWWK..",
        "KWWWWWWWWWWWWWK.",
        "KWKKKKKKKKWWWWWK",
        "KWWWWWWWWWWWWWWK",
        "KWKKKKKKKKKKKWwK",
        "KWWWWWWWWWWWWWwK",
        "KWKKKKKKKKKKWWwK",
        "KWWWWWWWWWWWWWwK",
        "KWKKKKKKKKKKKWwK",
        "KWWWWWWWWWWWWWwK",
        "KWKKKKKKKWWWWWwK",
        "KWWWWWWWWWWWWWwK",
        "KWWWWWWWWWRRRWwK",
        "KWWWWWWWWRWWWRwK",
        "KWWWWWWWWRWRWRwK",
        "KWWWWWWWWRWWWRwK",
        "KWWWWWWWWWRRRWwK",
        "KwwwwwwwwwwwwwwK",
        "KKKKKKKKKKKKKKKK",
    ])  # paper with text lines and a red ring seal (no cross); no flags or emblems


if __name__ == "__main__":
    out = {
        "bg_night.png": bg_night(), "bg_space.png": bg_space(), "bg_seoul.png": bg_seoul(), "bg_map.png": bg_map(),
        "globe_0.png": globe(0), "globe_1.png": globe(5), "globe_2.png": globe(10), "globe_band.png": globe(0, band=True),
        "clock_0900.png": clock(9, 0), "clock_0905.png": clock(9, 5), "clock_0830.png": clock(8, 30),
        "clock_1230.png": clock(12, 30),
        "sun.png": sun(), "sun_path.png": sun_path(), "dot_red.png": dot_red(),
        "arrow_r.png": arrow_r(), "arrow_lr.png": arrow_lr(),
        "plate.png": plate(56, 18), "cell_off.png": plate(58, 24, "N", "g"), "cell_on.png": plate(58, 24, "y", "W"),
        "tz_bands.png": tz_bands(), "doc.png": doc(),
    }
    for name, img in out.items():
        save(img, A / name)
    print("\n".join(f"{n} {i.size[0]}x{i.size[1]}" for n, i in out.items()))
