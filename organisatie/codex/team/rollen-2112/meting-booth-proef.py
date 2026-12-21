"""Toets bij meting-booth.patch: verkoop() in meters/meet.py met nepverkopen, zonder sleutel en zonder netwerk.
python3 meting-booth-proef.py <map met meters/>
"""
import contextlib
import io
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "meters"))
import meet  # noqa: E402

PRO, CUTS = "Click Joints Pro", "Click Cuts"
KOP = "datum,tijd_nl,product,licentie,bedrag_jpy,bron,gezien\n"
fouten = 0


def toets(naam, waarde, doel):
    global fouten
    fouten += waarde != doel
    print("goed" if waarde == doel else "FOUT", naam, waarde, "" if waarde == doel else f"verwacht {doel}")


def meet_met(booth, gumroad=True):
    """Drie nepverkopen (Gumroad 19 en 10 dollar, Superhive 12.50) plus de BOOTH-tekst; geeft de regels en stand.md."""
    meet.METINGEN.clear()
    with TemporaryDirectory() as tmp:
        m = Path(tmp, "organisatie", "meten")
        m.mkdir(parents=True)
        if gumroad:
            (m / "verkopen.csv").write_text("datum,product,bedrag,munt,utm_source,terug\n2026-12-01,Click Joints Pro,19.00,usd,,nee\n"
                                            "2026-12-02,Click Cuts,10.00,usd,,nee\n", encoding="utf-8")
        (m / "verkopen-superhive.csv").write_text("datum,product,opbrengst_usd\n2026-12-03,Click Joints Pro,12.50\n", encoding="utf-8")
        if booth is not None:
            (m / "verkopen-booth.csv").write_text(booth, encoding="utf-8")
        uit = io.StringIO()
        with patch.dict(os.environ, {"GUMROAD_ACCESS_TOKEN": ""}), patch.object(meet, "REPO", tmp), \
                patch.object(meet, "GESCHIEDENIS", os.path.join(tmp, "geen.csv")), \
                patch.object(meet, "curl", side_effect=AssertionError("Geen netwerk")), contextlib.redirect_stdout(uit):
            meet.verkoop()
            meet.schrijf(True)
    return {r["sleutel"]: r for r in meet.METINGEN}, uit.getvalue()


def w(regels, sleutel):
    return regels[sleutel]["waarde"] if sleutel in regels else "geen regel"


r, stand = meet_met(KOP + f"2026-12-04,10:00,{PRO},Personal,3000,nep,ja\n2026-12-05,11:00,{PRO},Studio,7800,nep,ja\n")
toets("BOOTH Pro aantal", w(r, f"verkoop|BOOTH|{PRO}"), 2)
toets("BOOTH Pro yen zichtbaar", r[f"verkoop|BOOTH|{PRO}"]["toel"].startswith("10800 yen"), True)
toets("BOOTH Click Cuts zonder verkoop", w(r, f"verkoop|BOOTH|{CUTS}"), 0)
toets("totaal betaald telt BOOTH mee", w(r, "verkoop|totaal|betaald"), 5)
toets("dollaromzet zonder yen", w(r, "verkoop|totaal|omzet"), 41.5)
toets("yen eigen totaal", w(r, "verkoop|totaal|yen"), 10800)
toets("bovenste tabel", [s in stand for s in ("| Betaalde verkopen, alle winkels | 5 |", "| Omzet bruto USD, alle winkels | 41.50 |",
                                            "| Omzet BOOTH in yen (niet in de dollars hierboven) | 10800 |")], [True] * 3)

r, stand = meet_met(None)
toets("zonder bestand: onbekend", (w(r, f"verkoop|BOOTH|{PRO}"), w(r, f"verkoop|BOOTH|{CUTS}")), (None, None))
toets("zonder bestand: totalen als voorheen", (w(r, "verkoop|totaal|betaald"), w(r, "verkoop|totaal|omzet")), (3, 41.5))
toets("zonder bestand: geen yenregel", "yen" in stand, False)
toets("zonder bestand: melding", r["verkoop|totaal|betaald"]["toel"], "itch.io en BOOTH niet meegeteld (onbekend)")

r, _ = meet_met(KOP)
toets("leeg bestand is nul", (w(r, f"verkoop|BOOTH|{PRO}"), w(r, "verkoop|totaal|betaald"), w(r, "verkoop|totaal|yen")), (0, 3, 0))
r, _ = meet_met(KOP + f"2026-12-04,10:00,{PRO},Personal,3000,nep,ja\n", gumroad=False)
toets("Gumroad onbekend: BOOTH blijft, geen totaal", (w(r, f"verkoop|BOOTH|{PRO}"), w(r, "verkoop|totaal|betaald")), (1, "geen regel"))
try:
    meet_met(KOP + f'2026-12-04,10:00,{PRO},Personal,3.000,nep,ja\n')
    toets("3.000 wordt niet stil 3 yen", "stil doorgeteld", "fout")
except ValueError:
    toets("3.000 wordt niet stil 3 yen", "fout", "fout")
print("fouten:", fouten)
sys.exit(int(bool(fouten)))
