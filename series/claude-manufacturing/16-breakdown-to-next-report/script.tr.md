# Bölüm 16/17 · Breakdown to Next Report (chain) (Türkçe)

Departman: Bakım · Zincir: `breakdown-to-next-report` (breakdown-diagnosis → daily-production-report)

## Thumbnail yazısı (başın üstünde)
**Makine durdu: teşhisten sabah raporuna**

## HeyGen için okunacak metin
> Makine gece durdu. Nedeni sabah raporunda yazacak mı?
>
> [INTRO]  ← okuma; buraya hazır intro + "nereden başlanır" eklenecek
>
> Breakdown to Next Report zinciri arızadan rapora kadar gider. Duruştan önceki sensör verisini, makinenin bakım geçmişini ve teknisyenlerin serbest notlarını, fotoğrafları ve üretici kılavuzunu birlikte okur. Bir güvenlik riski varsa önce onu söyler. Olası nedenleri, birbirinden ayırmanın en ucuz testiyle birlikte sıralar. Sonra teşhisi ve duruş süresini ertesi sabahın üretim raporuna işler. Tamiri yine ekibiniz yapar.
>
> Bu skill sizin fabrikanızda nerede işe yarar? Yorumlara yazın; serinin devamı için takip edin.

## Ekran kaydı (Claude)
- Yeni sohbet aç · ekle: `sample-data/bakim-kayitlari.csv`
- **PROMPT** (yapıştır):
```
CNC-3 gece durdu. Ekteki bakım kayıtlarıyla breakdown zincirini çalıştır: olası nedenler, ayırt edici test ve sabah raporuna girecek duruş kaydı.
```
- Cevap tamamen akana kadar kaydet. Ayrıntılar: CEKIM-REHBERI.md

## Caption
Makine durdu: teşhisten sabah raporuna Claude for Manufacturing serisi, bölüm 16/17: Breakdown to Next Report (chain). #ClaudeAI #Uretim #EndustriMuhendisligi #AI

## Kaynak notu
Skill adı ve işlevi: Anthropic claude-plugins-official/claude-for-manufacturing (skills/breakdown-to-next-report) + claude.com/plugins/claude-for-manufacturing. Abartılı iddia yok; insan onayı vurgulanır.
