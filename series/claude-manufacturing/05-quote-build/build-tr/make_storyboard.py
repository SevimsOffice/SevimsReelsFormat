# Generates storyboard.json for Ep05 TR. Word ids are timeline ids (see words.timeline.json):
# 0-22 satisfying hook voice-over (layered sand jar = cost layers), 23-27 face question,
# 28-75 reused intro + where-to-start, 76-150 body (TTS), 151-161 CTA (face).
import json, copy
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
SHIFT = 22  # intro ids here = Ep02 intro ids + 22 (hook is 28 words instead of 6)
ep2 = json.load(open("../../02-data-consolidate/build-tr/storyboard.json"))
ev2 = {e["id"]: e for e in ep2["events"]}

def shifted(v):
    if isinstance(v, dict):
        if "w" in v and "e" in v: return {**v, "w": v["w"] + SHIFT}
        return {k: shifted(x) for k, x in v.items()}
    if isinstance(v, list): return [shifted(x) for x in v]
    return v

tag = lambda text, at, y, bg="ink", fg=None: dict(text=text, at=at, x=790, y=y, size=46, bg=bg, fg=fg, rot=0)
events = []
# Collage beats: (id, from_word, next_word, src, extra). The first two are the hook.
beats = [
  ("pour", 0, None, "pour.jpg", dict(instant=True, clean=True, lead=0, to=A(13, 0.45),
     kb=dict(s0=1.0, s1=1.14, y0=0, y1=30, r0=0, r1=0), origin_y=70, stickers=[
     dict(text="Bir teklif neden", static=True, x="c", y=170, size=84, bg="ink"),
     dict(text="*üç gün* sürüyor?", static=True, x="c", y=290, size=100, bg="crimson", rot=-2),
     dict(text="Malzeme = PO fiyatı", at=A(0, 0.05), x=60, y=1600, size=66, bg="crimson", rot=-3),
     dict(text="Makine saati = kapanmış işler", at=A(5), x=40, y=1400, size=58, bg="cobalt", rot=2),
     dict(text="Hazırlık *ayrı*", at=A(9), x=120, y=1200, size=70, bg="ink", rot=-2)])),
  ("jar", 13, None, "jar.jpg", dict(to=A(23, -0.3), wipe=["mustard", "cobalt", "crimson"], clean=True,
     kb=dict(s0=1.0, s1=1.03, r0=0, r1=0), stickers=[
     tag("Malzeme", A(13, 0.1), 1405, "crimson"),
     tag("Makine", A(13, 0.25), 1045, "cobalt"),
     tag("Hazırlık", A(13, 0.4), 725, "mustard", "ink"),
     tag("*Kâr*", A(15), 455, "ink"),
     dict(text="ayrı katman", at=A(18), x=640, y=330, size=60, bg="crimson", rot=4),
     dict(text="kaynağı belli ✓", style="stamp", at=A(21), x="c", y=1650, size=88, rot=-4)])),
  ("skills", 38, None, "merge.jpg", dict(lead=-0.65, to=A(48, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(38, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(43), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(46), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 76, 80, None, dict(lead=-0.6, bg="cobalt", stripe="crimson", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Bölüm 05/17", at=A(76), x=110, y=380, size=56, bg="ink"),
     dict(text="QUOTE", at=A(78), x="c", y=620, size=190, bg="crimson", rot=-3),
     dict(text="*BUILD*", at=A(79), x="c", y=860, size=190, bg="ink", rot=2)])),
  ("comps", 80, 96, "comps.jpg", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Benzer geçmiş işler", at=A(86), x=60, y=1060, size=70, bg="crimson", rot=-2),
     dict(num="✓", text="neyin benzediği", at=A(90), x=60, y=1200, size=62, bg="ink", rot=2),
     dict(num="≠", text="neyin farklı olduğu", at=A(92), x=60, y=1320, size=62, bg="cobalt", rot=-2)])),
  ("material", 96, 103, "material.jpg", dict(wipe=["cobalt", "cream", "crimson"], stickers=[
     dict(text="Malzeme", at=A(96), x=80, y=1180, size=110, bg="cobalt", rot=-3),
     dict(text="*gerçekten ödenen* fiyat", at=A(97), x=60, y=1350, size=70, bg="crimson", rot=2),
     dict(text="PO no ile", style="stamp", at=A(100), x=620, y=1060, size=84, rot=-6)])),
  ("hours", 103, 114, "stopwatch.jpg", dict(wipe=["mustard", "crimson", "cream"], stickers=[
     dict(text="Operasyon operasyon", at=A(105), x="c", y=1150, size=76, bg="ink"),
     dict(num="1", text="Hazırlık", at=A(108), x=80, y=1300, size=80, bg="mustard", fg="ink", rot=-3),
     dict(num="2", text="İşleme", at=A(110), x=560, y=1300, size=80, bg="cobalt", rot=3),
     dict(text="ayrı", style="stamp", at=A(112), x="c", y=1450, size=90, rot=-5)])),
  ("breaks", 114, 121, "boxes.jpg", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="Her adet kırılımı", at=A(114), x="c", y=1280, size=86, bg="ink", rot=-2),
     dict(text="hazırlık *yeniden dağıtılır*", at=A(117), x="c", y=1420, size=64, bg="crimson", rot=2)])),
  ("margin", 121, 128, "margin.jpg", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(text="Kâr marjı", at=A(121), x=470, y=1150, size=100, bg="mustard", fg="ink", rot=3),
     dict(text="gizlenmez", style="stamp", at=A(123), x=440, y=1320, size=84, rot=-5),
     dict(text="*ayrı* satır", at=A(124), x=520, y=1470, size=76, bg="crimson", rot=2)])),
  ("load", 128, 136, "calendar.jpg", dict(wipe=["cobalt", "crimson", "cream"], stickers=[
     dict(text="Teslim tarihi", at=A(128), x=80, y=180, size=96, bg="crimson", rot=-3),
     dict(text="gerçek *atölye yükü*", at=A(130), x=80, y=1010, size=72, bg="ink", rot=2),
     dict(text="kontrol ✓", style="stamp", at=A(134), x=560, y=1150, size=80, rot=-5)])),
  ("counter", 136, 145, "revise.jpg", dict(wipe=["mustard", "cobalt", "crimson"], stickers=[
     dict(text="Müşteri pazarlık ederse", at=A(136), x="c", y=170, size=70, bg="ink"),
     dict(text="değişiklik kaydı", style="stamp", at=A(140), x="c", y=1230, size=84, rot=-4),
     dict(text="*aynı* teklif güncellenir", at=A(142), x="c", y=1380, size=66, bg="cobalt", rot=2)])),
  ("sign", 145, None, "sign.jpg", dict(to=A(151, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Fiyatı *siz* belirlersiniz", at=A(145), x="c", y=200, size=80, bg="ink", rot=-2),
     dict(text="kanıtla", style="stamp", at=A(150), x=120, y=1340, size=110, rot=-6)])),
]
track = 20
for bid, w0, w1, src, extra in beats:
    lead = extra.pop("lead", -0.15)  # start earlier where the previous beat leaves bare ground (voice-only stretch)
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
    if bid == "jar":
        events.append({"id": "hook", "fx": "title.hook", "from": A(23, -0.3), "to": A(27, 0.2, "end"),
                       "lines": ["Rakamlarınız", "nereden geliyor?"], "accent_word": "nereden", "sfx": [["impact", A(23, -0.3)]]})
        badge = shifted(copy.deepcopy(ev2["episode"])); badge.update(kicker="BÖLÜM 05/17", title="Quote Build", dept="SATIŞ VE TEKLİF")
        events.append(badge)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(shifted(copy.deepcopy(ev2[k])))

events.append({"id": "cta", "fx": "cta.comment", "from": A(151, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(157), "sub": "DM'den göndereyim", "sub_at": A(159), "sfx": [["impact", A(157)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep05-quote-build-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 05/17 Quote Build (TR)",
  "segments": [
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 0, "to": 10.7},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.47},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 13.2, "to": 49.95},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.47, "to": 6.92}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 79], [151, 161]], "low": [[80, 150]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(31), "scale": 1.06}, {"type": "ease", "at": A(37, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(157, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
