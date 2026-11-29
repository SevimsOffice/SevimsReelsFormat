# Bölüm 13/17 · RFQ to Quote (chain) (Türkçe)

Departman: Satış ve teklif · Zincir: `rfq-to-quote` (customer-inquiry-intake → quote-build)

## Thumbnail yazısı (başın üstünde)
**Teklif talebinden teklife tek akışta**

## HeyGen için okunacak metin
> Müşteri talebi geldi. Teklif ne zaman çıkacak: yarın mı, gelecek hafta mı?
>
> [INTRO]  ← okuma; buraya hazır intro + "nereden başlanır" eklenecek
>
> RFQ to Quote, ilk zincirimiz: birden fazla skill'i sırayla çalıştırır. Önce talebi ve çizimi okur, eksikleri ve müşteriye sorulacak soruları çıkarır, teklif verip vermemeyi önerir. Müşteri cevap verene kadar bekler. Sonra geçmiş maliyetlere ve rotalara bakar, her operasyonun makine saatini nereden aldığını yazar ve teklifi hazırlar. Yolda dört onay noktası var; her birinde karar sizin.
>
> Bu skill sizin fabrikanızda nerede işe yarar? Yorumlara yazın; serinin devamı için takip edin.

## Ekran kaydı (Claude)
- Yeni sohbet aç · ekle: `sample-data/rfq-musteri-maili.md`, `sample-data/gecmis-isler.csv`
- **PROMPT** (yapıştır):
```
Ekteki müşteri talebini RFQ'dan teklife kadar zincir olarak çalıştır: önce eksikleri ve soruları çıkar, sonra geçmiş işlere göre teklif taslağı hazırla.
```
- Cevap tamamen akana kadar kaydet. Ayrıntılar: CEKIM-REHBERI.md

## Caption
Teklif talebinden teklife tek akışta Claude for Manufacturing serisi, bölüm 13/17: RFQ to Quote (chain). #ClaudeAI #Uretim #EndustriMuhendisligi #AI

## Kaynak notu
Skill adı ve işlevi: Anthropic claude-plugins-official/claude-for-manufacturing (skills/rfq-to-quote) + claude.com/plugins/claude-for-manufacturing. Abartılı iddia yok; insan onayı vurgulanır.
