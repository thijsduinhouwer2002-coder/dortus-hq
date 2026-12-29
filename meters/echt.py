"""Hoeveel van het bezoek op dortus.com is echt? (E25, 24 dec 2026)

Amami zegt niet wie een bezoeker is. Dit script verdeelt de bezoekers van elke dag over vier bakken, met de regels
hieronder (REGELS), en geeft voor echte mensen een onderkant en een bovenkant. Wat niet te zeggen is, telt alleen in de
bovenkant mee. De bakken zijn een inschatting (GOK); de getallen waar ze op rusten zijn GEZIEN (Amami).

Schrijft:
- meters/land.csv   bezoekers per dag en per land: totaal, per bron (utm), per verwijzer en per pagina;
- meters/echt.csv   per dag de vier bakken, met de onderkant en de bovenkant;
- meters/echt.md    hetzelfde als leesbare tabel, met de regels erbij.
Nooit losse bezoekers in de repo: geen sessie-id, stad, scherm of tijdstip, en kleine landen heten samen "overig".

Draait in de workflow Bronnen, voor bronnen.py. Lokaal: python3 meters/echt.py --droog (schrijft niets; zonder sleutel
alleen de oude dagen uit land.csv). Toets: python3 meters/echt_test.py
"""
import csv
import datetime as dt
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
sys.path.insert(0, os.path.join(REPO, "organisatie", "controle"))
import check  # noqa: E402
import scorebord_amami as amami  # noqa: E402

LAND = os.path.join(HIER, "land.csv")
ECHT = os.path.join(HIER, "echt.csv")
MD = os.path.join(HIER, "echt.md")
SCOREBORD = os.path.join(REPO, "organisatie", "scorebord-data.csv")
LAND_KOP = ["datum", "soort", "naam", "land", "bezoekers"]
ECHT_KOP = ["datum", "bezoekers", "echt", "wij", "automaat", "onzeker", "echt_onder", "echt_boven", "methode"]

AUTOMAAT_LANDEN = ("CN", "HK", "SG")
VASTE_LANDEN = (*AUTOMAAT_LANDEN, "US", "NL", "JP", "KR")  # deze staan apart, de rest heet "overig"
# Verwijzers die niets bewijzen. Bing: 27 nov tot en met 22 dec liep "van bing.com" gelijk op met een Edge-versie die niet
# meer bestaat en met bezoek uit de VS. De andere openen wijzelf ook, of een automaat die links nakijkt.
GEEN_BEWIJS = ("geen", "bing.com", "gumroad.com", "shop.dortus.com", "github.com", "com.slack", "mail.google.com", "com.google.android.gm")
REGELS = (
    ("A1", "automaat", "Browser is de oude Edge (naam \"edge\"). Die versie is sinds 2021 uit dienst; de gewone Edge heet \"edge-chromium\"."),
    ("A2", "automaat", "Geen schermmaat, of 0x0, of 800x600 (de standaard van een browser zonder venster)."),
    ("W1", "wij", "Land is Nederland. Een echte Nederlander telt hier dus ook bij ons."),
    ("A3", "automaat", "China, Hongkong of Singapore, met Chrome op een computer, en nergens op geklikt."),
    ("O1", "onzeker", "China, Hongkong of Singapore, maar dan met een andere browser, een telefoon of een klik."),
    ("O2", "onzeker", "Verenigde Staten: echte Amerikanen, automaten die links nakijken en onze eigen servers zijn niet te scheiden."),
    ("O3", "onzeker", "Land onbekend."),
    ("E1", "echt", "Al het andere."),
)
BAK = {code: bak for code, bak, _ in REGELS}
DAGEN_PER_RUN = 2   # Amami wil 7 seconden tussen vragen; een dag kost hooguit 25 vragen
PER_BLADZIJDE = 200


# ---------------------------------------------------------------- de regels
def regel_van(s):
    """Code uit REGELS voor een sessie van Amami (country, browser, device, screen, events)."""
    land = str(s.get("country") or "").upper()
    browser = str(s.get("browser") or "").lower()
    scherm = str(s.get("screen") or "").lower().replace(" ", "")
    if browser == "edge":
        return "A1"
    if scherm in ("", "0x0", "800x600"):
        return "A2"
    if land == "NL":
        return "W1"
    if land in AUTOMAAT_LANDEN:
        computer = str(s.get("device") or "").lower() in ("laptop", "desktop")
        return "A3" if browser == "chrome" and computer and not heel(s.get("events")) else "O1"
    if land == "US":
        return "O2"
    return "E1" if land else "O3"


