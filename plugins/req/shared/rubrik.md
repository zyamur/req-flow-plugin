# Rubrik

Kriterler ISO/IEC/IEEE 29148'in tek bir gereksinim için tanımladığı özelliklere dayanır
(gerekli, tekil, belirsiz olmayan, doğrulanabilir, eksiksiz, uygulanabilir, izlenebilir).
Ayrıntı ve kaynaklar: `soru-rehberi.md` → Dayanak.

Bu dosya puanlama kurallarının TEK kaynağıdır. `/req:review` ve `scripts/lint.py`
buradaki değerlerle çalışır. Bir değeri değiştirirsen `lint.py` içindeki sabitleri de güncelle.

## Tekil mod (toplam 100)

| Kriter             | En fazla | Sorduğu soru |
|--------------------|----------|--------------|
| Netlik             | 20 | "Hızlı", "kolay", "uygun", "kullanıcı dostu" gibi ölçülemeyen ifade var mı? Her FR tek bir yetenek mi anlatıyor? |
| Test edilebilirlik | 20 | Her fonksiyonel maddenin doğrulanabilir bir kabul kriteri var mı? |
| Eksiksizlik        | 20 | Hata durumları, kenar senaryolar, yetkiler, veri sınırları, varsayımlar ve kısıtlar ele alınmış mı? |
| Uygulanabilirlik   | 20 | Teknik ve kapsam olarak gerçekçi mi, tek bir req'e sığıyor mu? |
| İzlenebilirlik     | 20 | Talep sahibi, kaynak ve gerekçe yazılı mı? |

### Puan basamakları (en fazla 20)

| Puan | Anlamı |
|------|--------|
| 20 | Bu kriterde hiç bulgu yok |
| 15 | Yalnızca "Öneri" seviyesinde bulgu var |
| 10 | En az bir "Önemli" bulgu var |
| 5  | Birden fazla "Önemli" bulgu veya ciddi eksik var |
| 0  | Kriter hiç karşılanmamış ya da "Bloklayan" bulgu var |

## Çapraz mod (toplam 100)

| Kriter            | En fazla | Sorduğu soru |
|-------------------|----------|--------------|
| Çakışma yok       | 25 | Kabul görmüş ya da aynı partideki bir req ile çelişiyor mu? |
| Tekrar yok        | 25 | Aynı ihtiyaç başka bir req'te zaten karşılanmış mı? |
| Bağımlılık        | 25 | Dayandığı req'ler `bagimliliklar` alanında belirtilmiş mi? |
| Terim tutarlılığı | 25 | Aynı kavrama req'ler arasında farklı ad verilmiş mi (örn. "uçak" / "hava aracı")? `sozluk.md` varsa onunla da karşılaştır. |

### Puan basamakları (en fazla 25)

| Puan | Anlamı |
|------|--------|
| 25 | Bu kriterde hiç bulgu yok |
| 20 | Yalnızca "Öneri" seviyesinde bulgu var |
| 15 | Tek bir "Önemli" bulgu var |
| 10 | Birden fazla "Önemli" bulgu var |
| 5  | Ciddi eksik var |
| 0  | Kriter hiç karşılanmamış ya da "Bloklayan" bulgu var |

Her iki modda puanlar 5'in katıdır.

**Künye notu:** `talep_sahibi` ya da Kaynak `Belirtilmedi` ise bu en fazla **Öneri** seviyesinde bir İzlenebilirlik bulgusudur. Amaç bölümünde sorun ve gerekçe yoksa bu **Önemli**dir.

## Bulgu sınıflandırma kuralları

Aynı req'i iki kez review edince aynı skor çıkması için her bulgunun **kriteri** ve **önemi** aşağıdaki kurallarla belirlenir. Sezgiyle karar verme; kuralı uygula.

### Kriter: bulgu hangi kritere gider?
İlk uyan satırı seç.

| Sorunun türü | Kriter |
|--------------|--------|
| Req'te **hiç yazılmamış** bir davranış, durum, hata, veri sınırı, kapasite, süre, yetki kuralı, varsayım ya da kapsam dışı | Eksiksizlik |
| **Yazılmış** bir ifade ölçülemiyor, birden fazla anlama geliyor, tek FR'de birden fazla yetenek var ya da şablonun yasakladığı bir kalıp kullanılmış | Netlik |
| **Var olan** bir AC'nin Then kısmı gözlemlenemiyor, AC bağlı olduğu FR'nin söylediğini doğrulamıyor ya da bir FR'nin hiç AC'si yok | Test edilebilirlik |
| Req teknik olarak yapılamaz, kendi içinde çelişiyor, **kabul görmüş bir req'in kuralıyla çelişiyor** ya da tek bir req için fazla büyük | Uygulanabilirlik |
| Amaçta sorun veya gerekçe yok, talep sahibi ya da kaynak yok, req'in dayandığı bir req `bagimliliklar` alanında yok | İzlenebilirlik |

Notlar:
- Req'in **Kapsam dışı** bölümünde açıkça sayılan bir konu bulgu değildir.
- **Varsayımlar ve kısıtlar** bölümünde açıkça yazılmış bir varsayım (örn. "Varsayım: Bir vardiyada en fazla 3 izleyiciye yetki verilir; talep sahibi henüz onaylamadı.") bulgu değildir. Varsayım bir karardır ve req'te görünür durur.
- Açık sorular bölümünde "cevap bekleniyor" olarak işaretlenmiş bir konu bulgu olmaya **devam eder** (cevap gelene kadar req bekler).
- Eksik bir NFR (kapasite, süre) **Eksiksizlik**'tir; Uygulanabilirlik değildir.
- "Yetki yalnızca arayüzde (buton gizlenerek) sağlanıyor, isteğin reddedileceği yazmıyor": tanımsız bir davranış olduğu için **Eksiksizlik**.

