"""Extra gevallen bij meting-2112-r.patch, alleen fictieve orders, geen netwerk, geen uitvoer in de repo.
python3 meting-2112-r-proef.py <map met meters/ en organisatie/controle/>
"""
import datetime as dt
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "meters"), str(ROOT / "organisatie" / "controle")]
import bronnen  # noqa: E402
import meet  # noqa: E402
import scorebord_bronnen as sb  # noqa: E402

BRON = "yt-d-arm"  # geen vaste bron in de meter
DAGEN = [dt.date(2026, 12, 21), dt.date(2026, 12, 22)]
fouten = 0


def order(nummer, **wijzig):
    o = {"id": f"proef-{nummer}", "created_at": "2026-12-22T05:15:00Z", "product_name": "Click Joints Pro proef",
         "price": 1900, "currency": "usd", "utm_source": BRON, **wijzig}
    return {k: v for k, v in o.items() if v is not None}


def toets(naam, waarde, doel):
    global fouten
    fouten += waarde != doel
    print("goed" if waarde == doel else "FOUT", naam, waarde, "" if waarde == doel else f"verwacht {doel}")


def paginas(*lijsten):
    return [({"success": True, "sales": x, "next_page_key": str(i) if i < len(lijsten) else None}, 200)
            for i, x in enumerate(lijsten, 1)]


def rijen(*lijsten):
    with patch.dict(os.environ, {"GUMROAD_ACCESS_TOKEN": "offline"}), patch.object(sb, "_get", side_effect=paginas(*lijsten)):
        return sb.gumroad_verkopen([])


def stand(*lijsten):
    """Regels uit meters/meet.py: (waarde, toelichting) per sleutel, alleen Gumroad en totaal zonder Superhive."""
    meet.METINGEN.clear()
    with TemporaryDirectory() as leeg, patch.dict(os.environ, {"GUMROAD_ACCESS_TOKEN": "offline"}), \
            patch.object(meet, "REPO", leeg), patch.object(meet, "curl_json", side_effect=paginas(*lijsten)):
        meet.verkoop()
    return {m["sleutel"]: (m["waarde"], m["toel"]) for m in meet.METINGEN}


def meter(tmp, *lijsten):
    """Hele bronnen.main() met tijdelijke uitvoer; geeft de opgeslagen cijfers."""
    with patch.dict(os.environ, {"GUMROAD_ACCESS_TOKEN": "offline"}), patch.object(sys, "argv", ["bronnen.py"]), \
            patch.object(bronnen, "CSV", os.path.join(tmp, "b.csv")), patch.object(bronnen, "MD", os.path.join(tmp, "b.md")), \
            patch.object(bronnen, "dagen", lambda: DAGEN), patch.object(bronnen, "amami_dagen", lambda *_: None), \
            patch.object(bronnen, "superhive_dagen", lambda *_: None), patch.object(sb, "_get", side_effect=paginas(*lijsten)):
        bronnen.main()
        oud = bronnen.lees_oud()
    return {(d[-2:], m): float(w) for (d, b, m), (w, _) in oud.items() if b == BRON and float(w)}


# ontdubbelen
toets("gelijke aankopen, zelfde pagina", len(rijen([order(1), order(2)])), 2)
toets("gelijke aankopen, andere pagina", len(rijen([order(1)], [order(2)])), 2)
toets("overlap", len(rijen([order(1), order(2)], [order(2), order(3)])), 3)
toets("orders zonder id blijven allemaal", len(rijen([order(1, id=None), order(2, id=None)], [order(3, id=None)])), 3)
toets("terugbetaald tijdens het lezen", [r["terug"] for r in rijen([order(1)], [order(1, refunded=True)])], ["ja"])
toets("order-id niet in de rij", "proef-1" in str(rijen([order(1)])), False)

# dag, ook rond zomertijd (28 maart en 31 oktober 2027)
for tijd, dag in [("2026-12-21T22:59:59Z", "2026-12-21"), ("2026-12-21T23:00:00Z", "2026-12-22"),
                  ("2027-03-27T22:59:59Z", "2027-03-27"), ("2027-03-27T23:00:00Z", "2027-03-28"),
                  ("2027-03-28T21:59:59Z", "2027-03-28"), ("2027-03-28T22:00:00Z", "2027-03-29"),
                  ("2027-10-30T22:00:00Z", "2027-10-31"), ("2027-10-31T22:59:59Z", "2027-10-31"),
                  ("2027-10-31T23:00:00.123Z", "2027-11-01"), ("2026-12-21T15:30:00-08:00", "2026-12-22"),
                  ("2026-12-21", "2026-12-21"), ("", "")]:
    toets("dag " + (tijd or "leeg"), rijen([order(1, created_at=tijd)])[0]["datum"], dag)

# meters/meet.py (stand.md). price is bij Gumroad al in dollarcenten, currency is alleen de prijsmunt van het product
s = stand([order(1), order(2)], [order(2), order(3, currency="eur", price=1700)])
toets("stand: orders", s["verkoop|Gumroad|Click Joints Pro"], (3, "$55.00 bruto"))
toets("stand: totaal", s["verkoop|totaal|omzet"], (55.0, ""))
toets("stand: per utm", s[f"verkoop|utm|Click Joints Pro|{BRON}"], (3, "$55.00"))
s = stand([order(1), order(2)])
toets("stand: alleen USD ongewijzigd", (s["verkoop|Gumroad|Click Joints Pro"], s["verkoop|totaal|omzet"]),
      ((2, "$38.00 bruto"), (38.0, "")))

# meters/bronnen.py van begin tot eind, met een oud cijfer op de UTC-dag
V, U = "verkopen Gumroad", "omzet Gumroad USD"
with TemporaryDirectory() as tmp:
    nacht = order(1, created_at="2026-12-21T23:15:00Z")
    Path(tmp, "b.csv").write_text(f"datum,bron,maat,waarde,label\n2026-12-21,{BRON},{V},1,oud\n2026-12-21,{BRON},{U},19.0,oud\n",
                                  encoding="utf-8")
    toets("verschoven order telt een keer", meter(tmp, [nacht]), {("22", V): 1, ("22", U): 19})
    beide = {("22", V): 2, ("22", U): 38}
    toets("euro-product telt als dollars", meter(tmp, [nacht, order(2, currency="eur")]), beide)
    with patch.object(bronnen, "VERKOPEN", os.path.join(tmp, "geen.csv")):
        toets("lege lijst wist niets", meter(tmp, []), beide)
        toets("onvolledige lijst wist niets", meter(tmp, *[[order(9, utm_source="")]] * 31), beide)
    toets("terugbetaald", meter(tmp, [nacht, order(2, refunded=True)]), {("22", V): 1, ("22", U): 19})
print("fouten:", fouten)
sys.exit(int(bool(fouten)))
