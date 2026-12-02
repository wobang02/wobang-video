"""Merge script.json + audio/voice.json + scenes.json -> timeline.json (+ subtitles.srt).
Usage: python tools/timeline.py <slug>      |  python tools/timeline.py --selftest

Scene windows follow STRUCTURE; a scene stretches to its target window and grows
(pushing later scenes) only when its measured narration needs more time."""
import sys

from common import FPS, STRUCTURE, ENDING_LINE, MIN_S, MAX_S, ep_dir, read_json, write_json

LEAD, GAP, TAIL = 0.35, 0.25, 0.45   # seconds: before first line, between lines, after last
HOOK_LEAD = 0.1                      # the hook question starts immediately
ENDING_LEAD = 1.0                    # let the KNOWLEDGE +1 power-up jingle finish first
ENDING_MIN = 4.0
ROW_EM, MAX_ROWS = 15.0, 2           # dialogue box fits ~15 Korean chars per row


def text_em(s):
    """Rough rendered width in em (Hangul ~1em, latin/digits ~0.6, space/punct ~0.3)."""
    w = 0.0
    for ch in s:
        if "가" <= ch <= "힣":
            w += 1.0
        elif ch.isalnum():
            w += 0.6
        else:
            w += 0.3
    return w


def check_fits(text):
    rows = text.split("\n")
    if len(rows) > MAX_ROWS:
        return False
    if len(rows) == 2:
        return all(text_em(r) <= ROW_EM for r in rows)
    return text_em(text) <= ROW_EM * MAX_ROWS * 0.9  # word-wrap slack


def plan(speech):
    """speech: {scene: [sec, ...]} -> [(scene, start, end, [line_starts])] in seconds."""
    out, t = [], 0.0
    for scene, s0, s1 in STRUCTURE:
        lead = {"hook": HOOK_LEAD, "ending": ENDING_LEAD}.get(scene, LEAD)
        durs = speech[scene]
        natural = lead + sum(durs) + GAP * (len(durs) - 1) + TAIL
        if scene == "ending":
            natural = max(natural, ENDING_MIN)
        start = t
        end = max(start + natural, s1)
        starts, c = [], start + lead
        for d in durs:
            starts.append(c)
            c += d + GAP
        out.append((scene, start, end, starts))
        t = end
    return out


def f(sec):
    return int(round(sec * FPS))


def srt_time(sec):
    ms = int(round(sec * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def asset(slug, src):
    return src if src.startswith("brand/") else f"episodes/{slug}/{src}"


def main(slug):
    ep = ep_dir(slug)
    script, voice, visuals = (read_json(ep / n) for n in ("script.json", "audio/voice.json", "scenes.json"))
    errors, warnings = [], []

    speech = {}
    for scene, _, _ in STRUCTURE:
        lines = script["scenes"].get(scene) or []
        if not lines:
            errors.append(f"scene '{scene}' has no lines")
        for i, ln in enumerate(lines):
            if not check_fits(ln["text"]):
                errors.append(f"{scene}[{i}] subtitle exceeds 2 rows: {ln['text']!r}")
            for w in ln.get("hl", []):
                if w not in ln["text"]:
                    errors.append(f"{scene}[{i}] highlight {w!r} not in text")
            clip = voice["clips"].get(f"{scene}_{i}")
            if not clip or clip["say"] != ln.get("say", ln["text"]).replace("\n", " "):
                errors.append(f"{scene}[{i}] audio missing or stale — run tools/tts.py")
        speech[scene] = [voice["clips"].get(f"{scene}_{i}", {}).get("sec", 0) for i in range(len(lines))]
    end_lines = script["scenes"].get("ending", [])
    if not end_lines or end_lines[-1]["text"] != ENDING_LINE:
        errors.append(f"ending must finish with the fixed line {ENDING_LINE!r}")
    if errors:
        raise SystemExit("TIMELINE ERRORS:\n  " + "\n  ".join(errors))

    planned = plan(speech)
    total = planned[-1][2]
    if not MIN_S <= total <= MAX_S:
        raise SystemExit(f"TIMELINE ERROR: total {total:.1f}s outside {MIN_S}-{MAX_S}s — ask writer to trim/extend")

    scenes_out, lines_out, srt = [], [], []
    for (scene, start, end, starts), (_, s0, s1) in zip(planned, STRUCTURE):
        if abs(start - s0) > 1.5 or abs(end - s1) > 1.5:
            warnings.append(f"{scene}: {start:.1f}-{end:.1f}s vs target {s0}-{s1}s")
        v = visuals.get(scene, {})
        sf, dur = f(start), f(end) - f(start)
        line_rel = [f(s) - sf for s in starts]

        def at(k):
            if "line" in k:
                return line_rel[k["line"]] + f(k.get("off", 0))
            return int(round(k.get("t", 0) * dur))

        objs = []
        for o in v.get("objects", []):
            o = dict(o)
            if "src" in o:
                o["src"] = asset(slug, o["src"])
            o["keys"] = sorted(({**{x: y for x, y in k.items() if x not in ("t", "line", "off")}, "f": at(k)}
                                for k in o.get("keys", [])), key=lambda k: k["f"])
            objs.append(o)
        sfx = [{"src": asset(slug, s["src"]), "from": sf + at(s), "volume": s.get("volume", 0.5)}
               for s in v.get("sfx", [])]
        scenes_out.append({"id": scene, "from": sf, "dur": dur,
                           "bg": asset(slug, v["bg"]) if v.get("bg") else None,
                           "objects": objs, "sfx": sfx})
        for i, ln in enumerate(script["scenes"][scene]):
            a = starts[i]
            b = starts[i + 1] if i + 1 < len(starts) else end - 0.1
            clip = voice["clips"][f"{scene}_{i}"]
            lines_out.append({"scene": scene, "from": f(a), "dur": f(b) - f(a), "text": ln["text"],
                              "hl": ln.get("hl", []), "audio": f"episodes/{slug}/audio/{clip['file']}",
                              "speechDur": f(clip["sec"])})
            srt.append(f"{len(srt) + 1}\n{srt_time(a)} --> {srt_time(b)}\n{ln['text']}\n")

    timeline = {"episode": slug, "fps": FPS, "durationInFrames": f(total),
                "knowledge": script["knowledge"], "topic": script["topic"],
                "scenes": scenes_out, "lines": lines_out}
    write_json(ep / "timeline.json", timeline)
    (ep / "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    print(f"timeline: {total:.2f}s ({f(total)} frames), {len(lines_out)} lines")
    for scene, start, end, _ in planned:
        print(f"  {scene:8s} {start:5.2f} - {end:5.2f}s")
    for w in warnings:
        print("  WARN", w)


def selftest():
    short = {s: [1.0] for s, _, _ in STRUCTURE}
    p = plan(short)
    assert [round(x[2], 2) for x in p] == [3, 10, 18, 38, 46, 50], p     # stretches to targets
    long = {**short, "explain": [8.0, 8.0, 8.0]}                         # 25.6s of explain
    p = plan(long)
    assert p[3][2] > 38 and p[4][1] == p[3][2], p                         # pushes later scenes
    assert p[3][3][1] == p[3][3][0] + 8.0 + GAP
    assert check_fits("달은 밤에만\n뜨는 게 아니야") and not check_fits("가" * 40)
    assert srt_time(61.5) == "00:01:01,500"
    print("timeline selftest OK")


if __name__ == "__main__":
    selftest() if sys.argv[1] == "--selftest" else main(sys.argv[1])
