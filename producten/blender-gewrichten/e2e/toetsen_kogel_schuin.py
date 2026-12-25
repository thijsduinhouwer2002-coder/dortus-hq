"""Toets bij het voorstel van 23 dec: heup en schouder met een schuine snede, en Preview cuts.

MakeHuman-mens (base.obj, CC0, zoals proef_mens.py), 200 mm:
(a) Preview cuts verandert het model niet, zet per gewricht een schijf neer, en Clear preview haalt ze weer weg.
(b) Figure from rig: 9 gewrichten, alle delen gesloten. Het kogelmidden van heup en schouder ligt hooguit 8 mm langs het
    bot van het gewricht (rechte snede: 22 en 10 mm), links en rechts dezelfde kogelmaat, en de beweegproef haalt minstens
    BEREIK_MIN in elke richting. Rond de heup is de spleet overal tot door de huid open: geen scherpe punten van het
    heupbot in de romp (24 dec).
(c) Een verschoven schijf telt: 3 mm lager gezet, dan ligt de kogel van die heup binnen 1,5 mm van de nieuwe plek.
Gebruik: blender -b --factory-startup --python e2e/toetsen_kogel_schuin.py -- <betaalde zip> <base.obj>
"""
import importlib
import math
import os
import sys

import bpy
from mathutils import Vector

os.environ["CJ_HOOGTE"] = "200"
HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "proef_mens.py"), encoding="utf-8").read().replace("\nmain()\n", "\n")
M = {"__name__": "proef_mens", "__file__": os.path.join(HIER, "proef_mens.py")}
exec(compile(_src, "proef_mens.py", "exec"), M)
A = M["A"]
FOUT = []


def check(ok, t):
    print(f"[cj-schuin] {'OK   ' if ok else 'FOUT '}{t}", flush=True)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def mens(pad):
    A["leeg"]()
    ob, punten = M["laad_mens"](pad)
    rig = M["maak_rig"](punten)
    A["actief"](ob)
    bpy.ops.click_joints.maak_gesloten()
    dicht = bpy.context.view_layer.objects.active
    if dicht is not ob:
        bpy.data.objects.remove(ob)
    if not any(m.type == "ARMATURE" for m in dicht.modifiers):
        dicht.modifiers.new("Armature", "ARMATURE").object = rig
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    A["actief"](dicht)
    return dicht, rig


def schijven():
    return [o for o in bpy.data.objects if "cj_vooraf" in o]


def delen(fig):
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.get("cj_figuur") == fig and o.get("cj_deel")
            and o.visible_get()]


def kogel(fig, naam):
    return next((o for o in delen(fig) if o.get("cj_naam") == naam and o.get("cj_deel") == "B"), None)


def punten_in_spleet(fig, b, n=72):
    """In hoeveel van n richtingen nog materiaal van een ander deel in de spleet staat, halverwege de kegel van de romp.
    Wat over het midden van het lichaam (x = 0) ligt telt niet: daar houdt de snede bewust op."""
    c, as_ = Vector(b["cj_centrum"]), Vector(b["cj_as"]).normalized()
    e1 = as_.orthogonal().normalized()
    e2 = as_.cross(e1)
    f = math.radians(b["cj_kraag_a_graden"] / 2)
    raak = 0
    for i in range(n):
        a = 2 * math.pi * i / n
        d = (e1 * math.cos(a) + e2 * math.sin(a)) * math.cos(f) - as_ * math.sin(f)
        start = c + d * (b["cj_naad_r"] + 1.0)
        for o in delen(fig):
            inv = o.matrix_world.inverted()
            ok, plek, _n, _i = o.ray_cast(inv @ start, inv.to_3x3() @ d)
            if o is not b and ok and (o.matrix_world @ plek).x * c.x > 0 and (o.matrix_world @ plek - c).length < 40:
                raak += 1
                break
    return raak


def main():
    zip_pad, pad = sys.argv[sys.argv.index("--") + 1:][:2]
    A["installeer"](zip_pad)
    ob, rig = mens(pad)
    vlakken, auto = len(ob.data.polygons), bpy.context.scene.click_joints.kogel_auto
    bpy.ops.click_joints.snede_vooraf()
    check(len(schijven()) == 9, f"voorbeeld: 9 schijven (gevonden {len(schijven())})")
    check(bpy.context.view_layer.objects.active is ob and len(ob.data.polygons) == vlakken and ob.visible_get()
          and bpy.context.scene.click_joints.kogel_auto == auto, "voorbeeld: model, keuze en instelling onveranderd")
    bpy.ops.click_joints.snede_vooraf_weg()
    check(not schijven(), "Clear preview haalt alle schijven weg")

    rig_mod, schuin = mod("betaald.rig"), mod("betaald.kogel_schuin")
    kop = {n: (rig.matrix_world @ rig.pose.bones[b].head,
               (rig.matrix_world.to_3x3() @ (rig.pose.bones[b].tail - rig.pose.bones[b].head)).normalized())
           for b, _k, n in rig_mod.gewrichten(rig)}
    fig = ob.name
    bpy.ops.click_joints.figuur_uit_rig()
    alle = mod("betaald.figuur").figuur_gewrichten(bpy.context.scene.objects, fig)
    check(len(alle) == 9, f"figuur: 9 gewrichten (gevonden {len(alle)})")
    check(all(mod("gesloten").is_gesloten(d)[0] for d in delen(fig)), "figuur: alle delen gesloten")
    for soort in ("hip", "shoulder"):
        maten = []
        for kant in ("Left", "Right"):
            naam = f"{kant} {soort}"
            b = kogel(fig, naam)
            check(b is not None, f"{naam}: geplaatst")
            if b is None:
                continue
            af = (Vector(b["cj_centrum"]) - kop[naam][0]).dot(kop[naam][1])
            check(abs(af) <= 8.0, f"{naam}: kogelmidden {af:.1f} mm langs het bot, hooguit 8")
            check(min(b["cj_buig_graden"]) >= schuin.BEREIK_MIN, f"{naam}: buigt minstens {min(b['cj_buig_graden']):.1f}")
            if soort == "hip":
                punt = punten_in_spleet(fig, b)
                check(punt == 0, f"{naam}: spleet overal open, {punt} van 72 richtingen met een punt")
            maten.append(round(2 * b["cj_kogel_r"], 2))
        check(len(set(maten)) == 1, f"{soort}: links en rechts dezelfde kogel {maten}")

    ob, _rig = mens(pad)
    fig = ob.name
    bpy.ops.click_joints.snede_vooraf()
    schijf = next(o for o in schijven() if o["cj_vooraf_naam"] == "Left hip")
    schijf.location.z -= 3.0
    bpy.context.view_layer.update()
    doel = schijf.matrix_world.to_translation()
    bpy.ops.click_joints.figuur_uit_rig()
    b = kogel(fig, "Left hip")
    ver = (Vector(b["cj_centrum"]) - doel).length if b is not None else 99.0
    check(ver <= 1.5, f"verschoven schijf: kogel {ver:.2f} mm van de gekozen plek, hooguit 1,5")
    check(not schijven(), "na Figure from rig zijn de schijven weg")
    print(f"[cj-schuin] {'KLAAR' if not FOUT else 'MISLUKT ' + str(len(FOUT))}", flush=True)
    sys.exit(1 if FOUT else 0)


main()
