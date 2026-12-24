"""Beelden van de demofilm, met de echte add-on gemaakt.

python film.py <scene> <uitmap> [--proef 0,40,90] [--deel k/n] [--klein]
Scenes: eend, tas, jas, kubus, reeks. Het onderwerp blijft in het middelste vierkant, zodat staand bijsnijden kan.
"""
import argparse
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HIER, os.path.dirname(HIER)]
import modellen as M  # noqa: E402
import zipper_anything as za  # noqa: E402
from zipper_anything import make, nodes  # noqa: E402


def soepel(x, a, b):
    t = min(1, max(0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def studio(kleur, camera, kijk, lens=60, vloer=None, licht=1.0):
    s = bpy.context.scene
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    s.collection.objects.link(cam)
    s.camera = cam
    cam.data.lens = lens
    richt(cam, camera, kijk)
    if vloer is not None:                                            # vloer die met een bocht achterwand wordt
        n, br = 40, 40
        prof = [(-14, 0)] + [(6 + 4 * math.sin(a), 4 - 4 * math.cos(a)) for a in np.linspace(0, math.pi / 2, n)] + [(10, 25)]
        vs = [(x, y, vloer + z) for y, z in prof for x in (-br, br)]
        me = bpy.data.meshes.new("Vloer")
        me.from_pydata(vs, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)])
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.materials.append(M.stof("Vloer", kleur, .9, 0, sheen=0))
        s.collection.objects.link(bpy.data.objects.new("Vloer", me))
    for loc, e, sz, k in (((-4, -5, 6), 620, 3.0, (1, .95, .88)), ((5.5, -3.5, 3), 210, 4, (.85, .92, 1)),
                          ((1.5, 4.5, 5), 420, 2, (1, 1, 1))):
        d = bpy.data.lights.new("L", "AREA")
        d.energy, d.size, d.color = e * licht, sz, k
        o = bpy.data.objects.new("L", d)
        s.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector(kijk) - o.location).to_track_quat("-Z", "Y").to_euler()
    w = bpy.data.worlds.new("W")
    s.world = w
    if not w.use_nodes:
        w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.75, .82, .95, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .45
    return cam


def richt(cam, plek, kijk):
    cam.location = plek
    cam.rotation_euler = (Vector(kijk) - Vector(plek)).to_track_quat("-Z", "Y").to_euler()


def rits(ob, look, line=None):
    n = make.zip_up(bpy.context, ob, look, line)
    ob.hide_render = True
    return n, nodes.modifier(n)


def zet(n, mod, **kw):
    for k, v in kw.items():
        nodes.put(mod, k.replace("_", " "), v)
    n.update_tag()


def op_model(ob, start, richting, punten):
    """Lijn door stralen vanaf buiten: punten zijn (x, y, z) startpunten."""
    from mathutils.bvhtree import BVHTree
    b = BVHTree.FromPolygons([v.co for v in ob.data.vertices], [tuple(p.vertices) for p in ob.data.polygons])
    p, n = [], []
    for q in punten:
        h = b.ray_cast(Vector(q), Vector(richting))
        if h[0] is not None:
            p.append(h[0])
            n.append(h[1])
    return np.array(p), np.array(n)


def eend():
    """Badeend gaat open, kleinere eend wipt eruit en gaat weer naar binnen."""
    groot, los = M.badeend()
    klein, klos = M.badeend((.10, .52, .85))
    houder = bpy.data.objects.new("Klein", None)
    bpy.context.collection.objects.link(houder)
    for o in [klein] + klos:
        o.parent = houder
    lijn = op_model(groot, None, (0, 1, 0), [(0, -5, z) for z in np.linspace(.70, -.62, 100)])
    n, mod = rits(groot, dict(inside="NONE", teeth="METAL", metal="SILVER", slider="RING", width=1.4, scale=.8,
                              tape_color=(.02, .02, .025, 1), lining_color=(.75, .03, .06, 1)), lijn)
    cam = studio((.93, .42, .36), (2.6, -9.6, 2.3), (0, 0, .45), 55, -.80)

    def stap(f):                                                     # 168 beelden = 7 seconden op 24
        o = soepel(f, 14, 58) - soepel(f, 118, 156)
        zet(n, mod, Open=o)
        uit = soepel(f, 52, 72) - soepel(f, 100, 118)
        wip = .10 * math.sin((f - 72) * .42) * math.exp(-max(0, f - 72) * .07) if f > 72 else 0
        houder.scale = [.43 + .02 * uit] * 3
        houder.location = (0, .02 - .95 * uit, -.12 + .04 * uit + wip * .3)
        houder.rotation_euler = (wip * .5 - .1 * uit, 0, .35 * math.sin((f - 66) * .16) * uit)
        a = -.10 + .16 * f / 168
        richt(cam, (9.9 * math.sin(.26 + a), -9.9 * math.cos(.26 + a), 2.2), (0, 0, .55))
    return stap, 168


