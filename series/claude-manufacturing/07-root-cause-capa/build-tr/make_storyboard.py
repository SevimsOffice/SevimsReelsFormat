# Generates storyboard.json for Ep07 TR. Word ids are timeline ids (see words.timeline.json):
# 0-23 MOTION hook voice-over (AI video: weed snipped at the top grows back / pulled out by the root),
# 24-30 face question, 31-78 reused intro + where-to-start, 79-152 body (TTS), 153-163 CTA (face).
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
# Collage beats: (id, from_word, next_word, src, extra). The first two are the hook.
beats = [
  ("snip", 0, None, hv("snip"), dict(instant=True, clean=True, lead=0, to=A(9, 0.45),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="Aynı hata", static=True, x="c", y=150, size=96, bg="ink"),
     dict(text="neden *geri dönüyor?*", static=True, x="c", y=280, size=92, bg="crimson", rot=-2),
     dict(text="Üstten kes", at=A(2), x=60, y=1300, size=72, bg="cobalt", rot=-3),
     dict(text="2 hafta sonra *geri*", at=A(6), x=60, y=1450, size=72, bg="ink", rot=2)])),
  ("pull", 9, None, hv("pull"), dict(to=A(24, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Kökünden çek", at=A(9, 0.1), x="c", y=150, size=90, bg="ink"),
     dict(text="bir daha *gelmez*", at=A(11), x="c", y=280, size=84, bg="cobalt", rot=2),
     dict(text="Fabrikada: parçayı ayırırsınız", at=A(14), x="c", y=1330, size=60, bg="ink", rot=-2),
     dict(text="KÖK YERİNDE", style="stamp", at=A(21), x="c", y=1500, size=110, rot=-5)])),
  ("skills", 41, None, "merge.jpg", dict(lead=-0.65, to=A(51, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(41, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(46), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(49), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 79, 85, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 07/17", at=A(79), x=110, y=380, size=56, bg="ink"),
     dict(text="ROOT CAUSE", at=A(81), x="c", y=620, size=160, bg="crimson", rot=-3),
     dict(text="*+ CAPA*", at=A(84), x="c", y=880, size=170, bg="ink", rot=2)])),
  ("timeline", 85, 102, "timeline.jpg", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="tek *zaman çizgisi*", at=A(89), x=60, y=1060, size=72, bg="crimson", rot=-2),
     dict(text="sensör", at=A(94), x=30, y=70, size=52, bg="ink", rot=-4),
     dict(text="ölçüm", at=A(96), x=290, y=130, size=52, bg="ink", rot=3),
     dict(text="bakım", at=A(97), x=540, y=70, size=52, bg="ink", rot=-3),
     dict(text="eski NCR", at=A(100), x=770, y=130, size=52, bg="ink", rot=3)])),
  ("clocks", 102, 107, None, dict(bg="crimson", stripe="cobalt", wipe=["cobalt", "cream", "crimson"], kb=dict(s0=1, s1=1.06, r0=0, r1=0), stickers=[
     dict(text="Sensör saati 14:02", at=A(102), x=80, y=420, size=78, bg="ink", rot=-3),
     dict(text="Ölçüm saati *13:02*", at=A(103), x=180, y=600, size=78, bg="cobalt", rot=2),
     dict(text="uyuşmuyor?", at=A(103, 0.4), x="c", y=820, size=110, bg="ink", rot=-2),
     dict(text="ilişki kurmaz", style="stamp", at=A(106), x="c", y=1080, size=110, rot=-5)])),
  ("spc", 107, 115, "spc.jpg", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="gözle değil, *kodla*", at=A(109), x="c", y=110, size=74, bg="ink", rot=-2),
     dict(text="SPC kayması", at=A(113), x=520, y=620, size=64, bg="crimson", rot=-3)])),
  ("cluster", 115, 123, "cluster.jpg", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="lot", at=A(115), x=660, y=170, size=64, bg="ink", rot=3),
     dict(text="vardiya", at=A(116), x=640, y=300, size=64, bg="cobalt", rot=-2),
     dict(text="makine", at=A(117), x=660, y=430, size=64, bg="crimson", rot=2),
     dict(text="takım değişimi", at=A(119), x=560, y=560, size=60, bg="ink", rot=-3),
     dict(text="kümelenme", style="stamp", at=A(122), x=40, y=1180, size=84, rot=-6)])),
  ("rank", 123, 130, "rank.jpg", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Tek hüküm *yok*", at=A(123), x="c", y=90, size=80, bg="ink", rot=-2),
     dict(text="olası nedenler: *sıralı*", at=A(127), x="c", y=220, size=64, bg="crimson", rot=2),
     dict(text="1", at=A(129), x=500, y=1120, size=110, bg="ink", rot=-3),
     dict(text="2", at=A(129, 0.15), x=150, y=1380, size=96, bg="cobalt", rot=3),
     dict(text="3", at=A(129, 0.3), x=840, y=1430, size=90, bg="crimson", rot=-2)])),
  ("scale", 130, 141, None, dict(bg="cobalt", stripe="crimson", wipe=["mustard", "crimson", "cream"], kb=dict(s0=1, s1=1.06, r0=0, r1=0), stickers=[
     dict(text="Her neden için", at=A(130), x=110, y=380, size=64, bg="ink"),
     dict(num="✓", text="lehine kanıt", at=A(132), x=80, y=560, size=86, bg="mustard", fg="ink", rot=-3),
     dict(num="✗", text="aleyhine kanıt", at=A(134), x=140, y=760, size=86, bg="crimson", rot=2),
     dict(text="doğrulayacak *test*", at=A(138), x="c", y=1000, size=100, bg="ink", rot=-2)])),
  ("draft8d", 141, 144, "8d.jpg", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="8D *taslağı*", at=A(141), x="c", y=110, size=96, bg="ink", rot=-2),
     dict(text="TASLAK", style="stamp", at=A(143), x=500, y=1000, size=96, rot=-6)])),
  ("flag", 144, 149, "flag.jpg", dict(wipe=["crimson", "cream", "cobalt"], stickers=[
     dict(text="Malzeme şüpheliyse", at=A(144), x=40, y=40, size=62, bg="ink", rot=-2),
     dict(text="tedarikçi *bayrağı*", at=A(146), x=300, y=680, size=70, bg="cobalt", rot=3)])),
  ("team", 149, None, "team.jpg", dict(to=A(153, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Kararı *ekip* verir", at=A(149), x="c", y=110, size=84, bg="ink", rot=-2),
     dict(text="insan onayı", style="stamp", at=A(151), x="c", y=1250, size=96, rot=-5)])),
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
    if bid == "pull":
        events.append({"id": "hook", "fx": "title.hook", "from": A(24, -0.3), "to": A(30, 0.2, "end"),
                       "lines": ["Aynı hata", "kaç kez geri döndü?"], "accent_word": "geri", "sfx": [["impact", A(24, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 07/17", title="Root Cause & CAPA", dept="KALİTE")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(153, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(159), "sub": "DM'den göndereyim", "sub_at": A(161), "sfx": [["impact", A(159)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep07-root-cause-capa-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 07/17 Root Cause & CAPA (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 10.6},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.35},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 12.95, "to": 48.85},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.35, "to": 7.18}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 84], [153, 163]], "low": [[85, 152]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(34), "scale": 1.06}, {"type": "ease", "at": A(40, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(159, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
