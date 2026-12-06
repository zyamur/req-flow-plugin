---
name: finalize
description: Review'den geçmiş req'leri kesinleştirir. Adayları kabul görmüş req'lerle ve birbirleriyle çapraz review eder (FIN dosyası), geçenleri kullanıcı onayıyla final/ klasörüne taşır ve Req-index.md'yi günceller. Kullanıcı "/req:finalize", "/req:finalize YB-001 YB-003", "req'leri kesinleştir", "kabul edilenleri finale al" dediğinde kullanılır.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
---

# /req:finalize

Argüman: `$ARGUMENTS` (boş ya da bir veya daha fazla req ID'si, örn. `YB-001 YB-003`)

Bir req tek başına iyi olabilir ama kabul görmüş başka bir req ile çelişebilir. Bu skill her adayı **kabul görmüş req'lerle ve aynı partideki diğer adaylarla** karşılaştırır. Yalnızca bu kontrolden geçen ve kullanıcının onayladığı req'ler `final/` klasörüne girer.

## Kullandığı dosyalar

| Dosya | Ne için |
|-------|---------|
| `${CLAUDE_PLUGIN_ROOT}/skills/review/SKILL.md` | Çapraz review adımları ("Çapraz mod adımları" bölümü) |
| `${CLAUDE_PLUGIN_ROOT}/shared/review-sablonu.md` | FIN dosyasının formatı (B) |
| `${CLAUDE_PLUGIN_ROOT}/shared/rubrik.md` | Çapraz rubrik ve karar kuralı |
| `${CLAUDE_PLUGIN_ROOT}/shared/req-index-sablonu.md` | Req-index.md formatı |
| `${CLAUDE_PLUGIN_ROOT}/scripts/lint.py` | Format denetimi |
| `${CLAUDE_PROJECT_DIR}/requirements/` | drafts/, reviews/, final/, sozluk.md (varsa), req.config.json |

**Dosyaları okuma:** Dosyaları **Read aracıyla tek tek** oku. Birden fazla dosyayı tek bir Bash komutunda `cat` ile birleştirme. Varlık kontrolü için Glob ya da `ls` kullan. `sozluk.md` yoksa bu normaldir.

**Python komutu:** `python3` yazan her yerde sistemde çalışanı kullan. Önce `python3`, olmazsa `python`, o da olmazsa `py -3` dene.

## Adımlar

### 1. Adayları belirle
Bir req'in **aday** olması için üç koşulun hepsi gerekir:
1. `drafts/` içinde olması,
2. başlığında `durum: review` yazması,
3. **en büyük turdaki** tekil review'inin (`reviews/<ID>_R<n>.md`) kararının `GECTI` olması.

- `$ARGUMENTS` boşsa: koşulları sağlayan **bütün** req'ler adaydır.
- `$ARGUMENTS` ID içeriyorsa: yalnızca onlar. Koşulu sağlamayan her ID için nedenini söyle (örn. "YB-002: son review KALDI, önce /req:update YB-002") ve onu atla.
- Hiç aday yoksa dur ve şu biçimde bildir:
  ```
  Aday yok.
  YB-002: son review KALDI (Talep sahibinden cevap bekleniyor: <konular>)
  YB-004: henüz review edilmedi
  ```
  Her req için "Sonraki adım"ı, o req'in son review dosyasındaki Karar bölümünden aynen al; kendin `/req:update` önerme.

Adayları kullanıcıya kısa bir listeyle göster (ID, başlık, son skor) ve devam et; burada onay sorma.

### 2. FIN numarasını belirle
`reviews/FIN-*.md` dosyalarının en büyük numarasının bir fazlası. Hiç yoksa `FIN-01`.

### 3. Çapraz review
**Karşılaştırılacak bir şey yoksa atla:** `final/` içinde kabul görmüş hiçbir req yoksa **ve** tek bir aday varsa çapraz review yapılmaz, FIN dosyası yazılmaz ve FIN numarası kullanılmaz. Kullanıcıya "Karşılaştırılacak kabul görmüş req yok; çapraz kontrol atlandı" de ve 4. adıma geç; aday GECTI sayılır.

Diğer her durumda `${CLAUDE_PLUGIN_ROOT}/skills/review/SKILL.md` dosyasını oku ve **"Çapraz mod adımları"** bölümünü bu FIN numarası ve aday listesiyle uygula. Sonuç `reviews/FIN-<nn>.md` dosyasıdır ve lint'ten `[TEMİZ]` geçmelidir.

### 4. Sonucu göster ve onay al
Parti kararı tablosunu göster. Çapraz kontrol atlandıysa onun yerine aday tablosunu göster (ID, başlık, son tekil review skoru, `GECTI`). Sonra:

- **GECTI olanların Öneri bulgularını** req başına tek satırla göster (örn. "YB-003: F1-03 'hava aracı' yerine 'uçak'"). Kullanıcı bunları kabulden önce düzeltmek isterse "Seçerek kabul et" ile o req'i dışarıda bırakır ve `/req:update` çalıştırır.
- **GECTI olanlar** için tek bir soru sor:
  ```
  Sekme: Kabul
  Bu req'ler kabul edilip final klasörüne alınsın mı?
  Neden: Kabul edilen req'ler bundan sonraki bütün req'lerin karşılaştırılacağı temel olur.

  1. Hepsini kabul et (Recommended)
  2. Seçerek kabul et
  3. Şimdilik hiçbirini
  ```
  "Seçerek" seçilirse hangilerinin kabul edileceğini çoklu seçimle sor.
- **KALDI olanlar** için her birinin Önemli ve Bloklayan bulgularını tek satırlık özetlerle göster. Bunlar için onay sorma.

### 5. Kabul edilenleri işle
Kabul edilen her req için:
1. Başlıkta `durum: review` → `durum: kabul`. Başka hiçbir satırı değiştirme.
2. Dosyayı `drafts/` klasöründen `final/` klasörüne taşı (aynı dosya adıyla).
3. `final/Req-index.md` dosyasını `req-index-sablonu.md`'ye göre güncelle: dosya yoksa oluştur; req'in satırı varsa (örn. `yeniden açıldı`) onu güncelle, yoksa ekle. Satırlar ID'ye göre sıralı olsun.

Kabul edilmeyen GECTI req'ler `drafts/` içinde `durum: review` olarak kalır; bir sonraki `/req:finalize`'da yine aday olurlar.

### 6. Kalanları bırak
KALDI olan req'lere dokunma. Bunların FIN bulguları `/req:update <ID>` tarafından otomatik olarak açık bulgu sayılır.

### 7. Lint
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" requirements/final` çalıştır; FIN dosyası yazıldıysa onu da ekle. `[HATA]` varsa düzelt.

### 8. Bildir
```
FIN-01 · 3 aday
Kabul edildi: YB-001, YB-003  →  final/
Kaldı: YB-002 (Bloklayan 1: YB-001 ile ikon rengi çakışıyor)
Bekliyor: —
Sonraki adım: /req:update YB-002
```
Kalan req yoksa sonraki adım satırına `/req:create (eksik gereksinim önerileri)` yaz. Çapraz kontrol atlandıysa ilk satıra FIN numarası yerine `çapraz kontrol atlandı` yaz.

## Yapma
- Kullanıcı onaylamadan hiçbir req'i `final/` klasörüne taşıma.
- Req içeriğini değiştirme; yalnızca `durum` alanı değişir.
- KALDI olan bir req'i kabul etme, kullanıcı istese bile. Bunun yerine `/req:update` öner.
- Daha önce yazılmış FIN dosyalarını değiştirme.