def beer():
    """Knuffelbeer vol gekleurde ballen."""
    lijf, los = M.beer()
    lijn = op_model(lijf, None, (0, 1, 0), [(0, -5, z) for z in np.linspace(.40, -1.08, 100)])
    n, mod = rits(lijf, dict(inside="BALLS", teeth="METAL", metal="GOLD", width=1.4, scale=.75,
                             tape_color=(.03, .02, .02, 1), lining_color=(.75, .03, .06, 1)), lijn)
    cam = studio((.16, .50, .58), (2.6, -9.6, 2.3), (0, 0, .1), 52, -1.36)

    def stap(f):                                                     # 120 beelden = 5 seconden
        zet(n, mod, Open=soepel(f, 10, 64) - soepel(f, 84, 114))
        a = .10 + .22 * f / 120
        richt(cam, (9.9 * math.sin(a), -9.9 * math.cos(a), 1.7), (0, 0, .13))
    return stap, 120


def tas():
    ob, lijn, _ = M.tas()
    n, mod = rits(ob, dict(inside="NONE", teeth="METAL", metal="GOLD", slider="LONG", tape_color=(.02, .02, .02, 1),
                           lining_color=(.62, .40, .16, 1), scale=.75, width=1.2), lijn)
    cam = studio((.80, .70, .56), (3, -8, 5), (0, 0, 0), 47, -.70)

    def stap(f):                                                     # 144 beelden = 6 seconden
        zet(n, mod, Open=.0 + soepel(f, 14, 72) - soepel(f, 92, 134))
        a = .30 + .24 * f / 144
        richt(cam, (9.0 * math.sin(a), -9.0 * math.cos(a), 5.4), (0, 0, .08))
    return stap, 144


def jas():
    ob, lijn, _ = M.jas()
    n, mod = rits(ob, dict(inside="NONE", ends="OPEN", teeth="PLASTIC", metal="SILVER", slider="LONG", scale=.65,
                           tape_color=(.02, .02, .02, 1), lining_color=(.72, .26, .04, 1), width=1.1), lijn)
    ob.location.z = 0
    cam = studio((.42, .52, .60), (3, -8, 1), (0, 0, 0), 54, -1.9)

    def stap(f):                                                     # 120 beelden = 5 seconden
        zet(n, mod, Open=.92 * (soepel(f, 10, 62) - soepel(f, 78, 112)))
        a = .10 + .34 * f / 120
        richt(cam, (8.6 * math.sin(a), -8.6 * math.cos(a), 1.5), (0, 0, -.02))
    return stap, 120


