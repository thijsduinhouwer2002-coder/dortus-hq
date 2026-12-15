"""Test van de extensie zelf: installeren, paneel, operator, ongedaan maken.

Draaien:  blender -b --factory-startup --python-exit-code 1 -P paneel.py -- <click_bind-x.y.z.zip>
Bouwt in een lege scène een rommelig figuur (proef.py) met rig, selecteert alles zoals een gebruiker,
roept bpy.ops.object.click_bind aan en controleert: FINISHED, 0 lege punten, Armature-modifier, paneel
geregistreerd in de tab "Click Bind", geen tijdelijke objecten over, en daarna weer verwijderd.
Ongedaan maken (undo) vraagt een venster en is in de achtergrond niet te testen.
"""
import os
import shutil
import sys

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import proef  # noqa: E402

ZIP = sys.argv[sys.argv.index("--") + 1]

bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
mod = "bl_ext.user_default.click_bind"
assert mod in bpy.context.preferences.addons, "extensie niet aan"
assert hasattr(bpy.types, "CLICKBIND_PT_panel"), "paneel niet geregistreerd"
assert bpy.types.CLICKBIND_PT_panel.bl_category == "Click Bind"

proef.leeg_maken()
obj = proef.rommelig_figuur("figuur", 0)
arm = proef.armature("rig", 0)
for o in bpy.context.view_layer.objects:
    o.select_set(o in (obj, arm))
bpy.context.view_layer.objects.active = arm
bpy.ops.ed.undo_push(message="voor")
uit = bpy.ops.object.click_bind()
print("CB_OPERATOR", uit, bpy.context.window_manager.get("click_bind_last"))
assert uit == {"FINISHED"}
leeg = sum(1 for v in obj.data.vertices if sum(g.weight for g in v.groups) <= 1e-6)
print("CB_LEEG", leeg, "groepen", len(obj.data.vertices) and len(obj.vertex_groups))
assert leeg == 0
assert any(m.type == "ARMATURE" and m.object == arm for m in obj.modifiers)
assert not [o for o in bpy.data.objects if o.name.startswith("cb_")], "tijdelijke objecten blijven staan"
try:  # ongedaan maken vraagt een venster; in de achtergrond (blender -b) kan dat niet
    bpy.ops.ed.undo()
    obj = bpy.data.objects["figuur"]
    print("CB_NA_UNDO groepen", len(obj.vertex_groups), "modifiers", len(obj.modifiers))
    assert len(obj.vertex_groups) == 0 and not obj.modifiers
except RuntimeError as e:
    print("CB_UNDO_NIET_TESTBAAR", e)
# weer weg uit de echte Blender van de gebruiker (--factory-startup installeert toch in AppData)
bpy.ops.preferences.addon_disable(module=mod)
weg = os.path.join(bpy.utils.user_resource("EXTENSIONS", path="user_default"), "click_bind")
shutil.rmtree(weg)
assert not os.path.exists(weg)
assert "bl_ext.user_default.click_bind" not in bpy.context.preferences.addons
print("CB_PANEEL_OK", bpy.app.version_string)
