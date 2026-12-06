---
name: def-detayli
description: /req:def'in ayrıntılı görüşme yapan sürümü. Kritik, karmaşık ya da çok paydaşlı bir ihtiyaçtan tek bir req oluşturmak için soru sınırı olmadan, altı tur halinde görüşür. Kullanıcı "/req:def-detayli ...", "bu req'i detaylı tanımlayalım" dediğinde kullanılır.
allowed-tools:
  - Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
  - Bash(py -3 "${CLAUDE_PLUGIN_ROOT}/scripts/lint.py" *)
---

# /req:def-detayli

Argüman: `$ARGUMENTS` (kullanıcının talebi, serbest metin)

`${CLAUDE_PLUGIN_ROOT}/skills/def/SKILL.md` dosyasını oku ve oradaki adımların **hepsini** aynen uygula. Tek fark:

- **3. adımda detaylı modu kullan:** `soru-rehberi.md` → Tur 1-6, turda en fazla 4 soru, toplam soru sınırı yok. Hızlı moddaki 8 soru sınırı, "sorulmadı" notları ve büyüklük uyarısının otomatik eşiği uygulanmaz. Talep birden fazla ihtiyaç içeriyorsa yine bölmeyi öner.
- Bütün sorularının önerisi olan turlarda toplu kabul seçeneğini yine sun.

Diğer her şey (dosya adı, ID, şablon, taslak onayı, künye, lint, bildirim) `/req:def` ile aynıdır.
