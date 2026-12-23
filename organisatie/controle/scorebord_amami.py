"""Bezoekcijfers van dortus.com uit Amami, voor scorebord.py. Vera, 16 nov 2026 (opdracht hoofdchat 20:35).

De sleutel komt alleen uit de omgeving (AMAMI_API_KEY, GitHub-secret) en wordt nooit geprint of
opgeslagen. API: Umami-compatibel, adres en paden uit het npm-pakket amami-analytics-mcp.
"""
import csv
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import check  # patronen voor persoonsgegevens en sleutels, zie pad_schoon

UA = "Mozilla/5.0 (Dortus scorebord; 1 keer per dag)"
AMAMI_API = "https://analytics.amami.dev/api"  # uit het npm-pakket amami-analytics-mcp (Umami-API)
AMAMI_DAGEN = 6
AMAMI_START = "2026-11-16"  # Amami staat sinds 16 nov ±20:30 op dortus.com; eerdere dagen zouden nullen geven
AMAMI_PAUZE = 7
# productpagina's op dortus.com; alles eronder telt bij dat product
# Meter 5 dec: /avatar (de zet, live 4 dec 22:47) en /click-cuts apart, stonden onder overig.
# Meter 21 dec: /avatar/free-kit en /click-joints/docs apart (meetgat 4); staan vóór /avatar en /click-joints, want de eerste passende regel telt.
# M51 23 dec: /click-bind, /ja en /ko apart, stonden onder overig. Oude dagen worden niet opnieuw gehaald (daar staat "?").
# Meter 8 dec: /tools/split (gratis knipper, trechter naar Split Pro, voorrang Verspreider) apart, stond onder overig.
PAGINAS = {"/avatar/free-kit": "free-kit", "/click-joints/docs": "docs", "/click-joints": "Click Joints", "/avatar": "Avatar", "/click-cuts": "Click Cuts", "/tools/split": "Knipper", "/ebb": "Ebb", "/rollwright": "Rollwright", "/bison-flex": "Bison & Flex", "/tt": "TikTok-adres", "/yt": "YouTube-adres", "/click-bind": "Click Bind", "/ja": "Japans", "/ko": "Koreaans"}


# Bezoekcijfers dortus.com: (datum, product, maat, waarde); datum is de bezoekdag, niet de meetdag
BEZOEK = []
BEZOEK_DAGEN = set()
VANDAAG_TOT_NU = {}  # alleen in scorebord.md, niet in de csv: de dag is nog niet om


def amami_get(pad, params, sleutel):
    url = f"{AMAMI_API}{pad}?{urllib.parse.urlencode(params)}"
    koppen = [{"Authorization": f"Bearer {sleutel}"}, {"x-umami-api-key": sleutel}]  # docs noemen beide
    code, k = None, 0
    for p in range(4):
        time.sleep(AMAMI_PAUZE)
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", **koppen[k]})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            code = e.code
            if code == 401 and k == 0:
                k = 1  # andere kop proberen
                continue
            if code in (401, 403, 404):
                break
            time.sleep(15 * (p + 1) if code == 429 else 3)
        except Exception as e:  # noqa: BLE001
            code = type(e).__name__
            time.sleep(3)
    # de sleutel zit in de kop, niet in de url, dus deze regel lekt hem niet
    print(f"  Amami niet gelukt: {pad.split('/')[-1]} ({code})", file=sys.stderr)
    return None


def getal_uit(v):
    """Umami geeft soms 5 en soms {"value": 5, "prev": 3}."""
    if isinstance(v, dict):
        v = v.get("value")
    return v if isinstance(v, (int, float)) else None


def pagina_van(pad):
    pad = (pad or "").split("?")[0].split("#")[0]
    pad = re.sub(r"/index\.html?$", "/", pad).rstrip("/") or "/"
    if pad == "/":
        return "voorpagina"
    for begin, naam in PAGINAS.items():
        if pad == begin or pad.startswith(begin + "/"):
            return naam
    return "overig"


def met_alle_paginas(al, geschiedenis, nieuw="free-kit"):
    """Gemeten dagen min de dagen zonder regel voor de nieuwste PAGINAS-groep: die worden opnieuw gehaald."""
    met = {r["datum"] for r in geschiedenis
           if r["platform"] == "dortus.com" and r["product"] == nieuw and r["maat"] == "pagina"}
    return {d for d in al if d in met}