def bakken_sessies(sessies):
    b = dict.fromkeys(("echt", "wij", "automaat", "onzeker"), 0)
    for s in sessies:
        b[BAK[regel_van(s)]] += 1
    return b


def bakken_landen(landen):
    """Voor dagen waarvan alleen het land bekend is: grover, want browser en scherm hangen dan niet aan een bezoeker vast."""
    b = dict.fromkeys(("echt", "wij", "automaat", "onzeker"), 0)
    for land, n in landen.items():
        b["wij" if land == "NL" else "automaat" if land in AUTOMAAT_LANDEN
          else "onzeker" if land in ("US", "onbekend") else "echt"] += n
    return b


def met_grenzen(datum, bezoekers, b, bewezen, methode):
    """bewezen = bezoeken met een verwijzer die een mens nodig heeft. Dat tilt de onderkant op, nooit boven de bovenkant."""
    boven = b["echt"] + b["onzeker"]
    return dict(datum=datum, bezoekers=bezoekers, **b, echt_onder=min(boven, max(b["echt"], bewezen)),
                echt_boven=boven, methode=methode)


# ---------------------------------------------------------------- kleine hulpjes
def heel(w):
    try:
        return int(float(w or 0))
    except (TypeError, ValueError):
        return 0


def rijen_uit(antwoord):
    r = antwoord.get("data") if isinstance(antwoord, dict) else antwoord
    return [x for x in r if isinstance(x, dict)] if isinstance(r, list) else None


def naam_schoon(naam):
    """Een bezoeker kan zelf een utm of verwijzer verzinnen: wat niet op een gewone naam lijkt, komt niet in de repo."""
    naam = str(naam or "").strip().lower()
    if not re.fullmatch(r"[a-z0-9._-]{1,60}", naam) or re.search(r"\d{6}", naam) or any(p.search(naam) for _, p, _ in check.REGELS):
        return "(anders)"
    return naam


def groepeer(landen):
    uit = {}
    for land, n in landen.items():
        k = land if land in VASTE_LANDEN or land == "onbekend" else "overig"
        uit[k] = uit.get(k, 0) + n
    return uit


