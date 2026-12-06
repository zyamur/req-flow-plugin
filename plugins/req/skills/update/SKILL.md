---
name: update
description: Bir req'i review bulgularına göre düzeltir. Bulguları "yazım" (req'teki bilgiyle düzeltilebilir) ve "bilgi" (talep sahibine sorulmalı) diye ayırır, planı onaya sunar, gerekeni sorar, uygular ve Değişiklik geçmişine bulgu numaralarıyla not düşer. Kullanıcı "/req:update YB-001", "bulguları düzelt", "review'e göre güncelle" dediğinde kullanılır.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
---

# /req:update

Argüman: `$ARGUMENTS` (bir req ID'si, örn. `YB-001`; ID'den sonra serbest metin gelebilir: talep sahibinden gelen cevaplar, örn. `YB-002 bir vardiyada en fazla 3 izleyici`)

Bu skill bir req'i **yalnızca açık bulgulara göre** değiştirir. Bulguyla ilgisi olmayan bir şeyi düzeltmez, yeniden yazmaz, "iyileştirmez".

## Kullandığı dosyalar

| Dosya | Ne için |
|-------|---------|
| `${CLAUDE_PLUGIN_ROOT}/shared/req-sablonu.md` | Req formatı, ID kuralları, FR yazım kalıbı |
| `${CLAUDE_PLUGIN_ROOT}/shared/soru-rehberi.md` | "Bilgi" bulguları için soru biçimi ve Türkçe kuralları |
| `${CLAUDE_PLUGIN_ROOT}/shared/rubrik.md` | Bulguların ne anlama geldiği |
| `${CLAUDE_PLUGIN_ROOT}/scripts/lint.py` | Format denetimi ve dil taraması |
| `${CLAUDE_PROJECT_DIR}/requirements/` | Req, review ve FIN dosyaları |

**Dosyaları okuma:** Dosyaları **Read aracıyla tek tek** oku. Birden fazla dosyayı tek bir Bash komutunda `cat` ile birleştirme; uzun çıktı kırpılır. Varlık kontrolü için Glob ya da `ls` kullan.

**Python komutu:** `python3` yazan her yerde sistemde çalışanı kullan. Önce `python3`, olmazsa `python`, o da olmazsa `py -3` dene.

## Adımlar

### 1. Req'i bul
- `drafts/<ID>_*.md` içinde ara. Bulamazsan `final/` içine bak.
- **Req `final/` içindeyse** (kabul görmüş): Kullanıcıya bunun kabul görmüş bir req'i yeniden açacağını söyle ve onay iste. Onay gelirse dosyayı `drafts/` klasörüne taşı ve `final/Req-index.md` içindeki satırının Durum sütununu `yeniden açıldı` yap. Onay gelmezse dur.
- Hiçbir yerde yoksa dur ve kullanıcıya söyle.

### 2. Açık bulguları topla
**Açık bulgu** şudur:
- `reviews/<ID>_R<n>.md` dosyalarından **en büyük turdakinin** bütün bulguları, ve
- `reviews/FIN-*.md` dosyalarında `## <ID>` bölümündeki bütün bulgular,
- **eksi** req'in Değişiklik geçmişi tablosunun "İlgili bulgu" sütununda zaten geçen ID'ler.

Hiç review dosyası yoksa dur ve `/req:review <ID>` öner.
Hiç açık bulgu yoksa dur, "Açık bulgu yok" de ve `/req:review <ID>` öner (req değiştiyse yeniden puanlanmalı).

**Bekleyen konular:** Req'in Açık sorular bölümünde "cevap bekleniyor" diye işaretli konular **tekrar sorulmaz**. Bu konulardan gelen bulgular **Bekliyor** türündedir:
- `$ARGUMENTS` içinde bu konuya bir cevap varsa onu kullan ve bulguyu **Bilgi** gibi işle (cevap verilmiş sayılır).
- Cevap yoksa bulguya dokunma.
- Açık bulguların **hepsi** Bekliyor türündeyse ve argümanda cevap yoksa: dosyayı **değiştirme**, sürümü **artırma**. Kullanıcıya bekleyen konuları listele ve üç yolu hatırlat: cevap gelince `/req:update <ID> <cevap>`; ya da bu konuyu kapsam dışına al / varsayım olarak yaz. Kullanıcı bu çalıştırmada kapsam dışı ya da varsayım seçerse uygula; seçmezse dur.

### 3. Bulguları sınıfla
Her açık bulguya bir **tür** ver:

