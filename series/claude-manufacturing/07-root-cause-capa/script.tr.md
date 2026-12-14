# Bölüm 07/17 · Root Cause & CAPA (Türkçe)

Departman: Kalite · Skill: `root-cause-capa`

## Thumbnail yazısı (başın üstünde)
**Aynı hata neden hep geri dönüyor?**

## v5 + hareketli hook (Ep07 TR metni)
- **Hook, sadece ses, AI video: ot makasla kesilir / kökünden çekilir:** "Yabani ot. Üstünden keserseniz, iki hafta sonra geri gelir. Kökünden çekerseniz, bir daha gelmez. Fabrikadaki hatalar da böyle: parçayı ayırırsınız, ama kök yerinde kalır."
- **Yüz:** "Sizde aynı hata kaç kez geri döndü?"
- **[INTRO]**
- **Gövde (TTS):** "Yedinci beceri: Root Cause ve CAPA. Önce dört sistemdeki kanıtı tek bir zaman çizgisine dizer: sensör verisi, ölçümler, bakım kayıtları ve eski NCR'lar. Saatler uyuşmuyorsa, ilişki kurmayı reddeder. Sonra kontrolleri gözle değil, kodla yapar: SPC kayması; lota, vardiyaya, makineye ve takım değişimine göre kümelenme. Tek bir hüküm vermez; olası nedenleri sıralar. Her birinin lehine ve aleyhine kanıtı, ve onu doğrulayacak testi yazar. 8D taslağını hazırlar. Malzeme şüpheliyse, tedarikçi bayrağını kaldırır. Kararı yine ekip verir."
- **CTA (yüz):** standart.

## İlk taslak: HeyGen için okunacak metin
> Aynı hatayı düzeltiyorsunuz, ama hata neden hep geri dönüyor?
>
> [INTRO]  ← okuma; buraya hazır intro + "nereden başlanır" eklenecek
>
> Root Cause & CAPA skill'i NCR'den bir adım öteye geçer. Ölçümleri, makine ve vardiya bilgisini, bakım kayıtlarını birlikte okuyarak olası kök nedenleri kanıtıyla sıralar. Sonra düzeltici ve önleyici faaliyet önerir. Kararı ekip verir; ama tartışma tahminle değil, verilerle başlar.
>
> Bu skill sizin fabrikanızda nerede işe yarar? Yorumlara yazın; serinin devamı için takip edin.

## Ekran kaydı (Claude)
- Yeni sohbet aç · ekle: `sample-data/ncr-olcum.csv`, `sample-data/bakim-kayitlari.csv`
- **PROMPT** (yapıştır):
```
Ekteki NCR ölçümleri ve bakım kayıtlarına göre delik çapı hatasının olası kök nedenlerini sırala ve CAPA öner.
```
- Cevap tamamen akana kadar kaydet. Ayrıntılar: CEKIM-REHBERI.md

## Caption
Aynı hata neden hep geri dönüyor? Claude for Manufacturing serisi, bölüm 7/17: Root Cause & CAPA. #ClaudeAI #Uretim #EndustriMuhendisligi #AI

## Kaynak notu
Skill adı ve işlevi: Anthropic claude-plugins-official/claude-for-manufacturing (skills/root-cause-capa) + claude.com/plugins/claude-for-manufacturing. Abartılı iddia yok; insan onayı vurgulanır.
