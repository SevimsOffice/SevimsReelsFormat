# Generates storyboard.json for Ep04 TR. Word ids are timeline ids (see words.timeline.json):
# 0-19 satisfying hook voice-over (resin pour -> block with two voids), 20-26 face question,
# 27-74 reused intro + where-to-start, 75-158 body (TTS), 159-169 CTA (face).
# New in Ep04: the video opens on a real-looking "satisfying process" shot (viral hook technique) before the face.
import json, copy
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 21  # intro ids here = Ep02/Ep03 intro ids + 21 (hook is 27 words instead of 6)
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
  ("pour", 0, None, "pour.jpg", dict(instant=True, clean=True, lead=0, to=A(10, 0.45),
     kb=dict(s0=1.0, s1=1.24, y0=0, y1=70, r0=0, r1=0), origin_y=62, stickers=[
     dict(text="Teklif talebindeki", static=True, x="c", y=190, size=78, bg="ink"),
     dict(text="*eksikleri* kim yakalıyor?", static=True, x="c", y=300, size=92, bg="crimson", rot=-2),
     dict(text="PDF çizim", at=A(0, 0.05), x=60, y=640, size=70, bg="cobalt", rot=-4),
     dict(text="40 satırlık EXCEL", at=A(2), x=330, y=820, size=70, bg="mustard", fg="ink", rot=3),
     dict(text="Telefon fotoğrafı", at=A(5), x=60, y=1000, size=70, bg="crimson", rot=-2),
     dict(text="4. maildeki şart", at=A(7), x=380, y=1180, size=70, bg="cream", fg="crimson", rot=4)])),
  ("block", 10, None, "block.jpg", dict(to=A(20, -0.34), wipe=["mustard", "cobalt", "crimson"], clean=True,
     kb=dict(s0=1.04, s1=1.14, r0=0, r1=0), stickers=[
     dict(text="Tek kalıp ✓", at=A(11), x="c", y=260, size=96, bg="cobalt", rot=-3),
     dict(text="?", at=A(16), x=250, y=600, size=130, bg="crimson", rot=-6),
     dict(text="?", at=A(17), x=650, y=860, size=130, bg="crimson", rot=5),
     dict(text="2 eksik bilgi", style="stamp", at=A(18), x="c", y=1420, size=96, rot=-5)])),
  ("skills", 37, None, "merge.jpg", dict(lead=-0.65, to=A(47, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(37, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(42), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(45), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 75, 80, None, dict(lead=-0.6, bg="crimson", stripe="cobalt", wipe=["cream", "cobalt", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 04/17", at=A(75), x=110, y=330, size=56, bg="ink"),
     dict(text="CUSTOMER", at=A(77), x="c", y=560, size=150, bg="cobalt", rot=-2),
     dict(text="INQUIRY", at=A(78), x="c", y=760, size=150, bg="cream", fg="crimson", rot=2),
     dict(text="*INTAKE*", at=A(79), x="c", y=960, size=150, bg="ink", rot=-2)])),
  ("formats", 80, 97, "chaos.jpg", dict(wipe=["mustard", "crimson", "cobalt"], kb=dict(s0=1.06, s1=1.18, y0=-40, y1=40), stickers=[
     dict(text="Nasıl gelirse gelsin", at=A(80), x="c", y=200, size=66, bg="ink"),
     dict(num="1", text="Çizim paketi", at=A(86), x=60, y=1000, size=64, bg="cobalt", rot=-3),
     dict(num="2", text="EXCEL listesi", at=A(88), x=500, y=1120, size=64, bg="mustard", fg="ink", rot=3),
     dict(num="3", text="Portal çıktısı", at=A(90), x=80, y=1250, size=64, bg="crimson", rot=-2),
     dict(num="4", text="İşaretli çizim fotoğrafı", at=A(93), x="c", y=1380, size=60, bg="teal", rot=2)])),
  ("form", 97, 113, "trace.jpg", dict(wipe=["cobalt", "cream", "crimson"], stickers=[
     dict(text="Ölçü · adet · tarih", at=A(97), x="c", y=200, size=76, bg="crimson", rot=-2),
     dict(text="*tek* form", at=A(101), x="c", y=1180, size=130, bg="cobalt", rot=3),
     dict(text="dosya + sayfa no", style="stamp", at=A(108), x="c", y=1420, size=80, rot=-4)])),
  ("missing", 113, 123, "missing.jpg", dict(wipe=["cream", "crimson", "mustard"], stickers=[
     dict(num="?", text="Hiç yazılmamış", at=A(113), x=60, y=230, size=76, bg="ink", rot=-3),
     dict(num="≠", text="İki farklı yazılmış", at=A(116), x=60, y=1330, size=70, bg="cobalt", rot=2),
     dict(text="ayrı raporlar", style="stamp", at=A(121), x="c", y=1150, size=84, rot=-5)])),
  ("machine", 123, 133, "machine.jpg", dict(wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="Müşteriye sormadan önce", at=A(123), x="c", y=1000, size=64, bg="ink"),
     dict(text="Tezgâhınız *yapabilir mi?*", at=A(126), x="c", y=1130, size=80, bg="crimson", rot=-2),
     dict(text="kontrol ✓", style="stamp", at=A(131), x="c", y=1310, size=84, rot=4)])),
  ("questions", 133, 137, "questions.jpg", dict(wipe=["crimson", "cream", "cobalt"], stickers=[
     dict(text="Sorular", at=A(133), x=80, y=240, size=110, bg="crimson", rot=-4),
     dict(text="*gönderilmeye hazır*", at=A(134), x=80, y=400, size=84, bg="ink", rot=2)])),
  ("decision", 137, 152, "decision.jpg", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Ön karar", at=A(139), x="c", y=200, size=110, bg="crimson", rot=-3),
     dict(text="Teklif verilir mi?", at=A(142), x="c", y=1180, size=86, bg="cream", fg="cobalt", rot=2),
     dict(text="Hangi soru *kararı değiştirir*", at=A(146), x="c", y=1340, size=64, bg="ink", rot=-2)])),
  ("human", 152, None, "human.jpg", dict(to=A(159, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Müşteriye ne gider?", at=A(152), x=60, y=230, size=80, bg="ink", rot=-2),
     dict(text="siz karar verirsiniz", style="stamp", at=A(156), x="c", y=1380, size=88, rot=-5)])),
]
track = 20
for bid, w0, w1, src, extra in beats:
    lead = extra.pop("lead", -0.15)  # start earlier where the previous beat leaves bare ground (voice-only stretch)
    e = {"id": bid, "fx": "collage.scene", "from": A(w0, lead) if lead else 0, "to": A(w1, 0.4) if w1 else None, "track": track}
    track = 41 - track
    if src: e["src"] = src
    e.update(extra)
    sfx = [] if e.get("instant") else [["whoosh", A(w0, lead)]]
    for s in e["stickers"]:
        if s.get("static"): continue
        sfx.append(["stamp" if s.get("style") == "stamp" else "tick", s["at"]])
    e["sfx"] = sfx
    events.append(e)
    if bid == "block":
        events.append({"id": "hook", "fx": "title.hook", "from": A(20, -0.34), "to": A(26, 0.2, "end"),
                       "lines": ["Eksiği ne zaman", "fark ediyorsunuz?"], "accent_word": "fark", "sfx": [["impact", A(20, -0.34)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 04/17", title="Customer Inquiry Intake", dept="SATIŞ VE TEKLİF")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(159, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(165), "sub": "DM'den göndereyim", "sub_at": A(167), "sfx": [["impact", A(165)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep04-customer-inquiry-intake-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 04/17 Customer Inquiry Intake (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 9.0},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.85},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 11.75, "to": 48.85},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.85, "to": 7.43}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 78], [159, 169]], "low": [[79, 158]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(30), "scale": 1.06}, {"type": "ease", "at": A(36, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(165, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
