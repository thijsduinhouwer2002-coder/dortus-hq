"""Print Doctor: check a model for 3D printing and fix it in one click."""
import bpy
import numpy as np
from mathutils import Matrix

from . import dokter


def mm_per_eenheid(scene):
    return scene.unit_settings.scale_length * 1000.0


def _wereld_mesh(context, ob):
    """Mesh of ob with its modifiers, in world space (a new mesh, the caller removes it)."""
    dg = context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me.transform(ob.matrix_world)
    return me


def _bewaar(ob, uitslag):
    ob["pd_uitslag"] = {k: (list(v) if isinstance(v, tuple) else v) for k, v in uitslag.items()}


class PRINTDOCTOR_OT_check(bpy.types.Operator):
    bl_idname = "print_doctor.check"
    bl_label = "Check"
    bl_description = "Find holes, inside-out faces, loose debris and other things a slicer chokes on"

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        ob = context.active_object
        me = _wereld_mesh(context, ob)
        try:
            u = dokter.meet(me, mm_per_eenheid(context.scene))
        finally:
            bpy.data.meshes.remove(me)
        _bewaar(ob, u)
        if u["gesloten"] and not u["klein"] and not u["omgedraaid"]:
            self.report({"INFO"}, "Ready to print: watertight, {:.1f} cm3".format(u["volume_cm3"]))
        else:
            self.report({"WARNING"}, "{} open edges, {} bad edges, {} inside-out faces, {} loose bits".format(
                u["open"], u["fout"], u["omgedraaid"], u["klein"] + u["los"]))
        return {"FINISHED"}


class PRINTDOCTOR_OT_fix(bpy.types.Operator):
    bl_idname = "print_doctor.fix"
    bl_label = "Fix in one click"
    bl_description = ("Join doubled points, remove loose debris and tiny islands, close holes and turn all faces "
                      "outward. No remesh: the model keeps its detail. Ctrl+Z undoes it")
    bl_options = {"REGISTER", "UNDO"}

    islands: bpy.props.BoolProperty(name="Remove tiny islands", default=True)
    holes: bpy.props.BoolProperty(name="Close holes", default=True)

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None and context.active_object.type == "MESH"
                and context.mode == "OBJECT")

    def execute(self, context):
        ob = context.active_object
        if ob.data.users > 1:
            ob.data = ob.data.copy()  # never change other objects that share this mesh
        stappen = dokter.herstel(ob.data, self.islands, self.holes)
        me = _wereld_mesh(context, ob)
        try:
            u = dokter.meet(me, mm_per_eenheid(context.scene))
        finally:
            bpy.data.meshes.remove(me)
        _bewaar(ob, u)
        ob["pd_stappen"] = stappen
        delen = []
        for sleutel, een, meer, rest in (("samengevoegd", "point", "points", "joined"),
                                         ("rommel", "loose bit", "loose bits", "removed"),
                                         ("eilandjes", "tiny island", "tiny islands", "removed"),
                                         ("gaten", "hole", "holes", "closed"),
                                         ("omgedraaid", "face", "faces", "turned outward")):
            n = stappen[sleutel]
            if n:
                delen.append("{} {} {}".format(n, een if n == 1 else meer, rest))
        wat = ", ".join(delen) if delen else "nothing to fix"
        if u["gesloten"]:
            self.report({"INFO"}, "{}. Watertight, {:.1f} cm3".format(wat, u["volume_cm3"]))
        else:
            self.report({"WARNING"}, "{}. Still {} bad edges: parts cross or touch. Press Make solid for a "
                        "watertight copy".format(wat, u["fout"]))
        return {"FINISHED"}


