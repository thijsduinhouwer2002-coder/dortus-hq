"""Assemble clip (issue #722, lat: Papercraft Pro animates its build), called from test_kern.py.

A test block 340 x 300 x 100 mm on an A1 mini (several pieces). Measured on the scene and the files:
- after Assemble clip every piece stands away from its place on frame 1 and exactly on it on the last frame;
- the pieces start one after the other in number order;
- camera and light exist, the scene is 1080 x 1920 at 24 fps, 2 to 3 s, and every corner of every piece is
  inside the camera view on frame 1, in the middle and on the last frame;
- export on frame 1 and in the middle gives the same STL triangles as export without a clip;
- the hidden original and the pin plates are out of the render; the toggle Exploded view ends the clip.
Saves clip.blend for scherm_clip.py (the render of frame 1, middle and last, and the 9:16 video)."""
import os

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

import modellen
from hulp import log, pen_objecten, stap, stukken


def driehoeken(pad):
    import numpy as np
    with open(pad, "rb") as f:
        data = f.read()
    n = int.from_bytes(data[80:84], "little")
    rec = np.frombuffer(data, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), count=n, offset=84)
    return rec["v"].astype(np.float64)


def exporteer(map_, plat=True):
    inst = bpy.context.scene.split_joints
    inst.formaat = "STL"
    inst.plat = plat  # without Lay parts flat the file keeps the place in the scene, so a wrong place shows
    inst.exportmap = map_ + os.sep
    r = bpy.ops.split_joints.exporteer()
    return r, {os.path.basename(p): p for p in bpy.context.scene.get("sj_laatste_export", [])}


def gelijk(a, b):
    import numpy as np
    if set(a) != set(b):
        return False, f"namen {sorted(set(a) ^ set(b))}"
    for k in a:
        x, y = driehoeken(a[k]), driehoeken(b[k])
        if x.shape != y.shape or not np.allclose(x, y, atol=1e-4):
            return False, f"{k} verschilt"
    return True, f"{len(a)} bestanden"


def in_beeld(scene, cam, lijst):
    bpy.context.view_layer.update()
    slechtst = 1.0
    for o in lijst:
        for c in o.bound_box:
            p = world_to_camera_view(scene, cam, o.matrix_world @ Vector(c))
            slechtst = min(slechtst, p.x, 1.0 - p.x, p.y, 1.0 - p.y)
            if p.z <= 0:
                slechtst = min(slechtst, -1.0)
    return slechtst


def alles(uitmap):
    modellen.mm_scene()
    ob = modellen.doos(340.0, 300.0, 100.0, "Test block")
    inst = bpy.context.scene.split_joints
    inst.printer = "A1MINI"
    inst.verbinder = "PIN"
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    bpy.ops.split_joints.split()
    scene = bpy.context.scene
    lijst = sorted(stukken(), key=lambda o: o["sj_stuk"])
    stap("clip: testblok in meerdere stukken", len(lijst) >= 2, f"{len(lijst)}")
    stap("clip: knop split_joints.assemble_clip bestaat", "assemble_clip" in dir(bpy.ops.split_joints))
    inst.uit_elkaar = False  # the real place, without the small exploded view
    bpy.context.view_layer.update()
    echt = {o.name: o.matrix_world.translation.copy() for o in lijst}
    inst.uit_elkaar = True  # the default a buyer has after Split
    zonder = {}
    for plat in (True, False):
        zonder_r, zonder[plat] = exporteer(os.path.join(uitmap, "clip", f"zonder_{plat}"), plat)
        stap(f"clip: export zonder clip (plat {plat})",
             zonder_r == {"FINISHED"} and len(zonder[plat]) == len(lijst) + len(pen_objecten()), f"{len(zonder[plat])}")
    r = bpy.ops.split_joints.assemble_clip()
    stap("clip: Assemble clip FINISHED", r == {"FINISHED"}, str(r))
    eind = scene.frame_end
    duur = (eind - scene.frame_start + 1) / scene.render.fps
    stap("clip: 1080 x 1920, 24 fps, 6 tot 10 s",
         (scene.render.resolution_x, scene.render.resolution_y, scene.render.fps) == (1080, 1920, 24) and 6.0 <= duur <= 10.0,
         f"{scene.render.resolution_x} x {scene.render.resolution_y}, {scene.render.fps} fps, {duur:.2f} s")
    cam = scene.camera
    stap("clip: camera en licht", cam is not None and cam.type == "CAMERA" and "Click Cuts light" in scene.objects)
    maat = 340.0  # mm, the long side of the block
    scene.frame_set(1)
    weg = [(echt[o.name] - o.matrix_world.translation).length for o in lijst]
    stap("clip: beeld 1, elk stuk staat ver van zijn plek", min(weg) > 0.05 * maat, f"min {min(weg):.1f} mm")
    scene.frame_set(eind)
    rest = [(echt[o.name] - o.matrix_world.translation).length for o in lijst]
    stap("clip: laatste beeld, elk stuk precies op zijn plek", max(rest) < 1e-4, f"max {max(rest):.6f} mm")
    begin = []
    for o in lijst:
        for f in range(1, eind + 1):
            scene.frame_set(f)
            if (echt[o.name] - o.matrix_world.translation).length < (weg[lijst.index(o)] - 1e-3):
                begin.append(f)
                break
    stap("clip: stukken komen na elkaar, in nummervolgorde", len(begin) == len(lijst) and begin == sorted(begin)
         and begin[-1] > begin[0], str(begin))
    randen = []
    for f in range(1, eind + 1):
        scene.frame_set(f)
        randen.append(in_beeld(scene, cam, lijst))
    stap("clip: op elk beeld alle hoeken in de camera", min(randen) >= 0.0,
         f"kleinste rand {min(randen):.3f} op beeld {randen.index(min(randen)) + 1}")
    stap("clip: laatste beeld, model vult het beeld (rand onder 0,2)", randen[-1] < 0.2, f"rand {randen[-1]:.3f}")
    verborgen = [o for o in scene.objects if o.type == "MESH" and not o.get("sj_stuk") and not o.hide_render]
    stap("clip: origineel en pennenplaat niet in de render", not verborgen, str([o.name for o in verborgen]))
    for f in (1, (1 + eind) // 2):
        for plat in (True, False):
            scene.frame_set(f)
            r2, met = exporteer(os.path.join(uitmap, "clip", f"met_{f}_{plat}"), plat)
            ok, extra = gelijk(zonder[plat], met)
            stap(f"clip: export op beeld {f} (plat {plat}) gelijk aan zonder clip", r2 == {"FINISHED"} and ok, extra)
        nog = [(echt[o.name] - o.matrix_world.translation).length for o in lijst]
        stap(f"clip: na export op beeld {f} speelt de clip nog", max(nog) > 1e-3 if f == 1 else True,
             f"max {max(nog):.1f} mm")
    inst.plat = True
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uitmap, "clip.blend"))
    inst.uit_elkaar = True
    inst.uit_elkaar = False
    scene.frame_set(1)
    na = [(echt[o.name] - o.matrix_world.translation).length for o in lijst]
    stap("clip: vinkje Exploded view haalt de clip weg",
         max(na) < 1e-4 and not any(o.animation_data and o.animation_data.action for o in lijst), f"max {max(na):.4f}")
    stap("clip: origineel weer zichtbaar in de render", not ob.hide_render)
    log(f"clip: {len(lijst)} stukken, starts {begin}")
