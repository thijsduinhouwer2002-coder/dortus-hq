# SPDX-License-Identifier: GPL-3.0-or-later
"""Zipper Anything: put a working zipper on any model and open it."""

import traceback

import bpy
import numpy as np
from mathutils import Matrix, Vector
from bpy.props import BoolProperty, EnumProperty, FloatProperty, FloatVectorProperty, IntProperty, PointerProperty

from . import make, nodes, route

KINDS = {"MESH", "CURVE", "FONT", "SURFACE", "META"}


def settings(context):
    return context.scene.zipper_anything


def eye_of(context):
    """Direction from the model to the user, or None outside a 3D view."""
    space = context.space_data
    view = getattr(space, "region_3d", None) if space is not None and space.type == "VIEW_3D" else None
    return tuple(view.view_rotation @ Vector((0, 0, 1))) if view is not None else None


def restyle(self, context):
    """Teeth, slider and colours change at once on the zipper you have selected."""
    new = make.result_of(context.active_object)
    if new is not None:
        make.dress(new, look_of(self))


def look_of(st):
    return {
        "where": st.where, "width": st.width, "scale": st.zipper_size, "teeth": st.teeth, "slider": st.slider,
        "metal": st.metal, "tape_color": tuple(st.tape_color), "lining_color": tuple(st.lining_color),
        "inside": st.inside, "inside_color": tuple(st.inside_color), "inside_object": st.inside_object,
        "ends": st.ends, "lift": 0.22 * st.flare,
    }


class ZipperSettings(bpy.types.PropertyGroup):
    where: EnumProperty(
        name="Side", description="Where the zipper goes when you do not draw a line yourself",
        items=[("AUTO", "Automatic", "The front, unless there is no room for a zipper there"),
               ("FRONT", "Front", "From top to bottom over the front (the -Y side)"),
               ("BACK", "Back", "From top to bottom over the back"),
               ("TOP", "Top", "Over the top, along the longest direction"),
               ("SIDE", "Right Side", "Over the right side, along the longest direction")])
    ends: EnumProperty(
        name="Top End", description="What happens at the end where the slider starts",
        items=[("CLOSED", "Closed", "Both ends stay together, like a pocket or a pouch"),
               ("OPEN", "Open", "The two sides come fully apart at the top, like a jacket. "
                                "Start your line at the edge of the cloth")])
    width: FloatProperty(name="Opening", description="How wide the opening gets", default=1.0, min=0.3, max=1.4,
                         subtype="FACTOR")
    flare: FloatProperty(name="Lift", description="How far the edges of the opening stand up", default=1.0, min=0.0,
                         max=3.0, subtype="FACTOR")
    zipper_size: FloatProperty(name="Zipper Size", description="Size of the teeth and the slider", default=1.0,
                               min=0.3, max=3.0, subtype="FACTOR")
    teeth: EnumProperty(name="Teeth", items=[("METAL", "Metal", "Classic metal teeth, as on jeans"),
                                             ("PLASTIC", "Chunky", "Big moulded teeth, as on a sports jacket"),
                                             ("COIL", "Coil", "Thin nylon loops, as on a bag or a dress")],
                        update=restyle)
    slider: EnumProperty(name="Pull Tab", items=[("TAB", "Tab", "Short tab"), ("LONG", "Long Tab", "Long tab"),
                                                 ("RING", "Ring", "Round ring")], update=restyle)
    metal: EnumProperty(name="Metal", items=[("GOLD", "Gold", ""), ("SILVER", "Silver", ""),
                                             ("BLACK", "Black", ""), ("COPPER", "Copper", "")], update=restyle)
    tape_color: FloatVectorProperty(name="Tape", description="Color of the fabric strip that holds the teeth",
                                    subtype="COLOR", size=4, min=0, max=1, default=make.DEFAULTS["tape_color"], update=restyle)
    lining_color: FloatVectorProperty(name="Lining", description="Color of the back of the opened skin",
                                      subtype="COLOR", size=4, min=0, max=1, default=make.DEFAULTS["lining_color"], update=restyle)
    inside: EnumProperty(
        name="Inside", description="What you see when the zipper opens",
        items=[("COPY", "Same Shape", "The same model a little smaller, in another color"),
               ("BALLS", "Balls", "Colorful balls that fill the space behind the opening"),
               ("OBJECT", "My Object", "Another object from your scene, sized to fit"),
               ("NONE", "Empty", "Nothing, only the lining. For clothes and bags")])
    inside_color: FloatVectorProperty(name="Inside Color", subtype="COLOR", size=4, min=0, max=1,
                                      default=make.DEFAULTS["inside_color"], update=restyle)
    inside_object: PointerProperty(name="Object", type=bpy.types.Object, description="Object to put inside",
                                   poll=lambda self, ob: ob.type in KINDS and make.TAG not in ob)
    seconds: FloatProperty(name="Seconds", description="Length of the animation", default=3.0, min=0.2, max=60.0)
    back: BoolProperty(name="Close Again", description="Open, wait a moment and close again", default=False)


