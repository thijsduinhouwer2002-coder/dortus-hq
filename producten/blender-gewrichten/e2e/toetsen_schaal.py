"""Toetsen voor de schaalwaarschuwing en de lege exportmap (vanuit test_achtergrond.py)."""
import bpy

import figuren
from hulp import addon, log, stap, weg


def blok(naam, maat):
    """Kubus met ribbe `maat` eenheden."""
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=maat)
    return figuren._object(naam, bm)


def ronde(label, scene_fn, maat_eenheden, verwacht_schaal, verwacht_mm, rig=False):
    schaal = addon("schaal")
    scene_fn()
    sc = bpy.context.scene
    ob = blok(f"blok_{label}", maat_eenheden)
    arm = None
    if rig:  # mesh aan een armature (als ouder, of met een Armature-modifier), zoals een FBX-figuur
        arm = bpy.data.objects.new(f"rig_{label}", bpy.data.armatures.new(f"rig_{label}"))
        sc.collection.objects.link(arm)
        if rig == "modifier":
            ob.modifiers.new("Armature", "ARMATURE").object = arm
        else:
            ob.parent = arm
    figuren.maak_actief(ob)
    bpy.context.view_layer.update()
    voor = schaal.maat_mm(ob, sc)
    waarschuw = schaal.buiten_bereik(ob, sc)
    uitslag = bpy.ops.click_joints.zet_om_mm() if waarschuw else None
    na = schaal.maat_mm(ob, sc)
    log(f"SCHAAL {label}: voor={voor:.4g}mm waarschuwing={waarschuw} uitslag={uitslag} "
        f"eenheidschaal={sc.unit_settings.scale_length} lengte={sc.unit_settings.length_unit} na={na:.4g}mm "
        f"ribbe_eenheden={max(ob.dimensions):.4g}")
    stap(f"schaal {label}: waarschuwing bij {voor:.4g} mm", waarschuw)
    stap(f"schaal {label}: eenheidschaal {verwacht_schaal}", abs(sc.unit_settings.scale_length - verwacht_schaal) < 1e-6 * verwacht_schaal)  # float32: 0,1 wordt 0,10000000149
    stap(f"schaal {label}: figuur nu {verwacht_mm} mm", abs(na - verwacht_mm) < 1e-6 * verwacht_mm)
    stap(f"schaal {label}: figuur zelf niet veranderd", abs(max(ob.dimensions) - maat_eenheden) < 1e-6 * maat_eenheden)  # float32
    stap(f"schaal {label}: geen waarschuwing meer", not schaal.buiten_bereik(ob, sc))
    weg([ob])
    if arm is not None:
        data = arm.data
        bpy.data.objects.remove(arm)
        bpy.data.armatures.remove(data)


