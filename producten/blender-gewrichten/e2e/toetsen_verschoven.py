"""Toets (14 dec, 0.1.12): Place joint op een staaf die niet op de wereldoorsprong ligt.

Fout in 0.1.11 (GEZIEN lokaal in 4.2.23 en 5.3.0): een staaf met 5 mm straal gaf "Too thin" (rood, wand -1, "the joint
sticks out of the mesh") zodra hij 30 mm opzij van de oorsprong lag, als verschoven object en als verschoven meshdata;
op de oorsprong en 30 mm langs Z ging het goed. Oorzaak: BVHTree.ray_cast mist soms een straal die precies over een
rand van de mesh loopt (hier de rij punten onderaan de staaf, in hetzelfde vlak als een straal van de trechtermeting).
Op de oorsprong zijn die coördinaten precies 0 en rekent Blender exact; 30 mm verder geeft afronding een gaatje tussen
twee driehoeken. Eén gemiste straal maakte van de hele passing "sticks out". Sinds 0.1.12 probeert passing.straal een
gemiste straal opnieuw met een heel klein beetje gedraaide richting (zie passing.py).

Eis: elke plek hieronder geeft precies twee delen en Good fit, net als op de oorsprong."""
import bpy
from mathutils import Vector

import figuren
from hulp import delen, log, stap, weg

PLEKKEN = (
    ("oorsprong", (0, 0, 0), (0, 0, 0)),
    ("object 30 mm langs Y", (0, 30, 0), (0, 0, 0)),
    ("object 30 mm langs Z", (0, 0, 30), (0, 0, 0)),
    ("object schuin verschoven", (12.5, 30, -7), (0, 0, 0)),
    ("meshdata 30 mm langs Y", (0, 0, 0), (0, 30, 0)),
)


def een(label, ob_plek, mesh_plek):
    ob = figuren.staaf("staaf_verschoven", 5.0)
    if Vector(mesh_plek).length:
        for v in ob.data.vertices:
            v.co += Vector(mesh_plek)
    ob.location = ob_plek
    midden = Vector(ob_plek) + Vector(mesh_plek)
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.kogel_mm, inst.soort, inst.as_bron, inst.kogel_auto = 0.2, 5.0, "KOGEL", "CURSOR", False
    figuren.zet_cursor(tuple(midden), (1, 0, 0))
    figuren.maak_actief(ob)
    bpy.ops.click_joints.plaats()
    lijst = delen()
    rood = [o for o in bpy.context.scene.objects if o.get("cj_passing") == "rood"]
    passing = sorted({o.get("cj_passing") for o in lijst})
    log(f"VERSCHOVEN {label}: delen={len(lijst)} passing={passing} rood={[o.get('cj_wand_mm') for o in rood]}")
    stap(f"verschoven staaf, {label}: twee delen", len(lijst) == 2)
    stap(f"verschoven staaf, {label}: Good fit", passing == ["groen"] and not rood)
    weg(lijst + rood)
    if ob.name in bpy.data.objects:
        weg([ob])


def cilinder(plek):
    """Standaardcilinder van Blender (Add > Mesh > Cylinder, 32 punten), 12 mm dik, rechtop, Auto aan. In 0.1.11 rood
    op elke plek behalve de oorsprong (GEZIEN 14 dec, 5.3.0)."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=6, depth=40, location=plek)
    ob = bpy.context.active_object
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.soort, inst.as_bron, inst.kogel_auto = 0.2, "KOGEL", "CURSOR", True
    figuren.zet_cursor(plek, (0, 0, 1))
    figuren.maak_actief(ob)
    bpy.ops.click_joints.plaats()
    lijst = delen()
    rood = [o for o in bpy.context.scene.objects if o.get("cj_passing") == "rood"]
    passing = sorted({o.get("cj_passing") for o in lijst})
    log(f"VERSCHOVEN cilinder {plek}: delen={len(lijst)} passing={passing} rood={[o.get('cj_wand_mm') for o in rood]}")
    stap(f"standaardcilinder op {plek}: twee delen en Good fit", len(lijst) == 2 and passing == ["groen"] and not rood)
    inst.kogel_auto = False
    weg(lijst + rood)
    if ob.name in bpy.data.objects:
        weg([ob])


def alles():
    figuren.mm_scene()
    for o in list(bpy.context.scene.objects):
        o.hide_set(True)
    for label, ob_plek, mesh_plek in PLEKKEN:
        een(label, ob_plek, mesh_plek)
    for plek in ((0, 0, 0), (30, 0, 0), (17, -23, 40)):
        cilinder(plek)