| Tür | Ne zaman | Örnek |
|-----|----------|-------|
| **Yazım** | Düzeltme, req'te **zaten var olan** bilgiyle yapılabiliyor. Yeni bir değer, davranış ya da karar gerekmiyor. | Çeviri kalıbını düzeltmek; tek maddedeki iki yeteneği iki FR'ye bölmek; AC'nin Then kısmını gözlemlenebilir hale getirmek; FR'nin zaten söylediği bir yasağı ERR olarak açıkça yazmak |
| **Bilgi** | Düzeltme için talep sahibinin vermesi gereken bir **değer, davranış ya da karar** gerekiyor. | Çağrı kodu biçimi; en fazla kaç uçak; servis çökerse ne olacağı; çözülecek sorun; talep sahibi ve kaynak |

Kararsız kalırsan **Bilgi** say. Bir değeri uydurmaktansa sormak her zaman daha iyidir.

### 4. Planı göster
Kullanıcıya iki bölümlük kısa bir plan göster:

```
Yazım düzeltmeleri (req'teki bilgiyle)
| Bulgu | Değişiklik |
| R1-01 | FR-02: "Ne zaman bir uçak eklenirse, sistem…" → "Bir uçak eklendiğinde sistem…" |
| R1-02 | FR-03 ikiye bölünüyor: FR-03 (görme), FR-04 (ekleme yasağı); AC-03 FR-04'e bağlanıyor |

Sorulacaklar (talep sahibinin bilgisi gerekiyor)
- R1-04: Çağrı kodu biçimi
- R1-05: Aynı anda en fazla uçak sayısı
```

Yazım düzeltmesi varsa onlar için **toplu kabul** sor (`soru-rehberi.md` → Toplu kabul biçimi); yoksa bu soruyu atla:
- "Hepsini uygula (Recommended)" / "Tek tek bakmak istiyorum".
- Kullanıcı bir düzeltmeyi istemezse o bulgu **Gerekçeyle reddedildi** olur; gerekçeyi kullanıcıya sor (tek cümle yeterli).

### 5. Bilgi bulgularını sor
`soru-rehberi.md`'deki biçimle sor: tek cümlelik soru, "Neden:" satırı, seçenekler.
- **Öneri kuralları** rehberdeki gibidir: teknik konularda `(Recommended)` öneri ver; **iş politikası kararlarında öneri verme**, seçenekleri tarafsız sun.
- **Önerdiğin davranış eksiksiz olsun:** tekrar deneme, bekleme ya da zaman aşımı öneriyorsan sınırını da seçeneğe yaz (kaç kez, ne kadar süre, sonra ne olur). Eksik öneri bir sonraki review'de yeni bulgu doğurur.
- Bir turdaki bütün soruların önerisi varsa **toplu kabul** sun (rehberdeki biçim). Yoksa tek tek sor.
- Bir turda en fazla 4 soru, en fazla 2 tur. Kalanları kullanıcıya liste olarak göster ve "Bunları sonra mı soralım?" diye sor.
- Somut örnek kur: "TK1923 gibi bir kod mu, yoksa 3 harf + 4 rakam mı?" gibi.
- Kullanıcı bulguya katılmazsa: **Gerekçeyle reddedildi**, gerekçeyi yaz.
- Kullanıcı soruda doğrudan "Bilmiyorum, talep sahibine sorulsun" seçeneğini seçtiyse bu, aşağıdaki 1. yoldur; "Bu teslimin dışında kalsın" seçtiyse 2. yoldur. Bekleyen sorusunu ayrıca sorma.
- Kullanıcı yalnızca "bilmiyorum" derse ona üç yol sun (iş kararı olduğu için öneri yok):
  ```
  Sekme: Bekleyen
  <konu> şimdilik bilinmiyor. Nasıl ilerleyelim?
  Neden: Cevabı bilinmeyen konu, req'in kabul edilmesini bekletir.

  1. Talep sahibine sorulsun
     Konu "cevap bekleniyor" olarak kalır; req cevap gelene kadar geçemez.
  2. Bu teslimin dışına alınsın
     Konu Kapsam dışı bölümüne yazılır; req bu konu olmadan ilerler.
  3. Varsayımla ilerlensin
     Bir değer ya da davranış varsayılır ve "talep sahibi onaylamadı" notuyla yazılır.
  ```
  - **1** seçilirse ya da kullanıcı yine karar veremezse: **Cevap bekliyor**. Açık sorular'daki maddeyi `<konu>: talep sahibine soruldu, cevap bekleniyor.` biçimine getir (yoksa ekle).
  - **2** seçilirse: konuyu Kapsam dışı bölümüne yaz, Açık sorular'dan çıkar; bulgu **uygulandı** sayılır.
  - **3** seçilirse: varsayılacak değeri ya da davranışı kullanıcıya sor (öneri verebilirsin; teknik değilse tarafsız seçenekler sun). Varsayımlar ve kısıtlar bölümüne `Varsayım: <değer/davranış>; talep sahibi henüz onaylamadı.` yaz, Açık sorular'dan çıkar; bulgu **uygulandı** sayılır.
