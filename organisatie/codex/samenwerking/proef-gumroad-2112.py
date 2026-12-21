"""Lokale grensgevallen voor de bronmeter. Gebruikt alleen fictieve verkopen."""
import datetime as dt
import os
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "meters"))
import bronnen  # noqa: E402
import scorebord_bronnen as sb  # noqa: E402

DAG = dt.date(2026, 12, 22)
BRON = "yt-d-arm"


def order(nummer, **wijzig):
    return dict({"id": str(nummer), "created_at": "2026-12-22T05:15:00Z",
                 "product_name": "Proef", "price": 1900, "currency": "usd",
                 "utm_source": BRON}, **wijzig)


def meet(eerste, tweede):
    paginas = [({"success": True, "sales": eerste, "next_page_key": "twee"}, 200),
               ({"success": True, "sales": tweede}, 200)]
    with patch.dict(os.environ, {"GUMROAD_ACCESS_TOKEN": "offline"}, clear=True), \
            patch.object(sb, "_get", side_effect=paginas), \
            patch.object(bronnen, "dagen", return_value=[DAG]), \
            patch("urllib.request.urlopen", side_effect=AssertionError("Geen netwerk")):
        rijen, noten = {}, []
        bronnen.gumroad_dagen(rijen, noten)
        if noten:
            raise RuntimeError(noten)
    return tuple(rijen.get((str(DAG), BRON, naam), (0,))[0]
                 for naam in ("verkopen Gumroad", "omzet Gumroad USD", "omzet Gumroad EUR"))


def main():
    # Gumroad v2 geeft price in USD-centen. currency beschrijft de getoonde munt.
    # https://github.com/antiwork/gumroad/blob/main/app/models/purchase.rb (as_json)
    gevallen = [
        ("twee verschillende orders", [order(1)], [order(2)], (2, 38, 0)),
        ("gratis en terug", [order(1), order(2, price=0)], [order(3, refunded=True)], (1, 19, 0)),
        ("overlap pagina", [order(1)], [order(1)], (1, 19, 0)),
        ("Nederlandse middernacht", [order(1, created_at="2026-12-21T23:15:00Z")], [], (1, 19, 0)),
        ("weergave EUR, price in USD-centen", [order(1)], [order(2, currency="eur", price=2100)], (2, 40, 0)),
    ]
    fouten = 0
    for naam, a, b, doel in gevallen:
        waarde = meet(a, b)
        print(naam, "orders, USD, EUR", waarde, "verwacht", doel)
        fouten += waarde != doel
    return int(bool(fouten))


if __name__ == "__main__":
    sys.exit(main())
