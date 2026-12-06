---
name: create
description: Kabul görmüş ve taslaktaki req'leri tarayıp eksik kalmış gereksinimleri bulur, gerekçeleriyle aday olarak önerir. Kullanıcının seçtiği adaylar /req:def ile tanımlanır. Kullanıcı "/req:create", "eksik gereksinim var mı", "başka neye ihtiyacımız olabilir", "listeyi tara" dediğinde kullanılır.
---

# /req:create

Argüman: `$ARGUMENTS` (boş ya da odaklanılacak bir konu, örn. `güvenlik` veya `uçak`)

Bu skill req **yazmaz**. Var olan req'lerden yola çıkarak "bunu istemedin ama buna da ihtiyaç olabilir" dediği adayları bulur, gerekçesini gösterir ve kullanıcı seçerse `/req:def`'e yönlendirir. Her aday, mevcut bir req'teki **somut bir ifadeye** dayanmalıdır; boşluktan aday üretme.

## Kullandığı dosyalar

| Dosya | Ne için |
|-------|---------|
| `${CLAUDE_PROJECT_DIR}/requirements/final/` | Kabul görmüş req'ler ve `Req-index.md` |
| `${CLAUDE_PROJECT_DIR}/requirements/drafts/` | Üzerinde çalışılan req'ler (bunları tekrar önermemek için) |
| `${CLAUDE_PROJECT_DIR}/requirements/adaylar.md` | Daha önce önerilmiş ve reddedilmiş adaylar (varsa) |
| `${CLAUDE_PLUGIN_ROOT}/shared/soru-rehberi.md` | Soru biçimi ve Türkçe kuralları |

**Dosyaları okuma:** Dosyaları **Read aracıyla tek tek** oku; `cat` ile birleştirme. Varlık kontrolü için Glob ya da `ls` kullan.

## Adımlar

### 1. Tara
`final/` ve `drafts/` içindeki bütün req'leri oku. `final/` boşsa ve `drafts/` da boşsa dur: "Taranacak req yok, önce /req:def ile bir req tanımla" de.
Yalnızca `drafts/` doluysa devam et ama bulduğun adayların taslak req'lere dayandığını belirt.

### 2. Adayları bul
Aşağıdaki merceklerle bak. Her mercekte **somut bir kanıt** ara: hangi req'in hangi bölümünde hangi ifade.

| Mercek | Neye bakılır | Örnek kanıt → aday |
|--------|--------------|--------------------|
| **Kapsam dışı bırakılanlar** | Req'lerin "Kapsam dışı" bölümünde sayılan işler | YB-001 kapsam dışı: "Uçak silme" → "Haritadan uçak silme" |
| **Yaşam döngüsü** | Bir nesne oluşturuluyorsa görüntüleme, değiştirme, silme, listeleme, arama var mı? | Uçak ekleniyor ama hiçbir req'te listeleme yok → "Haritadaki uçakları listeleme" |
| **Açık sorular** | Kabul görmüş req'lerde hâlâ açık kalan ve ayrı bir yetenek gerektiren sorular | "Aynı anda en fazla kaç uçak?" → kapasite aşımı davranışı için ayrı req |
| **Aktörler ve roller** | Req'lerde geçen her rolün kendi işini yapabileceği req var mı; rolleri kim atıyor? | "İzleyici rolü" geçiyor ama rol atama yok → "Kullanıcıya rol atama" |
| **Dış bağımlılıklar** | Req'lerin dayandığı ama tanımlanmamış sistemler | "Harita servisi" geçiyor → "Harita servisine erişilemediğinde çalışma" |
| **Kalite özellikleri** | Req seti genelinde hiç NFR olmayan alanlar: performans, güvenilirlik, güvenlik, denetim kaydı, kullanılabilirlik | Kimin uçak eklediği kaydedilmiyor → "Ekleme işlemlerinin kaydını tutma" |

`$ARGUMENTS` bir konu içeriyorsa yalnızca o konuyla ilgili adayları ara.

