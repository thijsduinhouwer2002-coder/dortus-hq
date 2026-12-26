"""Toets: Pro plaatst geen gewricht dwars door twee benen die aan elkaar vastzitten, en weigert verder niets extra.
  blender -b --factory-startup --python e2e/toetsen_benen_vast.py -- <betaalde zip>
Zelfgemaakte figuren van 200 mm met een rig, geen downloads. Code 0: alles goed."""
import sys

import bpy
from mathutils import Matrix, Vector

FOUT = []


def check(ok, tekst):
    print(f"[benen] {'OK  ' if ok else 'FOUT'} {tekst}", flush=True)
    if not ok:
        FOUT.append(tekst)


def leeg():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)


def figuur(soort, met_rig=True):
    """los: twee losse benen. broek: benen tot de enkel in een stuk. kuiten: alleen onder de knie aan elkaar.
    voetstuk: losse benen, voeten op een plaat."""
    leeg()
    delen = [((0, 0, 135), (24, 14, 35)), ((0, 0, 98), (24, 13, 12)), ((55, 0, 155), (45, 8, 8)), ((-55, 0, 155), (45, 8, 8)),
             ((0, 0, 185), (13, 13, 15))]
    x = 14
    for s in (1, -1):
        delen += [((s * x, 0, 52), (10, 10, 50)), ((s * x, -5, 5), (10, 14, 5))]
    if soort == "broek":
        delen.append(((0, 0, 55), (25, 12, 45)))
    elif soort == "kuiten":
        delen.append(((0, 0, 25), (24, 9, 13)))
    elif soort == "voetstuk":
        delen.append(((0, 0, 2), (34, 22, 4)))
    for plek, half in delen:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=plek)
        o = bpy.context.object
        o.scale = half
        if half[2] > 30 or half[0] > 30:  # benen, armen en broek: kokers in plaats van bollen
            for v in o.data.vertices:
                as_ = 0 if half[0] > 30 else 2
                v.co[as_] = max(-0.97, min(0.97, v.co[as_] * 6))
    for o in bpy.data.objects:
        o.select_set(True)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.join()
    ob = bpy.context.object
    ob.name = "pop"
    m = ob.modifiers.new("r", "REMESH")
    m.mode, m.voxel_size = "VOXEL", 1.0
    bpy.ops.object.modifier_apply(modifier="r")
    if met_rig:
        data = bpy.data.armatures.new("rig")
        arm = bpy.data.objects.new("rig", data)
        bpy.context.scene.collection.objects.link(arm)
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode="EDIT")
        for k, s in (("L", 1), ("R", -1)):
            vorig = None
            for naam, a, b in (("thigh", 100, 52), ("shin", 52, 12), ("foot", 12, 4)):
                bot = data.edit_bones.new(f"{naam}.{k}")
                bot.head, bot.tail = (s * x, 0, a), (s * x, -12 if naam == "foot" else 0, b)
                bot.parent, vorig = vorig, bot
        bpy.ops.object.mode_set(mode="OBJECT")
        ob.modifiers.new("Armature", "ARMATURE").object = arm
    for o in bpy.data.objects:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    bpy.context.view_layer.update()
    return ob


def snij(plek, wat, draai=None):
    sc = bpy.context.scene
    sc.cursor.matrix = Matrix.Translation(Vector(plek)) @ (draai or Matrix.Identity(4))
    ob, voor = bpy.context.object, set(bpy.data.objects)
    ob.pop("cj_weigering", None)
    tekst = ""
    try:
        if wat == "kogel":
            bpy.ops.click_joints.plaats()
        elif wat == "scharnier":
            bpy.ops.click_joints.plaats_scharnier(stand="90")
        else:
            bpy.ops.click_joints.plaats_preset(deel=wat)
    except RuntimeError as e:
        tekst = str(e)
    return [o for o in bpy.data.objects if o not in voor and o.get("cj_deel")], tekst + str(ob.get("cj_weigering", ""))