class PRINTDOCTOR_OT_lay_flat(bpy.types.Operator):
    bl_idname = "print_doctor.lay_flat"
    bl_label = "Lay flat"
    bl_description = "Turn the largest flat side down and put the model on the bed (z = 0)"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        ob = context.active_object
        me = _wereld_mesh(context, ob)
        try:
            n_v = len(me.vertices)
            co = np.empty(n_v * 3)
            me.vertices.foreach_get("co", co)
            co = co.reshape(-1, 3)
            n_f = len(me.polygons)
            nrm = np.empty(n_f * 3)
            me.polygons.foreach_get("normal", nrm)
            mid = np.empty(n_f * 3)
            me.polygons.foreach_get("center", mid)
            opp = np.empty(n_f)
            me.polygons.foreach_get("area", opp)
        finally:
            bpy.data.meshes.remove(me)
        if not n_v:
            self.report({"ERROR"}, "The model is empty")
            return {"CANCELLED"}
        n = dokter.grootste_vlak(nrm, mid, opp, afstand=0.02 / mm_per_eenheid(context.scene))
        gedraaid = False
        if n is not None:
            vlak_d = float(np.max(co @ n))
            # only a plane that nothing sticks out past can be the bottom
            punten_vlak = mid.reshape(-1, 3)[np.abs(nrm.reshape(-1, 3) @ n - 1.0) < 1e-3] @ n
            if punten_vlak.size and vlak_d <= float(punten_vlak.max()) + 0.05 / mm_per_eenheid(context.scene):
                r = Matrix(dokter.draai_naar_beneden(n).tolist()).to_4x4()
                midden = Matrix.Translation(co.mean(axis=0).tolist())
                ob.matrix_world = midden @ r @ midden.inverted() @ ob.matrix_world
                co = (co - co.mean(axis=0)) @ np.array(r.to_3x3()).T + co.mean(axis=0)
                gedraaid = True
        ob.matrix_world = Matrix.Translation((0.0, 0.0, -float(co[:, 2].min()))) @ ob.matrix_world
        self.report({"INFO"}, "Largest flat side down, on the bed" if gedraaid
                    else "No flat side to stand on: kept its way up, put on the bed")
        return {"FINISHED"}


def _voxel(context, me, voxel, wand, grens):
    """Voxel remesh of me (world space, left as it is), with first a wall inward of wand when wand > 0.
    Returns a new mesh, or None when the wall grew past grens (Solidify can throw spikes on broken triangles,
    seen in Click Cuts #935) or nothing came out."""
    tijdelijk = bpy.data.objects.new("pd_solid_tmp", me)
    context.scene.collection.objects.link(tijdelijk)
    try:
        if wand:
            sol = tijdelijk.modifiers.new("pd_wand", "SOLIDIFY")
            sol.thickness = wand
            sol.offset = -1.0
            sol.use_even_offset = True
            dg = context.evaluated_depsgraph_get()
            proef = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
            co = np.empty(len(proef.vertices) * 3)
            proef.vertices.foreach_get("co", co)
            bpy.data.meshes.remove(proef)
            co = co.reshape(-1, 3)
            if not len(co) or float((co.max(axis=0) - co.min(axis=0)).max()) > grens:
                sol.use_even_offset = False
                dg = context.evaluated_depsgraph_get()
                proef = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
                co = np.empty(len(proef.vertices) * 3)
                proef.vertices.foreach_get("co", co)
                bpy.data.meshes.remove(proef)
                co = co.reshape(-1, 3)
                if not len(co) or float((co.max(axis=0) - co.min(axis=0)).max()) > grens:
                    return None
        rem = tijdelijk.modifiers.new("pd_remesh", "REMESH")
        rem.mode = "VOXEL"
        rem.voxel_size = voxel
        dg = context.evaluated_depsgraph_get()
        uit = bpy.data.meshes.new_from_object(tijdelijk.evaluated_get(dg))
    finally:
        bpy.data.objects.remove(tijdelijk)
    if not uit.polygons:
        bpy.data.meshes.remove(uit)
        return None
    return uit