def target(context):
    """(object to work on, existing result or None)."""
    ob = context.active_object
    done = make.result_of(ob)
    if done is not None:
        old = make.original_of(done)
        return old, done
    return ob, None


def usable(ob):
    return ob is not None and ob.type in KINDS


def hide_away(ob):
    ob["uz_hidden"] = [int(ob.hide_render), int(ob.hide_viewport)]
    ob.hide_render = True
    try:
        ob.hide_set(True)
    except RuntimeError:
        ob.hide_viewport = True


def bring_back(ob):
    was = ob.get("uz_hidden")
    if was is None:
        return
    ob.hide_render, ob.hide_viewport = bool(was[0]), bool(was[1])
    del ob["uz_hidden"]
    try:
        ob.hide_set(False)
    except RuntimeError:
        pass


def select_only(context, ob):
    for other in context.selected_objects:
        other.select_set(False)
    try:
        ob.select_set(True)
        context.view_layer.objects.active = ob
    except RuntimeError:
        pass


def keep_state(old):
    """Slider position and animation of a result that is about to be replaced."""
    mod = nodes.modifier(old)
    ad = old.animation_data
    return {"values": {k: nodes.read(mod, k) for k in ("Open", "Spread", "Pull Swing")},
            "action": ad.action if ad else None,
            "slot": getattr(ad, "action_slot", None) if ad else None,
            "basis": old.matrix_basis.copy(), "name": old.name}


def put_state(new, state):
    mod = nodes.modifier(new)
    for k, v in state["values"].items():
        nodes.put(mod, k, v)
    if state["action"] is not None:
        ad = new.animation_data_create()
        ad.action = state["action"]
        if state["slot"] is not None and hasattr(ad, "action_slot"):
            ad.action_slot = state["slot"]


