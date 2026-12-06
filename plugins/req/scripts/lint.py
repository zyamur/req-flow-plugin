#!/usr/bin/env python3
"""req-flow lint: req, review (tekil), FIN (çapraz) ve Req-index.md dosyalarının formatını denetler.

Kullanım:
    python3 lint.py <dosya veya klasör> [...] [--esik 80]

Çıkış kodu: 0 = hepsi temiz, 1 = en az bir hata, 2 = kullanım hatası.
Yalnızca Python standart kütüphanesini kullanır.

Kurallar shared/rubrik.md ve shared/review-sablonu.md ile birebir aynıdır;
oradaki bir değeri değiştirirsen aşağıdaki sabitleri de güncelle.
"""
import argparse
import json
import re
import sys
from pathlib import Path

# ---- rubrik.md ile aynı tutulmalı -----------------------------------------
TEKIL_KRITERLER = {
    "Netlik": 20,
    "Test edilebilirlik": 20,
    "Eksiksizlik": 20,
    "Uygulanabilirlik": 20,
    "İzlenebilirlik": 20,
}
CAPRAZ_KRITERLER = {
    "Çakışma yok": 25,
    "Tekrar yok": 25,
    "Bağımlılık": 25,
    "Terim tutarlılığı": 25,
}
ONEMLER = {"Bloklayan", "Önemli", "Öneri"}
KARARLAR = {"GECTI", "KALDI"}
TAKIP_DURUMLARI = {"Çözüldü", "Kısmen", "Çözülmedi", "Gerekçeyle reddedildi"}
VARSAYILAN_ESIK = 80
VARSAYILAN_MAX_ONEMLI = 0

# ---- review-sablonu.md ile aynı tutulmalı ---------------------------------
TEKIL_BOLUMLER = ["Özet", "Önceki bulguların takibi", "Skor tablosu", "Bulgular", "Karar"]
TEKIL_KOLONLAR = ["ID", "Önem", "Kriter", "Konum", "Sorun", "Öneri"]
CAPRAZ_ALT_BOLUMLER = ["Skor tablosu", "Bulgular", "Karar"]
CAPRAZ_KOLONLAR = ["ID", "Önem", "Kriter", "İlgili req", "Konum", "Sorun", "Öneri"]
TAKIP_KOLONLAR = ["ID", "Durum", "Not"]

REQ_ID = r"[A-Z]{2,4}-\d{3}"
AD_TEKIL = re.compile(rf"({REQ_ID})_R(\d+)\.md")
AD_FIN = re.compile(r"FIN-(\d{2})\.md")
AD_REQ = re.compile(rf"{REQ_ID}_[^/]+\.md")
TARIH = re.compile(r"\d{4}-\d{2}-\d{2}")


# ---- yardımcılar ----------------------------------------------------------
def frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
        fm[k.strip()] = v
    return fm, text[m.end():]


def bolumler(body, seviye):
    """'## Başlık' (seviye 2) veya '### Başlık' (seviye 3) bölümlerini sırayla döndürür."""
    on_ek = "#" * seviye + " "
    out, baslik, tampon = [], None, []
    for line in body.splitlines():
        if line.startswith(on_ek):
            if baslik is not None:
                out.append((baslik, "\n".join(tampon)))
            baslik, tampon = line[len(on_ek):].strip(), []
        elif baslik is not None:
            tampon.append(line)
    if baslik is not None:
        out.append((baslik, "\n".join(tampon)))
    return out


def tablo(icerik):
    satirlar = [l for l in icerik.splitlines() if l.strip().startswith("|")]
    if len(satirlar) < 2:
        return None

    def bol(l):
        return [c.strip().strip("*").strip() for c in l.strip().strip("|").split("|")]

    return bol(satirlar[0]), [bol(s) for s in satirlar[2:]]


def ilk_satir(icerik):
    for l in icerik.splitlines():
        if l.strip():
            return l.strip()
    return ""


def config_bul(dosya, esik_cli):
    """(esik, max_onemli) döndürür: komut satırı > req.config.json > varsayılan."""
    esik, max_onemli = VARSAYILAN_ESIK, VARSAYILAN_MAX_ONEMLI
    for d in [dosya.resolve().parent, *dosya.resolve().parents]:
        c = d / "req.config.json"
        if c.exists():
            try:
                cfg = json.loads(c.read_text(encoding="utf-8"))
                esik = int(cfg.get("esik", esik))
                max_onemli = int(cfg.get("max_onemli", max_onemli))
            except (ValueError, OSError):
                pass
            break
    if esik_cli is not None:
        esik = esik_cli
    return esik, max_onemli


