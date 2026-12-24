"""Vaste, korte tabel "nieuwe gratis pagina's" (D92, 24 dec 2026): meters/nieuwe-paginas.md.

Per pagina: bezoek, gebruik van het hulpje, klik naar gratis, klik naar Pro of de productpagina. Alleen hele dagen sinds
START. Een vak is leeg zolang het cijfer niet gemeten is; "n.v.t." als die knop niet op de pagina staat.
Bezoek komt uit organisatie/meten/paginas.csv (Scorebord, 's ochtends). Gebruik komt uit events die alleen op die pagina
bestaan. De andere kliks bestaan op meer pagina's: daarvan vraagt bronnen.py de eigenschap "pagina" op bij Amami.
Eigen bezoek en automaten zitten erin. Een pagina erbij: regel in PAGINAS. Toets: python3 meters/nieuwe_paginas_test.py
"""
import csv
import datetime as dt
import os

HIER = os.path.dirname(os.path.abspath(__file__))
BEZOEK = os.path.join(os.path.dirname(HIER), "organisatie", "meten", "paginas.csv")
MD = os.path.join(HIER, "nieuwe-paginas.md")
START = "2026-12-24"
KOOP = ("koop-gumroad-pro", "koop-gumroad-studio")
# pad: (naam bij data-umami-event-pagina, events voor gebruik, events naar gratis, events naar Pro of productpagina)
PAGINAS = {
    "/tools/maze-puzzle-box": ("tools-maze-puzzle-box", ("mazepuzzlebox-download",), (), ("naar-click-joints",)),
    "/click-bind/bone-heat-check": ("bone-heat-check", ("bone-heat-check-klaar", "bone-heat-check-proef"), (), ("naar-click-bind",)),
    "/click-joints/try": ("click-joints-try", ("proef-start",), ("naar-gratis",), (*KOOP, "naar-click-joints")),
    "/click-joints/joint-check": ("joint-check", ("gewrichten-check-klaar",), ("naar-gratis",), ("naar-click-joints",)),
    "/click-bind/help": ("click-bind-help", (), (), ("naar-click-bind",)),
}
GEDEELD = sorted({ev for _, _, gratis, pro in PAGINAS.values() for ev in (*gratis, *pro)})


def sleutel(dag, event, naam):
    return dag, "knop:" + event, "kliks pagina " + naam


def meet_dag(rijen, noten, dag, tel, oud, vandaag, haal):
    """Zet van elk gedeeld event de kliks per pagina in rijen. tel = {event: kliks} van die dag; haal(event) geeft de rijen
    van Amami (event-data/values, eigenschap pagina). Bij 0 kliks is er niets te vragen, en een oude dag die al
    gemeten is wordt overgeslagen: elke vraag kost 7 seconden."""
    if dag < START:
        return
    namen = [p[0] for p in PAGINAS.values()]
    oude_dag = dag < (vandaag - dt.timedelta(days=1)).isoformat()
    for ev in GEDEELD:
        per = {}
        if tel.get(ev):
            if oude_dag and all(sleutel(dag, ev, n) in oud for n in namen):
                continue
            antwoord = haal(ev)
            if not isinstance(antwoord, list):
                noten.append(f"Kliks {ev} per pagina {dag}: Amami niet leesbaar.")
                continue
            for x in antwoord:
                if isinstance(x, dict):
                    w = x.get("total", x.get("y"))
                    naam = str(x.get("value") or x.get("x") or "")
                    per[naam] = per.get(naam, 0) + int(w if isinstance(w, (int, float)) else 0)
        for n in namen:
            rijen[sleutel(dag, ev, n)] = (per.get(n, 0), "GEZIEN, Amami event, eigenschap pagina")


def lees_bezoek(bestand=BEZOEK):
    """{dag: {pad: bezoeken}} voor elke gemeten hele dag vanaf START. Geeft Amami geen bezoeken, dan de bezoekers."""
    dagen = {}
    if os.path.exists(bestand):
        with open(bestand, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["datum"] >= START:
                    dagen.setdefault(r["datum"], {})[r["pad"]] = int(r["bezoeken"] or r["bezoekers"] or 0)
    return dagen


def tabel(alles, bestand=BEZOEK):
    """alles = de regels van bronnen.py: (dag, bron, maat) -> (waarde, label)."""
    bezoek = lees_bezoek(bestand)
    dagen = sorted(bezoek)
    gemist = set()

    def kliks(events, naam=None):
        if not events:
            return "n.v.t."
        som, gezien = 0, False
        for d in dagen:
            ws = [alles.get(sleutel(d, ev, naam) if naam else (d, "knop:" + ev, "kliks")) for ev in events]
            # een event dat niemand gebruikte staat niet altijd in de csv; op een gemeten dag staat koop-gumroad-pro er wel
            if naam is None and (d, "knop:" + KOOP[0], "kliks") in alles:
                ws = [w or (0,) for w in ws]
            if None in ws:
                gemist.add(d)
                continue
            gezien = True
            som += sum(int(float(w[0] or 0)) for w in ws)
        return str(som) if gezien else ""

    r = ["# Nieuwe gratis pagina's op dortus.com", "",
         f"Hele dagen, {dagen[0]} tot en met {dagen[-1]}." if dagen else f"Nog geen hele dag gemeten. De eerste is {START}.", "",
         "| Pagina | Bezoek | Gebruik van het hulpje | Klik naar gratis | Klik naar Pro of productpagina |", "|---|---|---|---|---|"]
    for pad, (naam, gebruik, gratis, pro) in PAGINAS.items():
        b = str(sum(bezoek[d].get(pad, 0) for d in dagen)) if dagen else ""
        r.append(f"| {pad}/ | {b} | {kliks(gebruik)} | {kliks(gratis, naam)} | {kliks(pro, naam)} |")
    r += ["", "Leeg is niet gemeten, n.v.t. is: staat niet op die pagina. Cijfers van Amami (GEZIEN); eigen bezoek en automaten zitten erin. "
          "Gebruik: doolhofdoosje STL gedownload; Bone Heat-check eigen bestand of ons voorbeeld; try robot aangeraakt; "
          "joint-check eigen figuur nagekeken. Klik naar Pro: op try de koopknoppen plus de Click Joints-pagina, "
          "bij Click Bind de Click Bind-pagina, op de andere de Click Joints-pagina.",
          "Gemaakt door `meters/nieuwe_paginas.py`; alle losse knoppen staan in `meters/bronnen.md`."]
    if gemist:
        r += ["", f"Let op: van {len(gemist)} van de {len(dagen)} dagen ontbreken kliks, dus die aantallen kunnen te laag zijn."]
    return "\n".join(r) + "\n"


def schrijf(alles, bestand=MD):
    with open(bestand, "w", encoding="utf-8", newline="\n") as f:
        f.write(tabel(alles))
