"""Print Doctor toetsen met pip-bpy: python3 test/toets_print_doctor.py (vanuit producten/print-doctor).
Maakt kapotte modellen, draait Check, Fix in one click en Lay flat, en meldt GOED of FOUT per toets."""
import math
import os
import sys

import bpy  # noqa: F811  (bpy first, then bmesh)
import bmesh

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import print_doctor  # noqa: E402
from print_doctor import dokter  # noqa: E402

print_doctor.register()
fouten = 0


def toets(naam, ok, extra=""):
    global fouten
    print(("GOED " if ok else "FOUT ") + naam + (" " + extra if extra else ""))
    if not ok:
        fouten += 1


def leeg():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def nieuw(naam, maak):
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    maak(bm)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    for o in [x for x in bpy.context.view_layer.objects if x is not None]:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    return ob


def check_fix(ob, naam, verwacht_kapot=True):
    bpy.ops.print_doctor.check()
    voor = dict(ob["pd_uitslag"])
    toets(naam + ": Check ziet het probleem", bool(not voor["gesloten"] or voor["klein"] or voor["omgedraaid"]) == verwacht_kapot,
          "open={open} fout={fout} om={omgedraaid} klein={klein} los={los}".format(**voor))
    bpy.ops.print_doctor.fix()
    na = dict(ob["pd_uitslag"])
    toets(naam + ": na Fix waterdicht", na["gesloten"] and na["fout"] == 0 and na["volume_cm3"] > 0,
          "fout={fout} vol={volume_cm3:.2f} stappen={}".format(dict(ob["pd_stappen"]), **na))
    toets(naam + ": na Fix geen eilandjes of omgedraaide vlakken", not na["klein"] and not na["omgedraaid"])
    return voor, na


bpy.context.scene.unit_settings.scale_length = 0.001  # model in mm

# 1. Bol met drie gaten plus een klein los eilandje (kruimel)
leeg()


def bol_gaten(bm):
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=20.0)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[40], bm.faces[200], bm.faces[333]], context="FACES_ONLY")
    r = bmesh.ops.create_cube(bm, size=0.5)
    bmesh.ops.translate(bm, verts=r["verts"], vec=(40.0, 0.0, 0.0))


ob = nieuw("bol_gaten", bol_gaten)
voor, na = check_fix(ob, "bol met gaten en kruimel")
toets("bol: 3 gaten dicht en 1 eilandje weg", ob["pd_stappen"]["gaten"] == 3 and ob["pd_stappen"]["eilandjes"] == 1)
toets("bol: volume klopt (bol r=20 mm is ongeveer 33 cm3)", 31.0 < na["volume_cm3"] < 33.6, "{:.2f}".format(na["volume_cm3"]))

# 2. Kubus met alle randen los (dubbele punten zoals na een OBJ- of STL-import)
leeg()


def kubus_los(bm):
    bmesh.ops.create_cube(bm, size=20.0)
    bmesh.ops.split_edges(bm, edges=bm.edges[:])


ob = nieuw("kubus_los", kubus_los)
voor, na = check_fix(ob, "kubus met dubbele punten")
toets("kubus: punten samengevoegd", ob["pd_stappen"]["samengevoegd"] > 0 and len(ob.data.vertices) == 8,
      "{} punten".format(len(ob.data.vertices)))
toets("kubus: volume 8 cm3", abs(na["volume_cm3"] - 8.0) < 1e-3, "{:.3f}".format(na["volume_cm3"]))

# 3. Kubus met de helft van de vlakken binnenstebuiten
leeg()


def kubus_om(bm):
    bmesh.ops.create_cube(bm, size=20.0)
    bm.faces.ensure_lookup_table()
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:2])


ob = nieuw("kubus_om", kubus_om)
voor, na = check_fix(ob, "kubus binnenstebuiten")
toets("kubus om: Check telt 2 omgedraaide vlakken", voor["omgedraaid"] == 2, str(voor["omgedraaid"]))

# 4. Helemaal binnenstebuiten (alle normalen naar binnen: negatief volume)
leeg()


def kubus_alles_om(bm):
    bmesh.ops.create_cube(bm, size=20.0)
    bmesh.ops.reverse_faces(bm, faces=bm.faces[:])


