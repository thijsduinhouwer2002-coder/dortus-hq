"""Pro 1.2.10, issue 411 (kopersreis Iris 28 nov), aangeroepen vanuit test_betaald.

Cursor to Selected op een lus van een strak laagpoly lid zet de cursor precies op de as. Daar liep een van de vier
stralen in scharnier_vorm.maten precies door een ribbe tussen twee vlakken en miste: "Put the 3D cursor inside the
mesh". Nagespeeld zoals bij Iris: been met 48 zijden, straal 21 mm, langs Z, as op x = -22,4 en y = 0, cursor-Z
langs het been, Knee met as-bron 3D cursor, op z = -100 en z = -97,3 (beide gaven de melding), en 0,3 mm naast de
as (dat werkte al)."""

import bmesh
import bpy
from mathutils import Matrix, Vector

import figuren


def _been():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm = 0.2
    inst.as_bron = "CURSOR"
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=21.0, radius2=21.0, depth=200.0)
    bm.transform(Matrix.Translation((-22.4, 0.0, -100.0)))
    me = bpy.data.meshes.new("been")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("been", me)
    bpy.context.scene.collection.objects.link(ob)
    figuren.maak_actief(ob)
    return ob


def toets(stap, eigen):
    for p, deel in (((-22.4, 0.0, -100.0), "KNEE"), ((-22.4, 0.0, -97.3), "KNEE"), ((-22.0, 0.3, -100.0), "KNEE"),
                    ((-22.4, 0.0, -100.0), "ELBOW"), ((-22.4, 0.0, -100.0), "ANKLE")):
        _been()
        c = bpy.context.scene.cursor
        c.location = p
        c.rotation_mode = "QUATERNION"
        c.rotation_quaternion = Vector((0, 0, 1)).to_track_quat("Z", "Y")
        try:
            uitslag = bpy.ops.click_joints.plaats_preset(deel=deel)
            melding = ""
        except RuntimeError as fout:
            uitslag, melding = {"CANCELLED"}, str(fout).strip()
        a, b = bpy.data.objects.get("been_A"), bpy.data.objects.get("been_B")
        stap(f"{deel.lower()} met de cursor op de as van een laagpoly been {p}: Hinge placed",
             uitslag == {"FINISHED"} and a is not None and b is not None and b.get("cj_soort") != "KOGEL",
             f"{uitslag} {melding} delen {[o.name for o in bpy.data.objects if o.get('cj_deel')]}")
    # Kan-punt automatische keurder 20:12: een cursor echt buiten het been houdt de eerlijke melding.
    _been()
    c = bpy.context.scene.cursor
    c.location = (40.0, 0.0, -100.0)  # 41,4 mm naast de as, straal 21 mm
    c.rotation_mode = "QUATERNION"
    c.rotation_quaternion = Vector((0, 0, 1)).to_track_quat("Z", "Y")
    try:
        uitslag, melding = bpy.ops.click_joints.plaats_preset(deel="KNEE"), ""
    except RuntimeError as fout:
        uitslag, melding = {"CANCELLED"}, str(fout).strip()
    stap("knie met de cursor buiten het been: geen gewricht", uitslag != {"FINISHED"}
         and bpy.data.objects.get("been_A") is None, f"{uitslag} {melding}")
