"""Toets (11 dec, MakeHuman-mens van een koper, Pro 1.2.21 op Blender 5.2.5): Figure from rig op een mesh die Check
mesh watertight noemt, met een rig waarvan de rustpose anders staat dan de pose.

De koper exporteerde een MakeHuman-mens (13.378 vlakken, één gesloten stuk) met een rig die in rust plat op de grond
ligt en pas in de pose rechtop staat. Check mesh zei "watertight", dus het paneel verborg Make watertight. Figure from
rig gaf dan 7 gewrichten en "the cut lost part of the model here" bij de rechterschouder en de nek; na Make watertight
8. Het vangnet verloren_stuk (betaald/rig.py) las de punten van de mesh in rust (mesh.data), de delen na de snede
staan in de pose. Bij een rig waarvan rust en pose verschillen lagen de proefpunten dus ergens anders dan de delen;
die punten telden niet mee, zodat het vangnet daar blind was (0%, zie (b)), niet te streng. De 2 verliezen bij de
koper kwamen van iets anders (dunne hand); met het vangnet in de pose zag de fijne mesh van de koper er 9. Ronde 1
hieronder faalde met de oude code dus niet; (b) en ronde 2 wel.

Hier hetzelfde met eigen materiaal: de MakeHuman-basis (CC0, zelfde als toetsen_mens.py) met dichte gaatjes (geen
voxel, dus Check mesh zegt watertight), de mesh in rust 90 graden plat gelegd en de rig in rust ook, en in de pose het
heupbot 90 graden terug, zodat de figuur rechtop staat. Alle punten hangen aan het heupbot.

Bij de Mixamo-rig van dezelfde koper vielen rust en pose samen en verloor de snede toch op elk gewricht een stuk van
de fijne mesh (de punten lagen in de hand); op de dichte kopie van Make watertight niet. Dat doen we in ronde 2 na:
verloren_stuk zegt "50% kwijt" zolang er op de fijne mesh gesneden wordt, en meet echt op de dichte kopie.

Eisen:
- (a) Check mesh noemt de mesh watertight, de figuur staat in de pose rechtop (hoogte in Z), de rust ligt plat;
- (b) verloren_stuk meet in de pose: met een kopie in de pose als deel is niets kwijt (hooguit 1%), met een kopie
  in de rust (plat op de grond, niet waar de figuur staat) bijna alles (minstens 80%). Met de punten uit de rust
  (vóór 11 dec) gaf dat laatste 0%;
- ronde 1, gewoon: (c) geen gewricht overgeslagen met "lost part of the model"; (d) in Blender 5.x minstens 6
  gewrichten met beide ellebogen en beide knieën, in 4.2 (alleen Exact) minstens 3 met beide ellebogen; (e) alle
  delen gesloten en elk deel één stuk;
- ronde 2, snede verliest op de fijne mesh: Figure from rig snijdt zelf een dichte kopie (origineel verborgen bewaard,
  kopie met cj_voxel en cj_bron) en haalt dan dezelfde eisen (c), (d) en (e).

Gebruik: blender -b --factory-startup --python e2e/toetsen_mens_rust.py -- <betaalde zip> <base.obj>
Uitslag: regels [cj-rust-toets], laatste regel "KLAAR n FOUT".
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

os.environ["CJ_HOOGTE"] = os.environ.get("CJ_TOETS_HOOGTE", "300")
HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "proef_mens.py"), encoding="utf-8").read().replace("\nmain()\n", "\n")
M = {"__name__": "proef_mens", "__file__": os.path.join(HIER, "proef_mens.py")}
exec(compile(_src, "proef_mens.py", "exec"), M)
A = M["A"]

FOUT = []
PLAT = Matrix.Rotation(math.radians(-90.0), 4, "X")  # rust: plat op de rug


def log(t):
    print(f"[cj-rust-toets] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def mod(naam):
    eigen = next(a.module for a in bpy.context.preferences.addons if a.module.endswith("click_joints"))
    return sys.modules[eigen + "." + naam]


def hoogte_z(ob, geëvalueerd):
    if geëvalueerd:
        dg = bpy.context.evaluated_depsgraph_get()
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        zs = [(ob.matrix_world @ v.co).z for v in me.vertices]
        ev.to_mesh_clear()
    else:
        zs = [(ob.matrix_world @ v.co).z for v in ob.data.vertices]
    return max(zs) - min(zs)


def figuur(pad):
    inst = bpy.context.scene.click_joints
    A["leeg"]()
    ob, punten = M["laad_mens"](pad)
    # Gaatjes dicht zonder voxel: de mesh blijft fijn, en Check mesh noemt hem watertight (zoals bij de koper).
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bm.to_mesh(ob.data)
    bm.free()
    # Rust plat: mesh en rig in rust 90 graden om X gedraaid.
    ob.data.transform(PLAT)
    ob.data.update()
    rig = M["maak_rig"]({k: PLAT @ v for k, v in punten.items()})
    heup = M["botnaam"]("Hips")
    groep = ob.vertex_groups.new(name=heup)
    groep.add(list(range(len(ob.data.vertices))), 1.0, "REPLACE")
    ob.modifiers.new("Armature", "ARMATURE").object = rig
    # Pose: heupbot terug rechtop (om de oorsprong; de rig staat op de oorsprong, dus armature-ruimte = wereld).
    pb = rig.pose.bones[heup]
    pb.matrix = PLAT.inverted() @ pb.matrix
    bpy.context.view_layer.update()
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    A["actief"](ob)
    return ob


def kopie_in_pose(ob, naam):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    k = bpy.data.objects.new(naam, me)
    k.matrix_world = ob.matrix_world
    bpy.context.scene.collection.objects.link(k)
    k["cj_deel"] = "A"
    return k


def ronde(label, ob):
    uitslag = bpy.ops.click_joints.figuur_uit_rig(meer=False)
    figm = mod("betaald.figuur")
    fig = next((o.get("cj_figuur") for o in bpy.context.scene.objects if o.get("cj_figuur")), None)
    lijst = figm.figuur_gewrichten(bpy.context.scene.objects, fig) if fig else []
    tekst = "; ".join(figm.regel(r) for r in lijst)
    over = next((o.get("cj_rig_overgeslagen") for o in bpy.context.scene.objects
                 if o.get("cj_rig_overgeslagen") is not None), "")
    log(f"{label}: uitslag={uitslag} gewrichten={len(lijst)}: {tekst}")
    log(f"{label}: overgeslagen: {over}")
    check("lost part of the model" not in (over or ""), f"(c) {label}: geen gewricht overgeslagen met 'lost part of the model'")
    oud = bpy.app.version < (4, 5, 0)
    nodig = ("Left elbow", "Right elbow") if oud else ("Left elbow", "Right elbow", "Left knee", "Right knee")
    minimum = 3 if oud else 6
    check(len(lijst) >= minimum and all(n in tekst for n in nodig),
          f"(d) {label}: minstens {minimum} gewrichten met {', '.join(nodig)} ({len(lijst)})")
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == fig and o.get("cj_deel") and o.visible_get()]
    staat = [A["mesh_staat"](d) for d in delen]
    check(bool(delen) and all(s["open_randen"] == 0 and s["randen_3plus"] == 0 for s in staat),
          f"(e) {label}: alle {len(delen)} delen gesloten")
    check(all(s["losse_stukken"] == 1 for s in staat),
          f"(e) {label}: elk deel één stuk ({[s['losse_stukken'] for s in staat]})")


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, pad = args[0], args[1]
    A["installeer"](zip_pad)
    ob = figuur(pad)
    bpy.ops.click_joints.controleer()
    h_pose, h_rust = hoogte_z(ob, True), hoogte_z(ob, False)
    check(bool(ob.get("cj_gesloten")) and h_pose > 250.0 and h_rust < 100.0,
          f"(a) Check mesh watertight ({ob.get('cj_gesloten')}), pose rechtop {h_pose:.0f} mm, rust plat {h_rust:.0f} mm")

    # (b) vangnet zelf: meet het in de pose?
    rigm = mod("betaald.rig")
    ver = Vector((0.0, 0.0, -1000.0))
    k = kopie_in_pose(ob, "kopie_pose")
    bpy.context.view_layer.update()
    heel = rigm.verloren_stuk(bpy.context, ob, [k], ver, 1.0)
    bpy.data.objects.remove(k)
    # Een deel op de plek van de rust (plat op de grond) is niet waar de figuur staat: dan is bijna alles kwijt.
    plat = bpy.data.objects.new("kopie_rust", ob.data.copy())
    plat.matrix_world = ob.matrix_world
    bpy.context.scene.collection.objects.link(plat)
    plat["cj_deel"] = "A"
    bpy.context.view_layer.update()
    rust = rigm.verloren_stuk(bpy.context, ob, [plat], ver, 1.0)
    bpy.data.objects.remove(plat)
    check(heel <= 0.01, f"(b) verloren_stuk, deel = kopie in de pose: {heel:.0%} kwijt (hooguit 1%)")
    check(rust >= 0.8, f"(b) verloren_stuk, deel = kopie in de rust (plat): {rust:.0%} kwijt (minstens 80%)")
    A["actief"](ob)
    ronde("ronde 1", ob)

    # Ronde 2: de snede op de fijne mesh verliest (zoals bij de Mixamo-rig van de koper), op de dichte kopie niet.
    ob = figuur(pad)
    echt = rigm.verloren_stuk
    fijn = []

    def nep(context, bron, nieuw, centrum, straal, n=400):
        if not bron.name.startswith("mens_watertight"):
            fijn.append(bron.name)
            return 0.5
        return echt(context, bron, nieuw, centrum, straal, n)

    rigm.verloren_stuk = nep
    try:
        ronde("ronde 2", ob)
    finally:
        rigm.verloren_stuk = echt
    kopie = next((o for o in bpy.data.objects if o.get("cj_bron") == "mens" and o.get("cj_voxel")), None)
    check(bool(fijn) and kopie is not None and not ob.visible_get(),
          f"(f) ronde 2: eerst op de fijne mesh ({len(fijn)} sneden), dan een dichte kopie "
          f"({kopie.name if kopie else None}), origineel verborgen bewaard ({not ob.visible_get()})")
    log(f"KLAAR {len(FOUT)} FOUT")


main()