ob = nieuw("kubus_alles_om", kubus_alles_om)
voor, na = check_fix(ob, "kubus helemaal binnenstebuiten")
toets("alles om: Check telt 6 omgedraaide vlakken", voor["omgedraaid"] == 6, str(voor["omgedraaid"]))
toets("alles om: volume eerst negatief, daarna 8 cm3", voor["volume_cm3"] < 0 and abs(na["volume_cm3"] - 8.0) < 1e-3)

# 5. Donut met losse punten en randen en een gat
leeg()


def donut(bm):
    bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=15.0, radius2=15.0, depth=10.0)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[5]], context="FACES_ONLY")
    a = bm.verts.new((50.0, 0.0, 0.0))
    b = bm.verts.new((55.0, 0.0, 0.0))
    bm.edges.new((a, b))
    bm.verts.new((-50.0, 0.0, 0.0))


ob = nieuw("cilinder", donut)
voor, na = check_fix(ob, "cilinder met gat en losse rommel")
toets("cilinder: rommel weg", ob["pd_stappen"]["rommel"] >= 3, str(dict(ob["pd_stappen"])))

# 6. Heel model: Check zegt klaar, Fix verandert niets
leeg()
ob = nieuw("goed", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=10.0))
bpy.ops.print_doctor.check()
toets("goed model: Check zegt klaar", ob["pd_uitslag"]["gesloten"] and not ob["pd_uitslag"]["omgedraaid"])
n_voor = len(ob.data.vertices)
bpy.ops.print_doctor.fix()
toets("goed model: Fix laat het zoals het was", len(ob.data.vertices) == n_voor and
      not any(ob["pd_stappen"].values()), str(dict(ob["pd_stappen"])))

# 7. Lay flat: scheve kubus komt met een vlak plat op z=0
leeg()
ob = nieuw("scheef", lambda bm: bmesh.ops.create_cube(bm, size=20.0))
ob.rotation_euler = (math.radians(30), math.radians(20), math.radians(10))
ob.location = (5.0, 5.0, 40.0)
bpy.context.view_layer.update()
bpy.ops.print_doctor.lay_flat()
bpy.context.view_layer.update()
zs = [(ob.matrix_world @ v.co).z for v in ob.data.vertices]
toets("lay flat: laagste punt op z=0", abs(min(zs)) < 1e-4, "{:.5f}".format(min(zs)))
toets("lay flat: 4 punten plat op het bed", sum(1 for z in zs if abs(z) < 1e-3) == 4, str(sorted(round(z, 3) for z in zs)))

# 8. Lay flat op een bol (geen plat vlak dat onderkant kan zijn): blijft staan, wel op het bed
leeg()
ob = nieuw("bol", lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=10.0))
ob.location = (0.0, 0.0, 30.0)
bpy.context.view_layer.update()
bpy.ops.print_doctor.lay_flat()
bpy.context.view_layer.update()
zs = [(ob.matrix_world @ v.co).z for v in ob.data.vertices]
toets("lay flat bol: op het bed", abs(min(zs)) < 1e-4)

# 9 tot 13. Thin walls: plaat 0,5 mm rood, plaat 1,2 mm oranje, blok 10 mm niets, holle bol, schaal telt mee


def blok(sx, sy, sz):
    def maak(bm):
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    return maak


def rood_vlakken(ob):
    laag = ob.data.color_attributes["Print Doctor walls"]
    return sum(1 for p in ob.data.polygons if laag.data[p.loop_start].color[0] > 0.85 and laag.data[p.loop_start].color[1] < 0.3)


bpy.context.scene.pd_min_wall = 0.8
leeg()
ob = nieuw("plaat05", blok(20.0, 20.0, 0.5))
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
toets("thin walls plaat 0,5 mm: boven en onder rood", d["dun"] == 2 and abs(d["dunst"] - 0.5) < 0.01 and rood_vlakken(ob) == 2, str(d))
toets("thin walls: kleurlaag actief", ob.data.color_attributes.active_color.name == "Print Doctor walls")
bpy.ops.print_doctor.clear_walls()
toets("clear colours: laag en uitslag weg", "Print Doctor walls" not in ob.data.color_attributes and "pd_dikte" not in ob)

