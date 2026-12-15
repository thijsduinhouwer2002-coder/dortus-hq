"""Proef: gewone Automatic Weights tegenover Bind to rig op een rommelig figuur (eigen geometrie, geen bronbestand).

Draaien:  blender -b --factory-startup --python-exit-code 1 -P proef.py -- <uitmap>
Het figuur heeft wat echte modellen (VRoid, Meshy, Tripo, gekochte kits) vaak hebben:
  - lijf, hoofd, armen en benen als losse, overlappende schillen in één mesh;
  - een jas als open schil (geen dop, niet-gesloten randen) over het lijf;
  - haar als losse, platte kaartjes;
  - dubbele punten: het hoofd zit er twee keer in op dezelfde plek (niet samengevoegd).
"""
import ctypes
import ctypes.wintypes as wt
import json
import math
import os
import sys
import time

import bpy
from mathutils import Euler, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HIER))
import bind_to_rig  # noqa: E402

UIT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else HIER


def piek_ram_mb():
    class PMC(ctypes.Structure):
        _fields_ = [("cb", wt.DWORD), ("PageFaultCount", wt.DWORD), ("PeakWorkingSetSize", ctypes.c_size_t),
                    ("WorkingSetSize", ctypes.c_size_t), ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPagedPoolUsage", ctypes.c_size_t), ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaNonPagedPoolUsage", ctypes.c_size_t), ("PagefileUsage", ctypes.c_size_t),
                    ("PeakPagefileUsage", ctypes.c_size_t)]
    c = PMC()
    c.cb = ctypes.sizeof(PMC)
    k = ctypes.windll.kernel32
    k.GetCurrentProcess.restype = ctypes.c_void_p
    k.K32GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, wt.DWORD]
    k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb)
    return round(c.PeakWorkingSetSize / 1048576, 1)


def leeg_maken():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes):
        bpy.data.meshes.remove(m)


def _cil(r, a, b, segs=16, ringen=8, doppen=True):
    """bmesh-loze cilinder tussen punten a en b: (verts, faces)."""
    a, b = Vector(a), Vector(b)
    as_ = (b - a).normalized()
    hulp = Vector((0, 0, 1)) if abs(as_.z) < 0.9 else Vector((1, 0, 0))
    u = as_.cross(hulp).normalized()
    w = as_.cross(u)
    vs, fs = [], []
    for i in range(ringen + 1):
        c = a.lerp(b, i / ringen)
        for j in range(segs):
            t = 2 * math.pi * j / segs
            vs.append(c + r * (math.cos(t) * u + math.sin(t) * w))
    for i in range(ringen):
        for j in range(segs):
            k, l = i * segs + j, i * segs + (j + 1) % segs
            fs.append((k, l, l + segs, k + segs))
    if doppen:
        fs.append(tuple(range(segs))[::-1])
        fs.append(tuple(ringen * segs + j for j in range(segs)))
    return vs, fs


def _bol(r, c, segs=20, ringen=12):
    c = Vector(c)
    vs = [c + Vector((0, 0, r))]
    fs = []
    for i in range(1, ringen):
        f = math.pi * i / ringen
        for j in range(segs):
            t = 2 * math.pi * j / segs
            vs.append(c + r * Vector((math.sin(f) * math.cos(t), math.sin(f) * math.sin(t), math.cos(f))))
    vs.append(c + Vector((0, 0, -r)))
    for j in range(segs):
        fs.append((0, 1 + j, 1 + (j + 1) % segs))
    for i in range(ringen - 2):
        for j in range(segs):
            k, l = 1 + i * segs + j, 1 + i * segs + (j + 1) % segs
            fs.append((k, k + segs, l + segs, l))
    z = len(vs) - 1
    for j in range(segs):
        k, l = 1 + (ringen - 2) * segs + j, 1 + (ringen - 2) * segs + (j + 1) % segs
        fs.append((k, z, l))
    return vs, fs


