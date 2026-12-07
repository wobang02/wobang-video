"""Deterministic production steps after research/script/art/scenes exist.
Usage: python tools/produce.py <slug> [--from tts|timeline|render|qa]
  tts -> timeline -> render (Remotion, H.264/AAC) -> qa"""
import subprocess
import sys

import qa
import timeline
import tts
from common import ROOT, RENDERS, ep_dir, render_path

STEPS = ["tts", "timeline", "render", "qa"]


def render(slug):
    RENDERS.mkdir(exist_ok=True)
    out = render_path(slug)
    cmd = ["npx", "remotion", "render", "src/index.ts", "Short", str(out),
           f"--props=public/episodes/{slug}/timeline.json", "--codec=h264", "--audio-codec=aac", "--pixel-format=yuv420p", "--image-format=png",
           "--crf=18", "--overwrite", "--log=error"]
    subprocess.run(cmd, cwd=ROOT, check=True, shell=sys.platform == "win32")
    print("rendered", out)


def main(slug, start="tts"):
    ep_dir(slug)
    for step in STEPS[STEPS.index(start):]:
        print(f"== {step}")
        if step == "tts": tts.main(slug)
        elif step == "timeline": timeline.main(slug)
        elif step == "render": render(slug)
        elif step == "qa": return qa.main(slug)


if __name__ == "__main__":
    args = sys.argv[1:]
    start = args[args.index("--from") + 1] if "--from" in args else "tts"
    sys.exit(0 if main(args[0], start) else 1)
