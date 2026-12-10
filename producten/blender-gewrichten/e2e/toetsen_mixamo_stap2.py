"""Mixamo-proef 10 dec (organisatie/voorraad/bevindingen-mixamo-2026-12-10.md), aangeroepen vanuit test_betaald.

Punt 1: los_stukken telt een los lid in een deel (los onderbeen in het romp-deel), niet een snipper.
Punt 2: het paneel zegt vooraf hoe ver voorbij de cursor het kogelmidden landt (maat.maten, 1,4 keer de straal).
Punt 5: de voortgang van Place joint telt genest alleen de buitenste (Figure from rig) en sluit altijd af."""
import sys

import bmesh
import bpy
from mathutils import Matrix


class _NepWM:
    def __init__(self):
        self.log = []

    def progress_begin(self, a, b):
        self.log.append(("begin", a, b))

    def progress_update(self, i):
        self.log.append(("update", i))

    def progress_end(self):
        self.log.append(("end",))


def _blokken(naam, maten):
    bm = bmesh.new()
    x = 0.0
    for m in maten:
        bmesh.ops.create_cube(bm, size=m, matrix=Matrix.Translation((x, 0, 0)))
        x += m * 2
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def toets(stap, eigen):
    rig = sys.modules[eigen + ".betaald.rig"]
    paneel = sys.modules[eigen + ".paneel"]
    gewricht = sys.modules[eigen + ".gewricht"]
    stap("(1) los_stukken: een stuk geeft 0", rig.los_stukken(_blokken("cj_een", [10])) == 0)
    stap("(1) los_stukken: los lid van 40% geeft 1", rig.los_stukken(_blokken("cj_los", [10, 4])) == 1)
    stap("(1) los_stukken: snipper van 10% geeft 0", rig.los_stukken(_blokken("cj_snip", [10, 1])) == 0)
    for n in ("cj_een", "cj_los", "cj_snip"):
        bpy.data.objects.remove(bpy.data.objects[n])

    inst = bpy.context.scene.click_joints
    oud = (inst.soort, inst.kogel_auto, inst.kogel_mm)
    try:
        inst.soort, inst.kogel_auto, inst.kogel_mm = "KOGEL", False, 10.0
        u = sys.modules[eigen + ".eigenschappen"].eenheid_per_mm(bpy.context.scene)
        verwacht = round(sys.modules[eigen + ".maat"].maten(inst, u)["midden_z"] / u)
        t = paneel.kogel_plek_tekst(inst, bpy.context.scene)
        stap("(2) paneel: kogelmidden voorbij de cursor in mm", t == f"Ball centre lands {verwacht:.0f} mm past the cursor", t)
        inst.kogel_auto = True
        stap("(2) paneel: Auto noemt de verhouding", "0.7 x the diameter" in paneel.kogel_plek_tekst(inst, bpy.context.scene))
    finally:
        inst.soort, inst.kogel_auto, inst.kogel_mm = oud

    wm = _NepWM()
    with gewricht.voortgang(wm, 100) as buiten:
        buiten(5)
        with gewricht.voortgang(wm, 4) as binnen:
            binnen(2)
        buiten(50)
    stap("(5) voortgang genest: alleen de buitenste telt", wm.log == [("begin", 0, 100), ("update", 5), ("update", 50), ("end",)],
         str(wm.log))
    wm = _NepWM()
    try:
        with gewricht.voortgang(wm, 4):
            raise RuntimeError("proef")
    except RuntimeError:
        pass
    stap("(5) voortgang sluit af na een fout", wm.log[-1] == ("end",) and gewricht._voortgang_diepte[0] == 0)