def run(op, context, ob, line=None, old=None, loose=False, last=True, least=1.0):
    """Make the zipper; an old result is only removed once the new one is there.

    last: False when there is something else to try, so an error is not shown yet. least: see route.from_view.
    """
    st = settings(context)
    look = look_of(st)
    look["eye"], look["least"] = eye_of(context), least
    if look["inside"] == "OBJECT":
        if look["inside_object"] is None:
            op.report({"ERROR"}, "Pick an object to put inside first, or set Inside to Same Shape")
            return {"CANCELLED"}
        if look["inside_object"] == ob:
            op.report({"ERROR"}, "The object inside has to be another object than the model itself")
            return {"CANCELLED"}
    state = keep_state(old) if old is not None else None
    if old is not None and line is None and not loose:
        line = make.stored_line(old, ob.matrix_world.to_translation())
    window = context.window
    if window is not None:
        window.cursor_set("WAIT")
    try:
        new = make.zip_line(context, ob, look) if loose else make.zip_up(context, ob, look, line)
    except route.RouteError as err:
        if last:
            op.report({"ERROR"}, str(err))
        return {"CANCELLED"}
    except Exception as err:          # never leave the user with a half result and a wall of text
        traceback.print_exc()
        op.report({"ERROR"}, "This model gave trouble (%s). Nothing was changed. Try drawing the line on another spot"
                  % (str(err).split("\n")[0][:120] or type(err).__name__))
        return {"CANCELLED"}
    finally:
        if window is not None:
            window.cursor_set("DEFAULT")
    for text in new.get("uz_told") or []:
        op.report({"INFO"}, text)
    make.store_line(new, line, ob.matrix_world.to_translation())
    if loose:
        new["uz_loose"] = True
    if state is not None:
        put_state(new, state)
        # moved by hand since then: keep that
        new.matrix_basis = new.matrix_basis @ (Matrix.Translation(old.get("uz_place", (0, 0, 0))).inverted()
                                               @ state["basis"])
        make.take_off(old)
        new.name = state["name"]
    else:
        for part in make.parts_of(ob) + [ob]:
            hide_away(part)
    select_only(context, new)
    return {"FINISHED"}


def all_parts(op, context, ob):
    """The selected parts of a model as one object, or the object itself when it is alone."""
    parts = [o for o in context.selected_objects if o != ob and usable(o) and make.result_of(o) is None
             and not (o.type == "CURVE" and is_line(o))]
    if not parts:
        if ob.parent and any(o.type == "MESH" and o != ob for o in ob.parent.children):
            op.report({"INFO"}, 'Only "%s" gets the zipper. To zip all parts as one, select them all first' % ob.name)
        return ob
    whole = make.as_one(context, [ob] + parts, ob)
    if whole is None:
        op.report({"INFO"}, 'Only "%s" gets the zipper, because the parts hang on different bones. '
                            "To zip them as one, join them first (Ctrl J)" % ob.name)
        return ob
    return whole


def let_go(ob):
    """Throw away the joined copy when no zipper came out."""
    if make.parts_of(ob) and ob.get("uz_hidden") is None:
        mesh = ob.data
        bpy.data.objects.remove(ob, do_unlink=True)
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)


class ZIPPER_OT_add(bpy.types.Operator):
    bl_idname = "zipper.add"
    bl_label = "Add Zipper"
    bl_description = ("Put a zipper on the selected model. Several selected parts get one zipper together. On a curve you get a zipper along that curve. "
                      "Select a model and then Shift-select a curve to lay the zipper on the model")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        if ob is None or context.mode != "OBJECT":
            cls.poll_message_set("Select a model in Object Mode")
            return False
        return usable(ob)

    def execute(self, context):
        ob, old = target(context)
        if ob is None:
            self.report({"ERROR"}, "The original model is gone, so this zipper cannot be changed any more")
            return {"CANCELLED"}
        if old is not None:
            return run(self, context, ob, old=old, loose=bool(old.get("uz_loose")))
        others = [o for o in context.selected_objects if o != ob and usable(o) and make.result_of(o) is None]
        pair = [ob] + others
        curves = [o for o in pair if o.type == "CURVE" and is_line(o)]
        models = [o for o in pair if o not in curves]
        if curves and models:
            try:
                p, n = make.curve_line(context, curves[0])
                line = make.line_on(context, models[0], p, n)
            except route.RouteError as err:
                self.report({"ERROR"}, str(err))
                return {"CANCELLED"}
            return run(self, context, models[0], line=line)
        if curves:
            return run(self, context, curves[0], loose=True)
        try:
            ob = all_parts(self, context, ob)
        except route.RouteError as err:
            self.report({"ERROR"}, str(err))
            return {"CANCELLED"}
        parts = make.parts_of(ob)
        result = run(self, context, ob, last=not parts)
        if result == {"CANCELLED"}:
            let_go(ob)
            # no room on the whole: one of the big parts alone may do
            parts = sorted(parts, key=make.area_of, reverse=True)[:3]
            for ob in parts:
                result = run(self, context, ob, last=ob == parts[-1], least=4.0)
                if result == {"FINISHED"}:
                    self.report({"INFO"}, 'There was no good place on all parts together, so "%s" got the zipper' % ob.name)
                    break
        return result


