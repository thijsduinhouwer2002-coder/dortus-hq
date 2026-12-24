#!/usr/bin/env python3
"""Meters van Dortus: elke dag één stand, zodat elk team ziet of zijn werk iets beweegt.

Gebruik:
  python3 meters/meet.py           # meet, werkt meters/geschiedenis.csv bij, schrijft meters/stand.md
  python3 meters/meet.py --droog   # meet en print de stand, schrijft niets

Alles gaat met curl (webpagina's lezen we nooit anders). Alleen Python-standaardbibliotheek.
Sleutels alleen uit de omgeving (GitHub-secret GUMROAD_ACCESS_TOKEN), nooit geprint of opgeslagen.
Nooit gegevens van kopers: van een verkoop tellen we alleen product, bedrag, utm_source en of hij terugbetaald is.
Wat niet kan, krijgt "onbekend (reden)" en de rest gaat door.
"""
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
GESCHIEDENIS = os.path.join(HIER, "geschiedenis.csv")
STAND = os.path.join(HIER, "stand.md")
BLENDER_HAND = os.path.join(HIER, "blender-downloads.csv")  # met de hand door de hoofdchat: datum,getal
UA = "dortus-meter/1.0"  # eerlijke naam, nooit een browsernaam; weigert een site die, dan meten we daar niet

# ------------------------------------------------------------------ wat we meten (hier toevoegen)

PRODUCTEN = ["Click Joints Pro", "Click Cuts", "Split Pro"]

GUMROAD = {  # naam: permalink op duinhouwer8.gumroad.com
    "Click Joints Pro": "click-joints-pro",
    "Click Cuts": "click-cuts",
    "Split Pro": "split-pro",
    "Click Joints (gratis)": "click-joints-free",
    "VRoid-printkit (gratis)": "free-vroid-figure",
}
ITCH = {
    "Click Joints Pro": "https://thijs-dortus.itch.io/click-joints-pro",
    "Click Cuts": "https://thijs-dortus.itch.io/click-cuts",
    "Click Joints (gratis)": "https://thijs-dortus.itch.io/click-joints",
}
SUPERHIVE = {
    "Click Joints Pro": "https://superhivemarket.com/products/click-joints-pro",
    "Click Cuts": "https://superhivemarket.com/products/click-cuts",
}
BOOTH = {  # naam: item-nummer op dortus.booth.pm
    "Click Joints Pro": 9296907,
    "Click Cuts": 9304014,
    "Click Joints (gratis)": 9296940,
    "VRoid-voorbeeldfiguur (gratis)": 9318023,
}
# extensions.blender.org weert automaten in robots.txt: dit adres is alleen voor de hoofdchat in Chrome, nooit opvragen
BLENDER_PAGINA = "https://extensions.blender.org/add-ons/click-joints/"
BLENDER_SLEUTEL = "downloads|Blender|Click Joints (gratis)"
PRINTABLES_GEBRUIKER = "5743372"  # Thijs (Dortus), openbaar profielnummer

# Zoekwoorden: uit organisatie/lat/vindbaar/meet.py en commercie/vindbaar/2026-12-08-*.md
ZOEK_PRINTABLES = ["dummy 13", "dummy 13 grip", "articulated figure", "split model", "ball joint tolerance",
                   "joint tolerance", "clearance test", "vroid"]
ZOEK_GUMROAD = ["ball joint blender", "articulated figure", "stl splitter", "split stl", "vroid figure"]

# Wat we bewust niet meer meten: staat als zin onder de groep in stand.md
NIET_MEER = {"zoek": "itch.io, plek op zoekwoorden: wordt sinds 24 dec 2026 niet meer gemeten. itch.io verbiedt automaten "
                     "op /search in robots.txt. De oude cijfers staan nog in `meters/geschiedenis.csv`.\n\n"
                     "Blender Extensions, plek op zoekwoorden: wordt sinds 24 dec 2026 niet meer gemeten. "
                     "extensions.blender.org weert automaten in robots.txt. Oude cijfers: `meters/geschiedenis.csv`.",
             "reviews": "Blender Extensions, beoordelingen: worden sinds 24 dec 2026 niet meer gemeten en tellen niet mee in "
                        "de som (robots.txt). De laatste stand was 0 op 23 dec.",
             "downloads": "Blender Extensions vragen we niet meer zelf op (robots.txt). De hoofdchat kijkt in Chrome en zet "
                          "een regel `datum,getal` in `meters/blender-downloads.csv`, bijvoorbeeld `2026-12-25,1350`."}

