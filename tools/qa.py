"""Technical QA of a rendered episode -> public/episodes/<slug>/qa/qa.json + stills.
Usage: python tools/qa.py <slug>
Checks: container/codec/resolution/fps/duration, audio presence + loudness, narration
present at every line start (sync), subtitle/timeline consistency, and assets on disk."""
import json
import re
import subprocess

import numpy as np
import sys
import wave

from common import (render_path, FFMPEG, FPS, WIDTH, HEIGHT, MIN_S, MAX_S, PUBLIC, RENDERS, ENDING_LINE,
                    ep_dir, probe, read_json, write_json)


def check(results, name, ok, detail):
    results.append({"check": name, "pass": bool(ok), "detail": detail})


def ffmpeg_filter(path, af):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:  # a failed analysis must never read as "no problems found"
        raise SystemExit(f"ffmpeg analysis failed ({af}):\n{r.stderr[-800:]}")
    return r.stderr


ENV_HZ = 100  # envelope resolution (10 ms)


def pcm16k(path, tmpdir):
    tmp = tmpdir / "_tmp16k.wav"  # bundled ffmpeg has no raw-PCM muxer, so go through a wav file
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", str(tmp)], check=True)
    with wave.open(str(tmp)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)
    tmp.unlink()
    return x


def envelope(x):
    hop = 16000 // ENV_HZ
    n = len(x) // hop
    return np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(axis=1))


def locate(mix, clip, expected_s, search_s=0.5):
    """Best lag (s) of clip around expected_s in mix, and its normalized correlation."""
    c = clip - clip.mean()
    best = (0.0, -1.0)
    e = int(round(expected_s * ENV_HZ))
    for d in range(-int(search_s * ENV_HZ), int(search_s * ENV_HZ) + 1):
        s = e + d
        if s < 0 or s + len(c) > len(mix):
            continue
        m = mix[s:s + len(c)] - mix[s:s + len(c)].mean()
        r = float((m * c).sum() / (np.linalg.norm(m) * np.linalg.norm(c) + 1e-9))
        if r > best[1]:
            best = (d / ENV_HZ, r)
    return best


def selftest():
    rng = np.random.default_rng(0)
    clip = np.abs(rng.normal(size=150)) * np.repeat(rng.integers(0, 2, 15), 10)  # bursty "speech"
    mix = np.abs(rng.normal(size=1000)) * 0.1
    mix[400:550] += clip
    lag, r = locate(mix, clip, 3.8)          # true start 4.0 s
    assert abs(lag - 0.2) < 1e-9 and r > 0.9, (lag, r)
    lag, r = locate(np.abs(rng.normal(size=1000)) * 0.1, clip, 4.0)  # clip absent
    assert r < 0.6, r
    print("qa selftest OK")


def main(slug):
    ep = ep_dir(slug)
    mp4 = render_path(slug)
    tl = read_json(ep / "timeline.json")
    res = []
    if not mp4.exists():
        raise SystemExit(f"render not found: {mp4}")

    info = probe(mp4)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), {})
    dur = float(info["format"]["duration"])
    num, den = map(int, v.get("r_frame_rate", "0/1").split("/"))
    check(res, "container mp4", "mp4" in info["format"]["format_name"], info["format"]["format_name"])
    check(res, "video codec h264", v.get("codec_name") == "h264", v.get("codec_name"))
    check(res, "audio codec aac", a.get("codec_name") == "aac", a.get("codec_name"))
    check(res, "resolution 1080x1920", (v.get("width"), v.get("height")) == (WIDTH, HEIGHT), f"{v.get('width')}x{v.get('height')}")
    check(res, "fps 30", den and abs(num / den - FPS) < 0.01, v.get("r_frame_rate"))
    check(res, f"duration {MIN_S}-{MAX_S}s", MIN_S <= dur <= MAX_S, f"{dur:.2f}s")
    check(res, "pixel format yuv420p", v.get("pix_fmt") == "yuv420p", v.get("pix_fmt"))

    # Loudness (Shorts/Reels normalize near -14 LUFS; accept -18..-11, true peak <= -1 dBTP)
    ln = ffmpeg_filter(mp4, "loudnorm=print_format=json")
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", ln, re.S)
    lj = json.loads(m.group(0)) if m else {}
    lufs, tp = float(lj.get("input_i", "nan")), float(lj.get("input_tp", "nan"))
    check(res, "loudness -18..-11 LUFS", -18 <= lufs <= -11, f"{lufs} LUFS")
    check(res, "true peak <= -1 dBTP", tp <= -1.0, f"{tp} dBTP")

    # Sync: locate each narration clip inside the final mix by envelope cross-correlation.
    qdir = ep / "qa"
    qdir.mkdir(exist_ok=True)
    mix = envelope(pcm16k(mp4, qdir))
    bad, worst = [], 0.0
    for l in tl["lines"]:
        clip = envelope(pcm16k(PUBLIC / l["audio"], qdir))
        lag, corr = locate(mix, clip, l["from"] / FPS)
        worst = max(worst, abs(lag))
        if abs(lag) > 1 / FPS or corr < 0.6:  # > 1 frame off, or clip not found in the mix
            bad.append(f"{l['text'][:10]}(lag {lag * 1000:+.0f}ms, r={corr:.2f})")
    check(res, "narration sync <= 1 frame (envelope xcorr)", not bad,
          f"off: {bad}" if bad else f"worst lag {worst * 1000:.0f}ms over {len(tl['lines'])} lines")

    frames = round(dur * FPS)
    check(res, "frame count matches timeline", abs(frames - tl["durationInFrames"]) <= 1, f"{frames} vs {tl['durationInFrames']}")
    overlap = [i for i in range(1, len(tl["lines"])) if tl["lines"][i]["from"] < tl["lines"][i - 1]["from"] + tl["lines"][i - 1]["speechDur"]]
    check(res, "no overlapping narration", not overlap, f"overlaps at {overlap}" if overlap else "OK")
    check(res, "fixed ending line", tl["lines"][-1]["text"] == ENDING_LINE, tl["lines"][-1]["text"])
    srt = (ep / "subtitles.srt").read_text(encoding="utf-8")
    check(res, "srt cue count = lines", srt.count(" --> ") == len(tl["lines"]), f"{srt.count(' --> ')} cues")
    missing = [p for s in tl["scenes"] for p in [s["bg"]] + [o.get("src") for o in s["objects"]] if p and not (PUBLIC / p).exists()]
    check(res, "all assets exist", not missing, missing or "OK")

    # Stills: middle of every scene + ending, for visual review
    qdir = ep / "qa"
    qdir.mkdir(exist_ok=True)
    stills = []
    for s in tl["scenes"]:
        last = max(l["from"] for l in tl["lines"] if l["scene"] == s["id"])  # after the last line's visuals land
        t = min(last / FPS + 2.0, (s["from"] + s["dur"] - 3) / FPS)
        out = qdir / f"{s['id']}.png"
        subprocess.run([FFMPEG, "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", str(out)], check=True)
        stills.append(out.name)

    passed = all(r["pass"] for r in res)
    write_json(qdir / "qa.json", {"video": str(mp4.relative_to(RENDERS.parent)), "pass": passed, "checks": res, "stills": stills})
    for r in res:
        print(("PASS " if r["pass"] else "FAIL ") + f"{r['check']:40s} {r['detail']}")
    print("TECH QA:", "PASS" if passed else "FAIL")
    return passed


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        sys.exit(selftest())
    sys.exit(0 if main(sys.argv[1]) else 1)
