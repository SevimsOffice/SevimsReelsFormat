# Generates storyboard.json for Ep14 TR. Word ids are timeline ids (see words.timeline.json):
# 0-19 hook voice-over over real stock video (Mixkit, free licence), 20-26 face question,
# 27-74 reused intro + where-to-start, 75-138 body (TTS idx + 55), 139-149 CTA (face idx + 132).
# Visual style from Ep08: realistic everyday footage instead of pop-art collage images.
import json, copy, os
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 21  # intro ids here = Ep02 intro ids + 21 (hook + face question = 27 words instead of 6)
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
  ("grind", 0, None, "grind.mp4", dict(instant=True, clean=True, lead=0, to=A(10, -0.1),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="Aynı hata", static=True, x="c", y=150, size=96, bg="ink"),
     dict(text="*3.* kez!", static=True, x="c", y=280, size=110, bg="crimson", rot=-3),
     dict(text="düzeltici faaliyet:", at=A(6), x=80, y=1300, size=64, bg="cobalt", rot=-3),
     dict(text="KAPATILDI", style="stamp", at=A(9), x=300, y=1440, size=100, rot=-5)])),
  ("paper", 10, None, "walk.mp4", dict(to=A(20, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Tuttu mu?", at=A(12), x="c", y=150, size=96, bg="ink"),
     dict(text="kimse *bakmadı*", at=A(14), x="c", y=290, size=84, bg="cobalt", rot=2),
     dict(text="müşteri bekliyor:", at=A(16), x="c", y=1330, size=68, bg="ink", rot=-2),
     dict(text="8D RAPORU", style="stamp", at=A(17), x="c", y=1480, size=104, rot=-5)])),
  ("skills", 16 + S, None, "merge.jpg", dict(lead=-0.65, to=A(26 + S, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16 + S, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21 + S), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24 + S), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 75, 82, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 14/17 · zincir", at=A(75), x=110, y=380, size=56, bg="ink"),
     dict(text="INSPECTION", at=A(78), x="c", y=620, size=120, bg="crimson", rot=-3),
     dict(text="*TO CAPA*", at=A(80), x="c", y=860, size=130, bg="ink", rot=2)])),
  ("micro", 82, 92, "micro.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Uygunsuzluk: *gereksinime* dayalı", at=A(82), x="c", y=110, size=60, bg="ink", rot=-2),
     dict(text="gereksinim yoksa?", at=A(88), x=80, y=1250, size=68, bg="cobalt", rot=-3),
     dict(text="UYDURMAZ", style="stamp", at=A(90), x=360, y=1400, size=110, rot=-6)])),
  ("days", 92, 104, "days.mp4", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="Yazarken *geçmişe* bakar", at=A(92), x="c", y=110, size=72, bg="ink", rot=-2),
     dict(text="daha önce oldu mu?", at=A(95), x=80, y=1250, size=68, bg="crimson", rot=-3),
     dict(text="son düzeltme *tuttu mu?*", at=A(100), x=120, y=1400, size=64, bg="ink", rot=2)])),
  ("screens", 104, 117, "screens.mp4", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="sensör + ölçüm", at=A(104), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="→ *tek* zaman çizelgesi", at=A(108), x="c", y=240, size=66, bg="cobalt", rot=2),
     dict(text="saatler uyuşmuyorsa", at=A(113), x=80, y=1250, size=64, bg="ink", rot=-3),
     dict(text="İLİŞKİ KURMAZ", style="stamp", at=A(115), x="c", y=1400, size=90, rot=-5)])),
  ("causes", 117, 129, "causes.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Olası *kök nedenler*", at=A(117), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="lehte ✓  aleyhte ✗", at=A(120), x="c", y=1250, size=72, bg="cobalt", rot=2),
     dict(text="8D taslağı", at=A(126), x="c", y=1400, size=90, bg="crimson", rot=-2)])),
  ("papers", 129, 135, "papers.mp4", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Müşteri paketi", at=A(129), x="c", y=110, size=84, bg="ink", rot=-2),
     dict(text="karartılanlar *size gösterilir*", at=A(131), x="c", y=1300, size=60, bg="cobalt", rot=2)])),
  ("sign", 135, None, "sign.mp4", dict(to=A(139, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Son imza", at=A(135), x="c", y=110, size=90, bg="ink", rot=-2),
     dict(text="KALİTE EKİBİNİN", style="stamp", at=A(136), x="c", y=1250, size=90, rot=-5)])),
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
        events.append({"id": "hook", "fx": "title.hook", "from": A(20, -0.3), "to": A(26, 0.2, "end"),
                       "lines": ["Aynı hata", "kaç kez tekrar ediyor?"], "accent_word": "tekrar", "sfx": [["impact", A(20, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 14/17", title="Inspection to CAPA", dept="KALİTE")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(139, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(145), "sub": "DM'den göndereyim", "sub_at": A(147), "sfx": [["impact", A(145)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep14-inspection-to-capa-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 14/17 Inspection to CAPA (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 8.75},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.45},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 8.8, "to": 37.78},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.45, "to": 7.03}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 81], [139, 149]], "low": [[82, 138]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9 + S), "scale": 1.06}, {"type": "ease", "at": A(15 + S, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(145, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
