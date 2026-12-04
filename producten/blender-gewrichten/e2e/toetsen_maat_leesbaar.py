"""Pro 1.2.10, issue 412 (kopersreis Iris 28 nov), aangeroepen vanuit test_betaald.

Een STL in mm (238 mm) in een standaardscene (meters) is 238 eenheden = 238.000 mm. Het paneel schreef
"Mesh is 2.38e+05 mm in size" en Convert to mm "(was 2.38e+05 mm)". Pro omhult schaal.maat_mm (betaald/leesbare_maat.py);
deze toets gebruikt precies de opmaak van paneel.py regel 84 en van de operator, en draait Convert to mm echt."""
import sys

import bmesh
import bpy

import figuren


def toets(stap, eigen):
    schaal = sys.modules[eigen + ".schaal"]
    lm = sys.modules[eigen + ".betaald.leesbare_maat"]
    for mm, verwacht in ((238000.0, "238,000"), (80000.0, "80,000"), (2500.0, "2,500"), (238.0, "238"),
                         (12.5, "12.5"), (0.08, "0.08"), (0.00002, "less than 0.0001")):
        tekst = f"{lm.Maat(mm):.4g}"
        stap(f"maat {mm!r} mm leest als '{verwacht}' (zonder e+), gekregen '{tekst}'",
             tekst == verwacht and "e+" not in tekst and "e-" not in tekst)
    stap("Pro omhult schaal.maat_mm zolang hij aan staat", schaal.maat_mm is lm.maat_mm_leesbaar)

    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.meter_scene()
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=238.0)
    ob = figuren._object("stl_238", bm)
    figuren.maak_actief(ob)
    bpy.context.view_layer.update()
    sc = bpy.context.scene
    paneel = f"Mesh is {schaal.maat_mm(ob, sc):.4g} mm in size"  # zelfde opmaak als paneel.py regel 84
    stap(f"paneel zegt de maat zonder e+: '{paneel}'", paneel == "Mesh is 238,000 mm in size", paneel)
    stap("waarschuwing en knop Convert to mm staan er nog", schaal.buiten_bereik(ob, sc)
         and bpy.ops.click_joints.zet_om_mm.poll())
    uitslag = bpy.ops.click_joints.zet_om_mm()
    omgezet = list(sc.get("cj_schaal_omgezet", []))
    # De operator schrijft "(was {oud:.4g} mm)" met oud = schaal.maat_mm(...), dus een Maat; in de .blend staat een
    # gewone float, daarom hier opnieuw als Maat (zoals de operator hem had).
    melding = (f"the mesh now measures {schaal.maat_mm(ob, sc):.1f} mm (was {lm.Maat(omgezet[0]):.4g} mm)"
               if len(omgezet) == 2 else "")
    oud = f"{lm.Maat(omgezet[0]):.4g}" if omgezet else ""
    stap(f"Convert to mm werkt en zegt 'was 238,000 mm': {uitslag} {omgezet} '{oud}'",
         uitslag == {"FINISHED"} and len(omgezet) == 2 and abs(omgezet[1] - 238.0) < 1e-3 and oud == "238,000",
         melding)
    bpy.data.objects.remove(ob)
    figuren.mm_scene()