class PRINTDOCTOR_OT_make_solid(bpy.types.Operator):
    bl_idname = "print_doctor.make_solid"
    bl_label = "Make solid"
    bl_description = ("For a model Fix cannot close (parts that cross, a surface with no inside): make a new "
                      "watertight copy with a voxel remesh. Detail smaller than the Detail size is lost. "
                      "The original is kept, hidden")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None and context.active_object.type == "MESH"
                and context.mode == "OBJECT")

    def execute(self, context):
        ob = context.active_object
        mm = mm_per_eenheid(context.scene)
        basis = _wereld_mesh(context, ob)
        try:
            if not basis.polygons:
                self.report({"ERROR"}, "The model has no faces")
                return {"CANCELLED"}
            voor = dokter.meet(basis, mm)
            detail, opgehoogd = dokter.detail_maat(max(voor["maat_mm"]), context.scene.pd_detail)
            # doubled points joined and faces outward; then a copy with its holes closed for the plain remesh
            dokter.herstel(basis, eilandjes_weg=False, gaten_dicht=False)
            open_randen = dokter.meet(basis, mm)["open"]
            gevuld = basis.copy()
            dokter.herstel(gevuld, eilandjes_weg=False, gaten_dicht=True)
            wand = 0.0
            grens = (max(voor["maat_mm"]) + 2.0 * max(dokter.WAND_MIN_MM, 2.0 * detail) + 2.0 * detail) / mm
            uit = _voxel(context, gevuld, detail / mm, 0.0, grens)
            bpy.data.meshes.remove(gevuld)
            # A surface with no inside (one layer of faces: a plane, a helmet shell) gives a flat or empty copy:
            # closing its edge adds no volume. With open edges, also make a copy with a wall inward, and use it only
            # when that wall really added material (Click Cuts #923/#935: 8.5 times on DamagedHelmet, 0.4 % on a
            # nearly closed scan, which keeps the plain copy).
            if open_randen:
                w = max(dokter.WAND_MIN_MM, 2.0 * detail)
                dik = _voxel(context, basis, detail / mm, w / mm, grens)
                if dik is not None:
                    v_dik = dokter.meet(dik, mm)["volume_cm3"]
                    v_uit = dokter.meet(uit, mm)["volume_cm3"] if uit is not None else 0.0
                    if v_dik >= 2.0 * max(v_uit, 0.0):
                        if uit is not None:
                            bpy.data.meshes.remove(uit)
                        uit, wand = dik, w
                    else:
                        bpy.data.meshes.remove(dik)
        finally:
            bpy.data.meshes.remove(basis)
        if uit is None:
            self.report({"ERROR"}, "Nothing came out of the remesh. Try a smaller Detail size")
            return {"CANCELLED"}
        dokter.herstel(uit, eilandjes_weg=True, gaten_dicht=False)  # voxel crumbs off, faces outward
        na = dokter.meet(uit, mm)
        mat = ob.matrix_world
        if abs(mat.determinant()) > 1e-12:
            uit.transform(mat.inverted())  # same place, rotation and scale as the original
        else:
            mat = Matrix.Identity(4)
        if ob.data.materials:
            uit.materials.append(ob.data.materials[0])
        uit.name = ob.data.name + " solid"
        nieuw = bpy.data.objects.new(ob.name + " solid", uit)
        nieuw.matrix_world = mat
        for col in (ob.users_collection or (context.scene.collection,)):
            col.objects.link(nieuw)
        ob.hide_set(True)
        ob.select_set(False)
        nieuw.select_set(True)
        context.view_layer.objects.active = nieuw
        _bewaar(nieuw, na)
        nieuw["pd_solid"] = {"detail_mm": detail, "opgehoogd": opgehoogd, "wand_mm": wand,
                             "vlakken_voor": voor["vlakken"], "vlakken_na": na["vlakken"]}
        delen = ["detail {:.2f} mm".format(detail)]
        if opgehoogd:
            delen.append("raised from {:.2f} mm so Blender does not hang".format(context.scene.pd_detail))
        if wand:
            delen.append("wall {:.1f} mm added, the surface had no inside".format(wand))
        rest = "{} faces (was {}), {}. Original hidden".format(na["vlakken"], voor["vlakken"], ", ".join(delen))
        if na["gesloten"]:
            self.report({"INFO"}, "Solid copy: watertight, {:.1f} cm3, {}".format(na["volume_cm3"], rest))
        else:
            self.report({"WARNING"}, "Copy still has {} bad edges, {}. Try a smaller Detail size".format(
                na["fout"], rest))
        return {"FINISHED"}


KLEURLAAG = "Print Doctor walls"


def _zet_weergave(context, aan):
    """Solid view shows the colour layer (aan) or goes back to what it was."""
    sc = context.scene
    scherm = context.screen or (context.window.screen if context.window else None)
    for area in (scherm.areas if scherm else []):
        if area.type != "VIEW_3D":
            continue
        for sp in area.spaces:
            if sp.type != "VIEW_3D":
                continue
            sh = sp.shading
            if aan:
                if sh.color_type != "VERTEX":
                    sc["pd_oude_kleur"] = sh.color_type
                if sh.type != "SOLID":
                    sc["pd_oude_type"] = sh.type
                    sh.type = "SOLID"
                sh.color_type = "VERTEX"
            elif sh.color_type == "VERTEX":
                sh.color_type = sc.get("pd_oude_kleur", "MATERIAL")
                if "pd_oude_type" in sc:
                    sh.type = sc["pd_oude_type"]
    if not aan:
        for sleutel in ("pd_oude_kleur", "pd_oude_type"):
            if sleutel in sc:
                del sc[sleutel]


def _maat(mm):
    return "under 0.05 mm" if mm < 0.05 else "{:.2f} mm".format(mm)


