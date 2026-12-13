"""Toets R14 (13 dec, Pro-koper: "with a model in t-pose it didnt detect the bones nearly as well"): Figure from rig op
een mens in T-pose. Mixamo levert standaard T-pose; veel kopers komen daarmee.

Zelfde figuur en rig als toetsen_mens.py (MakeHuman base.obj, CC0, Mixamo-namen, 220 mm), maar zoals een Mixamo-FBX
binnenkomt: de rig heeft automatische gewichten, de rust blijft de A-houding van base.obj en de T-houding is een pose
erop (bovenarm en onderarm horizontaal, dij en scheen recht omlaag). Zo zat ook het bestand van de koper in elkaar
(rust A, pose T). Click Joints werkt met de pose (rig.py: pose.bones), dus de snede moet in de T-houding kloppen.
Het klantbestand zelf mag niet in deze openbare repo.

Eisen in Blender 5.x (gemeten 13 dec, 5.3.0, Pro 1.2.27: 9 van 9):
- beide ellebogen en knieën, beide schouders en beide heupen geplaatst (minstens 8 gewrichten);
- de schouderkogel ligt in de T-houding op de horizontale bovenarm: hooguit 8 mm boven of onder de botas;
- alle delen gesloten en elk deel één stuk.
In Blender 4.2 (alleen Exact, zie toetsen_mens.py): minstens 3 gewrichten, met reden voor de rest.

Gebruik: blender -b --factory-startup --python e2e/toetsen_mens_t.py -- <betaalde zip> <base.obj>
Uitslag: regels [cj-mens-t], laatste regel "KLAAR n FOUT".
"""
import importlib
import os
import sys

import bpy
from mathutils import Matrix, Vector

os.environ["CJ_HOOGTE"] = os.environ.get("CJ_TOETS_HOOGTE", "220")
HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "proef_mens.py"), encoding="utf-8").read().replace("\nmain()\n", "\n")
M = {"__name__": "proef_mens", "__file__": os.path.join(HIER, "proef_mens.py")}
exec(compile(_src, "proef_mens.py", "exec"), M)
A = M["A"]
FOUT = []


def log(t):
    print(f"[cj-mens-t] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def richt(rig, naam, doel):
    """Draai het posebot om zijn kop tot het naar doel wijst (wereldrichting; de rig staat op de oorsprong)."""
    pb = rig.pose.bones[M["botnaam"](naam)]
    kop = pb.head.copy()
    q = (pb.tail - pb.head).normalized().rotation_difference(Vector(doel).normalized())
    pb.matrix = Matrix.Translation(kop) @ q.to_matrix().to_4x4() @ Matrix.Translation(-kop) @ pb.matrix
    bpy.context.view_layer.update()


def t_pose(ob, rig):
    for o in bpy.context.scene.objects:
        o.select_set(False)
    ob.select_set(True)
    rig.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    check(len(ob.vertex_groups) >= 10, f"automatische gewichten ({len(ob.vertex_groups)} groepen)")
    bpy.ops.object.mode_set(mode="POSE")
    for kn, s in (("Left", 1), ("Right", -1)):
        richt(rig, kn + "Arm", (s, 0, 0))
        richt(rig, kn + "ForeArm", (s, 0, 0))
        richt(rig, kn + "UpLeg", (0, 0, -1))
        richt(rig, kn + "Leg", (0, 0, -1))
    bpy.ops.object.mode_set(mode="OBJECT")
    pb = rig.pose.bones[M["botnaam"]("LeftArm")]
    check(abs(pb.tail.z - pb.head.z) < 0.5, f"bovenarm horizontaal in de pose (kop z {pb.head.z:.1f}, staart z {pb.tail.z:.1f})")
    check(abs(rig.data.bones[M["botnaam"]("LeftArm")].tail_local.z - pb.head.z) > 10,
          "rust blijft de A-houding (zoals een Mixamo-FBX met een pose)")


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, pad = args[0], args[1]
    A["installeer"](zip_pad)
    A["leeg"]()
    ob, punten = M["laad_mens"](pad)
    st = A["mesh_staat"](ob)
    if st["open_randen"] or st["randen_3plus"]:
        A["actief"](ob)
        bpy.ops.click_joints.maak_gesloten()
        nieuw = bpy.context.view_layer.objects.active
        if nieuw is not ob:
            bpy.data.objects.remove(ob)
            ob = nieuw
    naam = ob.name
    rig = M["maak_rig"](punten)
    t_pose(ob, rig)
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    A["actief"](ob)
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {str(e).strip()[:300]}"
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    ges = importlib.import_module("bl_ext.user_default.click_joints.gesloten")
    rigm = importlib.import_module("bl_ext.user_default.click_joints.betaald.rig")
    # In 4.2 snijdt Figure from rig soms op een dichte kopie ("on a watertight copy"); dan heet de figuur anders.
    eerste = next((o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get() and o.type == "MESH"), None)
    if eerste is not None:
        naam = fig.figuur_naam(eerste)
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
    per = {x["naam"]: x for x in alle}
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
    over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), "") or ""
    log(f"uitslag={r} gewrichten={len(alle)}: {[fig.regel(x) for x in alle]}")
    log(f"overgeslagen: {over}")
    if bpy.app.version < (4, 5, 0):
        check(len(alle) >= 3, f"4.2: minstens 3 gewrichten ({len(alle)})")
    else:
        check(len(alle) >= 8, f"minstens 8 gewrichten in T-pose ({len(alle)})")
        for n in ("Left elbow", "Right elbow", "Left knee", "Right knee",
                  "Left shoulder", "Right shoulder", "Left hip", "Right hip"):
            check(n in per, f"{n} geplaatst in T-pose")
        pb = rig.pose.bones[M["botnaam"]("LeftArm")]
        x = per.get("Left shoulder")
        if x is not None:
            p = Vector(x["punt"])
            check(abs(p.z - pb.head.z) <= 8.0, f"linkerschouder op de horizontale bovenarm (punt z {p.z:.1f}, bot z {pb.head.z:.1f})")
    for n in ("Left elbow", "Right elbow", "Left knee", "Right knee", "Neck",
              "Left shoulder", "Right shoulder", "Left hip", "Right hip"):
        if n not in per:
            check(f"{n} (" in over, f"{n} niet geplaatst maar wel met reden genoemd")
    for o in delen:
        ok, _fout = ges.is_gesloten(o.data)
        check(ok, f"deel {o.name} gesloten")
        check(rigm.stukken(o) == 1, f"deel {o.name} is één stuk ({rigm.stukken(o)})")
    log(f"KLAAR {len(FOUT)} FOUT")


main()