leeg()
ob = nieuw("plaat12", blok(20.0, 20.0, 1.2))
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
toets("thin walls plaat 1,2 mm: niets rood, 2 oranje", d["dun"] == 0 and d["zwak"] == 2 and rood_vlakken(ob) == 0, str(d))

leeg()
ob = nieuw("blok10", blok(10.0, 10.0, 10.0))
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
toets("thin walls blok 10 mm: niets dun", d["dun"] == 0 and d["zwak"] == 0 and d["dunst"] < 0, str(d))


def holle_bol(wand):
    def maak(bm):
        bmesh.ops.create_icosphere(bm, subdivisions=3, radius=10.0)
        binnen = bmesh.new()
        bmesh.ops.create_icosphere(binnen, subdivisions=3, radius=10.0 - wand)
        bmesh.ops.reverse_faces(binnen, faces=binnen.faces)
        me = bpy.data.meshes.new("tmp")
        binnen.to_mesh(me)
        binnen.free()
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    return maak


leeg()
ob = nieuw("hol06", holle_bol(0.6))
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
n = len(ob.data.polygons)
toets("thin walls holle bol wand 0,6 mm: bijna alles rood", d["dun"] > 0.9 * n and 0.4 < d["dunst"] < 0.8, "{} van {}, dunst {:.2f}".format(d["dun"], n, d["dunst"]))
leeg()
ob = nieuw("hol3", holle_bol(3.0))
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
toets("thin walls holle bol wand 3 mm: niets dun", d["dun"] == 0 and d["zwak"] == 0, str(d))

leeg()
ob = nieuw("geschaald", blok(20.0, 20.0, 2.0))
ob.scale = (1.0, 1.0, 0.25)  # 2 x 0,25 = 0,5 mm echt
bpy.context.view_layer.update()
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
toets("thin walls: schaal van het object telt mee (0,5 mm)", d["dun"] == 2 and abs(d["dunst"] - 0.5) < 0.01, str(d))

leeg()
ob = nieuw("schijf", lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=10.0, radius2=10.0, depth=0.5))
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
toets("thin walls schijf met n-hoek-doppen: doppen rood", d["dun"] >= 2 and abs(d["dunst"] - 0.5) < 0.01, str(d))

# Suzanne als schaal van 0,6 mm: scheve quads en schuine binnenwand (een straal alleen leest die te dik)
leeg()
bpy.ops.mesh.primitive_monkey_add(size=40)
ob = bpy.context.active_object
n0 = len(ob.data.polygons)
m = ob.modifiers.new("s", "SOLIDIFY")
m.thickness, m.offset, m.use_even_offset = 0.6, -1.0, True
bpy.ops.object.modifier_apply(modifier="s")
bpy.ops.print_doctor.thin_walls()
laag = ob.data.color_attributes["Print Doctor walls"]
buiten_rood = sum(1 for p in ob.data.polygons[:n0] if laag.data[p.loop_start].color[1] < 0.3)
toets("thin walls Suzanne-schaal 0,6 mm: 90% van de buitenkant rood", buiten_rood >= 0.9 * n0, "{} van {}".format(buiten_rood, n0))

# Paneel tekenen met een nep-layout: elke knop, elk veld en elk icoon moet bestaan (in 4.2 en 5.3)
ICONEN = {i.identifier for i in bpy.types.UILayout.bl_rna.functions["operator"].parameters["icon"].enum_items}
regels = []


class Nep:
    def __init__(self):
        self.fout = []

    def _icoon(self, kw):
        if kw.get("icon", "NONE") not in ICONEN:
            regels.append("icoon " + kw["icon"])

    def operator(self, idname, **kw):
        self._icoon(kw)
        mod, naam = idname.split(".")
        if not hasattr(getattr(bpy.ops, mod), naam):
            regels.append("knop " + idname)
        regels.append(idname)
        return self

    def prop(self, data, naam, **kw):
        self._icoon(kw)
        if not hasattr(data, naam):
            regels.append("veld " + naam)
        regels.append("veld:" + naam)

    def label(self, text="", **kw):
        self._icoon(kw)
        regels.append(text)

    def row(self, **kw):
        return self

    def box(self):
        return self


