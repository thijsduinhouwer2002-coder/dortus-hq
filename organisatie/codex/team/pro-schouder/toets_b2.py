"""Toets voor patch B2 zonder Blender: haalt BUUR, veroorzaker en dicht_bij_buur met ast uit een rig.py met B2.
python3 toets_b2.py pad/naar/rig.py   (rig.py van main + schouder.patch + schouder-b2.patch)
"""
import ast
import math
import re
import sys

bron = open(sys.argv[1], encoding="utf-8").read()
boom = ast.parse(bron)
nodig = {"BUUR", "veroorzaker", "dicht_bij_buur"}
stukken = [n for n in boom.body if (isinstance(n, ast.FunctionDef) and n.name in nodig)
           or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in nodig for t in n.targets))]
ns = {"math": math, "re": re}
exec(compile(ast.Module(body=stukken, type_ignores=[]), "rig_b2", "exec"), ns)
assert nodig <= set(ns), nodig - set(ns)
veroorzaker, dicht_bij_buur = ns["veroorzaker"], ns["dicht_bij_buur"]

MELD = "too close to another joint, keep 26 mm apart"
# Plekken uit de rig in mm (figuur van 240 mm, als de ridder): ellebogen en knieën.
RIG = {"Left elbow": (40, 0, 150), "Right elbow": (-40, 0, 150), "Left knee": (12, 0, 60), "Right knee": (-12, 0, 60)}
BOT = 37.0  # bovenarm


def kijk(naam, punten, rig=RIG, kogels=(), melding=MELD):
    return dicht_bij_buur(melding, naam, BOT, list(kogels), veroorzaker(punten, rig, BOT))


fouten = []


def eis(titel, uit, verwacht_buur):
    goed = (uit is None) if verwacht_buur is None else (uit is not None and f"to the {verwacht_buur}" in uit)
    print(("OK  " if goed else "FOUT"), titel, "->", uit or "neutraal (oude melding)")
    if not goed:
        fouten.append(titel)


# 1. Ontbrekende knie: geen knie in de rig, dus geen scharnier op het deel. Oude B noemde hier toch "the knee".
zonder_knie = {k: v for k, v in RIG.items() if "knee" not in k}
eis("ontbrekende knie, geen scharnier op het deel", kijk("Left hip", [], zonder_knie), None)
eis("ontbrekende linkerknie, alleen rechterknie op het deel", kijk("Left hip", [(-12, 0, 61)], zonder_knie | {"Right knee": (-12, 0, 60)}), None)
# 2. Ander scharnier: de oorzaak is niet de buur van dezelfde kant.
eis("linkerschouder, scharnier op het deel is de linkerknie", kijk("Left shoulder", [(12, 1, 60)]), None)
eis("linkerschouder, scharnier is de rechterelleboog", kijk("Left shoulder", [(-40, 0, 151)]), None)
eis("linkerschouder, elleboog en knie op het deel", kijk("Left shoulder", [(40, 0, 150), (12, 0, 60)]), None)
eis("scharnier precies tussen twee gewrichten (twijfel)", kijk("Left shoulder", [(0, 0, 150)]), None)
eis("scharnier ver van elk gewricht", kijk("Left shoulder", [(40, 0, 230)]), None)
eis("bekende elleboog, maar al een andere kogel", kijk("Left shoulder", [(40, 0, 150)], kogels=["kogel"]), None)
eis("bekende elleboog, andere melding", kijk("Left shoulder", [(40, 0, 150)], melding="nothing was cut"), None)
eis("nek heeft geen buur", kijk("Neck", [(40, 0, 150)]), None)
# 3. Bekende elleboog: enige scharnier op het deel, 1 mm naast de plek uit de rig (cursor op de lidas).
eis("bekende linkerelleboog", kijk("Left shoulder", [(41, 0, 150)]), "elbow")
eis("bekende rechterknie bij rechterheup", kijk("Right hip", [(-12, 1, 60)]), "knee")
eis("twee snijpunten, beide linkerelleboog", kijk("Left shoulder", [(40, 0, 150), (40.5, 0, 149)]), "elbow")
tekst = kijk("Left shoulder", [(41, 0, 150)])
assert tekst and "26 mm" in tekst and "37 mm bone" in tekst, tekst
print("fouten:", len(fouten))
sys.exit(1 if fouten else 0)
