# Devam notları: Claude for Manufacturing serisi (TR + EN)

Yeni bir oturum bu dosyayı okuyup kaldığı yerden devam eder. Son güncelleme: 2026-12-11, Ep06 TR'den sonra.

## Sevim'in talepleri (kalıcı)
- **Avatar:** HeyGen'deki son siyah kazaklı görünüm "Sevim -- 12".
  - Avatar id `2299a2b6fe7d460f92ebe1bd0e6acb0f`.
  - Ses `b75676306b774a8cac435795353f620c` (klon; Türkçeyi de okur).
  - Ep01 TR'deki eski görünüm (kadife üst) ve eski ses bununla **karıştırılmaz**.
- **En ucuz modeller:**
  - HeyGen avatar: `avatar_iii`, webm (şeffaf arka plan), yaklaşık $0.60/dk.
  - Ses: TTS. Ücretsiz Turbo kotası (3 üretim) bitti; artık `heygen-voice-1` kullanılıyor (yaklaşık 1 sent).
  - Higgsfield görsel: `gpt_image_2_6`, medium, 2k, 9:16. Görsel başına 1.75 kredi. Varsayılan model 7 kredi; kullanma.
  - Higgsfield video: hook klipleri için **onaylı** (2026-12-11, Ep07'den itibaren, bkz. "Hareketli hook"). En ucuz çalışan video modelini kullan; fiyatı `canvas_run confirm=false` ile al ve bölüm başına harcamayı notlara yaz. Hook dışında video üretme.
- **Yüz sadece hook ve CTA'da.** Konuşma ama yüz olmayan kısımlar (intro sonrası, gövde) sadece sesle yapılır; avatar kredisi harcanmaz.
- **Görseller:**
  - Tekrar etmesin. Sadece Sevim'in verdiği fabrika fotoğraflarını koyma.
  - Her bölüm için Higgsfield'da **yeni** kolaj görselleri üret.
  - Tarz: After Effects / animatör hissi, renk katmanı bol. @kaye.creatives referansından esinlenilir ama kopyalanmaz.
- **CTA:** "Bu beceri işinize yarar mı? Yorumlara SKILL yazın, size DM'den göndereyim." İngilizcesi: "Comment SKILL and I'll DM it to you."
- **Görünüm:** Flicker / film1954 görünümü istenmedikçe kullanılmaz.
- **Gizlilik:** Gerçek müşteri verisi yok, sadece kurgusal örnek veri. Anahtarlar sohbete ve repoya girmez; HeyGen anahtarını proxy ekler (`X-Api-Key: dummy`).

## Marka
- **Palet "A Private Affair"** (`style/palette-noir.json`):

  | Renk | Hex |
  |---|---|
  | midnight_ink | `#1A1B22` |
  | espresso_wood | `#4D382C` |
  | cobalt_night | `#0D0E44` |
  | crimson_rouge (ana vurgu) | `#C41E3A` |
  | tweed_grey | `#6A6B71` |
  | vintage_cream | `#F0EBD4` |

  Kolaj sahnelerinde ek olarak hardal `#F2B33D` ve teal `#2E8C8C` kullanılır.
- **Fontlar:** Barlow Condensed, kalın italik (`engine/assets/fonts/barlow-condensed`). Storyboard'da `fonts`:
  `{"display":"'Barlow Condensed', sans-serif","serif":"'Barlow Condensed', sans-serif","mono":"'Barlow Condensed', sans-serif","display_style":"italic","face":"barlow-condensed"}`.
- **Higgsfield görsel istem kalıbı:**
  > Vertical 9:16 mixed-media paper collage illustration, After Effects explainer style. <SAHNE>. Background textured crimson red (#C41E3A) / cobalt navy (#0D0E44) / cream (#F0EBD4) paper with halftone dots/sunburst. Sticker white outlines, risograph grain, bold flat colors. No text, no letters, no logos.
- **Ep03 görselleri** şu Higgsfield panosunda: https://higgsfield.ai/canvas/b455304f-53d1-409a-84a7-8add1695ffa2
  - Üretim yolu: `canvas_add` (generation düğümü, model `gpt_image_2_6`) → `canvas_run` (önce `confirm=false` ile fiyat) → `canvas_read include_results`.

## Video formatı (v5, Ep03 TR ile onaylandı)
1. **Hook (yüz, ~2.5 sn).** 0. karede başın üstünde soru (thumbnail), `title.hook`.
2. **Intro (yüz, 5.4 sn).** "Merhaba, ben Sevim…". Hazır klip `02-data-consolidate/build-tr/assets/avatar_hello.webm` + `voice_intro.wav` + `words_intro.json`. Üstünde `badge.episode` "BÖLÜM NN/17 · <skill>".
3. **Intro devamı + "nereden başlanır" (sadece ses, 18.5 sn).**
   - Kolaj "17 beceri".
   - Ekran kaydı (`screen-tr.mp4`): Sol menü › Özelleştir › Eklentiler.
   - Yönetici `ui.toggle`.
   - "Set us up" `ui.chat`.
4. **Gövde (sadece ses, TTS, ~35 sn).** Her 3–6 sn'de bir yeni `collage.scene`:
   - renkli kağıt şerit geçişi, Ken Burns, gren;
   - sözle eş zamanlı zıplayan sticker yazılar, numaralı etiketler, damgalar ("SON ÇARE", "ONAYLAR").
   - Altyazılar aşağıda (`low_y` 1560).
5. **CTA (yüz).** `cta.comment` + "DM'den göndereyim".

- **Timeline kelime numaraları** (hook 6 kelimeyse): 0–5 hook, 6–53 hazır intro, 54+ gövde, sonra CTA.
- **Ep03 örneği:** `03-custom-connector/build-tr/make_storyboard.py`. Yeni bölüme bunu kopyalayıp sahneleri değiştirerek başla.

## Viral hook tekniği (Ep04'ten itibaren her bölümde)
Sevim'in isteği: Kahveyi kar deliğine dökme videosu gibi "tatmin edici fiziksel süreç" hook'u, ardından konuşma.
- **0–6 sn (sadece ses + gerçekçi görsel):**
  - Gündelik/atölye malzemesi ile şaşırtıcı bir süreç: renkli reçine bir kalıba dökülür.
  - 0. karede thumbnail sorusu (`static` sticker) zaten ekranda.
  - Söylenen her kaynak için bir etiket zıplar (PDF çizim, Excel…).
- **Sonuç anı (~3 sn):** Sürecin çıktısı (blok), içinde bir "kusur" (2 boşluk) ve damga "2 EKSİK BİLGİ".
- **Yüz:** Soru ("Eksiği ne zaman fark ediyorsunuz?"), ardından hazır intro, gövde ve CTA.
- **Motor:** `collage.scene`'de
  - `instant:true`: wipe yok, ilk kare tam.
  - `clean:true`: fotoğrafta halftone yok.
  - sticker `static:true`: 0. karede görünür.
  - `src` artık `.mp4` de olabilir: AI klip gelince jpg yerine koy.
- **Görsel:** Higgsfield `gpt_image_2_6` fotogerçekçi istem ("Photorealistic vertical macro shot, satisfying ASMR video aesthetic…").
- **Hareketli hook (Sevim'in kalıcı isteği, 2026-12-11: "Videoları bundan sonra hareketli hook yap"):**
  - Ep07'den itibaren her bölümün hook sahneleri **hareketli AI video klip** olur; durağan fotoğraf + Ken Burns artık yok.
  - Akış: önce `gpt_image_2_6` fotogerçekçi başlangıç karesi → aynı panoda image-to-video düğümü (başlangıç karesi bağlı) → mp4'ü indir, 1080x1920'ye kırp → `collage.scene` `src` olarak ver (motor video destekliyor; `instant`/`clean`/`static` sticker'lar aynen çalışır).
  - Klip süresi hook sesine yetmeli (~5 sn'lik 2 klip ≈ 10 sn hook). Gerekirse klip hızını `data-playback-rate` ile ayarla veya son kareyi dondur.
  - Ses klipten alınmaz (sessiz); hook sesi TTS'ten gelir.
  - Video modelleri: kling-v2-5-turbo girişi `input_images` (start_image değil); seedance_pro_fast. Ep04'te fiyat önizlemesi 422 verdi; olursa başka ucuz model dene veya `generate_video` + `estimate_video_cost` kullan.
- **Yapılan hook'lar:**
  - Ep04: reçine kalıba dökülür, blokta 2 boşluk = 2 eksik bilgi.
  - Ep05: kavanoza katman katman renkli kum dökülür; katmanlar malzeme/makine/hazırlık/kâr, etiketler = kaynak. Board: https://higgsfield.ai/canvas/fbe77b26-3797-4220-b4d1-3354a733708d
  - Ep06: kruvasan kumpasla ölçülür (nominal 120 ±2, ölçülen 124 → UYGUNSUZ), sonra karantina şeritli tepsi ("20 adet daha, bir kısmı rafta"). Board: https://higgsfield.ai/canvas/86589e61-3208-4357-9f71-f71fe73bacb2
- **Fikir havuzu, sonraki bölümler için:**
  - Data Consolidate: 5 renkli sıvı tek bardakta birleşir.
  - Breakdown: makineden rapora domino.
  - Custom Connector: buzdaki veriyi sıcak suyla çıkar.

## Üretim adımları (TR bölümü)
1. **Metin:** `NN-slug/script.tr.md`. Gövdede adı geçen skill'in gerçek işlevi kullanılır (skill açıklaması); abartı yok, insan onayı vurgulanır.
2. **TTS, iki kez** (`POST https://api.heygen.com/v3/models/audio/tts`, `with_timestamps:true`, `language:"tr"`):
   - (a) hook + gövde + CTA tek metin, gövde buradan kullanılır;
   - (b) hook + CTA, avatar için.
   - Script: `python3 engine/heygen_tts.py <ad> "<metin>" words_x.json`.
3. **Avatar:**
   - (b)'yi `POST /v3/assets` ile yükle.
   - `POST /v3/videos` gövdesi: `{type:"avatar", avatar_id, audio_asset_id, engine:{type:"avatar_iii"}, resolution:"1080p", aspect_ratio:"auto", output_format:"webm"}`.
   - `GET /v3/videos/{id}` → `video_url`.
4. **Görseller:** Higgsfield'da 8–10 kolaj. 1080x1920 jpg olarak `build-tr/assets/broll/`'a koy.
5. **Storyboard ve render:**
   - `python3 make_storyboard.py`
   - `node engine/build.mjs <build-tr>`
   - `node /root/.claude/skills/hyperframes/scripts/plugin-cli.mjs lint|snapshot --at …|render . --quality delivery --fps 30 --workers 4 -o out/raw.mp4`
6. **Bitirme:** `engine/finish.sh out/raw.mp4 out/epNN-slug-tr.mp4`. −14 LUFS, en fazla 10 Mbit/s, faststart. Bu olmadan dosya 200 MB+ oluyor ve uygulamada ses kesiliyor.
7. **QA:**
   - ffprobe (1080x1920, 30 fps)
   - blackdetect, ebur128
   - geçiş anlarından kareler
   - Türkçe büyük harf "İ" kontrolü (storyboard'da `lang: "tr-TR"`; İngilizce kelimeleri büyük harfle yaz)
8. **Teslim ve commit:** Videoyu gönder, commit et (medya hariç), `claude/heysirio-video-analysis-vlnbxd` branch'ine push et.

## Durum
| Bölüm | TR | EN |
|---|---|---|
| 01 Onboarding | ✅ (eski görünüm) | ✅ eski format |
| 02 Data Consolidate | ✅ Sevim -- 12, v4 | ✅ eski format |
| 03 Custom Connector | ✅ **v5 kolaj** (67.5 sn) | ✅ eski format |
| 04 Customer Inquiry Intake | ✅ **v5 + viral hook** (77 sn) | ✅ eski format |
| 05 Quote Build | ✅ **v5 + viral hook** (78 sn) | ✅ eski format |
| 06 NCR Write-up | ✅ **v5 + viral hook** (76 sn) | ✅ eski format |
| 07 Root Cause & CAPA | 🟡 önizleme hazır (77.6 sn); hareketli hook klipleri bekleniyor | ✅ eski format |
| 08 Supplier Quote Request | ✅ **gerçekçi stil** (79 sn) | ⏳ |
| 09 Breakdown Diagnosis | ✅ **gerçekçi stil** (72 sn) | ⏳ |
| 10 Daily Production Report | ✅ **gerçekçi stil** (71 sn) | ⏳ |
| 11 Design Space Explore | ✅ **gerçekçi stil** (74 sn) | ⏳ |
| 12 Trade Study Report | ✅ **gerçekçi stil** (73 sn) | ⏳ |
| 13 RFQ to Quote (zincir) | ✅ **gerçekçi stil** (70 sn) | ⏳ |
| 14 Inspection to CAPA (zincir) | ✅ **gerçekçi stil** (69 sn) | ⏳ |
| 15–17 | ⏳ (metinler hazır) | ⏳ (metinler hazır) |

"Eski format" EN videoları v5 kolaj stilinde değil. Sevim isterse v5'e yeniden yapılır: Sevim -- 12, yeni Higgsfield görselleri, İngilizce TTS.

## Bilinen notlar
- "Nereden başlanır" ekran kaydı İngilizce arayüzden.
- Intro sesi ücretsiz Turbo ile, gövde ücretli Voice 1 ile seslendirildi; hafif tını farkı olabilir.
- **Ep07'yi bitirmek için (hareketli hook):**
  - Pano: https://higgsfield.ai/canvas/c8d4a35a-7ff5-46a1-96c0-c420ab421298. Video düğümleri `kling2_6`, 5 sn, 9:16, 10 kredi/klip (giriş adı `input_images`, start_image değil): snip `c48b0fa4-9a73-472a-bab5-e752a343c7c4`, pull `536fa70f-b852-486b-ae89-079bd6851456`.
  - 2026-12-13/14'te Higgsfield'da 9 görselden sonra tüm işler (görsel + video) art arda `failed` döndü; bakiye araçları boş yanıt verdi. Muhtemel neden kredi bitmesi; Sevim kontrol edecek.
  - Klipler gelince: mp4'ü indir → `assets/broll/snip.mp4` (en az 4.7 sn) ve `pull.mp4` (en az 6.6 sn; gerekirse `setpts=1.35*PTS` + `tpad=stop_mode=clone`), 1080x1920 kırp, sessiz. `make_storyboard.py` mp4 varsa otomatik kullanır → build → render → finish → `ep07-root-cause-capa-tr.mp4`.
  - Saatler ve kanıt terazisi görselleri üretilemedi; bu iki sahne görselsiz kağıt kolaj + sticker olarak yapıldı.
- Ep07 harcaması: HeyGen yaklaşık $0.10; Higgsfield 15.75 kredi (9 görsel başarılı); başarısız işlerin ücretlenip ücretlenmediği bilinmiyor.
- Ep06 harcaması: HeyGen yaklaşık $0.10; Higgsfield 17.5 kredi (9 görsel, 1'i tekrar çalıştırıldı).
- Sticker notu: vurgu (`*...*`) rengi hardal; hardal zeminli sticker'da vurgulu kelime kaybolur. Vurgulu sticker'larda bg ink/cobalt/crimson kullan.
- Ep05 harcaması: HeyGen yaklaşık $0.10; Higgsfield 17.5 kredi (10 görsel, 2'si tekrar çalıştırıldı).
- Ep04 harcaması: HeyGen yaklaşık $0.10 (2 TTS + 7.4 sn avatar); Higgsfield 17.5 kredi (10 görsel).
- Ep03 harcaması: HeyGen yaklaşık $0.06; Higgsfield 17.5 kredi. HeyGen bakiyesi yaklaşık $4.79.

## Görsel stil değişikliği (Sevim, 2026-12-15)
- "Pop art görsellerinden daha gerçekçi günlük yaşam resimlerine dön." Ep08'den itibaren b-roll: fotogerçekçi, belgesel/samimi çekim, doğal ışık, sade renk; pop-art/kolaj dokusu yok. Sticker yazılar kalabilir ama sade.
- Higgsfield `gpt_image_2_6` varsayılanı artık low/1k = 0.75 kredi.

## Ep08 durumu (2026-12-15)
- build-tr hazır: voice_tts.wav (47.9 sn, hook 0–23, gövde 24–93), voice_face.wav + avatar_face.webm (7.57 sn; soru 0–4, CTA 5–15, SKILL=11, size=13). HeyGen video e29c6f58242717b9dce69213087c08df.
- Hook: "Üç ustadan boya teklifi aldım. Biri metrekareyle, biri günlükle, biri götürü..." → "formatı siz vermezseniz, karşılaştıramazsınız."
- Board: https://higgsfield.ai/canvas/05128077-def4-41ad-9c1e-3e4432ae7753 — compare.jpg + email.jpg üretildi; diğer 7 görsel ve 2 hook klibi (quotesv, neatv) Higgsfield kredisi bitince başarısız oldu.
- Harcama: HeyGen ~$0.10, Higgsfield 1.5 kredi.

## Ücretsiz görüntü kaynağı: Mixkit (Ep08'den itibaren varsayılan)
- Higgsfield kredisi bitti; Pexels yeni API anahtarı vermiyor. Mixkit: ücretsiz, ticari kullanım serbest, filigransız, anahtar gerekmez.
- Arama: `https://mixkit.co/free-stock-video/<etiket>/` sayfasındaki `href="/free-stock-video/<slug>-<id>/"` → video `https://assets.mixkit.co/videos/<id>/<id>-720.mp4` (1080 yok).
- Dikeye: `crop=ih*9/16:ih:(iw-ih*9/16)*<x oranı>:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,fps=30`, sessiz, 12 sn.
- Seçmeden önce 360p önizlemelerin orta karelerinden tek bir etiketli kontak sayfası yap ve bir kez bak (token tasarrufu).
- Ep08 klipleri: quotes 45926, puzzle 46504, package 22827, blueprint 23406, inventory 4705, forklift 45848, calc 47416, sign 38512 (+ Higgsfield email.jpg).
- Hareketli hook artık stok videoyla karşılanıyor (ücretsiz).
- Ep08 son: 79.2 sn, −14.0 LUFS, moov@36, siyah kare yok. Harcama: HeyGen ~$0.10, Higgsfield 1.5 kredi.

## Ep09 (2026-12-15)
- Hook: araba arızası/usta ("Ses ne zaman başladı? En son ne değişti?") → fabrika makinesi ("süre tamirde değil, nedeni bulmakta").
- Mixkit: car 13270, machine 17675, estop 2244, screens 46746 (x=0.95), notes 4953 (zaten dikey, sadece ölçekle), lathe 2235, team 23693, panel 2243, tech 4716.
- Kırpma uyarısı: yatay klipte konu kenardaysa x oranını ayarla; bazı Mixkit klipleri dikey gelir.
- Kalıp: önceki bölümün make_storyboard.py'sini kopyala; SHIFT = (hook + yüz sorusu kelime sayısı) − 6; gövde ofseti = SHIFT + 48 + 6 − hook kelime sayısı... en kolayı build sonrası words.timeline.json'dan id'leri kontrol etmek.
- 72.3 sn, −14.0 LUFS, moov@36, siyah kare yok. Harcama: HeyGen ~$0.10, görüntü $0.

## Ep10 (2026-12-25)
- Hook: fırıncı 04:00'te kalkar, ekmek hazır → sabah raporu da hazır olmalı, siz karar verin.
- Mixkit: bread 43039, paper 41188, graph 22835, line 14785 (x=0.05), robot 47257, boxes 20770, calc 38490, team 46442.
- 71.2 sn, −14.0 LUFS, moov@36, siyah kare yok. Harcama: HeyGen ~$0.10, görüntü $0.

## KURALLAR (Sevim, 2026-12-25) — her bölümde uy
- **Higgsfield'ı izin almadan KULLANMA** (görsel ya da video). Görüntü kaynağı: ücretsiz Mixkit videoları ve repodaki mevcut görseller.
- **Hook konusu hedef kitleden olmalı:** fabrika, üretim, mühendis, bakım, satın alma, muhasebeci, girişimci, ofis/iş hayatı. Fırıncı, ayakkabıcı gibi ilgisiz meslekler yok. (Ep10 fırıncı hook'u Sevim'in onayıyla kaldı.)

## Ep11 (2026-12-25)
- Hook (hedef kitleden): "Çoğu mühendis tek bir tasarım çizer, onaylatır ve sorunu üretimde görür..." → farklı kalınlıklar yan yana.
- Mixkit: drafting 16556, cad 29997 (dikey; hook 0–5 sn, cadlap = aynı klibin 6. sn'sinden), model 21484 (torna), meeting 21231, gears 32651, plans 36919, engineer 21228.
- Uyarı: segment sınırı kelime bitişinden önceyse kelime düşer → `to` değerini son kelimenin `end`'inden sonraya koy; build sonrası id'leri mutlaka kontrol et.
- 74.3 sn, −14.0 LUFS, moov@36, siyah kare yok. Harcama: HeyGen ~$0.15 (hook değişti, ses iki kez), görüntü $0, Higgsfield 0.

## Ep12 (2026-12-25)
- Hook (hedef kitleden): "Toplantıda üç seçenek var ve genelde en yüksek sesle konuşan kazanır. Ağırlıklar biraz değişince kazanan değişiyorsa bu karar değil, tahmindir."
- Ep10 şablonu birebir uydu (hook 22 + yüz sorusu 7 kelime → SHIFT=23, gövde +55, CTA +138).
- Mixkit: argue 46677, conf 23116, charts 24057, list 4806, calc 17415, graphs 42665 (x=0.3), present 42648, papers 46682, team 49288.
- 73.1 sn, −14.0 LUFS, moov@36, siyah kare yok. Harcama: HeyGen ~$0.10, görüntü $0, Higgsfield 0.

## Ep13 (2026-12-25)
- Hook (satış ekibi): "Müşteri teklif istedi. Satış ekibi bir hafta boyunca çizim, maliyet ve rota arıyor. Bu arada müşteri rakipten teklifi çoktan almış oluyor."
- Hook 21 + yüz sorusu 5 kelime → SHIFT=20, gövde +53, CTA +140 (SKILL 151, size 153 Ep10 ile aynı).
- Mixkit: busy 35903 (x0.55), rival 46755 (x0.62), typing 41171, drawing 1439 (x0.12), email 46976, days 38501, cost 47416, lathe 21487, sign 23115 (x0.3). 100314 720p bozuk.
- HeyGen yüz videosu build'den önce hazır olmayabilir; build "avatar_face.webm ENOENT" verirse indirmeyi bekle.
- 70.3 sn, −14.0 LUFS, moov@36, siyah kare yok. Harcama: HeyGen ~$0.10, görüntü $0, Higgsfield 0.

## Ep14 (2026-12-26)
- Hook (kalite ekibi): "Aynı hata üçüncü kez geldi. Geçen sefer düzeltici faaliyet kapatılmıştı, ama kimse tutup tutmadığına bakmadı. Şimdi müşteri 8D raporu bekliyor."
- Hook 20 + yüz sorusu 7 kelime → SHIFT=21, gövde +55, CTA +132 (SKILL 145, size 147).
- Mixkit: grind 47298, walk 23378, micro 47783, causes 46747 (x0.8), sign 4765 (x0.2); önceki bölümlerden tekrar: screens (Ep09), days (Ep13), papers (Ep12).
- Uyarı: Ep10 şablonundaki A(151)/A(145) değiştirmeleri zincirlenince kamera kesmesi de kayıyor → build sonrası `"type": "cut"` satırını kontrol et (SKILL anında olmalı).
- 68.7 sn, −14.0 LUFS, moov@36, siyah kare yok. Harcama: HeyGen ~$0.10, görüntü $0, Higgsfield 0.
