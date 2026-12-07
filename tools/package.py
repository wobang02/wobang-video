"""Gather one episode's upload files into uploads/NN-<slug>/ (video, thumbnail, YouTube and Instagram copy).
NN is the episode's production number: an existing NN-<slug> folder is reused, a new episode gets max+1.
Usage: python tools/package.py <slug>   -> exits 1 and lists anything missing."""
import re
import shutil
import sys
from pathlib import Path

from common import ROOT, render_path


def upload_dir(slug, root=None):
    root = root or ROOT / "uploads"
    root.mkdir(parents=True, exist_ok=True)
    nums = {}
    for p in root.iterdir():
        m = re.fullmatch(r"(\d+)-(.+)", p.name)
        if p.is_dir() and m:
            nums[m.group(2)] = int(m.group(1))
    n = nums.get(slug, max(nums.values(), default=0) + 1)
    return root / f"{n:02d}-{slug}"


def number_render(slug, name, root=None):
    """Rename renders/<slug>.mp4 to renders/<name>.mp4 (name = NN-<slug>, same NN as uploads)."""
    root = root or ROOT / "renders"
    cur, dst = render_path(slug, root), root / f"{name}.mp4"
    if cur.exists() and cur != dst:
        cur.replace(dst)
    return dst


def package(slug):
    ep = ROOT / "public" / "episodes" / slug
    out = upload_dir(slug)
    video = number_render(slug, out.name)
    files = {  # name in upload folder: source
        f"{out.name}.mp4": video,
        "thumbnail.png": ep / "thumbnail.png",
        "youtube.md": ep / "youtube.md",        # titles, description, sources, hashtags, pinned comment
        "instagram.md": ep / "instagram.md",    # Reels caption, hashtags, pinned comment
    }
    out.mkdir(parents=True, exist_ok=True)
    missing = []
    for name, src in files.items():
        if src.exists():
            shutil.copy2(src, out / name)
        else:
            missing.append(str(src.relative_to(ROOT)))
    print(f"upload folder: {out}")
    for p in sorted(out.iterdir()):
        print(f"  {p.name}")
    if missing:
        print("MISSING:", *missing, sep="\n  ")
    return not missing


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        assert upload_dir("a", root).name == "01-a"
        (root / "01-a").mkdir()
        (root / "02-b").mkdir()
        assert upload_dir("a", root).name == "01-a"   # existing number reused
        assert upload_dir("c", root).name == "03-c"   # new episode gets the next number
        (root / "notes").mkdir()                       # unnumbered folders are ignored
        assert upload_dir("d", root).name == "03-d"
        r = root / "renders"
        r.mkdir()
        (r / "x.mp4").write_bytes(b"v")
        (r / "01-a-x.mp4").write_bytes(b"other")      # a different slug ending in -x is not ours
        assert number_render("x", "04-x", r) == r / "04-x.mp4" and (r / "04-x.mp4").read_bytes() == b"v"
        assert render_path("x", r) == r / "04-x.mp4"  # produce/qa find the numbered file
        assert number_render("x", "04-x", r).exists()  # re-packaging is a no-op
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        sys.exit(0)
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(0 if package(sys.argv[1]) else 1)
