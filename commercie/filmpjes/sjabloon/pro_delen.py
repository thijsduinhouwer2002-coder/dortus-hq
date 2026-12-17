"""Zet de delen uit een Pro-run (studio/proef_figuur.py bewaart <naam>-<hoogte>.blend) om naar losse STL's in mm,
zoals Pro ze zelf exporteert: elk zichtbaar deel met cj_figuur één bestand.
blender -b --factory-startup --python pro_delen.py -- <pro.blend> <uitmap>"""
import bpy, os, sys

a = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.open_mainfile(filepath=a[0])
os.makedirs(a[1], exist_ok=True)
delen = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()]
for o in delen:
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    naam = o.name.replace(".", "_").replace(" ", "_")
    # scene staat op 1 eenheid = 1 mm (figuur_laden.laad), dus schaal 1
    bpy.ops.wm.stl_export(filepath=os.path.join(a[1], naam + ".stl"), export_selected_objects=True, global_scale=1.0,
                          apply_modifiers=True)
    print("[delen]", naam, flush=True)
print("[delen] KLAAR", len(delen), flush=True)