def is_line(ob):
    c = ob.data
    return c.bevel_depth == 0 and c.extrude == 0 and c.bevel_object is None and (
        c.dimensions == "3D" or not any(s.use_cyclic_u for s in c.splines))


class ZIPPER_OT_edges(bpy.types.Operator):
    bl_idname = "zipper.edges"
    bl_label = "Zipper on Selected Edges"
    bl_description = "Put the zipper exactly on the row of edges you selected"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return context.mode == "EDIT_MESH" and context.active_object is not None

    def execute(self, context):
        ob = context.active_object
        try:
            line = make.edge_line(ob)
        except route.RouteError as err:
            self.report({"ERROR"}, str(err))
            return {"CANCELLED"}
        bpy.ops.object.mode_set(mode="OBJECT")
        return run(self, context, ob, line=line)


class ZIPPER_OT_draw(bpy.types.Operator):
    bl_idname = "zipper.draw"
    bl_label = "Draw Zipper"
    bl_description = "Drag over the model with the left mouse button to draw where the zipper goes"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        if context.mode != "OBJECT" or not usable(ob):
            cls.poll_message_set("Select a model in Object Mode")
            return False
        return context.area is not None and context.area.type == "VIEW_3D"

    def invoke(self, context, event):
        ob, old = target(context)
        if ob is None:
            self.report({"ERROR"}, "The original model is gone, so this zipper cannot be changed any more")
            return {"CANCELLED"}
        self.ob = None
        try:
            if old is None:
                ob = all_parts(self, context, ob)
            self.ob = ob
            mesh, place = make.plain_mesh(ob, context.evaluated_depsgraph_get())
            self.bvh, lo, hi = make.tree_of(mesh)
            bpy.data.meshes.remove(mesh)
        except route.RouteError as err:
            self.report({"ERROR"}, str(err))
            if self.ob is not None:
                let_go(self.ob)
            return {"CANCELLED"}
        self.ob, self.old, self.place = ob, old, np.array(place)
        self.reach = float(np.linalg.norm(hi - lo))
        self.points, self.normals, self.down = [], [], False
        self.region = context.region
        self.handle = bpy.types.SpaceView3D.draw_handler_add(self.paint, (), "WINDOW", "POST_VIEW")
        context.window.cursor_modal_set("PAINT_CROSS")
        context.workspace.status_text_set("Drag over the model to draw the zipper. The slider starts where you start. "
                                          "Esc or right click to stop")
        context.window_manager.modal_handler_add(self)
        return {"RUNNING_MODAL"}

    def paint(self):
        if len(self.points) < 2:
            return
        import gpu
        from gpu_extras.batch import batch_for_shader
        lift = self.reach * 0.004
        pts = [tuple(p + self.place + n * lift) for p, n in zip(self.points, self.normals)]
        shader = gpu.shader.from_builtin("POLYLINE_UNIFORM_COLOR")
        batch = batch_for_shader(shader, "LINE_STRIP", {"pos": pts})
        shader.bind()
        shader.uniform_float("viewportSize", gpu.state.viewport_get()[2:])
        shader.uniform_float("lineWidth", 5.0)
        shader.uniform_float("color", (1.0, 0.7, 0.1, 1.0))
        batch.draw(shader)

    def hit(self, context, event):
        from bpy_extras import view3d_utils
        region = next((r for r in context.area.regions if r.type == "WINDOW"), None)
        rv3d = context.space_data.region_3d
        xy = (event.mouse_x - region.x, event.mouse_y - region.y)
        start = np.array(view3d_utils.region_2d_to_origin_3d(region, rv3d, xy)) - self.place
        look = np.array(view3d_utils.region_2d_to_vector_3d(region, rv3d, xy))
        got = route.shoot(self.bvh, start, look, float(np.linalg.norm(start)) * 4 + self.reach * 1000)
        if got is None:
            return
        if self.points and np.linalg.norm(got[0] - self.points[-1]) < self.reach * 0.004:
            return
        self.points.append(got[0])
        self.normals.append(got[1])

    def finish(self, context):
        bpy.types.SpaceView3D.draw_handler_remove(self.handle, "WINDOW")
        context.window.cursor_modal_restore()
        context.workspace.status_text_set(None)
        if context.area:
            context.area.tag_redraw()

    def modal(self, context, event):
        if context.area is None:
            self.finish(context)
            let_go(self.ob)
            return {"CANCELLED"}
        context.area.tag_redraw()
        if event.type in {"ESC", "RIGHTMOUSE"}:
            self.finish(context)
            let_go(self.ob)
            return {"CANCELLED"}
        if event.type == "LEFTMOUSE" and event.value == "PRESS":
            self.down = True
            self.points, self.normals = [], []
            self.hit(context, event)
            return {"RUNNING_MODAL"}
        if event.type == "MOUSEMOVE" and self.down:
            self.hit(context, event)
            return {"RUNNING_MODAL"}
        if event.type == "LEFTMOUSE" and event.value == "RELEASE" and self.down:
            self.down = False
            if len(self.points) < 6:
                self.report({"WARNING"}, "That line was too short. Hold the mouse button and drag over the model")
                self.points, self.normals = [], []
                return {"RUNNING_MODAL"}
            self.finish(context)
            line = np.array(self.points) + self.place, np.array(self.normals)
            result = run(self, context, self.ob, line=line, old=self.old)
            if result == {"CANCELLED"}:
                let_go(self.ob)
            return result
        if event.type in {"MIDDLEMOUSE", "WHEELUPMOUSE", "WHEELDOWNMOUSE", "TRACKPADPAN", "TRACKPADZOOM"}:
            return {"PASS_THROUGH"}
        return {"RUNNING_MODAL"}