def dans():
    """Dezelfde jas met botten: hij draait en buigt, en de rits blijft goed zitten en gaat open."""
    ob, lijn, _ = M.jas()
    data = bpy.data.armatures.new("Botten")
    arm = bpy.data.objects.new("Botten", data)
    bpy.context.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    heup, borst = data.edit_bones.new("heup"), data.edit_bones.new("borst")
    heup.head, heup.tail = (0, 0, -1.2), (0, 0, -.3)
    borst.head, borst.tail, borst.parent = (0, 0, -.3), (0, 0, 1.1), heup
    bpy.ops.object.mode_set(mode="OBJECT")
    groep = [ob.vertex_groups.new(name=n) for n in ("heup", "borst")]
    for v in ob.data.vertices:
        romp = math.hypot(v.co.x / (.80 + .10 * math.sin((v.co.z + 1.2) * 1.5)), v.co.y / .5)
        diep = min(1, max(0, (.56 - v.co.z) / 1.61))                 # onder de oksel hangt de mouw los van de romp
        as_ = .70 + .66 * diep + .10 * math.sin(diep * math.pi)
        mouw = math.hypot(abs(v.co.x) - as_, v.co.y + .14 * diep) / (.345 - .085 * diep) < romp + .25
        w = soepel(max(v.co.z, -.42) if mouw else v.co.z, -1.0, .35)
        groep[0].add([v.index], 1 - w, "REPLACE")
        groep[1].add([v.index], w, "REPLACE")
    ob.modifiers.new("Botten", "ARMATURE").object = arm
    n, mod = rits(ob, dict(inside="NONE", ends="OPEN", teeth="PLASTIC", metal="SILVER", slider="LONG", scale=.65,
                           tape_color=(.02, .02, .02, 1), lining_color=(.72, .26, .04, 1), width=1.1), lijn)
    cam = studio((.42, .52, .60), (3, -8, 1), (0, 0, 0), 54, -1.9)
    bot = arm.pose.bones["borst"]
    bot.rotation_mode = "XYZ"

    def stap(f):                                                     # 120 beelden = 5 seconden
        t = f / 120 * 2 * math.pi
        bot.rotation_euler = (.16 * math.sin(2 * t), .55 * math.sin(t * 2 + .4) * soepel(f, 0, 20) * soepel(120 - f, 0, 16),
                              .20 * math.sin(t) )
        zet(n, mod, Open=.08 + .72 * (soepel(f, 14, 60) - soepel(f, 84, 114)))
        richt(cam, (8.6 * math.sin(.24), -8.6 * math.cos(.24), 1.5), (0, 0, -.02))
    return stap, 120


def kubus():
    """Wat je krijgt als je op de standaardkubus een keer op de knop drukt."""
    bpy.ops.mesh.primitive_cube_add()
    ob = bpy.context.object
    ob.data.materials.append(M.stof("Blauw", (.05, .20, .62), .4, 0, sheen=0))
    n, mod = rits(ob, {})
    cam = studio((.88, .80, .40), (3, -8, 3), (0, 0, 0), 60, -1.02)

    def stap(f):                                                     # 96 beelden = 4 seconden
        zet(n, mod, Open=soepel(f, 8, 52) - soepel(f, 64, 90))
        a = .38 + .2 * f / 96
        richt(cam, (9 * math.sin(a), -9 * math.cos(a), 3.2), (0, 0, .05))
    return stap, 96


SCENES = {"beer": beer, "eend": eend, "tas": tas, "jas": jas, "dans": dans, "kubus": kubus}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("scene")
    a.add_argument("uit")
    a.add_argument("--proef")
    a.add_argument("--deel", default="0/1")
    a.add_argument("--klein", action="store_true")
    a.add_argument("--stap", type=int, default=1)
    a.add_argument("--samples", type=int, default=40)
    a = a.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if not hasattr(bpy.types.Scene, "zipper_anything"):
        za.register()
    s = bpy.context.scene
    stap, aantal = SCENES[a.scene]()
    s.render.engine = "CYCLES"
    s.cycles.samples, s.cycles.use_denoising, s.cycles.max_bounces = a.samples, True, 5
    s.cycles.seed = 7
    s.view_settings.view_transform, s.view_settings.look = "AgX", "AgX - High Contrast"
    s.view_settings.exposure = -.35
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = (960, 540) if a.klein else (1920, 1080)
    s.render.image_settings.file_format, s.render.image_settings.quality = "JPEG", 95
    os.makedirs(a.uit, exist_ok=True)
    k, m = map(int, a.deel.split("/"))
    beelden = [int(x) for x in a.proef.split(",")] if a.proef else list(range(0, aantal, a.stap))[k::m]
    for f in beelden:
        pad = os.path.join(a.uit, "%s_%04d.jpg" % (a.scene, f))
        if os.path.exists(pad) and not a.proef:
            continue
        stap(f)
        s.render.filepath = pad
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
    sys.stdout.flush()
    os._exit(0)
