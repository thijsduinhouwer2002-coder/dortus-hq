"""Exporteert elk zichtbaar deel van de figuur in een .blend als STL en print de melding van Figure from rig.
Gebruik: blender -b <figuur.blend> --python export_delen.py -- <uitmap>"""
import os, sys, bpy
uit = sys.argv[sys.argv.index("--") + 1]
os.makedirs(uit, exist_ok=True)
delen = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.get("cj_deel") and o.visible_get()]
print("[export] melding:", next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), None))
for o in delen:
    for x in bpy.context.view_layer.objects:
        x.select_set(False)
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    p = os.path.join(uit, o.name.replace(" ", "_") + ".stl")
    bpy.ops.wm.stl_export(filepath=p, export_selected_objects=True, global_scale=1.0, apply_modifiers=True)
    print("[export]", o.name, os.path.getsize(p), "bytes")
print("[export] delen", len(delen))
