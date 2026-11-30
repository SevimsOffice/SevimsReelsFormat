#!/usr/bin/env python3
"""Instagram Reels descriptions + LinkedIn posts (TR + EN) for all 17 episodes -> SOSYAL-METINLER.md.
Facts follow the official skill descriptions (anthropics/claude-plugins-official, claude-for-manufacturing).
Edit here, then run: python3 social.py"""

E = [
 dict(no=1, name="Onboarding", status="✅",
  hook_en="Claude can't help a plant it doesn't know.", hook_tr="Claude, tanımadığı bir fabrikaya yardım edemez.",
  b_en=["You type \"set us up\" and Claude asks which ERP, CAD and maintenance systems you run",
        "It tests the four connectors: Microsoft 365, Oracle NetSuite, Infor M3, Autodesk Fusion",
        "It learns your shifts, terms, sites and rates, so the other 16 skills work in your plant's language"],
  b_tr=["Sohbete \"set us up\" yazarsınız; Claude hangi ERP, CAD ve bakım sistemini kullandığınızı sorar",
        "Dört bağlantıyı test eder: Microsoft 365, Oracle NetSuite, Infor M3, Autodesk Fusion",
        "Vardiyalarınızı, terimlerinizi, tesislerinizi ve ücretlerinizi öğrenir; diğer 16 skill fabrikanızın diliyle çalışır"],
  h_en="You provide the context. Claude doesn't guess.", h_tr="Bilgiyi siz verirsiniz; Claude tahmin etmez.",
  t_en="#DigitalTransformation", t_tr="#DijitalDönüşüm"),
 dict(no=2, name="Data Consolidate", status="✅",
  hook_en="Production data here, quality data there, maintenance somewhere else.", hook_tr="Üretim verisi bir yerde, kalite başka yerde, bakım bambaşka yerde.",
  b_en=["Joins your ERP, production, quality and maintenance exports into one dataset",
        "Puts the same machine, lot and date side by side",
        "Flags the records that don't match and proposes the fix, applying nothing without your yes"],
  b_tr=["ERP, üretim, kalite ve bakım dışa aktarımlarını tek bir veri setinde birleştirir",
        "Aynı makine, aynı lot, aynı tarih yan yana gelir",
        "Eşleşmeyen kayıtları işaretler ve düzeltme önerir; onayınız olmadan hiçbir şeyi değiştirmez"],
  h_en="Claude joins the data. You interpret it.", h_tr="Claude birleştirir, siz yorumlarsınız.",
  t_en="#DataAnalytics", t_tr="#VeriAnalizi"),
 dict(no=3, name="Custom Connector", status="✅",
  hook_en="What if the system your plant runs on has no ready-made connector?", hook_tr="Fabrikanızdaki sistemin hazır bir bağlantısı yoksa ne olacak?",
  b_en=["Works down an access ladder: vendor MCP, community MCP, API wrapper, read-only database view, Zapier, screen automation, scheduled export",
        "Stops at the highest rung that actually works and says what each option costs",
        "Drafts the steps and settings; credentials never enter the chat"],
  b_tr=["Bir erişim merdiveninden iner: üretici MCP'si, topluluk MCP'si, API katmanı, salt okunur veritabanı görünümü, Zapier, ekran otomasyonu, zamanlanmış dışa aktarım",
        "Gerçekten çalışan en üst basamakta durur ve her seçeneğin maliyetini söyler",
        "Adımları ve ayarları hazırlar; şifreler sohbete hiç girmez"],
  h_en="Your IT team approves it and switches it on. Claude maps the route.", h_tr="Bağlantıyı IT ekibiniz onaylar ve açar; Claude yolu gösterir.",
  t_en="#ERP #SystemsIntegration", t_tr="#ERP #Entegrasyon"),
 dict(no=4, name="Customer Inquiry Intake", status="✅",
  hook_en="When an RFQ is missing information, when do you actually notice?", hook_tr="Teklif talebinde eksik bilgi varsa, bunu ne zaman fark ediyorsunuz?",
  b_en=["Reads the drawing and the email the moment the request lands",
        "Lists what's missing, like a tolerance or a finish that was never specified",
        "Checks whether your machines can make it and drafts the questions for the customer"],
  b_tr=["Talep geldiği anda çizimi ve maili okur",
        "Eksikleri listeler: belirtilmemiş tolerans, yazılmamış yüzey işlemi",
        "Tezgâhlarınızın bu işi yapıp yapamayacağına bakar ve müşteriye sorulacak soruları hazırlar"],
  h_en="You start the quote from a clear request, not a gap.", h_tr="Teklife eksik bilgiyle değil, netleşmiş bir taleple başlarsınız.",
  t_en="#Sales #Estimating", t_tr="#Satış #Teklif"),
 dict(no=5, name="Quote Build", status="✅",
  hook_en="Why does a single quote still take days?", hook_tr="Bir teklifi hazırlamak neden hâlâ günler sürüyor?",
  b_en=["Finds similar past jobs: material cost, machining time, actual total cost",
        "Drafts the quote for the new job with every number traced to where it came from",
        "Shows which past jobs it's based on"],
  b_tr=["Benzer geçmiş işleri bulur: malzeme maliyeti, işleme süresi, gerçekleşen toplam maliyet",
        "Yeni iş için teklif taslağı çıkarır; her rakamın nereden geldiği yazılıdır",
        "Hangi geçmiş işlere dayandığını gösterir"],
  h_en="You still set the price. You just start from evidence, not from zero.", h_tr="Fiyatı yine siz belirlersiniz; ama sıfırdan değil, kanıtla başlarsınız.",
  t_en="#Estimating #CostEngineering", t_tr="#Teklif #Maliyet"),
 dict(no=6, name="NCR Write-up", status="✅",
  hook_en="A part just failed inspection. How long will the report take you?", hook_tr="Parça kalite kontrolden geçmedi. Raporu yazmak kaç saatinizi alıyor?",
  b_en=["Drafts the nonconformance report from your measurements: feature, requirement, measured value, lot and machine",
        "Cites the exact requirement the part violates",
        "Checks whether the same defect happened before, and whether the last fix held"],
  b_tr=["Ölçümlerinizden uygunsuzluk raporunu taslak olarak yazar: özellik, gereksinim, ölçülen değer, lot ve makine",
        "Parçanın ihlal ettiği gereksinimi kaynağıyla gösterir",
        "Aynı hatanın daha önce olup olmadığına ve son düzeltmenin tutup tutmadığına bakar"],
  h_en="Your quality engineer reviews, edits and signs. Less time writing, more time fixing.", h_tr="Kalite mühendisi okur, düzeltir ve imzalar. Rapor yazmak yerine sorunu çözmeye vakit kalır.",
  t_en="#QualityEngineering #NCR", t_tr="#Kalite #KaliteYönetimi"),
 dict(no=7, name="Root Cause & CAPA", status="⏳",
  hook_en="You fixed the defect. So why does it keep coming back?", hook_tr="Hatayı düzelttiniz. Peki neden hep geri dönüyor?",
  b_en=["Puts sensor history, inspection data and maintenance records on one timeline",
        "Runs the pattern checks in code: SPC drift, clustering by lot, shift, machine and tool change",
        "Ranks candidate causes with evidence for and against, then drafts the 8D"],
  b_tr=["Sensör geçmişini, ölçüm verisini ve bakım kayıtlarını tek bir zaman çizelgesine koyar",
        "Örüntü kontrollerini kodla yapar: SPC kayması, lot, vardiya, makine ve takım değişimine göre kümelenme",
        "Olası kök nedenleri lehte ve aleyhte kanıtlarıyla sıralar, sonra 8D taslağını çıkarır"],
  h_en="The team decides. But the discussion starts from data, not guesses.", h_tr="Kararı ekip verir; ama tartışma tahminle değil, veriyle başlar.",
  t_en="#QualityEngineering #CAPA #8D", t_tr="#Kalite #KökNedenAnalizi #8D"),
 dict(no=8, name="Supplier Quote Request", status="⏳",
  hook_en="Do you rewrite the same supplier RFQ from scratch every time?", hook_tr="Tedarikçilere aynı fiyat talebini her seferinde baştan mı yazıyorsunuz?",
  b_en=["Builds the RFQ package: drawing at the verified current revision, quantities, quality clauses, terms",
        "Suggests suppliers from your approved list and drafts one email per supplier",
        "Mandates a response format, so returned bids compare side by side"],
  b_tr=["Teklif paketini hazırlar: doğrulanmış güncel revizyonda çizim, miktarlar, kalite şartları, ticari koşullar",
        "Onaylı tedarikçi listenizden aday önerir, her tedarikçi için ayrı mail taslağı yazar",
        "Cevap formatını tanımlar; gelen teklifler yan yana karşılaştırılabilir"],
  h_en="The buyer reviews and sends. Claude doesn't email on your behalf.", h_tr="Gönderen ve tedarikçiyi seçen alıcıdır; Claude sizin yerinize mail atmaz.",
  t_en="#Procurement #SupplyChain", t_tr="#SatınAlma #Tedarik"),
 dict(no=9, name="Breakdown Diagnosis", status="⏳",
  hook_en="The machine is down and the line is waiting. How fast can you find out why?", hook_tr="Makine durdu, hat bekliyor. Nedenini ne kadar hızlı bulabilirsiniz?",
  b_en=["Reads the sensor window before the failure, the maintenance history and the technicians' free-text notes",
        "Flags any safety implication before any diagnosis",
        "Ranks likely causes with the cheapest test that tells them apart"],
  b_tr=["Arızadan önceki sensör verisini, bakım geçmişini ve teknisyenlerin serbest notlarını okur",
        "Bir güvenlik riski varsa teşhisten önce onu söyler",
        "Olası nedenleri, birbirinden ayırmanın en ucuz testiyle birlikte sıralar"],
  h_en="It never touches the machine. It tells your technician where to start.", h_tr="Makineye dokunmaz; teknisyene nereden başlayacağını söyler.",
  t_en="#Maintenance #Reliability", t_tr="#Bakım #Güvenilirlik"),
 dict(no=10, name="Daily Production Report", status="⏳",
  hook_en="How many minutes do you spend pulling the production report every morning?", hook_tr="Her sabah üretim raporunu toplamak için kaç dakika harcıyorsunuz?",
  b_en=["Output against plan by line, plus OEE with availability, performance and quality shown separately",
        "Downtime ranked by minutes and by frequency, scrap and downtime priced in money",
        "The exceptions that need a decision today"],
  b_tr=["Hat bazında plana göre üretim; OEE'nin üç bileşeni ayrı ayrı: kullanılabilirlik, performans, kalite",
        "Duruşlar hem süreye hem sıklığa göre; fire ve duruşların parasal karşılığı",
        "Bugün karar gerektiren istisnalar"],
  h_en="You walk into the meeting talking about what to fix, not collecting numbers.", h_tr="Toplantıya rakam toplayarak değil, ne yapılacağını konuşarak girersiniz.",
  t_en="#OEE #LeanManufacturing", t_tr="#OEE #YalınÜretim"),
 dict(no=11, name="Design Space Explore", status="⏳",
  hook_en="When you design a part, how many alternatives do you really explore?", hook_tr="Bir parçayı tasarlarken kaç alternatife gerçekten bakabiliyorsunuz?",
  b_en=["Works inside Autodesk Fusion on your existing model, never from scratch",
        "Generates a batch of variants by changing the parameters you choose; the base model is never overwritten",
        "Captures mass, volume and size for each variant, ready for a trade study"],
  b_tr=["Autodesk Fusion'da mevcut modelinizle çalışır; sıfırdan tasarlamaz",
        "Seçtiğiniz parametreleri değiştirerek bir dizi varyant üretir; ana model asla üzerine yazılmaz",
        "Her varyantın kütlesini, hacmini ve ölçülerini kaydeder; trade study için hazır"],
  h_en="The engineer picks the promising ones. (Needs the Fusion MCP Server turned on in desktop Fusion.)", h_tr="Umut verici olanları mühendis seçer. (Masaüstü Fusion'da MCP sunucusunun açık olması gerekir.)",
  t_en="#CAD #AutodeskFusion #ProductDesign", t_tr="#CAD #AutodeskFusion #ÜrünTasarımı"),
 dict(no=12, name="Trade Study Report", status="⏳",
  hook_en="You have three design options. Which one is actually better?", hook_tr="Üç tasarım alternatifiniz var. Hangisi gerçekten daha iyi?",
  b_en=["Scores the options on cost, weight, manufacturability and your technical criteria, every score cited",
        "Runs a sensitivity check every time: where the winner flips, which criterion the decision rests on",
        "Disqualifies options that break a hard constraint instead of just scoring them low"],
  b_tr=["Alternatifleri maliyet, ağırlık, üretilebilirlik ve teknik kriterlere göre puanlar; her puanın kaynağı yazılıdır",
        "Her seferinde duyarlılık analizi yapar: kazanan nerede değişiyor, karar hangi kritere dayanıyor",
        "Kesin bir kısıtı ihlal eden seçeneği düşük puanlamakla kalmaz, eler"],
  h_en="Engineering still decides, now with a document you can defend in the meeting.", h_tr="Kararı mühendislik verir; ama toplantıda savunulabilecek bir belgeyle.",
  t_en="#Engineering #DecisionMaking", t_tr="#Mühendislik #KararVerme"),
 dict(no=13, name="RFQ to Quote (chain)", status="⏳", chain="customer-inquiry-intake → quote-build",
  hook_en="An RFQ just landed. When does the quote go out: tomorrow, or next week?", hook_tr="Müşteri talebi geldi. Teklif ne zaman çıkacak: yarın mı, gelecek hafta mı?",
  b_en=["Reads the inquiry and drawing, lists what's missing and the questions for the customer, suggests bid or no-bid",
        "Waits while the customer answers, then pulls cost history and routings",
        "Labels where every machine hour comes from and drafts the quote"],
  b_tr=["Talebi ve çizimi okur, eksikleri ve müşteriye sorulacak soruları çıkarır, teklif verip vermemeyi önerir",
        "Müşteri cevap verene kadar bekler, sonra geçmiş maliyetlere ve rotalara bakar",
        "Her makine saatinin nereden geldiğini yazar ve teklifi hazırlar"],
  h_en="Four approval gates on the way. At each one, you decide.", h_tr="Yolda dört onay noktası var; her birinde karar sizin.",
  t_en="#Sales #Estimating #Automation", t_tr="#Satış #Teklif #Otomasyon"),
 dict(no=14, name="Inspection to CAPA (chain)", status="⏳", chain="ncr-writeup → root-cause-capa",
  hook_en="A bad part was found. When does the 8D reach the customer?", hook_tr="Hatalı parça bulundu. 8D raporu müşteriye ne zaman gidecek?",
  b_en=["Writes the NCR against the requirement it breaks and checks whether the last fix held",
        "Puts sensor and inspection data on one timeline and ranks root causes with evidence for and against",
        "Drafts the 8D and the customer pack, showing you exactly what was redacted"],
  b_tr=["NCR'yi ihlal edilen gereksinime dayanarak yazar, son düzeltmenin tutup tutmadığına bakar",
        "Sensör ve ölçüm verisini tek zaman çizelgesine koyar, kök nedenleri lehte ve aleyhte kanıtlarıyla sıralar",
        "8D taslağını ve müşteri paketini hazırlar; neyin karartıldığını size gösterir"],
  h_en="The quality team signs off.", h_tr="Son imza kalite ekibinin.",
  t_en="#QualityEngineering #CAPA #8D", t_tr="#Kalite #8D #KökNedenAnalizi"),
 dict(no=15, name="Morning Plant Pulse (chain)", status="⏳", chain="data-consolidate → daily-production-report",
  hook_en="Production meeting in five minutes. Are yesterday's numbers still in Excel?", hook_tr="Üretim toplantısına beş dakika kaldı. Dünün rakamları hâlâ Excel'de mi?",
  b_en=["Runs overnight: joins planning, production and maintenance exports and flags the records that don't match",
        "Computes output against plan, OEE with its three components, downtime ranked two ways, losses in money",
        "Lists today's exceptions and updates an operations dashboard with 14 and 30 day trends"],
  b_tr=["Gece çalışır: planlama, üretim ve bakım dışa aktarımlarını birleştirir, eşleşmeyen kayıtları işaretler",
        "Plana göre üretimi, üç bileşeniyle OEE'yi, iki türlü sıralanmış duruşları ve parasal kayıpları hesaplar",
        "Bugünün istisnalarını listeler, 14 ve 30 günlük trendle operasyon panosunu günceller"],
  h_en="The report is waiting when you arrive. The decisions are yours in the meeting.", h_tr="Siz geldiğinizde rapor hazırdır; kararları toplantıda siz verirsiniz.",
  t_en="#OEE #Operations #LeanManufacturing", t_tr="#OEE #Operasyon #YalınÜretim"),
 dict(no=16, name="Breakdown to Next Report (chain)", status="⏳", chain="breakdown-diagnosis → daily-production-report",
  hook_en="A machine stopped overnight. Will the cause be in the morning report?", hook_tr="Makine gece durdu. Nedeni sabah raporunda yazacak mı?",
  b_en=["Reads the sensor window, maintenance history, technician notes, photos and the manufacturer's manual together",
        "Says any safety risk first, then ranks causes with the cheapest test to tell them apart",
        "Puts the diagnosis and the downtime into the next morning's production report"],
  b_tr=["Sensör verisini, bakım geçmişini, teknisyen notlarını, fotoğrafları ve üretici kılavuzunu birlikte okur",
        "Önce güvenlik riskini söyler, sonra nedenleri ayırt edici en ucuz testle sıralar",
        "Teşhisi ve duruş süresini ertesi sabahın üretim raporuna işler"],
  h_en="Your team still does the repair.", h_tr="Tamiri yine ekibiniz yapar.",
  t_en="#Maintenance #Reliability #OEE", t_tr="#Bakım #Güvenilirlik #OEE"),
 dict(no=17, name="Supplier Escape to Alternate Source (chain)", status="⏳", chain="ncr-writeup → root-cause-capa → supplier-quote-request",
  hook_en="The defect came from a supplier. How fast can you find an alternate?", hook_tr="Hatanın kaynağı tedarikçi çıktı. Alternatif tedarikçiyi ne kadar sürede bulursunuz?",
  b_en=["Writes the NCR and its containment",
        "Shows with evidence that the root cause is the supplier, not your process, and records the corrective action",
        "Builds the sourcing package with a response format that makes the new bids comparable"],
  b_tr=["NCR'yi ve sınırlama adımlarını yazar",
        "Kök nedenin süreçte değil tedarikçide olduğunu kanıtla gösterir, düzeltici faaliyeti kaydeder",
        "Yeni tedarikçiler için teklif paketini, gelen teklifleri karşılaştırılabilir kılan formatla hazırlar"],
  h_en="The buyer picks the supplier.", h_tr="Tedarikçiyi seçen alıcıdır.",
  t_en="#SupplyChain #Procurement #Quality", t_tr="#Tedarik #SatınAlma #Kalite"),
]

