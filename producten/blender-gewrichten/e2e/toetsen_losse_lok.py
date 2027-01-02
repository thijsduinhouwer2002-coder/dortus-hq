"""Toets 1.2.41: losse lok bij de nek (betaald/los_vast.py) en het geheugen van Figure from rig (betaald/geheugen.py).

Lok: een hoofd met twee lokken die langs de hals omlaag hangen, zoals bij Rogue en Kringle (ronde 2 van de proef). De naad van
de nek snijdt de puntjes los. Tot 1.2.40 ging de nek dan niet door. Eist: de nek wordt gesneden, twee gesloten delen van elk een
stuk, en de punt van elke lok zit aan het hoofd, ook bij een dikke lok. Een groot stuk boven de snede dat niet aan het hoofd
zit (een kaak) blijft een weigering.
Geheugen: dezelfde mislukte proef geeft de tweede keer dezelfde reden zonder snede; een andere plek, een andere maat of een
ander figuur wordt wel gesneden; buiten Figure from rig gebeurt er niets.
Gebruik: blender -b --factory-startup --python e2e/toetsen_losse_lok.py -- <betaalde zip>"""
import importlib
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

FOUT = []


def check(ok, t):
    print("[cj-lok] " + ("OK   " if ok else "FOUT ") + t, flush=True)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def figuur(lok_r):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=24, radius2=16, depth=70, matrix=Matrix.Translation((0, 0, 35)))
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=14, radius2=14, depth=40, matrix=Matrix.Translation((0, 0, 75)))
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=48, matrix=Matrix.Translation((0, 0, 125)))
    if not lok_r:  # geen lokken, maar twee dikke punten die van de schouders omhoog steken
        bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=55, radius2=55, depth=14, matrix=Matrix.Translation((0, 0, 50)))
    for x in (-45, 45) if not lok_r else ():
        bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=10, radius2=10, depth=40, matrix=Matrix.Translation((x, 0, 69)))
    for x in (-38, 38) if lok_r else ():
        bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=lok_r * 0.7, radius2=lok_r, depth=50,
                              matrix=Matrix.Translation((x, 0, 95)))
    me = bpy.data.meshes.new("o")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("o", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("v", "REMESH")
    r.mode, r.voxel_size = "VOXEL", 0.8
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob)
    mesh = bpy.data.objects.new("hoofd", me2)
    bpy.context.scene.collection.objects.link(mesh)
    kies(mesh)
    return mesh


def kies(mesh):
    for o in bpy.data.objects:
        o.select_set(o is mesh)
    bpy.context.view_layer.objects.active = mesh


def snij(z):
    bpy.context.scene.cursor.matrix = Matrix.Translation((0, 0, z))
    bpy.context.scene.click_joints.as_bron = "CURSOR"
    return mod("betaald.figuur").plaats_gewricht(bpy.context, "NECK", "Neck")


bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default", enable_on_install=True)
lv, los_stuk, geheugen = mod("betaald.los_vast"), mod("los_stuk"), mod("betaald.geheugen")
manifold = mod("gewricht").solver_naam() == "MANIFOLD"

een_lid = mod("een_lid")
# Bij Rogue en Kringle zit er haar aan rug en schouders vast, dan snijdt de nek door het hele vlak (een_lid.HEEL_VLAK).
bereid = een_lid.bereid
een_lid.bereid = lambda *a, **k: (False, een_lid.MELD_VAST)

# 1. Zonder de nieuwe stap weigert de nek (anders toetst dit niets), met de stap lukt hij.
figuur(5)
los_stuk.ruim = lv._oud[0]
ok, melding, _ = snij(74)
los_stuk.ruim = lv.ruim
check(not ok and "loose piece" in (melding or ""), f"zonder de stap: {melding}")
mesh = figuur(5)
ok, melding, nieuw = snij(74)
check(ok, f"met de stap lukt de nek ({melding}); {lv.TERUG[0]} stukjes terug")
check(lv.TERUG[0] == 2, "twee puntjes teruggezet")
delen = {o["cj_deel"]: o for o in nieuw if o.get("cj_deel") in ("A", "B")}
for letter, o in delen.items():
    check(mod("gesloten").is_gesloten(o.data)[0], f"deel {letter} is gesloten")
    check(len(los_stuk._stukken(o.data)[0]) == 1, f"deel {letter} is een stuk")
if "B" in delen:
    m = mod("uit_elkaar").echte_matrix(delen["B"])
    v = [m @ x.co for x in delen["B"].data.vertices]
    for s in (-1, 1):
        laag = min((p.z for p in v if s * p.x > 30), default=999)
        check(abs(laag - 70) < 1.5, f"de lok aan kant {s} loopt nog tot zijn punt (z {laag:.1f}, was 70)")

# 2. Dikke lokken hangen onder de snede maar horen bij het hoofd: die gaan heel mee (de knot van de Mage, 9828 mm3). Tot
# 2 jan was dat een weigering. Een groot stuk dat boven de snede los raakt (de kaak van Possum) blijft een weigering.
mesh = figuur(11)
ok, melding, nieuw = snij(74)
hoofd = next((o for o in nieuw if o.get("cj_deel") == "B"), None)
check(ok and hoofd is not None and len(los_stuk._stukken(hoofd.data)[0]) == 1
      and min((mod("uit_elkaar").echte_matrix(hoofd) @ x.co).z for x in hoofd.data.vertices) < 71.5,
      f"dikke lokken gaan heel met het hoofd mee ({melding})")
mesh = figuur(0)
n = len(mesh.data.vertices)
ok, melding, _ = snij(74)
check(not ok and len(mesh.data.vertices) == n and mesh.visible_get(), f"een groot los stuk blijft een weigering ({melding}; {lv.TERUG[0]} terug)")

