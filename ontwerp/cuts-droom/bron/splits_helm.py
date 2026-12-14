"""Click Cuts droombeelden (14 dec 2026): holle helm door de echte Split to fit, opgeslagen voor ../../cuts-helm/bron/render.py.

blender -b --factory-startup --python splits_helm.py -- <click_cuts.zip> <modelmap SciFiHelmet> <uitmap>
Omgeving: HELMB_BRON=<deze map>, HELM_PRINTER (A1MINI). Schrijft <uitmap>/helm.blend en <uitmap>/uitslag.json.
Thin walls (binnenblokjes) staat aan, zoals standaard in de add-on. Model: Sci-Fi Helmet (Khronos, CC0 1.0).
"""
import importlib
import json
import os
import sys

import bmesh
import bpy

_d = os.environ["HELMB_BRON"]
exec(compile(open(os.path.join(_d, "helmmodel.py")).read(), "helmmodel.py", "exec"))  # noqa: S102


def dicht(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    ok = all(len(e.link_faces) == 2 for e in bm.edges) and bm.calc_volume(signed=True) > 0
    bm.free()
    return ok


a = sys.argv[sys.argv.index("--") + 1:]
zip_pad, model, uit = (os.path.abspath(x) for x in a[:3])
os.makedirs(uit, exist_ok=True)
bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
s = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
ob, dims, info = maak_helm(model)
inst = s.split_joints
inst.printer = os.environ.get("HELM_PRINTER", "A1MINI")
inst.naven = True
for o in s.objects:
    o.select_set(False)
ob.select_set(True)
bpy.context.view_layer.objects.active = ob
r = bpy.ops.split_joints.split_to_fit()
stukken = sorted((o for o in s.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])
klik = importlib.import_module("bl_ext.user_default.click_cuts.in_een_klik")
regel = klik.uitslag_tekst(s)
gaten = [g for o in stukken for g in json.loads(o.get("sj_gaten", "[]"))]
uitslag = {"model": H_BRON, "helm": info, "maat_mm": [round(v, 1) for v in dims], "printer": inst.printer,
           "split": list(r), "stukken": len(stukken),
           "pennen": sum(int(o["sj_pennen"]) for o in s.objects if o.get("sj_pennen")),
           "pennen_in_blokjes": int(s.get("sj_naven", 0)), "gaten": len(gaten),
           "gaten_met_blokje": sum(1 for g in gaten if g.get("naaf")),
           "uitslagregel": list(regel) if regel else None, "paneel_uitslag": inst.uitslag,
           "alles_waterdicht": all(dicht(o) for o in stukken),
           "status_per_stuk": {str(o["sj_stuk"]): o.get("sj_status") for o in stukken},
           "maat_per_stuk_mm": {str(o["sj_stuk"]): [round(v, 1) for v in o.get("sj_maat_mm", [])] for o in stukken},
           "meldingen": inst.meldingen, "blender": bpy.app.version_string}
with open(os.path.join(uit, "uitslag.json"), "w", encoding="utf-8") as f:
    json.dump(uitslag, f, indent=1, ensure_ascii=False)
print("[helm] UITSLAG", json.dumps(uitslag, ensure_ascii=False)[:1500], flush=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uit, "helm.blend"))
print("[helm] HELM OK", uit, flush=True)
