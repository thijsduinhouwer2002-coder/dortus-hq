"""Toets 9 dec (scharnier_buig.py), de melding: Place hinge op een buis die scherp geknikt is (straal 5 mm, knik
van 47 graden in het YZ-vlak: bovenstuk 40 mm naar (0, -0,866, 0,5), onderstuk 40 mm naar (0, 0,956, 0,292)).
As-bron View direction, kijk langs X (de buigas), cursor zonder rotatie in de knik (Z omhoog).
Gemeten 9 dec (Blender 4.2.23): de lidas uit de vorm is duidelijk (0, 0,996, -0,087), maar ook daarlangs en
gespiegeld zaagt de sleuf maar 1,5 mm diep in de binnenbocht (nodig ±9), dus er past geen scharnier.
Voor de reparatie: "Tight: too little limb past this joint ... Try a spot further from the end", terwijl er aan
beide kanten 40 mm lid zit. Eisen: (a) View direction: geweigerd met scharnier_buig.MELDING_BUIG (kijk langs de
buigas, cursor in het midden), niet meer "further from the end"; (b) as-bron Cursor op dezelfde plek: nog steeds
TIGHT_KORT (daar verandert niets). Het plaatsen zelf op een echte gebogen elleboog: toetsen_mens_buig.py."""
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

import figuren
from hulp_scharnier import cursor as _cursor

BOVEN = Vector((0.0, -0.866, 0.5))
ONDER = Vector((0.0, 0.956, 0.292))


def gebogen_lid(naam="knik", r=5.0, lengte=40.0, knokkel=1.0):
    bm = bmesh.new()
    for d in (BOVEN, ONDER):
        d = d.normalized()
        rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r, depth=lengte,
                              matrix=Matrix.Translation(d * (lengte / 2)) @ rot)
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=r * knokkel, matrix=Matrix.Identity(4))
    ruw = figuren._object(naam + "_ruw", bm)
    m = ruw.modifiers.new("v", "REMESH")
    m.mode, m.voxel_size = "VOXEL", 0.4
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ruw.evaluated_get(dg))
    bpy.data.objects.remove(ruw)
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def _plaats(as_bron):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar = 0.2, as_bron, False
    lid = gebogen_lid()
    figuren.maak_actief(lid)
    _cursor((0.0, 0.0, 0.0), Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)))  # zonder rotatie
    try:
        r = bpy.ops.click_joints.plaats_scharnier(stand="115", kijk_richting=(1.0, 0.0, 0.0), kijk_omhoog=(0.0, 0.0, 1.0))
    except RuntimeError as e:
        r = f"fout {str(e).strip()[:200]}"
    return r, lid


def toets(stap, eigen):
    neus = sys.modules[eigen + ".betaald.scharnier_neus"]
    buig = sys.modules.get(eigen + ".betaald.scharnier_buig")
    r, lid = _plaats("KIJK")
    stap("Place hinge op een scherp geknikte buis (View direction): weigering zegt kijk langs de buigas",
         r == {"CANCELLED"} and buig is not None and lid.get("cj_weigering") == buig.MELDING_BUIG,
         f"{r} {lid.get('cj_weigering')}")
    stap("  niet meer 'Try a spot further from the end'", "further from the end" not in (lid.get("cj_weigering") or ""),
         str(lid.get("cj_weigering")))
    r2, lid2 = _plaats("CURSOR")
    stap("Place hinge op een scherp geknikte buis (as-bron Cursor): blijft TIGHT_KORT",
         r2 == {"CANCELLED"} and lid2.get("cj_weigering") == neus.TIGHT_KORT, f"{r2} {lid2.get('cj_weigering')}")
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