# 3. Het geheugen.
geteld = [0]
fig_mod = mod("betaald.figuur")
echt = fig_mod._plaats


def tel(*a, **k):
    geteld[0] += 1
    return echt(*a, **k)


fig_mod._plaats = tel
try:
    snij(74), snij(74)
    check(geteld[0] == 2, "buiten Figure from rig wordt elke proef echt gesneden")
    geheugen.begin()
    geteld[0] = 0
    eerst = snij(74)
    maat = bpy.context.scene.click_joints.kogel_mm
    nog = snij(74)
    check(geteld[0] == 1 and nog[:2] == eerst[:2], f"dezelfde proef wordt niet nog eens gesneden ({nog[1]})")
    check(abs(bpy.context.scene.click_joints.kogel_mm - maat) < 1e-4 and bpy.context.scene.click_joints.kogel_auto, "Auto en de maat blijven")
    snij(73.5)
    check(geteld[0] == 2, "een andere plek wel")
    bpy.context.scene.click_joints.kogel_mm = 9.0
    snij(74)
    check(geteld[0] == 3, "een andere maat wel")
    bpy.context.scene.click_joints.kogel_auto = True
    mesh.data.vertices[0].co.x += 0.5
    snij(74)
    check(geteld[0] == 4, "een ander figuur wel")
    geheugen.afgekeurd("fout", "the cut left a loose piece here, place it by hand")
    uit = snij(74)
    check(geteld[0] == 4 and geheugen.NA[0] == ("fout", uit[1]), "een afgekeurde snede komt terug met zijn reden")
finally:
    geheugen.klaar()
    fig_mod._plaats = echt
check(geheugen.AAN[0] is None, "na afloop staat het geheugen uit")
# 4. Hele knop: vlechten van het hoofd liggen op de mouwen. Voor de nek zijn de ellebogen dan niet vrij, erna wel.
def vlechten():
    figuur(5)
    ob = bpy.context.view_layer.objects.active
    bpy.data.objects.remove(ob)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, 80)) @ Matrix.Diagonal((72, 44, 110, 1)))
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=11, radius2=11, depth=340,
                          matrix=Matrix.Translation((0, 0, 120)) @ Matrix.Rotation(1.5707963, 4, "Y"))
    bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=15, radius2=15, depth=50, matrix=Matrix.Translation((0, 0, 148)))
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=50, matrix=Matrix.Translation((0, 0, 210)))
    for s in (-1, 1):
        a, b = Vector((s * 30, 0, 200)), Vector((s * 102, 0, 126))
        d = b - a
        bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=12, radius2=12, depth=d.length,
                              matrix=Matrix.Translation((a + b) / 2) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4())
    me = bpy.data.meshes.new("o")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("o", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("v", "REMESH")
    r.mode, r.voxel_size = "VOXEL", 1.0
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob)
    mesh = bpy.data.objects.new("vlechten", me2)
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    for o in (mesh, arm):
        bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")

    def bot(naam, kop, staart, ouder=None):
        x = data.edit_bones.new(naam)
        x.head, x.tail, x.parent = kop, staart, ouder
        return x
    romp = bot("spine", (0, 0, 40), (0, 0, 132))
    nek = bot("neck", (0, 0, 140), (0, 0, 165), romp)
    bot("head", (0, 0, 165), (0, 0, 250), nek)
    for s, kant in ((1, "l"), (-1, "r")):
        v = bot(f"upperarm.{kant}", (s * 38, 0, 120), (s * 100, 0, 120), romp)
        v = bot(f"lowerarm.{kant}", (s * 100, 0, 120), (s * 150, 0, 120), v)
        bot(f"hand.{kant}", (s * 150, 0, 120), (s * 168, 0, 120), v)
    bpy.ops.object.mode_set(mode="OBJECT")
    mesh.parent = arm
    mesh.modifiers.new("Armature", "ARMATURE").object = arm
    kies(mesh)


if manifold:
    een_lid.bereid = bereid
    vlechten()
    volgorde, noem = [], mod("betaald.rig").noem_lid

    def onthoud(*a, **k):
        volgorde.append(next((x for x in a if isinstance(x, str) and x.split()[-1].lower() in ("neck", "elbow", "shoulder")), "?"))
        return noem(*a, **k)
    mod("betaald.rig").noem_lid = onthoud
    plaats = fig_mod.plaats_gewricht

    def eerst_vast(context, sleutel, *a, **k):  # zoals bij Kringle: de vlecht loopt aan beide kanten van de snede
        if sleutel == "ELBOW" and "NECK" not in volgorde:
            return False, "This limb is joined to another part of the mesh on both sides of the cut", []
        return plaats(context, sleutel, *a, **k)
    fig_mod.plaats_gewricht = eerst_vast
    try:
        uit = str(bpy.ops.click_joints.figuur_uit_rig())
    except RuntimeError as e:
        uit = str(e)
    delen = {o.get("cj_lid", o.name): o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get()}
    print("[cj-lok]", uit[:200], sorted(delen), flush=True)
    nek, elleboog = (next((i for i, r in enumerate(volgorde) if r == w), None) for w in ("NECK", "ELBOW"))
    check(nek is not None and elleboog is not None and elleboog > nek, f"de elleboog lukte pas na de nek: {volgorde}")
    for lid in ("head", "left forearm", "right forearm", "left upper arm", "right upper arm"):
        check(lid in delen, f"vlechten op de mouwen: {lid} is een eigen deel")
    check(all(mod("gesloten").is_gesloten(o.data)[0] for o in delen.values()), "alle delen gesloten")
print(f"[cj-lok] KLAAR {len(FOUT)} FOUT (Manifold: {manifold})", flush=True)
sys.exit(1 if FOUT else 0)