def verwijzer_van(x):
    """Umami-referrer (domein of adres) naar een korte host, zonder pad of query. Leeg is direct."""
    x = (x or "").strip().lower()
    if not x:
        return "direct"
    x = re.sub(r"^[a-z]+://", "", x).split("/")[0].split("?")[0].split("#")[0].split("@")[-1].split(":")[0]
    x = re.sub(r"^(www|m|l|lm|out)\.", "", x)
    return x or "direct"


def verwijzer_rijen(d, vrijen):
    """Bezoeken per verwijzende host; altijd minstens één regel ("verwijzer geen" 0) zodat de dag als gemeten telt."""
    per_v = {}
    for r in vrijen:
        if isinstance(r, dict) and getal_uit(r.get("y")) is not None:
            h = verwijzer_van(r.get("x"))
            per_v[h] = per_v.get(h, 0) + int(getal_uit(r.get("y")))
    if not per_v:
        per_v = {"geen": 0}
    return [(d, f"verwijzer {h}", "bezoeken", n) for h, n in sorted(per_v.items())]


def dortus_bezoek(al_gemeten, haal, noten, zonder_verw=()):
    """zonder_verw: dagen die al gemeten zijn maar nog geen verwijzers hebben; daarvan alleen de verwijzers halen."""
    sleutel = os.environ.get("AMAMI_API_KEY", "").strip()
    if not sleutel:
        noten.append("dortus.com: geen AMAMI_API_KEY in de omgeving, bezoekcijfers overgeslagen.")
        return
    html = haal("https://dortus.com/", json_=False) or ""
    m = re.search(r'data-website-id="([0-9a-f-]{36})"', html)
    if not m:
        noten.append("dortus.com: geen Amami website-id in de html gevonden.")
        return
    site = m.group(1)
    from zoneinfo import ZoneInfo
    tz = ZoneInfo("Europe/Amsterdam")
    vandaag = dt.datetime.now(tz).date()
    for terug in range(AMAMI_DAGEN, -1, -1):
        dag = vandaag - dt.timedelta(days=terug)
        if dag.isoformat() in al_gemeten or dag.isoformat() < AMAMI_START:
            continue
        begin = dt.datetime.combine(dag, dt.time(0), tz)
        eind = min(dt.datetime.combine(dag + dt.timedelta(days=1), dt.time(0), tz), dt.datetime.now(tz))
        bereik = {"startAt": int(begin.timestamp() * 1000), "endAt": int(eind.timestamp() * 1000) - 1}
        if dag.isoformat() in zonder_verw:  # oude cijfers blijven staan, alleen verwijzers erbij
            verw = amami_get(f"/websites/{site}/metrics", dict(bereik, type="referrer", limit=50), sleutel)
            vrijen = verw.get("data", []) if isinstance(verw, dict) else verw
            if isinstance(vrijen, list):
                BEZOEK.extend(verwijzer_rijen(dag.isoformat(), vrijen))
            continue
        doel = BEZOEK if terug > 0 else None
        stats = amami_get(f"/websites/{site}/stats", bereik, sleutel)
        if not isinstance(stats, dict):
            noten.append(f"dortus.com: bezoekcijfers van {dag} niet leesbaar.")
            continue
        metr = amami_get(f"/websites/{site}/metrics", dict(bereik, type="path", limit=500), sleutel)
        rijen = metr.get("data", []) if isinstance(metr, dict) else metr
        if not isinstance(rijen, list):
            noten.append(f"dortus.com: cijfers per pagina van {dag} niet leesbaar, alleen het totaal.")
            rijen = []
        verw = amami_get(f"/websites/{site}/metrics", dict(bereik, type="referrer", limit=50), sleutel)
        vrijen = verw.get("data", []) if isinstance(verw, dict) else verw
        d = dag.isoformat()
        uit = []
        for maat in ("visitors", "visits", "pageviews"):
            w = getal_uit(stats.get(maat))
            if w is not None:
                uit.append((d, "dortus.com", {"visitors": "bezoekers", "visits": "bezoeken", "pageviews": "weergaven"}[maat], int(w)))
        per = {}
        for r in rijen:
            if isinstance(r, dict) and getal_uit(r.get("y")) is not None:
                naam = pagina_van(r.get("x"))
                per[naam] = per.get(naam, 0) + int(getal_uit(r.get("y")))
        if metr is not None:
            for naam in ["voorpagina", *PAGINAS.values(), "overig"]:
                uit.append((d, naam, "pagina", per.get(naam, 0)))
        if isinstance(vrijen, list):  # herkomst van bezoeken: per verwijzende site (Meter, 24 nov)
            uit.extend(verwijzer_rijen(d, vrijen))
        elif verw is None:
            noten.append(f"dortus.com: verwijzers van {dag} niet leesbaar.")
        if doel is None:  # vandaag: alleen tonen
            VANDAAG_TOT_NU.update({(p, m): w for _, p, m, w in uit})
            VANDAAG_TOT_NU["tijd"] = f"{dag} tot {eind:%H:%M}"
            continue
        if not any(m == "bezoekers" for _, _, m, _ in uit):
            noten.append(f"dortus.com: geen bezoekersgetal voor {dag} in het antwoord, dag niet opgeslagen.")
            continue
        doel.extend(uit)
        BEZOEK_DAGEN.add(d)