def lees(bestand):
    if not os.path.exists(bestand):
        return []
    with open(bestand, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def schrijf(bestand, kop, rijen):
    with open(bestand, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=kop, lineterminator="\n")
        w.writeheader()
        w.writerows(rijen)


def bewezen_bezoek(verwijzers):
    return sum(n for v, n in verwijzers.items() if v not in GEEN_BEWIJS)


def uit_scorebord(bestand=SCOREBORD):
    """({dag: bezoekers}, {dag: {verwijzer: bezoeken}}) uit de cijfers die scorebord.py bewaart.
    Een dag die daar niet (meer) in staat, bijvoorbeeld omdat het bestand ontbreekt, komt uit echt.csv: een gemeten
    dag mag nooit stil verdwijnen (D92, KeyError 2026-12-15 in een kopie zonder scorebord-data.csv)."""
    totaal, verwijzers = {}, {}
    for r in lees(bestand):
        if r["platform"] != "dortus.com":
            continue
        if r["product"] == "dortus.com" and r["maat"] == "bezoekers":
            totaal[r["datum"]] = heel(r["waarde"])
        elif r["product"].startswith("verwijzer "):
            verwijzers.setdefault(r["datum"], {})[r["product"][len("verwijzer "):]] = heel(r["waarde"])
    for r in lees(ECHT):
        if r["datum"] not in totaal and r["methode"] != "sessie":
            totaal[r["datum"]] = heel(r["bezoekers"])
            verwijzers.setdefault(r["datum"], {"(eerder gemeten)": heel(r["echt_onder"])})
    return totaal, verwijzers


# ---------------------------------------------------------------- meten
def per_land(vraag, land=None, soort="country"):
    """{naam: bezoekers} van metrics; None als Amami niet antwoordt."""
    params = {"type": soort, "limit": 500}
    if land:
        params["country"] = land
    rijen = rijen_uit(vraag("metrics", params))
    if rijen is None:
        return None
    uit = {}
    for r in rijen:
        n = heel(amami.getal_uit(r.get("y")))
        uit[str(r.get("x") or "")] = uit.get(str(r.get("x") or ""), 0) + n
    return uit


def haal_sessies(vraag):
    """Alle sessies van de dag, of None. Blijven in het geheugen; alleen de tellingen gaan naar de repo."""
    alle = {}
    for blad in range(1, 11):
        rijen = rijen_uit(vraag("sessions", {"page": blad, "pageSize": PER_BLADZIJDE}))
        if rijen is None or any("country" not in r or "browser" not in r for r in rijen):
            return None
        voor = len(alle)
        for r in rijen:
            alle[str(r.get("id") or f"zonder-{len(alle)}")] = r
        if len(rijen) < PER_BLADZIJDE or len(alle) == voor:
            break
    return list(alle.values())


def meet_dag(datum, vraag, noten):
    """(rijen voor land.csv, rij voor echt.csv) of None als deze dag niet te vertrouwen is."""
    landen = per_land(vraag)
    if landen is None:
        noten.append(f"{datum}: landen niet leesbaar, dag niet opgeslagen.")
        return None
    landen = {k.upper() if k else "onbekend": n for k, n in landen.items()}
    aanwezig = [x for x in VASTE_LANDEN if landen.get(x)]
    # Doet het landfilter wel iets? Zo niet, dan zou elk land de cijfers van iedereen krijgen.
    if aanwezig:
        proef = per_land(vraag, aanwezig[0])
        if proef is None or {k.upper() for k, n in proef.items() if n} != {aanwezig[0]}:
            noten.append(f"{datum}: Amami filtert niet op land, dag niet opgeslagen.")
            return None
    rijen = [dict(zip(LAND_KOP, (datum, "totaal", "site", k, n))) for k, n in sorted(groepeer(landen).items())]
    verwijzers = {}
    for soort, maat, naam_van in (("bron", "query", lambda q: naam_schoon(amami.utm_uit_query(q)) if amami.utm_uit_query(q) else ""),
                                  ("verwijzer", "referrer", lambda v: naam_schoon(amami.verwijzer_van(v)) if v else ""),
                                  ("pagina", "path", amami.pad_schoon)):
        som = {}  # (naam, land) -> aantal
        for land in (None, *aanwezig):
            cijfers = per_land(vraag, land, maat)
            if cijfers is None:
                noten.append(f"{datum}: {soort} per land niet leesbaar, dag niet opgeslagen.")
                return None
            for x, n in cijfers.items():
                naam = naam_van(x)
                if naam:
                    som[(naam, land)] = som.get((naam, land), 0) + n
        for naam in sorted({k[0] for k in som}):
            totaal = som.get((naam, None), 0)
            if soort == "verwijzer":
                verwijzers[naam] = totaal
            delen = {x: som[(naam, x)] for x in aanwezig if som.get((naam, x))}
            delen["overig"] = max(0, totaal - sum(delen.values()))
            rijen += [dict(zip(LAND_KOP, (datum, soort, naam, k, n))) for k, n in sorted(delen.items()) if n]
    sessies = haal_sessies(vraag)
    if sessies:
        return rijen, met_grenzen(datum, len(sessies), bakken_sessies(sessies), bewezen_bezoek(verwijzers), "sessie")
    if sessies is None:
        noten.append(f"{datum}: sessies niet leesbaar, alleen het land gebruikt.")
    return rijen, met_grenzen(datum, sum(landen.values()), bakken_landen(landen), bewezen_bezoek(verwijzers), "land")


def amami_klaar(noten):
    """(sleutel, website-id, module bronnen) of None met een noot erbij."""
    sleutel = os.environ.get("AMAMI_API_KEY", "").strip()
    if not sleutel:
        noten.append("Geen AMAMI_API_KEY: alleen de dagen die al in land.csv staan.")
        return None
    import bronnen
    site = bronnen.site_id()
    if not site:
        noten.append("Website-id niet gevonden op dortus.com, niets nieuws gemeten.")
        return None
    return sleutel, site, bronnen


def vraag_van(dag, klaar):
    """Functie die Amami iets vraagt over deze ene dag (Amsterdamse tijd)."""
    sleutel, site, bronnen = klaar
    begin = dt.datetime.combine(dag, dt.time(0), bronnen.TZ)
    eind = dt.datetime.combine(dag + dt.timedelta(days=1), dt.time(0), bronnen.TZ)
    bereik = {"startAt": int(begin.timestamp() * 1000), "endAt": int(eind.timestamp() * 1000) - 1}
    return lambda pad, p: amami.amami_get(f"/websites/{site}/{pad}", dict(bereik, **p), sleutel)


def meet(land_rijen, echt_rijen, noten, vandaag=None):
    """Vult de hele dagen aan die nog geen cijfers per pagina hebben, de oudste eerst."""
    toegang = amami_klaar(noten)
    if not toegang:
        return land_rijen, echt_rijen
    vandaag = vandaag or dt.datetime.now(toegang[2].TZ).date()
    klaar = {r["datum"] for r in land_rijen if r["soort"] == "pagina"}
    gedaan = 0
    for terug in range(amami.AMAMI_DAGEN, 0, -1):
        dag = vandaag - dt.timedelta(days=terug)
        d = dag.isoformat()
        if d in klaar:
            continue
        if gedaan == DAGEN_PER_RUN:
            break
        uit = meet_dag(d, vraag_van(dag, toegang), noten)
        if uit is None:  # Amami weigert: volgende run opnieuw, niet zes keer achter elkaar
            break
        gedaan += 1
        land_rijen = [r for r in land_rijen if r["datum"] != d] + uit[0]
        if uit[1]["methode"] == "sessie" or not any(r["datum"] == d and r["methode"] == "sessie" for r in echt_rijen):
            echt_rijen = [r for r in echt_rijen if r["datum"] != d] + [uit[1]]
    return land_rijen, echt_rijen


def meet_sessies(echt_rijen, noten, vandaag=None):
    """De vier bakken per sessie voor elke hele dag die Amami nog heeft. Kost een of twee vragen per dag, dus alle dagen in
    een run; de cijfers per pagina (tot 25 vragen per dag) blijven bij meet(). Zonder dit bleven de nieuwste dagen,
    die iedereen leest, dagenlang op de grove methode "land" staan (D92, run 51497854710)."""
    toegang = amami_klaar([])  # de noot staat er al door meet()
    if not toegang:
        return echt_rijen
    vandaag = vandaag or dt.datetime.now(toegang[2].TZ).date()
    klaar = {r["datum"] for r in echt_rijen if r["methode"] == "sessie"}
    for terug in range(amami.AMAMI_DAGEN, 0, -1):
        dag = vandaag - dt.timedelta(days=terug)
        d = dag.isoformat()
        if d in klaar:
            continue
        vraag = vraag_van(dag, toegang)
        sessies = haal_sessies(vraag)
        verwijzers = per_land(vraag, soort="referrer") if sessies else None
        if not sessies or verwijzers is None:
            noten.append(f"{d}: geen sessies van Amami gekregen, deze dag houdt de methode \"land\".")
            if sessies is None:  # Amami weigert: volgende run opnieuw
                break
            continue
        per = {}
        for x, n in verwijzers.items():
            if x:
                naam = naam_schoon(amami.verwijzer_van(x))
                per[naam] = per.get(naam, 0) + n
        echt_rijen = [r for r in echt_rijen if r["datum"] != d] + [
            met_grenzen(d, len(sessies), bakken_sessies(sessies), bewezen_bezoek(per), "sessie")]
    return echt_rijen


def oude_dagen(land_rijen, echt_rijen, totaal, verwijzers):
    """Dagen zonder sessies: opnieuw uitrekenen uit land.csv en de cijfers van het scorebord. Dag zonder land: alles onzeker."""
    vast = {r["datum"] for r in echt_rijen if r["methode"] == "sessie"}
    per_dag = {}
    for r in land_rijen:
        if r["soort"] == "totaal":
            per_dag.setdefault(r["datum"], {})[r["land"]] = heel(r["bezoekers"])
    uit = [r for r in echt_rijen if r["datum"] in vast]
    if not per_dag:
        return uit
    for d in sorted(set(per_dag) | {x for x in totaal if x >= min(per_dag)}):
        if d in vast:
            continue
        landen = dict(per_dag.get(d, {}))
        n = max(totaal.get(d, 0), sum(landen.values()))
        landen["onbekend"] = landen.get("onbekend", 0) + n - sum(landen.values())
        uit.append(met_grenzen(d, n, bakken_landen(landen), bewezen_bezoek(verwijzers.get(d, {})), "land" if d in per_dag else "geen land"))
    return sorted(uit, key=lambda r: r["datum"])


# ---------------------------------------------------------------- tonen
def som_van(echt_rijen, van, tot):
    z = [r for r in echt_rijen if van <= r["datum"] <= tot]
    return len(z), {k: sum(heel(r[k]) for r in z) for k in ("bezoekers", "echt_onder", "echt_boven", "wij", "automaat", "onzeker")}


def blok(echt_rijen, dagen=7):
    """Kort blok voor meters/bronnen.md."""
    z = sorted(echt_rijen, key=lambda r: r["datum"])[-dagen:]
    if not z:
        return []
    r = ["", "## Hoe echt is dit bezoek?", "",
         "Eigen bezoek en automaten zitten in alle bezoekcijfers op deze pagina. Schatting per dag, regels in `meters/echt.md`:", "",
         "| | " + " | ".join(x["datum"][5:] for x in z) + " |", "|---|" + "---|" * len(z),
         "| Alle bezoekers | " + " | ".join(str(x["bezoekers"]) for x in z) + " |",
         "| **Waarschijnlijk echt** | " + " | ".join(f"{x['echt_onder']} tot {x['echt_boven']}" for x in z) + " |"]
    for naam, k in (("Waarschijnlijk wij", "wij"), ("Waarschijnlijk automaat", "automaat"), ("Niet te zeggen (telt mee in de bovenkant)", "onzeker")):
        r.append(f"| {naam} | " + " | ".join(str(x[k]) for x in z) + " |")
    return r


def bron_tabel(land_rijen):
    """Per bron en verwijzer: hoeveel komt uit landen waar het bezoek waarschijnlijk echt is?"""
    per = {}
    for r in land_rijen:
        if r["soort"] in ("bron", "verwijzer", "pagina"):
            t = per.setdefault((r["soort"], r["naam"]), {})
            t[r["land"]] = t.get(r["land"], 0) + heel(r["bezoekers"])
    if not per:
        return ["", "Per bron en per pagina is er nog geen land. Dat begint bij de eerste run met de sleutel."]
    r = ["", "| Soort | Naam | Bezoekers | Uit gewone landen | VS | Nederland | China, Hongkong, Singapore |", "|---|---|---|---|---|---|---|"]
    for (soort, naam), t in sorted(per.items(), key=lambda x: (x[0][0], -sum(x[1].values()), x[0][1])):
        gewoon = sum(n for k, n in t.items() if k in ("JP", "KR", "overig"))
        r.append(f"| {soort} | {naam} | {sum(t.values())} | {gewoon} | {t.get('US', 0)} | {t.get('NL', 0)} | "
                 f"{sum(t.get(k, 0) for k in AUTOMAAT_LANDEN)} |")
    return r


def maak_md(land_rijen, echt_rijen, noten):
    r = ["# Hoe echt is het bezoek op dortus.com?", "",
         "Gemaakt door `meters/echt.py`. De aantallen komen van Amami (GEZIEN); de verdeling is een schatting (GOK) met de regels onderaan. "
         "De onderkant is geen harde ondergrens: een automaat kan ook uit een gewoon land komen.", "",
         "| Dag | Bezoekers | Waarschijnlijk echt | Waarschijnlijk wij | Automaat | Niet te zeggen | Methode |", "|---|---|---|---|---|---|---|"]
    for x in sorted(echt_rijen, key=lambda x: x["datum"], reverse=True):
        r.append(f"| {x['datum']} | {x['bezoekers']} | {x['echt_onder']} tot {x['echt_boven']} | {x['wij']} | {x['automaat']} | {x['onzeker']} | {x['methode']} |")
    r += ["", "Methode \"sessie\" kijkt per bezoeker naar land, browser, scherm en kliks. \"land\" is grover: oude dagen, alleen het land. "
          "\"geen land\": die dag is het land niet bewaard, dus bijna alles is onzeker.", "",
          "## De regels, van boven naar beneden", "", "| Regel | Bak | Wanneer |", "|---|---|---|"]
    r += [f"| {code} | {bak} | {wanneer} |" for code, bak, wanneer in REGELS]
    r += ["", "Bij \"land\" gelden alleen de landen: Nederland is wij; China, Hongkong en Singapore automaat; de VS en onbekend onzeker; de rest echt.",
          "Bezoek met een verwijzer tilt de onderkant op, behalve van: " + ", ".join(x for x in GEEN_BEWIJS if x != "geen") + ".",
          "", "## Land per bron en per pagina, alle gemeten dagen samen"]
    r += bron_tabel(land_rijen)
    if noten:
        r += ["", "## Noten", ""] + [f"- {n}" for n in noten]
    return "\n".join(r) + "\n"


def main():
    droog = "--droog" in sys.argv
    noten = []
    land_rijen, echt_rijen = meet(lees(LAND), lees(ECHT), noten)
    echt_rijen = meet_sessies(echt_rijen, noten)
    echt_rijen = oude_dagen(land_rijen, echt_rijen, *uit_scorebord())
    md = maak_md(land_rijen, echt_rijen, noten)
    if droog:
        sys.stdout.buffer.write(md.encode("utf-8"))
        return
    schrijf(LAND, LAND_KOP, sorted(land_rijen, key=lambda r: tuple(str(r[k]) for k in LAND_KOP[:4])))
    schrijf(ECHT, ECHT_KOP, echt_rijen)
    with open(MD, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    print(f"echt: {len(echt_rijen)} dagen, {len(noten)} noten")


if __name__ == "__main__":
    main()
