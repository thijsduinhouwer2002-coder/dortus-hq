"""Pin Cut: cut a model for 3D printing, with round pins and matching holes, a fit test and STL export.

Free add-on on Blender Extensions (GPL-3.0-or-later), id click_cuts_lite. The pin planner, the shapes and the
Boolean steps are shared with Click Cuts (doorsnede, verbinders, verbind_3d, vormen, snijden). This file holds the
settings, the cut plane, the operators and the panel (sidebar N, tab "Cut")."""
import json
import os
import tempfile
import time

import bpy
import numpy as np
from bpy.props import EnumProperty, FloatProperty, PointerProperty, StringProperty
from mathutils import Matrix, Vector

from . import snijden, verbind_3d, vormen

PLAAT = "Pin Cut plane"
KANT = "Pin Cut side"
VOORBEELD = "Pin Cut part 2"
KLEUR_PLAAT = (1.0, 0.36, 0.02, 0.6)  # orange, see-through: part 2 shows behind it
KLEUR_DEEL = (1.0, 0.45, 0.06, 1.0)  # part 2 lights up in orange
KLEUR_KANT = (1.0, 0.5, 0.1, 0.25)  # very large models: only a see-through box on the side of part 2
MAX_VOORBEELD = 400000  # faces; above this the live preview of part 2 would make moving the plane slow
STUKKEN = "Pin Cut parts"
ASNAAM = "XYZ"
BUITEN_MM = 10.0  # the two boxes reach this far past the model
SCHUIF_MM = 0.0137  # the cut lies this far past the plane you set (Click Cuts: a cut through points left open edges in 4.2)
VOXEL_MM = 0.5  # smallest voxel of Make watertight copy
VOXELS_OVER = 400  # voxels along the longest side at most (300 mm model: 0.75 mm)
MAX_VOXELS = 3000
# Start clearance per side per material, the same values as Click Cuts (passing.py)
MATERIALEN = (
    ("PLA", "PLA", "Start clearance 0.20 mm"),
    ("PETG", "PETG", "Start clearance 0.25 mm"),
    ("ABS", "ABS / ASA", "Start clearance 0.25 mm"),
    ("TPU", "TPU", "Start clearance 0.30 mm"),
    ("RESIN", "Resin", "Start clearance 0.10 mm"),
)
STARTSPELING = {"PLA": 0.20, "PETG": 0.25, "ABS": 0.25, "TPU": 0.30, "RESIN": 0.10}


def u_per_mm(scene):
    """Blender units per millimeter, from the unit scale of the scene."""
    return 1.0 / (scene.unit_settings.scale_length * 1000.0)


def mesh_mm(ob, scene):
    """(points N x 3, triangles M x 3) of the evaluated mesh in world coordinates, in mm."""
    u = u_per_mm(scene)
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ev.to_mesh()
    try:
        me.calc_loop_triangles()
        co = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get("co", co)
        tri = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
        me.loop_triangles.foreach_get("vertices", tri)
    finally:
        ev.to_mesh_clear()
    m = np.array(ob.matrix_world)
    return (co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]) / u, tri.reshape(-1, 3)


def kader_mm(ob, scene):
    """(lo, hi) of the object's bounding box in world coordinates, in mm."""
    from mathutils import Vector
    u = u_per_mm(scene)
    hoeken = np.array([tuple(ob.matrix_world @ Vector(c)) for c in ob.bound_box]) / u
    return hoeken.min(axis=0), hoeken.max(axis=0)


def plaat(scene):
    ob = bpy.data.objects.get(PLAAT)
    return ob if ob is not None and "ccl_as" in ob else None


def is_hulp(ob):
    return ob is not None and ("ccl_as" in ob or "ccl_kant" in ob or "ccl_voorbeeld" in ob or ob.get("ccl_pennen"))


def weg_plaat(scene):
    """Removes the cut plane and the lit side that hangs on it."""
    for sleutel in ("ccl_voorbeeld", "ccl_kant", "ccl_as"):
        for ob in [o for o in bpy.data.objects if sleutel in o]:
            snijden.weg(ob)  # the preview shares the mesh of the model: weg() keeps a mesh that is still used


def kleur(naam, rgba):
    """A material whose viewport colour is rgba: shows in the standard Solid view (colour: Material) and in
    Material Preview. The object colour is set too, for the Solid view with colour: Object."""
    mat = bpy.data.materials.get(naam)
    if mat is None:
        mat = bpy.data.materials.new(naam)
    mat.diffuse_color = rgba
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    elif hasattr(mat, "blend_method"):
        mat.blend_method = "BLEND"
    return mat