# Bovenaan in de verschiltabel (sleutels uit geschiedenis.csv)
KOP = [
    ("Betaalde verkopen, alle winkels", "verkoop|totaal|betaald"),
    ("Omzet bruto USD, alle winkels", "verkoop|totaal|omzet"),
    ("Omzet BOOTH in yen (niet in de dollars hierboven)", "verkoop|totaal|yen"),
    ("Betaalde producten gratis weggegeven (codes, Gumroad)", "verkoop|Gumroad|gratis"),
    ("Blender gratis downloads", BLENDER_SLEUTEL),
    ("Printables downloads, alle modellen", "downloads|Printables|totaal"),
    ("Beoordelingen, alle winkels", "reviews|totaal|aantal"),
    ("BOOTH verlanglijst (hartjes), alle items", "reviews|BOOTH|totaal"),
    ("Printables 'dummy 13', plek", "zoek|Printables|dummy 13"),
]

# ------------------------------------------------------------------ hulp

METINGEN = []  # dict(groep, sleutel, onderwerp, waarde, label, bron, toel)
NU = dt.datetime.now(dt.timezone.utc)


def nl(t):
    try:
        from zoneinfo import ZoneInfo
        return t.astimezone(ZoneInfo("Europe/Amsterdam"))
    except Exception:  # noqa: BLE001  (geen tzdata op Windows: december is UTC+1)
        return t + dt.timedelta(hours=1)


DAGEN = ["ma", "di", "wo", "do", "vr", "za", "zo"]
MAANDEN = ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]


def datum_nl(t):
    return f"{DAGEN[t.weekday()]} {t.day} {MAANDEN[t.month - 1]} {t.year}, {t:%H:%M}"


def tijd():
    return nl(dt.datetime.now(dt.timezone.utc)).strftime("%H:%M")


def meet(groep, sleutel, onderwerp, waarde, label, bron, toel="", **extra):
    METINGEN.append(dict(groep=groep, sleutel=sleutel, onderwerp=onderwerp, waarde=waarde,
                         label=label, bron=bron, toel=toel, wanneer=tijd()) | extra)


def curl(url, koppen=(), data=None, pogingen=3):
    """Geeft (tekst, http-code). Print nooit het adres met koppen (daar kan een sleutel in zitten)."""
    code = "?"
    for p in range(pogingen):
        cmd = ["curl", "-sL", "--max-time", "40", "-A", UA, "-H", "Accept-Language: en-US,en", "-w", "\n%{http_code}"]
        for k in koppen:
            cmd += ["-H", k]
        if data is not None:
            cmd += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
        cmd.append(url)
        r = subprocess.run(cmd, input=data, capture_output=True, text=True, encoding="utf-8", errors="replace")
        body, _, code = r.stdout.rpartition("\n")
        if code == "200" and "Request was throttled" not in body:
            return body, code
        if code in ("401", "403", "404"):
            break
        time.sleep(4 * (p + 1))
    return None, code


def curl_json(url, koppen=(), data=None):
    body, code = curl(url, koppen, data)
    try:
        return (json.loads(body) if body else None), code
    except ValueError:
        return None, "geen json"


def onbekend(groep, sleutel, onderwerp, reden, bron):
    meet(groep, sleutel, onderwerp, None, "onbekend", bron, reden)


# ------------------------------------------------------------------ 1. verkoop

def product_van(naam):
    n = (naam or "").lower()
    if "click joints pro" in n:
        return "Click Joints Pro"
    if "click cuts" in n:
        return "Click Cuts"
    if "split pro" in n:
        return "Split Pro"
    return "overig"