# ---- ortak denetimler -----------------------------------------------------
def skor_tablosu(icerik, kriterler, hata, yer):
    t = tablo(icerik)
    if not t:
        hata(f"{yer}: skor tablosu bulunamadı")
        return None
    baslik, satirlar = t
    if baslik[:2] != ["Kriter", "Puan"]:
        hata(f"{yer}: skor tablosu kolonları 'Kriter | Puan' olmalı, bulunan {baslik}")
    puanlar, toplam = {}, None
    for s in satirlar:
        if len(s) < 2:
            hata(f"{yer}: eksik hücreli skor satırı {s}")
            continue
        ad, p = s[0], s[1]
        if ad == "Toplam":
            toplam = p
            continue
        if ad not in kriterler:
            hata(f"{yer}: rubrikte olmayan kriter '{ad}'")
            continue
        if ad in puanlar:
            hata(f"{yer}: '{ad}' kriteri iki kez yazılmış")
        if not p.isdigit():
            hata(f"{yer}: '{ad}' puanı sayı değil: '{p}'")
            continue
        v, en_fazla = int(p), kriterler[ad]
        if v > en_fazla or v % 5:
            hata(f"{yer}: '{ad}' puanı {v} geçersiz (0-{en_fazla} arası, 5'in katı olmalı)")
        puanlar[ad] = v
    eksik = [k for k in kriterler if k not in puanlar]
    if eksik:
        hata(f"{yer}: skor tablosunda eksik kriter: {', '.join(eksik)}")
    sira = [s[0] for s in satirlar if s and s[0] in kriterler]
    if not eksik and sira != list(kriterler):
        hata(f"{yer}: kriterler rubrikteki sırada olmalı: {', '.join(kriterler)}")
    toplam_hesap = sum(puanlar.values())
    if toplam is None:
        hata(f"{yer}: 'Toplam' satırı yok")
    elif not toplam.isdigit() or int(toplam) != toplam_hesap:
        hata(f"{yer}: Toplam '{toplam}' yazılmış, kriterlerin toplamı {toplam_hesap}")
    return toplam_hesap


def bulgu_tablosu(icerik, kolonlar, id_desen, kriterler, hata, yer, gorulen_idler):
    t = tablo(icerik)
    if not t:
        if ilk_satir(icerik) == "Bulgu yok.":
            return []
        hata(f"{yer}: bulgu tablosu yok (bulgu yoksa yalnızca 'Bulgu yok.' yaz)")
        return []
    baslik, satirlar = t
    if baslik != kolonlar:
        hata(f"{yer}: bulgu kolonları {' | '.join(kolonlar)} olmalı, bulunan {' | '.join(baslik)}")
        return []
    bulgular = []
    for s in satirlar:
        if len(s) != len(kolonlar):
            hata(f"{yer}: {len(kolonlar)} hücre beklenirken {len(s)} hücreli satır: {s[:1]}")
            continue
        b = dict(zip(kolonlar, s))
        bid = b["ID"]
        if not re.fullmatch(id_desen, bid):
            hata(f"{yer}: bulgu ID '{bid}' biçimi yanlış (beklenen: {id_desen.replace(chr(92) + 'd{2}', 'NN')})")
        if bid in gorulen_idler:
            hata(f"{yer}: bulgu ID '{bid}' tekrar ediyor")
        gorulen_idler.add(bid)
        if b["Önem"] not in ONEMLER:
            hata(f"{yer}: {bid} önem '{b['Önem']}' geçersiz ({', '.join(sorted(ONEMLER))})")
        if b["Kriter"] not in kriterler:
            hata(f"{yer}: {bid} kriter '{b['Kriter']}' rubrikte yok")
        for k in kolonlar[3:]:
            if not b[k]:
                hata(f"{yer}: {bid} '{k}' hücresi boş")
        bulgular.append(b)
    return bulgular


def karar_denetle(beyan, skor, bulgular, esik, hata, yer):
    esik_deger, max_onemli = esik
    bloklayan = sum(1 for b in bulgular if b.get("Önem") == "Bloklayan")
    onemli = sum(1 for b in bulgular if b.get("Önem") == "Önemli")
    beklenen = "GECTI" if skor >= esik_deger and bloklayan == 0 and onemli <= max_onemli else "KALDI"
    if beyan != beklenen:
        hata(f"{yer}: karar '{beyan}', kurala göre '{beklenen}' olmalı "
             f"(skor {skor}, eşik {esik_deger}, bloklayan {bloklayan}, önemli {onemli}, izin verilen önemli {max_onemli})")