### 3. Ele
Şu adayları listeden çıkar:
- `drafts/` ya da `final/` içinde zaten karşılığı olanlar (başlık ve Amaç'a bak).
- `adaylar.md` içinde daha önce **reddedildi** diye işaretlenmiş olanlar. ("seçilmedi" olanlar yine önerilebilir; tabloda "(daha önce seçilmedi)" notu düş.)
- Kanıtı olmayanlar ("genelde sistemlerde olur" gerekçe değildir).
- Mevcut bir req'in küçük bir düzeltmesi olanlar. Bunları ayrıca "Bunlar yeni req değil, `/req:update` ile eklenebilir" diye listele.

**Önerilen Priority:** güvenlik ya da veri kaybı riski → Must; başka bir req'in kapsam dışı bıraktığı ve onun Amaç'ı için gerekli iş → Should; diğerleri → Could. İş kararıdır, kullanıcı değiştirebilir.

En fazla **7** aday bırak. Önceliği yüksek olanları başa koy: kapsam dışı bırakılmış Must işler, güvenlik ve veri kaybı riskleri, birden fazla req'in dayandığı boşluklar.

### 4. Göster
Adayları tablo olarak göster:

```
| # | Aday | Gerekçe (kanıt) | Mercek | Önerilen Priority |
| 1 | Haritadan uçak silme | YB-001 Kapsam dışı: "Uçak silme" | Kapsam dışı | Should |
| 2 | Ekleme kaydı tutma | YB-001: kimin eklediği hiçbir yerde kaydedilmiyor | Kalite | Could |
```

Sonra çoklu seçimli tek bir soru sor:
```
Sekme: Adaylar
Hangi adaylar req olarak tanımlansın?
Neden: Seçtiklerin /req:def ile tek tek tanımlanacak.
```
Seçmediği adaylar varsa ikinci bir soru sor (çoklu seçim, öneri yok):
```
Sekme: Reddet
Seçmediklerinden hangileri bir daha önerilmesin?
Neden: İşaretlediklerin kalıcı olarak listeden çıkar; diğerleri sonraki taramalarda yine görünebilir.
```
4'ten fazla seçmediği aday varsa bu soruyu da aynı şekilde ikiye böl.
Seçenekler adayların kısa adları olsun. AskUserQuestion bir soruda en fazla 4 seçenek gösterir; 4'ten fazla aday varsa öncelik sırasıyla ikiye böl ("Adaylar 1-4", "Adaylar 5-7").

### 5. Kaydet
`requirements/adaylar.md` dosyasına bu çalıştırmayı ekle (dosya yoksa oluştur):

```markdown
## 2026-12-08
| Aday | Gerekçe | Karar |
|------|---------|-------|
| Haritadan uçak silme | YB-001 Kapsam dışı | seçildi |
| Ekleme kaydı tutma | YB-001 kayıt yok | reddedildi |
| Haritadaki uçakları listeleme | Listeleme req'i yok | seçilmedi |
```

### 6. Yönlendir
Seçilen adayların her biri için `/req:def`'e verilecek talep cümlesini hazırla. Talep cümlesi kanıtı da içersin, böylece `/req:def` daha az soru sorar:

```
Seçilen adaylar (her birini ayrı çalıştır):
1. /req:def Operatör haritadaki bir uçağı silebilmeli. (YB-001'de kapsam dışı bırakılmıştı; uçak çağrı koduyla tanımlanıyor.)
2. /req:def …
```

Kullanıcı isterse ilk adayın `/req:def` görüşmesini hemen başlat: `${CLAUDE_PLUGIN_ROOT}/skills/def/SKILL.md` dosyasını oku ve o talep cümlesiyle uygula. Bir seferde yalnızca bir aday tanımlanır.

## Yapma
- Req dosyası yazma ya da var olan req'leri değiştirme.
- Kanıtı olmayan, "iyi olur" türünden aday önerme.
- "reddedildi" işaretli bir adayı tekrar önerme.
- 7'den fazla aday gösterme.