def gumroad_verkopen():
    """Rijen (datum, product, cent, utm_source, terug) uit de API, of uit organisatie/meten/verkopen.csv."""
    sleutel = os.environ.get("GUMROAD_ACCESS_TOKEN", "").strip()
    if sleutel:
        rijen, pagina = {}, None  # per order-id één rij: pagina's kunnen overlappen
        for _ in range(40):
            q = "?" + urllib.parse.urlencode({"page_key": pagina}) if pagina else ""
            d, code = curl_json("https://api.gumroad.com/v2/sales" + q, (f"Authorization: Bearer {sleutel}",))
            if not isinstance(d, dict) or not d.get("success"):
                return None, f"Gumroad-API niet leesbaar ({code})"
            for s in d.get("sales") or []:
                terug = bool(s.get("refunded") or s.get("chargedback") or s.get("partially_refunded"))
                rijen[s.get("id") or ("zonder id", len(rijen))] = (
                    str(s.get("created_at", ""))[:10], product_van(s.get("product_name")),
                    int(s.get("price") or 0), re.sub(r"[^\w.-]", "", str(s.get("utm_source") or ""))[:40], terug)
            pagina = d.get("next_page_key")
            if not pagina:
                break
        return list(rijen.values()), "GEZIEN"
    pad = os.path.join(REPO, "organisatie", "meten", "verkopen.csv")
    if not os.path.exists(pad):
        return None, "geen GUMROAD_ACCESS_TOKEN en geen verkopen.csv"
    with open(pad, encoding="utf-8") as f:
        rijen = [(r["datum"], product_van(r["product"]), round(float(r["bedrag"] or 0) * 100),
                  r.get("utm_source", ""), r.get("terug") == "ja") for r in csv.DictReader(f)]
    return rijen, "GEZIEN, uit organisatie/meten/verkopen.csv (scorebord), geen sleutel in deze run"