# ---- tekil review ---------------------------------------------------------
def takip_denetle(dosya, icerik, req_id, tur, hata, uyari):
    if tur == 1:
        if ilk_satir(icerik) != "İlk tur, takip edilecek bulgu yok.":
            hata("Önceki bulguların takibi: tur 1'de yalnızca 'İlk tur, takip edilecek bulgu yok.' yazmalı")
        return
    t = tablo(icerik)
    if not t:
        if ilk_satir(icerik) == "Önceki turda bulgu yoktu.":
            return
        hata(f"Önceki bulguların takibi: tur {tur} için takip tablosu zorunlu (önceki turda bulgu yoksa: 'Önceki turda bulgu yoktu.')")
        return
    baslik, satirlar = t
    if baslik != TAKIP_KOLONLAR:
        hata(f"Önceki bulguların takibi: kolonlar {' | '.join(TAKIP_KOLONLAR)} olmalı")
        return
    takip_idleri = set()
    for s in satirlar:
        if len(s) != 3:
            hata(f"Önceki bulguların takibi: hatalı satır {s}")
            continue
        if not re.fullmatch(rf"R{tur - 1}-\d{{2}}|F\d+-\d{{2}}", s[0]):
            hata(f"Önceki bulguların takibi: '{s[0]}' önceki turun (R{tur - 1}) ya da bir FIN bulgusunun ID'si değil")
        if s[1] not in TAKIP_DURUMLARI:
            hata(f"Önceki bulguların takibi: {s[0]} durum '{s[1]}' geçersiz ({', '.join(sorted(TAKIP_DURUMLARI))})")
        takip_idleri.add(s[0])
    onceki = dosya.with_name(f"{req_id}_R{tur - 1}.md")
    if not onceki.exists():
        uyari(f"önceki tur dosyası {onceki.name} bulunamadı, takip tamlığı denetlenemedi")
        return
    _, govde = frontmatter(onceki.read_text(encoding="utf-8"))
    t2 = tablo(dict(bolumler(govde, 2)).get("Bulgular", ""))
    if t2:
        eski = {s[0] for s in t2[1] if s}
        eksik = sorted(eski - takip_idleri)
        if eksik:
            hata(f"Önceki bulguların takibi: önceki turun şu bulguları takipte yok: {', '.join(eksik)}")


def lint_tekil(dosya, metin, esik, hata, uyari):
    fm, govde = frontmatter(metin)
    if fm is None:
        hata("başlık bloğu (--- ... ---) yok")
        return
    eksik = [k for k in ["req_id", "mod", "tur", "tarih", "skor", "karar"] if k not in fm]
    if eksik:
        hata(f"başlık bloğunda eksik alan: {', '.join(eksik)}")
        return
    if fm["mod"] != "tekil":
        hata(f"mod 'tekil' olmalı, bulunan '{fm['mod']}'")
    if not re.fullmatch(REQ_ID, str(fm["req_id"])):
        hata(f"req_id '{fm['req_id']}' biçimi yanlış (örn. YB-001)")
    if not str(fm["tur"]).isdigit() or int(fm["tur"]) < 1:
        hata(f"tur pozitif tam sayı olmalı, bulunan '{fm['tur']}'")
        return
    tur = int(fm["tur"])
    if not TARIH.fullmatch(str(fm["tarih"])):
        hata(f"tarih YYYY-MM-DD olmalı, bulunan '{fm['tarih']}'")
    if fm["karar"] not in KARARLAR:
        hata(f"karar GECTI veya KALDI olmalı, bulunan '{fm['karar']}'")
    beklenen_ad = f"{fm['req_id']}_R{tur}.md"
    if dosya.name != beklenen_ad:
        hata(f"dosya adı '{beklenen_ad}' olmalı (başlıktaki req_id ve tur ile)")

    secs = bolumler(govde, 2)
    basliklar = [b for b, _ in secs]
    if basliklar != TEKIL_BOLUMLER:
        hata(f"bölümler tam olarak şu sırada olmalı: {' → '.join(TEKIL_BOLUMLER)}; bulunan: {' → '.join(basliklar) or '(yok)'}")
    d = dict(secs)
    if not ilk_satir(d.get("Özet", "")):
        hata("Özet bölümü boş")
    if "Önceki bulguların takibi" in d:
        takip_denetle(dosya, d["Önceki bulguların takibi"], fm["req_id"], tur, hata, uyari)
    skor = skor_tablosu(d.get("Skor tablosu", ""), TEKIL_KRITERLER, hata, "Skor tablosu")
    if skor is not None and str(fm["skor"]) != str(skor):
        hata(f"başlıktaki skor '{fm['skor']}', skor tablosunun toplamı {skor}")
    bulgular = bulgu_tablosu(d.get("Bulgular", ""), TEKIL_KOLONLAR, rf"R{tur}-\d{{2}}",
                             TEKIL_KRITERLER, hata, "Bulgular", set())
    if skor is not None and fm["karar"] in KARARLAR:
        karar_denetle(fm["karar"], skor, bulgular, esik, hata, "Karar")
    if "Karar" in d and not ilk_satir(d["Karar"]).startswith(str(fm["karar"])):
        hata(f"Karar bölümü '{fm['karar']}' ile başlamalı")


