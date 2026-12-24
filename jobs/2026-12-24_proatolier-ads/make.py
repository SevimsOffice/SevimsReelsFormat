#!/usr/bin/env python3
"""Pro Atolier: one source film -> 3 ads + 3 reels (HyperFrames projects).

Usage: python3 make.py [cut_name ...]
For each cut: ffmpeg cuts the shots into reel/<cut>/assets/base.mp4 (+ a held last frame under
the CTA card), takes the music from the source, and writes index.html with the Turkish overlays.
Render: npx hyperframes render reel/<cut> -o out/<cut>.raw.mp4, then engine/finish.sh.
"""
import html, json, subprocess, sys
from pathlib import Path

JOB = Path(__file__).resolve().parent
REPO = JOB.parents[1]
SPEC = json.loads((JOB / "cuts.json").read_text())
SRC = JOB / SPEC["source"]
G = (25.46, 31.66)  # screen-recording section with English step labels to cover
BG = "rgb(17,17,12)"
GOLD = "#D4AE73"


def run(*a):
    subprocess.run(a, check=True)


def r3(x):
    return round(x + 1e-9, 3)


def build(name, cut):
    out = JOB / "reel" / name
    (out / "assets").mkdir(parents=True, exist_ok=True)
    shots = cut["shots"]
    starts, t = [], 0.0
    for a, b in shots:
        starts.append(r3(t))
        t += b - a
    body = r3(t)
    cta = next(o for o in cut["overlays"] if o["kind"] == "cta")
    cta_d = cta["d"]
    D = r3(body + cta_d)

    # base video: concat shots, hold last frame under the CTA card
    parts = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1[v{i}];" for i, (a, b) in enumerate(shots))
    fc = parts + "".join(f"[v{i}]" for i in range(len(shots))) + f"concat=n={len(shots)}:v=1:a=0,tpad=stop_mode=clone:stop_duration={cta_d}[v]"
    run("ffmpeg", "-loglevel", "error", "-y", "-i", str(SRC), "-filter_complex", fc, "-map", "[v]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(out / "assets" / "base.mp4"))
    run("ffmpeg", "-loglevel", "error", "-y", "-i", str(SRC), "-t", str(D), "-vn",
        "-af", f"afade=t=in:st=0:d=0.15,afade=t=out:st={max(0, D - 1.0)}:d=1.0", "-ar", "48000", "-ac", "2", str(out / "assets" / "music.wav"))
    (out / "assets" / "sfx").mkdir(exist_ok=True)
    ding = out / "assets" / "sfx" / "ding.wav"
    if not ding.exists():
        run("ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "sine=f=1568:d=0.5:r=48000", "-f", "lavfi", "-i", "sine=f=2349:d=0.5:r=48000",
            "-filter_complex", "[0][1]amix=inputs=2:normalize=0,afade=t=out:st=0:d=0.5:curve=exp,volume=0.6", "-ac", "2", str(ding))
    fonts = out / "assets" / "fonts"
    if not fonts.exists():
        run("cp", "-r", str(REPO / "engine/assets/fonts/barlow-condensed"), str(fonts))

    # screen shots (G) -> masks over the English labels
    gshots = [(starts[i], r3(b - a)) for i, (a, b) in enumerate(shots) if a >= G[0] - 0.05 and b <= G[1] + 0.05]
    els, js = [], []
    k = 0

    def clip(i, t0, d, inner, cls, z=6, extra=""):
        d = r3(min(d, body - t0)) if cls != "cta" else d
        els.append(f'<div id="o{i}" class="clip {cls}" data-start="{r3(t0)}" data-duration="{d}" data-track-index="{2 + (i % 3)}" style="z-index:{z}{extra}">{inner}</div>')
        js.append(f'tl.fromTo("#o{i} .in", {{opacity: 0, y: 36}}, {{opacity: 1, y: 0, duration: 0.32, ease: "power3.out", stagger: 0.08}}, {r3(t0)});')
        if d > 0.7 and cls != "cta":
            js.append(f'tl.to("#o{i} .in", {{opacity: 0, duration: 0.16, ease: "power2.in"}}, {r3(t0 + d - 0.16)});')

    def overlap(o, s, d):
        return o["t"] < s + d - 0.05 and o["t"] + o["d"] > s + 0.05

    def ov(o, s, d):
        return min(o["t"] + o["d"], s + d) - max(o["t"], s)

    def best(o):
        return max(gshots, key=lambda g: ov(o, *g)) if gshots and ov(o, *max(gshots, key=lambda g: ov(o, *g))) > 0.05 else None

    for s, d in gshots:
        hits = [o for o in cut["overlays"] if o["kind"] in ("step", "vs") and (best(o) == (s, d) if o["kind"] == "step" else overlap(o, s, d))]
        pieces = [(max(s, o["t"]), min(s + d, o["t"] + o["d"]), o) for o in hits] or [(s, s + d, None)]
        pieces[0] = (s, pieces[0][1], pieces[0][2])
        pieces[-1] = (pieces[-1][0], s + d, pieces[-1][2])
        for a, b, o in pieces:
            if o and o["kind"] == "step":
                inner = f'<div class="in st-n">ADIM {o["n"]}</div><div class="in st-t">{html.escape(o["text"])}</div>'
            elif o:
                inner = f'<div class="in st-n">{html.escape(o["tag"])}</div><div class="in st-t">{html.escape(o["text"])}</div>'
            else:
                inner = ""
            clip(k, a, r3(b - a), inner, "mask", 7)
            k += 1

    for o in cut["overlays"]:
        kind = o["kind"]
        if kind == "step" or (kind == "vs" and o.get("screen")):
            continue
        if kind == "cta":
            inner = (f'<div class="in cta-brand">PRO ATOLIER</div><div class="in cta-rule"></div>'
                     f'<div class="in cta-h">{html.escape(o["head"])}</div><div class="in cta-s">{html.escape(o["sub"])}</div>'
                     f'<div class="in cta-url">proatolier.com</div>')
            clip(k, body, cta_d, inner, "cta", 9)
        elif kind == "bubble":
            inner = (f'<div class="in bub"><div class="bub-h"><span class="bub-ic">✉</span>{html.escape(o["from"])}<span class="bub-tm">şimdi</span></div>'
                     f'<div class="bub-t">{html.escape(o["text"])}</div></div>')
            clip(k, o["t"], o["d"], inner, "bubw", 8)
        elif kind == "vs":
            inner = f'<div class="in vs-tag">{html.escape(o["tag"])}</div><div class="in ti">{html.escape(o["text"])}</div>'
            clip(k, o["t"], o["d"], inner, "title", 6)
        else:
            acc = f'<div class="in ti acc">{html.escape(o["acc"])}</div>' if o.get("acc") else ""
            inner = f'<div class="in ti">{html.escape(o["text"])}</div>{acc}'
            clip(k, o["t"], o["d"], inner, "title", 6, f';top:{o["y"]}px' if o.get("y") else "")
        k += 1

    sfx = "".join(
        f'<audio id="sfx{i}" src="assets/sfx/{n}.wav" data-start="{t0}" data-duration="0.5" data-volume="0.8" data-track-index="7"></audio>'
        for i, (t0, n) in enumerate(cut.get("sfx", [])))

    page = f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<!-- GENERATED by jobs/2026-12-24_proatolier-ads/make.py from cuts.json ({name}). Edit cuts.json, not this file. -->
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<link rel="stylesheet" href="assets/fonts/font.css" />
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: 'Barlow Condensed', sans-serif; color: #fff; }}
#base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
#shade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 760px; z-index: 3;
  background: linear-gradient(180deg, rgba(0,0,0,.62) 0%, rgba(0,0,0,.35) 55%, rgba(0,0,0,0) 100%); }}
