---
name: def
description: Kullanıcının bir ihtiyacından kısa bir soru-cevapla (en fazla 8 soru) tek bir gereksinim (req) dosyası oluşturur. Kullanıcı "/req:def haritaya uçak eklensin", "yeni bir gereksinim tanımlayalım", "şunu req'e çevir" dediğinde kullanılır. Ayrıntılı görüşme istenirse /req:def-detayli kullanılır. Her çalıştırmada YALNIZCA BİR req oluşturur.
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

**Dosyaları okuma:** Plugin dosyalarını ve proje dosyalarını **Read aracıyla tek tek** oku. Birden fazla dosyayı tek bir Bash komutunda `cat` ile birleştirme; uzun çıktı kırpılır ve kuralların bir kısmı görünmez. Varlık kontrolü için Glob ya da `ls` kullan.
`requirements/sozluk.md` yoksa bu normaldir: hata sayma, oluşturma, sözlüksüz devam et.

**Python komutu:** `python3` yazan her yerde sistemde çalışanı kullan. Önce `python3`, olmazsa `python`, o da olmazsa `py -3` dene (Windows'ta genellikle `python` çalışır).

`requirements/` klasörü ya da `req.config.json` yoksa dur. Kullanıcıya klasör yapısını göster (`drafts/`, `reviews/`, `final/`, `req.config.json`) ve oluşturmayı teklif et. Onay gelirse oluştur, `bas_harf` değerini kullanıcıya sor.

## Adımlar

### 1. Talebi anla ve geri söyle
`soru-rehberi.md` → Tur 0 biçimiyle talebi özetle ve "Doğru anladım mı?" diye sor.

**Talep birden fazla ihtiyaç içeriyorsa** (örn. "uçak eklensin, silinsin ve raporlansın"), bunları ayrı req'ler olarak böl. Kullanıcıya hangisiyle başlamak istediğini sor. Diğerlerini en sonda "ayrıca `/req:def` ile tanımlanabilir" diye listele. Hepsini tek req'e koyma.

### 2. Benzer ve çelişen req var mı kontrol et
`drafts/` ve `final/` içindeki req'leri oku.
- **Benzer req:** `baslik` ve Amaç'ı yeni talebe çok yakın bir req varsa göster ve sor: "Bu yeni bir req mi, yoksa YB-00X'in güncellemesi mi?" Güncellemeyse dur ve `/req:update` öner.
- **Çelişen req:** Yeni talep, kabul görmüş (`final/`) bir req'in bir kuralıyla çelişiyorsa (aynı aktöre yasaklanmış bir işi istemek, aynı durum için farklı davranış istemek gibi) bunu **görüşmeden önce** göster:
  ```
  Sekme: Çelişki
  Bu talep YB-001'deki bir kuralla çelişiyor: "<kuralın metni>". Nasıl ilerleyelim?
  Neden: İki kabul görmüş kural birbirini tutmazsa geliştirici hangisine uyacağını bilemez.

  1. YB-001 değişmesin, talep ona uyacak şekilde daraltılsın
  2. YB-001 de değişsin (ayrıca /req:update YB-001 gerekir)
  3. Başka bir yol (yaz)
     İki kuralı birlikte yaşatan bir çözüm; örn. yeni bir rol ya da geçici yetki.
  4. Bilmiyorum, talep sahibine sorulsun
  ```
  **Seçilen çözümü kuralın metniyle karşılaştır:** Çözüm, YB-001'deki kuralın harfiyen okunuşunu değiştiriyorsa (örn. "İzleyici ekleyemez" kuralına bir istisna getiriyorsa) bu, 2. seçenek demektir: kullanıcıya YB-001'in de güncellenmesi gerektiğini söyle ve `/req:update YB-001` öner. Kuralın metnine dokunmuyorsa (örn. yetki yeni bir role veriliyor ve İzleyici kuralı aynen geçerli kalıyor) yeni req'in FR'lerini bu ayrımı açıkça gösterecek biçimde yaz.
  İş kararıdır, öneri verme. Cevaba göre talebi ve Tur 0 özetini bir cümleyle güncelle (Tur 0'ı yeniden sorma). Kuralı req'in **Varsayımlar ve kısıtlar** bölümüne kısıt olarak yaz ve `bagimliliklar` alanına o req'i ekle. Bu soru 8 soruluk bütçeye sayılmaz.

### 3. Görüşme turları
Mod: **Hızlı** (bu skill `/req:def-detayli` tarafından detaylı modda çağrılmadıysa).

**Hızlı mod:** `soru-rehberi.md` → "Hızlı mod turları". Tur 0'dan sonra **H1**, **H2** ve bütçe kaldıysa **H3**; toplam **en fazla 8 soru** (toplu kabulle geçilen tur 1 sayılır). Cevabı ilk mesajda ya da önceki cevaplarda olan soruyu sorma. Bütün sorularının önerisi olan turda **toplu kabul** sun. Bütçe bitince sorulamayan önemli konuları "sorulmadı" notuyla Açık sorular bölümüne yaz. Gerekirse büyüklük uyarısını ver.

**Detaylı mod:** `soru-rehberi.md` → Tur 1-6, turda en fazla 4 soru.

| Tur | Konu | Doldurduğu bölümler |
|-----|------|---------------------|
| 1 | Bugünkü durum: iş nasıl yapılıyor, ne sorun çıkıyor, çözülmezse ne olur | Amaç, Varsayımlar |
| 2 | Kullanım anı: hangi durumda, hangi bilgilerle, sonunda ne için; kim yapabilir | Aktörler, FR |
| 3 | Somut örnekler: sen örnek kurarsın, kullanıcı ne olması gerektiğini söyler | AC, Hata durumları, Açık sorular |
| 4 | Başarı ölçütü: nasıl anlaşılır, kaç saniye, kaç adet | NFR, AC'lerin "Then" kısmı |
| 5 | Sınır: kapsam dışı (çoklu seçim), kısıtlar | Kapsam, Kısıtlar |
| 6 | Kapanış: "Sormadığım ama bilmem gereken bir şey var mı?" | Herhangi biri |

Her iki modda geçerli kurallar:
- **Çözümü değil işi sor.** "Hangi özellikleri istiyorsun?" diye sorma; özellikler cevaplardan çıkar.
- **Soyut kural sorma, somut örnek kur:** gerçekçi değerlerle, her örnek tek bir noktayı sınasın.
- **Talep sahibi ve kaynağı görüşmede sorma.** Bunlar taslak onayında künye olarak doldurulur.
- Her soru: tek cümlelik soru + "Neden:" satırı + seçenekler. "Neden" satırı cevabın üründe neyi değiştireceğini kullanıcının iş diliyle söyler; rehberdeki yasaklı kelimeleri kullanma.
- Öneri yalnızca seçeneklerde, bir kez, `(Recommended)` etiketiyle. **İş politikası kararlarında öneri verme** (rehbere bak). Mümkünse AskUserQuestion kullan.
- **Bilinmeyeni uydurma:** "bilmiyorum" cevabı Açık sorular bölümüne yazılır. Kullanıcının kabul etmediği bir sayı ya da değer req'e girmez. Toplu kabul edilen öneriler kabul edilmiş sayılır.
- Cevaplarda rehberdeki belirsiz kelimelerden biri geçerse ölçülebilir karşılığını sor (hızlı modda bu da 8 soruya dahildir).

### 4. Taslağı onaya sun
`soru-rehberi.md` → **Taslak onayı** biçimiyle taslağı göster. En üstte künye (talep sahibi, kaynak) doldurulabilir olarak durur; ardından Amaç, FR listesi (Priority ile), kabul kriterleri, hata durumları ve açık sorular gelir.

Taslağın sonunda **"Önerilerden gelenler"** başlığıyla, kullanıcının kendisi söylemediği ama toplu kabulle onayladığı değerleri ayrıca listele (uyarı metinleri, zaman aşımları, formatlar, bildirimler). Böylece kullanıcı neyi kendisinin söylediğini, neyi öneriden kabul ettiğini görür.

Sor: "Bu haliyle yazayım mı? Künyeyi ya da herhangi bir maddeyi değiştirmek istersen yaz." Onay gelmeden dosyayı yazma.
Künye boş kalırsa `talep_sahibi: Belirtilmedi` ve Kaynak bölümüne `Belirtilmedi.` yaz.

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
- Dil taraması uyarıları (`[S1 …]` – `[S7 …]`) için: ifade sorunuysa (S1-S6) metni düzelt; bir değer gerekiyorsa (S7 ölçütsüz NFR) kullanıcıya bir kez sor, bilmiyorsa ölçütü kaldırıp konuyu Açık sorular'a yaz. Taslağı dil uyarısıyla bırakma.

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
- Görüşmeye talep sahibi ya da kaynak sorusuyla başlama; ilk sorular kullanıcının işi ve sorunu hakkında olmalı.
