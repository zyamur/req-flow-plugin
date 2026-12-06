---
name: review
description: Bir gereksinim (req) dosyasını rubriğe göre puanlar ve standart formatta bir review dosyası yazar. Kullanıcı "/req:review YB-001", "şu req'i review et", "gereksinimi puanla" dediğinde ya da /req:finalize çapraz kontrol için çağırdığında kullanılır. Req içeriğini DEĞİŞTİRMEZ; düzeltme /req:update'in işidir.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
---

# /req:review

Argüman: `$ARGUMENTS` (tekil modda bir req ID'si, örn. `YB-001`)

Bir req'i puanlar, bulgularını yazar ve geçti/kaldı kararı verir.
Req'in içeriğine dokunmaz. Tek istisna başlık bloğundaki `durum` ve `son_skor` alanlarıdır.

## Kullandığı dosyalar

| Dosya | Ne için |
|-------|---------|
| `${CLAUDE_PLUGIN_ROOT}/shared/rubrik.md` | Kriterler, puan basamakları, önem dereceleri, karar kuralı |
| `${CLAUDE_PLUGIN_ROOT}/shared/review-sablonu.md` | Çıktının birebir formatı |
| `${CLAUDE_PLUGIN_ROOT}/shared/req-sablonu.md` | Req dosyasının bölümleri ve ID kuralları (bulgu konumlarında FR-01, AC-02 gibi ID'leri kullan) |
| `${CLAUDE_PLUGIN_ROOT}/scripts/lint.py` | Format denetimi |
| `${CLAUDE_PROJECT_DIR}/requirements/req.config.json` | `esik` (varsayılan 80), `bas_harf` |
| `${CLAUDE_PROJECT_DIR}/requirements/sozluk.md` | Terimler (çapraz modda zorunlu, tekil modda varsa kullan) |

Proje klasör yapısı (`${CLAUDE_PROJECT_DIR}` altında):
```
requirements/
  drafts/   YB-001_ucak-ekleme.md      (henüz kabul görmemiş req'ler)
  reviews/  YB-001_R1.md, FIN-01.md    (bütün review çıktıları)
  final/    kabul görmüş req'ler + Req-index.md
```

Her çalıştırmanın başında `rubrik.md`, `review-sablonu.md` ve `req-sablonu.md` dosyalarını oku. Kriterleri ve formatı ezberden yazma.

**Dosyaları okuma:** Plugin dosyalarını ve proje dosyalarını **Read aracıyla tek tek** oku. Birden fazla dosyayı tek bir Bash komutunda `cat` ile birleştirme; uzun çıktı kırpılır ve kuralların bir kısmı görünmez. Varlık kontrolü için Glob ya da `ls` kullan.
`requirements/sozluk.md` yoksa bu normaldir: hata sayma, oluşturma, sözlüksüz devam et.

**Python komutu:** Aşağıda `python3` yazan her yerde, sistemde hangisi çalışıyorsa onu kullan. Önce `python3`, olmazsa `python`, o da olmazsa `py -3` dene (Windows'ta genellikle `python` ya da `py -3` çalışır). Çalışan komutu bulduktan sonra oturumun geri kalanında onu kullan.

## Mod seçimi

- **Tekil mod (varsayılan):** `/req:review YB-001`. Req'in kendi kalitesini puanlar.
- **Çapraz mod:** Yalnızca `/req:finalize` tarafından, aday listesi ve FIN numarasıyla çağrılır. Kullanıcı açıkça "çapraz review" isterse de bu mod çalışır.

## Tekil mod adımları

1. **Req'i bul.** ID'yi `drafts/` içinde `<ID>_*.md` olarak ara. Bulamazsan `final/` içine bak. Hiçbir yerde yoksa dur ve kullanıcıya söyle.
2. **Req'in formatını kontrol et.** `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" <req dosyası>` çalıştır. `[HATA]` çıkarsa review yapma, hataları kullanıcıya göster ve `/req:update` öner. `~ uyarı` satırları review'i durdurmaz; bunları bulgu olarak değerlendir (örn. kabul kriteri olmayan FR = Bloklayan).
3. **Tur numarasını belirle.** `reviews/<ID>_R*.md` dosyalarını say. Yeni tur = en büyük numara + 1. Hiç dosya yoksa tur 1'dir.
4. **Önceki turu takip et** (tur > 1 ise). Önceki review'in Bulgular tablosundaki HER ID için req'e bak ve durumunu belirle: Çözüldü, Kısmen, Çözülmedi veya Gerekçeyle reddedildi. Req'in Değişiklik Geçmişi bölümündeki notları oku, ama update'in "çözdüm" demesine güvenme, metni kendin kontrol et.
   - Çözülmemiş ya da kısmen çözülmüş her bulguyu bu turda yeni bir ID ile tekrar yaz ve takip tablosundaki Not sütununda bu yeni ID'yi belirt.
   - Gerekçeyle reddedilmiş bir bulguyu, gerekçe makulse tekrar açma.
5. **Değerlendir.** Rubrikteki beş kriteri sırayla ele al. Her sorun için bir bulgu yaz:
   - **ID:** `R<tur>-<iki haneli sıra>`, örneğin `R2-01`.
   - **Sorun:** Somut olmalı ve req'ten alıntı içermeli. "Belirsiz ifadeler var" yetmez, `"hızlı görünmeli" ölçülemiyor` yazılmalı.
   - **Öneri:** Uygulanabilir olmalı. "Netleştirilmeli" yetmez, `"< 1 sn içinde görünür" olarak yazılmalı` gibi somut bir öneri gerekir.
   - Her bulgunun **kriterini ve önemini** `rubrik.md` → "Bulgu sınıflandırma kuralları" tablolarıyla belirle. İlk uyan satırı seç; sezgiyle karar verme.
   - Aynı sorunu iki kritere birden yazma. Bir konu, bir bulgu.
6. **Puanla.** Her kriterin puanını, o kriterdeki bulgulara bakarak rubrikteki basamak tablosundan seç. Puan bulgulardan türetilir, sezgiyle verilmez.
7. **Karar ver.** Skor ≥ eşik ve hiç Bloklayan bulgu yoksa karar `GECTI`, aksi halde `KALDI` olur.
8. **Yaz.** `reviews/<ID>_R<tur>.md` dosyasını şablonun A formatıyla birebir yaz.
9. **Lint çalıştır.** `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" requirements/reviews/<ID>_R<tur>.md`. `[HATA]` satırlarını düzelt ve lint'i tekrar çalıştır, `[TEMİZ]` görene kadar devam et. Lint temiz çıkmadan bir sonraki adıma geçme.
10. **Req'in başlığını güncelle.** Yalnızca iki alanı değiştir: `durum: review` ve `son_skor: <skor>`. Başka hiçbir satıra dokunma.
11. **Kullanıcıya bildir.** Kısa bir özet ver:
    ```
    YB-001 · Tur 2 · Skor 85/100 · GECTI
    Bloklayan 0 · Önemli 1 · Öneri 2
    Sonraki adım: /req:finalize   (KALDI ise: /req:update YB-001)
    ```
    Dördüncü turda (bir başka deyişle 3 update turundan sonra) hâlâ `KALDI` çıkıyorsa otomatik update önerme. Kullanıcıya hangi bulguların döngüde kaldığını göster ve nasıl ilerlemek istediğini sor.

## Çapraz mod adımları

Girdi: FIN numarası (örn. `FIN-01`) ve aday req ID listesi. Bunları `/req:finalize` verir.

1. **Adayları oku.** Her adayın req dosyasını ve `final/` klasöründeki bütün kabul görmüş req'leri oku. `sozluk.md` dosyasını da oku.
2. **Her adayı iki şeyle karşılaştır:**
   - `final/` klasöründeki her kabul görmüş req
   - partideki diğer adaylar
3. **Bulguları yaz.** Rubrikteki dört çapraz kritere göre bulgu çıkar. ID'ler `F<n>-<sıra>` biçimindedir ve dosya genelinde sırayla artar. Her bulguda **İlgili req** sütunu doludur: çakışılan ya da tekrar edilen req'in ID'si. Sözlük bulgusuysa bu sütuna `sozluk` yaz.
4. **Puanla ve karar ver.** Puanı ve kararı her aday için ayrı ayrı belirle. Kural tekil moddakiyle aynıdır.
5. **Yaz.** `reviews/FIN-<nn>.md` dosyasını şablonun B formatıyla yaz. Aday bölümlerinin sırası başlıktaki `adaylar` sırasıyla aynı olmalı. Dosyanın sonuna Parti kararı tablosunu ekle.
6. **Lint çalıştır.** Tekil moddaki gibi temiz çıkana kadar düzelt.
7. **Sonucu döndür.** Req dosyalarının başlığına dokunma. Durum güncellemesini `/req:finalize` yapar. Parti kararı tablosunu çağıran skill'e döndür.

## Yapma

- Req'in içeriğini düzeltme, yeniden yazma ya da "küçük bir düzeltme" yapma.
- Şablonda olmayan bir bölüm ekleme, bölüm adlarını değiştirme.
- Lint `[HATA]` verirken dosyayı tamamlanmış sayma.
- Rubrikte olmayan bir kriter uydurma. Rubriğe sığmayan bir gözlemi Özet bölümüne yaz.
