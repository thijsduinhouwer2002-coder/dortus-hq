"""Toets Pro 1.1 stap 2b: "Figure from rig" op een figuur met twee benen uit één stuk en een kleine rig.

Figuur zoals toetsen_een_lid (benen r 7 mm, 18 mm uit elkaar, romp), Armature-modifier naar een rig met
thigh.L/R en shin.L/R (knie op z = 30). Op shin.L Limit Rotation X 0 tot 120 graden, op shin.R niets.
Heupen staan in de rig maar liggen in de romp-overgang: die mogen eerlijk overgeslagen worden of lukken; de toets
eist alleen de knieën. Eisen:
- naamregels (lijst in toets_namen.py): Mixamo met elk voorvoegsel, Rigify, Unreal, Character Creator, VRoid, Biped, Daz en gewone namen herkend, Hips/Spine/LeftHand niet;
- Left knee: scharnier met eindstop 120 (stand 120), label "from rig", buigkant = +Z van het bot;
- Right knee: shin.R heeft alleen een grens in wereldruimte (telt niet), dus spiegelen: hetzelfde bereik als links
  (120), label "mirrored" (hoofdchat 16 nov, spiegelen); spiegel_stops los getoetst (eigen grens gaat voor,
  zonder grens aan beide kanten blijft het preset, nek zonder kant blijft preset);
- alle delen gesloten, het rechteronderbeen is een eigen deel (de linkerknie sneed niet door het rechterbeen);
- samenvatting noemt "1 range from your rig" (of meer als een heup ook lukt, nooit meer dan het aantal scharnieren);
- zonder rig: geweigerd met een melding.
Gebruik: blender -b --factory-startup --python e2e/toetsen_rig.py -- <betaalde zip>
"""
import importlib
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

FOUT = []