BASE_EN = "#ClaudeAI #AIinManufacturing #Manufacturing #IndustrialEngineering #Industry40"
BASE_TR = "#YapayZeka #ClaudeAI #Üretim #EndüstriMühendisliği #Endüstri40"
START_EN = "Where to start: in Claude, open Customize → Plugins, find \"Claude for Manufacturing\" and add it. On a company account, your admin turns it on in Organization settings. Then type \"set us up\" in a chat."
START_TR = "Nereden başlanır: Claude'da Customize → Plugins'i açın, \"Claude for Manufacturing\"i bulup ekleyin. Şirket hesabında yönetici Organization settings'ten açar. Sonra sohbete \"set us up\" yazın."

def nxt(e):
    n = next((x for x in E if x["no"] == e["no"] + 1), None)
    return n

def ig_en(e):
    n = nxt(e)
    chain = f"\nA chain runs several skills in order: {e['chain']}.\n" if e.get("chain") else ""
    follow = f"Follow for episode {n['no']}/17: {n['name']}." if n else "That's the full series. Follow for what's next."
    return f"""{e['hook_en']}

Claude for Manufacturing · Episode {e['no']}/17: {e['name']}
{chain}
{chr(10).join('▸ ' + b for b in e['b_en'])}

{e['h_en']}

💬 Comment SKILL and I'll send you the link.
{follow}

{BASE_EN} {e['t_en']}"""

