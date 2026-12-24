"""E47: leest de ruwe uitslagen van de 98 (tak ct-7f0jvz, uitgepakt in een kladmap) en de 20 van de HP. Alleen lezen.
Gebruik: E47_PROEF=<map producten/bind-to-rig/proef van die tak> python -B kiezer.py
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, "..", "..", ".."))
PROEF = os.environ["E47_PROEF"]
sys.path.insert(0, os.path.join(REPO, "organisatie/codex/team/rollen-2112/m27-bindmeting-2312"))
import maat  # noqa: E402  de vaste maat, niet veranderd

SETS = (("surface-heat-2312", "figuren.json"), ("examen-025-2312", "figuren3.json"), ("laatste-ronde-2412", "figuren4.json"))
GRATIS = ("automatisch", "splitsen", "voxelkopie", "surface_heat")


def _j(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def laad98():
    uit = []
    for nr, (m, f) in enumerate(SETS):
        for x in _j(os.path.join(PROEF, m, f)):
            u = _j(os.path.join(PROEF, m, "uitslag", x["id"] + ".json"))
            r = dict(u["routes"])
            r["cb"] = r.get("click_bind_024") or r["click_bind"]
            if nr == 2:
                r["nieuw"] = r["click_bind"]
            uit.append(dict(id=x["id"], maker=x["maker"], soort=x["soort"], ronde=nr + 1, r=r, u=u))
    return uit


def laad20():
    hp, uitg = os.path.join(HIER, "../concept-030/uitslag-hp-2412"), os.path.join(REPO, "../dortus-uitgaven/bindmeting-2312")
    uit = []
    for f in sorted(os.listdir(hp)):
        if f.endswith(".json"):
            n = _j(os.path.join(hp, f))
            o = _j(os.path.join(uitg, f))["routes"]
            uit.append(dict(id=f[:-5], groep=n["groep"], u=n, r=dict(automatisch=o["automatisch"], splitsen=o["splitsen"],
                                                                     cb=o["click_bind"], v030=n["routes"]["click_bind"])))
    return uit