.title {{ position: absolute; left: 80px; width: 920px; top: 330px; text-align: center; }}
.ti {{ font-weight: 800; font-size: 92px; line-height: 1.0; letter-spacing: -0.01em; text-transform: none;
  text-shadow: 0 4px 30px rgba(0,0,0,.75), 0 1px 3px rgba(0,0,0,.9); }}
.ti.acc {{ color: {GOLD}; font-style: italic; margin-top: 10px; }}
.vs-tag {{ display: inline-block; font-weight: 700; font-size: 40px; letter-spacing: .32em; padding: 8px 18px 6px 26px;
  background: #fff; color: #111; margin-bottom: 22px; }}
.mask {{ position: absolute; left: 0; top: 360px; width: 1080px; height: 270px; background: {BG};
  display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }}
.st-n {{ font-weight: 700; font-size: 40px; letter-spacing: .3em; color: {GOLD}; margin-left: .3em; }}
.st-t {{ font-weight: 800; font-size: 78px; line-height: 1.02; margin-top: 10px; padding: 0 60px; }}
.bubw {{ position: absolute; left: 70px; width: 940px; top: 400px; }}
.bub {{ background: rgba(250,248,244,.96); color: #111; border-radius: 34px; padding: 30px 38px 34px; box-shadow: 0 20px 60px rgba(0,0,0,.45); }}
.bub-h {{ font-weight: 700; font-size: 34px; letter-spacing: .04em; color: #555; display: flex; align-items: center; gap: 14px; }}
.bub-ic {{ display: inline-grid; place-items: center; width: 50px; height: 50px; border-radius: 12px; background: #25D366; color: #fff; font-size: 28px; }}
.bub-tm {{ margin-left: auto; font-weight: 500; color: #888; }}
.bub-t {{ font-weight: 700; font-size: 60px; line-height: 1.08; margin-top: 14px; }}
.cta {{ position: absolute; inset: 0; background: #111110; display: flex; flex-direction: column; align-items: center; justify-content: center;
  text-align: center; padding: 0 90px 260px; }}
.cta-brand {{ font-weight: 600; font-size: 44px; letter-spacing: .5em; margin-left: .5em; }}
.cta-rule {{ width: 120px; height: 3px; background: {GOLD}; margin: 40px auto; }}
.cta-h {{ font-weight: 800; font-size: 96px; line-height: 1.0; }}
.cta-s {{ font-weight: 600; font-size: 58px; color: {GOLD}; margin-top: 30px; line-height: 1.1; }}
.cta-url {{ margin-top: 70px; font-weight: 700; font-size: 46px; letter-spacing: .12em; padding: 18px 40px; border: 2px solid rgba(255,255,255,.7); }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<video id="base" class="clip" src="assets/base.mp4" muted playsinline data-start="0" data-duration="{D}" data-track-index="0"></video>
<div id="shade" class="clip" data-start="0" data-duration="{body}" data-track-index="1"></div>
{chr(10).join(els)}
<audio id="music" src="assets/music.wav" data-start="0" data-duration="{D}" data-volume="1" data-track-index="6"></audio>
{sfx}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
    (out / "index.html").write_text(page)
    (out / "meta.json").write_text(json.dumps({"id": name, "name": name}))
    print(name, "duration", D, "screen masks", len(gshots))


if __name__ == "__main__":
    names = sys.argv[1:] or list(SPEC["cuts"])
    for n in names:
        build(n, SPEC["cuts"][n])
