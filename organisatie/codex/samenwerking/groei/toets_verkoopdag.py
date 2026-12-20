"""Controleer verkoop_rij met fictieve Gumroad-tijden. Geen echte orders.
https://github.com/antiwork/gumroad/blob/main/app/javascript/components/ApiDocumentation/Endpoints/Sales.tsx
https://docs.python.org/3/library/zoneinfo.html
"""
from datetime import datetime
from pathlib import Path
import runpy
import sys
from zoneinfo import ZoneInfo

NL = ZoneInfo("Europe/Amsterdam")


def verkoopdag(tijd):
    if not isinstance(tijd, str) or "T" not in tijd:
        return None
    try:
        moment = datetime.fromisoformat(tijd[:-1] + "+00:00" if tijd.endswith("Z") else tijd)
    except ValueError:
        return None
    if moment.tzinfo is None:
        return None
    return moment.astimezone(NL).date().isoformat()


def proef(root):
    export = runpy.run_path(str(root / "organisatie/controle/scorebord_bronnen.py"))["verkoop_rij"]
    gevallen = [
        ("2026-12-31T22:59:59Z", "2026-12-31"),
        ("2026-12-31T23:00:00Z", "2027-01-01"),
        ("2027-01-01T00:00:00+01:00", "2027-01-01"),
        ("2027-03-27T23:00:00Z", "2027-03-28"),
        ("2027-03-28T21:59:59.999Z", "2027-03-28"),
        ("2027-03-28T22:00:00Z", "2027-03-29"),
        ("2027-10-31T00:30:00Z", "2027-10-31"),
        ("2027-10-31T01:30:00Z", "2027-10-31"),
        ("2027-10-31T22:59:59Z", "2027-10-31"),
        ("2027-10-31T23:00:00Z", "2027-11-01"),
        ("2027-01-01", None), ("2027-01-01T00:30:00", None), ("fout", None), (None, None),
    ]
    fouten = 0
    for tijd, verwacht in gevallen:
        if verkoopdag(tijd) != verwacht:
            raise ValueError(f"Verkeerde lokale dag bij {tijd}")
        if verwacht and export({"created_at": tijd, "price": 1900})["datum"] != verwacht:
            fouten += 1
            print("Afwijkende exportdag bij", tijd, "verwacht", verwacht)
    print(len(gevallen), "proeven goed. Afwijkende exportdagen bij geldige tijden:", fouten)


if __name__ == "__main__":
    proef(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[4])
