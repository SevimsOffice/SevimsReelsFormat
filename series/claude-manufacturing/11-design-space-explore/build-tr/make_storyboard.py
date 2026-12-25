# Generates storyboard.json for Ep11 TR. Word ids are timeline ids (see words.timeline.json):
# 0-24 hook voice-over over real stock video (Mixkit, free licence), 25-30 face question,
# 31-78 reused intro + where-to-start, 79-143 body (TTS idx + 54), 144-154 CTA (face idx + 138).
# Visual style from Ep08: realistic everyday footage instead of pop-art collage images.
import json, copy, os
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 25  # intro ids here = Ep02 intro ids + 25 (hook + face question = 31 words instead of 6)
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
  ("drafting", 0, None, "drafting.mp4", dict(instant=True, clean=True, lead=0, to=A(11, -0.1),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="Tek tasarım mı,", static=True, x="c", y=150, size=92, bg="ink"),
     dict(text="*10 alternatif* mi?", static=True, x="c", y=280, size=92, bg="crimson", rot=-2),
     dict(text="tek tasarım → onay", at=A(2), x=60, y=1300, size=64, bg="cobalt", rot=-3),
     dict(text="sorun *üretimde*", at=A(8), x=140, y=1450, size=72, bg="ink", rot=2)])),
  ("cad", 11, None, "cad.mp4", dict(to=A(25, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Farklı kalınlıklar", at=A(11), x="c", y=150, size=84, bg="ink"),
     dict(text="*yan yana*", at=A(15), x="c", y=280, size=88, bg="cobalt", rot=2),
     dict(text="en hafif + en sağlam", at=A(18), x="c", y=1350, size=68, bg="ink", rot=-2),
     dict(text="BAŞTAN SEÇ", style="stamp", at=A(23), x="c", y=1510, size=96, rot=-5)])),
  ("skills", 16 + S, None, "merge.jpg", dict(lead=-0.65, to=A(26 + S, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16 + S, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21 + S), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24 + S), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 79, 85, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 11/17", at=A(79), x=110, y=380, size=56, bg="ink"),
     dict(text="DESIGN SPACE", at=A(82), x="c", y=620, size=120, bg="crimson", rot=-3),
     dict(text="*EXPLORE*", at=A(84), x="c", y=860, size=140, bg="ink", rot=2)])),
  ("cadlap", 85, 99, "cadlap.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Autodesk *Fusion*", at=A(85), x="c", y=110, size=86, bg="ink", rot=-2),
     dict(text="mevcut modelinizden", at=A(87), x=60, y=1250, size=64, bg="cobalt", rot=-3),
     dict(text="ana model: *dokunulmaz*", at=A(95), x=80, y=1400, size=64, bg="ink", rot=2)])),
  ("model", 99, 110, "model.mp4", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="Parametre geometriyi *sürüyor mu?*", at=A(99), x="c", y=110, size=60, bg="ink", rot=-2),
     dict(text="sürmüyorsa", at=A(108), x=80, y=1250, size=70, bg="crimson", rot=-3),
     dict(text="DURUR", style="stamp", at=A(109), x=460, y=1400, size=120, rot=-6)])),
  ("meeting", 110, 115, "meeting.mp4", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="Kaç varyant? *Siz onaylarsınız*", at=A(110), x="c", y=110, size=62, bg="ink", rot=-2)])),
  ("gears", 115, 131, "gears.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Her varyant *ayrı dosya*", at=A(116), x="c", y=110, size=72, bg="ink", rot=-2),
     dict(text="kütle", at=A(124), x=80, y=1200, size=72, bg="cobalt", rot=-3),
     dict(text="hacim", at=A(125), x=380, y=1320, size=72, bg="ink", rot=2),
     dict(text="sınır kutusu", at=A(126), x=160, y=1450, size=72, bg="crimson", rot=-2)])),
  ("plans", 131, 138, "plans.mp4", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Analiz *yapmaz*", at=A(131), x="c", y=110, size=84, bg="ink", rot=-2),
     dict(text="karşılaştırma raporuna hazır", at=A(133), x="c", y=1300, size=60, bg="cobalt", rot=2)])),
  ("engineer", 138, None, "engineer.mp4", dict(to=A(144, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Hangisiyle devam?", at=A(138), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="karar mühendisin", style="stamp", at=A(141), x="c", y=1250, size=90, rot=-5)])),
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
    if bid == "cad":
        events.append({"id": "hook", "fx": "title.hook", "from": A(25, -0.3), "to": A(30, 0.2, "end"),
                       "lines": ["Bir parçada kaç", "alternatife bakıyorsunuz?"], "accent_word": "alternatife", "sfx": [["impact", A(25, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 11/17", title="Design Space Explore", dept="TASARIM")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(144, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(150), "sub": "DM'den göndereyim", "sub_at": A(152), "sfx": [["impact", A(150)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep11-design-space-explore-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 11/17 Design Space Explore (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 10.3},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 3.05},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 10.32, "to": 42.76},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 3.05, "to": 7.66}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 84], [144, 154]], "low": [[85, 143]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9 + S), "scale": 1.06}, {"type": "ease", "at": A(15 + S, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(150, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
