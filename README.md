# req-flow-plugin

Gereksinimleri tek tek tanımlamak, rubriğe göre puanlamak, düzeltmek ve kabul görmüş
gereksinimlerle çapraz kontrol ederek kesinleştirmek için bir Claude Code plugin'i.
Bu repo hem plugin'in kendisini (`plugins/req/`) hem de onu kurmaya yarayan marketplace dosyasını barındırır.

```
/req:def → /req:review ⇄ /req:update → /req:finalize → final/ + Req-index.md
              (skor ≥ 80 ve bloklayan bulgu yok olana kadar döner)
```

| Komut | Durum |
|-------|-------|
| `/req:review`   | hazır |
| `/req:def`      | hazır (hızlı, en fazla 8 soru) |
| `/req:def-detayli` | hazır (ayrıntılı görüşme) |
| `/req:update`   | yapılacak |
| `/req:finalize` | yapılacak |
| `/req:create`   | yapılacak |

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
  req.config.json   {"bas_harf": "YB", "esik": 80}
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
