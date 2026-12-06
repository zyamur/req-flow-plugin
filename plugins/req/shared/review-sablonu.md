# Review şablonları

İki format var. Başlıkların adı ve sırası SABİTTİR; `scripts/lint.py` bunları birebir arar.
Tablo hücrelerinde `|` karakteri kullanma. Köşeli parantezli yerleri doldur, köşeli parantezleri sil.

---

## A) Tekil review — dosya adı: `<REQ_ID>_R<tur>.md`  (örn. `YB-001_R2.md`)

```markdown
---
req_id: [YB-001]
mod: tekil
tur: [1]
tarih: [YYYY-MM-DD]
skor: [0-100, skor tablosundaki Toplam ile aynı]
karar: [GECTI veya KALDI]
---

## Özet
[2-3 cümle: req genel olarak ne durumda, en büyük sorun ne]

## Önceki bulguların takibi
[Tur 1 ise yalnızca şu cümle: İlk tur, takip edilecek bulgu yok.]
[Önceki turda hiç bulgu yoksa ve FIN bulgusu da yoksa yalnızca şu cümle: Önceki turda bulgu yoktu.]
[Tur 2 ve sonrası ise önceki turun TÜM bulgularını ve bu req'e ait FIN bulgularını (F1-02 gibi) içeren tablo:]

| ID    | Durum     | Not |
|-------|-----------|-----|
| R1-01 | Çözüldü   | [kısa açıklama] |
| R1-02 | Çözülmedi | [neden; yeni bulgu ID'si, örn. R2-01] |

[Durum değerleri: Çözüldü, Kısmen, Çözülmedi, Gerekçeyle reddedildi]

## Skor tablosu
| Kriter             | Puan |
|--------------------|------|
| Netlik             | [0/5/10/15/20] |
| Test edilebilirlik | [..] |
| Eksiksizlik        | [..] |
| Uygulanabilirlik   | [..] |
| İzlenebilirlik     | [..] |
| **Toplam**         | [toplam] |

## Bulgular
[Bulgu yoksa yalnızca şu cümle: Bulgu yok.]

| ID    | Önem   | Kriter | Konum | Sorun | Öneri |
|-------|--------|--------|-------|-------|-------|
| R[tur]-01 | [Bloklayan/Önemli/Öneri] | [rubrikteki kriter adı] | [bölüm veya madde no, örn. FR-02] | [somut sorun, alıntıyla] | [somut düzeltme önerisi] |

## Karar
[GECTI veya KALDI]: Skor [x], eşik [80]. Bloklayan bulgu [sayı], Önemli bulgu [sayı] (izin verilen [0]).
Sonraki adım: [review SKILL.md 11. adımdaki tabloya göre: /req:finalize, /req:update <REQ_ID>, "Talep sahibinden cevap bekleniyor: …" ya da "Döngü: …"]
```

---

## B) Çapraz review — dosya adı: `FIN-<nn>.md`  (örn. `FIN-01.md`)

Not: Başlıktaki `adaylar: [YB-003, YB-005]` listesinin köşeli parantezleri **kalır**; yalnızca içindeki ID'leri doldur.
Bulgu ID'leri `F<n>-<sıra>` biçimindedir (`FIN-01` için `F1-01`, `F1-02`…) ve dosyanın tamamında benzersizdir.

```markdown
---
fin_id: [FIN-01]
mod: capraz
tarih: [YYYY-MM-DD]
adaylar: [YB-003, YB-005]
---

## Özet
[Partide kaç req var, kaçı geçti, öne çıkan çakışmalar]

## Karşılaştırılan req'ler
[final/ klasöründen karşılaştırmaya giren req ID'leri, virgülle; yoksa: Kabul görmüş req yok.]

## YB-003
### Skor tablosu
| Kriter            | Puan |
|-------------------|------|
| Çakışma yok       | [0-25, 5'in katı] |
| Tekrar yok        | [..] |
| Bağımlılık        | [..] |
| Terim tutarlılığı | [..] |
| **Toplam**        | [toplam] |

### Bulgular
[Bulgu yoksa yalnızca şu cümle: Bulgu yok.]

| ID    | Önem | Kriter | İlgili req | Konum | Sorun | Öneri |
|-------|------|--------|------------|-------|-------|-------|
| F1-01 | [..] | [..]   | [YB-001]   | [..]  | [..]  | [..]  |

### Karar
[GECTI veya KALDI]: Skor [x], eşik [80]. Bloklayan bulgu [sayı], Önemli bulgu [sayı] (izin verilen [0]).

## YB-005
[aynı yapı: Skor tablosu, Bulgular, Karar]

## Parti kararı
| Req    | Skor | Karar |
|--------|------|-------|
| YB-003 | [x]  | [GECTI/KALDI] |
| YB-005 | [x]  | [GECTI/KALDI] |
```

Aday bölümlerinin sırası, başlıktaki `adaylar` listesinin sırasıyla aynı olmalıdır.