class NepPaneel:
    layout = Nep()


print_doctor.PRINTDOCTOR_PT_paneel.draw(NepPaneel(), bpy.context)
toets("paneel: Thin walls, Min.-veld en uitslag met Clear colours", "print_doctor.thin_walls" in regels and "veld:pd_min_wall" in regels
      and "print_doctor.clear_walls" in regels and "print_doctor.select_thin" in regels and any("faces under 0.80 mm" in r for r in regels), str(regels[:12]))
toets("paneel: alle knoppen, velden en iconen bestaan", not [r for r in regels if r.split(" ")[0] in ("icoon", "knop", "veld")],
      str([r for r in regels if r.split(" ")[0] in ("icoon", "knop", "veld")]))

# Select thin: rode vlakken geselecteerd in Edit Mode, niets dun blijft in Object Mode
def gekozen(ob):
    bm = bmesh.from_edit_mesh(ob.data)
    return sorted(round(f.normal.z) for f in bm.faces if f.select)


leeg()
ob = nieuw("plaat05s", blok(20.0, 20.0, 0.5))
bpy.ops.print_doctor.select_thin()
toets("select thin plaat 0,5 mm: Edit Mode, boven en onder gekozen, randen niet",
      bpy.context.mode == "EDIT_MESH" and gekozen(ob) == [-1, 1]
      and tuple(bpy.context.tool_settings.mesh_select_mode) == (False, False, True), str(gekozen(ob)))
bpy.ops.print_doctor.select_thin()  # again from Edit Mode: measures again, same result
toets("select thin vanuit Edit Mode: zelfde 2 vlakken", bpy.context.mode == "EDIT_MESH" and gekozen(ob) == [-1, 1], str(gekozen(ob)))
bpy.ops.object.mode_set(mode="OBJECT")
ob.scale = (1.0, 1.0, 4.0)  # now 2 mm thick: nothing thin, selection from before must not trick the test
bpy.ops.print_doctor.select_thin()
toets("select thin na schaal 4x (2 mm): niets, blijft Object Mode, oude keuze weg", bpy.context.mode == "OBJECT"
      and not any(p.select for p in ob.data.polygons))
leeg()
ob = nieuw("blok10s", blok(10.0, 10.0, 10.0))
bpy.ops.print_doctor.select_thin()
toets("select thin blok 10 mm: niets gekozen, Object Mode", bpy.context.mode == "OBJECT"
      and not any(p.select for p in ob.data.polygons))

bpy.context.scene.unit_settings.scale_length = 1.0  # model in meter: 0,0005 m = 0,5 mm
leeg()
ob = nieuw("meter", blok(0.02, 0.02, 0.0005))
bpy.ops.print_doctor.thin_walls()
d = dict(ob["pd_dikte"])
toets("thin walls in een meterscene: 0,5 mm rood", d["dun"] == 2 and abs(d["dunst"] - 0.5) < 0.01, str(d))
bpy.context.scene.unit_settings.scale_length = 0.001

# Make solid (0.4.0): voxel copy for what Fix cannot close
import time  # noqa: E402
from mathutils import Matrix  # noqa: E402


def twee_kubussen(bm):
    """Two 10 mm cubes that touch along one edge: that edge has 4 faces, Fix cannot repair it."""
    a = bmesh.ops.create_cube(bm, size=10.0)["verts"]
    b = bmesh.ops.create_cube(bm, size=10.0)["verts"]
    bmesh.ops.translate(bm, vec=(10.0, 10.0, 0.0), verts=b)


def vlak(bm):
    bmesh.ops.create_grid(bm, x_segments=10, y_segments=10, size=10.0)  # 20 x 20 mm, one layer


def bol(bm):
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=10.0)


def solid(ob, naam):
    t = time.time()
    r = bpy.ops.print_doctor.make_solid()
    nieuw_ob = bpy.context.view_layer.objects.active
    ok = r == {"FINISHED"} and nieuw_ob is not ob and nieuw_ob.name == ob.name + " solid"
    toets(naam + ": nieuwe kopie actief, origineel verborgen", ok and ob.hide_get() and not nieuw_ob.hide_get(),
          "{} {:.1f} s".format(r, time.time() - t))
    return nieuw_ob


