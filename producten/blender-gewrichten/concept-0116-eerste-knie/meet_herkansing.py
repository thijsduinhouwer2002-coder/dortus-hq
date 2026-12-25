"""Hoe vaak mislukt de snede op het voorbeeldfiguur, zonder en met de herkansing? Vaste reeks willekeurige plekken, van voren gezien.
  blender --factory-startup --python meet_herkansing.py -- <eerste nummer> <aantal>
De add-on moet al in het profiel staan (toets_eerste_knie.py zet hem daar). Zonder scherm: xvfb-run -a ervoor."""
import os
import random
import sys

import addon_utils
import bpy
from mathutils import Vector

START, AANTAL = (int(x) for x in sys.argv[sys.argv.index("--") + 1:])
addon_utils.enable("bl_ext.user_default.click_joints", default_set=True)
from bl_ext.user_default.click_joints import gewricht  # noqa: E402

KLASSE, POGINGEN = gewricht.CLICK_JOINTS_OT_plaats, []
ECHT = KLASSE._plaats


def geteld(self, context, stap, schuif=0.0):
    POGINGEN.append(schuif)
    return ECHT(self, context, stap, schuif)


KLASSE._plaats = geteld
ZONES = (("knie", 11, 1, 24, 36), ("scheen", 11, 1, 14, 20), ("elleboog", None, 30, 42, 80), ("onderarm", None, 44, 52, 80))


def plek(i):
    kans = random.Random(i)
    naam, x, a, b, c = ZONES[i % len(ZONES)]
    kant = kans.choice((-1, 1))
    if x is not None:
        return naam, (kant * (x + kans.uniform(-a, a)), -40, kans.uniform(b, c))
    return naam, (kant * kans.uniform(a, b), -40, c + kans.uniform(-1.5, 1.5))


def draai():
    sc = bpy.context.scene
    w = bpy.context.window_manager.windows[0]
    a = next(a for a in w.screen.areas if a.type == "VIEW_3D")
    r = next(r for r in a.regions if r.type == "UI")
    for i in range(START, START + AANTAL):
        bpy.context.view_layer.objects.active = None
        for o in [o for o in sc.objects if o.type == "MESH" and o.name != "Cube"]:
            bpy.data.objects.remove(o)
        sc.cursor.location = (0, 0, 0)
        naam, p = plek(i)
        POGINGEN.clear()
        with bpy.context.temp_override(window=w, area=a, region=r):
            bpy.ops.click_joints.voorbeeld("INVOKE_DEFAULT")
            ob = bpy.context.view_layer.objects.active
            raak, q, _, _ = ob.ray_cast(Vector(p) * 0.001, Vector((0, 1, 0)))
            if not raak:
                print("[mis]", i, naam, flush=True)
                continue
            sc.cursor.location = q
            try:
                bpy.ops.click_joints.plaats("INVOKE_DEFAULT", kijk_richting=(0, 1, 0))
            except RuntimeError:
                pass
        delen = [o for o in sc.objects if o.get("cj_deel")]
        reden = "" if delen else str((list(sc.get("cj_melding") or [""]))[0])[:60]
        print("[plek]", i, naam, "pogingen", len(POGINGEN), "delen", len(delen), delen[0]["cj_passing"] if delen else "-", reden, flush=True)


def tik():
    try:
        draai()
    except Exception as e:  # noqa: BLE001
        print("[fout]", repr(e), flush=True)
    os._exit(0)


bpy.app.timers.register(tik, first_interval=1.0)
