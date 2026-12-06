# Req-index şablonu

Dosya: `requirements/final/Req-index.md`. `/req:finalize` oluşturur ve günceller, `/req:update` kabul görmüş bir req'i yeniden açınca Durum sütununu değiştirir.
Başlık ve kolonlar SABİTTİR; `scripts/lint.py` bunları denetler.

```markdown
# Req index

| ID     | Başlık               | Sürüm | Durum | Kabul tarihi | Bağımlılıklar | Dosya                  |
|--------|----------------------|-------|-------|--------------|---------------|------------------------|
| YB-001 | Haritaya uçak ekleme | 1.2   | kabul | 2026-12-07   | -             | YB-001_ucak-ekleme.md  |
```

| Kolon | Değer |
|-------|-------|
| ID | Req ID'si; her ID bir kez geçer; satırlar ID'ye göre sıralı |
| Başlık | Req'in `baslik` alanı |
| Sürüm | Req'in kabul edildiği andaki `surum` |
| Durum | `kabul` ya da `yeniden açıldı` |
| Kabul tarihi | YYYY-MM-DD |
| Bağımlılıklar | Req'in `bagimliliklar` listesi, virgülle; yoksa `-` |
| Dosya | `final/` içindeki dosya adı (`kabul` satırları için dosya mevcut olmalı) |