# ---- çapraz review (FIN) --------------------------------------------------
def lint_capraz(dosya, metin, esik, hata, uyari):
    fm, govde = frontmatter(metin)
    if fm is None:
        hata("başlık bloğu (--- ... ---) yok")
        return
    eksik = [k for k in ["fin_id", "mod", "tarih", "adaylar"] if k not in fm]
    if eksik:
        hata(f"başlık bloğunda eksik alan: {', '.join(eksik)}")
        return
    m = re.fullmatch(r"FIN-(\d{2})", str(fm["fin_id"]))
    if not m:
        hata(f"fin_id '{fm['fin_id']}' biçimi yanlış (örn. FIN-01)")
        return
    n = int(m.group(1))
    if dosya.name != f"{fm['fin_id']}.md":
        hata(f"dosya adı '{fm['fin_id']}.md' olmalı")
    if fm["mod"] != "capraz":
        hata(f"mod 'capraz' olmalı, bulunan '{fm['mod']}'")
    if not TARIH.fullmatch(str(fm["tarih"])):
        hata(f"tarih YYYY-MM-DD olmalı, bulunan '{fm['tarih']}'")
    adaylar = fm["adaylar"] if isinstance(fm["adaylar"], list) else []
    if not adaylar:
        hata("adaylar [YB-001, YB-002] biçiminde, boş olmayan bir liste olmalı")
        return
    for a in adaylar:
        if not re.fullmatch(REQ_ID, a):
            hata(f"aday '{a}' biçimi yanlış")

    secs = bolumler(govde, 2)
    beklenen = ["Özet", "Karşılaştırılan req'ler", *adaylar, "Parti kararı"]
    basliklar = [b for b, _ in secs]
    if basliklar != beklenen:
        hata(f"bölümler tam olarak şu sırada olmalı: {' → '.join(beklenen)}; bulunan: {' → '.join(basliklar) or '(yok)'}")
    d = dict(secs)
    for b in ["Özet", "Karşılaştırılan req'ler"]:
        if b in d and not ilk_satir(d[b]):
            hata(f"{b} bölümü boş")

    idler, sonuclar = set(), {}
    for aday in adaylar:
        if aday not in d:
            continue
        alt = bolumler(d[aday], 3)
        alt_basliklar = [b for b, _ in alt]
        if alt_basliklar != CAPRAZ_ALT_BOLUMLER:
            hata(f"{aday}: alt bölümler {' → '.join(CAPRAZ_ALT_BOLUMLER)} olmalı; bulunan: {' → '.join(alt_basliklar) or '(yok)'}")
        ad = dict(alt)
        skor = skor_tablosu(ad.get("Skor tablosu", ""), CAPRAZ_KRITERLER, hata, f"{aday} / Skor tablosu")
        bulgular = bulgu_tablosu(ad.get("Bulgular", ""), CAPRAZ_KOLONLAR, rf"F{n}-\d{{2}}",
                                 CAPRAZ_KRITERLER, hata, f"{aday} / Bulgular", idler)
        for b in bulgular:
            ilgili = b.get("İlgili req", "")
            if ilgili != "sozluk" and not re.fullmatch(REQ_ID, ilgili):
                hata(f"{aday} / Bulgular: {b['ID']} 'İlgili req' bir req ID'si veya 'sozluk' olmalı")
            if ilgili == aday:
                hata(f"{aday} / Bulgular: {b['ID']} 'İlgili req' adayın kendisi olamaz")
        beyan = ilk_satir(ad.get("Karar", "")).split(":")[0].strip()
        if beyan not in KARARLAR:
            hata(f"{aday} / Karar: GECTI veya KALDI ile başlamalı")
        elif skor is not None:
            karar_denetle(beyan, skor, bulgular, esik, hata, f"{aday} / Karar")
        sonuclar[aday] = (skor, beyan)

    if "Parti kararı" in d:
        t = tablo(d["Parti kararı"])
        if not t or t[0] != ["Req", "Skor", "Karar"]:
            hata("Parti kararı: 'Req | Skor | Karar' tablosu olmalı")
        else:
            tablodaki = {s[0]: s for s in t[1] if len(s) == 3}
            if list(tablodaki) != adaylar:
                hata(f"Parti kararı: satırlar adaylar sırasıyla olmalı ({', '.join(adaylar)})")
            for aday, (skor, beyan) in sonuclar.items():
                s = tablodaki.get(aday)
                if s and (s[1] != str(skor) or s[2] != beyan):
                    hata(f"Parti kararı: {aday} satırı ({s[1]}, {s[2]}) bölümdeki sonuçla ({skor}, {beyan}) uyuşmuyor")


