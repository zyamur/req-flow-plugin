---
fin_id: FIN-01
mod: capraz
tarih: 2026-12-14
adaylar: [YB-001, YB-002]
---

## Özet
Partide 2 req var. YB-001 geçti; YB-002 kabul görmüş YB-000 ile ikon tanımında çakışıyor.

## Karşılaştırılan req'ler
YB-000

## YB-001
### Skor tablosu
| Kriter            | Puan |
|-------------------|------|
| Çakışma yok       | 25   |
| Tekrar yok        | 25   |
| Bağımlılık        | 20   |
| Terim tutarlılığı | 25   |
| **Toplam**        | 95   |

### Bulgular
| ID    | Önem  | Kriter     | İlgili req | Konum | Sorun | Öneri |
|-------|-------|------------|------------|-------|-------|-------|
| F1-01 | Öneri | Bağımlılık | YB-000     | Başlık | Harita katmanı req'ine bağımlı ama belirtilmemiş | bagimliliklar alanına YB-000 eklenmeli |

### Karar
GECTI: Skor 95, eşik 80. Bloklayan bulgu 0.

## YB-002
### Skor tablosu
| Kriter            | Puan |
|-------------------|------|
| Çakışma yok       | 0    |
| Tekrar yok        | 25   |
| Bağımlılık        | 25   |
| Terim tutarlılığı | 20   |
| **Toplam**        | 70   |

### Bulgular
| ID    | Önem      | Kriter            | İlgili req | Konum | Sorun | Öneri |
|-------|-----------|-------------------|------------|-------|-------|-------|
| F1-02 | Bloklayan | Çakışma yok       | YB-000     | FR-03 | YB-000 uçak ikonunu sabit mavi tanımlıyor, YB-002 duruma göre renk istiyor | Hangisinin geçerli olacağına karar verilip biri güncellenmeli |
| F1-03 | Öneri     | Terim tutarlılığı | sozluk     | FR-01 | "Hava aracı" kullanılmış, sözlükte "uçak" | "uçak" olarak değiştirilmeli |

### Karar
KALDI: Skor 70, eşik 80. Bloklayan bulgu 1.

## Parti kararı
| Req    | Skor | Karar |
|--------|------|-------|
| YB-001 | 95   | GECTI |
| YB-002 | 70   | KALDI |