class OnResult:
    @classmethod
    def poll(cls, context):
        if make.result_of(context.active_object) is None:
            cls.poll_message_set("Select an object that has a zipper")
            return False
        return True


class ZIPPER_OT_animate(OnResult, bpy.types.Operator):
    bl_idname = "zipper.animate"
    bl_label = "Animate"
    bl_description = "Add keyframes that open the zipper, starting at the current frame"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        st, scene = settings(context), context.scene
        new = make.result_of(context.active_object)
        fps = scene.render.fps / scene.render.fps_base
        start = scene.frame_current
        end = start + max(2, round(st.seconds * fps))
        make.animate(new, start, end, st.back)
        if scene.frame_end < end:
            scene.frame_end = end
        scene.frame_set(start)
        self.report({"INFO"}, "Frames %d to %d. The zipper starts closed. Press Space to play" % (start, end))
        return {"FINISHED"}


class ZIPPER_OT_remove(OnResult, bpy.types.Operator):
    bl_idname = "zipper.remove"
    bl_label = "Remove Zipper"
    bl_description = "Take the zipper off and bring the original model back, exactly as it was"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        new = make.result_of(context.active_object)
        old = make.take_off(new)
        if old is None:
            self.report({"WARNING"}, "Zipper removed. The original model was no longer in this file")
            return {"FINISHED"}
        parts = make.parts_of(old)
        for ob in parts or [old]:
            bring_back(ob)
        if parts:
            mesh = old.data
            bpy.data.objects.remove(old, do_unlink=True)
            if mesh.users == 0:
                bpy.data.meshes.remove(mesh)
        select_only(context, parts[0] if parts else old)
        for ob in parts[1:]:
            ob.select_set(True)
        return {"FINISHED"}


