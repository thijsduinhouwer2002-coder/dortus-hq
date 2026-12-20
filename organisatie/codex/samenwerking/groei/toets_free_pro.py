"""Offline: python3 toets_free_pro.py site.zip meters/bronnen.py

Bron https://dortus.com/click-joints/click-joints-free.zip (19 dec 2026).
Test de knopbestemmingen en één fictieve dag, zonder browser of API.
"""
import datetime
import hashlib
import runpy
import sys
import zipfile
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
from urllib.parse import parse_qsl, urlsplit

SHA = "a40d40675d08ecd3f259fd70c7efdb326e0aa49b4555e7ab19edcd6a94c70091"


class Layout:
    def __init__(self):
        self.knoppen = []

    def box(self):
        return self

    def column(self, **kwargs):
        return self

    def label(self, **kwargs):
        pass

    def operator(self, naam, **kwargs):
        knop = NS(naam=naam, tekst=kwargs.get("text"))
        self.knoppen.append(knop)
        return knop


class Scene(dict):
    def __init__(self, aantal):
        self.objects = [{"cj_deel": kant} for _ in range(aantal) for kant in "AB"]


def route(layout, label="Get Pro"):
    link, = [k for k in layout.knoppen if k.naam == "wm.url_open"]
    assert link.tekst == label
    u = urlsplit(link.url)
    assert u._replace(query="").geturl() == "https://duinhouwer8.gumroad.com/l/click-joints-pro"
    paren = parse_qsl(u.query, strict_parsing=True, keep_blank_values=True)
    q = dict(paren)
    assert len(paren) == len(q) == 4 and q["utm_content"]
    assert (q["utm_source"], q["utm_medium"], q["utm_campaign"]) == ("free-addon", "addon", "get-pro")
    return q


def routes(pad, label="Get Pro"):
    data = Path(pad).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("Onbekend archief, bekijk eerst de broncode")
    bpy = NS(types=NS(Operator=object), props=NS(StringProperty=lambda **kw: ""))
    direct = {}
    with zipfile.ZipFile(BytesIO(data)) as archief, patch.dict(sys.modules, bpy=bpy):
        exec(compile(archief.read("direct.py"), "direct.py", "exec"), direct)
    assert direct["KNOP"] == direct["ONDERAAN"] == "Get Pro"
    direct["KNOP"] = direct["ONDERAAN"] = label
    for n, plek in [(2, "panel"), (3, "teller")]:
        paneel = Layout()
        direct["teken"](NS(layout=paneel), NS(scene=Scene(n)))
        q = route(paneel, label)
        assert q["utm_content"] == plek
        yield q
    slot = direct["CLICK_JOINTS_OT_pro_slot"]
    for knop in paneel.knoppen:
        if knop.naam == slot.bl_idname:
            popup = Layout()
            slot.draw(NS(layout=popup, functie=knop.functie), None)
            yield route(popup, label)


def toets(zip_pad, meter):
    knoppen = list(routes(zip_pad))
    assert len(knoppen) == len({q["utm_content"] for q in knoppen}) == 5
    # https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html
    assert list(routes(zip_pad, "View Pro licenses")) == knoppen
    print("Vijf labels aangepast in geheugen, bestemming en vier meetvelden per knop gelijk")
    dag = datetime.date(2026, 12, 19)
    datum = dag.isoformat()
    proef = [dict(q, datum=datum, bedrag=1) for q in knoppen]
    proef.extend([dict(proef[0], bedrag=0), dict(proef[1], terug="ja")])
    with patch.dict(sys.modules, scorebord_amami=NS()):
        tel = runpy.run_path(meter)["gumroad_dagen"]
    rijen = {}
    with patch.dict(tel.__globals__, dagen=lambda: [dag], gumroad_rijen=lambda _: (proef, "proef")):
        tel(rijen, [])
    betaald = {k: v[0] for k, v in rijen.items() if v[0]}
    assert betaald == {(datum, "free-addon", "verkopen Gumroad"): 5,
                       (datum, "free-addon", "omzet Gumroad USD"): 5.0}, betaald
    print("Fictief, vijf knoppen samen onder free-addon:", [q["utm_content"] for q in knoppen])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Voer uit zonder -O")
    toets(*sys.argv[1:])
