# Soru rehberi

`/req:def` görüşmeyi bu rehbere göre yürütür. Amaç, kullanıcıdan bir "istek listesi" almak değil;
kullanıcının **işini, sorununu ve somut durumlarını** anlayıp gereksinimi bunlardan çıkarmaktır.

## Dayanak

| Kaynak | Bu rehbere ne kattı |
|--------|---------------------|
| Wiegers, kullanım odaklı görüşme | "Ne istiyorsunuz?" yerine "Bu çözümle ne yapmanız gerekiyor?" Çözümü değil işi sor. |
| İş analizi pratiği ("Bugün nasıl yapılıyor?") | Tur 1: mevcut süreç, geçici çözümler, sorun noktaları |
| Job story (When / I want to / So I can) | Tur 2: tetikleyen durum, motivasyon, beklenen sonuç |
| Example Mapping (Matt Wynne) | Tur 3: kuralları somut örneklerden çıkar; cevaplanamayanlar açık soru olur |
| Volere, fit criterion | Tur 4: her gereksinim için ölçülebilir başarı ölçütü |
| Gause & Weinberg, bağlamdan bağımsız sorular | Tur 6: "Sormam gereken başka bir şey var mı?" |
| ISO/IEC/IEEE 29148, EARS, requirements smells | Rubrik, FR yazım kalıbı, hata durumları, belirsiz kelime listesi |

## Görüşmenin ilkeleri

1. **Çözümü değil işi sor.** "Hangi özellikleri istiyorsun?" diye sorma. "Operatör bu işi bugün nasıl yapıyor?" diye sor. Özellikler cevaplardan çıkar.
2. **Soyut kural sorma, somut örnek kur.** "Tekrar eden kayıtta ne olmalı?" değil: "TK1923 zaten haritadayken biri aynı kodla tekrar eklerse ne olmalı?"
3. **Künye bilgisini görüşmede sorma.** Talep sahibi ve kaynak, en sondaki taslak onayında doldurulur (bkz. Taslak onayı).
4. **Cevabı belli olanı sorma.** Kullanıcının ilk mesajında ya da önceki cevaplarında olan bilgiyi tekrar sorma.
5. **Bilinmeyeni uydurma.** "Bilmiyorum" cevabı bir sonuçtur: Açık sorular bölümüne yazılır.

## İki mod

| | Hızlı (`/req:def`, varsayılan) | Detaylı (`/req:def-detayli`) |
|---|---|---|
| Ne zaman | Çoğu req | Kritik, karmaşık ya da çok paydaşlı req'ler |
| Turlar | Tur 0 + **H1 + H2** (aşağıda) | Tur 0 + Tur 1-6 |
| Soru sınırı | **En fazla 8 soru** (Tur 0 ve taslak onayı hariç) | Turda en fazla 4, toplam sınır yok |
| Sorulmayan konular | Açık sorular bölümüne "sorulmadı" notuyla yazılır | — |

### Hızlı mod turları
Önce kullanıcının ilk mesajını ve önceki cevaplarını tara; cevabı belli olan soruyu **sorma** ve sayıya katma.

**Soru sayımı:** Kullanıcının cevapladığı her soru 1 sayılır. Toplu kabulle geçilen bir tur, içinde kaç öneri olursa olsun **1** sayılır; kullanıcı "tek tek" derse içindeki her soru ayrı sayılır.
**Bütçeyi kullan:** 8 sorunun hepsini kullanmak zorunda değilsin, ama H1 ve H2'den sonra bütçe kaldıysa H3'e geç. Konu kapanmadan "sorulmadı" yazmak son çaredir.

