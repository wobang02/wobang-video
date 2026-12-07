"""Paths, fixed video spec, and ffmpeg helpers shared by the pipeline tools."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
RENDERS = ROOT / "renders"
_BIN = ROOT / "node_modules" / "@remotion" / "compositor-win32-x64-msvc"  # ffmpeg bundled with Remotion
FFMPEG, FFPROBE = str(_BIN / "ffmpeg.exe"), str(_BIN / "ffprobe.exe")


def render_path(slug, root=None):
    """renders/NN-<slug>.mp4 once package.py has numbered it, else renders/<slug>.mp4."""
    import re
    root = root or RENDERS
    pat = re.compile(r"\d+-" + re.escape(slug) + r"\.mp4")
    numbered = [p for p in root.glob(f"*-{slug}.mp4") if pat.fullmatch(p.name)] if root.exists() else []
    return numbered[0] if numbered else root / f"{slug}.mp4"

# Fixed channel spec (brand/STYLE_GUIDE.md)
FPS, WIDTH, HEIGHT = 30, 1080, 1920
MIN_S, MAX_S = 45.0, 55.0
# (scene id, target start s, target end s) — fixed storytelling structure
STRUCTURE = [("hook", 0, 3), ("basics", 3, 10), ("twist", 10, 18),
             ("explain", 18, 38), ("answer", 38, 46), ("ending", 46, 50)]
ENDING_LINE = "오늘도 교과서 너머로!"
VOICE = "ko-KR-SunHiNeural"  # brand voice — never change per episode
VOICE_RATE = "+12%"


def ep_dir(slug):
    d = PUBLIC / "episodes" / slug
    if not d.is_dir():
        raise SystemExit(f"episode folder not found: {d}")
    return d


def read_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def write_json(p, data):
    Path(p).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def probe(path):
    out = subprocess.run([FFPROBE, "-v", "error", "-print_format", "json", "-show_format",
                          "-show_streams", str(path)], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def duration(path):
    return float(probe(path)["format"]["duration"])
