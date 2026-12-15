# Generates storyboard.json for Ep08 TR. Word ids are timeline ids (see words.timeline.json):
# 0-23 hook voice-over over real stock video (Mixkit, free licence), 24-28 face question,
# 29-76 reused intro + where-to-start, 77-146 body (TTS idx + 53), 147-157 CTA (face idx + 142).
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
  ("quotes", 0, None, "quotes.mp4", dict(instant=True, clean=True, lead=0, to=A(12, -0.1),
     kb=dict(s0=1.0, s1=1.04, r0=0, r1=0), stickers=[
     dict(text="3 usta, 3 teklif", static=True, x="c", y=150, size=92, bg="ink"),
     dict(text="hangisi *ucuz?*", static=True, x="c", y=280, size=92, bg="crimson", rot=-2),
     dict(text="metrekare", at=A(6), x=70, y=1250, size=70, bg="cobalt", rot=-3),
     dict(text="günlük", at=A(9), x=380, y=1390, size=70, bg="ink", rot=2),
     dict(text="götürü", at=A(11), x=640, y=1530, size=70, bg="crimson", rot=-2)])),
  ("puzzle", 12, None, "puzzle.mp4", dict(to=A(24, -0.3), wipe=["mustard", "cream", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     dict(text="Hangisi *ucuz?*", at=A(12), x="c", y=150, size=90, bg="ink"),
     dict(text="Format sizden çıkmazsa", at=A(19), x="c", y=1330, size=62, bg="ink", rot=-2),
     dict(text="KARŞILAŞTIRILAMAZ", style="stamp", at=A(23), x="c", y=1500, size=84, rot=-5)])),
  ("skills", 16 + S, None, "merge.jpg", dict(lead=-0.65, to=A(26 + S, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16 + S, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21 + S), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24 + S), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 77, 82, None, dict(lead=-0.6, bg="cobalt", stripe="mustard", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 08/17", at=A(77), x=110, y=380, size=56, bg="ink"),
     dict(text="SUPPLIER", at=A(79), x="c", y=620, size=150, bg="crimson", rot=-3),
     dict(text="*QUOTE REQUEST*", at=A(80), x="c", y=860, size=110, bg="ink", rot=2)])),
  ("package", 82, 99, "package.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="teklif *paketi*", at=A(84), x="c", y=110, size=80, bg="ink", rot=-2),
     dict(text="güncel çizim", at=A(88), x=50, y=1150, size=60, bg="cobalt", rot=-3),
     dict(text="şartname", at=A(91), x=520, y=1260, size=60, bg="ink", rot=2),
     dict(text="miktar", at=A(93), x=80, y=1380, size=60, bg="crimson", rot=-2),
     dict(text="kalite + ticari şartlar", at=A(95), x=200, y=1500, size=60, bg="ink", rot=2)])),
  ("blueprint", 99, 104, "blueprint.mp4", dict(wipe=["mustard", "crimson", "cobalt"], stickers=[
     dict(text="Revizyon ≠ *ERP*", at=A(100), x="c", y=110, size=84, bg="ink", rot=-2),
     dict(text="DURUR", style="stamp", at=A(103), x="c", y=1250, size=130, rot=-6)])),
  ("inventory", 104, 112, "inventory.mp4", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="Eksik olan *her şey*", at=A(104), x="c", y=110, size=78, bg="ink", rot=-2),
     dict(text="+ nereden gelmeli", at=A(108), x="c", y=1300, size=66, bg="cobalt", rot=2)])),
  ("forklift", 112, 120, "forklift.mp4", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Onaylı *tedarikçiler*", at=A(112), x="c", y=110, size=78, bg="ink", rot=-2),
     dict(text="tek kaynak?", at=A(116), x=80, y=1250, size=72, bg="crimson", rot=-3),
     dict(text="UYARI", style="stamp", at=A(119), x=520, y=1420, size=100, rot=-5)])),
  ("email", 120, 131, "email.jpg", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Her tedarikçiye *taslak*", at=A(120), x="c", y=110, size=70, bg="ink", rot=-2),
     dict(text="göndermez", style="stamp", at=A(127), x="c", y=1200, size=110, rot=-5),
     dict(text="maili *siz* atarsınız", at=A(128), x="c", y=1430, size=70, bg="cobalt", rot=2)])),
  ("calc", 131, 142, "calc.mp4", dict(wipe=["crimson", "cream", "cobalt"], stickers=[
     dict(text="Aynı *format*", at=A(131), x="c", y=110, size=88, bg="ink", rot=-2),
     dict(text="kodla karşılaştırır", at=A(136), x="c", y=1250, size=70, bg="crimson", rot=2),
     dict(text="gerekçeli öneri", at=A(139), x="c", y=1420, size=70, bg="ink", rot=-2)])),
  ("sign", 142, None, "sign.mp4", dict(to=A(147, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Kararı *satın almacı* verir", at=A(142), x="c", y=110, size=72, bg="ink", rot=-2),
     dict(text="insan onayı", style="stamp", at=A(144), x="c", y=1250, size=96, rot=-5)])),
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
    if bid == "puzzle":
        events.append({"id": "hook", "fx": "title.hook", "from": A(24, -0.3), "to": A(28, 0.2, "end"),
                       "lines": ["Tedarikçi tekliflerini", "nasıl karşılaştırıyorsunuz?"], "accent_word": "nasıl", "sfx": [["impact", A(24, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 08/17", title="Supplier Quote Request", dept="SATIN ALMA")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(147, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(153), "sub": "DM'den göndereyim", "sub_at": A(155), "sfx": [["impact", A(153)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep08-supplier-quote-request-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 08/17 Supplier Quote Request (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 12.0},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.75},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 12.2, "to": 47.91},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.75, "to": 7.57}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 82], [147, 157]], "low": [[83, 146]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9 + S), "scale": 1.06}, {"type": "ease", "at": A(15 + S, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(153, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
