# Generates storyboard.json for Ep03 TR. Word ids are timeline ids (see words.timeline.json):
# 0-5 hook (face), 6-53 reused intro + where-to-start, 54-128 body (TTS), 129-139 CTA (face).
import json, copy
A = lambda w, o=0.0, e="start": {"w": w, "e": e, "o": o}
ep2 = json.load(open("../../02-data-consolidate/build-tr/storyboard.json"))
ev2 = {e["id"]: e for e in ep2["events"]}

events = [
  {"id": "hook", "fx": "title.hook", "from": 0, "to": A(5, 0.2, "end"),
   "lines": ["Eski sisteminizin", "bağlantısı yok mu?"], "accent_word": "yok", "sfx": [["impact", 0]]},
]
badge = copy.deepcopy(ev2["episode"]); badge.update(kicker="BÖLÜM 03/17", title="Custom Connector", dept="IT VE VERİ"); events.append(badge)

# Collage beats: (id, from_word, next_word, src, extra)
beats = [
  ("skills", 16, None, "merge.jpg", dict(lead=-0.65, to=A(26, 0.2, "end"), wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(text="CLAUDE FOR MANUFACTURING", at=A(16, 0.1), x="c", y=270, size=60, bg="ink"),
     dict(text="*17* beceri", at=A(21), x="c", y=1240, size=150, bg="crimson"),
     dict(text="tek tek", at=A(24), x="c", y=1440, size=80, bg="cobalt", rot=3)])),
  ("name", 54, 63, "legacy.jpg", dict(lead=-0.6, stickers=[
     dict(text="Bölüm 03/17", at=A(54), x=110, y=250, size=52, bg="cobalt"),
     dict(text="Custom", at=A(56), x="c", y=360, size=170, bg="crimson"),
     dict(text="*Connector*", at=A(57), x="c", y=560, size=170, bg="ink", rot=2),
     dict(text="hazır bağlantı yok", style="stamp", at=A(60), x="c", y=1340, size=78, rot=-5)])),
  ("ladder", 63, 74, "ladder.jpg", dict(wipe=["cobalt", "cream", "crimson"], kb=dict(s0=1.12, s1=1.2, y0=-110, y1=110), stickers=[
     dict(text="*7* basamak", at=A(63), x="c", y=1120, size=140, bg="crimson", rot=-4),
     dict(num="1", text="Üretici MCP", at=A(70), x=600, y=420, size=62, bg="ink", rot=3)])),
  ("switch", 74, 81, "switch.jpg", dict(wipe=["mustard", "crimson", "cream"], stickers=[
     dict(text="Çoğu zaman", at=A(74), x=540, y=250, size=78, bg="cobalt"),
     dict(text="*zaten var*", at=A(76), x=540, y=380, size=108, bg="crimson", rot=3),
     dict(text="Yönetici açar ✓", style="stamp", at=A(79), x="c", y=1350, size=80, rot=-4)])),
  ("bridge", 81, 87, "bridge.jpg", dict(wipe=["cream", "cobalt", "mustard"], stickers=[
     dict(text="Sonra", at=A(81), x=90, y=470, size=60, bg="ink"),
     dict(num="2", text="Topluluk MCP", at=A(82), x=70, y=600, size=66, bg="cobalt", rot=-3),
     dict(num="3", text="Sınırlı API", at=A(84), x=520, y=840, size=66, bg="crimson", rot=3)])),
  ("readonly", 87, 95, "readonly.jpg", dict(wipe=["crimson", "mustard", "cobalt"], stickers=[
     dict(num="4", text="Salt-okunur görünüm", at=A(87), x=60, y=1200, size=64, bg="crimson", rot=-2),
     dict(num="5", text="ZAPIER köprüsü", at=A(92), x=330, y=1360, size=64, bg="mustard", fg="ink", rot=3)])),
  ("robot", 95, 99, "robot.jpg", dict(wipe=["cobalt", "mustard", "crimson"], stickers=[
     dict(num="6", text="Ekran otomasyonu", at=A(95), x=60, y=300, size=68, bg="cobalt", rot=-3),
     dict(text="son çare", style="stamp", at=A(97), x=560, y=470, size=92, rot=8)])),
  ("export", 99, 106, "export.jpg", dict(wipe=["crimson", "cream", "cobalt"], stickers=[
     dict(text="En alttaki seçenek", at=A(99), x=440, y=290, size=52, bg="ink", rot=2),
     dict(num="7", text="Planlı dışa aktarım", at=A(103), x="c", y=1330, size=70, bg="crimson", rot=-3)])),
  ("top", 106, 111, "ladder.jpg", dict(wipe=["mustard", "cobalt", "crimson"], origin_y=12, kb=dict(s0=1.45, s1=1.6, r0=1, r1=-1), stickers=[
     dict(text="Çalışan", at=A(106), x=120, y=760, size=100, bg="cobalt", rot=-4),
     dict(text="*en üst* basamak", at=A(108), x="c", y=920, size=110, bg="crimson", rot=2),
     dict(text="burada durur", style="stamp", at=A(110), x="c", y=1300, size=84, rot=-5)])),
  ("trade", 111, 119, None, dict(bg="cobalt", stripe="crimson", wipe=["cream", "crimson", "mustard"], kb=dict(s0=1, s1=1.08, r0=0, r1=0), stickers=[
     dict(text="Açıkça söyler", at=A(111), x=110, y=330, size=62, bg="ink"),
     dict(num="+", text="Ne kazanırsınız", at=A(112), x=80, y=520, size=96, bg="crimson", rot=-3),
     dict(num="₺", text="Maliyeti", at=A(113), x=220, y=770, size=96, bg="mustard", fg="ink", rot=2),
     dict(num="!", text="Nasıl bozulur", at=A(116), x=100, y=1020, size=96, bg="cream", fg="crimson", rot=-2)])),
  ("vault", 119, 123, "vault.jpg", dict(wipe=["crimson", "mustard", "cream"], stickers=[
     dict(text="Şifreler", at=A(119), x=80, y=250, size=120, bg="crimson", rot=-4),
     dict(text="*sohbete girmez*", at=A(121), x="c", y=1390, size=104, bg="ink", rot=2)])),
  ("approve", 123, None, "handshake.jpg", dict(to=A(129, 0.35), exit_wipe=True, wipe=["cobalt", "crimson", "mustard"], stickers=[
     dict(text="Siz + IT ekibi", at=A(124), x="c", y=1130, size=110, bg="cobalt", rot=-2),
     dict(text="onaylar", style="stamp", at=A(128), x="c", y=1330, size=104, rot=-6)])),
]
track = 20
for bid, w0, w1, src, extra in beats:
    lead = extra.pop("lead", -0.15)  # start earlier where the previous beat leaves bare ground (voice-only stretch)
    e = {"id": bid, "fx": "collage.scene", "from": A(w0, lead), "to": A(w1, 0.4) if w1 else None, "track": track}
    track = 41 - track
    if src: e["src"] = src
    e.update(extra)
    sfx = [["whoosh", A(w0, lead)]]
    for s in e["stickers"]:
        sfx.append(["stamp" if s.get("style") == "stamp" else "tick", s["at"]])
    e["sfx"] = sfx
    events.append(e)
    if bid == "skills":
        for k in ("screen", "admin", "setup"): events.append(copy.deepcopy(ev2[k]))