def tekst(w):
    return "?" if w in (None, "") else str(w)


def verwijzer_tabel(alles):
    """Waar bezoekers van dortus.com vandaan komen, per dag (Umami-referrer)."""
    rijen = [r for r in alles if r["platform"] == "dortus.com" and str(r["product"]).startswith("verwijzer ")]
    per = {}
    for r in rijen:
        per.setdefault(r["datum"], []).append((r["product"][len("verwijzer "):], r["waarde"]))
    vandaag = [(k[0][len("verwijzer "):], w) for k, w in VANDAAG_TOT_NU.items()
               if isinstance(k, tuple) and str(k[0]).startswith("verwijzer ")]
    if not per and not vandaag:
        return []
    def cel(lijst):
        lijst = sorted(lijst, key=lambda t: (-int(t[1] or 0), t[0]))
        return ", ".join(f"{h} {w}" for h, w in lijst) or "geen"
    regels = ["", "## Herkomst bezoeken dortus.com (Amami, verwijzende site per dag)", "",
              "Per dag het aantal bezoeken per verwijzende site (Umami-metrics type referrer). \"direct\" is zonder "
              "verwijzer: getypt, een bladwijzer of een app die niets doorgeeft (YouTube- en TikTok-apps doen dat vaak).", "",
              "| Dag | Bezoeken per verwijzer |", "|---|---|"]
    if vandaag:
        regels.append(f"| {VANDAAG_TOT_NU.get('tijd', 'vandaag')} (nog niet om) | {cel(vandaag)} |")
    for d in sorted(per, reverse=True)[:14]:
        regels.append(f"| {d} | {cel(per[d])} |")
    return regels


def bezoek_tabel(alles):
    rijen = [r for r in alles if r["platform"] == "dortus.com"]
    kop = ["", "## Bezoekers dortus.com (Amami, per dag, Amsterdamse tijd)", ""]
    if not rijen and not VANDAAG_TOT_NU:
        return kop + ["Nog geen cijfers. Ze komen zodra de workflow met AMAMI_API_KEY heeft gedraaid "
                      f"(eerste hele dag: {AMAMI_START}, Amami staat er sinds ±20:30)."]
    cel = {(r["datum"], r["product"], r["maat"]): r["waarde"] for r in rijen}
    dagen = sorted({r["datum"] for r in rijen}, reverse=True)[:14]
    kolommen = ["voorpagina", *PAGINAS.values(), "overig"]
    regels = kop + [
        "Bezoekers, bezoeken en weergaven gelden voor de hele site. Per pagina: het getal dat Amami per pad geeft "
        "(Umami-metrics), opgeteld per product inclusief subpagina's. Amami bewaart cijfers 7 dagen; "
        "oudere dagen staan alleen hier en in de csv. Click Bind, Japans en Koreaans staan sinds 23 dec apart; "
        "daarvoor telden ze mee bij overig. Per losse pagina: `organisatie/meten/paginas.csv`.",
        "",
        "| Dag | Bezoekers | Bezoeken | Weergaven | " + " | ".join(kolommen) + " |",
        "|---|---|---|---|" + "---|" * len(kolommen),
    ]
    if VANDAAG_TOT_NU:
        v = VANDAAG_TOT_NU
        totaal = [tekst(v.get(("dortus.com", m))) for m in ("bezoekers", "bezoeken", "weergaven")]
        per = [tekst(v.get((k, "pagina"))) for k in kolommen]
        regels.append(f"| {v['tijd']} (nog niet om, niet in de csv) | " + " | ".join(totaal + per) + " |")
    for d in dagen:
        totaal = [tekst(cel.get((d, "dortus.com", m))) for m in ("bezoekers", "bezoeken", "weergaven")]
        per = [tekst(cel.get((d, k, "pagina"))) for k in kolommen]
        regels.append(f"| {d} | " + " | ".join(totaal + per) + " |")
    return regels