def rommelig_figuur(naam, dx):
    delen = []
    d = lambda vf: delen.append(vf)  # noqa: E731
    d(_cil(0.17, (0, 0, 0.88), (0, 0, 1.48), 20, 10))                    # lijf
    d(_bol(0.12, (0, 0, 1.64)))                                           # hoofd
    d(_bol(0.12, (0, 0, 1.64)))                                           # hoofd nog eens: dubbele punten
    d(_cil(0.055, (0.12, 0, 1.40), (0.74, 0, 1.40), 12, 12))              # arm L
    d(_cil(0.055, (-0.12, 0, 1.40), (-0.74, 0, 1.40), 12, 12))            # arm R
    d(_cil(0.075, (0.10, 0, 0.98), (0.10, 0, 0.02), 14, 14))              # been L
    d(_cil(0.075, (-0.10, 0, 0.98), (-0.10, 0, 0.02), 14, 14))            # been R
    d(_cil(0.20, (0, 0, 0.92), (0, 0, 1.46), 24, 10, doppen=False))       # jas: open schil
    d(_cil(0.07, (0.14, 0, 1.40), (0.44, 0, 1.40), 12, 6, doppen=False))  # mouw L
    d(_cil(0.07, (-0.14, 0, 1.40), (-0.44, 0, 1.40), 12, 6, doppen=False))  # mouw R
    for i in range(14):                                                    # haar: platte kaartjes
        t = math.pi * (0.15 + 0.7 * i / 13) + math.pi
        c = Vector((0.125 * math.cos(t), 0.125 * math.sin(t), 1.70))
        u = Vector((-math.sin(t), math.cos(t), 0)) * 0.03
        vs = [c - u, c + u, c + u + Vector((0, 0, -0.22)), c - u + Vector((0, 0, -0.22))]
        delen.append((vs, [(0, 1, 2, 3)]))
    allv, allf = [], []
    for vs, fs in delen:
        o = len(allv)
        allv += [tuple(v) for v in vs]
        allf += [tuple(i + o for i in f) for f in fs]
    me = bpy.data.meshes.new(naam)
    me.from_pydata(allv, [], allf)
    me.update()
    obj = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(obj)
    obj.location.x = dx
    return obj


BOTTEN = [  # naam, kop, staart, ouder
    ("hips", (0, 0, 0.92), (0, 0, 1.18), None),
    ("chest", (0, 0, 1.18), (0, 0, 1.44), "hips"),
    ("head", (0, 0, 1.50), (0, 0, 1.80), "chest"),
    ("upper_arm.L", (0.16, 0, 1.40), (0.44, 0, 1.40), "chest"),
    ("forearm.L", (0.44, 0, 1.40), (0.72, 0, 1.40), "upper_arm.L"),
    ("upper_arm.R", (-0.16, 0, 1.40), (-0.44, 0, 1.40), "chest"),
    ("forearm.R", (-0.44, 0, 1.40), (-0.72, 0, 1.40), "upper_arm.R"),
    ("thigh.L", (0.10, 0, 0.95), (0.10, 0, 0.50), "hips"),
    ("shin.L", (0.10, 0, 0.50), (0.10, 0, 0.05), "thigh.L"),
    ("thigh.R", (-0.10, 0, 0.95), (-0.10, 0, 0.50), "hips"),
    ("shin.R", (-0.10, 0, 0.50), (-0.10, 0, 0.05), "thigh.R"),
]


def armature(naam, dx):
    ad = bpy.data.armatures.new(naam)
    arm = bpy.data.objects.new(naam, ad)
    bpy.context.scene.collection.objects.link(arm)
    arm.location.x = dx
    bpy.context.view_layer.objects.active = arm
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.ops.object.mode_set(mode="EDIT")
    for n, k, s, p in BOTTEN:
        b = ad.edit_bones.new(n)
        b.head, b.tail = k, s
        if p:
            b.parent = ad.edit_bones[p]
            b.use_connect = Vector(ad.edit_bones[p].tail) == Vector(k)
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm


ARM, ARM_R = 60, 45


