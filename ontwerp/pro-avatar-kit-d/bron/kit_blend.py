"""Kit van AvatarSample_D als .blend (#983, Beeldmaker, zo 6 dec 2026).

Precies de stappen van levering/maak_kit.py (glTF Temperance, Make watertight, Figure from rig), maar bewaart daarna
het .blend, zodat render_kit.py de echte delen van de kit kan renderen. Draait met pip bpy:

    python3 kit_blend.py -- <pro.zip> <AvatarSample_D.vrm> <hoogte_cm> <uit.blend>
"""
import json
import os
import sys

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.abspath(os.path.join(HIER, "..", "..", "..", "producten", "blender-gewrichten", "levering", "maak_kit.py"))
argv = sys.argv[sys.argv.index("--") + 1:]
ZIP, VRM, CM, UIT = argv[0], argv[1], float(argv[2]), argv[3]
M = {"__name__": "maak_kit", "__file__": KIT}
exec(compile(open(KIT, encoding="utf-8").read().replace("\nmain()\n", "\n"), KIT, "exec"), M)  # noqa: S102
bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
naam = M["avatar"](VRM, CM * 10.0)
delen = M["figuur"](naam)
U = M["UITSLAG"]
print("[kit-blend]", json.dumps({k: U[k] for k in ("gewrichten", "delen", "open", "overgeslagen", "gelijmd")}), flush=True)
bpy.ops.wm.save_as_mainfile(filepath=UIT)
json.dump(U, open(os.path.splitext(UIT)[0] + ".json", "w"), indent=1, ensure_ascii=False, default=str)
print("[kit-blend] KLAAR", UIT, flush=True)
