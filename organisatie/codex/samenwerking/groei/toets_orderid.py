"""Onafhankelijke offline proef voor PRO-MEETPAD. Alleen fictieve orders.

Vergelijk de huidige telling met een voorstel voor opschoning aan de invoer.
Een lege ID blijft apart voor onderzoek. Behoud hoofdletters en interne spaties.
"""
import runpy
from pathlib import Path

PAD = Path(__file__).resolve().parents[2] / "team/pro-meetpad/meetpad.py"


def splits(orders):
    geldig, apart = [], []
    for order in orders:
        nummer = (order.get("order_id") or "").strip()
        if nummer:
            geldig.append(dict(order, order_id=nummer))
        else:
            apart.append(order)
    return geldig, apart


def proef():
    module = runpy.run_path(str(PAD))
    tel = module["tel"]
    basis = module["lees"]("orders.csv")[0]
    a = dict(basis, order_id="A")
    gevallen = [
        ("kopie", [a, a], (1, 0, 0)),
        ("spatie", [a, dict(a, order_id=" A")], (1, 0, 0)),
        ("terug", [a, dict(a, order_id="A ", terug="ja")], (0, 1, 0)),
        ("leeg", [dict(a, order_id="")], (0, 0, 1)),
        ("witruimte", [dict(a, order_id="  ")], (0, 0, 1)),
        ("hoofdletters", [a, dict(a, order_id="a")], (2, 0, 0)),
        ("intern", [dict(a, order_id="A B"), dict(a, order_id="AB")], (2, 0, 0)),
    ]

    def meet(rijen, apart):
        r = tel([], rijen)
        return sum(r["behouden_pro"].values()), len(r["conflict_ids"]), len(apart)

    for naam, rijen, verwacht in gevallen:
        oud = meet(rijen, [])
        nieuw = meet(*splits(rijen))
        print(naam, "direct", oud, "voorstel", nieuw)
        if nieuw != verwacht or meet(*splits(rijen[::-1])) != verwacht:
            raise AssertionError(naam)
    toetsen, referentie = module["toetsen"]()
    geldig, apart = splits(module["lees"]("orders.csv"))
    if apart or tel(module["lees"]("events.csv"), geldig) != referentie:
        raise AssertionError("Afwijking in de bestaande fictieve set")
    if not toetsen or not all(t[3] for t in toetsen):
        raise AssertionError("Bestaande toets mislukt")
    print(len(toetsen), "bestaande toetsen goed, telling onveranderd")


if __name__ == "__main__":
    proef()