# Detail per bezoek (hoofdchat 28 nov, vraag Thijs "kan je niet zien waar ze vandaan komen?"):
# land, apparaat, browser en kliks op winkelknoppen (data-umami-event, dortus PR #132), alleen gisteren en vandaag.
DETAIL = {}
DETAIL_SOORTEN = (("country", "Land"), ("device", "Apparaat"), ("browser", "Browser"), ("event", "Kliks op knoppen"))


def dortus_detail(haal, noten):
    sleutel = os.environ.get("AMAMI_API_KEY", "").strip()
    if not sleutel:
        return
    html = haal("https://dortus.com/", json_=False) or ""
    m = re.search(r'data-website-id="([0-9a-f-]{36})"', html)
    if not m:
        return
    site = m.group(1)
    from zoneinfo import ZoneInfo
    tz = ZoneInfo("Europe/Amsterdam")
    nu = dt.datetime.now(tz)
    for naam, begin in (("gisteren", dt.datetime.combine(nu.date() - dt.timedelta(days=1), dt.time(0), tz)),
                        ("vandaag tot " + nu.strftime("%H:%M"), dt.datetime.combine(nu.date(), dt.time(0), tz))):
        eind = min(begin + dt.timedelta(days=1), nu)
        bereik = {"startAt": int(begin.timestamp() * 1000), "endAt": int(eind.timestamp() * 1000) - 1}
        for soort, _ in DETAIL_SOORTEN:
            r = amami_get(f"/websites/{site}/metrics", dict(bereik, type=soort, limit=20), sleutel)
            rijen = r.get("data", []) if isinstance(r, dict) else r
            if not isinstance(rijen, list):
                noten.append(f"dortus.com: detail {soort} ({naam}) niet leesbaar.")
                continue
            DETAIL[(naam, soort)] = [(str(x.get("x") or "onbekend"), int(getal_uit(x.get("y")) or 0))
                                     for x in rijen if isinstance(x, dict)]


def detail_tabel():
    if not DETAIL:
        return []
    dagen = list(dict.fromkeys(k[0] for k in DETAIL))
    regels = ["", "## Wie bezoekt dortus.com (Amami: land, apparaat, browser, kliks op winkelknoppen)", "",
              "Kliks tellen pas sinds de knoppen een data-umami-event hebben (dortus PR #132). "
              "Geen kliks naar Gumroad bij wel bezoek: het lek zit op de site. Wel kliks, geen verkoop: op Gumroad.", "",
              "| Wat | " + " | ".join(dagen) + " |", "|---|" + "---|" * len(dagen)]
    for soort, label in DETAIL_SOORTEN:
        cellen = []
        for d in dagen:
            lijst = sorted(DETAIL.get((d, soort), []), key=lambda t: -t[1])
            cellen.append(", ".join(f"{x} {n}" for x, n in lijst[:8]) or "geen")
        regels.append(f"| {label} | " + " | ".join(cellen) + " |")
    return regels


# Trechter per bron (Meter, issue #814, 4 dec): per dag de bezoeken per utm_source (Umami-metrics type query)
# en de kliks op koop-gumroad-pro per plek (event-data, eigenschap plek). Amami bewaart 7 dagen.
TRECHTER = {}  # (dag, "utm"|"plek") -> [(waarde, aantal)]
TRECHTER_START = "2026-12-01"
KOOP_EVENTS = {"koop-gumroad-pro": "", "koop-gumroad-studio": "studio:"}  # event -> voorvoegsel in de plek-cel


def utm_uit_query(q):
    """Telt per utm_source uit een querystring zoals 'utm_source=blender&utm_medium=addon-prefs'."""
    d = urllib.parse.parse_qs(str(q).lstrip("?"))
    return (d.get("utm_source") or [""])[0].strip().lower()


