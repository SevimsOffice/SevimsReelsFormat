# Generates storyboard.json for Ep06 TR. Word ids are timeline ids (see words.timeline.json):
# 0-25 satisfying hook voice-over (croissant measured with a caliper = a nonconformance),
# 26-31 face question, 32-79 reused intro + where-to-start, 80-151 body (TTS), 152-162 CTA (face).
import json, copy
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 26  # intro ids here = Ep02 intro ids + 26 (hook is 32 words instead of 6)
ep2 = json.load(open("../../02-data-consolidate/build-tr/storyboard.json"))
ev2 = {e["id"]: e for e in ep2["events"]}

def shifted(v):
    if isinstance(v, dict):
        if "w" in v and "e" in v: return {**v, "w": v["w"] + SHIFT}
        return {k: shifted(x) for k, x in v.items()}
    if isinstance(v, list): return [shifted(x) for x in v]
    return v

events = []
# Collage beats: (id, from_word, next_word, src, extra). The first two are the hook.
beats = [
  ("caliper", 0, None, "caliper.jpg", dict(instant=True, clean=True, lead=0, to=A(16, 0.45),
     kb=dict(s0=1.0, s1=1.12, y0=0, y1=20, r0=0, r1=0), origin_y=55, stickers=[
     dict(text="NCR yazmak", static=True, x="c", y=150, size=90, bg="ink"),
     dict(text="*saatler* mi sürüyor?", static=True, x="c", y=280, size=96, bg="crimson", rot=-2),
     dict(text="Nominal 120 mm", at=A(1), x=60, y=1260, size=66, bg="cobalt", rot=-2),
     dict(text="± 2 mm", at=A(5), x=680, y=1260, size=66, bg="ink", rot=3),
     dict(text="Ölçülen *124 mm*", at=A(10), x=60, y=1420, size=74, bg="crimson", rot=-2),
     dict(text="UYGUNSUZ", style="stamp", at=A(15), x="c", y=1600, size=110, rot=-5)])),
  ("tray", 16, None, "tray.jpg", dict(to=A(26, -0.3), wipe=["crimson", "cream", "cobalt"], clean=True,
     kb=dict(s0=1.0, s1=1.05, r0=0, r1=0), stickers=[
     dict(text="Aynı tepsi: *20 adet*", at=A(16, 0.1), x="c", y=150, size=80, bg="ink"),
     dict(text="KARANTİNA", style="stamp", at=A(20), x="c", y=620, size=120, rot=-6),
     dict(text="bir kısmı *rafta*", at=A(22), x="c", y=1000, size=84, bg="crimson", rot=2)])),
  ("skills", 42, None, "merge.jpg", dict(lead=-0.65, to=A(52, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(42, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(47), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(50), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 80, 90, None, dict(lead=-0.6, bg="crimson", stripe="cobalt", wipe=["cream", "cobalt", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 06/17", at=A(80), x=110, y=380, size=56, bg="ink"),
     dict(text="NCR", at=A(82), x="c", y=600, size=220, bg="cobalt", rot=-3),
     dict(text="*WRITE-UP*", at=A(83), x="c", y=870, size=170, bg="ink", rot=2),
     dict(text="*4* soru", at=A(87), x="c", y=1140, size=120, bg="ink", rot=-3)])),
  ("measure", 90, 102, "measure.jpg", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(num="1", text="Ne bulundu?", at=A(90), x=50, y=140, size=78, bg="mustard", fg="ink", rot=-2),
     dict(text="“delik büyük” ✗", at=A(93), x=50, y=300, size=62, bg="ink", rot=2),
     dict(text="Ø 12,11 mm ✓", at=A(96), x=430, y=1050, size=86, bg="crimson", rot=-3)])),
  ("requirement", 102, 111, "drawing.jpg", dict(wipe=["cobalt", "cream", "crimson"], stickers=[
     dict(num="2", text="Hangi gereksinim?", at=A(102), x=50, y=90, size=72, bg="cobalt", rot=-2),
     dict(text="çizim + madde no", at=A(104), x=420, y=1290, size=64, bg="crimson", rot=2),
     dict(text="uydurmaz", style="stamp", at=A(109), x=520, y=1420, size=90, rot=-6)])),
  ("scope", 111, 118, "scope.jpg", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(num="3", text="Kaç parça şüpheli?", at=A(111), x=50, y=160, size=72, bg="ink", rot=-2),
     dict(text="*neden* bu kapsam", at=A(115), x=50, y=1260, size=76, bg="crimson", rot=2)])),
  ("where", 118, 126, "map.jpg", dict(wipe=["cream", "cobalt", "crimson"], stickers=[
     dict(num="4", text="Nerede?", at=A(118), x=600, y=120, size=78, bg="ink", rot=3),
     dict(text="tezgâh", at=A(121), x=620, y=330, size=64, bg="crimson", rot=-3),
     dict(text="depo", at=A(122), x=120, y=640, size=64, bg="cobalt", rot=2),
     dict(text="sevkiyat", at=A(123), x=610, y=1010, size=64, bg="mustard", fg="ink", rot=-2),
     dict(text="müşteri!", style="stamp", at=A(125), x=40, y=1310, size=80, rot=-6)])),
  ("history", 126, 137, "history.jpg", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Geçmiş NCR'lar", at=A(128), x=40, y=80, size=76, bg="ink", rot=-2),
     dict(text="düzeltme *tuttu mu?*", at=A(132), x=330, y=890, size=66, bg="cobalt", rot=3)])),
  ("notify", 137, 145, "notify.jpg", dict(wipe=["crimson", "cream", "cobalt"], stickers=[
     dict(text="Müşteriye gittiyse", at=A(137), x="c", y=50, size=72, bg="ink"),
     dict(text="süreye göre", style="stamp", at=A(142), x=560, y=700, size=76, rot=-5),
     dict(text="bildirim *taslağı*", at=A(140), x="c", y=1240, size=74, bg="crimson", rot=2)])),
  ("sign", 145, None, "sign.jpg", dict(to=A(152, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Karar + imza", at=A(145), x=50, y=140, size=90, bg="ink", rot=-2),
     dict(text="kalite mühendisi", style="stamp", at=A(149), x=90, y=1330, size=86, rot=-5)])),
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
    if bid == "tray":
        events.append({"id": "hook", "fx": "title.hook", "from": A(26, -0.3), "to": A(31, 0.2, "end"),
                       "lines": ["Raporu yazmak", "kaç saatinizi alıyor?"], "accent_word": "saatinizi", "sfx": [["impact", A(26, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 06/17", title="NCR Write-up", dept="KALİTE")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(152, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(158), "sub": "DM'den göndereyim", "sub_at": A(160), "sfx": [["impact", A(158)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep06-ncr-writeup-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 06/17 NCR Write-up (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 10.43},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.9},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 13.4, "to": 47.65},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.9, "to": 7.48}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 84], [152, 162]], "low": [[85, 151]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(35), "scale": 1.06}, {"type": "ease", "at": A(41, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(158, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
