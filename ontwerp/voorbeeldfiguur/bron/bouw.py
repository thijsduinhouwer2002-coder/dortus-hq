"""Gratis voorbeeldfiguur (ja Thijs 14 dec 2026): een CC0 VRoid-voorbeeldavatar door Click Joints Pro, als printkit.

Doet precies levering/maak_kit.py (glTF Temperance, Make watertight, Figure from rig, STL per deel, Fit test strip,
exploded.jpg, README.txt, uitslag.json) en bewaart daarna het .blend, zodat render_kit.py de echte delen rendert.
Draait met pip bpy (Blender 5.3.0 als module):

    python3 bouw.py -- <pro.zip> <avatar.vrm> <hoogte_cm> <werkmap>

Schrijft in <werkmap>: parts/, fit_test/, exploded.jpg, README.txt, uitslag.json en kit.blend.
"""
import os
import sys

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.abspath(os.path.join(HIER, "..", "..", "..", "producten", "blender-gewrichten", "levering", "maak_kit.py"))
M = {"__name__": "maak_kit", "__file__": KIT}
exec(compile(open(KIT, encoding="utf-8").read().replace("\nmain()\n", "\n"), KIT, "exec"), M)  # noqa: S102
_beeld = M["beeld"]


def _beeld_veilig(delen, pad):  # Workbench heeft OpenGL nodig; mislukt dat in CI, dan maakt render_kit.py de beelden
    try:
        _beeld(delen, pad)
    except Exception as e:  # noqa: BLE001
        print("[bouw] exploded.jpg niet gelukt:", str(e)[:200], flush=True)


M["beeld"] = _beeld_veilig
M["main"]()  # leest zelf de argumenten na "--"
werk = sys.argv[sys.argv.index("--") + 1:][3]
sc = bpy.context.scene
sc.click_joints.uit_elkaar = False  # beeld() zette Exploded view aan; render_kit.py wil de rustplek
M["mod"]("uit_elkaar").zet_alle(sc)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(werk, "kit.blend"))
print("[bouw] KLAAR", os.path.join(werk, "kit.blend"), flush=True)