**H1: İş ve ana senaryo** (4 soru)
1. Sorun: Bugün bu iş nasıl yapılıyor, en çok ne sorun çıkıyor ve bunun sonucu ne oluyor? (Tur 1'in üç sorusu tek soruda)
2. Ana senaryo: <Aktör> hangi durumda, hangi bilgilerle <işlemi> yapar? (Tur 2: Tetikleyici + Adımlar)
3. Kim: <İşlemi> kimler yapabilir, sonucu kimler görür? (Tur 2; iş politikası: öneri yok)
4. Başarı ölçütü: Konuya göre süre **ya da** kapasite; diğeri H3'e kalır (Tur 4)

**H2: Örnekler ve sınır** (genellikle tek toplu kabul)
1. Normal akış: önerdiğin kabul kriteri doğru mu? Öneriye **işlemden sonra olanları** da yaz (bildirim, kayıt, ekranda görünen); seçeneklere "Başka bir sonuç da olmalı" ekle.
2. Girdi biçimi (yalnızca kullanıcı bir bilgi giriyorsa): girilen her bilginin formatı (örn. çağrı kodu "3 harf + 1-4 rakam", koordinat "ondalık derece"). Teknik konu: öneri ver.
3. En riskli 2 istisna örneği (Tur 3; genellikle geçersiz girdi ve tekrar eden kayıt)
4. Kapsam dışı (çoklu seçim, iş kararı: öneri yok, toplu kabulün dışında sor) (Tur 5)

**H3: Kalan bütçe** (8'e kadar; öncelik sırasıyla, konuya uymayanı atla)
1. H1'de sorulmayan ikinci başarı ölçütü (süre ya da kapasite) ve sınır aşılınca ne olacağı
2. Yetkisiz istek: yetkisi olmayan biri işlemi denerse sistem ne yapmalı (istek reddi; yalnızca düğmenin gizlenmesi yetmez)
3. Eksik ya da boş girdi
4. Bağımlı bir sistemin yanıt vermemesi
5. İşlemin zaten yapılmış olması (örn. zaten iptal edilmiş sipariş)
Bunlar genellikle somut örnek sorularıdır; hepsinin önerisi varsa tek toplu kabulle sor.

**Toplu kabul:** Bir turdaki bütün soruların `(Recommended)` seçeneği varsa, önce soruları ve önerilen cevapları kısa bir tablo halinde göster, sonra tek bir soru sor:
```
Sekme: Öneriler
Önerilerin hepsi uygun mu?
Neden: Uygunsa bu turu tek seferde geçeriz; değilse soruları tek tek sorarım.

1. Hepsini kabul et (Recommended)
2. Tek tek cevaplamak istiyorum
```

**Sorulmayan konular:** Bütçe bittiği için sorulamayan önemli konuları Açık sorular bölümüne "sorulmadı" notuyla yaz. Örnek: "Kapasite: aynı anda en fazla kaç uçak gösterileceği sorulmadı." Bunlar review'de Önemli bulgu olur ve req'i `/req:update` turuna gönderir.

**Büyüklük uyarısı:** Hızlı modun sonunda 4'ten fazla FR varsa, ya da kullanıcının "bilmiyorum" dediği 4'ten fazla konu varsa ("sorulmadı" notları sayılmaz) taslağı göstermeden önce sor:
```
Sekme: Bölme
Bu talep tek bir req için büyük görünüyor. Bölelim mi?
Neden: Küçük parçalar daha hızlı netleşir ve ayrı ayrı teslim edilebilir.

1. Böl (Recommended)
   <önerilen parçalar, tek satır>
2. Tek req olarak devam et
```
Kapanış sorusu (Tur 6) hızlı modda ayrıca sorulmaz; taslak onayındaki "değiştirmek istediğin bir şey var mı" sorusu bu işi görür.

## Soru biçimi

```
<Tek cümlelik soru>
Neden: <Cevabın üründe neyi belirleyeceği, kullanıcının iş diliyle, tek cümle>

1. <Kısa seçenek> (Recommended)
   <Ne demek olduğu, tek satır>
2. <Kısa seçenek>
   <tek satır>
```

- **Soru tek cümledir.** Öneri, karar ya da kapsam notu soru cümlesine girmez.
- **Öneri yalnızca seçeneklerde görünür,** bir kez ve `(Recommended)` etiketiyle.
- **İş politikası kararlarında öneri verme.** Ücret, iade, ceza, müşteriden istenecek bilgi, kimin neye yetkili olacağı gibi konular işin sahibinin kararıdır: seçenekleri tarafsız sun, hiçbirini `(Recommended)` yapma. Bu sorulara her zaman şu iki seçeneği de ekle: **"Bilmiyorum, talep sahibine sorulsun"** ve **"Bu teslimin dışında kalsın"**.
- **Ölçüm değerleri** (kapasite, hacim, kaç adet): yalnızca alanda yaygın kabul görmüş bir değer varsa öneri ver; yoksa önerisiz sor ve "Bilmiyorum" seçeneği ekle. Değer uydurma.
- Teknik ya da yerleşik pratiği olan konularda (girdi formatı, yanıt süresi, hata mesajı davranışı) öneri ver.
- **Toplu kabul ve iş politikası:** Bir turda önerisiz (iş politikası) bir soru varsa onu ayrı sor; turun geri kalanını toplu kabulle sor.
- **Önerdiğin davranış eksiksiz olsun.** Tekrar deneme, bekleme ya da zaman aşımı öneriyorsan sınırını da yaz: kaç kez, ne kadar süre, sonra ne olur. Eksik bir öneri, bir sonraki review'de yeni bir bulgu doğurur.
- **Kullanıcının kabul ettiği bir formatın tanımından çıkan sınırlar** kabul edilmiş sayılır. Örnek: "ondalık derece" kabul edildiyse enlem -90..90 aralığı ayrıca sorulmaz.
- **Seçenek başlığı 2-5 kelimedir.** Açıklaması tek satırı geçmez.
- **Sekme etiketi** (AskUserQuestion `header`) en fazla 12 karakterlik bir isimdir: "Bugün", "Tetikleyici", "Tekrar kayıt".
- AskUserQuestion'da soru ile "Neden:" satırını `question` alanına iki satır olarak yaz. Bir turda en fazla 4 soru sor.
- Açık uçlu sorularda (Tur 1 ve 2) seçenekler, alandaki **tipik cevaplardan** oluşsun; kullanıcı kendi cevabını da yazabilir.

### "Neden" satırı nasıl yazılır
Kullanıcıya **cevabının üründe neyi değiştireceğini** söyle. Süreç dili kullanma.

- Kalıp: "Cevabına göre <ürünle ilgili somut bir şey> belli olacak." ya da "<Somut şey> buna göre yazılacak."
- "Neden" satırında şu kelimeler **geçmez**: gereksinim, req, gerekçe, izlenebilirlik, tartışılabilir, doğrulanabilir, FR, NFR, AC.

| Böyle yazma | Böyle yaz |
|-------------|-----------|
| Gerekçesi olmayan req'in gerekli olup olmadığı tartışılamaz. | Cevabına göre haritanın operatöre hangi bilgiyi göstermesi gerektiği belli olacak. |
| Sorular ve onay için muhatap belli olmalı. | (Bu soru görüşmede sorulmaz; künyede doldurulur.) |
| Sonraki bütün sorular bu özetteki kapsama göre sorulacak. | (Tur 0 bir soru değil; "Neden" satırı yok.) |
| "Geçerli değer" tanımlanmadan kabul kriteri test edilemez. | Operatör hatalı bir koordinat girdiğinde ekranın ne yapacağı buna göre belirlenecek. |
| Performans hedefi ve sınır aşımı davranışı buna göre yazılır. | Harita kaç uçağı aynı anda sorunsuz göstermeli, buna göre belirlenecek. |

### Doğal Türkçe
- **Hitap kullanma.** Soruyu konunun üzerine kur: "Operatör uçakları bugün nasıl takip ediyor?"
- **Etken çatı kullan, özneyi söyle.** "Konum güncellenir" değil, "Operatör konumu günceller".
- **Kısa cümle kur.** Bir cümlede bir fikir olsun.
- **Kalıp çeviri yapma.**

| Böyle yazma | Böyle yaz |
|-------------|-----------|
| Sınırı "yalnızca ekleme" olarak tutuyorum. | Bu req yalnızca eklemeyi kapsıyor. |
| Kimlik + konum | Çağrı kodu ve koordinat |
| Anlayışımı doğrulamak için onay isteyeceğim. | Doğru anladım mı? |
| Hangi aksiyon alınmalı? | Sistem ne yapmalı? |
| … yapabilmeli olmalı | … yapabilmeli |
| Ne zaman bir uçak eklenirse, sistem … | Bir uçak eklendiğinde sistem … |

- Terimler İngilizce kalır: FR, NFR, AC, Priority, Must/Should/Could/Won't, Given/When/Then. Cümleler Türkçedir.

## Turlar (detaylı mod; hızlı mod bunlardan seçer)

### Tur 0: Doğru anladım mı? (soru değil, özet)
```
Sekme: Özet
Doğru anladım mı?
<2-3 cümle: kim, neyi, ne için istiyor. Tahmin edilen kısımlar "(tahmin)" ile işaretli.>
Bu req yalnızca <X>'i kapsıyor. <Y> ve <Z> ayrı req olarak tanımlanabilir.
```
Seçenekler: "Doğru" / "Düzeltmek istiyorum". "Neden" satırı yok. Tur 0 soru sayısına katılmaz.

### Tur 1: Bugünkü durum → Amaç, Varsayımlar
Kullanıcının işini ve sorununu anla. Özellik sorma.

| Sekme | Soru | Neden |
|-------|------|-------|
| Bugün | <Aktör> bu işi bugün nasıl yapıyor? | Cevabına göre yeni özelliğin neyin yerini alacağı belli olacak. |
| Sorun | Bugünkü yöntemde en çok ne sorun çıkıyor? | Cevabına göre özelliğin önce hangi sorunu çözmesi gerektiği belli olacak. |
| Etki | Bu sorun çözülmezse ne olur? | Cevabına göre özelliğin ne kadar acil ve önemli olduğu belli olacak. |

Cevaplardan **Amaç** bölümünü yaz: sorun + etkisi + bu req'in çözeceği kısım.
Bugün var olan ve yeni özelliğin dayanacağı şeyler (örn. "Harita ekranı zaten var") **Varsayımlar** olur.

### Tur 2: Kullanım anı → Aktörler, Fonksiyonel gereksinimler
Job story mantığıyla sor: hangi durumda, ne yapmak için, sonunda ne elde etmek için.

| Sekme | Soru | Neden |
|-------|------|-------|
| Tetikleyici | <Aktör> hangi durumda <işlemi> yapar? | Cevabına göre özelliğin ekranda ne zaman ve nereden açılacağı belli olacak. |
| Adımlar | <İşlem> sırasında <aktör> hangi bilgileri girer ya da seçer? | Ekranın hangi bilgileri isteyeceği buna göre belirlenecek. |
| Sonrası | <İşlem> bittikten sonra <aktör> ne yapmak ister? | Cevabına göre işlemin sonunda ekranda ne görünmesi gerektiği belli olacak. |
| Kim | <İşlemi> kimler yapabilir, kimler yalnızca görür? | Cevabına göre işlemi kimin yapabileceği ve yetkisi olmayan birinin denemesinin nasıl reddedileceği belli olacak. |

Cevaplardan FR'leri çıkar. Her FR tek bir yetenek olsun ve şu kalıba uysun:
`[<Tetikleyici>-dığında,] <aktör/sistem> <nesne>yi <eylem>-ebilmeli/-meli.`
Priority'yi sen öner (Must/Should/Could/Won't), taslak onayında kullanıcı değiştirebilir.

### Tur 3: Somut örnekler → Kurallar, Hata durumları, Kabul kriterleri, Açık sorular
Example Mapping: **sen somut bir örnek kur, kullanıcı ne olması gerektiğini söylesin.**
Her örnek gerçekçi değerler taşır (çağrı kodu, koordinat, kullanıcı adı) ve **tek bir noktayı** sınar.

Örnek kurarken şu durumları tara; konuya uymayanı atla:

| Durum | Örnek soru (uçak) |
|-------|-------------------|
| İşlem zaten yapılmış | TK1923 az önce eklendi; operatör sayfayı yenilemeden tekrar "Ekle"ye basarsa ne olmalı? |
| Normal akış | Operatör TK1923'ü 41.01, 28.97'ye ekledi. Haritada ne görmeli? |
| Tekrar eden kayıt | TK1923 zaten haritadayken biri aynı kodla tekrar eklerse ne olmalı? |
| Geçersiz girdi | Operatör enleme 95 yazarsa ne olmalı? |
| Eksik girdi | Çağrı kodu boş bırakılırsa ne olmalı? |
| Sınır | Haritada 500 uçak varken 501'inci eklenirse ne olmalı? |
| Yetki | İzleyici rolündeki biri ekleme yapmaya çalışırsa ne olmalı? |
| Bağımlı sistem | Harita servisi yanıt vermezken ekleme yapılırsa ne olmalı? |

- Seçenekler, makul davranışlardan oluşsun. Biri `(Recommended)` olsun. Örnek: "Eklemez, uyarı gösterir (Recommended)" / "Eskisinin yerine yazar" / "İkisini de gösterir".
- "Neden" satırı örneğe özgü olsun: "Operatör aynı uçağı iki kez eklediğinde ekranın ne yapacağı buna göre belirlenecek."
- Kullanıcının cevabı bir **kural** olur. Normal akış örnekleri **AC** (Given/When/Then), istisna örnekleri **ERR** (Eğer … olursa sistem …) olarak yazılır.
- Kullanıcı cevaplayamazsa örnek **Açık sorular** bölümüne gider.
- Her FR için en az bir örnek kur; böylece her FR'nin en az bir AC'si olur.
- Yetki kuralı için AC, yetkisiz isteğin **reddedildiğini** sınasın; yalnızca düğmenin görünmemesini sınayan AC yetmez.

### Tur 4: Başarı ölçütü → Fonksiyonel olmayan gereksinimler, AC'lerin "Then" kısmı
Volere fit criterion: özelliğin işe yaradığı **ölçülerek** anlaşılmalı.

| Sekme | Soru | Neden |
|-------|------|-------|
| Başarı | Bu özelliğin işe yaradığını nasıl anlarız? | Cevabına göre teslimden sonra neyin ölçüleceği belli olacak. |
| Süre | <İşlem> en geç kaç saniyede tamamlanmalı? | Operatörün bekleyeceği en uzun süre buna göre belirlenecek. |
| Kapasite | Aynı anda en fazla kaç <nesne> olacak? | Harita kaç uçağı aynı anda sorunsuz göstermeli, buna göre belirlenecek. |

Kullanıcı ölçülemez bir cevap verirse ("hızlı olsun") sayı iste ve seçenek sun: "1 sn içinde (Recommended)" / "3 sn içinde" / "Bilmiyorum".

### Tur 5: Sınır → Kapsam, Kısıtlar
| Sekme | Soru | Neden |
|-------|------|-------|
| Kapsam dışı | Bunlardan hangileri bu işin dışında kalsın? | Seçtiklerin bu teslimde yapılmayacak; sonra ayrı ele alınabilir. |
| Kısıt | Uyulması gereken bir kural ya da teknik sınır var mı? | Cevabına göre çözümün hangi koşullara uyması gerektiği belli olacak. |

Kapsam dışı sorusunu **çoklu seçimli** sor. Seçenekler, Tur 0'da ayrılan komşu işler ve görüşmede çıkan konulardan oluşsun.

### Tur 6: Kapanış
```
Sormadığım ama bilmem gereken bir şey var mı?
Neden: Aklıma gelmeyen bir durum varsa şimdi eklemek, sonradan düzeltmekten kolay.

1. Yok, devam et (Recommended)
2. Var, ekleyeceğim
```

## Taslak onayı
Dosyayı yazmadan önce taslağı göster. En üstte **künye** yer alır:

```
Künye
- Talep sahibi: <bilinmiyorsa "—"> (kişi veya ekip adı)
- Kaynak: <bilinmiyorsa "—"> (toplantı ve tarihi, e-posta, ticket no)

Amaç: …
FR'ler: (ID, gereksinim, Priority)
Kabul kriterleri: (ID, FR, Given/When/Then)
Hata durumları: …
Açık sorular: …
```
Sonra sor: "Bu haliyle yazayım mı? Künyeyi ya da herhangi bir maddeyi değiştirmek istersen yaz."
Künye boş kalırsa `talep_sahibi: Belirtilmedi` ve Kaynak bölümüne `Belirtilmedi.` yazılır.

## Belirsiz kelime listesi

Kullanıcının cevabında bunlardan biri geçerse ölçülebilir karşılığını sor:
hızlı, yavaş, kolay, basit, kullanıcı dostu, sezgisel, esnek, uygun, yeterli, makul, verimli,
güvenli (neye karşı?), gerektiğinde, mümkün olduğunca, vb., gibi, çok, az, genellikle.
