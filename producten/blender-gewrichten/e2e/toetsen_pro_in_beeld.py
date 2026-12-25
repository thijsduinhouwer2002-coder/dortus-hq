"""25 dec (koperscontrole), aangeroepen vanuit test_betaald: een tweede gewricht op een deel dat in beeld verschoven staat.

Na het eerste gewricht staat deel B in beeld los van deel A (Exploded view staat standaard aan) of gebogen (Bend). De koper
klikt met Shift + rechtsklik op de plek die hij ziet. Pro 1.2.30 las die plek als de echte: op een staaf van 200 mm kwam het
tweede scharnier 20,4 mm naast de cursor, met Good fit. Via de knop (in_beeld, gezet door invoke) moet het gewricht op de
plek van de cursor komen, op 0,5 mm na. Zonder in_beeld (scripts, Figure from rig) blijft de cursor de echte plek."""
import math
import sys

import bmesh
import bpy
from mathutils import Vector

import figuren
from hulp_scharnier import cursor as _cursor

EERST, TWEEDE = -50.0, 40.0
ASSEN = (Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)))


def _staaf():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.soort = 0.2, "CURSOR", True, "KOGEL"
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=64, radius1=12.0, radius2=12.0, depth=200.0)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new("staaf")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("staaf", me)
    bpy.context.scene.collection.objects.link(ob)
    figuren.maak_actief(ob)


def _knop(naam, **k):
    try:
        if naam == "PLAATS":
            return bpy.ops.click_joints.plaats(**k)
        if naam == "SCHARNIER":
            return bpy.ops.click_joints.plaats_scharnier(**k)
        return bpy.ops.click_joints.plaats_preset(deel=naam, **k)
    except RuntimeError as fout:
        print(f"[cj-betaald] melding: {fout}")
        return {"CANCELLED"}


def _geval(stap, eigen, knop, bend):
    uit_elkaar = sys.modules[eigen + ".uit_elkaar"]
    beweeg = sys.modules[eigen + ".betaald.scharnier_beweeg"]
    wat = f"in beeld, knop {knop}, Bend {bend}"
    _staaf()
    _cursor(Vector((0, 0, EERST)), *ASSEN)
    een = _knop("SCHARNIER")
    a, b = bpy.data.objects.get("staaf_A"), bpy.data.objects.get("staaf_B")
    if een != {"FINISHED"} or b is None:
        stap(f"{wat}: eerste scharnier", False, f"{een}")
        return
    if bend:
        beweeg.pose(a, b, bend)
    bpy.context.view_layer.update()
    naar_beeld = b.matrix_world @ uit_elkaar.echte_matrix(b).inverted()
    ver = (naar_beeld @ Vector((0, 0, TWEEDE)) - Vector((0, 0, TWEEDE))).length
    stap(f"{wat}: deel B staat in beeld echt verschoven", ver > 5.0, f"{ver:.1f} mm")
    figuren.maak_actief(b)
    _cursor(naar_beeld @ Vector((0, 0, TWEEDE)), *[(naar_beeld.to_3x3() @ v).normalized() for v in ASSEN])
    oud = bpy.context.scene.cursor.matrix.copy()
    twee = _knop(knop, in_beeld=True)
    nieuw = bpy.data.objects.get("staaf_B_A")
    ok = twee == {"FINISHED"} and nieuw is not None
    z = nieuw["cj_snijpunt"][2] if ok else math.nan
    stap(f"{wat}: tweede gewricht op de plek van de cursor", ok and abs(z - TWEEDE) < 0.5, f"{twee}, z {z:.2f}, bedoeld {TWEEDE}")
    stap(f"{wat}: de 3D-cursor staat nog waar hij stond",
         max(abs(x - y) for r, s in zip(oud, bpy.context.scene.cursor.matrix) for x, y in zip(r, s)) < 1e-4)


def toets(stap, eigen):
    for knop, bend in (("SCHARNIER", 0), ("SCHARNIER", 60), ("ELBOW", 0), ("SHOULDER", 0), ("PLAATS", 60)):
        _geval(stap, eigen, knop, bend)
    # Een script zonder in_beeld: de cursor is de echte plek, ook met Exploded view aan.
    _staaf()
    _cursor(Vector((0, 0, EERST)), *ASSEN)
    _knop("SCHARNIER")
    figuren.maak_actief(bpy.data.objects["staaf_B"])
    _cursor(Vector((0, 0, TWEEDE)), *ASSEN)
    uit = _knop("SCHARNIER")
    d = bpy.data.objects.get("staaf_B_A")
    stap("script zonder in_beeld: de cursor is de echte plek", d is not None and abs(d["cj_snijpunt"][2] - TWEEDE) < 0.5, f"{uit}")