def dortus_trechter(haal, noten):
    sleutel = os.environ.get("AMAMI_API_KEY", "").strip()
    if not sleutel:
        return
    html = haal("https://dortus.com/", json_=False) or ""
    m = re.search(r'data-website-id="([0-9a-f-]{36})"', html)
    if not m:
        return
    site = m.group(1)
    from zoneinfo import ZoneInfo
    tz = ZoneInfo("Europe/Amsterdam")
    nu = dt.datetime.now(tz)
    dag = max(dt.date.fromisoformat(TRECHTER_START), nu.date() - dt.timedelta(days=AMAMI_DAGEN))
    while dag <= nu.date():
        begin = dt.datetime.combine(dag, dt.time(0), tz)
        eind = min(begin + dt.timedelta(days=1), nu)
        bereik = {"startAt": int(begin.timestamp() * 1000), "endAt": int(eind.timestamp() * 1000) - 1}
        naam = dag.isoformat() + ("" if eind < nu else " tot " + nu.strftime("%H:%M"))
        r = amami_get(f"/websites/{site}/metrics", dict(bereik, type="query", limit=100), sleutel)
        rijen = r.get("data", []) if isinstance(r, dict) else r
        if isinstance(rijen, list):
            tel = {}
            for x in rijen:
                if isinstance(x, dict):
                    bron = utm_uit_query(x.get("x") or "") or "zonder utm"
                    tel[bron] = tel.get(bron, 0) + int(getal_uit(x.get("y")) or 0)
            TRECHTER[(naam, "utm")] = sorted(tel.items(), key=lambda t: -t[1])
        else:
            noten.append(f"dortus.com: utm per dag ({naam}) niet leesbaar.")
        # Meter 21 dec (meetgat 8): ook koop-gumroad-studio per plek, in dezelfde cel met "studio:" ervoor
        plek, gelezen = [], False
        for ev in KOOP_EVENTS:
            r = amami_get(f"/websites/{site}/event-data/values",
                          dict(bereik, eventName=ev, event=ev, propertyName="plek"), sleutel)
            rijen = r.get("data", []) if isinstance(r, dict) else r
            if isinstance(rijen, list):
                gelezen = True
                plek += plek_rijen(rijen, KOOP_EVENTS[ev])
            else:
                noten.append(f"dortus.com: kliks {ev} per plek ({naam}) niet leesbaar.")
        if gelezen:
            TRECHTER[(naam, "plek")] = plek
        dag += dt.timedelta(days=1)


def plek_rijen(rijen, voor=""):
    """Umami event-data/values naar [(plek, kliks)]; voor = "studio:" voor koop-gumroad-studio."""
    return [(voor + str(x.get("value") or x.get("x") or "onbekend"), int(getal_uit(x.get("total", x.get("y"))) or 0))
            for x in rijen if isinstance(x, dict)]


def trechter_tabel():
    if not TRECHTER:
        return []
    dagen = list(dict.fromkeys(k[0] for k in TRECHTER))
    regels = ["", "## Trechter per bron op dortus.com (Amami: bezoeken per utm_source, kliks op koop-gumroad-pro en -studio per plek)", "",
              "Bezoeken per utm_source uit Umami-metrics type query (alleen paginabezoeken met een querystring; "
              "\"zonder utm\" is een querystring zonder utm_source). Kliks per plek uit event-data, eigenschap plek; "
              "\"studio:\" ervoor is een klik op koop-gumroad-studio (sinds 21 dec), anders koop-gumroad-pro.", "",
              "| Dag | Bezoeken per utm_source | Kliks koop-gumroad-pro en -studio per plek |", "|---|---|---|"]
    for d in dagen:
        cel = [", ".join(f"{x} {n}" for x, n in TRECHTER.get((d, s), [])) or ("niet leesbaar" if (d, s) not in TRECHTER else "geen")
               for s in ("utm", "plek")]
        regels.append(f"| {d} | {cel[0]} | {cel[1]} |")
    return regels


# Per losse pagina per dag (M51, 23 dec): alleen tellingen per pad, alleen hele dagen, in organisatie/meten/paginas.csv.
# Umami geeft bezoekers, bezoeken en weergaven per pad in één verzoek (metrics/expanded, bron: umami-software/umami).
PAGINAS_CSV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "meten", "paginas.csv")
PAGINA_KOLOMMEN = ["datum", "pad", "bezoekers", "bezoeken", "weergaven"]