def pose(arm):
    pb = arm.pose.bones
    for b in pb:
        b.rotation_mode = "XYZ"
    # arm 60 graden omhoog: om de lokale X-as (horizontaal, dwars op de arm)
    pb["upper_arm.L"].rotation_euler = Euler((math.radians(ARM), 0, 0))
    pb["forearm.L"].rotation_euler = Euler((math.radians(ARM / 2), 0, 0))
    pb["upper_arm.R"].rotation_euler = Euler((math.radians(-ARM_R), 0, 0))
    pb["thigh.R"].rotation_euler = Euler((math.radians(-60), 0, 0))
    pb["shin.R"].rotation_euler = Euler((math.radians(80), 0, 0))
    pb["head"].rotation_euler = Euler((0, 0, math.radians(25)))


def gewone_methode(obj, arm):
    bind_to_rig._alleen(arm, obj)
    t0 = time.perf_counter()
    print("BTR_GEWOON_START", flush=True)
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    print("BTR_GEWOON_EIND", flush=True)
    return {"lege_punten": bind_to_rig.lege_punten(obj), "tijd_s": round(time.perf_counter() - t0, 2)}


def materiaal(naam, kleur):
    m = bpy.data.materials.new(naam)
    m.diffuse_color = kleur
    return m


def tekst(s, loc, grootte=0.09):
    cu = bpy.data.curves.new("t", "FONT")
    cu.body = s
    cu.size = grootte
    cu.align_x = "CENTER"
    o = bpy.data.objects.new("t", cu)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (math.radians(90), 0, math.radians(KIJKHOEK))
    o.data.materials.append(materiaal("tekst", (0.05, 0.05, 0.05, 1)))
    return o


KIJKHOEK = 30


def render(pad, ortho=4.7, midden=(0, 0, 1.0)):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "MATERIAL"
    sc.display.shading.show_cavity = False
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000
    sc.render.film_transparent = False
    sc.world = sc.world or bpy.data.worlds.new("w")
    sc.world.color = (0.82, 0.84, 0.86)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam)
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = ortho
    hoek = math.radians(KIJKHOEK)
    cam.location = (6 * math.sin(hoek) + midden[0], -6 * math.cos(hoek), midden[2])
    cam.rotation_euler = (math.radians(90), 0, hoek)
    sc.camera = cam
    sc.render.filepath = pad
    bpy.ops.render.render(write_still=True)


def main():
    leeg_maken()
    os.makedirs(UIT, exist_ok=True)
    verslag = {"blender": bpy.app.version_string}

    a_obj, a_arm = rommelig_figuur("gewoon", -0.9), armature("rig_gewoon", -0.9)
    b_obj, b_arm = rommelig_figuur("bind", 0.9), armature("rig_bind", 0.9)
    verslag["punten"] = len(a_obj.data.vertices)
    verslag["vlakken"] = len(a_obj.data.polygons)

    ram0 = piek_ram_mb()
    verslag["gewoon"] = gewone_methode(a_obj, a_arm)
    verslag["gewoon"]["piek_ram_mb_na"] = piek_ram_mb()
    verslag["bind"] = bind_to_rig.bind(b_obj, b_arm)
    verslag["bind"]["piek_ram_mb_na"] = piek_ram_mb()
    verslag["piek_ram_mb_voor"] = ram0

    huid = materiaal("huid", (0.85, 0.62, 0.48, 1))
    for o in (a_obj, b_obj):
        o.data.materials.append(huid)
        for p in o.data.polygons:
            p.use_smooth = False
    for arm in (a_arm, b_arm):
        pose(arm)
        arm.hide_render = True
    tekst("Automatic Weights (Ctrl+P)", (-0.9, 0, 2.2))
    tekst(f"{verslag['gewoon']['lege_punten']} of {verslag['punten']} vertices without weight",
          (-0.9, 0, 2.03), 0.06)
    tekst("Bind to rig (prototype)", (0.9, 0, 2.2))
    tekst(f"{verslag['bind']['lege_punten']} of {verslag['punten']} vertices without weight",
          (0.9, 0, 2.03), 0.06)
    tekst("same model, same rig, same pose", (0, 0, -0.25), 0.06)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "proef.blend"))
    render(os.path.join(UIT, "voor-na.png"))
    print("BTR_VERSLAG " + json.dumps(verslag), flush=True)
    with open(os.path.join(UIT, "verslag.json"), "w", encoding="utf-8") as f:
        json.dump(verslag, f, indent=1)


if __name__ == "__main__":
    main()