def verkoop():
    bron = "https://api.gumroad.com/v2/sales"
    rijen, label = gumroad_verkopen()
    tot_n, tot_cent = 0, 0
    if rijen is None:
        for p in PRODUCTEN:
            onbekend("verkoop", f"verkoop|Gumroad|{p}", f"{p}, Gumroad betaald", label, bron)
    else:
        lab = "GEZIEN"
        toel = "" if label == "GEZIEN" else label.split(", ", 1)[1]
        for p in PRODUCTEN:
            betaald = [r for r in rijen if r[1] == p and r[2] > 0 and not r[4]]
            cent = sum(r[2] for r in betaald)
            tot_n += len(betaald)
            tot_cent += cent
            meet("verkoop", f"verkoop|Gumroad|{p}", f"{p}, Gumroad betaald (totaal ooit)", len(betaald), lab, bron,
                 f"${cent / 100:.2f} bruto" + (f"; {toel}" if toel else ""))
        gratis = [r for r in rijen if r[2] == 0 and r[1] in PRODUCTEN]
        meet("verkoop", "verkoop|Gumroad|gratis", "Gumroad: betaalde producten gratis weggegeven (codes)", len(gratis),
             lab, bron, toel)
        per_utm = {}
        for r in rijen:
            if r[1] in PRODUCTEN and r[2] > 0 and not r[4]:
                per_utm.setdefault((r[1], r[3] or "(geen utm)"), []).append(r[2])
        for (p, u), lijst in sorted(per_utm.items()):
            meet("verkoop", f"verkoop|utm|{p}|{u}", f"{p}, betaald via utm_source={u}", len(lijst), lab, bron,
                 f"${sum(lijst) / 100:.2f}")
        if not per_utm:
            meet("verkoop", "verkoop|utm|geen", "Betaald per utm_source", 0, lab, bron, "nog geen betaalde verkoop met of zonder utm")
    # Superhive: geen API; de verkoopmeldingen komen bij de hoofdchat binnen en staan in verkopen-superhive.csv
    pad = os.path.join(REPO, "organisatie", "meten", "verkopen-superhive.csv")
    sh_bron = SUPERHIVE["Click Joints Pro"]
    if os.path.exists(pad):
        with open(pad, encoding="utf-8") as f:
            sh = list(csv.DictReader(f))
        for p in ["Click Joints Pro", "Click Cuts"]:
            lijst = [float(r["opbrengst_usd"] or 0) for r in sh if product_van(r["product"]) == p]
            tot_n += len(lijst)
            tot_cent += round(sum(lijst) * 100)
            meet("verkoop", f"verkoop|Superhive|{p}", f"{p}, Superhive betaald (totaal ooit)", len(lijst), "GEZIEN", SUPERHIVE[p],
                 f"${sum(lijst):.2f} opbrengst; handmatig uit verkoopmeldingen (organisatie/meten/verkopen-superhive.csv)")
    else:
        onbekend("verkoop", "verkoop|Superhive|Click Joints Pro", "Superhive betaald", "geen API en geen verkopen-superhive.csv", sh_bron)
    # BOOTH: geen API; verkopen-booth.csv wordt met de hand bijgehouden, bedrag in yen (nooit bij de dollars)
    pad = os.path.join(REPO, "organisatie", "meten", "verkopen-booth.csv")
    booth = None
    if os.path.exists(pad):
        with open(pad, encoding="utf-8") as f:
            booth = [(product_van(r["product"]), int(r["bedrag_jpy"] or 0)) for r in csv.DictReader(f)]
    tot_yen = 0
    for p in ["Click Joints Pro", "Click Cuts"]:
        onbekend("verkoop", f"verkoop|itch.io|{p}", f"{p}, itch.io betaald",
                 "itch.io toont verkopen alleen ingelogd; geen ITCH_API_KEY als secret", ITCH[p])
        if booth is None:
            onbekend("verkoop", f"verkoop|BOOTH|{p}", f"{p}, BOOTH betaald",
                     "BOOTH heeft geen verkoop-API; alleen het hartjestal is openbaar (zie reviews)",
                     f"https://dortus.booth.pm/items/{BOOTH[p]}")
            continue
        yens = [yen for naam, yen in booth if naam == p]
        tot_n += len(yens)
        tot_yen += sum(yens)
        meet("verkoop", f"verkoop|BOOTH|{p}", f"{p}, BOOTH betaald (totaal ooit)", len(yens), "GEZIEN",
             f"https://dortus.booth.pm/items/{BOOTH[p]}",
             f"{sum(yens)} yen; met de hand bijgehouden (organisatie/meten/verkopen-booth.csv)")
    if rijen is not None:
        meet("verkoop", "verkoop|totaal|betaald", f"Betaald totaal ooit (Gumroad + Superhive{'' if booth is None else ' + BOOTH'})",
             tot_n, "GEZIEN", "som van de regels hierboven",
             "itch.io en BOOTH niet meegeteld (onbekend)" if booth is None else "itch.io niet meegeteld (onbekend)")
        meet("verkoop", "verkoop|totaal|omzet", "Omzet bruto USD totaal ooit (Gumroad + Superhive)",
             round(tot_cent / 100, 2), "GEZIEN", "som van de regels hierboven", "")
    if booth is not None:
        meet("verkoop", "verkoop|totaal|yen", "Omzet BOOTH in yen totaal ooit", tot_yen, "GEZIEN",
             "som van de regels hierboven", "niet omgerekend en niet in de omzet in USD")


# ------------------------------------------------------------------ 2. zoekplek

def plek_printables(term):
    q = {"query": "query($q:String!){ searchPrints2(query:$q, limit:100, offset:0){ totalCount items{ id user{ id } } } }",
         "variables": {"q": term}}
    url = "https://www.printables.com/search/models?q=" + urllib.parse.quote_plus(term)
    d, code = curl_json("https://api.printables.com/graphql/", data=json.dumps(q))
    time.sleep(2)
    try:
        s = d["data"]["searchPrints2"]
    except (TypeError, KeyError):
        return None, None, url, f"GraphQL niet leesbaar ({code})"
    for i, it in enumerate(s["items"], 1):
        if str((it.get("user") or {}).get("id")) == PRINTABLES_GEBRUIKER:
            return i, len(s["items"]), url, f"model {it['id']}, {s['totalCount']} uitslagen"
    return 0, len(s["items"]), url, f"{s['totalCount']} uitslagen"