events.append({"id": "cta", "fx": "cta.comment", "from": A(129, -0.05), "to": "end", "line": "Bu beceri işinize yarar mı?",
               "word": "SKILL", "word_at": A(135), "sub": "DM'den göndereyim", "sub_at": A(137), "sfx": [["impact", A(135)]]})

sb = {k: ep2[k] for k in ("avatar", "tail_hold_sec", "palette", "fonts", "labels")}
sb.update({
  "video_id": "ep03-custom-connector-tr", "lang": "tr-TR",
  "topic": "Claude for Manufacturing · 03/17 Custom Connector (TR)",
  "segments": [
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 0, "to": 2.5},
    {"avatar": "assets/avatar_hello.webm", "voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 0, "to": 5.42},
    {"voice": "assets/voice_intro.wav", "words": "words_intro.json", "from": 5.42, "to": 23.9},
    {"voice": "assets/voice_tts.wav", "words": "words_tts.json", "from": 2.75, "to": 39.3},
    {"avatar": "assets/avatar_face.webm", "voice": "assets/voice_face.wav", "words": "words_face.json", "from": 2.55, "to": 7.13}],
  "words_file": "words.timeline.json",
  "captions": {"max_words": 3, "off": [[0, 57], [129, 139]], "low": [[58, 128]], "low_y": 1560},
  "camera": [{"type": "cut", "at": A(9), "scale": 1.06}, {"type": "ease", "at": A(15, 0, "end"), "scale": 1.0, "dur": 0.3},
             {"type": "cut", "at": A(135, -0.05), "scale": 1.08}],
  "events": events,
})
json.dump(sb, open("storyboard.json", "w"), ensure_ascii=False, indent=1)
print(len(events), "events")
