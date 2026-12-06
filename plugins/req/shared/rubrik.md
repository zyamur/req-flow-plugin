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
| Terim tutarlılığı | 25 | `sozluk.md` ile aynı terimleri aynı anlamda kullanıyor mu? |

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

## Önem dereceleri

| Önem | Ne zaman |
|------|----------|
| Bloklayan | Req bu haliyle geliştirmeye verilemez |
| Önemli    | Geliştirme yapılabilir ama yanlış anlaşılma veya eksik iş riski yüksek |
| Öneri     | Kaliteyi artırır, yapılmasa da olur |

Her zaman **Bloklayan** sayılan durumlar:
- Fonksiyonel bir maddenin hiç kabul kriteri olmaması
- Req'in kendi içinde çelişmesi
- Kabul görmüş bir req ile doğrudan çakışması (çapraz mod)
- Aynı ihtiyacın birebir kabul görmüş başka bir req'te olması (çapraz mod)

## Karar kuralı

```
GECTI  ⇔  skor ≥ eşik  VE  hiç "Bloklayan" bulgu yok
KALDI  ⇔  diğer her durum
```

Eşik `requirements/req.config.json` içindeki `esik` alanından okunur (varsayılan 80).