def plek_gumroad(term):
    url = "https://gumroad.com/discover?query=" + urllib.parse.quote(term)
    lijst, van = [], 1
    while van <= 90:
        d, code = curl_json("https://gumroad.com/products/search?query=" + urllib.parse.quote(term) + f"&from={van}",
                            ("Accept: application/json",))
        if not isinstance(d, dict) or not d.get("products"):
            if d is None and not lijst:
                return None, None, url, f"Discover niet leesbaar ({code})"
            break
        lijst += [p.get("url", "") for p in d["products"]]
        van += len(d["products"])
    for i, u in enumerate(lijst, 1):
        if "duinhouwer8.gumroad.com" in u:
            return i, len(lijst), url, u.split("?")[0].rsplit("/", 1)[-1]
    return 0, len(lijst), url, ""


def zoekplek():
    for winkel, termen, f in (("Printables", ZOEK_PRINTABLES, plek_printables),
                              ("Gumroad Discover", ZOEK_GUMROAD, plek_gumroad)):
        for t in termen:
            plek, n, url, toel = f(t)
            sleutel = f"zoek|{winkel.split()[0]}|{t}"
            if plek is None:
                onbekend("zoek", sleutel, f"{winkel} '{t}'", toel, url)
            elif plek == 0:
                meet("zoek", sleutel, f"{winkel} '{t}'", f"niet in top {n}", "GEZIEN", url, toel)
            else:
                meet("zoek", sleutel, f"{winkel} '{t}'", plek, "GEZIEN", url, f"{toel}; van {n} bekeken".strip("; "))


# ------------------------------------------------------------------ 3 en 4. reviews en gratis downloads

def blender_met_de_hand():
    """Laatste getal van de Blender-downloads met zijn eigen datum. Vraagt niets op.

    Bron: blender-downloads.csv (met de hand) en de oude metingen in geschiedenis.csv; bij dezelfde dag wint de hand.
    Het getal gaat niet opnieuw naar geschiedenis.csv: een oud getal onder de datum van vandaag zou niet kloppen."""
    standen = {r["datum"]: (r["waarde"], "curl, uit geschiedenis.csv") for r in lees_geschiedenis()
               if r["sleutel"] == BLENDER_SLEUTEL and r["waarde"].isdigit()}
    fout = []
    if os.path.exists(BLENDER_HAND):
        with open(BLENDER_HAND, encoding="utf-8-sig", newline="") as f:
            for nr, rij in enumerate(csv.reader(f), 1):
                rij = [v.strip() for v in rij]
                if nr == 1 or not any(rij):
                    continue
                try:  # streng: "1,350" of "1.350" mag nooit als 1 geteld worden
                    datum, getal_ = rij
                    ok = re.fullmatch(r"[0-9]+", getal_) and re.fullmatch(r"\d{4}-\d\d-\d\d", datum) \
                        and dt.date.fromisoformat(datum) <= nl(NU).date()
                except ValueError:
                    ok = False
                if ok:
                    standen[datum] = (getal_, "met de hand gezien in Chrome")
                else:
                    fout.append(nr)
    let_op = f"LET OP: regel {', '.join(map(str, fout))} in blender-downloads.csv overgeslagen, schrijf datum,getal zoals " \
             "2026-12-25,1350" if fout else ""
    naam = "Click Joints (gratis), Blender Extensions"
    if not standen:
        onbekend("downloads", BLENDER_SLEUTEL, naam, "nog geen getal ingevuld. " + let_op, BLENDER_PAGINA)
        METINGEN[-1]["bewaar"] = False
        return
    dagen = sorted(standen)
    waarde, hoe = standen[dagen[-1]]
    sinds = f"{verschil(int(waarde), standen[dagen[-2]][0])} sinds {dagen[-2]}" if len(dagen) > 1 else "-"
    meet("downloads", BLENDER_SLEUTEL, naam, int(waarde), "GEZIEN", BLENDER_PAGINA, "; ".join(x for x in (hoe, let_op) if x),
         stand_van=dagen[-1], sinds=sinds, bewaar=False)
    METINGEN[-1]["wanneer"] = dagen[-1]