# ---- req dosyası ------------------------------------------------------------
REQ_ALANLAR = ["id", "baslik", "durum", "surum", "son_skor", "talep_sahibi", "tarih", "bagimliliklar"]
REQ_DURUMLAR = {"taslak", "review", "guncellendi", "kabul", "red"}
REQ_BOLUMLER = ["Amaç", "Kapsam", "Aktörler", "Varsayımlar ve kısıtlar", "Fonksiyonel gereksinimler",
                "Fonksiyonel olmayan gereksinimler", "Kabul kriterleri", "Hata durumları",
                "Açık sorular", "Kaynak", "Değişiklik geçmişi"]
PRIORITY = {"Must", "Should", "Could", "Won't"}


def id_tablosu(icerik, kolonlar, onek, hata, yer, bos_cumle=None):
    """ID'li bir tabloyu denetler; satırları dict listesi olarak döndürür."""
    t = tablo(icerik)
    if not t:
        if bos_cumle and ilk_satir(icerik) == bos_cumle:
            return []
        hata(f"{yer}: tablo yok" + (f" (yoksa yalnızca '{bos_cumle}' yaz)" if bos_cumle else ""))
        return []
    baslik, satirlar = t
    if baslik != kolonlar:
        hata(f"{yer}: kolonlar {' | '.join(kolonlar)} olmalı, bulunan {' | '.join(baslik)}")
        return []
    out = []
    for i, s in enumerate(satirlar, 1):
        if len(s) != len(kolonlar):
            hata(f"{yer}: {len(kolonlar)} hücre beklenirken {len(s)} hücreli satır: {s[:1]}")
            continue
        r = dict(zip(kolonlar, s))
        beklenen = f"{onek}-{i:02d}"
        if not re.fullmatch(rf"{onek}-\d{{2}}", r["ID"]):
            hata(f"{yer}: ID '{r['ID']}' biçimi yanlış (beklenen {onek}-NN)")
        elif r["ID"] != beklenen:
            hata(f"{yer}: ID '{r['ID']}' sırada değil, bu satır {beklenen} olmalı")
        for k in kolonlar[1:]:
            if not r[k]:
                hata(f"{yer}: {r['ID']} '{k}' hücresi boş")
        out.append(r)
    return out


# ---- dil taraması (requirements smells / INCOSE GtWR) ---------------------
# Her eşleşme bir UYARI'dır; review bunları bulguya çevirir. Kurallar:
#   S1 belirsiz kelime (INCOSE R7)    S2 kaçış ifadesi (R8)    S3 ucu açık ifade (R9)
#   S4 mutlak ifade                   S5 tek maddede birden fazla yetenek (tekillik)
#   S6 "Ne zaman ... -rsa" çeviri kalıbı   S7 ölçütü sayı içermeyen NFR
W = r"(?<![\wçğıöşüÇĞİÖŞÜ])"   # Türkçe harfleri de kapsayan kelime başı
SMELL_SOZLUK = {
    "S1 belirsiz kelime": [
        r"hızl[ıi]\w*", r"yavaş\w*", r"kolay\w*", r"basit\w*", r"kullanıcı dostu", r"sezgisel\w*",
        r"esnek\w*", r"yeterli\w*", r"makul\w*", r"verimli\w*", r"etkin\w*", r"optimum\w*",
        r"gerektiğinde", r"genellikle", r"çok", r"az", r"uygun", r"anlık", r"sorunsuz\w*",
    ],
    "S2 kaçış ifadesi": [
        r"mümkün olduğunca", r"mümkünse", r"gerekirse", r"gerekli görülürse", r"uygun olduğunda",
        r"tercihen", r"imkân dahilinde", r"imkan dahilinde", r"duruma göre",
    ],
    "S3 ucu açık ifade": [
        r"vb\.?", r"vs\.", r"vesaire", r"ve benzeri\w*", r"dahil ancak", r"ile sınırlı olmamak",
    ],
    "S4 mutlak ifade": [r"her zaman", r"asla", r"hiçbir zaman", r"%\s?100", r"yüzde yüz"],
}
SMELL_RE = {ad: re.compile(W + r"(" + "|".join(desenler) + r")(?![\wçğıöşüÇĞİÖŞÜ])", re.I)
            for ad, desenler in SMELL_SOZLUK.items()}