def pad_schoon(pad):
    """Pad zonder query, zoals pagina_van. De 404-pagina telt ook mee, dus een bezoeker kan zelf een pad verzinnen:
    alles wat niet op een gewoon pad van onze site lijkt, telt mee als "(anders)" en komt niet letterlijk in de repo."""
    pad = (pad or "").split("?")[0].split("#")[0]
    pad = re.sub(r"/index\.html?$", "/", pad).rstrip("/") or "/"
    if not re.fullmatch(r"/[a-z0-9/._-]{0,120}", pad) or re.search(r"\d{6}|[a-z0-9_.]{25}", pad) \
            or any(patroon.search(pad) for _, patroon, _ in check.REGELS):
        return "(anders)"
    return pad


def pagina_rijen(d, rijen):
    """Antwoord van metrics/expanded (name, visitors, visits, pageviews) of metrics (x, y = bezoekers) naar csv-rijen.
    Wat Amami niet geeft blijft leeg. Altijd minstens één regel, zodat de dag als gemeten telt."""
    per = {}
    for r in rijen:
        if not isinstance(r, dict):
            continue
        tel = [getal_uit(r.get(k)) if "name" in r else None for k in ("visitors", "visits", "pageviews")]
        if "name" not in r:
            tel[0] = getal_uit(r.get("y"))
        else:  # Umami geeft grote getallen soms als tekst
            tel = [int(r[k]) if t is None and str(r.get(k, "")).isdigit() else t
                   for k, t in zip(("visitors", "visits", "pageviews"), tel)]
        if all(t is None for t in tel):
            continue
        pad = pad_schoon(r.get("name", r.get("x")))
        oud = per.get(pad, [None] * 3)
        per[pad] = [o if t is None else int(t) + (o or 0) for o, t in zip(oud, tel)]
    if not per:
        # rijen die we niet begrijpen zijn geen nul bezoek
        return [] if rijen else [dict(zip(PAGINA_KOLOMMEN, (d, "(geen)", 0, 0, 0)))]
    return [dict(zip(PAGINA_KOLOMMEN, (d, pad, *("" if t is None else t for t in tel)))) for pad, tel in sorted(per.items())]


def lees_paginas(bestand=PAGINAS_CSV):
    if not os.path.exists(bestand):
        return []
    with open(bestand, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def dortus_paginas(haal, noten, bestand=PAGINAS_CSV, droog=False):
    """Vult de hele dagen aan die nog niet in paginas.csv staan, zolang Amami ze heeft. Bestaande regels blijven staan."""
    sleutel = os.environ.get("AMAMI_API_KEY", "").strip()
    if not sleutel:
        return []
    m = re.search(r'data-website-id="([0-9a-f-]{36})"', haal("https://dortus.com/", json_=False) or "")
    if not m:
        return []
    from zoneinfo import ZoneInfo
    tz = ZoneInfo("Europe/Amsterdam")
    vandaag = dt.datetime.now(tz).date()
    oud = lees_paginas(bestand)
    al = {r["datum"] for r in oud}
    nieuw, uitgebreid = [], True
    for terug in range(AMAMI_DAGEN, 0, -1):
        dag = vandaag - dt.timedelta(days=terug)
        d = dag.isoformat()
        if d in al or d < AMAMI_START:
            continue
        begin = dt.datetime.combine(dag, dt.time(0), tz)
        eind = dt.datetime.combine(dag + dt.timedelta(days=1), dt.time(0), tz)
        vraag = {"startAt": int(begin.timestamp() * 1000), "endAt": int(eind.timestamp() * 1000) - 1, "type": "path", "limit": 500}
        uit = []
        for soort in (("metrics/expanded", "metrics") if uitgebreid else ("metrics",)):
            r = amami_get(f"/websites/{m.group(1)}/{soort}", vraag, sleutel)
            rijen = r.get("data") if isinstance(r, dict) else r
            uit = pagina_rijen(d, rijen) if isinstance(rijen, list) else []
            if uit:
                break
            if soort != "metrics":  # niet elke dag opnieuw proberen: de workflow heeft 15 minuten
                uitgebreid = False
                noten.append("dortus.com: bezoeken en weergaven per losse pagina niet leesbaar, alleen bezoekers.")
        if not uit:  # Amami weigert: volgende run opnieuw
            noten.append(f"dortus.com: losse pagina's van {d} niet leesbaar, dag niet opgeslagen.")
            break
        nieuw += uit
    if nieuw and not droog:
        with open(bestand, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=PAGINA_KOLOMMEN, lineterminator="\n")
            w.writeheader()
            w.writerows(sorted(oud + nieuw, key=lambda r: (r["datum"], r["pad"])))
    return nieuw
