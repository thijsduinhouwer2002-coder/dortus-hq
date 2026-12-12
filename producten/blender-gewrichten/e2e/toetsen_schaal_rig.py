"""Pro 1.2.27 (12 dec, Pro-koper met MakeHuman-FBX in Blender 4.2), aangeroepen vanuit test_betaald.

Zijn figuur staat in Blender 17,48 m hoog. Convert to mm maakte er 17,5 mm van (mm gaat voor in de gratis schaal.py) en
dan gaf elk gewricht "Too thin". Pro omhult schaal.beste_keuze (betaald/schaal_rig.py): een mesh aan een rig kiest de
grootste maat binnen 5 tot 500 mm. Een losse STL blijft de gratis keuze. Deze toets drukt Convert to mm echt."""
import sys

import bmesh
import bpy

import figuren


def _blok(naam, maat, rig):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=maat)
    ob = figuren._object(naam, bm)
    arm = None
    if rig == "ouder":
        arm = bpy.data.objects.new(naam + "_rig", bpy.data.armatures.new(naam + "_rig"))
        bpy.context.scene.collection.objects.link(arm)
        ob.parent = arm
    elif rig == "modifier":
        arm = bpy.data.objects.new(naam + "_rig", bpy.data.armatures.new(naam + "_rig"))
        bpy.context.scene.collection.objects.link(arm)
        ob.modifiers.new("Armature", "ARMATURE").object = arm
    figuren.maak_actief(ob)
    bpy.context.view_layer.update()
    return ob, arm


def toets(stap, eigen):
    schaal = sys.modules[eigen + ".schaal"]
    sr = sys.modules[eigen + ".betaald.schaal_rig"]
    stap("Pro omhult schaal.beste_keuze zolang hij aan staat", schaal.beste_keuze is sr.beste_keuze_rig)
    for label, maat, rig, verwacht_mm in (("figuur 17,48 m, rig als ouder", 17.48, "ouder", 174.8),
                                         ("figuur 17,48 m, Armature-modifier", 17.48, "modifier", 174.8),
                                         ("mens 1,65 m aan rig", 1.65, "ouder", 165.0),
                                         ("STL 32 mm zonder rig", 32.0, None, 32.0),
                                         ("cm-model 16,5 zonder rig", 16.5, None, 16.5)):
        for ob in list(bpy.data.objects):
            bpy.data.objects.remove(ob)
        figuren.meter_scene()
        ob, arm = _blok("schaalrig", maat, rig)
        r = bpy.ops.click_joints.zet_om_mm() if bpy.ops.click_joints.zet_om_mm.poll() else "niet beschikbaar"
        na = float(schaal.maat_mm(ob, bpy.context.scene))
        print(f"[cj-e2e] SCHAALRIG {label}: {r} eenheidschaal={bpy.context.scene.unit_settings.scale_length} na={na:.4g} mm",
              flush=True)
        stap(f"Convert to mm, {label}: {verwacht_mm} mm (gekregen {na:.4g})",
             r == {"FINISHED"} and abs(na - verwacht_mm) < 1e-4 * verwacht_mm)
        stap(f"Convert to mm, {label}: figuur zelf niet veranderd", abs(max(ob.dimensions) - maat) < 1e-5 * maat)
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