def main():
    bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default",
                                             enable_on_install=True)
    import importlib
    uitleg = "The legs are joined here"
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    inst = bpy.context.scene.click_joints
    inst.as_bron, inst.uit_elkaar = "CURSOR", False
    om = Matrix.Rotation(3.14159265, 4, "X")  # lidas omlaag

    for wat in ("kogel", "scharnier", "KNEE"):
        figuur("broek")
        d, t = snij((14, 0, 50), wat, om)
        check(not d, f"broek, {wat}: niets gesneden ({len(d)} delen)")
        if wat == "KNEE":
            check(uitleg in t, f"broek, {wat}: de melding legt uit wat te doen")
        figuur("los")
        d, t = snij((14, 0, 50), wat, om)
        check(len(d) == 2, f"losse benen, {wat}: gewricht geplaatst ({t[:80]})")

    figuur("broek")
    check(len(snij((0, 0, 118), "kogel")[0]) == 2, "broek: een kogel in de taille mag gewoon")
    figuur("broek")
    check(len(snij((60, 0, 155), "kogel", Matrix.Rotation(1.5707963, 4, "Y"))[0]) == 2, "broek: een kogel in de arm mag gewoon")
    figuur("broek")
    check(len(snij((0, 0, 50), "kogel", om)[0]) == 2, "broek: cursor midden tussen de benen, dan bewust door allebei")
    figuur("broek")
    check(not snij((0, 0, 50), "KNEE", om)[0], "broek: de knop Knee gaat nooit door allebei")
    for z in (24, 16):
        figuur("broek")
        d = snij((14, 0, z), "kogel", om)[0]  # op 16 ligt de snede onder de broek: dan mag het, met een voet eraan
        check(all(o.dimensions.x < 35 or o.dimensions.z > 100 for o in d), f"broek: laag in de scheen, z {z}: nooit beide voeten samen los")
    figuur("broek")
    check(not snij((14, 0, 17), "ANKLE", om)[0], "broek: de knop Ankle gaat niet door allebei")
    figuur("los")
    check(len(snij((14, 0, 17), "ANKLE", om)[0]) == 2, "losse benen: de knop Ankle werkt")
    figuur("los")
    d, t = snij((14, 0, 95), "HIP", om)
    check(not d and "take both legs" in t, f"knop Hip boven het kruis: niet allebei de benen, met uitleg ({t[:90]})")
    figuur("los")
    d, t = snij((14, 0, 76), "HIP", om)
    check(len(d) == 2, f"knop Hip op een losse dij werkt ({t[:90]})")
    figuur("voetstuk")
    d, t = snij((14, 0, 50), "KNEE", om)
    vast = importlib.import_module("bl_ext.user_default.click_joints.betaald.benen_vast")
    soort = bpy.context.object.get("cj_benen_vast")
    check(not d and "near the feet" in t and soort == "VOET" and any("one base" in r for r in vast.UITLEG[soort]),
          f"voetstuk: uitleg over het voetstuk, niet over een broek ({t[:60]})")
    # Keuring 25 dec: de uitleg liep als een regel van het scherm. Nu kort, met de stappen op eigen regels in het paneel.
    check(all(len(m) <= 160 for m in vast.MELDINGEN), f"melding past op een regel ({[len(m) for m in vast.MELDINGEN]} tekens)")
    regels = [r for s in vast.UITLEG for r in vast.UITLEG[s]] + list(vast.STAPPEN + vast.SLOT)
    check(max(map(len, regels)) <= 40, f"regels in het paneel passen in de zijbalk (langste {max(map(len, regels))} tekens)")
    figuur("broek", met_rig=False)
    check(len(snij((14, 0, 50), "kogel", om)[0]) == 2, "zonder rig: geen oordeel, zoals het was")

    for soort in ("los", "broek", "kuiten", "voetstuk"):
        ob = figuur(soort)
        try:
            bpy.ops.click_joints.figuur_uit_rig()
        except RuntimeError as e:
            print("[benen]", str(e)[:300])
        fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
        namen = sorted(r["naam"] for r in fig.figuur_gewrichten(bpy.context.scene.objects, "pop"))
        over = next((o["cj_rig_overgeslagen"] for o in bpy.data.objects if o.get("cj_rig_overgeslagen")), "")
        print("[benen]", soort, namen, "overgeslagen:", over, flush=True)
        if soort == "los":
            check({"Left knee", "Right knee"} <= set(namen), "Figure from rig, losse benen: beide knieen")
            check("legs are joined" not in over, "Figure from rig, losse benen: nooit de uitleg over vaste benen")
            check(not any(o.get("cj_benen_vast") for o in bpy.data.objects), "Figure from rig, losse benen: niets in het paneel")
        else:
            check(not namen, f"Figure from rig, {soort}: geen gewricht door beide benen")
            check(over.count("The legs are joined") == 1, f"Figure from rig, {soort}: de uitleg staat er precies een keer")
            check(bool(bpy.context.object.get("cj_benen_vast")), f"Figure from rig, {soort}: het paneel toont de stappen")
        check(ob.name in bpy.data.objects, f"{soort}: het model is er nog")
    print("[benen] KLAAR", len(FOUT), "FOUT", flush=True)
    sys.exit(1 if FOUT else 0)


main()
