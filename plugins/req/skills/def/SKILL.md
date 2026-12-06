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
| `${CLAUDE_PLUGIN_ROOT}/shared/rubrik.md` | Review'in neye bakacağı; sorularını buna göre sor |
| `${CLAUDE_PLUGIN_ROOT}/scripts/lint.py` | Format denetimi |
| `${CLAUDE_PROJECT_DIR}/requirements/req.config.json` | `bas_harf` (ID ön eki, örn. YB) |
| `${CLAUDE_PROJECT_DIR}/requirements/sozluk.md` | Varsa: terimleri buradaki gibi kullan |

Başlamadan önce `req-sablonu.md` ve `rubrik.md` dosyalarını oku. Formatı ezberden yazma.

**Python komutu:** `python3` yazan her yerde sistemde çalışanı kullan. Önce `python3`, olmazsa `python`, o da olmazsa `py -3` dene (Windows'ta genellikle `python` çalışır).

`requirements/` klasörü ya da `req.config.json` yoksa dur. Kullanıcıya klasör yapısını göster (`drafts/`, `reviews/`, `final/`, `req.config.json`) ve oluşturmayı teklif et. Onay gelirse oluştur, `bas_harf` değerini kullanıcıya sor.

## Adımlar

### 1. Talebi anla ve geri söyle
Kullanıcının talebini 2-3 cümleyle kendi kelimelerinle özetle ve "Bunu mu demek istedin?" diye sor. Özette şunlar olsun:
- Kim, neyi, neden istiyor (tahmin ettiğin kısımları "tahminim:" diye işaretle)
- Bu req'in sınırı: tek bir ihtiyaç mı?

**Talep birden fazla ihtiyaç içeriyorsa** (örn. "uçak eklensin, silinsin ve raporlansın"), bunları ayrı req'ler olarak böl. Kullanıcıya hangisiyle başlamak istediğini sor. Diğerlerini en sonda "ayrıca `/req:def` ile tanımlanabilir" diye listele. Hepsini tek req'e koyma.

### 2. Benzer req var mı kontrol et
`drafts/` ve `final/` içindeki req'lerin `baslik` ve Amaç bölümlerine bak. Benzer bir req varsa kullanıcıya göster ve sor: "Bu yeni bir req mi, yoksa YB-00X'in güncellemesi mi?" Güncellemeyse dur ve `/req:update` öner.

### 3. Soru-cevap turları
Şablonun bölümlerini doldurmak için sorular sor. Kurallar:
- **Bir turda en fazla 4 soru** sor. Mümkünse AskUserQuestion aracını kullan, seçenekli sor.
- **Her soruda bir öneri ver.** Örneğin "Koordinat formatı ne olsun? Önerim: WGS84 ondalık derece (enlem -90..90, boylam -180..180)". Kullanıcı öneriyi kabul edebilir ya da kendi cevabını yazabilir.
- **Cevabı bilinmeyen bir şeyi uydurma.** Kullanıcı "bilmiyorum" ya da "sonra bakarız" derse o konuyu **Açık sorular** bölümüne yaz.
- Öneri olarak verdiğin bir sayı ya da değer, kullanıcı kabul etmeden req'e girmez.

Turları aşağıdaki sırayla ilerlet. Bir bölümün cevabı zaten belliyse o bölüm için soru sorma.

| Tur | Konu | Review'de hangi kritere gider |
|-----|------|------------------------------|
| A | Amaç ve gerekçe (neden gerekli, hangi sorunu çözüyor), talep sahibi (kişi veya ekip adı; baş harf değil), kaynak (toplantı, tarih, ticket no) | İzlenebilirlik |
| B | Aktörler ve yetkiler (kim yapabilir, kim yalnızca görür), kapsam içi ve **kapsam dışı** (komşu işlerden hangileri bu req'e dahil değil) | Eksiksizlik |
| C | Fonksiyonel gereksinimler: her biri tek bir yetenek, aktörü belli, Priority'si (Must/Should/Could/Won't) seçili | Netlik, Uygulanabilirlik |
| D | Veri ve sınırlar: girdi formatları, değer aralıkları, en fazla/en az sayılar; ölçülebilir NFR'ler (süre, kapasite) | Netlik, Eksiksizlik |
| E | Hata durumları: geçersiz girdi, sınır aşımı, yetkisiz kullanıcı, olmayan kayıt; her biri için beklenen davranış | Eksiksizlik |
| F | Kabul kriterleri: **her FR için en az bir** Given/When/Then senaryosu. Bunları sen öner, kullanıcı onaylasın | Test edilebilirlik |

**Belirsiz kelime avı:** Kullanıcının cevaplarında "hızlı", "kolay", "kullanıcı dostu", "uygun", "esnek", "gerektiğinde", "vb.", "gibi" kelimelerini görürsen hemen ölçülebilir karşılığını sor. Örneğin: "'Hızlı' derken kaç saniye?"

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
