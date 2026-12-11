"""Wegwerp (tak claude/blender-1222-ci2): Figure from rig op de dichte kopie van toetsen_mens_rust, met logregels per
snede. Gebruik: blender -b --factory-startup --python kopie42.py -- <betaalde zip> <base.obj> <map e2e>"""
import os, sys, time
args = sys.argv[sys.argv.index("--") + 1:]
zip_pad, obj, e2e = args[0], args[1], args[2]
src = open(os.path.join(e2e, "toetsen_mens_rust.py"), encoding="utf-8").read()
assert src.rstrip().endswith("main()")
src = src.rstrip()[:-len("main()")]
sys.argv = [sys.argv[0], "--", zip_pad, obj]
G = {"__name__": "rust", "__file__": os.path.join(e2e, "toetsen_mens_rust.py")}
exec(compile(src, "toetsen_mens_rust.py", "exec"), G)
import bpy
import numpy as np


def log(t):
    print(f"[dbg] {t}", flush=True)


G["A"]["installeer"](zip_pad)
mod = G["mod"]
gesl = mod("gesloten")
rigm = mod("betaald.rig")
gew = mod("gewricht")
log(f"blender {bpy.app.version_string} solver {gew.solver_naam()} voxel_mm {bpy.context.scene.click_joints.voxel_mm}")
ob = G["figuur"](obj)
dg = bpy.context.evaluated_depsgraph_get()
me = ob.evaluated_get(dg).to_mesh()
log(f"fijn: v {len(me.vertices)} f {len(me.polygons)} fout {gesl.foute_randen(me)} vol {gesl.volume(me):.1f}")
ob.evaluated_get(dg).to_mesh_clear()

echt_is = gesl.is_gesloten


def is_g(bron, depsgraph=None):
    ok, fout = echt_is(bron, depsgraph)
    if not ok and isinstance(bron, bpy.types.Object):
        d = depsgraph or bpy.context.evaluated_depsgraph_get()
        m = bron.evaluated_get(d).to_mesh()
        log(f"  niet gesloten: {bron.name} v {len(m.vertices)} f {len(m.polygons)} fout {fout} vol {gesl.volume(m) if m.polygons else 0:.2f} mods {[x.type for x in bron.modifiers]}")
        bron.evaluated_get(d).to_mesh_clear()
    elif not ok:
        log(f"  niet gesloten (mesh): {bron.name} f {len(bron.polygons)} fout {fout} vol {gesl.volume(bron) if bron.polygons else 0:.2f}")
    return ok, fout


for naam, m in list(sys.modules.items()):
    if "click_joints" in naam and getattr(m, "is_gesloten", None) is echt_is:
        m.is_gesloten = is_g
echt_ver = rigm.verloren_stuk


def ver(context, bron, nieuw, centrum, straal, n=400):
    r = echt_ver(context, bron, nieuw, centrum, straal, n)
    log(f"  verloren_stuk bron {bron.name} delen {[d.name for d in nieuw or []]} -> {r:.3f} (grens {rigm.VERLOREN_MAX if hasattr(rigm, 'VERLOREN_MAX') else '?'})")
    for d in nieuw or []:
        if d.type == "MESH":
            mm = d.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
            log(f"    deel {d.name} v {len(mm.vertices)} f {len(mm.polygons)} fout {gesl.foute_randen(mm)} vol {gesl.volume(mm):.1f}")
            d.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh_clear()
    return r


rigm.verloren_stuk = ver
import importlib
rd = importlib.import_module(rigm.__package__ + ".rig_dicht")
t = time.time()
kopie = rd._kopie(bpy.context, ob)
km = kopie.data
log(f"kopie: {kopie.name} v {len(km.vertices)} f {len(km.polygons)} fout {gesl.foute_randen(km)} vol {gesl.volume(km):.1f} cj_voxel {kopie.get('cj_voxel')} {time.time() - t:.1f}s")
co = np.empty(len(km.vertices) * 3); km.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
log(f"kopie kader {co.min(0).round(2).tolist()} {co.max(0).round(2).tolist()}")
t = time.time()
uit = bpy.ops.click_joints.figuur_uit_rig(meer=False)
over = next((o.get("cj_rig_overgeslagen") for o in bpy.context.scene.objects if o.get("cj_rig_overgeslagen") is not None), "")
log(f"uitslag {uit} {time.time() - t:.0f}s overgeslagen: {over}")
log("KLAAR")
