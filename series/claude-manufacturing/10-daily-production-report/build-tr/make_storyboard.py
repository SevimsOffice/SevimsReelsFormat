# Generates storyboard.json for Ep10 TR. Word ids are timeline ids (see words.timeline.json):
# 0-21 hook voice-over over real stock video (Mixkit, free licence), 22-28 face question,
# 29-76 reused intro + where-to-start, 77-144 body (TTS idx + 55), 145-155 CTA (face idx + 138).
# Visual style from Ep08: realistic everyday footage instead of pop-art collage images.
import json, copy, os
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 23  # intro ids here = Ep02 intro ids + 23 (hook + face question = 29 words instead of 6)
ep2 = json.load(open("../../02-data-consolidate/build-tr/storyboard.json"))
ev2 = {e["id"]: e for e in ep2["events"]}
# Hook scenes use the AI video clips when present, the start frames otherwise.
hv = lambda n: f"{n}.mp4" if os.path.exists(f"assets/broll/{n}.mp4") else f"{n}.jpg"

def shifted(v):
    if isinstance(v, dict):
        if "w" in v and "e" in v: return {**v, "w": v["w"] + SHIFT}
        return {k: shifted(x) for k, x in v.items()}
    if isinstance(v, list): return [shifted(x) for x in v]
    return v

events = []
S = SHIFT
beats = [
  ("bread", 0, None, "bread.mp4", dict(instant=True, clean=True, lead=0, to=A(8, -0.1),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="Sabah raporu", static=True, x="c", y=150, size=96, bg="ink"),
     dict(text="*hazır* mı?", static=True, x="c", y=280, size=96, bg="crimson", rot=-2),
     dict(text="Fırıncı 04:00'te kalkar", at=A(1), x=60, y=1350, size=62, bg="cobalt", rot=-3),
     dict(text="ekmek *hazır*", at=A(6), x=200, y=1500, size=72, bg="ink", rot=2)])),
  ("paper", 8, None, "paper.mp4", dict(to=A(22, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Rapor da böyle olmalı", at=A(8), x="c", y=150, size=76, bg="ink"),
     dict(text="rakamlar *hazır*", at=A(16), x="c", y=1330, size=72, bg="cobalt", rot=-2),
     dict(text="SİZ KARAR VERİN", style="stamp", at=A(19), x="c", y=1500, size=90, rot=-5)])),
  ("skills", 16 + S, None, "merge.jpg", dict(lead=-0.65, to=A(26 + S, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16 + S, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21 + S), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24 + S), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 77, 82, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 10/17", at=A(77), x=110, y=380, size=56, bg="ink"),
     dict(text="DAILY", at=A(79), x="c", y=600, size=160, bg="crimson", rot=-3),
     dict(text="*PRODUCTION REPORT*", at=A(80), x="c", y=840, size=96, bg="ink", rot=2)])),
  ("graph", 82, 93, "graph.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Önce: veri *taze* mi?", at=A(82), x="c", y=110, size=78, bg="ink", rot=-2),
     dict(text="dosya gelmediyse", at=A(88), x=70, y=1260, size=64, bg="cobalt", rot=-3),
     dict(text="SAKLAMAZ", style="stamp", at=A(92), x=380, y=1420, size=100, rot=-5)])),
  ("line", 93, 102, "line.mp4", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="Plan *vs* gerçekleşen", at=A(93), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="hat", at=A(93), x=80, y=1250, size=70, bg="crimson", rot=-3),
     dict(text="hücre", at=A(94), x=330, y=1340, size=70, bg="cobalt", rot=2),
     dict(text="ürün", at=A(96), x=640, y=1430, size=70, bg="ink", rot=-2)])),
  ("robot", 102, 111, "robot.mp4", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="*OEE* ayrı ayrı", at=A(102), x="c", y=110, size=88, bg="ink", rot=-2),
     dict(text="kullanılabilirlik", at=A(103), x=60, y=1200, size=64, bg="cobalt", rot=-3),
     dict(text="performans", at=A(104), x=360, y=1330, size=64, bg="ink", rot=2),
     dict(text="kalite", at=A(106), x=140, y=1460, size=64, bg="crimson", rot=-2)])),
  ("boxes", 111, 123, "boxes.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Duruşlar: *dakika* + *sıklık*", at=A(111), x="c", y=110, size=66, bg="ink", rot=-2),
     dict(text="fire ve duruş", at=A(118), x=80, y=1260, size=70, bg="cobalt", rot=-3),
     dict(text="₺ paraya çevrilir", at=A(121), x=200, y=1410, size=72, bg="crimson", rot=2)])),
  ("calc", 123, 139, "calc.mp4", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Bugünün *istisnaları*", at=A(123), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="yeniden planlama *taslağı*", at=A(131), x="c", y=1260, size=64, bg="cobalt", rot=2),
     dict(text="UYGULAMAZ", style="stamp", at=A(138), x="c", y=1440, size=100, rot=-5)])),
  ("team", 139, None, "team.mp4", dict(to=A(145, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Hiçbir sisteme *yazmaz*", at=A(139), x="c", y=110, size=76, bg="ink", rot=-2),
     dict(text="kararı ekip verir", style="stamp", at=A(142), x="c", y=1250, size=90, rot=-5)])),
]
track = 20
for bid, w0, w1, src, extra in beats:
    lead = extra.pop("lead", -0.15)
    e = {"id": bid, "fx": "collage.scene", "from": A(w0, lead) if lead else 0, "to": A(w1, 0.4) if w1 else None, "track": track}
    track = 41 - track
    if src: e["src"] = src
    e.update(extra)
    for s in e["stickers"]:
        if s.get("fg") is None: s.pop("fg", None)
    sfx = [] if e.get("instant") else [["whoosh", A(w0, lead)]]
    for s in e["stickers"]:
        if s.get("static"): continue
        sfx.append(["stamp" if s.get("style") == "stamp" else "tick", s["at"]])
    e["sfx"] = sfx
    events.append(e)
    if bid == "paper":
        events.append({"id": "hook", "fx": "title.hook", "from": A(22, -0.3), "to": A(28, 0.2, "end"),
                       "lines": ["Sabah raporuna", "kaç dakika harcıyorsunuz?"], "accent_word": "dakika", "sfx": [["impact", A(22, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 10/17", title="Daily Production Report", dept="ÜRETİM")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(145, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(151), "sub": "DM'den göndereyim", "sub_at": A(153), "sfx": [["impact", A(151)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep10-daily-production-report-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 10/17 Daily Production Report (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 9.4},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.85},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 9.5, "to": 39.6},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.85, "to": 7.78}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 81], [145, 155]], "low": [[82, 144]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9 + S), "scale": 1.06}, {"type": "ease", "at": A(15 + S, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(151, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
