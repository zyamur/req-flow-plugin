# req-flow-plugin

Gereksinimleri tek tek tanımlamak, rubriğe göre puanlamak, düzeltmek ve kabul görmüş
gereksinimlerle çapraz kontrol ederek kesinleştirmek için bir Claude Code plugin'i.
Bu repo hem plugin'in kendisini (`plugins/req/`) hem de onu kurmaya yarayan marketplace dosyasını barındırır.

```
/req:def → /req:review ⇄ /req:update → /req:finalize → final/ + Req-index.md
              (skor ≥ 80 ve bloklayan bulgu yok olana kadar döner)
```

| Komut | Ne yapar |
|-------|----------|
| `/req:def <talep>` | Kısa bir görüşmeyle (en fazla 8 soru) tek bir req yazar |
| `/req:def-detayli <talep>` | Aynısını altı turlu ayrıntılı görüşmeyle yapar |
| `/req:review <ID>` | Req'i rubriğe göre puanlar; GECTI/KALDI kararı verir |
| `/req:update <ID> [cevaplar]` | Bulguları düzeltir; gerekeni sorar; Değişiklik geçmişine yazar |
| `/req:finalize [ID...]` | Geçenleri kabul görmüş req'lerle çapraz kontrol eder, onayla `final/`'e alır |
| `/req:create [konu]` | Kabul görmüş req'lerden eksik gereksinim adayları önerir |

**Geçme kuralı:** skor ≥ 80, Bloklayan bulgu yok, Önemli bulgu yok (`req.config.json` → `esik`, `max_onemli`).
Bilinmeyen bir konu req'i bekletir; `/req:update` ile **cevaplanır**, **kapsam dışına alınır** ya da **varsayım olarak yazılır**.

## Kurulum (herhangi bir bilgisayarda)

Claude Code ve Python 3 kurulu olmalı. Terminalde şu iki komutu çalıştır:

```bash
claude plugin marketplace add zyamur/req-flow-plugin
claude plugin install req@req-flow
```

Kurulumdan sonra Claude Code'u hangi klasörde açarsan aç `/req:` komutları kullanılabilir.
`--plugin-dir` vermene gerek kalmaz.

Repo'ya yeni bir sürüm push edildiğinde güncellemek için:

```bash
claude plugin marketplace update req-flow
```

## Projede klasör yapısı

Gereksinimlerini tutacağın projede şu yapıyı oluştur:

```
requirements/
  req.config.json   {"bas_harf": "YB", "esik": 80, "max_onemli": 0}
  drafts/           henüz kabul görmemiş req'ler
  reviews/          review çıktıları (YB-001_R1.md, FIN-01.md)
  final/            kabul görmüş req'ler + Req-index.md
```

Adım adım deneme için [TEST.md](TEST.md) dosyasına bak.

## Plugin üzerinde geliştirme yapmak

Repo'yu klonla ve Claude Code'u plugin klasörüyle başlat:

```bash
git clone https://github.com/zyamur/req-flow-plugin.git
claude --plugin-dir req-flow-plugin/plugins/req
```

Plugin dosyalarında değişiklik yaptıktan sonra oturumda `/reload-plugins` çalıştır.
Her değişiklikten sonra doğrulama ve lint komutlarını da çalıştır:

```bash
claude plugin validate req-flow-plugin
python req-flow-plugin/plugins/req/scripts/lint.py req-flow-plugin/plugins/req/ornekler
```

## Lisans

MIT