leeg()
ob = nieuw("tweekubus", twee_kubussen)
bpy.ops.print_doctor.fix()
toets("twee kubussen op een rand: Fix krijgt het niet dicht", not ob["pd_uitslag"]["gesloten"], str(dict(ob["pd_uitslag"])))
n = solid(ob, "make solid twee kubussen")
u, s = dict(n["pd_uitslag"]), dict(n["pd_solid"])
toets("make solid twee kubussen: waterdicht, volume 2 cm3 (5 %), geen wand", u["gesloten"] and abs(u["volume_cm3"] - 2.0) < 0.1
      and s["wand_mm"] == 0.0, "vol={:.3f} {}".format(u["volume_cm3"], s))
bpy.ops.print_doctor.check()
toets("make solid twee kubussen: Check zegt klaar om te printen", n["pd_uitslag"]["gesloten"] and not n["pd_uitslag"]["klein"]
      and not n["pd_uitslag"]["omgedraaid"])

leeg()
ob = nieuw("vlak", vlak)
n = solid(ob, "make solid open vlak")
u, s = dict(n["pd_uitslag"]), dict(n["pd_solid"])
toets("make solid open vlak 20x20: waterdicht met wand 1,2 mm, volume 0,3 tot 0,8 cm3", u["gesloten"] and s["wand_mm"] > 1.0
      and 0.3 < u["volume_cm3"] < 0.8, "vol={:.3f} {}".format(u["volume_cm3"], s))

leeg()
ob = nieuw("bol", bol)
ob.location = (50.0, -20.0, 7.0)
ob.rotation_euler = (0.3, 0.0, 1.0)
ob.scale = (2.0, 2.0, 2.0)
n = solid(ob, "make solid bol (al dicht, verplaatst en geschaald)")
u, s = dict(n["pd_uitslag"]), dict(n["pd_solid"])
echt = 4.0 / 3.0 * math.pi * 20.0 ** 3 / 1000.0 * 0.99  # 48x24 bol is iets kleiner dan een echte
toets("make solid bol r=20: waterdicht, volume binnen 3 %, geen wand", u["gesloten"] and abs(u["volume_cm3"] - echt) / echt < 0.03
      and s["wand_mm"] == 0.0, "vol={:.2f} echt={:.2f}".format(u["volume_cm3"], echt))
midden = sum((n.matrix_world @ v.co for v in n.data.vertices), Matrix.Translation((0, 0, 0)).to_translation()) / len(n.data.vertices)
toets("make solid bol: kopie staat op dezelfde plek", (midden - ob.location).length < 0.5, str(tuple(round(x, 2) for x in midden)))
toets("make solid bol: zelfde transform als het origineel", all(abs(a - b) < 1e-5 for ra, rb in zip(n.matrix_world, ob.matrix_world)
                                                           for a, b in zip(ra, rb)))

leeg()
ob = nieuw("groot", blok(1000.0, 200.0, 200.0))
bpy.context.scene.pd_detail = 0.5
n = solid(ob, "make solid blok 1 m")
s = dict(n["pd_solid"])
toets("make solid blok 1 m: detail opgehoogd naar 1,67 mm (600 stappen)", s["opgehoogd"] and abs(s["detail_mm"] - 1.67) < 0.01, str(s))
toets("make solid blok 1 m: waterdicht", n["pd_uitslag"]["gesloten"])

regels.clear()
print_doctor.PRINTDOCTOR_PT_paneel.draw(NepPaneel(), bpy.context)
toets("paneel: Make solid, Detail-veld en regel over de kopie", "print_doctor.make_solid" in regels and "veld:pd_detail" in regels
      and any(r.startswith("Solid copy, detail") for r in regels)
      and not [r for r in regels if r.split(" ")[0] in ("icoon", "knop", "veld")], str(regels))

print_doctor.unregister()
print("KLAAR: {} FOUT".format(fouten))
sys.exit(1 if fouten else 0)
