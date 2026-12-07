"""Episode thumbnail (Shorts / Reels cover): thumbnail.json -> thumbnail.png (1080x1920).

thumbnail.json (in public/episodes/<slug>/):
{
  "bg": "assets/bg_hall.png",            # 270x480 image, or ["N", "c"] for a banded palette gradient
  "dim": 0,                                # optional 0-255 navy overlay to make the title pop
  "sprites": [                             # drawn in order; "brand/..." = public/brand, else episode folder
    {"src": "brand/hero_cheer.png", "x": 135, "y": 330, "scale": 4}   # x, y = sprite centre (logical px)
  ],
  "title": ["인권의 날은", "왜 12월 10일?"],   # 1-3 lines, ~9 chars each
  "highlight": ["12월 10일"],              # substrings drawn in brand yellow; rest white
  "title_y": 80,                            # top of the first line (logical px)
  "size": 24                                # 24 or 36 (multiples of 12 stay crisp)
}
The title must sit inside the 3:4 centre crop (logical y 60..420) that Instagram's grid and
YouTube's Shorts shelf show, with an 8px side margin; the build fails otherwise.

Usage: python tools/thumbnail.py <slug>   |   python tools/thumbnail.py --selftest
"""
import json
import sys
import tempfile
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import pixel  # noqa: E402
from pixel import W, H, rgba, vgradient, font, text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCALE = 4
CROP = (60, 420)  # 3:4 centre crop in logical px
MARGIN = 8


def load(src, ep):
    p = ROOT / "public" / src if src.startswith("brand/") else ep / src
    return Image.open(p).convert("RGBA")


def title_line(img, y, line, highlight, size):
    """Centre one line, colouring highlighted substrings yellow. Returns the line bbox."""
    segs, rest = [], line
    while rest:  # split into (text, colour) segments
        hits = [(rest.find(h), h) for h in highlight if h and rest.find(h) >= 0]
        if not hits:
            segs.append((rest, "W"))
            break
        i, h = min(hits)
        if i:
            segs.append((rest[:i], "W"))
        segs.append((h, "y"))
        rest = rest[i + len(h):]
    f = font(size)
    x = round(W / 2 - f.getlength(line) / 2)
    box = None
    for s, c in segs:
        b = text(img, (x, y), s, size, c)
        box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
        x += f.getlength(s)
    return box


def render(spec, ep):
    bg = spec.get("bg", ["N", "c"])
    img = vgradient(pixel.canvas(), *bg) if isinstance(bg, list) else load(bg, ep)
    assert img.size == (W, H), f"bg must be {W}x{H}, got {img.size}"
    if spec.get("dim"):
        img.alpha_composite(Image.new("RGBA", (W, H), rgba("K", spec["dim"])))
    for s in spec.get("sprites", []):
        sp = load(s["src"], ep)
        k = int(s.get("scale", 1))
        sp = sp.resize((sp.width * k, sp.height * k), Image.NEAREST)
        img.alpha_composite(sp, (round(s["x"] - sp.width / 2), round(s["y"] - sp.height / 2)))
    size, y = spec.get("size", 24), spec.get("title_y", 80)
    lines = spec["title"]
    assert 1 <= len(lines) <= 3, "title: 1-3 lines"
    for line in lines:
        l, t, r, b = title_line(img, y, line, spec.get("highlight", []), size)
        assert MARGIN <= l and r <= W - MARGIN, f"title line too wide: {line!r} spans x {l}..{r}"
        assert CROP[0] <= t and b <= CROP[1], f"title line outside 3:4 crop: {line!r} spans y {t}..{b}"
        y = b + size // 3
    return img.convert("RGB").resize((W * SCALE, H * SCALE), Image.NEAREST)


def build(ep):
    spec = json.loads((ep / "thumbnail.json").read_text(encoding="utf-8"))
    out = ep / "thumbnail.png"
    render(spec, ep).save(out, optimize=True)
    kb = out.stat().st_size // 1024
    assert kb < 2048, f"{out} is {kb}KB; YouTube allows < 2MB"
    print(f"thumbnail: {out} (1080x1920, {kb}KB)")
    return out


def selftest():
    with tempfile.TemporaryDirectory() as d:
        ep = Path(d)
        spec = {"sprites": [{"src": "brand/hero_cheer.png", "x": 135, "y": 300, "scale": 4}],
                "title": ["인권의 날은", "왜 12월 10일?"], "highlight": ["12월 10일"]}
        (ep / "thumbnail.json").write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
        im = Image.open(build(ep))
        assert im.size == (1080, 1920)
        assert rgba("y")[:3] in {c for _, c in im.getcolors(1 << 16)}, "highlight colour missing"
        for bad in ({"title_y": 10}, {"title": ["가나다라마바사아자차카"]}):
            try:
                render({**spec, **bad}, ep)
            except AssertionError:
                continue
            raise AssertionError(f"accepted bad spec {bad}")
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) == 2:
        build(ROOT / "public" / "episodes" / sys.argv[1])
    else:
        sys.exit(__doc__)
