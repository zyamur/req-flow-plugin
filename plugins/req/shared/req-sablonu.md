# Req şablonu

Dosya adı: `<REQ_ID>_<kisa-ad>.md`, örn. `YB-001_ucak-ekleme.md`. Kısa ad küçük harfle ve tirelerle yazılır, Türkçe karakter kullanılmaz.
Başlıkların adı ve sırası SABİTTİR; `scripts/lint.py` bunları birebir arar.
Tablo hücrelerinde `|` karakteri kullanma. Köşeli parantezli yerleri doldur, köşeli parantezleri sil.

## Alan değerleri

| Alan | İzinli değerler |
|------|-----------------|
| `durum` | taslak, review, guncellendi, kabul, red |
| `surum` | `1.0`, `1.1`, `1.2` … (her update'te ikinci hane artar) |
| `son_skor` | `-` (hiç review edilmediyse) veya 0-100 |
| `bagimliliklar` | `[]` veya `[YB-000, YB-004]` |
| Priority | Must, Should, Could, Won't (MoSCoW) |

## FR yazım kalıbı

Her FR tek bir yetenek anlatır: `[<Tetikleyici>-dığında,] <aktör/sistem> <nesne>yi <eylem>-ebilmeli/-meli.`
Örnekler: "Operatör çağrı kodu ve koordinat girerek haritaya uçak ekleyebilmeli." / "Bir uçak eklendiğinde sistem uçağı girilen konumda göstermeli."
"Ne zaman … -rsa" kalıbını kullanma; bu İngilizce "When" kalıbının çevirisidir.
Hata durumları EARS kalıbıyla düşünülür: "Eğer <durum> olursa sistem <davranış>."

## ID kuralları

- FR-01, FR-02 … fonksiyonel gereksinimler
- NFR-01 … fonksiyonel olmayan gereksinimler
- AC-01 … kabul kriterleri (acceptance criteria)
- ERR-01 … hata durumları
- Numaralar 01'den başlar ve sırayla artar. Silinen bir maddenin numarası tekrar kullanılmaz.
- Her AC ve ERR satırının `FR` sütunu var olan bir FR ID'si olmalı.
- Her FR'nin en az bir AC'si olmalı. Olmaması review'de Bloklayan bulgudur, lint uyarı verir.

```markdown
---
id: [YB-001]
baslik: [Haritaya uçak ekleme]
durum: taslak
surum: 1.0
son_skor: -
talep_sahibi: [ad soyad veya ekip]
tarih: [YYYY-MM-DD]
bagimliliklar: []
---

## Amaç
[Bu req hangi ihtiyacı neden karşılıyor? 2-3 cümle]

## Kapsam
### Kapsam içi
- [...]

### Kapsam dışı
- [Bu req'te özellikle YAPILMAYACAKLAR; yoksa: Belirtilmedi.]

## Aktörler
- [Kim kullanıyor, kim etkileniyor, kim neyi yapabilir]

## Varsayımlar ve kısıtlar
- Varsayım: [req'in doğru olması için var kabul edilen şey]
- Kısıt: [uyulması gereken teknik veya kurumsal sınır]
[Yoksa yalnızca: Varsayım veya kısıt yok.]

## Fonksiyonel gereksinimler
| ID    | Gereksinim | Priority |
|-------|------------|----------|
| FR-01 | [Sistem/kullanıcı ... yapabilmeli] | [Must/Should/Could/Won't] |

## Fonksiyonel olmayan gereksinimler
[Yoksa yalnızca: Fonksiyonel olmayan gereksinim yok.]

| ID     | Gereksinim | Ölçüt |
|--------|------------|-------|
| NFR-01 | [..] | [ölçülebilir değer, örn. ≤ 1 sn] |

## Kabul kriterleri
| ID    | FR    | Given | When | Then |
|-------|-------|-------|------|------|
| AC-01 | FR-01 | [başlangıç durumu] | [kullanıcı/sistem eylemi] | [gözlemlenebilir sonuç] |

## Hata durumları
[Yoksa yalnızca: Hata durumu yok.]

| ID     | FR    | Durum | Beklenen davranış |
|--------|-------|-------|-------------------|
| ERR-01 | FR-01 | [..]  | [..] |

## Açık sorular
- [Cevabı henüz bilinmeyen sorular; yoksa yalnızca: Açık soru yok.]

## Kaynak
[Talep nereden geldi: toplantı, e-posta, ticket no]

## Değişiklik geçmişi
| Sürüm | Tarih | Değişiklik | İlgili bulgu |
|-------|-------|------------|--------------|
| 1.0   | [YYYY-MM-DD] | İlk taslak | - |
```

Değişiklik geçmişinin son satırındaki sürüm, başlıktaki `surum` ile aynı olmalı.
