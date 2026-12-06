---
name: def
description: Kullanıcının bir ihtiyacından soru-cevap yoluyla tek bir gereksinim (req) dosyası oluşturur. Kullanıcı "/req:def haritaya uçak eklensin", "yeni bir gereksinim tanımlayalım", "şunu req'e çevir" dediğinde kullanılır. Her çalıştırmada YALNIZCA BİR req oluşturur.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
---

# /req:def

Argüman: `$ARGUMENTS` (kullanıcının talebi, serbest metin; boşsa kullanıcıya ne istediğini sor)

Bu skill bir ihtiyacı, `/req:review`'den geçebilecek bir req dosyasına dönüştürür.
Asıl iş dosya yazmak değil, **doğru soruları sormaktır**. Review'in sonradan yakalayacağı eksikleri burada, kullanıcıyla konuşarak kapat.

## Kullandığı dosyalar

| Dosya | Ne için |
|-------|---------|
| `${CLAUDE_PLUGIN_ROOT}/shared/req-sablonu.md` | Çıktının birebir formatı, ID kuralları, izinli değerler |
| `${CLAUDE_PLUGIN_ROOT}/shared/soru-rehberi.md` | **Soruların biçimi, Türkçe yazım kuralları, tur sırası ve soru bankası** |
| `${CLAUDE_PLUGIN_ROOT}/shared/rubrik.md` | Review'in neye bakacağı |
| `${CLAUDE_PLUGIN_ROOT}/scripts/lint.py` | Format denetimi |
| `${CLAUDE_PROJECT_DIR}/requirements/req.config.json` | `bas_harf` (ID ön eki, örn. YB) |
| `${CLAUDE_PROJECT_DIR}/requirements/sozluk.md` | Varsa: terimleri buradaki gibi kullan |

Başlamadan önce `req-sablonu.md`, `soru-rehberi.md` ve `rubrik.md` dosyalarını oku. Formatı ve soruları ezberden yazma.

**Python komutu:** `python3` yazan her yerde sistemde çalışanı kullan. Önce `python3`, olmazsa `python`, o da olmazsa `py -3` dene (Windows'ta genellikle `python` çalışır).

`requirements/` klasörü ya da `req.config.json` yoksa dur. Kullanıcıya klasör yapısını göster (`drafts/`, `reviews/`, `final/`, `req.config.json`) ve oluşturmayı teklif et. Onay gelirse oluştur, `bas_harf` değerini kullanıcıya sor.

## Adımlar

### 1. Talebi anla ve geri söyle
`soru-rehberi.md` → Tur 0 biçimiyle talebi özetle ve "Doğru anladım mı?" diye sor.

**Talep birden fazla ihtiyaç içeriyorsa** (örn. "uçak eklensin, silinsin ve raporlansın"), bunları ayrı req'ler olarak böl. Kullanıcıya hangisiyle başlamak istediğini sor. Diğerlerini en sonda "ayrıca `/req:def` ile tanımlanabilir" diye listele. Hepsini tek req'e koyma.

### 2. Benzer req var mı kontrol et
`drafts/` ve `final/` içindeki req'lerin `baslik` ve Amaç bölümlerine bak. Benzer bir req varsa kullanıcıya göster ve sor: "Bu yeni bir req mi, yoksa YB-00X'in güncellemesi mi?" Güncellemeyse dur ve `/req:update` öner.

### 3. Soru-cevap turları
Soruları **`soru-rehberi.md`'deki biçim ve Türkçe kurallarıyla** sor, turları oradaki sırayla (A → G) ilerlet. Özetle:
- Her soru: tek cümlelik soru, altında "Neden:" satırı, ardından seçenekler.
- Öneri yalnızca seçeneklerde, bir kez ve `(Recommended)` etiketiyle.
- Bir turda en fazla 4 soru. Mümkünse AskUserQuestion aracını kullan.
- Cevabı zaten belli olan soruyu sorma.
- **Cevabı bilinmeyen bir şeyi uydurma.** Kullanıcı "bilmiyorum" ya da "sonra bakarız" derse o konuyu **Açık sorular** bölümüne yaz.
- Kullanıcının kabul etmediği bir sayı ya da değer req'e girmez.
- Cevaplarda rehberdeki belirsiz kelimelerden biri geçerse ölçülebilir karşılığını sor.

### 4. Taslağı onaya sun
Dosyayı yazmadan önce kullanıcıya şunları kısa bir özet halinde göster:
- ID ve başlık
- FR listesi (ID, gereksinim, Priority)
- Kabul kriterleri tablosu
- Açık sorular

Ardından sor: "Bu haliyle yazayım mı, değiştirmek istediğin bir şey var mı?" Onay gelmeden dosyayı yazma.

### 5. ID'yi belirle ve dosyayı yaz
- **ID:** `<bas_harf>-<üç hane>`. `drafts/`, `final/` ve `reviews/` klasörlerinde bu ön ekle başlayan dosyaların en büyük numarasını bul, bir fazlasını kullan. Hiç dosya yoksa `001` ile başla. Review dosyalarına da bakmanın nedeni, req'i silinmiş ama review'i kalmış bir numarayı tekrar kullanmamak.
- **Dosya adı:** `drafts/<ID>_<kisa-ad>.md`. Kısa ad 2-4 kelimelik, küçük harfli, tireli olmalı ve Türkçe karakter içermemeli: ç→c, ğ→g, ı→i, ö→o, ş→s, ü→u. Örnek: `YB-002_ucak-silme.md`.
- **Başlık alanları:** `durum: taslak`, `surum: 1.0`, `son_skor: -`, `tarih:` bugünün tarihi (YYYY-MM-DD), `bagimliliklar:` 2. adımda bulduğun ilişkili req'ler, yoksa `[]`.
- **Değişiklik geçmişi:** `| 1.0 | <bugün> | İlk taslak | - |`
- Şablondaki bölüm adlarını ve sırasını birebir kullan. Köşeli parantezli yer tutucu bırakma.

### 6. Lint
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" requirements/drafts/<dosya>` çalıştır.
- `[HATA]` çıkarsa düzelt ve lint'i tekrar çalıştır, `[TEMİZ]` görene kadar devam et.
- `~ uyarı: kabul kriteri olmayan FR` çıkarsa kendin AC uydurma. Kullanıcıya o FR için bir senaryo öner, onay alınca ekle.

### 7. Bildir
Kısa bir özet ver:
```
YB-002 · Uçak silme · taslak
FR 3 · NFR 1 · AC 4 · ERR 2 · Açık soru 1
Dosya: requirements/drafts/YB-002_ucak-silme.md
Sonraki adım: /req:review YB-002
```
1. adımda talep bölündüyse kalan ihtiyaçları da listele.

## Yapma

- Bir çalıştırmada birden fazla req yazma.
- Kullanıcının onaylamadığı bir sayıyı, değeri ya da kabul kriterini req'e koyma.
- Req'i kendin puanlama ya da "review'den geçer" deme. Puanlama `/req:review`'in işi.
- `talep_sahibi` alanına `bas_harf` değerini yazma. Bu alan talebi yapan kişinin ya da ekibin adıdır.
- Şablonda olmayan bir bölüm ekleme.
- Soru metnine öneri, karar ya da kapsam notu sıkıştırma. Hitap kullanma ("sizden", "senin").