def alles():
    schaal = addon("schaal")
    # STL van 80 mm in de standaardscene (meters): 80 eenheden = 80 m. Omzetten: 1 eenheid = 1 mm.
    ronde("STL in meterscene", figuren.meter_scene, 80.0, 0.001, 80.0)
    # In meters gemaakt figuur (0,08 eenheden) in een mm-scene: 0,08 mm. Omzetten: 1 eenheid = 1 m.
    ronde("meters in mm-scene", figuren.mm_scene, 0.08, 1.0, 80.0)
    # #1182: Mixamo-FBX op ware grootte (1,65 m) in de standaardscene. Oud: cm, 16,5 mm, elk gewricht "Too thin".
    ronde("mens 1,65 m in meterscene", figuren.meter_scene, 1.65, 0.1, 165.0)
    # 16,5 eenheden in de meterscene: mm gaat voor als die binnen 5 tot 500 mm valt, dus 16,5 mm (keuring 9 dec, moet 1:
    # #1182 maakte er cm van, 165 mm, en dan werd elke STL in mm van 5 tot 50 mm 10 keer te groot).
    ronde("cm-model in meterscene", figuren.meter_scene, 16.5, 0.001, 16.5)
    # 0.1.10 (R12, 12 dec, MakeHuman-FBX van een koper, 17,48 m hoog in Blender): een mesh aan een rig is een figuur, dus
    # de grootste maat (174,8 mm) en niet mm (17,5 mm, waarop elk gewricht "Too thin" gaf). Zonder rig blijft mm voorgaan.
    ronde("figuur 17,48 m aan rig", figuren.meter_scene, 17.48, 0.01, 174.8, rig=True)
    ronde("mens 1,65 m aan rig", figuren.meter_scene, 1.65, 0.1, 165.0, rig=True)
    ronde("figuur 17,48 m met Armature-modifier", figuren.meter_scene, 17.48, 0.01, 174.8, rig="modifier")
    # Keuring 9 dec, moet 1: een STL in mm van 32 mm in de meterscene blijft 32 mm (met #1182 werd het 320 mm).
    ronde("STL 32 mm in meterscene", figuren.meter_scene, 32.0, 0.001, 32.0)
    # Te klein figuur: bij Too thin ook de maat noemen; een gewoon figuur krijgt die zin niet.
    figuren.mm_scene()
    klein = blok("blok_klein", 16.5)
    noot = schaal.klein_noot(klein, bpy.context.scene)
    log(f"KLEIN: {noot!r}")
    stap("schaal 16,5 mm: Too thin noemt de maat", "16.5 mm" in noot and "Unit Scale" in noot)
    stap("schaal 80 mm: geen extra zin", schaal.klein_noot(blok("blok_80", 80.0), bpy.context.scene) == "")
    weg([o for o in bpy.data.objects if o.name.startswith(("blok_klein", "blok_80"))])
    # Gewone maat: geen waarschuwing, knop niet beschikbaar.
    figuren.mm_scene()
    ob = blok("blok_gewoon", 80.0)
    figuren.maak_actief(ob)
    bpy.context.view_layer.update()
    stap("schaal 80 mm: geen waarschuwing", not schaal.buiten_bereik(ob, bpy.context.scene))
    stap("schaal 80 mm: knop niet beschikbaar", not bpy.ops.click_joints.zet_om_mm.poll())
    weg([ob])
    figuren.mm_scene()

    # 0.1.7 (#1182, gesloten.py): Make watertight onder een rig met schaal 0,01 (zoals Mixamo). De voxel rekent in de
    # eenheden van het object; zonder deling door de objectschaal werd hij 100 keer te fijn (GEZIEN 4.2.23, 9 dec: lid van
    # 4 x 4 x 10 mm met voxel 1 mm gaf 1.855.310 vlakken in 0.1.6, 126 in 0.1.7).
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=200, radius2=200, depth=1000)
    lid = figuren._object("lid_rig", bm)
    rig = bpy.data.objects.new("rig_001", None)
    bpy.context.scene.collection.objects.link(rig)
    rig.scale = (0.01, 0.01, 0.01)
    lid.parent = rig
    bpy.context.view_layer.update()
    inst0 = bpy.context.scene.click_joints
    oud_voxel, inst0.voxel_mm = inst0.voxel_mm, 1.0
    figuren.maak_actief(lid)
    try:
        r = bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        r = f"fout {e}"
    inst0.voxel_mm = oud_voxel
    kopie = bpy.context.view_layer.objects.active
    n = len(kopie.data.polygons) if kopie is not None and kopie is not lid else -1
    log(f"VOXEL RIG: {r} {n} vlakken")
    stap("Make watertight onder rig met schaal 0,01: voxel 1 mm blijft 1 mm (minder dan 5000 vlakken)",
         r == {"FINISHED"} and 0 < n < 5000)
    weg([o for o in bpy.data.objects if o.name.startswith(("lid_rig", "rig_001"))])
    figuren.mm_scene()

    # Lege exportmap: standaard leeg (Blender kleurt een niet bestaand pad rood) met een hint in het paneel.
    inst = bpy.context.scene.click_joints
    exp = addon("exporteer")
    log(f"MAP: standaard={inst.exportmap!r} hint={exp.hint(bpy.context.scene)!r} "
        f"doel={exp.exportmap(bpy.context.scene)!r}")
    stap("exportmap standaard leeg", inst.exportmap == "")
    stap("exportmap leeg: hint in paneel", bool(exp.hint(bpy.context.scene)))
    stap("exportmap leeg: export gaat naar click_joints", exp.exportmap(bpy.context.scene).rstrip("/\\").endswith("click_joints"))