def kleur_modifier(ob, mat):
    """Geometry Nodes modifier that gives the evaluated mesh one material, without touching the (shared) mesh."""
    ng = bpy.data.node_groups.get("Pin Cut colour")
    if ng is None:
        ng = bpy.data.node_groups.new("Pin Cut colour", "GeometryNodeTree")
        ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
        ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
        gi = ng.nodes.new("NodeGroupInput")
        go = ng.nodes.new("NodeGroupOutput")
        sm = ng.nodes.new("GeometryNodeSetMaterial")
        ng.links.new(gi.outputs[0], sm.inputs["Geometry"])
        ng.links.new(sm.outputs[0], go.inputs[0])
    sm = next(n for n in ng.nodes if n.bl_idname == "GeometryNodeSetMaterial")
    sm.inputs["Material"].default_value = mat
    m = ob.modifiers.new("ccl_colour", "NODES")
    m.node_group = ng
    return m


def snelle_solver():
    solvers = {s.identifier for s in bpy.types.BooleanModifier.bl_rna.properties["solver"].enum_items}
    return "FLOAT" if "FLOAT" in solvers else "FAST"


def model(context):
    """The model to cut: the one the cut plane was made for, else the active mesh."""
    inst = context.scene.click_cuts_lite
    ob = bpy.data.objects.get(inst.bron) if inst.bron and plaat(context.scene) else None
    if ob is None or ob.type != "MESH":
        ob = context.active_object if context.active_object and context.active_object.type == "MESH" else None
    if is_hulp(ob):
        return None
    return ob


def scaal_ok(ob):
    s = ob.matrix_world.to_scale()
    return ob.matrix_world.determinant() > 0 and all(abs(c - 1.0) < 1e-4 for c in s)


def plek_get(self):
    p = plaat(bpy.context.scene)
    if p is None:
        return 0.0
    return p.location[int(p["ccl_as"])] / u_per_mm(bpy.context.scene)


def plek_set(self, waarde):
    p = plaat(bpy.context.scene)
    if p is not None:
        p.location[int(p["ccl_as"])] = waarde * u_per_mm(bpy.context.scene)


def as_update(self, context):
    p = plaat(context.scene)
    ob = bpy.data.objects.get(self.bron)
    if p is not None and ob is not None and int(p["ccl_as"]) != int(self.as_):
        maak_plaat(context.scene, ob, int(self.as_))


def materiaal_update(self, context):
    self.speling_mm = STARTSPELING.get(self.materiaal, 0.20)


class CCL_Instellingen(bpy.types.PropertyGroup):
    bron: StringProperty(name="Model")
    as_: EnumProperty(name="Axis", items=[("0", "X", "Cut across the X axis"), ("1", "Y", "Cut across the Y axis"),
                                          ("2", "Z", "Cut across the Z axis (a horizontal cut)")],
                      default="2", update=as_update)
    plek_mm: FloatProperty(name="Position (mm)", description="Where the cut lies along the axis, in mm. "
                           "You can also move the orange plane with G", get=plek_get, set=plek_set,
                           precision=1, step=10, subtype="NONE")
    pen_mm: FloatProperty(name="Pin diameter (mm)", description="Diameter of the round pins. Smaller pins (down to "
                          "3 mm) are used where the wall is too thin", default=5.0, min=2.0, max=20.0, precision=1)
    pen_lengte_mm: FloatProperty(name="Pin length (mm)", description="Total length of a pin; each hole is half of "
                                 "this plus 0.3 mm deep", default=12.0, min=4.0, max=60.0, precision=1)
    materiaal: EnumProperty(name="Material", items=MATERIALEN, default="PLA", update=materiaal_update,
                            description="Sets a start clearance for this material")
    speling_mm: FloatProperty(name="Clearance (mm)", description="Gap between pin and hole, per side. 0.20 mm is "
                              "a common start for PLA on an FDM printer", default=0.20, min=0.0, max=1.0, precision=2, step=1)
    wand_mm: FloatProperty(name="Min. wall (mm)", description="Never less material than this around a hole",
                           default=1.2, min=0.4, max=10.0, precision=1)
    uitslag: StringProperty()
    exportmap: StringProperty(name="Folder", subtype="DIR_PATH", default="",
                              description="Where Export STL files writes. Empty: a folder pin_cut next to the .blend")
    export_uitslag: StringProperty()


