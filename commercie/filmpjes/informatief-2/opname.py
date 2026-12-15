"""Opname informatief-2 (waterdicht): echte Blender 5.3, Suzanne 150 mm breed.
blender --factory-startup --window-geometry 0 0 586 1042 --python opname.py -- <tijdlijn.json> <uitmap> [stap]
Tab, Select > All by Trait > Non Manifold (open randen oranje), Remesh voxel 0,5 mm (300 voxels over 150 mm),
Ctrl A toepassen, opnieuw zoeken: niets meer. Telling van de open randen staat in de log (GEZIEN)."""
import bpy, bmesh, math, os, sys
from mathutils import Euler, Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kader
from kader import ease

S = {}


def open_randen(me):
    bm = bmesh.new(); bm.from_mesh(me)
    n = sum(1 for e in bm.edges if not e.is_manifold); bm.free(); return n


def bouw():
    kader.leeg(0.01)   # 1 eenheid = 10 mm
    bpy.ops.mesh.primitive_monkey_add()
    o = bpy.context.object; o.name = "Suzanne"
    f = 15.0 / o.dimensions.x   # 150 mm breed
    o.scale = (f, f, f)
    bpy.ops.object.transform_apply(scale=True)
    for p in o.data.polygons:
        p.use_smooth = False
    S["o"], S["orig"] = o, o.data
    r = o.modifiers.new("Remesh", "REMESH"); r.mode = "VOXEL"; r.voxel_size = 0.05   # 0,5 mm
    dg = bpy.context.evaluated_depsgraph_get()
    S["dicht"] = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.remove(r)
    print("GEZIEN open randen voor:", open_randen(S["orig"]), "na remesh:", open_randen(S["dicht"]),
          "breedte mm:", round(o.dimensions.x * 10, 1), "voxels over de breedte:", round(o.dimensions.x / 0.05))
    S["toestand"] = None


def zet(k, mode, data, sel, remesh):
    o = S["o"]
    sleutel = (mode, data.name, sel, remesh)
    if S["toestand"] == sleutel:
        return
    k.modus("OBJECT")
    o.data = data
    for m in list(o.modifiers):
        o.modifiers.remove(m)
    if remesh:
        r = o.modifiers.new("Remesh", "REMESH"); r.mode = "VOXEL"; r.voxel_size = 0.05
    me = o.data
    n = len(me.vertices)
    me.vertices.foreach_set("select", [False] * n)
    me.edges.foreach_set("select", [False] * len(me.edges))
    me.polygons.foreach_set("select", [False] * len(me.polygons))
    if sel:
        bm = bmesh.new(); bm.from_mesh(me)
        for e in bm.edges:
            if not e.is_manifold:
                e.select_set(True)
        bm.to_mesh(me); bm.free()
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.context.tool_settings.mesh_select_mode = (False, True, False)
    if mode == "EDIT":
        k.modus("EDIT")
    S["toestand"] = sleutel


def stand(t, k):
    i = k.zin(t)
    T_TAB = k.w(0, 4)
    T_SEL = k.w(1, 4)          # "Non Manifold"
    T_REM = k.w(4, 2)          # "Remesh"
    T_CTRL = k.van(6)
    T_OPN = k.w(6, 4) + 0.3    # "Check again"
    T_EIND = k.van(7)
    if t < T_TAB:
        zet(k, "OBJECT", S["orig"], False, False)
    elif t < T_SEL:
        zet(k, "EDIT", S["orig"], False, False)
    elif t < k.van(4):
        zet(k, "EDIT", S["orig"], True, False)
    elif t < T_REM:
        zet(k, "OBJECT", S["orig"], False, False)
    elif t < T_CTRL:
        zet(k, "OBJECT", S["orig"], False, True)
    elif t < T_CTRL + 0.5:
        zet(k, "OBJECT", S["dicht"], False, False)
    elif t < T_OPN:
        zet(k, "EDIT", S["dicht"], False, False)
    elif t < T_EIND:
        zet(k, "EDIT", S["dicht"], True, False)
    else:
        zet(k, "OBJECT", S["dicht"], False, False)
    # na de remesh: 0,5 mm-gaas in Edit Mode zou zwart worden; randen dun en lichtgrijs, zodat je ziet dat niets oranje is
    th = bpy.context.preferences.themes[0].view_3d
    dicht = t >= T_CTRL + 0.5
    th.edge_width = 1 if dicht else 3
    th.wire_edit = (0.42, 0.42, 0.42) if dicht else (0.0, 0.0, 0.0)
    S["o"].show_wire = k.van(5) + 0.5 <= t < T_CTRL   # voxels zichtbaar bij "300 voxels"
    if S["o"].mode == "OBJECT":
        S["o"].select_set(not (T_REM <= t < T_CTRL))   # draad grijs, niet oranje
    # N-paneel met de maat (150 mm) bij de remesh en het getal
    k.sp.show_region_ui = k.van(4) <= t < T_CTRL
    az = -24 + 2.6 * t + 35 * ease((t - k.van(3)) / 1.0)   # bij "closed shells" om de ogen heen
    el = 82
    D = 27.0
    dist = D
    loc = Vector((0, 0, 0))
    oog = Vector((0, -3.0, 1.2))
    if k.van(2) - 0.3 <= t < k.van(4):      # naar de ogen: daar zitten de open randen
        a = ease((t - k.van(2) + 0.3) / 0.8)
        dist = D - 12.0 * a; loc = oog * a
    if k.van(5) <= t < T_CTRL:               # dicht op het oppervlak: blokjes van 0,5 mm
        a = ease((t - k.van(5)) / 0.9)
        dist = D - 15.0 * a; loc = oog * a
    if T_CTRL + 0.5 <= t < T_EIND:           # zelfde oog: niets licht meer op
        a = ease((t - T_CTRL - 0.5) / 0.6)
        dist = D - 8.0 * a; loc = oog * 0.4 * a
    if t >= T_EIND:
        a = ease((t - T_EIND) / 0.5)
        dist = (D - 8.0) + 8.0 * a; loc = oog * 0.4 * (1 - a)
    rot = Euler((math.radians(el), 0, math.radians(az))).to_quaternion()
    k.r3.view_rotation = rot
    k.r3.view_distance = dist
    if k.sp.show_region_ui:
        loc = loc + rot @ Vector((0.18 * dist / 10.0, 0, 0))
    k.r3.view_location = loc


kader.draai(bouw, stand)
