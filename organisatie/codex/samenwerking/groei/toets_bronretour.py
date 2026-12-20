"""Offline proef voor meters/bronnen.py, gumroad_dagen en main.
Alleen fictieve invoer en tijdelijke uitvoer. Geen winkel- of meterwijziging.
"""
from datetime import date
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch


def proef(meter, vast, bron="free-addon", bezoek_bij_retour=False):
    dag = date(2026, 12, 19)
    order = dict(datum=dag.isoformat(), utm_source=bron, bedrag="19.00", terug="nee")
    vastgelegd = dict(meter["BRONNEN"])
    if vast:
        vastgelegd[bron] = ("Pro vanuit de directe ZIP", "gumroad") if bron == "free-addon" else ("Neck", "dortus")
    uitkomsten = []
    with TemporaryDirectory() as tmp, patch.dict(
        meter, CSV=Path(tmp) / "test.csv", MD=Path(tmp) / "test.md",
        BRONNEN=vastgelegd, dagen=lambda: [dag],
        superhive_dagen=lambda *_: None,
    ):
        def met_bezoek(rijen, noten):
            rijen[dag.isoformat(), bron, "bezoek dortus.com"] = (1, "simulatie")

        for status in ("nee", "nee", "ja"):
            if bron != "free-addon" and (status == "nee" or bezoek_bij_retour):
                meter["amami_dagen"] = met_bezoek
            else:
                meter["amami_dagen"] = lambda *_: None
            invoer = [dict(order, terug=status)]
            with patch.dict(meter, gumroad_rijen=lambda _: (invoer, "simulatie")):
                meter["main"]()
            data = meter["lees_oud"]()
            uitkomsten.append(tuple(float(data[dag.isoformat(), bron, maat][0])
                                    for maat in ("verkopen Gumroad", "omzet Gumroad USD")))
    return uitkomsten


if __name__ == "__main__":
    pad = Path(__file__).resolve().parents[4] / "meters/bronnen.py"
    with patch.object(sys, "argv", [str(pad)]), patch.object(sys, "path", sys.path.copy()):
        meter = runpy.run_path(str(pad))["main"].__globals__
        verwacht = [(1, 19), (1, 19), (0, 0)]
        for vast in (False, True):
            resultaat = proef(meter, vast)
            print("Vaste bron" if vast else "Huidige meter", resultaat)
            if resultaat != verwacht:
                if vast or resultaat != [(1, 19)] * 3:
                    raise ValueError(resultaat)
                print("Afwijking gereproduceerd. Volledige retour blijft meetellen.")

        for bron in ("yt-neck-d", "tt-neck-d"):
            for vast in (False, True):
                for zichtbaar in (True, False):
                    resultaat = proef(meter, vast, bron, zichtbaar)
                    print(bron, "vast", vast, "bezoek bij retour", zichtbaar, resultaat)
                    if resultaat == verwacht:
                        continue
                    if vast or zichtbaar or resultaat != [(1, 19)] * 3:
                        raise ValueError(resultaat)
                    print("Afwijking bij weggevallen bezoek. Volledige retour blijft meetellen.")