def ig_tr(e):
    n = nxt(e)
    chain = f"\nZincir, birden fazla skill'i sırayla çalıştırır: {e['chain']}.\n" if e.get("chain") else ""
    follow = f"{n['no']}. bölüm için takipte kalın: {n['name']}." if n else "Serinin sonu. Yenileri için takipte kalın."
    return f"""{e['hook_tr']}

Claude for Manufacturing · Bölüm {e['no']}/17: {e['name']}
{chain}
{chr(10).join('▸ ' + b for b in e['b_tr'])}

{e['h_tr']}

💬 Linki almak için yoruma SKILL yazın.
{follow}

{BASE_TR} {e['t_tr']}"""

def li_en(e):
    chain = f"This one is a chain: it runs several skills in order ({e['chain']}), with you approving along the way.\n\n" if e.get("chain") else ""
    return f"""{e['hook_en']}

Episode {e['no']}/17 of my series on Claude for Manufacturing, Anthropic's plugin for plants. Today: {e['name']}.

{chain}What it does:
→ {e['b_en'][0]}
→ {e['b_en'][1]}
→ {e['b_en'][2]}

{e['h_en']}

{START_EN}

Where would this help in your plant? Tell me in the comments.

{BASE_EN} {e['t_en']}"""

def li_tr(e):
    chain = f"Bu bir zincir: birden fazla skill'i sırayla çalıştırıyor ({e['chain']}); her adımda onay sizde.\n\n" if e.get("chain") else ""
    return f"""{e['hook_tr']}

Anthropic'in fabrikalar için çıkardığı Claude for Manufacturing eklentisini anlattığım serinin {e['no']}/17. bölümü: {e['name']}.

{chain}Ne yapıyor?
→ {e['b_tr'][0]}
→ {e['b_tr'][1]}
→ {e['b_tr'][2]}

{e['h_tr']}

{START_TR}

Sizin fabrikanızda bu nerede işe yarar? Yorumlarda konuşalım.

{BASE_TR} {e['t_tr']}"""

