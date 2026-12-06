"""Beeld van de gratis kit AvatarSample_D (#983, Beeldmaker, zo 6 dec 2026).

Neemt het .blend van kit_blend.py (de echte delen van levering/maak_kit.py, Pro van main, 30 cm) en rendert twee keer
dezelfde delen naast elkaar op een doorzichtige achtergrond: links uit elkaar getrokken langs de assen van de
gewrichten (Exploded view van de add-on, AV_UIT keer de afstand), rechts in een pose met de Bend-schuif en de kogels
van de add-on (nooit verder dan het bereik dat de add-on mat). Kleur per punt van de avatar zelf en goud waar de add-on
een gewricht maakte: zelfde code als ontwerp/pro-avatar-geposeerd/bron/geposeerd_render.py (#876). Render, geen foto.

    python3 render_kit.py -- <pro-zip> <kit.blend> <uitmap> [samples] [schaal%]

Schrijft kit.png en kit.json (gewrichten, pose, vakken in beeld).
"""
import json
import math
import os
import sys

import bpy
import numpy as np  # noqa: F401 (gebruikt in de kleurcode van #876)
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree  # noqa: F401

argv = sys.argv[sys.argv.index("--") + 1:]
ZIP, BLEND, UIT = argv[0], argv[1], argv[2]
SAMPLES = argv[3] if len(argv) > 3 else "64"
SCHAAL = argv[4] if len(argv) > 4 else "100"
HIER = os.path.dirname(os.path.abspath(__file__))
ONTW = os.path.abspath(os.path.join(HIER, "..", ".."))
os.makedirs(UIT, exist_ok=True)


def log(*a):
    print("[kit]", *a, flush=True)


if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
bpy.ops.wm.open_mainfile(filepath=BLEND)

PRO = os.path.join(ONTW, "click-joints-pro-v2", "bron", "pro_beelden.py")
os.environ.setdefault("STUDIO_DIR", os.path.join(ONTW, "..", "commercie", "filmpjes", "studio"))
_oud = sys.argv
sys.argv = ["x", "--", ZIP, UIT, "b", "heel", SAMPLES, SCHAAL]
M = {"__name__": "pro_beelden", "__file__": PRO}
exec(compile(open(PRO, encoding="utf-8").read().replace("\nmain()\n", "\n"), PRO, "exec"), M)  # noqa: S102
sys.argv = _oud
M["H"] = 300.0
meting = {"figuur": "AvatarSample_D (VRoid sample avatar, CC0 volgens opengameart)",
          "pro": os.environ.get("AV_PRO", "Click Joints Pro van main, levering/maak_kit.py, 30 cm")}

naam = next(o.get("cj_figuur") for o in bpy.context.scene.objects if o.get("cj_figuur"))
bron = bpy.data.objects["Body"]
objs = [o for o in M["zichtbaar"](naam) if "too_thin" not in o.name]
meting["delen"] = len(objs)
meting["gewrichten"] = sorted({o.get("cj_naam") for o in objs if o.get("cj_naam")})
log("figuur", naam, len(objs), "delen", meting["gewrichten"])

# kleur van de avatar naar de figuur en goud bij de gewrichten: letterlijk de code van #876
GEP = os.path.join(ONTW, "pro-avatar-geposeerd", "bron", "geposeerd_render.py")
_src = open(GEP, encoding="utf-8").read()
_a = _src.index("# ------------------------------------------------------------------ kleur van de avatar")
_b = _src.index("# ------------------------------------------------------------------ pose met de schuif")
exec(compile(_src[_a:_b], GEP, "exec"), globals())  # noqa: S102

inst = bpy.context.scene.click_joints
try:
    bpy.context.window_manager.cj_scharnier_boog = False
    inst.toon_bereik = False
except Exception:  # noqa: BLE001
    pass
inst.uit_elkaar = False
M["U"]().zet_alle(bpy.context.scene)

HOEK = float(os.environ.get("AV_HOEK", "205"))
_h = math.radians(HOEK)
ZIJ = Vector((-math.cos(_h), -math.sin(_h), 0))   # links in beeld, haaks op de kijkrichting

# ------------------------------------------------------------------ 1. uit elkaar (rustpose), als kopie links
meting["uit_keer"] = float(os.environ.get("AV_UIT", "1.6"))
bpy.context.view_layer.update()
RUST = {o.name: o.matrix_world.copy() for o in objs}
M["pose_en_uiteen"](objs, meting["uit_keer"])
uit = []
for o in objs:
    c = o.copy()
    for k in list(c.keys()):
        del c[k]
    bpy.context.scene.collection.objects.link(c)
    c.delta_location = (0, 0, 0)
    c.delta_rotation_euler = (0, 0, 0)
    c.delta_rotation_quaternion = (1, 0, 0, 0)
    c.matrix_world = o.matrix_world.copy()
    c.name = "uit_" + o.name
    uit.append(c)
