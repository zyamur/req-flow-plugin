---
id: YB-001
baslik: Haritaya uçak ekleme
durum: taslak
surum: 1.0
son_skor: -
talep_sahibi: YB
tarih: 2026-12-06
bagimliliklar: []
---

## Amaç
Operatörün harita üzerinde uçakları görebilmesi için haritaya uçak eklenebilmesi gerekiyor.

## Kapsam
### Kapsam içi
- Haritaya tek tek uçak ekleme
- Eklenen uçağın konumunu güncelleme

### Kapsam dışı
- Belirtilmedi.

## Aktörler
- Operatör

## Varsayımlar ve kısıtlar
Varsayım veya kısıt yok.

## Fonksiyonel gereksinimler
| ID    | Gereksinim | Priority |
|-------|------------|----------|
| FR-01 | Operatör koordinat girerek haritaya uçak ekleyebilmeli | Must |
| FR-02 | Uçağın konumu güncellenebilmeli | Must |
| FR-03 | Uçaklar kullanıcı dostu bir ikonla gösterilmeli | Should |

## Fonksiyonel olmayan gereksinimler
| ID     | Gereksinim | Ölçüt |
|--------|------------|-------|
| NFR-01 | Uçaklar haritada hızlı görünmeli | Hızlı |

## Kabul kriterleri
| ID    | FR    | Given | When | Then |
|-------|-------|-------|------|------|
| AC-01 | FR-01 | Harita açık | Operatör geçerli bir koordinatla uçak ekler | Uçak o koordinatta görünür |
| AC-02 | FR-02 | Haritada bir uçak var | Konum güncellenir | Uçak yeni konuma taşınır |

## Hata durumları
Hata durumu yok.

## Açık sorular
- Aynı anda en fazla kaç uçak gösterilecek?

## Kaynak
Toplantı.

## Değişiklik geçmişi
| Sürüm | Tarih      | Değişiklik | İlgili bulgu |
|-------|------------|------------|--------------|
| 1.0   | 2026-12-06 | İlk taslak | -            |
