"""A8 van team/pro-meetpad/keuring.md. Uitsluitend fictieve orders.
https://github.com/antiwork/gumroad/blob/main/app/javascript/components/ApiDocumentation/Endpoints/Sales.tsx#L83-L112
"""
from pathlib import Path
import runpy
import sys

from toets_free_licentie import product


def licentie(order, product_id, opties):
    """Alleen de drie bekende labels van dit product. Geen afleiding uit prijs of klik."""
    if not product_id or order.get("product_id") != product_id:
        return "onbekend"
    waarden = order.get("variants")
    if not isinstance(waarden, dict) or len(waarden) != 1:
        return "onbekend"
    naam, = waarden.values()
    return opties.get(naam, "onbekend") if isinstance(naam, str) else "onbekend"


def proef(root, pro):
    export = runpy.run_path(str(root / "organisatie/controle/scorebord_bronnen.py"))["verkoop_rij"]
    studio = "Studio (commercial licence, up to 5 people)"
    opties = {"Personal": "personal", studio: "studio", "Supporter": "supporter"}
    if {o["name"] for o in pro["options"]} != set(opties) or not pro["id"]:
        raise ValueError("Hercontroleer de openbare opties van Click Joints Pro")

    # Eén variabele per vergelijking. Gelijke testbedragen isoleren het effect van variants.
    basis = dict(product_id=pro["id"], product_name=pro["name"], currency="usd",
                 created_at="2026-12-19T12:00:00Z", price=1900, utm_source="blender")
    gevallen = [(dict(basis, variants={"Tier": k}), v) for k, v in opties.items()]
    gevallen += [(dict(basis, variants=v), "onbekend") for v in
                 (None, {}, {"Tier": "Anders"}, {"Tier": ["Personal"]},
                  {"Tier": studio, "Extra": "Personal"})]
    gevallen += [(basis, "onbekend"),
                 (dict(basis, product_id="ander", variants={"Tier": studio}), "onbekend"),
                 (dict(basis, price=4900, variants={"Tier": "Personal"}), "personal"),
                 (dict(basis, price=0, variants={"Tier": studio}), "studio")]

    for order, verwacht in gevallen:
        if licentie(order, pro["id"], opties) != verwacht:
            raise ValueError("Onjuiste licentie bij fictieve order")
    # PRO-2112-I: de export draagt nu zelf de licentie; die moet voor elk geval gelijk zijn aan licentie() hierboven,
    # en de drie varianten mogen alleen in licentie verschillen
    for order, verwacht in gevallen:
        if (export(order).get("licentie") or "onbekend") != verwacht:
            raise ValueError("Export geeft een andere licentie dan de toets")
    rest = [{k: v for k, v in export(order).items() if k != "licentie"} for order, _ in gevallen[:3]]
    if not rest[0] == rest[1] == rest[2]:
        raise ValueError("Export gewijzigd buiten licentie, controleer het onderscheid opnieuw")
    print("Export geeft voor alle", len(gevallen), "gevallen dezelfde licentie als de toets; varianten verschillen alleen daarin.")
    print("Geen verkooptelling. Exacte veldwaarden van echte orders blijven onbevestigd.")


if __name__ == "__main__":
    proef(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[4], product("pro"))