class PRINTDOCTOR_OT_thin_walls(bpy.types.Operator):
    bl_idname = "print_doctor.thin_walls"
    bl_label = "Thin walls"
    bl_description = ("Colour the model by wall thickness: red is thinner than Min. wall, orange is thinner than "
                      "twice Min. wall. Measured from each face straight inward")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None and context.active_object.type == "MESH"
                and context.mode == "OBJECT")

    def execute(self, context):
        ob = context.active_object
        grens = context.scene.pd_min_wall
        if ob.data.users > 1:
            ob.data = ob.data.copy()  # never colour other objects that share this mesh
        me = ob.data.copy()
        me.transform(ob.matrix_world)
        try:
            dikte = dokter.wanddikte(me, mm_per_eenheid(context.scene), grens)
        finally:
            bpy.data.meshes.remove(me)
        kleuren = dokter.dikte_kleuren(dikte, grens)
        laag = ob.data.color_attributes.get(KLEURLAAG)
        if laag is None:
            laag = ob.data.color_attributes.new(KLEURLAAG, "BYTE_COLOR", "CORNER")
        hoek_kleur = np.empty((len(ob.data.loops), 4), dtype=np.float32)
        for poly, kl in zip(ob.data.polygons, kleuren):
            hoek_kleur[poly.loop_start:poly.loop_start + poly.loop_total] = kl
        laag.data.foreach_set("color", hoek_kleur.ravel())
        ob.data.color_attributes.active_color = laag
        ob.data.update()
        _zet_weergave(context, True)
        dun = [d for d in dikte if d < grens]
        zwak = [d for d in dikte if grens <= d < 2.0 * grens]
        ob["pd_dikte"] = {"grens": grens, "dun": len(dun), "zwak": len(zwak),
                          "dunst": min(dikte) if dikte and min(dikte) < 2.0 * grens else -1.0}
        extra = " (measured without modifiers)" if any(m.show_viewport for m in ob.modifiers) else ""
        if dun:
            self.report({"WARNING"}, "{} faces thinner than {:.2f} mm, thinnest {} (red){}".format(
                len(dun), grens, _maat(min(dun)), extra))
        elif zwak:
            self.report({"INFO"}, "Nothing under {:.2f} mm, {} faces under {:.2f} mm (orange){}".format(
                grens, len(zwak), 2.0 * grens, extra))
        else:
            self.report({"INFO"}, "No walls thinner than {:.2f} mm{}".format(2.0 * grens, extra))
        return {"FINISHED"}


class PRINTDOCTOR_OT_select_thin(bpy.types.Operator):
    bl_idname = "print_doctor.select_thin"
    bl_label = "Select thin"
    bl_description = ("Go to Edit Mode with every face thinner than Min. wall selected (the red ones), "
                      "so you can make them thicker yourself")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None and context.active_object.type == "MESH"
                and context.mode in {"OBJECT", "EDIT_MESH"})

    def execute(self, context):
        import bmesh
        ob = context.active_object
        grens = context.scene.pd_min_wall
        if context.mode == "EDIT_MESH":
            bpy.ops.object.mode_set(mode="OBJECT")  # measure what is in the mesh now, edits included
        me = ob.data.copy()
        me.transform(ob.matrix_world)
        try:
            dikte = dokter.wanddikte(me, mm_per_eenheid(context.scene), grens)
        finally:
            bpy.data.meshes.remove(me)
        dun = [i for i, d in enumerate(dikte) if d < grens]
        if not dun:
            for deel in (ob.data.polygons, ob.data.edges, ob.data.vertices):
                deel.foreach_set("select", [False] * len(deel))  # an old selection would look like a thin spot
            ob.data.update()
            self.report({"INFO"}, "No faces thinner than {:.2f} mm, nothing selected".format(grens))
            return {"FINISHED"}
        bpy.ops.object.mode_set(mode="EDIT")
        context.tool_settings.mesh_select_mode = (False, False, True)
        bm = bmesh.from_edit_mesh(ob.data)
        bm.faces.ensure_lookup_table()
        for f in bm.faces:
            f.select_set(False)
        for i in dun:
            bm.faces[i].select_set(True)
        bm.select_flush_mode()
        bmesh.update_edit_mesh(ob.data)
        extra = " (measured without modifiers)" if any(m.show_viewport for m in ob.modifiers) else ""
        self.report({"WARNING"}, "{} faces thinner than {:.2f} mm selected{}. Make them thicker, then Tab "
                    "back and press Thin walls to measure again".format(len(dun), grens, extra))
        return {"FINISHED"}


