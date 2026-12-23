"""Op 30 dec 2026, na de ochtendrun: de pagina's van 23 dec, zes hele dagen ervoor tegen zes hele dagen erna.
python3 organisatie/codex/team/rollen-2112/m51-vergelijk.py"""
import csv
import os

HIER = os.path.dirname(os.path.abspath(__file__))
METING = os.path.join(HIER, "..", "..", "..", "meten", "paginas.csv")
VOOR, NA = [[f"2026-12-{d}" for d in r] for r in (range(17, 23), range(24, 30))]


def main(meting=METING):
    with open(meting, newline="", encoding="utf-8") as f:
        rijen = list(csv.DictReader(f))
    gemeten = {r["datum"] for r in rijen}
    for naam, dagen in (("ervoor", VOOR), ("erna", NA)):
        print(f"{naam}: {dagen[0]} t/m {dagen[-1]}, ontbreekt: {', '.join(d for d in dagen if d not in gemeten) or 'niets'}")

    def som(pad, dagen, maat):
        if not gemeten.issuperset(dagen):
            return "?"  # dag ontbreekt, dus geen eerlijke som
        r = [x[maat] for x in rijen if x["pad"] == pad and x["datum"] in dagen]
        return "?" if "" in r else sum(map(int, r))  # leeg = Amami gaf het niet
    print("| Pagina | Soort | Bezoeken ervoor | Bezoeken erna | Weergaven ervoor | Weergaven erna |\n|---|---|---|---|---|---|")
    with open(os.path.join(HIER, "m51-paginas-2312.csv"), newline="", encoding="utf-8") as f:
        for p in csv.DictReader(f):
            cel = [som(p["pad"], d, m) for m in ("bezoeken", "weergaven") for d in (VOOR, NA)]
            print(f"| {p['pad']} | {p['soort']} | " + " | ".join(map(str, cel)) + " |")


if __name__ == "__main__":
    main()
