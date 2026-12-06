# req plugin'i

Kurulum, kullanım ve test için repo kökündeki `README.md` ve `TEST.md` dosyalarına bak.

## Klasör yapısı

```
.claude-plugin/plugin.json   manifest (plugin adı: req → komutlar /req:...)
skills/def/SKILL.md          /req:def (hızlı)
skills/def-detayli/SKILL.md  /req:def-detayli (ayrıntılı görüşme)
skills/review/SKILL.md       /req:review
shared/rubrik.md             puanlama kuralları (tek kaynak)
shared/req-sablonu.md        req dosyası formatı ve ID kuralları
shared/soru-rehberi.md       /req:def soru biçimi, Türkçe yazım kuralları, soru bankası, dayanak
shared/review-sablonu.md     review çıktı formatları (tekil ve FIN)
scripts/lint.py              req, review ve FIN format denetimi (yalnızca standart Python)
ornekler/test/               test için bilerek eksik bırakılmış örnek req (YB-001)
ornekler/reviews/            örnek review çıktıları (sadece format referansı, projeye kopyalama)
ornekler/requirements/       örnek req.config.json
```

## Lint

```bash
python scripts/lint.py <dosya veya klasör> [--esik 80]
```

Çıkış kodu `0` ise bütün dosyalar temizdir, `1` ise en az bir dosyada hata vardır.

`shared/rubrik.md` veya `shared/req-sablonu.md` dosyasını değiştirirsen `scripts/lint.py` içindeki sabitleri de güncelle.