MODAL = re.compile(r"\w+(?:[ae]bil)?(?:meli|malı|memeli|mamalı)\b")


def dil_tara(yer, metin, uyari, fr_mi=False, nfr_olcut=None):
    for ad, rx in SMELL_RE.items():
        bulunan = sorted({m.group(1).lower() for m in rx.finditer(metin)})
        if bulunan:
            uyari(f"[{ad}] {yer}: " + ", ".join(f"'{b}'" for b in bulunan))
    if fr_mi:
        modallar = MODAL.findall(metin)
        if len(modallar) >= 2:
            uyari(f"[S5 birden fazla yetenek] {yer}: tek maddede birden fazla eylem olabilir ({', '.join(modallar) or 'bağlaç'})")
        if re.match(r"\s*Ne zaman\b", metin):
            uyari(f"[S6 çeviri kalıbı] {yer}: 'Ne zaman … -rsa' yerine '…-dığında' kullanılmalı")
    if nfr_olcut is not None and not re.search(r"\d", nfr_olcut):
        uyari(f"[S7 ölçütsüz NFR] {yer}: Ölçüt sütununda sayı yok ('{nfr_olcut}')")


def lint_req(dosya, metin, esik, hata, uyari):
    fm, govde = frontmatter(metin)
    if fm is None:
        hata("başlık bloğu (--- ... ---) yok")
        return
    eksik = [k for k in REQ_ALANLAR if k not in fm]
    if eksik:
        hata(f"başlık bloğunda eksik alan: {', '.join(eksik)}")
        return
    rid = str(fm["id"])
    if not re.fullmatch(REQ_ID, rid):
        hata(f"id '{rid}' biçimi yanlış (örn. YB-001)")
    elif not dosya.name.startswith(rid + "_"):
        hata(f"dosya adı '{rid}_<kisa-ad>.md' biçiminde olmalı")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", dosya.stem.split("_", 1)[-1]):
        hata("dosya adındaki kısa ad küçük harf, rakam ve tirelerden oluşmalı (Türkçe karakter yok)")
    if not str(fm["baslik"]).strip():
        hata("baslik boş")
    if fm["durum"] not in REQ_DURUMLAR:
        hata(f"durum '{fm['durum']}' geçersiz ({', '.join(sorted(REQ_DURUMLAR))})")
    if not re.fullmatch(r"\d+\.\d+", str(fm["surum"])):
        hata(f"surum '{fm['surum']}' biçimi yanlış (örn. 1.0)")
    ss = str(fm["son_skor"])
    if ss != "-" and not (ss.isdigit() and 0 <= int(ss) <= 100):
        hata(f"son_skor '-' veya 0-100 olmalı, bulunan '{ss}'")
    if not str(fm["talep_sahibi"]).strip():
        hata("talep_sahibi boş")
    if not TARIH.fullmatch(str(fm["tarih"])):
        hata(f"tarih YYYY-MM-DD olmalı, bulunan '{fm['tarih']}'")
    bag = fm["bagimliliklar"]
    if not isinstance(bag, list):
        hata("bagimliliklar [] veya [YB-000, YB-004] biçiminde olmalı")
    else:
        for b in bag:
            if not re.fullmatch(REQ_ID, b):
                hata(f"bagimliliklar içinde geçersiz ID '{b}'")

    secs = bolumler(govde, 2)
    basliklar = [b for b, _ in secs]
    if basliklar != REQ_BOLUMLER:
        hata(f"bölümler tam olarak şu sırada olmalı: {' → '.join(REQ_BOLUMLER)}; bulunan: {' → '.join(basliklar) or '(yok)'}")
    d = dict(secs)
    for b in ["Amaç", "Aktörler", "Varsayımlar ve kısıtlar", "Açık sorular", "Kaynak"]:
        if b in d and not ilk_satir(d[b]):
            hata(f"{b} bölümü boş")
    if "Kapsam" in d:
        alt = [b for b, _ in bolumler(d["Kapsam"], 3)]
        if alt != ["Kapsam içi", "Kapsam dışı"]:
            hata("Kapsam bölümünde '### Kapsam içi' ve '### Kapsam dışı' alt başlıkları olmalı")

    fr = id_tablosu(d.get("Fonksiyonel gereksinimler", ""), ["ID", "Gereksinim", "Priority"], "FR", hata, "Fonksiyonel gereksinimler")
    if not fr and "Fonksiyonel gereksinimler" in d:
        hata("Fonksiyonel gereksinimler: en az bir FR olmalı")
    for r in fr:
        if r["Priority"] not in PRIORITY:
            hata(f"Fonksiyonel gereksinimler: {r['ID']} priority '{r['Priority']}' geçersiz (Must, Should, Could, Won't)")
    fr_idler = {r["ID"] for r in fr}
    nfr = id_tablosu(d.get("Fonksiyonel olmayan gereksinimler", ""), ["ID", "Gereksinim", "Ölçüt"], "NFR", hata,
                     "Fonksiyonel olmayan gereksinimler", "Fonksiyonel olmayan gereksinim yok.")
    ac = id_tablosu(d.get("Kabul kriterleri", ""), ["ID", "FR", "Given", "When", "Then"], "AC", hata, "Kabul kriterleri")
    err = id_tablosu(d.get("Hata durumları", ""), ["ID", "FR", "Durum", "Beklenen davranış"], "ERR", hata,
                     "Hata durumları", "Hata durumu yok.")
    for yer, satirlar in [("Kabul kriterleri", ac), ("Hata durumları", err)]:
        for r in satirlar:
            if r["FR"] not in fr_idler:
                hata(f"{yer}: {r['ID']} var olmayan '{r['FR']}' maddesine bağlanmış")
    # dil taraması
    if "Amaç" in d:
        dil_tara("Amaç", d["Amaç"], uyari)
    for r in fr:
        dil_tara(r["ID"], r["Gereksinim"], uyari, fr_mi=True)
    for r in nfr:
        dil_tara(r["ID"], r["Gereksinim"], uyari, nfr_olcut=r["Ölçüt"])
    for r in ac:
        dil_tara(r["ID"], " ".join([r["Given"], r["When"], r["Then"]]), uyari)
    for r in err:
        dil_tara(r["ID"], " ".join([r["Durum"], r["Beklenen davranış"]]), uyari)
    ac_olan = {r["FR"] for r in ac}
    acsiz = sorted(fr_idler - ac_olan)
    if acsiz:
        uyari(f"kabul kriteri olmayan FR: {', '.join(acsiz)} (review'de Bloklayan bulgu olur)")

    t = tablo(d.get("Değişiklik geçmişi", ""))
    if not t or t[0] != ["Sürüm", "Tarih", "Değişiklik", "İlgili bulgu"]:
        hata("Değişiklik geçmişi: 'Sürüm | Tarih | Değişiklik | İlgili bulgu' tablosu olmalı")
    elif not t[1]:
        hata("Değişiklik geçmişi: en az bir satır olmalı")
    else:
        for s in t[1]:
            if len(s) == 4 and s[3] != "-" and not re.fullmatch(r"(R\d+|F\d+)-\d{2}(, *(R\d+|F\d+)-\d{2})*", s[3]):
                hata(f"Değişiklik geçmişi: sürüm {s[0]} 'İlgili bulgu' '-' veya R1-01, F1-02 biçiminde olmalı")
        if t[1][-1][0] != str(fm["surum"]):
            hata(f"Değişiklik geçmişinin son sürümü '{t[1][-1][0]}', başlıktaki surum '{fm['surum']}'")


