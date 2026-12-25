# Generates storyboard.json for Ep13 TR. Word ids are timeline ids (see words.timeline.json):
# 0-20 hook voice-over over real stock video (Mixkit, free licence), 21-25 face question,
# 26-73 reused intro + where-to-start, 74-144 body (TTS idx + 53), 145-155 CTA (face idx + 140).
# Visual style from Ep08: realistic everyday footage instead of pop-art collage images.
import json, copy, os
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 20  # intro ids here = Ep02 intro ids + 20 (hook + face question = 26 words instead of 6)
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
  ("busy", 0, None, "busy.mp4", dict(instant=True, clean=True, lead=0, to=A(13, -0.1),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="Müşteri: *teklif* istiyorum", static=True, x="c", y=150, size=80, bg="ink"),
     dict(text="1 HAFTA", style="stamp", at=A(5), x="c", y=300, size=110, rot=-5),
     dict(text="çizim · maliyet · rota", at=A(8), x="c", y=1350, size=68, bg="cobalt", rot=-2)])),
  ("paper", 13, None, "rival.mp4", dict(to=A(21, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Bu arada…", at=A(13), x="c", y=150, size=84, bg="ink"),
     dict(text="müşteri *rakiple* anlaştı", at=A(16), x="c", y=280, size=76, bg="cobalt", rot=2),
     dict(text="GEÇ KALDIK", style="stamp", at=A(19), x="c", y=1450, size=110, rot=-5)])),
  ("skills", 16 + S, None, "merge.jpg", dict(lead=-0.65, to=A(26 + S, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16 + S, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21 + S), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24 + S), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 74, 82, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 13/17 · ilk zincir", at=A(74), x=110, y=380, size=56, bg="ink"),
     dict(text="RFQ", at=A(79), x="c", y=620, size=140, bg="crimson", rot=-3),
     dict(text="*TO QUOTE*", at=A(81), x="c", y=860, size=130, bg="ink", rot=2)])),
  ("typing", 82, 87, "typing.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Birden fazla beceri, *sırayla*", at=A(82), x="c", y=110, size=66, bg="ink", rot=-2)])),
  ("drawing", 87, 97, "drawing.mp4", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="Talep + *çizim* okunur", at=A(87), x="c", y=110, size=76, bg="ink", rot=-2),
     dict(text="tesis bunu üretebilir mi?", at=A(92), x="c", y=1320, size=64, bg="cobalt", rot=2)])),
  ("email", 97, 109, "email.mp4", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="Müşteriye *sorular*", at=A(97), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="teklif verelim mi?", at=A(102), x=80, y=1250, size=70, bg="crimson", rot=-3),
     dict(text="(geçici öneri)", at=A(107), x=300, y=1390, size=60, bg="ink", rot=2)])),
  ("days", 109, 119, "days.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Müşteri cevabı *bekleniyor*", at=A(109), x="c", y=110, size=68, bg="ink", rot=-2),
     dict(text="günler sürse de", at=A(114), x=80, y=1250, size=66, bg="cobalt", rot=-3),
     dict(text="İPTAL ETMEZ", style="stamp", at=A(117), x="c", y=1400, size=96, rot=-5)])),
  ("cost", 119, 127, "cost.mp4", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="geçmiş *maliyet*", at=A(119), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="rota · kapanmış işler", at=A(122), x="c", y=1320, size=66, bg="cobalt", rot=2)])),
  ("lathe", 127, 136, "lathe.mp4", dict(wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Her operasyon: *makine saati*", at=A(127), x="c", y=110, size=64, bg="ink", rot=-2),
     dict(text="+ dayanağı", at=A(131), x=120, y=1250, size=76, bg="crimson", rot=-3),
     dict(text="teklif taslağı", at=A(134), x=200, y=1400, size=76, bg="ink", rot=2)])),
  ("sign", 136, None, "sign.mp4", dict(to=A(145, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="*4* onay noktası", at=A(136), x="c", y=110, size=84, bg="ink", rot=-2),
     dict(text="teklifi SİZ gönderirsiniz", style="stamp", at=A(141), x="c", y=1250, size=72, rot=-5)])),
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
        events.append({"id": "hook", "fx": "title.hook", "from": A(21, -0.3), "to": A(25, 0.2, "end"),
                       "lines": ["Teklifleriniz", "kaç günde çıkıyor?"], "accent_word": "günde", "sfx": [["impact", A(21, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 13/17", title="RFQ to Quote", dept="SATIŞ · TEKLİF")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(145, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(151), "sub": "DM'den göndereyim", "sub_at": A(153), "sfx": [["impact", A(151)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep13-rfq-to-quote-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 13/17 RFQ to Quote (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 8.6},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.15},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 8.7, "to": 39.6},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.15, "to": 6.9}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 81], [145, 155]], "low": [[82, 144]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9 + S), "scale": 1.06}, {"type": "ease", "at": A(15 + S, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(151, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