class PRINTDOCTOR_OT_clear_walls(bpy.types.Operator):
    bl_idname = "print_doctor.clear_walls"
    bl_label = "Clear colours"
    bl_description = "Remove the wall thickness colours and go back to the normal view"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == "MESH" and KLEURLAAG in ob.data.color_attributes

    def execute(self, context):
        ob = context.active_object
        ob.data.color_attributes.remove(ob.data.color_attributes[KLEURLAAG])
        if "pd_dikte" in ob:
            del ob["pd_dikte"]
        _zet_weergave(context, False)
        return {"FINISHED"}


class PRINTDOCTOR_PT_paneel(bpy.types.Panel):
    bl_label = "Print Doctor"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Print Doctor"

    def draw(self, context):
        lay = self.layout
        ob = context.active_object
        if ob is None or ob.type != "MESH":
            lay.label(text="Select a mesh")
            return
        lay.operator("print_doctor.check", icon="VIEWZOOM")
        lay.operator("print_doctor.fix", icon="MODIFIER")
        rij = lay.row(align=True)
        rij.operator("print_doctor.make_solid", icon="MESH_CUBE")
        rij.prop(context.scene, "pd_detail", text="Detail")
        lay.operator("print_doctor.lay_flat", icon="TRIA_DOWN_BAR")
        rij = lay.row(align=True)
        rij.operator("print_doctor.thin_walls", icon="MOD_SOLIDIFY")
        rij.prop(context.scene, "pd_min_wall", text="Min.")
        d = ob.get("pd_dikte")
        if d:
            box = lay.box()
            if d["dun"]:
                box.label(text="{} faces under {:.2f} mm (red)".format(d["dun"], d["grens"]), icon="ERROR")
                box.label(text="Thinnest: " + _maat(d["dunst"]))
                box.operator("print_doctor.select_thin", icon="RESTRICT_SELECT_OFF")
            elif d["zwak"]:
                box.label(text="{} faces under {:.2f} mm (orange)".format(d["zwak"], 2 * d["grens"]), icon="INFO")
            else:
                box.label(text="No thin walls", icon="CHECKMARK")
            box.operator("print_doctor.clear_walls", icon="X")
        u = ob.get("pd_uitslag")
        if not u:
            return
        box = lay.box()
        if u["gesloten"] and not u["klein"] and not u["omgedraaid"]:
            box.label(text="Ready to print", icon="CHECKMARK")
        else:
            box.label(text="Needs a fix", icon="ERROR")
        for woord, waarde in (("Open edges", u["open"]), ("Bad edges", u["fout"]),
                              ("Inside-out faces", u["omgedraaid"]), ("Tiny islands", u["klein"]),
                              ("Loose bits", u["los"])):
            box.label(text="{}: {}".format(woord, waarde), icon="CHECKMARK" if not waarde else "X")
        m = u["maat_mm"]
        box.label(text="Size: {:.1f} x {:.1f} x {:.1f} mm".format(m[0], m[1], m[2]))
        if u["gesloten"]:
            box.label(text="Volume: {:.1f} cm3".format(u["volume_cm3"]))
        if not u["gesloten"] and u["fout"] > u["open"]:
            box.label(text="Parts cross or touch: try Make solid", icon="INFO")
        s = ob.get("pd_solid")
        if s:
            box.label(text="Solid copy, detail {:.2f} mm, {} faces (was {})".format(
                s["detail_mm"], s["vlakken_na"], s["vlakken_voor"]))


KLASSEN = (PRINTDOCTOR_OT_check, PRINTDOCTOR_OT_fix, PRINTDOCTOR_OT_make_solid, PRINTDOCTOR_OT_lay_flat, PRINTDOCTOR_OT_thin_walls,
           PRINTDOCTOR_OT_select_thin, PRINTDOCTOR_OT_clear_walls, PRINTDOCTOR_PT_paneel)


def register():
    for k in KLASSEN:
        bpy.utils.register_class(k)
    bpy.types.Scene.pd_min_wall = bpy.props.FloatProperty(
        name="Min. wall (mm)", description="Walls thinner than this turn red. 0.8 mm is two lines of a 0.4 mm nozzle",
        default=0.8, min=0.1, max=10.0, step=10, precision=2)
    bpy.types.Scene.pd_detail = bpy.props.FloatProperty(
        name="Detail (mm)", description="Make solid: detail smaller than this is lost. Smaller is finer but slower",
        default=0.5, min=0.05, max=20.0, step=10, precision=2)


def unregister():
    del bpy.types.Scene.pd_detail
    del bpy.types.Scene.pd_min_wall
    for k in reversed(KLASSEN):
        bpy.utils.unregister_class(k)