def reviews_en_downloads():
    tot = 0
    for naam, perma in GUMROAD.items():
        url = f"https://duinhouwer8.gumroad.com/l/{perma}"
        d, code = curl_json(url + ".json")
        if isinstance(d, dict) and isinstance(d.get("ratings"), dict):
            n = int(d["ratings"].get("count") or 0)
            tot += n
            meet("reviews", f"reviews|Gumroad|{naam}", f"{naam}, Gumroad", n, "GEZIEN", url,
                 f"gemiddeld {d['ratings'].get('average')}" if n else "")
        else:
            onbekend("reviews", f"reviews|Gumroad|{naam}", f"{naam}, Gumroad", f"productpagina niet leesbaar ({code})", url)
    for naam, url in ITCH.items():
        h, code = curl(url)
        if not h:
            onbekend("reviews", f"reviews|itch.io|{naam}", f"{naam}, itch.io", f"pagina niet leesbaar ({code})", url)
            continue
        m = re.search(r'"ratingCount"\s*:\s*"?(\d+)', h)
        n = int(m.group(1)) if m else 0  # zonder beoordelingen zet itch.io geen aggregateRating in de pagina
        tot += n
        meet("reviews", f"reviews|itch.io|{naam}", f"{naam}, itch.io", n, "GEZIEN", url)
    for naam, url in SUPERHIVE.items():
        h, code = curl(url)
        if not h:
            onbekend("reviews", f"reviews|Superhive|{naam}", f"{naam}, Superhive",
                     f"pagina niet leesbaar ({code}); Superhive weigert soms verkeer", url)
            continue
        m = re.search(r'"reviewCount"\s*:\s*"?(\d+)', h)
        n = int(m.group(1)) if m else 0
        tot += n
        s = re.sub(r"\s+", " ", re.sub("<[^>]+>", "|", h))
        k = re.search(r"\|\s*Sales\s*\|[| ]*([^|]{1,15})", s)
        meet("reviews", f"reviews|Superhive|{naam}", f"{naam}, Superhive", n, "GEZIEN", url,
             "verkoopklasse " + (k.group(1).strip() if k else "niet getoond (onder 10)"))
    booth_tot = 0
    for naam, nr in BOOTH.items():
        url = f"https://dortus.booth.pm/items/{nr}"
        d, code = curl_json(f"https://booth.pm/ja/items/{nr}.json")
        if isinstance(d, dict) and "wish_lists_count" in d:
            booth_tot += int(d["wish_lists_count"] or 0)
            meet("reviews", f"reviews|BOOTH|{naam}", f"{naam}, BOOTH hartjes", int(d["wish_lists_count"] or 0), "GEZIEN", url,
                 "BOOTH heeft geen beoordelingen; hartjes = verlanglijst")
        else:
            onbekend("reviews", f"reviews|BOOTH|{naam}", f"{naam}, BOOTH hartjes", f"item-json niet leesbaar ({code})", url)
    meet("reviews", "reviews|BOOTH|totaal", "BOOTH hartjes, alle items", booth_tot, "GEZIEN", "som hierboven")
    blender_met_de_hand()
    q = {"query": "query($u:ID!){ userModels(userId:$u, limit:100, ordering:\"-first_publish\"){ items{ id name downloadCount ratingCount } } }",
         "variables": {"u": PRINTABLES_GEBRUIKER}}
    d, code = curl_json("https://api.printables.com/graphql/", data=json.dumps(q))
    profiel = "https://www.printables.com/@ThijsDortus_" + PRINTABLES_GEBRUIKER + "/models"
    try:
        items = d["data"]["userModels"]["items"]
    except (TypeError, KeyError):
        onbekend("downloads", "downloads|Printables|totaal", "Printables, alle modellen", f"GraphQL niet leesbaar ({code})", profiel)
    else:
        for it in items:
            meet("downloads", f"downloads|Printables|{it['id']}", f"Printables: {it['name'][:60]}", it["downloadCount"],
                 "GEZIEN", f"https://www.printables.com/model/{it['id']}")
            tot += int(it.get("ratingCount") or 0)
        meet("downloads", "downloads|Printables|totaal", f"Printables, alle {len(items)} modellen samen",
             sum(i["downloadCount"] for i in items), "GEZIEN", profiel)
        meet("reviews", "reviews|Printables|totaal", "Printables, beoordelingen alle modellen",
             sum(int(i.get("ratingCount") or 0) for i in items), "GEZIEN", profiel)
    meet("reviews", "reviews|totaal|aantal", "Beoordelingen samen (Gumroad, itch.io, Superhive, Printables)",
         tot, "GEZIEN", "som van de regels hierboven")
    sleutel = os.environ.get("GUMROAD_ACCESS_TOKEN", "").strip()
    for naam in ("Click Joints (gratis)", "VRoid-printkit (gratis)"):
        url = f"https://duinhouwer8.gumroad.com/l/{GUMROAD[naam]}"
        if not sleutel:
            onbekend("downloads", f"downloads|Gumroad|{naam}", f"{naam}, Gumroad", "alleen met GUMROAD_ACCESS_TOKEN (workflow)", url)
            continue
        d, code = curl_json("https://api.gumroad.com/v2/products", (f"Authorization: Bearer {sleutel}",))
        p = [x for x in (d or {}).get("products", []) if x.get("custom_permalink") == GUMROAD[naam]
             or str(x.get("short_url", "")).endswith("/" + GUMROAD[naam])]
        if p:
            meet("downloads", f"downloads|Gumroad|{naam}", f"{naam}, Gumroad", p[0].get("sales_count"), "GEZIEN", url)
        else:
            onbekend("downloads", f"downloads|Gumroad|{naam}", f"{naam}, Gumroad", f"niet in de productlijst ({code})", url)