- Toplu kabul edilen öneriler kabul edilmiş cevap sayılır. Kullanıcının kabul etmediği bir değer req'e girmez.

### 6. Uygula
Req dosyasını düzenle. Kurallar:
- **Yalnızca açık bulgularla ilgili** satırları değiştir. Künye (talep_sahibi, Kaynak) kullanıcı verdiyse güncellenir.
- **ID'leri asla yeniden numaralama.** Yeni madde en büyük numaranın bir fazlasını alır (FR-04, AC-05…) ve tablonun **sonuna** eklenir.
- Varsayılan bir **davranış** (örn. "iade saatte bir tekrar denenir") ilgili ERR ya da AC satırına yazılır; Varsayımlar bölümüne ayrıca "ERR-05'teki davranış varsayımdır; talep sahibi henüz onaylamadı." notu düşülür.
- **FR silme.** Bir FR gereksiz hale geldiyse Priority'sini `Won't` yap ve metnin başına `(Kaldırıldı)` ekle. Bağlı AC ve ERR'ler kalır.
- Bir FR'yi böldüğünde, ona bağlı AC ve ERR satırlarının FR sütununu doğru yeni FR'ye bağla. Her FR'nin en az bir AC'si kalsın.
- Cevaplanan bir açık soruyu Açık sorular bölümünden çıkar. Bölüm boşalırsa yalnızca `Açık soru yok.` yaz.
- Yeni metin `req-sablonu.md`'deki FR kalıbına ve `soru-rehberi.md`'deki Türkçe kurallarına uysun. Lint'in dil taramasına takılacak bir kelime ekleme.
- **Başlık alanları:** `surum` ikinci hanesi bir artar (1.0 → 1.1, 1.9 → 1.10). `durum: guncellendi`. `son_skor` değişmez.
- **Değişiklik geçmişi:** Tabloya **tek bir** satır ekle:
  ```
  | 1.1 | <bugün> | <özet> | R1-01, R1-02, R1-04 |
  ```
  - **İlgili bulgu** sütununa bu çalıştırmada ele alınan **bütün** bulgu ID'lerini yaz: uygulananlar, reddedilenler ve cevap bekleyenler.
  - **Değişiklik** sütununda her bulgu için kısa bir not ver, noktalı virgülle ayır:
    `R1-01 FR-02 kalıbı düzeltildi; R1-02 FR-03 ikiye bölündü (FR-04 eklendi); R1-05 reddedildi: kapasite sınırı yok, harita sayfalı gösteriyor; R1-06 cevap bekliyor`
  - Hücrede `|` karakteri kullanma.

### 7. Lint
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" <req dosyası>` çalıştır.
- `[HATA]` varsa düzelt, `[TEMİZ]` görene kadar tekrarla.
- Bu güncellemeyle **yeni** bir `~ uyarı` oluştuysa (önceden olmayan bir belirsiz kelime gibi) onu da düzelt. Önceden var olan ve bir bulguyla ilgisi olmayan uyarılara dokunma.

### 8. Bildir
```
YB-001 · v1.1 · guncellendi
Uygulanan 5 · Reddedilen 1 · Cevap bekleyen 1 · Varsayım 0 · Kapsam dışına alınan 0
Sonraki adım: /req:review YB-001
```
Cevap bekleyen bulgu varsa bunları listele ve "talep sahibine sorulmalı; cevap gelmeden req review'den geçemez" de.
Req'in sürümü 1.3 ya da üstüyse ve hâlâ Önemli ya da Bloklayan bulgu kaldıysa, döngüye girildiğini söyle ve hangi konuların tekrar ettiğini göster.

## Yapma
- Açık bulgusu olmayan bir maddeyi değiştirme.
- Kullanıcının vermediği bir değeri, sayıyı ya da davranışı req'e yazma.
- ID'leri yeniden numaralama, FR silme.
- Review dosyalarını değiştirme.
- Req'i kendin puanlama; yeniden puanlama `/req:review`'in işi.