# ---- Req-index.md ----------------------------------------------------------
INDEX_KOLONLAR = ["ID", "Başlık", "Sürüm", "Durum", "Kabul tarihi", "Bağımlılıklar", "Dosya"]
INDEX_DURUMLAR = {"kabul", "yeniden açıldı"}


def lint_index(dosya, metin, esik, hata, uyari):
    if not re.search(r"^# Req index\s*$", metin, re.M):
        hata("ilk başlık '# Req index' olmalı")
    t = tablo(metin)
    if not t:
        hata("index tablosu yok")
        return
    baslik, satirlar = t
    if baslik != INDEX_KOLONLAR:
        hata(f"kolonlar {' | '.join(INDEX_KOLONLAR)} olmalı, bulunan {' | '.join(baslik)}")
        return
    goruldu = []
    for s in satirlar:
        if len(s) != len(INDEX_KOLONLAR):
            hata(f"{len(INDEX_KOLONLAR)} hücre beklenirken {len(s)} hücreli satır: {s[:1]}")
            continue
        r = dict(zip(INDEX_KOLONLAR, s))
        rid = r["ID"]
        if not re.fullmatch(REQ_ID, rid):
            hata(f"ID '{rid}' biçimi yanlış")
        if rid in goruldu:
            hata(f"{rid} birden fazla satırda")
        goruldu.append(rid)
        if not r["Başlık"]:
            hata(f"{rid}: Başlık boş")
        if not re.fullmatch(r"\d+\.\d+", r["Sürüm"]):
            hata(f"{rid}: Sürüm '{r['Sürüm']}' biçimi yanlış (örn. 1.2)")
        if r["Durum"] not in INDEX_DURUMLAR:
            hata(f"{rid}: Durum '{r['Durum']}' geçersiz ({', '.join(sorted(INDEX_DURUMLAR))})")
        if not TARIH.fullmatch(r["Kabul tarihi"]):
            hata(f"{rid}: Kabul tarihi YYYY-MM-DD olmalı")
        if r["Bağımlılıklar"] != "-":
            for b in [x.strip() for x in r["Bağımlılıklar"].split(",")]:
                if not re.fullmatch(REQ_ID, b):
                    hata(f"{rid}: bağımlılık '{b}' geçersiz")
        if not r["Dosya"].startswith(rid + "_") or not r["Dosya"].endswith(".md"):
            hata(f"{rid}: Dosya '{r['Dosya']}' '{rid}_<kisa-ad>.md' biçiminde olmalı")
        elif r["Durum"] == "kabul" and not (dosya.parent / r["Dosya"]).exists():
            hata(f"{rid}: '{r['Dosya']}' bu klasörde yok")
    if goruldu != sorted(goruldu):
        hata("satırlar ID'ye göre sıralı olmalı")
    # final/ klasöründe olup index'te olmayan req
    for f in sorted(dosya.parent.glob("*.md")):
        m = re.match(rf"({REQ_ID})_", f.name)
        if m and m.group(1) not in goruldu:
            hata(f"{f.name} final klasöründe ama index'te yok")