# ------------------------------------------------------------------ 5. Steam

def steam():
    onbekend("steam", "steam|Hats of the Fallen|verlanglijsten", "Hats of the Fallen, verlanglijsten",
             "handmatig: nog geen openbare Steam-pagina, en verlanglijsten kan alleen met STEAM_FINANCIAL_API_KEY "
             "(Financial API Group, ontbreekt)", "https://partner.steamgames.com/")


# ------------------------------------------------------------------ geschiedenis en stand

def lees_geschiedenis():
    if not os.path.exists(GESCHIEDENIS):
        return []
    with open(GESCHIEDENIS, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def getal(w):
    if isinstance(w, (int, float)) and not isinstance(w, bool):
        return w
    try:
        return float(w)
    except (TypeError, ValueError):
        return None


def verschil(nu, oud, plek=False):
    a, b = getal(nu), getal(oud)
    if a is None or b is None:
        if str(nu) == str(oud):
            return "0"
        if nu is not None and oud is not None and str(nu) != str(oud):
            return f"was {oud}"
        return ""
    d = round(a - b, 2)
    if d == 0:
        return "0"
    d = int(d) if d == int(d) else d
    if plek:  # lager is beter
        return f"{d:+} ({'beter' if d < 0 else 'slechter'})"
    return f"{d:+}"


def toon(w):
    if w is None:
        return "onbekend"
    if isinstance(w, float):
        return f"{w:.2f}"
    return str(w)


def schrijf(droog):
    vandaag = nl(NU).date().isoformat()
    alles = lees_geschiedenis()
    oud = [r for r in alles if r["datum"] != vandaag]
    blijft = [r for r in alles if r["datum"] == vandaag and r["sleutel"] == BLENDER_SLEUTEL]  # meten we niet opnieuw
    vorige_dag = max((r["datum"] for r in oud), default=None)
    vorige = {r["sleutel"]: r["waarde"] for r in oud if r["datum"] == vorige_dag}
    nieuw = [{"datum": vandaag, "sleutel": m["sleutel"], "waarde": toon(m["waarde"])} for m in METINGEN
             if m.get("bewaar", True)]
    nu = {m["sleutel"]: m for m in METINGEN}

    def vs(m):
        if "sinds" in m:
            return m["sinds"]
        o = vorige.get(m["sleutel"])
        if o is None or o == "onbekend" or m["waarde"] is None:
            return "nieuw" if o is None and vorige_dag else ""
        return verschil(m["waarde"], o, plek=m["groep"] == "zoek")

    r = [f"# Meters: stand van {vandaag}", "",
         f"Gemeten {datum_nl(nl(NU))} NL door `meters/meet.py` (workflow Meters, elke dag 06:30 NL). "
         f"Verschil tegen {vorige_dag or 'niets (eerste meting)'}. Uitleg per regel: `meters/LEESMIJ.md`.", "",
         "| Meter | Nu | Sinds vorige meting |", "|---|---|---|"]
    for titel, s in KOP:
        m = nu.get(s)
        if m:
            van = f" (stand van {m['stand_van']})" if "stand_van" in m else ""
            r.append(f"| {titel} | {toon(m['waarde'])}{van} | {vs(m) or '-'} |")
    namen = {"verkoop": "1. Verkoop per product per winkel", "zoek": "2. Plek in de winkels op zoekwoorden",
             "reviews": "3. Beoordelingen en hartjes per productpagina", "downloads": "4. Gratis downloads",
             "steam": "5. Steam"}
    for g, kop in namen.items():
        r += ["", f"## {kop}", "", "| Wat | Waarde | Verschil | Gemeten | Label | Bron | Toelichting |",
              "|---|---|---|---|---|---|---|"]
        for m in [m for m in METINGEN if m["groep"] == g]:
            w = toon(m["waarde"])
            if m["waarde"] is None:
                w = f"onbekend ({m['toel']})"
            toel = "" if m["waarde"] is None else m["toel"]
            r.append(f"| {m['onderwerp']} | {w} | {vs(m) or '-'} | {m['wanneer']} | {m['label']} | {m['bron']} | {toel} |")
        if g in NIET_MEER:
            r += ["", NIET_MEER[g]]
    r += ["", "Plek: 1 is bovenaan; lager is beter. GEZIEN = op het meetmoment zelf met curl gezien op de bron, of "
          "met de hand als dat erbij staat. "
          "onbekend = kon niet zonder sleutel of de pagina weigerde; de reden staat erbij.", ""]
    tekst = "\n".join(r).replace("—", ",")
    if droog:
        print(tekst)
        return
    with open(STAND, "w", encoding="utf-8", newline="\n") as f:
        f.write(tekst)
    with open(GESCHIEDENIS, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["datum", "sleutel", "waarde"], lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(oud, key=lambda x: x["datum"]) + blijft + nieuw)
    print(f"stand.md geschreven, {len(METINGEN)} metingen, verschil tegen {vorige_dag}")


def main():
    droog = "--droog" in sys.argv
    for stap in (verkoop, zoekplek, reviews_en_downloads, steam):
        try:
            stap()
        except Exception as e:  # noqa: BLE001  een kapotte bron mag de rest niet stoppen
            print(f"stap {stap.__name__} faalde: {type(e).__name__}: {e}", file=sys.stderr)
            meet("steam" if stap is steam else {"verkoop": "verkoop", "zoekplek": "zoek"}.get(stap.__name__, "downloads"),
                 f"fout|{stap.__name__}", f"stap {stap.__name__}", None, "onbekend", "-", f"fout in script: {type(e).__name__}")
    schrijf(droog)


if __name__ == "__main__":
    main()
