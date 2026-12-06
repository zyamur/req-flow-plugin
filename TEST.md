# Test planı

Akışı gerçek sırasıyla dener. Komutlar Claude Code içindir; terminal komutları Git Bash (Windows'ta Claude Code'un kullandığı kabuk) içindir.

## 0. Hazırlık
```bash
claude plugin marketplace update req-flow
claude plugin install req@req-flow      # ilk kez kuruyorsan
claude plugin update req@req-flow       # daha önce kurduysan
```
Boş bir proje klasöründe:
```bash
mkdir -p requirements/drafts requirements/reviews requirements/final
echo '{"bas_harf": "YB", "esik": 80, "max_onemli": 0}' > requirements/req.config.json
claude
```

## 1. Tanımla
```
/req:def Haritaya uçak eklenmesini istiyorum
```
Beklenen: Önce "Doğru anladım mı?" özeti; sonra en fazla 8 soru (toplu kabulle geçilen tur 1 sayılır). Her soruda "Neden:" satırı. İş kararlarında (kim yapabilir, iade vb.) öneri yok. Taslak onayında "Önerilerden gelenler" listesi. Dosya: `requirements/drafts/YB-001_<kisa-ad>.md`.

## 2. Puanla
```
/req:review YB-001
```
Beklenen: `requirements/reviews/YB-001_R1.md`. Önemli bulgu varsa karar KALDI. Req dosyasında yalnızca `durum` ve `son_skor` değişir.

## 3. Düzelt ve tekrar puanla
```
/req:update YB-001
/req:review YB-001
```
Beklenen: Update önce planı gösterir (yazım düzeltmeleri / sorulacaklar), sonra sorar ve uygular; Değişiklik geçmişine bulgu numaralarıyla tek satır ekler, sürüm 1.1 olur. Bilmediğin bir konuda üç yol sunar: talep sahibine sor / kapsam dışına al / varsayım yaz. İkinci review "Önceki bulguların takibi" tablosunda R1'in bütün bulgularını listeler.

## 4. Kesinleştir
```
/req:finalize
```
Beklenen: İlk req'te çapraz kontrol atlanır (karşılaştıracak bir şey yok). Onay verirsen req `final/` klasörüne taşınır ve `final/Req-index.md` oluşur. İkinci ve sonraki req'lerde `reviews/FIN-01.md` yazılır ve kabul görmüş req'lerle çelişki aranır.

## 5. Eksikleri bul
```
/req:create
```
Beklenen: Her biri mevcut bir req'teki bir ifadeye dayanan en fazla 7 aday; seçtiklerin için `/req:def` talep cümleleri; `requirements/adaylar.md`.

## Lint
Claude'a "req plugin'indeki lint.py'ı requirements klasöründe çalıştır" de. Bütün dosyalar `[TEMİZ]` olmalı.
