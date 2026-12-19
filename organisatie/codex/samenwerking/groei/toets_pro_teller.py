"""Blender 5.3 -b --factory-startup --offline-mode --python-exit-code 1 -P dit.py -- click_joints.zip
Gebruik een leeg tijdelijk HOME. Bron https://dortus.com/click-joints/click-joints-free.zip
"""
import hashlib
from pathlib import Path
import sys

import bpy

pad = Path(sys.argv[-1]).resolve()
if not __debug__:
    raise RuntimeError("Assertions vereist")
assert not bpy.app.online_access and bpy.app.version[:2] == (5, 3)
assert pad.parent == Path.home() and not Path(bpy.utils.resource_path("USER")).exists()
assert hashlib.sha256(pad.read_bytes()).hexdigest() == "a40d40675d08ecd3f259fd70c7efdb326e0aa49b4555e7ab19edcd6a94c70091"
assert bpy.ops.extensions.package_install_files(
    filepath=str(pad), repo="user_default", enable_on_install=True) == {"FINISHED"}
from bl_ext.user_default.click_joints import direct

scene = bpy.context.scene
assert bpy.ops.click_joints.voorbeeld() == {"FINISHED"}
scene.cursor.location = (0.036, 0, 0.080)
assert bpy.ops.click_joints.plaats(kijk_richting=(0, 1, 0)) == {"FINISHED"}

# Eén plaatsing, daarna twee losse kopieën van A zonder bijbehorende B.
deel, = [o for o in scene.objects if o.get("cj_deel") == "A"]
bpy.ops.object.select_all(action="DESELECT")
deel.select_set(True)
bpy.context.view_layer.objects.active = deel
for aantal in (1, 2, 3):
    if aantal > 1:
        assert bpy.ops.object.duplicate() == {"FINISHED"}
        bpy.context.active_object.location.x += 0.15
    assert sum(o.get("cj_deel") == "B" for o in scene.objects) == 1
    assert direct.met_de_hand(scene) == aantal
    assert direct.teller_aan(scene) == (aantal == 3)
    print("Plaatsingen 1, B 1, A", aantal, "teller", direct.teller_aan(scene))

# Lokale tekstproef. De bestaande trigger en de link blijven gelijk.
oud = direct.TELLER[0].format(n=direct.met_de_hand(scene))
nieuw = "Placing joints by hand?"
assert oud == "3 joints placed by hand." and len(nieuw) <= len(oud)
print(oud, "Voorstel:", nieuw)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from toets_free_pro import Layout, NS, route


def paneel():
    labels = []
    layout = Layout()
    layout.label = lambda text, **kw: labels.append(text)
    direct.teken(NS(layout=layout), bpy.context)
    return labels, route(layout)


voor, link = paneel()
assert oud in voor and link["utm_content"] == "teller"
origineel = direct.TELLER
try:
    direct.TELLER = (nieuw, *origineel[1:])
    na, link_na = paneel()
    assert na == [nieuw if tekst == oud else tekst for tekst in voor] and link_na == link
finally:
    direct.TELLER = origineel
print("Alleen de eerste tellerregel gewijzigd, URL gelijk.")
