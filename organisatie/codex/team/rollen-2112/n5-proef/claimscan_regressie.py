"""Regressie: claimscan.py op de N5-proefset. Draaien vanuit de repo-wortel: python -I organisatie/codex/team/rollen-2112/n5-proef/claimscan_regressie.py"""
import sys, json
import importlib.util
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
HIER = Path(__file__).resolve().parent
def laad(naam, pad):  # op pad laden: in deze map staat ook een andere claimscan.py (van een andere rol)
    spec = importlib.util.spec_from_file_location(naam, pad); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m
c = laad("claimscan_controle", HIER.parents[4] / "organisatie/controle/claimscan.py")
n = laad("pakket_tegen_tekst", HIER / "pakket_tegen_tekst.py")
cfg = json.load(open(c.WOORDEN, encoding="utf-8"))
pk = {"gratis": c.knoppen(True), "pro": c.knoppen(False)}; v = {"fit_test_strip": False}
hit = lambda t, p: bool(c.scan(c.naar_tekst(t), p, cfg, pk, v))
o, x = n.patch_regels(n.PATCH_JA)
print("K3 oud treffers", sum(hit(a, p) for _, p, a, _ in n.K3 if a), "/3")
print("K3 nieuw vals alarm", sum(hit(b, p) for _, p, _, b in n.K3), "/4")
print("JA-gidsen oud treffers", sum(hit(r, "gratis") for r in o), "/", len(o))
print("JA-gidsen nieuw vals alarm", sum(hit(r, "gratis") for r in x), "/", len(x))
print("blijven staan vals alarm", sum(hit(z, p) for _, p, z in n.BLIJF), "/", len(n.BLIJF))
