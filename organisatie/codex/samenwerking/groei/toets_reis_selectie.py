"""REIS-D-2112-D. Draai in de repo met python3 toets_reis_selectie.py.
Bronnen: team/reis-d/keuring-d.md punt 10 en gesloten.py regels 28-70.
Echte selectiecode met nagebootste objecten. Geen Blender- of geometrieproef.
"""
import ast
from subprocess import check_output
from types import SimpleNamespace as NS

PAD = "producten/blender-gewrichten/click_joints/gesloten.py"


class Mesh(dict):
    type = "MESH"

    def __init__(self, naam, rig, **tags):
        super().__init__(tags)
        self.name, self.parent = naam, rig
        self.data = NS(polygons=[1], library=None)
        self.library = None
        self.zichtbaar = True

    def visible_get(self):
        return self.zichtbaar


def toets(ref):
    bron = check_output(["git", "show", ref + ":" + PAD])
    functies = [f for f in ast.parse(bron).body if isinstance(f, ast.FunctionDef)
                and f.name in {"rig_van", "waarom_niet", "figuur_delen"}]
    env = {}
    exec(compile(ast.Module(functies, []), PAD, "exec"), env)
    arm = NS(type="ARMATURE")
    body = Mesh("Body", arm)
    haar = Mesh("Hair", None)
    haar.modifiers = [NS(type="ARMATURE", object=arm)]
    verborgen = Mesh("Verborgen", arm)
    verborgen.zichtbaar = False
    leeg = Mesh("Leeg", arm)
    leeg.data.polygons = []
    link = Mesh("Extern", arm)
    link.data.library = object()
    basis = [haar, body, Mesh("Face", arm), verborgen,
             Mesh("Andere rig", NS(type="ARMATURE")), Mesh("Hulpbol", None)]
    for extra in [None, Mesh("Snede", arm, cj_deel="A"),
                  Mesh("Kopie", arm, cj_bron="Body"), leeg, link]:
        delen = basis if extra is None else basis + [extra]
        mee, buiten = env["figuur_delen"](NS(view_layer=NS(objects=delen)), body)
        simpel = {o.name for o in delen if env["rig_van"](o) is arm and o.visible_get()}
        verschil = simpel ^ {o.name for o in mee}
        verwacht = [("Leeg", "no faces")] if extra is leeg else (
            [("Extern", "linked from another file")] if extra is link else [])
        if ([o.name for o in mee] != ["Body", "Hair", "Face"] or buiten != verwacht
                or verschil != (set() if extra is None else {extra.name})):
            raise AssertionError((ref, verschil, buiten))
    print(ref, "basis gelijk, vier tegenvoorbeelden bevestigd")


if __name__ == "__main__":
    for versie in ("128f62314", "25fe59494", "origin/main"):
        toets(versie)
