"""Uitslag van de proef op dortus.com/click-joints/free/ (live 23 dec 2026, 18:01 NL).

Vraag: wil iemand met de gratis Click Joints zien wat Pro met een skelet doet?
De grens lag vast voor de start en schuift niet mee (organisatie/codex/team/rollen-2112/d26-hulppagina-2312.md):
- oordeel bij 60 bezoeken of op 20 januari, wat het eerst komt;
- 4 of meer kliks op hulp-pro-rig is doorgaan, 0 of 1 is stoppen, 2 of 3 is doormeten tot 120 bezoeken;
- minder dan 30 bezoeken op 20 januari is geen uitslag.
Een uitslag blijft staan: latere kliks veranderen hem niet. Alleen hele dagen, vanaf 24 december.

Bezoek komt uit organisatie/meten/paginas.csv (Scorebord), kliks uit de regels van bronnen.py.
Eigen bezoek en automaten zitten er nog in; Amami geeft die niet apart.
"""
import csv
import os

PAGINAS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "organisatie", "meten", "paginas.csv")
PAD = "/click-joints/free"
KNOP = "knop:hulp-pro-rig"
START, EIND = "2026-12-24", "2027-01-20"


def lees_bezoek(bestand=PAGINAS):
    """{dag: bezoeken} voor elke gemeten dag vanaf START. Een gemeten dag zonder deze pagina is 0.
    Geeft Amami geen bezoeken, dan tellen de bezoekers van die dag."""
    dagen = {}
    if not os.path.exists(bestand):
        return dagen
    with open(bestand, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["datum"] < START:
                continue
            dagen.setdefault(r["datum"], 0)
            if r["pad"] == PAD:
                dagen[r["datum"]] += int(r["bezoeken"] or r["bezoekers"] or 0)
    return dagen


def oordeel(bezoek, kliks):
    """(uitslag, dag, bezoeken, kliks) op het eerste moment dat de grens een oordeel geeft, anders de tussenstand."""
    b = k = 0
    dag = None
    for dag in sorted(bezoek):
        b, k = b + bezoek[dag], k + kliks.get(dag, 0)
        if b < 60 and dag < EIND:
            continue
        if b < 30:
            return "GEEN UITSLAG: te weinig bezoek, de weg naar de pagina is het probleem", dag, b, k
        if k >= 4:
            return "DOORGAAN", dag, b, k
        if k <= 1:
            return "STOPPEN", dag, b, k
        if b >= 120:
            return "GRENS NIET GEHAALD: 2 of 3 kliks bij 120 bezoeken", dag, b, k
    return "loopt nog", dag, b, k


def regels(alles, bestand=PAGINAS):
    """Blok voor meters/bronnen.md. alles = de regels van bronnen.py: (dag, bron, maat) -> (waarde, label)."""
    bezoek = lees_bezoek(bestand)
    kliks = {d: int(float(w[0] or 0)) for (d, b, m), w in alles.items() if b == KNOP and m == "kliks"}
    uitslag, dag, b, k = oordeel(bezoek, kliks)
    r = ["", "## Proef: hulppagina gratis Click Joints laat zien wat Pro doet", "",
         f"**{uitslag}.** " + (f"{b} bezoeken en {k} kliks op \"See what Pro does with a rig\", {START} tot en met {dag}."
                               if dag else f"Eerste hele dag is {START}."), "",
         "Grens, vooraf vastgelegd: oordeel bij 60 bezoeken of op 20 januari. 4 of meer kliks is doorgaan, 0 of 1 is stoppen, "
         "2 of 3 is doormeten tot 120 bezoeken. Minder dan 30 bezoeken op 20 januari is geen uitslag. "
         "Eigen bezoek en automaten zitten in deze telling.", "",
         "Hoort bij de uitslag: op 24 dec kreeg de pagina bovenaan drie knoppen, zes nieuwe antwoorden en een zin over "
         "negen rondes. Start, grens en Pro-knop bleven gelijk. De uitslag gaat dus over de vernieuwde pagina, niet over het "
         "verschil met daarvoor. Tijd en stand op dat moment: commercie/geplaatst.md."]
    zonder = [d for d in bezoek if d not in kliks]
    if zonder:
        r += ["", f"Let op: van {len(zonder)} dagen zijn de kliks niet gemeten, dus het aantal kliks kan te laag zijn."]
    return r
