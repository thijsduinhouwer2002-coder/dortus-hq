"""Pro 1.2.12 (melding Beeldmaker 29 nov), aangeroepen vanuit test_betaald: een scharnier haalt ver van het gewricht
niets van het figuur weg.

Beeldmaker zag op de Knight-STL (Quaternius, CC0, 250 mm, gemaakt door gids_stl_bron.py) dat de knop Elbow met de
3D-cursor zo gedraaid dat de arm omhoog buigt het hoofd weghaalde: deel A was 213 x 57 x 202 mm, en de knop zei
Hinge placed. Het snijvlak bij de elleboog raakt alleen de arm (één lus), dus geen omhulsel H, en de vormen van het
scharnier liepen over het hele figuur. Nu kijkt scharnier.py (verlies.py) na de snede of ver van het gewricht iets
weg is, en snijdt dan opnieuw met H.
(a) Elbow, as-bron 3D cursor, arm buigt omhoog: alles samen nog 250 mm hoog (het hoofd is er) en het scharnier
    geplaatst. Alleen met de Manifold-solver (5.x); in 4.2 slaat de toets over (zie toets).
(b) Elbow zoals in de Short (arm buigt naar voren): geplaatst en 250 mm hoog, zoals eerst."""
import json
import os
import subprocess
import sys
import tempfile

import bpy
from mathutils import Matrix, Vector

ELLEBOOG = Vector((-57.6, 0.0, 164.4))   # zelfde punt als de Short (pro_stl.py) en de melding


def _knight():
    """(figure.stl, gewrichten) uit gids_stl_bron.py, in een eigen Blender zodat deze scene blijft staan."""
    map_ = tempfile.mkdtemp(prefix="cj_knight_")
    bron = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gids_stl_bron.py")
    subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", "--python", bron, "--", map_],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    with open(os.path.join(map_, "gewrichten.json")) as f:
        return os.path.join(map_, "figure.stl"), json.load(f)


def _cursor(plek, lid, h):
    lid, h = Vector(lid).normalized(), Vector(h).normalized()
    y = lid.cross(h).normalized()
    h = y.cross(lid).normalized()
    m = Matrix.Identity(4)
    for i, v in enumerate((h, y, lid)):
        m.col[i][:3] = v
    m.col[3][:3] = plek
    c = bpy.context.scene.cursor
    c.rotation_mode = "QUATERNION"
    c.matrix = m


def _zichtbaar():
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get()]


def _hoogte():
    zs = [(o.matrix_world @ v.co).z for o in _zichtbaar() for v in o.data.vertices]
    return max(zs) - min(zs) if zs else 0.0


def _geval(stap, naam, stl, lid, h, moet_plaatsen):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    s = bpy.context.scene
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.wm.stl_import(filepath=stl)
    ob = bpy.context.active_object
    inst = s.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    voor = _hoogte()
    _cursor(ELLEBOOG, lid, h)
    try:
        uitslag = bpy.ops.click_joints.plaats_preset(deel="ELBOW")
    except RuntimeError as fout:
        print(f"[cj-betaald] melding: {fout}")
        uitslag = {"CANCELLED"}
    na = _hoogte()
    delen = {o.name: tuple(round(c) for c in o.dimensions) for o in _zichtbaar()}
    stap(f"elleboog {naam}: niets ver van het gewricht kwijt (hoogte {round(voor, 1)} mm blijft)",
         abs(na - voor) < 0.5, f"na {round(na, 1)} mm, {uitslag}, delen {delen}")
    if moet_plaatsen:
        geplaatst = uitslag == {"FINISHED"} and len(delen) == 2 and ob.name not in delen
        stap(f"elleboog {naam}: scharnier geplaatst", geplaatst, f"{uitslag}, delen {delen}")
        a = bpy.data.objects.get(ob.name + "_A")
        melding = a.get("cj_melding", "") if a is not None else ""
        stap(f"elleboog {naam}: geen waarschuwing over verlies in de melding (keuring Daan #506)",
             a is not None and "away from the joint" not in melding, repr(melding))


def toets(stap, eigen):
    gewricht = sys.modules[eigen + ".gewricht"]
    if gewricht.solver_naam() == "EXACT":
        # 4.2: alleen Exact, scharnier.py doet daar geen controle (niets veranderd), en Knight.blend is opgeslagen in
        # 5.x, dus 4.2 kan hem niet openen (CI 46237804502: geen gewrichten.json, GEZIEN).
        stap("elleboog Knight: overgeslagen met alleen de Exact-solver (geen verlies-controle, Knight.blend is 5.x)", True)
        return
    stl, gew = _knight()
    lid = gew["LowerArm.R"]["richting"]
    _geval(stap, "Knight, arm buigt omhoog (as-bron 3D cursor)", stl, lid, (0, -1, 0), True)
    _geval(stap, "Knight, arm buigt naar voren zoals in de Short", stl, lid, (0, 0, -1), True)
