"""Toets: modellen met fouten die echte gebruikers hebben (proef 23 dec 2026, gratis versie).

  python e2e/toetsen_fouten.py <zip>      (Blender als python-module; of blender -b --python ... -- <zip>)
Eisen: gaten in een mesh met gesplitste punten (GLB) geven geen holle kopie; binnenstebuiten wordt niet dikker; een deel
onder een scheve ouder houdt zijn vorm; een verdwaald punt verandert Convert to mm niet; losse dichte onderdelen door
elkaar heen wijzen naar Make watertight; elk deel krijgt een eigen bestand; geen rand met vier vlakken in de STL."""
import math
import os
import random
import sys
import tempfile
from importlib import import_module

import bpy  # eerst: als python-module maakt bpy bmesh en mathutils pas vindbaar
import bmesh
import numpy as np
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hulp import fouten, stap  # noqa: E402

C = bpy.context


def ob(naam, maak):
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    maak(bm)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(naam, me)
    C.scene.collection.objects.link(o)
    kies(o)
    return o


def kies(o):
    C.view_layer.update()
    for x in C.view_layer.objects:
        x.select_set(x is o)
    C.view_layer.objects.active = o


def staaf(r=12.0, lang=100.0, m=Matrix()):
    return lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=0.8 * r, depth=lang, matrix=m)


def wereld(o):
    """(volume, kleinste hoek, grootste hoek) in wereldmaat."""
    bm = bmesh.new()
    bm.from_mesh(o.evaluated_get(C.evaluated_depsgraph_get()).data)
    bm.transform(o.matrix_world)
    co = np.array([v.co for v in bm.verts if v.link_faces])
    v = abs(bm.calc_volume(signed=True))
    bm.free()
    return v, co.min(axis=0), co.max(axis=0)


def dicht():
    bpy.ops.click_joints.maak_gesloten()
    return C.view_layer.objects.active


def stl_randen(pad):
    d = open(pad, "rb").read()
    n = int.from_bytes(d[80:84], "little")
    p = np.frombuffer(d[84:], dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")], count=n)["v"].reshape(-1, 3) + 0.0
    t = np.unique(p, axis=0, return_inverse=True)[1].reshape(-1, 3)
    e = np.sort(np.vstack([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), axis=1)
    return np.unique(np.unique(e, axis=0, return_counts=True)[1]).tolist()


def alles():
    sc = C.scene
    sc.unit_settings.scale_length = 0.001

    def glb(bm):  # bol met gaatjes, alle punten gesplitst
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=30)
        bmesh.ops.delete(bm, geom=random.Random(1).sample(list(bm.faces), 5), context="FACES")
        bmesh.ops.split_edges(bm, edges=bm.edges[:])
    v = wereld(dicht_van(ob("glb", glb)))[0]
    vol = 4 / 3 * math.pi * 30 ** 3
    stap(f"gesplitste punten met gaten: kopie is massief ({v:.0f} van {vol:.0f} mm3)", v > 0.95 * vol)

    o = ob("om", staaf())
    voor = wereld(o)
    o.data.flip_normals()
    na = wereld(dicht_van(o))
    stap("binnenstebuiten: kopie even dik", np.abs(na[2] - voor[2]).max() < 0.5 and np.abs(na[1] - voor[1]).max() < 0.5)

    e = bpy.data.objects.new("ouder", None)
    sc.collection.objects.link(e)
    e.scale = (1, 1, 2)
    o = ob("scheef", staaf())
    o.parent, o.rotation_euler = e, (0, 0.8, 0)
    kies(o)
    voor = wereld(o)
    na = wereld(dicht_van(o))
    stap("scheve ouder: kopie houdt de vorm", np.abs(na[2] - voor[2]).max() < 1 and np.abs(na[1] - voor[1]).max() < 1)

    sc.unit_settings.scale_length = 1.0

    def punt(bm):
        staaf(0.2, 1.7)(bm)
        bm.verts.new((60, 0, 0))
    ob("punt", punt)
    bpy.ops.click_joints.zet_om_mm()
    stap("verdwaald punt: een figuur van 1,7 m wordt 170 mm", abs(sc.unit_settings.scale_length - 0.1) < 1e-6)

    sc.unit_settings.scale_length = 0.001

    def pop(bm):
        staaf(20, 80)(bm)
        staaf(9, 70, Matrix.Translation((40, 0, 20)) @ Matrix.Rotation(math.pi / 2, 4, "Y"))(bm)
    o = ob("pop", pop)
    bpy.ops.click_joints.controleer()
    stap("arm door romp: Check mesh wijst naar Make watertight", not o["cj_gesloten"] and o["cj_in_elkaar"] == 2)
    k = dicht()
    bpy.ops.click_joints.controleer()
    stap("arm door romp: na Make watertight in orde", bool(k["cj_gesloten"]))

    for x in list(bpy.data.objects):
        bpy.data.objects.remove(x)
    for i, naam in enumerate(("Arm:L", "Arm_L", "arm_l")):
        o = ob(naam, staaf())
        o.location.x = 60 * i
        kies(o)
        sc.cursor.location = (60 * i, 0, 0)
        bpy.ops.click_joints.plaats(kijk_richting=(0, 0, 1))
    sc.click_joints.exportmap = map_ = tempfile.mkdtemp()
    for fm in ("STL", "3MF"):
        sc.click_joints.formaat = fm
        bpy.ops.click_joints.exporteer()
        n = {f.casefold() for f in os.listdir(map_) if f.endswith(fm.lower())}
        stap(f"{fm}: elk deel een eigen bestand, ook op Windows ({len(n)} van 6)", len(n) == 6)
    stap("STL: elke rand precies twee vlakken",
         all(stl_randen(os.path.join(map_, f)) == [2] for f in os.listdir(map_) if f.endswith(".stl")))

    # Blender zonder werkende Manifold (pakket van Ubuntu): de proefsnede valt af en Exact neemt het over.
    g = import_module(next(a.module for a in C.preferences.addons if a.module.endswith("click_joints")) + ".gewricht")
    nieuw = bpy.app.version >= (4, 5, 0)
    stap("proefsnede: officiële Blender kiest zijn gewone solver", g.solver_naam() == ("MANIFOLD" if nieuw else "EXACT"))
    stap("proefsnede ruimt zichzelf op", not any(o.name.startswith("cj_proef") for o in bpy.data.objects))
    if nieuw:
        g._manifold_goed[0] = False
        stap("zonder werkende Manifold: Exact", g.solver_naam() == "EXACT")
        g._manifold_goed[0] = None


def dicht_van(o):
    kies(o)
    return dicht()


if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.extensions.package_install_files(filepath=os.path.abspath(sys.argv[-1]), repo="user_default", enable_on_install=True)
    import_module(next(a.module for a in C.preferences.addons if a.module.endswith("click_joints")))
    alles()
    print(f"KLAAR {len(fouten)} FOUT", flush=True)
    os._exit(1 if fouten else 0)
