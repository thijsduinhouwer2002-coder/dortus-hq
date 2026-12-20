"""Fictieve Click Joints Pro-orders in USD. Geen koppeling met de winkel.
Bron voor de statusvelden en price
https://github.com/antiwork/gumroad/blob/main/app/javascript/components/ApiDocumentation/Endpoints/Sales.tsx
"""
from pathlib import Path
import runpy
import sys


def behouden(order, retour_cent=None):
    """Per unieke order. Vereis bij deelretour een apart bevestigd cumulatief
    productbedrag in dezelfde munt, exclusief belasting en platformkosten.
    None betekent dat een besluit over de omzet nog openstaat.
    """
    prijs = order.get("price")
    if order.get("currency") != "usd" or type(prijs) is not int or prijs < 0:
        return None
    if order.get("chargedback") is not False:
        return None
    vol, deel = order.get("refunded"), order.get("partially_refunded")
    if type(vol) is not bool or type(deel) is not bool or (vol and deel):
        return None
    if retour_cent is not None and type(retour_cent) is not int:
        return None
    if deel:
        if retour_cent is None or not 0 < retour_cent < prijs:
            return None
        return prijs - retour_cent
    if retour_cent is not None and retour_cent != (prijs if vol else 0):
        return None
    return 0 if vol else prijs


def proef(root):
    export = runpy.run_path(str(root / "organisatie/controle/scorebord_bronnen.py"))["verkoop_rij"]
    basis = dict(product_name="Click Joints Pro", currency="usd", price=1900,
                 refunded=False, partially_refunded=False, chargedback=False)
    vol = dict(basis, refunded=True)
    deel = dict(basis, partially_refunded=True)
    print("Export volledige en gedeeltelijke retour identiek:", export(vol) == export(deel))
    gevallen = [
        (basis, None, 1900), (dict(basis, price=0), None, 0), (vol, None, 0),
        (deel, 500, 1400), (dict(deel, price=4900), 1000, 3900),
        (deel, None, None), (deel, 0, None), (deel, -1, None),
        (deel, 1900, None), (deel, 2000, None), (deel, True, None),
        (dict(deel, refunded=True), 500, None), (basis, 500, None),
        (dict(basis, chargedback=True), None, None), (dict(basis, refunded=None), None, None),
        (dict(deel, currency="eur"), 500, None),
    ]
    for nummer, (order, retour, verwacht) in enumerate(gevallen, 1):
        if behouden(order, retour) != verwacht:
            raise ValueError(f"Afwijking in geval {nummer}")
    print(len(gevallen), "proeven goed")


if __name__ == "__main__":
    proef(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[4])
