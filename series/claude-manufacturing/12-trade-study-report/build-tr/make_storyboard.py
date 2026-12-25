# Generates storyboard.json for Ep12 TR. Word ids are timeline ids (see words.timeline.json):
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
  ("argue", 0, None, "argue.mp4", dict(instant=True, clean=True, lead=0, to=A(11, -0.1),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="Toplantıda *3 seçenek*", static=True, x="c", y=150, size=88, bg="ink"),
     dict(text="kim kazanır?", static=True, x="c", y=280, size=88, bg="crimson", rot=-2),
     dict(text="en yüksek ses", at=A(6), x=80, y=1300, size=72, bg="cobalt", rot=-3),
     dict(text="KAZANIR", style="stamp", at=A(10), x=380, y=1450, size=110, rot=-6)])),
  ("paper", 11, None, "conf.mp4", dict(to=A(22, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Ağırlık biraz değişti", at=A(11), x="c", y=150, size=80, bg="ink"),
     dict(text="kazanan *değişti*", at=A(15), x="c", y=280, size=88, bg="cobalt", rot=2),
     dict(text="bu karar değil", at=A(17), x="c", y=1350, size=72, bg="ink", rot=-2),
     dict(text="TAHMİN", style="stamp", at=A(21), x="c", y=1510, size=120, rot=-5)])),
  ("skills", 16 + S, None, "merge.jpg", dict(lead=-0.65, to=A(26 + S, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16 + S, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21 + S), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24 + S), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 77, 83, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 12/17", at=A(77), x=110, y=380, size=56, bg="ink"),
     dict(text="TRADE STUDY", at=A(80), x="c", y=620, size=120, bg="crimson", rot=-3),
     dict(text="*REPORT*", at=A(82), x="c", y=860, size=140, bg="ink", rot=2)])),
  ("charts", 83, 97, "charts.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="kriter · ağırlık · seçenek", at=A(83), x="c", y=110, size=66, bg="ink", rot=-2),
     dict(text="ağırlıklar toplamı", at=A(91), x=60, y=1250, size=66, bg="cobalt", rot=-3),
     dict(text="*100* mü?", at=A(93), x=200, y=1400, size=90, bg="ink", rot=2)])),
  ("list", 97, 103, "list.mp4", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="Eksik puan?", at=A(97), x="c", y=110, size=84, bg="ink", rot=-2),
     dict(text="TAHMİN YOK", style="stamp", at=A(100), x="c", y=1350, size=100, rot=-5),
     dict(text="açıkça söyler", at=A(101), x=200, y=1530, size=64, bg="cobalt", rot=2)])),
  ("calc", 103, 108, "calc.mp4", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="Ağırlıklı toplam → *sıralama*", at=A(103), x="c", y=110, size=62, bg="ink", rot=-2)])),
  ("graphs", 108, 120, "graphs.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Duyarlılık analizi", at=A(108), x="c", y=110, size=78, bg="ink", rot=-2),
     dict(text="HER SEFERİNDE", style="stamp", at=A(109), x="c", y=260, size=80, rot=-4),
     dict(text="kazanan nerede *değişiyor?*", at=A(113), x="c", y=1300, size=62, bg="cobalt", rot=2),
     dict(text="karar hangi kritere dayanıyor?", at=A(116), x="c", y=1440, size=56, bg="ink", rot=-2)])),
  ("present", 120, 129, "present.mp4", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Zorunlu şartı *ihlal* mi?", at=A(120), x="c", y=110, size=70, bg="ink", rot=-2),
     dict(text="düşük puan değil", at=A(126), x=80, y=1250, size=66, bg="cobalt", rot=-3),
     dict(text="ELENİR", style="stamp", at=A(128), x=420, y=1400, size=120, rot=-6)])),
  ("papers", 129, 138, "papers.mp4", dict(wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Her puan + *kaynağı*", at=A(129), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="karar notu", at=A(135), x="c", y=1300, size=90, bg="crimson", rot=2)])),
  ("team", 138, None, "team.mp4", dict(to=A(145, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Kararı *ekip* verir", at=A(138), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="savunulabilir belge", style="stamp", at=A(142), x="c", y=1250, size=86, rot=-5)])),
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
                       "lines": ["Tasarım kararları", "neye göre veriliyor?"], "accent_word": "neye", "sfx": [["impact", A(22, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 12/17", title="Trade Study Report", dept="TASARIM")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(145, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(151), "sub": "DM'den göndereyim", "sub_at": A(153), "sfx": [["impact", A(151)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep12-trade-study-report-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 12/17 Trade Study Report (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 9.7},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.7},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 9.8, "to": 41.58},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.7, "to": 7.66}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 82], [145, 155]], "low": [[83, 144]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9 + S), "scale": 1.06}, {"type": "ease", "at": A(15 + S, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(151, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