### Önem: bulgu ne kadar ciddi?
İlk uyan satırı seç.

| Durum | Önem |
|-------|------|
| Rubrikteki "her zaman Bloklayan" listesinde | Bloklayan |
| Geliştirici bir **davranışı kendisi kararlaştırmak zorunda** kalıyor (ne olacağı yazmıyor) | Önemli |
| Amaçta çözülecek sorun yok | Önemli |
| Davranış tanımlı, ama ifade, biçim ya da ayrıntı iyileştirilebilir | Öneri |
| Künye eksik (talep sahibi, kaynak) | Öneri |
| `bagimliliklar` alanında eksik req | Öneri |

### Çapraz mod: önem
| Durum | Kriter | Önem |
|-------|--------|------|
| Kabul görmüş bir req'in kuralıyla doğrudan çelişki | Çakışma yok | Bloklayan |
| Aynı partideki başka bir adayla çelişki | Çakışma yok | Önemli |
| Aynı ihtiyaç kabul görmüş bir req'te birebir var | Tekrar yok | Bloklayan |
| Kısmi örtüşme (aynı işin bir parçası iki req'te) | Tekrar yok | Önemli |
| Dayandığı req `bagimliliklar` alanında yok | Bağımlılık | Öneri |
| Aynı kavrama farklı ad ("uçak" / "hava aracı"), anlam aynı | Terim tutarlılığı | Öneri |
| Aynı ad farklı anlamda kullanılmış | Terim tutarlılığı | Önemli |

### Lint uyarıları
`lint.py` req dosyasında `~ uyarı` satırları üretir. **Her uyarı bir bulgudur**; aşağıdaki tabloyla sınıflanır.
Bir uyarının yanlış alarm olduğunu düşünüyorsan bulgu yazma, ama Özet bölümünde uyarıyı ve nedenini bir cümleyle belirt.

| Uyarı | Kriter | Önem |
|-------|--------|------|
| kabul kriteri olmayan FR | Test edilebilirlik | Bloklayan |
| S1 belirsiz kelime, S2 kaçış ifadesi, S3 ucu açık ifade, S4 mutlak ifade | Netlik | FR/NFR/ERR'de davranışı belirsiz bırakıyorsa Önemli; Amaç ya da AC metnindeyse Öneri |
| S5 birden fazla yetenek | Netlik | Öneri |
| S6 çeviri kalıbı | Netlik | Öneri |
| S7 ölçütsüz NFR | Netlik | Önemli |

### Bir konu, bir bulgu
- Aynı sorunu iki bulguya bölme; iki ayrı sorunu tek bulguda birleştirme.
- **Aynı madde farklı kriterlerden sorun taşıyorsa her biri ayrı bulgudur.** Örnek: FR-03 hem iki yetenek anlatıyorsa (Netlik) hem de yetki kuralı eksikse (Eksiksizlik), bunlar iki ayrı bulgudur. Her maddeyi beş kritere karşı ayrı ayrı kontrol et.
- `talep_sahibi` ve Kaynak eksikliği **tek** bulgudur.
- Açık sorulardaki "sorulmadı" ya da "bilinmiyor" ifadelerinde **her ayrı konu** (örn. kapasite, süre, biçim) yukarıdaki kurallarla sınıflanan ayrı bir bulgudur; iki konu aynı satırda yazılmış olsa bile. Aynı konu başka bir bulguda zaten ele alındıysa tekrar yazma.

## Önem dereceleri

| Önem | Ne zaman |
|------|----------|
| Bloklayan | Req bu haliyle geliştirmeye verilemez |
| Önemli    | Geliştirme yapılabilir ama yanlış anlaşılma veya eksik iş riski yüksek |
| Öneri     | Kaliteyi artırır, yapılmasa da olur |

Her zaman **Bloklayan** sayılan durumlar:
- Fonksiyonel bir maddenin hiç kabul kriteri olmaması
- Req'in kendi içinde çelişmesi
- Kabul görmüş bir req'in kuralıyla çelişmesi (tekil modda da; `final/` içindeki req'lere bakılarak)
- Kabul görmüş bir req ile doğrudan çakışması (çapraz mod)
- Aynı ihtiyacın birebir kabul görmüş başka bir req'te olması (çapraz mod)

## Karar kuralı

```
GECTI  ⇔  skor ≥ eşik  VE  hiç "Bloklayan" bulgu yok  VE  "Önemli" bulgu sayısı ≤ izin verilen
KALDI  ⇔  diğer her durum
```

- Eşik `requirements/req.config.json` içindeki `esik` alanından okunur (varsayılan 80).
- İzin verilen Önemli bulgu sayısı `max_onemli` alanından okunur (varsayılan **0**).
- Neden Önemli sınırı var: Önemli bulgu, "geliştirici bir davranışı kendisi kararlaştırmak zorunda" demektir. Puan tek başına bunu yakalamaz; aynı kriterde 6 Önemli bulgu yalnızca 15 puan düşürür.
- Cevabı bilinmeyen bir konu req'i bekletir. Beklemeden çıkmanın üç yolu vardır: konu **cevaplanır**, **kapsam dışına alınır** ya da **varsayım olarak yazılır**. Bulguya katılınmıyorsa **gerekçeyle reddedilir**. Bunların hepsi `/req:update` ile yapılır.
