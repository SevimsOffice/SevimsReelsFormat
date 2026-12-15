# Generates storyboard.json for Ep09 TR. Word ids are timeline ids (see words.timeline.json):
# 0-27 hook voice-over over real stock video (Mixkit, free licence), 28-35 face question,
# 36-83 reused intro + where-to-start, 84-147 body (TTS idx + 56), 148-158 CTA (face idx + 140).
# Visual style from Ep08: realistic everyday footage instead of pop-art collage images.
import json, copy, os
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 30  # intro ids here = Ep02 intro ids + 30 (hook + face question = 36 words instead of 6)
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
  ("car", 0, None, "car.mp4", dict(instant=True, clean=True, lead=0, to=A(18, -0.1),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="Makine durdu.", static=True, x="c", y=150, size=96, bg="ink"),
     dict(text="Nedeni *ne?*", static=True, x="c", y=280, size=96, bg="crimson", rot=-2),
     dict(text="Ses ne zaman başladı?", at=A(10), x=60, y=1300, size=64, bg="cobalt", rot=-3),
     dict(text="En son *ne değişti?*", at=A(14), x=60, y=1450, size=64, bg="ink", rot=2)])),
  ("machine", 18, None, "machine.mp4", dict(to=A(28, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Fabrikada da öyle", at=A(18), x="c", y=150, size=84, bg="ink"),
     dict(text="Süre tamirde değil", at=A(22), x="c", y=1330, size=64, bg="ink", rot=-2),
     dict(text="NEDENİ BULMAKTA", style="stamp", at=A(25), x="c", y=1500, size=90, rot=-5)])),
  ("skills", 16 + S, None, "merge.jpg", dict(lead=-0.65, to=A(26 + S, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16 + S, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21 + S), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24 + S), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 84, 88, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 09/17", at=A(84), x=110, y=380, size=56, bg="ink"),
     dict(text="BREAKDOWN", at=A(86), x="c", y=620, size=140, bg="crimson", rot=-3),
     dict(text="*DIAGNOSIS*", at=A(87), x="c", y=860, size=130, bg="ink", rot=2)])),
  ("estop", 88, 96, "estop.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Önce *güvenlik*", at=A(88), x="c", y=110, size=88, bg="ink", rot=-2),
     dict(text="kilitleme prosedürü", at=A(92), x="c", y=1260, size=66, bg="cobalt", rot=2),
     dict(text="HER TEŞHİSTE", style="stamp", at=A(94), x="c", y=1440, size=96, rot=-5)])),
  ("screens", 96, 107, "screens.mp4", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="Arızadan önceki *sensör* verisi", at=A(96), x="c", y=110, size=62, bg="ink", rot=-2),
     dict(text="eşik değil:", at=A(101), x=80, y=1250, size=66, bg="crimson", rot=-3),
     dict(text="eğrinin *şekli*", at=A(105), x=300, y=1400, size=80, bg="ink", rot=2)])),
  ("notes", 107, 116, "notes.mp4", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="Bakım *geçmişi*", at=A(107), x="c", y=110, size=84, bg="ink", rot=-2),
     dict(text="elle yazılan kapanış notları", at=A(111), x="c", y=1300, size=58, bg="cobalt", rot=2)])),
  ("lathe", 116, 122, "lathe.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="fotoğraflar", at=A(116), x=80, y=1200, size=70, bg="ink", rot=-3),
     dict(text="+ üreticinin *arıza ağacı*", at=A(118), x=120, y=1350, size=64, bg="crimson", rot=2)])),
  ("team", 122, 137, "team.mp4", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Olası nedenler: *sıralı*", at=A(122), x="c", y=110, size=70, bg="ink", rot=-2),
     dict(text="kanıt", at=A(128), x=60, y=1200, size=72, bg="cobalt", rot=-3),
     dict(text="en ucuz *test*", at=A(131), x=320, y=1340, size=72, bg="ink", rot=2),
     dict(text="beklenen onarım", at=A(135), x=120, y=1480, size=72, bg="crimson", rot=-2)])),
  ("panel", 137, 143, "panel.mp4", dict(wipe=["crimson", "cream", "cobalt"], stickers=[
     dict(text="Tekrarlamasın diye", at=A(137), x="c", y=110, size=76, bg="ink", rot=-2),
     dict(text="bakım periyodu *önerisi*", at=A(139), x="c", y=1300, size=66, bg="cobalt", rot=2)])),
  ("tech", 143, None, "tech.mp4", dict(to=A(148, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Makineye *dokunmaz*", at=A(143), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="karar teknisyenin", style="stamp", at=A(145), x="c", y=1250, size=90, rot=-5)])),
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
    if bid == "machine":
        events.append({"id": "hook", "fx": "title.hook", "from": A(28, -0.3), "to": A(35, 0.2, "end"),
                       "lines": ["Arızanın nedenini bulmak", "ne kadar sürüyor?"], "accent_word": "nedenini", "sfx": [["impact", A(28, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 09/17", title="Breakdown Diagnosis", dept="BAKIM")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(148, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(154), "sub": "DM'den göndereyim", "sub_at": A(156), "sfx": [["impact", A(154)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep09-breakdown-diagnosis-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 09/17 Breakdown Diagnosis (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 10.8},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.65},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 10.85, "to": 41.02},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.65, "to": 7.44}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 87], [148, 158]], "low": [[88, 147]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9 + S), "scale": 1.06}, {"type": "ease", "at": A(15 + S, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(154, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