def log(t):
    print(f"[cj-rig] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def leeg():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"


def figuur():
    bm = bmesh.new()
    for x in (-9.0, 9.0):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=7, radius2=7, depth=60,
                              matrix=Matrix.Translation((x, 0, 30)))
        bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((x, -4, 2)) @ Matrix.Diagonal((11, 16, 4, 1)))
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, 75)) @ Matrix.Diagonal((34, 16, 34, 1)))
    me = bpy.data.meshes.new("pop_bron")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("pop_bron", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("vox", "REMESH")
    r.mode, r.voxel_size = "VOXEL", 0.5
    dg = bpy.context.evaluated_depsgraph_get()
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    uit = bpy.data.objects.new("pop", me2)
    bpy.context.scene.collection.objects.link(uit)
    return uit


def rig(mesh):
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    for kant, x in (("L", -9.0), ("R", 9.0)):
        dij = data.edit_bones.new(f"thigh.{kant}")
        dij.head, dij.tail = (x + 0.031, 0.137, 58.07), (x + 0.031, 0.137, 30.071)
        scheen = data.edit_bones.new(f"shin.{kant}")
        scheen.head, scheen.tail = (x + 0.031, 0.137, 30.071), (x + 0.031, 0.137, 6.0)
        scheen.parent = dij
    bpy.ops.object.mode_set(mode="OBJECT")
    c = arm.pose.bones["shin.L"].constraints.new("LIMIT_ROTATION")
    c.use_limit_x, c.min_x, c.max_x = True, 0.0, math.radians(120)
    c.owner_space = "LOCAL"  # zoals in echte rigs; in wereldruimte draait de grens het bot weg
    w = arm.pose.bones["shin.R"].constraints.new("LIMIT_ROTATION")  # wereldruimte: moet genegeerd worden
    w.use_limit_x, w.min_x, w.max_x, w.owner_space = True, 0.0, math.radians(200), "WORLD"
    w.mute = True  # niet laten draaien, alleen kijken of grens_x hem overslaat (gedempt telt ook niet)
    mod = mesh.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    return arm


def gesloten(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    fout = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    bm.free()
    return fout == 0


def bron_eenheid(rigm):
    """Blender-eenheden per mm in deze scene."""
    from importlib import import_module
    return import_module(rigm.__package__.rsplit(".", 1)[0] + ".eigenschappen").eenheid_per_mm(bpy.context.scene)


def main():
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    rigm = importlib.import_module("bl_ext.user_default.click_joints.betaald.rig")
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    log(f"Blender {bpy.app.version_string}")
    # Eén lijst met de toets zonder Blender (e2e/toets_namen.py, #526: ook elk Mixamo-voorvoegsel)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from toets_namen import toets
    regels = []
    n, fout = toets(rigm.herken, rigm.knie_kanten, regels.append)
    for r in regels:
        if "FOUT" in r:
            log(r)
    check(fout == 0, f"naamregels in Blender: {n} namen, {fout} FOUT")
    sp = rigm.spiegel_stops({"Left knee": (120, 1), "Right knee": None, "Left elbow": None, "Right elbow": None,
                             "Left hip": None, "Neck": None})
    check(sp["Right knee"] == ((120, 1), "mirrored") and sp["Left knee"] == ((120, 1), "from rig"),
          f"spiegelen knie {sp['Right knee']}")
    check(sp["Left elbow"] == (None, "preset") and sp["Right elbow"] == (None, "preset") and sp["Neck"] == (None, "preset"),
          "zonder grens aan beide kanten blijft het preset")
    sp2 = rigm.spiegel_stops({"Left knee": (120, 1), "Right knee": (100, 1)})
    check(sp2["Right knee"] == ((100, 1), "from rig"), f"eigen grens gaat voor spiegelen {sp2}")
    # run 16: leesbare reden voor een heup die nergens lukt; andere meldingen blijven
    check("legs touch" in rigm.kogel_reden("HIP", "nothing was cut") and "legs touch" in rigm.kogel_reden("HIP", None)
          and "legs touch" in rigm.kogel_reden("HIP", "too thin here for a ball joint"), "heup: leesbare reden")
    check(rigm.kogel_reden("KNEE", "nothing was cut") == "nothing was cut"
          and rigm.kogel_reden("HIP", "the cut left a loose piece here, place it by hand").startswith("the cut left"),
          "andere gewrichten en meldingen ongewijzigd")
    check("neck" in rigm.kogel_reden("NECK", None) and "neck" in rigm.kogel_reden("NECK", "nothing was cut")
          and rigm.kogel_reden("NECK", "the cut left a loose piece here, place it by hand").startswith("the cut left"),
          "nek: leesbare reden in plaats van 'not placed'")
    # 1.2.4 (rechterknie kleding 4.2): mislukt de snede op de eerste plek, dan wint die reden, niet de noodplek
    tight = "Tight: too little limb past this joint to click. Try a spot further from the end"
    over = "The parts overlap before they move; the mesh is unchanged."
    check(rigm.reden_eerste(over, tight) == over
          and rigm.reden_eerste("The cut gave no watertight parts (bad edges: part A 3, part B 0)", tight).startswith("The cut gave")
          and rigm.reden_eerste("The cut failed; the mesh is unchanged.", tight).startswith("The cut failed"),
          "eerste plek: misgelukte snede wint van de noodplek")
    check(rigm.reden_eerste("Too thin here for a hinge. Try a thicker spot", tight) == tight
          and rigm.reden_eerste(None, tight) == tight and rigm.reden_eerste(over, None) == over,
          "andere eerste redenen: de oude volgorde blijft")
    g36 = rigm.geen_ruimte("too close to another joint, keep 36 mm apart", "Left hip", 38.0)
    check(g36 is not None and "next to the knee" in g36, f"36 mm op een dij van 38: geen ruimte ({g36})")
    check(rigm.geen_ruimte("too close to another joint, keep 20 mm apart", "Left hip", 38.0) is None,
          "20 mm op een dij van 38: oude melding blijft")

    leeg()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    zonder = figuur()
    bpy.context.view_layer.objects.active = zonder
    r = bpy.ops.click_joints.figuur_uit_rig()
    check(r == {"CANCELLED"}, f"zonder rig geweigerd ({r})")

    leeg()
    mesh = figuur()
    arm = rig(mesh)
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    lijst = rigm.gewrichten(arm)
    log(f"gewrichten in de rig: {lijst}")
    check([x[2] for x in lijst] == ["Left hip", "Left knee", "Right hip", "Right knee"], "vier gewrichten herkend")
    pb = arm.pose.bones["shin.L"]
    bz = ((arm.matrix_world @ pb.matrix).to_3x3() @ Vector((0, 0, 1))).normalized()
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {e}"
    check(r == {"FINISHED"}, f"Figure from rig ({r})")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, "pop")
    for rec in alle:
        log(f"regel: {fig.regel(rec)}")
    per_naam = {x["naam"]: x for x in alle}
    lk, rk = per_naam.get("Left knee"), per_naam.get("Right knee")
    check(lk is not None and lk["soort"] == "HINGE" and lk["herkomst"] == "from rig"
          and lk["graden"] is not None and 118.0 <= lk["graden"] <= 120.2, f"Left knee uit de rig: {lk}")
    overgeslagen = next((o.get("cj_rig_overgeslagen", "") for o in bpy.context.scene.objects
                         if o.get("cj_figuur") == "pop" and o.get("cj_deel")), "")
    # Was BEKEND in 4.2 (Exact-solver: open randen bij de tweede knie); sinds de herkansing met een verschoven
    # snijvlak (scharnier.py, 16 nov run 4) moet hij in alle versies lukken.
    if rk is None and bpy.app.version < (4, 5, 0):
        # BEKEND 4.2 (alleen Exact-solver): de tweede knie met eindstop 120 geeft soms open randen, ook na de
        # herkansing (bij 135 lukte die wel). Zelfde bekende fout als in toetsen_rig_armen; plan punt 3.
        log(f"BEKEND 4.2: Right knee niet geplaatst ({overgeslagen})")
        check("Right knee (" in overgeslagen, "4.2: Right knee overgeslagen met een reden")
    else:
        check(rk is not None and rk["soort"] == "HINGE" and rk["herkomst"] == "mirrored"
              and rk["graden"] is not None and 118.0 <= rk["graden"] <= 120.2, f"Right knee gespiegeld: {rk} ({overgeslagen})")
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "pop" and o.get("cj_deel")
             and o.visible_get()]
    check(all(gesloten(o) for o in delen), f"alle {len(delen)} delen gesloten")
    links = [o for o in delen if o.get("cj_naam") == "Left knee" and o.get("cj_deel") == "B"]
    if links:
        b = links[0]
        check(int(b.get("cj_stand", 0)) == 120, f"Left knee stand {b.get('cj_stand')}")
        buig = Vector(b["cj_buigkant"])
        check(buig.dot(bz) > 0.99, f"buigkant langs +Z van het bot ({tuple(round(c, 3) for c in buig)})")
        xs = [(b.matrix_world @ v.co).x for v in b.data.vertices]
        check(max(xs) < 0.0, f"linkeronderbeen alleen links (max x {max(xs):.2f})")
    else:
        check(False, "deel B van de linkerknie gevonden")
    rechts = [o for o in delen if o.get("cj_naam") == "Right knee" and o.get("cj_deel") == "B"]
    if rechts:
        xs = [(rechts[0].matrix_world @ v.co).x for v in rechts[0].data.vertices]
        check(min(xs) > 0.0, f"rechteronderbeen alleen rechts (min x {min(xs):.2f})")
    # #858: nette namen na Figure from rig ("pop left shin", geen "pop_A_A_A"), ook na een tweede keer de knop.
    import re

    def namen_ok(wanneer):
        zicht = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "pop" and o.get("cj_deel")
                 and o.visible_get()]
        namen = sorted(o.name for o in zicht)
        log(f"delen {wanneer}: {namen}")
        check(namen and all(n.startswith("pop ") and not re.search(r"_[AB](_|$)|\.\d{3}$", n) for n in namen)
              and len(set(namen)) == len(namen), f"nette namen {wanneer}: {namen}")
        return zicht

    namen_ok("na de eerste keer")
    if links:
        check(links[0].name == "pop left shin", f"linkeronderbeen heet 'pop left shin' ({links[0].name})")
    check("pop body" in bpy.data.objects and bpy.data.objects["pop body"].visible_get(), "romp heet 'pop body'")
    actief = bpy.context.view_layer.objects.active
    try:
        r2 = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r2 = f"fout {e}"
    log(f"tweede keer Figure from rig op {getattr(actief, 'name', None)}: {r2}")
    namen_ok("na de tweede keer")
    tekst = fig.samenvatting(alle)
    n_rig = sum(1 for x in alle if x["herkomst"] in ("from rig", "mirrored"))
    log(f"samenvatting: {tekst}; overgeslagen: {delen[0].get('cj_rig_overgeslagen') if delen else None}")
    check(n_rig >= 1 and n_rig <= sum(1 for x in alle if x["soort"] == "HINGE") and " rig" in tekst and ("mirror" in tekst or rk is None),
          f"samenvatting '{tekst}'")
    # 12 dec (Pro-koper, Blender 4.2): een figuur van ±9 mm geeft geen gewrichten; de melding noemt dan de maat
    leeg()
    bpy.context.scene.unit_settings.scale_length = 0.0001  # 1 eenheid = 0,1 mm: de pop is ±9 mm
    klein = figuur()
    rig(klein)
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    klein.select_set(True)
    bpy.context.view_layer.objects.active = klein
    try:
        r3 = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r3 = f"fout {e}"
    nu = bpy.context.view_layer.objects.active  # 25 dec: zonder gewrichten bleef er soms niets gekozen, alle knoppen grijs
    check(nu is not None and nu.type == "MESH" and nu.visible_get(), f"9 mm: het model is nog gekozen ({nu})")
    t3 = rigm.met_maat("No joints placed", klein, bpy.context.scene)
    log(f"figuur van 9 mm: {r3}; melding '{t3}'")
    check(r3 == {"CANCELLED"} and t3.startswith("No joints placed. The whole mesh is only")
          and "Unit Scale" in t3 and not t3.endswith("."), f"9 mm: melding noemt de maat ({t3})")
    bpy.context.scene.unit_settings.scale_length = 0.001
    check(rigm.met_maat("No joints placed", klein, bpy.context.scene) == "No joints placed",
          "gewone maat: melding ongewijzigd")
    # 25 dec (Avatar_Orion.vrm): losse haarpunten die al in het model zaten, telden als "loose piece" van de snede
    def blokken(naam, n, letter=None):
        bm = bmesh.new()
        for i in range(n):
            bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((3.0 * i, 0.0, 0.0)))
        me = bpy.data.meshes.new(naam)
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(naam, me)
        if letter:
            ob["cj_deel"] = letter
        return ob
    heel, los = blokken("heel", 1), blokken("los", 3)
    een, drie, vier = blokken("een", 1, "B"), blokken("drie", 3, "A"), blokken("vier", 4, "A")
    check(not rigm.los_door_snede([drie, een], los), "drie losse stukken in het model, snede schoon: geen los stuk")
    check(rigm.los_door_snede([vier, een], los), "drie losse stukken in het model, snede maakt er een bij: los stuk")
    check(rigm.los_door_snede([drie, een], heel), "model uit een stuk, deel A uit drie: los stuk")
    # Keuring 25 dec: verdween een kruimel van het model in de snede, dan bleef een losgesneden brok ongemerkt zitten.
    def doos(naam, dozen, letter=None):
        import bmesh
        bm = bmesh.new()
        for x, z, maat in dozen:
            bmesh.ops.create_cube(bm, size=maat, matrix=Matrix.Translation((x, 0, z)))
        me = bpy.data.meshes.new(naam)
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(naam, me)
        bpy.context.scene.collection.objects.link(ob)
        if letter:
            ob["cj_deel"] = letter
        return ob
    u = bron_eenheid(rigm)
    bron = doos("bron", [(0, 0, 40 * u), (60 * u, 0, 1 * u)])
    a, b = doos("a", [(0, 0, 20 * u), (30 * u, 0, 4 * u)], "A"), doos("b", [(0, 0, 18 * u)], "B")
    check(rigm.los_door_snede([a, b], bron), "kruimel van het model weg, brok van 64 mm3 los: los stuk")
    # Soldier.glb: een elleboog haalde de kruin van het hoofd, 10 mm van de hoogte.
    bron = doos("lang", [(0, 0, 40 * u), (0, 100 * u, 10 * u)])
    a, b = doos("la", [(0, 0, 40 * u)], "A"), doos("lb", [(0, 100 * u, 10 * u)], "B")
    midden = Vector((0, 0, 0))
    check(not rigm.ver_weg(bron, [a, b], u, midden, 15 * u), "niets weg: ver_weg zegt nee")
    b.data.transform(Matrix.Translation((0, 0, -2 * u)))
    check(rigm.ver_weg(bron, [a, b], u, midden, 15 * u), "2 mm van de buitenmaat weg: ver_weg zegt ja")
    check(not rigm.ver_weg(bron, [a, b], u, Vector((0, 0, 100 * u)), 30 * u), "2 mm weg bij het gewricht zelf: ver_weg zegt nee")
    log(f"KLAAR {len(FOUT)} FOUT")


if __name__ == "__main__":  # scherm_rig.py leent figuur() en rig() zonder de toets te draaien
    main()