out = ["# Sosyal medya metinleri · Claude for Manufacturing (17 bölüm)", "",
       "Her bölüm için sırayla: Instagram Reels açıklaması (TR, EN) ve LinkedIn postu (TR, EN). Kopyala-yapıştır hazır.", "",
       "- ✅ = video hazır · ⏳ = video bekleniyor (metin hazır)",
       "- \"Comment SKILL\" çağrısı için Instagram'da otomatik DM kurulu olmalı (ör. ManyChat): yorumda SKILL yazana plugin linkini gönderir. Link: https://claude.com/plugins/claude-for-manufacturing",
       "- LinkedIn'de linki gönderinin içine değil ilk yoruma koyun; erişim daha iyi olur.",
       "- Üretici: `python3 social.py` (bu dosya otomatik üretilir; düzenleme `social.py` içinde).", ""]
for e in E:
    out += [f"---", "", f"## {e['status']} {e['no']:02d}/17 · {e['name']}", "",
            "### Instagram · TR", "```", ig_tr(e), "```", "",
            "### Instagram · EN", "```", ig_en(e), "```", "",
            "### LinkedIn · TR", "```", li_tr(e), "```", "",
            "### LinkedIn · EN", "```", li_en(e), "```", ""]
open("SOSYAL-METINLER.md", "w").write("\n".join(out))
for e in E:
    for f in (ig_tr, ig_en, li_tr, li_en):
        assert len(f(e)) < 2200, (e["no"], f.__name__)
print("ok", len(E), "episodes")