# ---- giriş ---------------------------------------------------------------
def lint_dosya(dosya, esik_cli, acikca_verildi):
    hatalar, uyarilar = [], []
    ad = dosya.name
    if ad == "Req-index.md":
        tur = "index"
    elif AD_TEKIL.fullmatch(ad):
        tur = "tekil"
    elif AD_FIN.fullmatch(ad):
        tur = "capraz"
    elif AD_REQ.fullmatch(ad):
        tur = "req"
    else:
        if acikca_verildi:
            return "HATA", ["dosya adı tanınmadı (beklenen: YB-001_R1.md, FIN-01.md veya YB-001_konu.md)"], []
        return "ATLANDI", [], ["tanınmayan dosya adı"]
    try:
        metin = dosya.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return "HATA", [f"okunamadı: {e}"], []
    esik = config_bul(dosya, esik_cli)
    {"tekil": lint_tekil, "capraz": lint_capraz, "req": lint_req, "index": lint_index}[tur](dosya, metin, esik, hatalar.append, uyarilar.append)
    return ("HATA" if hatalar else "TEMİZ"), hatalar, uyarilar


def main():
    p = argparse.ArgumentParser(description="req-flow review/FIN format denetimi")
    p.add_argument("yollar", nargs="+", help="dosya veya klasör")
    p.add_argument("--esik", type=int, default=None, help="geçiş eşiği (varsayılan: req.config.json veya 80)")
    a = p.parse_args()

    hedefler = []
    for y in map(Path, a.yollar):
        if y.is_dir():
            hedefler += [(f, False) for f in sorted(y.rglob("*.md"))]
        elif y.is_file():
            hedefler.append((y, True))
        else:
            print(f"[HATA] {y}: bulunamadı")
            return 2

    hatali = denetlenen = 0
    for f, acik in hedefler:
        durum, hatalar, uyarilar = lint_dosya(f, a.esik, acik)
        if durum == "ATLANDI" and not acik:
            continue
        denetlenen += durum != "ATLANDI"
        print(f"[{durum}] {f}")
        for h in hatalar:
            print(f"    - {h}")
        for u in uyarilar:
            print(f"    ~ uyarı: {u}")
        hatali += durum == "HATA"
    print(f"Özet: {denetlenen} dosya denetlendi, {hatali} hatalı")
    return 1 if hatali else 0


if __name__ == "__main__":
    sys.exit(main())