for o in objs:   # terug naar de rustplek, anders telt pose_en_uiteen het uit elkaar schuiven als rust
    o.matrix_world = RUST[o.name]
bpy.context.view_layer.update()

# ------------------------------------------------------------------ 2. pose met de schuif en kogels van de add-on
SCH = json.loads(os.environ.get("AV_SCHARNIER", '{"Left knee": 100, "Left elbow": 110, "Right elbow": 70}'))
KOG = json.loads(os.environ.get("AV_KOGEL", '{"Left shoulder": [20, [0, 0, -1]], "Right shoulder": [20, [0, 0, -1]], "Neck": [15, [1, 0, 0]]}'))
meting["pose"] = {n: M["buig"](n, g) for n, g in SCH.items()}
meting["kogels"] = M["pose_kogels"](objs, {n: (g, Vector(r)) for n, (g, r) in KOG.items()})
meting["ouders"] = M["pose_en_uiteen"](objs, 0.0)
objs = [o for o in M["zichtbaar"](naam) if "too_thin" not in o.name]
log("pose", meting["pose"], meting["kogels"])

# de geposeerde figuur een kwartslag gedraaid (AV_DRAAI graden om de verticale as), zodat buigen naar voren zichtbaar
# is terwijl de delen links recht van voren te zien zijn. Alleen de plek in de scène, de vorm blijft.
pc = sum((o.matrix_world @ Vector(c) for o in objs for c in o.bound_box), Vector()) / (8 * len(objs))
meting["draai"] = float(os.environ.get("AV_DRAAI", "0"))
_d = Matrix.Translation(pc) @ Matrix.Rotation(math.radians(meting["draai"]), 4, "Z") @ Matrix.Translation(-pc)
for o in objs:
    o.matrix_world = _d @ o.matrix_world
bpy.context.view_layer.update()
# uit elkaar links ernaast, zelfde vloer
lo_p, lo_u = M["laagste"](objs), M["laagste"](uit)
uc = sum((o.matrix_world @ Vector(c) for o in uit for c in o.bound_box), Vector()) / (8 * len(uit))
AFST = float(os.environ.get("AV_AFSTAND", "330"))
doel = pc + ZIJ * AFST
for c in uit:
    c.matrix_world = Matrix.Translation(Vector((doel.x - uc.x, doel.y - uc.y, lo_p - lo_u))) @ c.matrix_world
bpy.context.view_layer.update()

for o in bpy.context.scene.objects:
    if o.type == "MESH" and o not in objs and o not in uit:
        o.hide_render = True

M["studio"](M["laagste"](objs))
for o in bpy.context.scene.objects:
    if o.name.startswith("studio_wand"):
        o.visible_camera = False
M["render_instellingen"](int(os.environ.get("AV_BX", "1600")), int(os.environ.get("AV_BY", "1100")))
bpy.context.scene.render.film_transparent = True
# AV_ALLEEN=uit of figuur: alleen die helft in beeld, eigen kader (#983 ronde 2: geposeerd groot vooraan, keuring #985)
ALLEEN = os.environ.get("AV_ALLEEN", "")
if ALLEEN == "uit":
    for o in objs:
        o.hide_render = True
elif ALLEEN == "figuur":
    for o in uit:
        o.hide_render = True
alle = uit if ALLEEN == "uit" else objs if ALLEEN == "figuur" else objs + uit
meting["alleen"] = ALLEEN or "beide"
M["kader"](alle, HOEK, float(os.environ.get("AV_HV", "10")), (0.03, 0.97), 0.45, lens=70, ymid=0.5)

from bpy_extras.object_utils import world_to_camera_view  # noqa: E402
sc = bpy.context.scene


def vak(lijst):
    pts = [world_to_camera_view(sc, sc.camera, o.matrix_world @ Vector(c)) for o in lijst for c in o.bound_box]
    return [round(min(p.x for p in pts), 4), round(1 - max(p.y for p in pts), 4),
            round(max(p.x for p in pts), 4), round(1 - min(p.y for p in pts), 4)]


meting["vak_uit"] = vak(uit)
meting["vak_figuur"] = vak(objs)
sc.render.filepath = os.path.join(UIT, f"kit_{ALLEEN}.png" if ALLEEN else "kit.png")
bpy.ops.render.render(write_still=True)
json.dump(meting, open(os.path.join(UIT, f"kit_{ALLEEN}.json" if ALLEEN else "kit.json"), "w"), indent=1, ensure_ascii=False, default=str)
log("KLAAR", sc.render.filepath)
