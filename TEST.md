# Test planı

Amaç: Plugin'in kurulduğunu, `/req:review` komutunun bir req'i doğru puanladığını
ve lint'in çalıştığını baştan sona görmek. Komutlar Windows PowerShell içindir.

## 0. Hazırlık (bir kez)

1. Plugin'i kur:
   ```powershell
   claude plugin marketplace add zyamur/req-flow-plugin
   claude plugin install req@req-flow
   ```
   Daha önce `--plugin-dir` ile açtığın bir oturum varsa onu kapat.

2. Test için boş bir proje klasörü oluştur:
   ```powershell
   mkdir $HOME\Desktop\req-test
   cd $HOME\Desktop\req-test
   mkdir requirements\drafts, requirements\reviews, requirements\final
   ```

3. Config dosyasını oluştur:
   ```powershell
   '{"bas_harf": "YB", "esik": 80}' | Out-File -Encoding utf8 requirements\req.config.json
   ```

4. Örnek req'i kopyala. Kurulumun nereye yapıldığını bilmek zorunda değilsin;
   dosyayı GitHub'dan indirmek en kolayı:
   ```powershell
   curl.exe -L -o requirements\drafts\YB-001_ucak-ekleme.md https://raw.githubusercontent.com/zyamur/req-flow-plugin/main/plugins/req/ornekler/test/YB-001_ucak-ekleme.md
   ```

## 1. Plugin yüklendi mi?

```powershell
claude
```
- Giriş yapılmadıysa `/login`.
- `/req` yaz → listede `/req:review` görünmeli.

**Geçti sayılır:** komut listede var.

## 2. Gerçek akış: /req:def → /req:review

Bu, plugin'in asıl kullanım sırasıdır. 0. adımdaki örnek req'i kopyalamadıysan bu adımla başla.

```
/req:def Haritaya uçak eklenmesini istiyorum
```

**Beklenen davranış:**
- Claude talebi kendi cümleleriyle özetler ve "Bunu mu demek istedin?" diye sorar.
- Turlar halinde, her turda en fazla 4 soru sorar. Her sorunun yanında bir öneri verir.
- "Hızlı", "kolay" gibi kelimeler kullanırsan ölçülebilir karşılığını sorar.
- Dosyayı yazmadan önce FR ve AC listesini gösterip onay ister.
- `requirements/drafts/YB-00X_<kisa-ad>.md` dosyasını yazar, lint'ten geçirir.

Sonra:
```
/req:review YB-00X
```
**Beklenen:** Def iyi soru sorduysa skor, elle yazılmış örnek req'in skorundan (35) belirgin şekilde yüksek olmalı.

## 3. Örnek req ile review (isteğe bağlı)

### İlk review (tur 1)

```
/req:review YB-001
```

**Beklenen sonuç:**
- `requirements/reviews/YB-001_R1.md` dosyası oluşur.
- Karar **KALDI** çıkar. Örnek req'e şu sorunlar bilerek konuldu, review'in bunları yakalaması gerekir:

| Sorun | Beklenen bulgu |
|-------|----------------|
| FR-03'ün hiç kabul kriteri yok | **Bloklayan**, Test edilebilirlik |
| NFR-01 "hızlı" diyor, ölçütü de "Hızlı" | Önemli, Netlik |
| FR-03 "kullanıcı dostu ikon" ölçülemiyor | Önemli, Netlik |
| Geçersiz koordinat girilirse ne olacağı yok ("Hata durumu yok.") | Önemli, Eksiksizlik |
| Kapsam dışı "Belirtilmedi." | Öneri veya Önemli, Eksiksizlik |
| Kaynak yalnızca "Toplantı." | Öneri, İzlenebilirlik |

- Req dosyasının başlığında `durum: review` ve `son_skor: <skor>` olur. **Başka hiçbir satır değişmemiş olmalı.**
- Claude oturumda lint'i çalıştırmış ve `[TEMİZ]` görmüş olmalı.

**Kendin de kontrol et:** Claude'a "req plugin'indeki lint.py'ı requirements klasöründe çalıştır" de.
Çıktıda bütün dosyalar `[TEMİZ]` olmalı. YB-001 için FR uyarısı görebilirsin, o normal.

## 4. Tutarlılık testi

Review dosyasını sil ve aynı komutu tekrar çalıştır:
```powershell
del requirements\reviews\YB-001_R1.md
```
```
/req:review YB-001
```
**Beklenen sonuç:** Skor ilk çalıştırmayla aynı ya da çok yakın (±5) olmalı. Bulgu listesi büyük ölçüde aynı olmalı.
Fark büyükse rubrikteki puan basamaklarını sıkılaştırmamız gerekir.

## 5. İkinci tur (elle update)

`/req:update` henüz yazılmadığı için req'i elle düzelt:
- FR-03 için bir AC ekle (AC-03).
- NFR-01 ölçütünü `≤ 1 sn` yap.
- "Hata durumları" tablosuna geçersiz koordinat satırı ekle (ERR-01).
- `surum: 1.1` yap, Değişiklik geçmişine `| 1.1 | <tarih> | R1 bulguları düzeltildi | R1-01 |` satırını ekle.
  (`R1-01` yerine kendi R1 dosyandaki ilgili bulgu ID'lerini yaz.)

Sonra:
```
/req:review YB-001
```
**Beklenen sonuç:**
- `YB-001_R2.md` oluşur.
- "Önceki bulguların takibi" tablosunda R1'deki **bütün** bulgular, durumlarıyla birlikte listelenir.
- Skor artar. Bloklayan bulgu kalmadıysa ve skor ≥ 80 ise karar **GECTI** olur.

## 6. Sonuçları bildir

Her adım için şunları not et:
- Geçti mi, kaldı mı?
- Beklenmeyen bir şey olduysa Claude'un cevabı ve oluşan dosya.
