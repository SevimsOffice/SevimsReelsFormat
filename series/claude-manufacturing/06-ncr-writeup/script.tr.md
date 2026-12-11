# Bölüm 06/17 · NCR Write-up (Türkçe)

Departman: Kalite · Skill: `ncr-writeup`

## Thumbnail yazısı (başın üstünde)
**NCR yazmak saatler mi sürüyor?**

## v5 + viral hook (Ep06 TR'de kullanılan son metin)
- **Hook, sadece ses, kruvasan kumpasla ölçülürken:** "Kruvasan. Nominal on iki santim, tolerans artı eksi iki milim. Ölçülen: on iki virgül dört. Uygunsuz. Aynı tepsiden yirmi tane daha var; bir kısmı çoktan rafta."
- **Yüz:** "Uygunsuzluk raporunu yazmak kaç saatinizi alıyor?"
- **[INTRO]**
- **Gövde (TTS):** "Altıncı beceri: NCR Write-up. Uygunsuzluk raporunu dört soruyla yazar. Ne bulundu: ölçüyle; delik büyük değil, delik on iki virgül on bir. Hangi gereksinim: çizim ve madde numarasıyla; bulamıyorsa uydurmaz, işaretler. Kaç parça şüpheli, ve neden bu kapsam. Ve parçalar nerede: tezgâhta, depoda, sevkiyatta, hatta müşteride. Raporu yazarken geçmiş NCR'ları tarar ve önceki düzeltmenin tutup tutmadığını söyler. Parçalar müşteriye gittiyse, bildirim taslağını süresine göre hazırlar. Kararı ve imzayı yine kalite mühendisi verir."
- **CTA (yüz):** "Bu beceri işinize yarar mı? Yorumlara SKILL yazın, size DM'den göndereyim."

## İlk taslak: HeyGen için okunacak metin
> Parça kalite kontrolden geçmedi. Raporu yazmak kaç saatinizi alıyor?
>
> [INTRO]  ← okuma; buraya hazır intro + "nereden başlanır" eklenecek
>
> NCR Write-up skill'i ölçüm sonuçlarından uygunsuzluk raporunu taslak olarak yazar: hangi özellik, hangi gereksinim, ne ölçüldü, hangi lot ve makine. Geçmişte aynı hatanın olup olmadığını da kontrol eder. Kalite mühendisi okur, düzeltir ve imzalar. Rapor yazmak yerine sorunu çözmeye vakit kalır.
>
> Bu skill sizin fabrikanızda nerede işe yarar? Yorumlara yazın; serinin devamı için takip edin.

## Ekran kaydı (Claude)
- Yeni sohbet aç · ekle: `sample-data/ncr-olcum.csv`
- **PROMPT** (yapıştır):
```
Ekteki ölçümlere göre reddedilen parçalar için NCR taslağı yaz ve benzer geçmiş hataları kontrol et.
```
- Cevap tamamen akana kadar kaydet. Ayrıntılar: CEKIM-REHBERI.md

## Caption
NCR yazmak saatinizi mi alıyor? Claude for Manufacturing serisi, bölüm 6/17: NCR Write-up. #ClaudeAI #Uretim #EndustriMuhendisligi #AI

## Kaynak notu
Skill adı ve işlevi: Anthropic claude-plugins-official/claude-for-manufacturing (skills/ncr-writeup) + claude.com/plugins/claude-for-manufacturing. Abartılı iddia yok; insan onayı vurgulanır.