def blok(naam, hoeken, as_, d0, d1):
    """Mesh of a box: the 4 corners of a rectangle across axis as_, from d0 to d1 along it, normals outward
    (a single face seen from its back is drawn almost black in the Solid view)."""
    import bmesh
    punten = []
    for d in (d0, d1):
        for h in hoeken:
            q = list(h)
            q[as_] = d
            punten.append(q)
    me = bpy.data.meshes.new(naam)
    me.from_pydata(punten, [], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    return me


def maak_plaat(scene, ob, as_):
    """The orange cut plane through the middle of the model, a bit larger than the model, movable only along its axis.
    A light orange box hangs on it on the side that becomes part 2, so you see which part comes off (it moves with
    the plane)."""
    weg_plaat(scene)
    u = u_per_mm(scene)
    lo, hi = kader_mm(ob, scene)
    a, b = (as_ + 1) % 3, (as_ + 2) % 3
    rand = 0.08 * float(max(hi - lo)) + 5.0
    hoeken = []
    for da, db in ((0, 0), (1, 0), (1, 1), (0, 1)):
        p = [0.0, 0.0, 0.0]
        p[a] = (lo[a] - rand if da == 0 else hi[a] + rand) * u
        p[b] = (lo[b] - rand if db == 0 else hi[b] + rand) * u
        hoeken.append(p)
    me = blok(PLAAT, hoeken, as_, -0.2 * u, 0.2 * u)  # 0.4 mm thick: lit orange from both sides
    p = bpy.data.objects.new(PLAAT, me)
    scene.collection.objects.link(p)
    p.location[as_] = (lo[as_] + hi[as_]) / 2.0 * u
    p["ccl_as"] = as_
    p.lock_location = [i != as_ for i in range(3)]
    p.lock_rotation = (True, True, True)
    p.lock_scale = (True, True, True)
    p.display_type = "SOLID"
    p.show_wire = True
    p.hide_render = True
    p.color = KLEUR_PLAAT
    me.materials.append(kleur("Pin Cut orange", KLEUR_PLAAT))
    # the lit side: from the plane to past the far end of the model, also when you move the plane down
    lengte = float(hi[as_] - lo[as_]) + rand
    km = blok(KANT, hoeken, as_, 0.0, lengte * u)
    km.materials.append(kleur("Pin Cut side", KLEUR_KANT))
    k = bpy.data.objects.new(KANT, km)
    scene.collection.objects.link(k)
    k["ccl_kant"] = as_
    k.parent = p
    k.hide_select = True
    k.hide_render = True
    k.color = KLEUR_KANT
    if len(ob.data.polygons) <= MAX_VOORBEELD:
        # live preview: the model (same mesh, no copy) cut by the box with a fast Boolean, in orange, drawn in
        # front. It follows the plane while you move it with G.
        v = bpy.data.objects.new(VOORBEELD, ob.data)
        scene.collection.objects.link(v)
        v.matrix_world = ob.matrix_world.copy()
        v.constraints.new("COPY_TRANSFORMS").target = ob  # follows the model when you move it
        v["ccl_voorbeeld"] = 1
        m = v.modifiers.new("ccl_part2", "BOOLEAN")
        m.operation = "INTERSECT"
        m.object = k
        m.solver = snelle_solver()
        kleur_modifier(v, kleur("Pin Cut part 2", KLEUR_DEEL))
        v.show_in_front = True  # drawn over the model: the same surface would hide it otherwise
        v.hide_select = True
        v.hide_render = True
        v.color = KLEUR_DEEL
        k.display_type = "BOUNDS"
        k.hide_set(True)
    return p


def plaat_opnieuw(scene, ob):
    """Makes the plane again for ob (after Make watertight copy or Apply scale), on the same axis and position."""
    p = plaat(scene)
    if p is None:
        return
    as_ = int(p["ccl_as"])
    plek = p.location[as_]
    maak_plaat(scene, ob, as_).location[as_] = plek


class CCL_OT_snede(bpy.types.Operator):
    bl_idname = "click_cuts_lite.add_cut"
    bl_label = "Add cut"
    bl_description = "Put a cut plane through the middle of the model, across its longest side"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == "MESH" and not is_hulp(ob)

    def execute(self, context):
        ob = context.active_object
        inst = context.scene.click_cuts_lite
        lo, hi = kader_mm(ob, context.scene)
        as_ = int(np.argmax(hi - lo))
        inst.bron = ob.name
        inst["as_"] = as_  # without the update: the plane is made right below
        maak_plaat(context.scene, ob, as_)
        inst.uitslag = ""
        context.view_layer.objects.active = ob
        return {"FINISHED"}


def goede_maat(me, lo, hi, u, voxel):
    """True when the copy has the size of the model on every axis (within 3 voxels and 2%)."""
    if not me.vertices:
        return False
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    p = co.reshape(-1, 3) / u
    maat, bron = p.max(axis=0) - p.min(axis=0), hi - lo
    return bool(np.all(np.abs(maat - bron) <= 3 * voxel + 0.02 * bron))


class CCL_OT_dicht(bpy.types.Operator):
    bl_idname = "click_cuts_lite.make_watertight"
    bl_label = "Make watertight copy"
    bl_description = "Make a closed copy of the model (voxel remesh). The original is kept, hidden"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        bron = model(context)
        if bron is None:
            return {"CANCELLED"}
        u = u_per_mm(context.scene)
        lo, hi = kader_mm(bron, context.scene)
        voxel = max(VOXEL_MM, float(max(hi - lo)) / VOXELS_OVER)  # fine detail on small models, never millions of faces
        if float(max(hi - lo)) / voxel > MAX_VOXELS:
            self.report({"ERROR"}, f"{bron.name} is too large for a watertight copy. Check the unit of the scene")
            return {"CANCELLED"}
        dg = context.evaluated_depsgraph_get()
        basis = bpy.data.meshes.new_from_object(bron.evaluated_get(dg))
        basis.transform(bron.matrix_world)
        doel = abs(snijden.volume(basis))
        me, fout, pogingen = None, 0, []
        # A fine voxel on a model with open holes (eyes, a cut-off neck) can leak and leave a thin broken shell.
        # Then try a coarser voxel, as MoldForge tries the next setting: the copy must keep the size of the model
        # and at least half of its volume.
        for stap in range(3):
            v = voxel * (2 ** stap)
            if stap and float(max(hi - lo)) / v < 40:
                break
            tijdelijk = bpy.data.objects.new(bron.name + "_tmp", basis)
            context.scene.collection.objects.link(tijdelijk)
            mod = tijdelijk.modifiers.new("ccl_remesh", "REMESH")
            mod.mode = "VOXEL"
            mod.voxel_size = v * u
            dg = context.evaluated_depsgraph_get()
            nieuw = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
            bpy.data.objects.remove(tijdelijk)
            ok, fout = snijden.is_gesloten(nieuw)
            maat = goede_maat(nieuw, lo, hi, u, v)
            pogingen.append((round(v, 2), ok, maat, round(snijden.volume(nieuw) / u ** 3)))
            if ok and maat and snijden.volume(nieuw) >= 0.5 * doel:
                me = nieuw
                break
            bpy.data.meshes.remove(nieuw)
        bpy.data.meshes.remove(basis)
        context.scene["ccl_dicht_pogingen"] = str(pogingen)
        if me is None:
            self.report({"ERROR"}, f"Could not make {bron.name} watertight. Close its holes first "
                                   "(Edit Mode, select the hole edges, F)")
            return {"CANCELLED"}
        me.name = bron.name + "_watertight"
        kopie = bpy.data.objects.new(me.name, me)
        for c in bron.users_collection:
            c.objects.link(kopie)
        bron.hide_set(True)
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        kopie.select_set(True)
        context.view_layer.objects.active = kopie
        inst = context.scene.click_cuts_lite
        if inst.bron == bron.name:
            inst.bron = kopie.name
            plaat_opnieuw(context.scene, kopie)
        self.report({"INFO"}, f"Watertight copy {kopie.name} made ({len(me.polygons)} faces)")
        return {"FINISHED"}


class CCL_OT_schaal(bpy.types.Operator):
    bl_idname = "click_cuts_lite.apply_scale"
    bl_label = "Apply scale"
    bl_description = "Apply the scale of the model (same as Ctrl+A, Scale), so pins and holes get their real size"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        ob = model(context)
        if ob is None:
            return {"CANCELLED"}
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        ob.select_set(True)
        context.view_layer.objects.active = ob
        p = plaat(context.scene)
        terug = (int(p["ccl_as"]), p.location[int(p["ccl_as"])]) if p is not None else None
        weg_plaat(context.scene)  # the preview shares the mesh; a shared mesh cannot get its scale applied
        if ob.data.users > 1:
            self.report({"ERROR"}, "Could not apply the scale (shared mesh). Use Ctrl+A in Object Mode")
            return {"CANCELLED"}
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        if terug is not None:
            maak_plaat(context.scene, ob, terug[0]).location[terug[0]] = terug[1]
        if ob.matrix_world.determinant() < 0:
            self.report({"ERROR"}, "Could not apply the scale (mirrored). Use Ctrl+A in Object Mode")
            return {"CANCELLED"}
        return {"FINISHED"}


_stand = {"sleutel": None, "uitslag": None}


def probleem(ob, scene, snel=False):
    """What stops a cut, as (text, button operator or None), or None when the model is ready.
    snel (panel): the watertight check is kept as long as the mesh and its matrix stay the same."""
    if snel:
        sleutel = (ob.name, len(ob.data.vertices), len(ob.data.polygons), len(ob.modifiers),
                   tuple(round(x, 6) for r in ob.matrix_world for x in r), scene.unit_settings.scale_length)
        if _stand["sleutel"] != sleutel:
            _stand["sleutel"], _stand["uitslag"] = sleutel, probleem(ob, scene)
        return _stand["uitslag"]
    if not scaal_ok(ob):
        return "Scale not applied (or mirrored)", "click_cuts_lite.apply_scale"
    ok, fout = snijden.is_gesloten(ob)
    if not ok:
        return f"Not watertight: {fout} open edges", "click_cuts_lite.make_watertight"
    lo, hi = kader_mm(ob, scene)
    if max(hi - lo) < 10.0:
        return f"Only {max(hi - lo):.1f} mm long: check the unit of the scene", None
    return None


class CCL_OT_snij(bpy.types.Operator):
    bl_idname = "click_cuts_lite.cut"
    bl_label = "Cut with pins"
    bl_description = "Cut the model in two along the orange plane, with pin holes in both parts and the pins"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return plaat(context.scene) is not None and model(context) is not None

    def execute(self, context):
        t0 = time.time()
        scene = context.scene
        inst = scene.click_cuts_lite
        ob = model(context)
        p = plaat(scene)
        fout = probleem(ob, scene)
        if fout:
            inst.uitslag = "!" + fout[0]
            self.report({"ERROR"}, fout[0])
            return {"CANCELLED"}
        u = u_per_mm(scene)
        as_ = int(p["ccl_as"])
        c = p.location[as_] / u + SCHUIF_MM
        punten, tri = mesh_mm(ob, scene)
        lo, hi = punten.min(axis=0), punten.max(axis=0)
        if not lo[as_] + 0.5 < c < hi[as_] - 0.5:
            inst.uitslag = "!The plane is outside the model\nMove it into the model"
            self.report({"ERROR"}, inst.uitslag[1:].replace("\n", ". "))
            return {"CANCELLED"}
        grenzen = [[float(lo[a]), float(hi[a])] for a in range(3)]
        grenzen[as_] = [float(lo[as_]), c, float(hi[as_])]
        cellen = {}
        for k in range(2):
            ijk = tuple(k if a == as_ else 0 for a in range(3))
            mn = tuple(grenzen[a][ijk[a]] for a in range(3))
            mx = tuple(grenzen[a][ijk[a] + 1] for a in range(3))
            cellen[ijk] = (mn, mx)
        col = bpy.data.collections.new(STUKKEN)
        scene.collection.children.link(col)
        hulp = bpy.data.collections.new("ccl_hulp")
        scene.collection.children.link(hulp)
        solver = snijden.solver_naam()
        ruw = {}
        for ijk, (mn, mx) in cellen.items():
            bmn = [mn[a] - (BUITEN_MM if a != as_ or ijk[a] == 0 else 0.0) for a in range(3)]
            bmx = [mx[a] + (BUITEN_MM if a != as_ or ijk[a] == 1 else 0.0) for a in range(3)]
            doos = vormen.doos("ccl_doos", bmn, bmx, u, hulp)
            kopie = snijden.bak(ob, "ccl_kopie", hulp)
            snijden.boolean(kopie, doos, "INTERSECT", solver)
            stuk = snijden.bak(kopie, "ccl_ruw", hulp)
            snijden.weg(kopie)
            snijden.weg(doos)
            if len(stuk.data.polygons) == 0:
                snijden.weg(stuk)
                continue
            snijden.herstel(stuk, u)
            ruw[ijk] = stuk
        if len(ruw) < 2:
            for o in list(hulp.objects) + list(col.objects):
                snijden.weg(o)
            bpy.data.collections.remove(hulp)
            bpy.data.collections.remove(col)
            inst.uitslag = "!No two parts came out: parts overlap\nUse Make watertight copy, then cut again"
            self.report({"ERROR"}, inst.uitslag[1:].replace("\n", ". "))
            return {"CANCELLED"}
        nummers = {ijk: i + 1 for i, ijk in enumerate(sorted(ruw))}
        opties = {"pen_d": inst.pen_mm, "speling": inst.speling_mm, "wand": inst.wand_mm, "auto": True,
                  "min_d": 3.0, "pen_lengte": inst.pen_lengte_mm}
        gaten, _labels, pennen, meldingen = verbind_3d.plan_alles(punten, tri, cellen, nummers, grenzen, opties, False)
        stukken, open_delen = [], []
        for ijk in sorted(ruw):
            werk = ruw[ijk]
            if gaten.get(ijk):
                werk, _f = snijden.verschil(werk, snijden.gat_object("ccl_gaten", gaten[ijk], u, hulp), solver,
                                            "ccl_werk", hulp, u)
            af = snijden.bak(werk, f"{ob.name} part {nummers[ijk]}", col)
            af["ccl_deel"] = nummers[ijk]
            vlak = [0.0, 0.0, 0.0]
            vlak[as_] = 1.0 if ijk[as_] == 0 else -1.0
            af["ccl_vlak"] = vlak  # outward normal of the new cut face (bak: identity matrix, so local = world)
            af["ccl_gaten"] = json.dumps(gaten.get(ijk, []))
            dicht, slecht = snijden.is_gesloten(af)  # never report a broken part as done (#566 A2)
            if not dicht:
                af["ccl_open"] = slecht
                open_delen.append((nummers[ijk], slecht))
            stukken.append(af)
        for o in list(hulp.objects):
            snijden.weg(o)
        bpy.data.collections.remove(hulp)
        x = float(hi[0]) + 20.0
        for d, vorm, aantal in pennen:
            pob, breed = snijden.pennen_object(snijden.pen_naam(d, aantal, vorm), d, aantal, inst.pen_lengte_mm,
                                               (x, float(lo[1]), float(lo[2])), u, col, vorm)
            pob["ccl_pennen"] = aantal
            pob["ccl_pen_d"] = d
            pob["ccl_pen_vorm"] = vorm
            x += breed + 10.0
        ob.hide_set(True)
        weg_plaat(scene)
        inst.bron = ""
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        for s in stukken:
            s.select_set(True)
        context.view_layer.objects.active = stukken[0]
        n_pen = sum(a for _d, _v, a in pennen)
        maten = ", ".join(dict.fromkeys(f"{d:g} mm" for d, _v, _a in pennen))
        if n_pen:
            woord = "pin" if n_pen == 1 else "pins"
            if any(v == "D" for _d, v, _a in pennen):  # #695: one pin on a small face, flat side so it cannot turn
                woord = "D-pin (fits one way)" if n_pen == 1 else "pins, D-pins fit one way"
            tekst = f"2 parts, {n_pen} {woord} of {maten}\nClearance {inst.speling_mm:.2f} mm per side"
        else:
            tekst = "2 parts, no room for a pin\nGlue this joint, or make the pins smaller"
        if meldingen and n_pen:
            tekst += "\n" + meldingen[0].split(": ", 1)[-1]
        if open_delen:
            nr, slecht = open_delen[0]
            wat = f"Part {nr} has {slecht} open edges" if len(open_delen) == 1 else \
                f"Parts {' and '.join(str(n) for n, _s in open_delen)} have open edges"
            tekst = f"!{wat}\nNot ready to print\nUndo (Ctrl+Z), move the plane\n1 mm and cut again"
        inst.uitslag = tekst
        inst.export_uitslag = ""
        scene["ccl_duur_s"] = round(time.time() - t0, 2)
        schoon = tekst.lstrip("!").replace("\n", ". ")
        self.report({"WARNING"} if open_delen or meldingen or not n_pen else {"INFO"}, schoon)
        return {"FINISHED"}


PROEF = "Fit test"


def proef_maat(inst):
    """(length, side) in mm of the fit test block: room for one pin of the chosen size with the chosen wall."""
    zijde = max(20.0, 2.0 * inst.pen_mm + 2.0 * inst.wand_mm + 6.0)
    return max(30.0, inst.pen_lengte_mm + 16.0), zijde


class CCL_OT_proef(bpy.types.Operator):
    bl_idname = "click_cuts_lite.fit_test"
    bl_label = "Make fit test"
    bl_description = ("Make a small block cut in two with your pin size and clearance. Print it first to check "
                      "the fit before you print the big parts")
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        import bmesh
        scene = context.scene
        inst = scene.click_cuts_lite
        u = u_per_mm(scene)
        lengte, zijde = proef_maat(inst)
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts:
            v.co = Vector((v.co.x * lengte, v.co.y * zijde, (v.co.z + 0.5) * zijde)) * u
        me = bpy.data.meshes.new(PROEF)
        bm.to_mesh(me)
        bm.free()
        blok_ob = bpy.data.objects.new(PROEF, me)
        scene.collection.objects.link(blok_ob)
        blok_ob.location = scene.cursor.location
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        blok_ob.select_set(True)
        context.view_layer.objects.active = blok_ob
        context.view_layer.update()
        oud = plaat(scene)  # a plane you already set on your model comes back after the fit test
        terug = (inst.bron, int(oud["ccl_as"]), oud.location[int(oud["ccl_as"])]) if oud is not None else None
        weg_plaat(scene)
        bpy.ops.click_cuts_lite.add_cut()
        try:
            r = bpy.ops.click_cuts_lite.cut()
        except RuntimeError:
            r = {"CANCELLED"}
        if r != {"FINISHED"}:
            weg_plaat(scene)
            bpy.data.objects.remove(blok_ob)
            self.report({"ERROR"}, inst.uitslag.lstrip("!").replace("\n", ". ") or "Fit test failed")
            return {"CANCELLED"}
        bpy.data.objects.remove(blok_ob)  # the cut keeps the source hidden; for the test block nobody needs it
        if terug is not None and bpy.data.objects.get(terug[0]) is not None:
            inst.bron = terug[0]
            inst["as_"] = terug[1]
            maak_plaat(scene, bpy.data.objects[terug[0]], terug[1]).location[terug[1]] = terug[2]
        inst.uitslag = ("Fit test: " + inst.uitslag) if not inst.uitslag.startswith("!") else inst.uitslag
        self.report({"INFO"}, f"Fit test made: {lengte:g} x {zijde:g} x {zijde:g} mm, "
                              f"clearance {inst.speling_mm:.2f} mm per side")
        return {"FINISHED"}


def onderdelen(context):
    """The visible parts and pin objects that Export STL files writes: parts by name, then the pins."""
    lijst = [o for o in context.view_layer.objects
             if o is not None and (o.get("ccl_deel") or o.get("ccl_pennen")) and o.visible_get()]
    return sorted(lijst, key=lambda o: (0 if o.get("ccl_deel") else 1, o.name))


def exportmap(scene):
    """The folder of Export STL files: the field, else pin_cut next to the .blend, else a temporary folder."""
    pad = scene.click_cuts_lite.exportmap or "//pin_cut/"
    if pad.startswith("//") and not bpy.data.filepath:
        return os.path.join(tempfile.gettempdir(), "pin_cut")
    return bpy.path.abspath(pad)


def plat_matrix(ob, u):
    """World matrix that lays part ob on its cut face (ccl_vlak points down), lowest point on z = 0, x and y of
    its middle kept. A pin hole facing the bed prints fine and the flat cut face holds best."""
    n = (ob.matrix_world.to_3x3() @ Vector(ob["ccl_vlak"])).normalized()
    neer = Vector((0.0, 0.0, -1.0))
    if n.dot(neer) < -0.9999:
        r = Matrix.Rotation(3.141592653589793, 4, "X")
    else:
        r = n.rotation_difference(neer).to_matrix().to_4x4()
    m = r @ ob.matrix_world
    co = np.empty(len(ob.data.vertices) * 3)
    ob.data.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    oud = co @ np.array(ob.matrix_world)[:3, :3].T + np.array(ob.matrix_world)[:3, 3]
    nieuw = co @ np.array(m)[:3, :3].T + np.array(m)[:3, 3]
    t = Vector(((oud[:, 0].min() + oud[:, 0].max() - nieuw[:, 0].min() - nieuw[:, 0].max()) / 2.0,
                (oud[:, 1].min() + oud[:, 1].max() - nieuw[:, 1].min() - nieuw[:, 1].max()) / 2.0,
                -nieuw[:, 2].min()))
    return Matrix.Translation(t) @ m


class CCL_OT_export(bpy.types.Operator):
    bl_idname = "click_cuts_lite.export"
    bl_label = "Export STL files"
    bl_description = ("Write every part and the pins as separate STL files in mm, each part lying flat on its cut "
                      "face, ready for the slicer")

    @classmethod
    def poll(cls, context):
        return bool(onderdelen(context))

    def execute(self, context):
        scene = context.scene
        inst = scene.click_cuts_lite
        if "stl_export" not in dir(bpy.ops.wm):
            self.report({"ERROR"}, "This Blender has no STL export (needs 4.2 or newer)")
            return {"CANCELLED"}
        lijst = onderdelen(context)
        map_ = exportmap(scene)
        os.makedirs(map_, exist_ok=True)
        u = u_per_mm(scene)
        actief = context.view_layer.objects.active
        gekozen = [o for o in context.view_layer.objects if o is not None and o.select_get()]
        geschreven, namen = [], set()
        for ob in lijst:
            naam = bpy.path.clean_name(ob.name)
            while naam.lower() in namen:
                naam += "_"
            namen.add(naam.lower())
            pad = os.path.join(map_, naam + ".stl")
            oud = ob.matrix_world.copy()
            try:
                if ob.get("ccl_vlak") is not None:
                    ob.matrix_world = plat_matrix(ob, u)
                    context.view_layer.update()
                for o in context.view_layer.objects:
                    if o is not None:
                        o.select_set(False)
                ob.select_set(True)
                context.view_layer.objects.active = ob
                bpy.ops.wm.stl_export(filepath=pad, export_selected_objects=True, global_scale=1.0 / u,
                                      use_scene_unit=False, ascii_format=False, apply_modifiers=True)
            finally:
                ob.matrix_world = oud
                context.view_layer.update()
            geschreven.append(pad)
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(o in gekozen)
        context.view_layer.objects.active = actief
        scene["ccl_laatste_export"] = geschreven
        tijdelijk = not inst.exportmap and not bpy.data.filepath
        inst.export_uitslag = f"{len(geschreven)} STL files in\n{map_}"
        if tijdelijk:
            inst.export_uitslag += "\n(temporary folder: save your .blend first)"
        self.report({"INFO"}, f"{len(geschreven)} STL files in {map_}")
        return {"FINISHED"}


class CCL_PT_paneel(bpy.types.Panel):
    bl_label = "Pin Cut"
    bl_idname = "CCL_PT_paneel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Cut"

    def draw(self, context):
        lay = self.layout
        scene = context.scene
        inst = scene.click_cuts_lite
        ob = model(context)
        p = plaat(scene)
        if ob is None:
            lay.label(text="Click your model in the viewport", icon="RESTRICT_SELECT_OFF")
        else:
            naam = ob.name[:-len("_watertight")] + " (closed)" if ob.name.endswith("_watertight") else ob.name
            lay.label(text=f"{naam}: {len(ob.data.polygons):,} faces", icon="MESH_DATA")
            fout = probleem(ob, scene, snel=True)
            if fout:
                vak = lay.box()
                vak.alert = True
                vak.label(text=fout[0], icon="ERROR")
                if fout[1]:
                    knop = lay.column()
                    knop.scale_y = 1.3
                    knop.operator(fout[1])
        if p is None:
            rij = lay.column()
            rij.scale_y = 1.5
            rij.operator("click_cuts_lite.add_cut", icon="MOD_BOOLEAN")
        else:
            rij = lay.row()
            rij.prop(inst, "as_", expand=True)
            lay.prop(inst, "plek_mm")
            lay.label(text="Orange: this becomes part 2", icon="INFO")
        vak = lay.box()
        vak.label(text="Pins")
        kol = vak.column(align=True)
        kol.prop(inst, "pen_mm")
        kol.prop(inst, "pen_lengte_mm")
        kol = vak.column(align=True)
        kol.prop(inst, "materiaal")
        kol.prop(inst, "speling_mm")
        kol.prop(inst, "wand_mm")
        vak.operator("click_cuts_lite.fit_test", icon="MESH_CUBE")
        knop = lay.column()
        knop.scale_y = 1.6
        knop.operator("click_cuts_lite.cut", icon="MOD_BOOLEAN", depress=p is not None)
        if inst.uitslag:
            vak = lay.box()
            if inst.uitslag.startswith("!"):
                vak.alert = True
                for i, regel in enumerate(inst.uitslag[1:].split("\n")):
                    vak.label(text=regel, icon="ERROR" if i == 0 else "BLANK1")
            else:
                for i, regel in enumerate(inst.uitslag.split("\n")):
                    vak.label(text=regel, icon="CHECKMARK" if i == 0 else "BLANK1")
                vak.label(text="To cut again: click a part, Add cut")
        if onderdelen(context):
            vak = lay.box()
            vak.label(text="Export")
            vak.prop(inst, "exportmap")
            if not inst.exportmap:
                vak.label(text="Saves next to the .blend" if bpy.data.filepath else
                          "Saves to a temporary folder (save first)", icon="INFO")
            knop = vak.column()
            knop.scale_y = 1.4
            knop.operator("click_cuts_lite.export", icon="EXPORT")
            for i, regel in enumerate(inst.export_uitslag.split("\n") if inst.export_uitslag else []):
                vak.label(text=regel, icon="CHECKMARK" if i == 0 else "BLANK1")


KLASSEN = (CCL_Instellingen, CCL_OT_snede, CCL_OT_dicht, CCL_OT_schaal, CCL_OT_snij, CCL_OT_proef, CCL_OT_export,
           CCL_PT_paneel)


def register():
    for k in KLASSEN:
        bpy.utils.register_class(k)
    bpy.types.Scene.click_cuts_lite = PointerProperty(type=CCL_Instellingen)


def unregister():
    del bpy.types.Scene.click_cuts_lite
    for k in reversed(KLASSEN):
        bpy.utils.unregister_class(k)
