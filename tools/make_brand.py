"""Build shared brand assets into public/brand (hero sprites, icons, fonts, audio).
Idempotent: existing files are kept unless --force is given."""
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import pixel  # noqa: E402
import chiptune  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "public" / "brand"
FORCE = "--force" in sys.argv
FONTS = {  # both SIL Open Font License 1.1
    "Galmuri11-Bold.woff2": "https://cdn.jsdelivr.net/npm/galmuri@2.40.3/dist/Galmuri11-Bold.woff2",
    "Pretendard-ExtraBold.woff2": "https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/woff2/Pretendard-ExtraBold.woff2",
}


def want(p):
    return FORCE or not p.exists()


for pose, rows in pixel.HERO.items():
    p = BRAND / f"hero_{pose}.png"
    if want(p): pixel.save(pixel.from_ascii(rows), p)
for name, rows in pixel.ICONS.items():
    p = BRAND / f"icon_{name}.png"
    if want(p): pixel.save(pixel.from_ascii(rows), p)

for fname, url in FONTS.items():
    p = BRAND / "fonts" / fname
    if want(p):
        p.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, p)

if want(BRAND / "audio" / "bgm.wav"):
    chiptune.write_wav(BRAND / "audio" / "bgm.wav", chiptune.bgm())
    for name in ("blip", "whoosh", "ding", "powerup"):
        chiptune.write_wav(BRAND / "audio" / f"{name}.wav", getattr(chiptune, f"sfx_{name}")())

print("brand assets:", sorted(str(p.relative_to(BRAND)) for p in BRAND.rglob("*") if p.is_file()))