class ZIPPER_OT_freeze(OnResult, bpy.types.Operator):
    bl_idname = "zipper.freeze"
    bl_label = "Copy as Plain Mesh"
    bl_description = "Make a normal mesh of what you see now, with teeth and slider, for exporting to other programs"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        ob = make.freeze(context, make.result_of(context.active_object))
        select_only(context, ob)
        self.report({"INFO"}, '"%s" added on the same spot' % ob.name)
        return {"FINISHED"}


class ZIPPER_PT_main(bpy.types.Panel):
    bl_label = "Zipper Anything"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Zipper"

    def draw(self, context):
        col = self.layout.column()
        st = settings(context)
        done = make.result_of(context.active_object)
        big = col.column(align=True)
        big.scale_y = 1.6
        if context.mode == "EDIT_MESH":
            big.operator("zipper.edges", icon="EDGESEL")
            col.label(text="Select a row of edges first", icon="INFO")
        elif done is not None:
            mod = nodes.modifier(done)
            nodes.draw(col, mod, "Open")
            nodes.draw(col, mod, "Spread")
            col.separator()
            row = col.row(align=True)
            row.prop(st, "seconds")
            row.prop(st, "back", toggle=True)
            sub = col.column()
            sub.scale_y = 1.4
            sub.operator("zipper.animate", icon="PLAY")
            col.separator()
            col.operator("zipper.remove", icon="LOOP_BACK")
            col.operator("zipper.freeze", icon="MESH_DATA")
        else:
            big.operator("zipper.add", icon="ADD")
            big.operator("zipper.draw", icon="GREASEPENCIL")
            if not usable(context.active_object):
                col.label(text="Click a model first", icon="INFO")


class ZIPPER_PT_look(bpy.types.Panel):
    bl_label = "Look"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Zipper"
    bl_parent_id = "ZIPPER_PT_main"

    def draw(self, context):
        lay = self.layout
        lay.use_property_split = True
        lay.use_property_decorate = False
        st = settings(context)
        done = make.result_of(context.active_object)
        col = lay.column()
        if done is None or ("uz_line" not in done and "uz_loose" not in done):
            col.prop(st, "where")
        if done is not None:
            col.prop(st, "teeth")
            col.prop(st, "slider")
            col.prop(st, "metal")
            col.prop(st, "tape_color")
            col.prop(st, "lining_color")
            row = col.row()
            row.enabled = st.inside == "COPY"
            row.prop(st, "inside_color")
            col.separator()
            col.label(text="Press Update after changing these:")
        col.prop(st, "ends")
        col.prop(st, "width")
        col.prop(st, "flare")
        col.prop(st, "zipper_size")
        col.prop(st, "inside")
        if st.inside == "OBJECT":
            col.prop(st, "inside_object")
        if done is not None:
            row = col.column()
            row.scale_y = 1.3
            row.operator("zipper.add", text="Update Zipper", icon="FILE_REFRESH")
            col.operator("zipper.draw", text="Draw Another Line", icon="GREASEPENCIL")
            return
        col.separator()
        col.prop(st, "teeth")
        col.prop(st, "slider")
        col.prop(st, "metal")
        col.prop(st, "tape_color")
        col.prop(st, "lining_color")
        row = col.row()
        row.enabled = st.inside == "COPY"
        row.prop(st, "inside_color")


CLASSES = (ZipperSettings, ZIPPER_OT_add, ZIPPER_OT_edges, ZIPPER_OT_draw, ZIPPER_OT_animate, ZIPPER_OT_remove,
           ZIPPER_OT_freeze, ZIPPER_PT_main, ZIPPER_PT_look)


def register():
    for c in CLASSES:
        bpy.utils.register_class(c)
    bpy.types.Scene.zipper_anything = PointerProperty(type=ZipperSettings)


def unregister():
    del bpy.types.Scene.zipper_anything
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
