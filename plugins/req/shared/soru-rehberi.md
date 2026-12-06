# Soru rehberi

`/req:def` sorularını bu rehbere göre sorar. Her soru, req şablonundaki bir bölümü doldurmak
ve review'in bir kriterini karşılamak için vardır. Hangi sorunun nereye gittiği tabloda yazılı.

## Dayanak

| Kaynak | Bu rehbere ne kattı |
|--------|---------------------|
| ISO/IEC/IEEE 29148 (tek bir gereksinimin özellikleri: gerekli, tekil, belirsiz olmayan, doğrulanabilir, eksiksiz, uygulanabilir, izlenebilir) | Rubrik kriterleri; "her FR tek bir yetenek" kuralı |
| Requirements smells (ISO 29148'e dayalı belirsiz kelime listesi: "kullanıcı dostu", "kolay", "mümkün olduğunca") | Belirsiz kelime avı |
| EARS, istenmeyen davranış kalıbı ("Eğer … ise, sistem …") | Hata durumları turu; FR yazım kalıbı |
| Gereksinim çıkarma pratiği (gerekçe ve varsayımlar, terim tanımları, kabul kriterleri, öncelikler, kapsam dışı) | Tur sırası; Varsayımlar ve kısıtlar bölümü |

## Soru yazım kuralları

### Biçim
Her soru üç parçadan oluşur:

```
<Tek cümlelik soru>
Neden: <Bu cevap req'te neyi belirleyecek, tek cümle>

1. <Kısa seçenek> (Recommended)
   <Seçeneğin ne demek olduğu, tek satır>
2. <Kısa seçenek>
   <tek satır>
3. <Kısa seçenek>
   <tek satır>
```

- **Soru tek cümledir.** Öneri, karar ya da kapsam notu soru cümlesine girmez.
- **"Neden" satırı zorunludur.** Kullanıcı cevabının neyi etkileyeceğini görmelidir.
- **Öneri yalnızca seçeneklerde görünür,** bir kez ve `(Recommended)` etiketiyle. Soru metninde "Önerim: …" yazılmaz.
- **Seçenek başlığı 2-5 kelimedir.** Açıklama satırı tek satırı geçmez.
- **Sekme etiketi** (AskUserQuestion `header`) en fazla 12 karakterdir ve bir isimdir: "Ekleme yolu", "Talep sahibi", "Hata durumu".
- AskUserQuestion kullanırken soru cümlesini ve "Neden:" satırını `question` alanına iki satır olarak yaz.
- Terimler İngilizce kalır: FR, NFR, AC, Priority, Must/Should/Could/Won't, Given/When/Then. Cümleler Türkçedir.

### Doğal Türkçe
- **Hitap kullanma.** "Sizden", "senin" gibi kelimeler yerine soruyu konu üzerine kur: "Uçağı kim ekleyebilir?"
- **Etken çatı kullan, özneyi söyle.** "Konum güncellenir" değil, "Operatör konumu günceller".
- **Kısa cümle kur.** Bir cümlede bir fikir olsun.
- **İngilizceden kalıp çeviri yapma.** Aşağıdaki tabloya bak.

| Böyle yazma | Böyle yaz |
|-------------|-----------|
| Sınırı "yalnızca ekleme" olarak tutuyorum. | Bu req yalnızca eklemeyi kapsıyor. |
| Kimlik + konum | Çağrı kodu ve koordinat |
| Anlayışımı doğrulamak için onay isteyeceğim. | Doğru anladım mı? |
| Bu durumda kapsam çok farklı olur. | Bu seçenek ayrı bir req gerektirir. |
| Kullanıcı dostu bir şekilde gösterilmeli | (ölçülebilir hale getir: boyut, renk, etiket) |
| … yapabilmeli olmalı | … yapabilmeli |
| Hangi aksiyon alınmalı? | Sistem ne yapmalı? |

## Tur sırası ve soru bankası

Her turda en fazla 4 soru sor. Bir bilgi kullanıcının ilk mesajında zaten varsa o soruyu atla.
Aşağıdaki sorular örnektir. Konuya göre uyarla, ama biçimi ve "Neden" satırını koru.

### Tur 0: Anlama (soru değil, özet)
```
Doğru anladım mı?
<2-3 cümle: kim, neyi, neden istiyor. Tahmin edilen kısımlar "(tahmin)" ile işaretli.>
Bu req yalnızca <X>'i kapsıyor. <Y> ve <Z> ayrı req olarak tanımlanabilir.
```

### Tur A: Amaç ve izlenebilirlik → Amaç, Kaynak, başlık alanları
| Sekme | Soru | Neden |
|-------|------|-------|
| Amaç | Bu özellik hangi sorunu çözecek? | Gerekçesi olmayan req'in gerekli olup olmadığı tartışılamaz. |
| Talep sahibi | Bu talebi kim istedi? | Sorular ve onay için muhatap belli olmalı. Bir kişi ya da ekip adı olmalı. |
| Kaynak | Talep nereden geldi? | Req'in kaynağına geri dönülebilmeli: toplantı ve tarihi, e-posta, ticket no. |

### Tur B: Kapsam ve aktörler → Kapsam, Aktörler
| Sekme | Soru | Neden |
|-------|------|-------|
| Aktörler | Bu işlemi kim yapabilir? | Yetki kuralları ve hata durumları buna göre yazılır. |
| Diğer roller | Diğer kullanıcılar ne görür? | Yetkisiz erişimde sistemin davranışı belirlenir. |
| Kapsam dışı | Bunlardan hangileri bu req'e dahil değil? | Komşu işlerin sessizce kapsama girmesini önler. Seçenekleri çoklu seçimli sun. |

### Tur C: Varsayımlar ve kısıtlar → Varsayımlar ve kısıtlar
| Sekme | Soru | Neden |
|-------|------|-------|
| Varsayım | Bu req neyin zaten var olduğunu varsayıyor? | Varsayım yanlışsa req de yanlış olur; açıkça yazılmalı. Örnek: "Harita bileşeni mevcut." |
| Kısıt | Uyulması gereken bir teknik ya da kurumsal kısıt var mı? | Çözüm seçeneklerini daraltır. Örnek: koordinat sistemi, kullanılacak harita kütüphanesi. |

### Tur D: Fonksiyonel gereksinimler → Fonksiyonel gereksinimler
| Sekme | Soru | Neden |
|-------|------|-------|
| Ekleme yolu | Kullanıcı <işlemi> nasıl yapacak? | Ekleme yolu kabul kriterlerini ve hata durumlarını belirler. |
| Priority | Bu yetenek ne kadar önemli? | Seçenekler: Must, Should, Could, Won't. Sürüm planlaması buna göre yapılır. |

FR'leri yazarken her FR **tek bir yetenek** olsun ve kalıba uysun:
`[Ne zaman <tetikleyici>,] <aktör/sistem> <nesne>yi <eylem>-ebilmeli/-meli.`
Örnek: "Operatör çağrı kodu ve koordinat girerek haritaya uçak ekleyebilmeli."

### Tur E: Veri, sınırlar ve NFR → Fonksiyonel olmayan gereksinimler, FR detayları
| Sekme | Soru | Neden |
|-------|------|-------|
| Zorunlu alan | <Nesne> için hangi bilgiler zorunlu? | Eksik girişte ne olacağı ve kaydın nasıl ayırt edileceği buna bağlı. |
| Format | <Alan> hangi formatta girilecek? | "Geçerli değer" tanımlanmadan kabul kriteri test edilemez. |
| Kapasite | Aynı anda en fazla kaç <nesne> olacak? | Performans hedefi ve sınır aşımı davranışı buna göre yazılır. |
| Süre | <İşlem> en geç kaç saniyede tamamlanmalı? | "Hızlı" ölçülemez; ölçülebilir bir hedef gerekir. |

### Tur F: Hata durumları → Hata durumları
EARS'ın istenmeyen davranış kalıbını kullan. Her biri için bir soru sor:
`Eğer <durum> olursa sistem ne yapmalı?`

Mutlaka değerlendir:
- Geçersiz ya da eksik girdi
- Tekrar eden kayıt (aynı kimlik)
- Sınır aşımı (kapasite, değer aralığı)
- Yetkisiz kullanıcı
- Bağımlı bir sistemin yanıt vermemesi (varsa)

Neden satırı: "Hata durumları yazılmazsa geliştirici kendi tahminini uygular."

### Tur G: Kabul kriterleri → Kabul kriterleri
Her FR için bir Given/When/Then senaryosu **sen öner**, kullanıcı onaylasın ya da düzeltsin.
Hata durumlarından en önemlisi için de bir AC öner.

```
FR-01 için kabul kriteri doğru mu?
Neden: Bu senaryo, özelliğin bitip bitmediğini test etmek için kullanılacak.

1. Uygun (Recommended)
   Given harita açık, When operatör geçerli çağrı kodu ve koordinat girer, Then uçak 1 sn içinde o konumda görünür.
2. Düzeltmek istiyorum
   Senaryoyu kendin yaz.
```

## Belirsiz kelime listesi

Kullanıcının cevabında bunlardan biri geçerse ölçülebilir karşılığını sor:
hızlı, yavaş, kolay, basit, kullanıcı dostu, sezgisel, esnek, uygun, yeterli, makul, verimli,
güvenli (neye karşı?), gerektiğinde, mümkün olduğunca, vb., gibi, çok, az, genellikle.
