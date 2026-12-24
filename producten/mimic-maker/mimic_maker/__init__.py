# SPDX-License-Identifier: GPL-3.0-or-later
"""Turn your props into biting monsters, rigged and animated."""
import json
import os
import random
import bpy
from bpy.props import (BoolProperty, CollectionProperty, EnumProperty, FloatProperty, IntProperty, PointerProperty, StringProperty)
from . import build, clips, export
from .naam import NAME

SOURCES = {'MESH', 'CURVE', 'SURFACE', 'FONT', 'META'}
HEAVY = 60_000                            # from here a rebuild takes seconds, so not while dragging
_quiet = False


# ---------------------------------------------------------------- helpers
def rig_of(ob):
    """The mimic this object belongs to, or None."""
    while ob:
        if ob.type == 'ARMATURE' and ob.get('mimic'):
            return ob
        ob = ob.parent
    return None


def changed(self, context):
    """A slider moved: rebuild the selected mimic a moment later."""
    rig = rig_of(context.object)
    if _quiet or not self.live or not rig or rig.get('mimic_faces', 0) > HEAVY:
        return
    if bpy.app.timers.is_registered(_later):
        bpy.app.timers.unregister(_later)
    bpy.app.timers.register(_later, first_interval=.12)


def _later():
    try:
        if bpy.context.mode == 'OBJECT' and rig_of(bpy.context.object):
            bpy.ops.mimic.rebuild('EXEC_DEFAULT')
    except RuntimeError:
        pass                              # the message is already on screen
    return None


KEYS = ('front', 'auto_height', 'height', 'smile', 'lips', 'mouth_depth', 'opening', 'teeth', 'tooth_size', 'tooth_count',
        'tongue', 'tongue_size', 'eyes', 'eye_size', 'pupil', 'style', 'seed', 'detail')


class MimicSettings(bpy.types.PropertyGroup):
    front: EnumProperty(name="Front", update=changed, description="The side of the prop that gets the face", items=[
        ('-Y', "Front (-Y)", "The side you see in Front view (numpad 1)"), ('+Y', "Back (+Y)", "The side you see in Back view"),
        ('-X', "Left (-X)", "The side you see in Left view"), ('+X', "Right (+X)", "The side you see in Right view")])
    auto_height: BoolProperty(name="Find the Best Spot", default=True, update=changed, description="Look for a height with room for a big mouth")
    height: FloatProperty(name="Mouth Height", default=.55, min=.08, max=.92, subtype='FACTOR', update=changed, description="Where the prop splits, from bottom to top")
    smile: FloatProperty(name="Smile", default=.5, min=-1, max=1, update=changed, description="Corners of the mouth up or down")
    lips: FloatProperty(name="Lips", default=1, min=.3, max=2.5, update=changed, description="How thick the gums are")
    mouth_depth: FloatProperty(name="Depth", default=1, min=0, max=2, update=changed, description="How deep the inside of the mouth goes")
    opening: FloatProperty(name="Opening", default=1, min=.4, max=1.8, update=changed, description="How far the mouth hangs open")
    teeth: EnumProperty(name="Teeth", default='FANGS', update=changed, items=[
        ('FANGS', "Fangs", "Uneven, with long corner teeth"), ('SHARK', "Shark", "Wide triangles, close together"), ('NEEDLE', "Needles", "Many thin ones"),
        ('BLUNT', "Blunt", "Square teeth, funny instead of scary"), ('NONE', "None", "Only gums")])
    tooth_size: FloatProperty(name="Size", default=1, min=.3, max=2, update=changed, description="Length and width of the teeth")
    tooth_count: FloatProperty(name="Amount", default=1, min=.4, max=2, update=changed, description="More or fewer teeth")
    tongue: BoolProperty(name="Tongue", default=True, update=changed, description="Add a tongue with its own bones")
    tongue_size: FloatProperty(name="Length", default=1, min=.4, max=2, update=changed, description="How far the tongue hangs out")
    eyes: IntProperty(name="Eyes", default=2, min=0, max=12, update=changed, description="How many eyes")
    eye_size: FloatProperty(name="Size", default=1, min=.4, max=2, update=changed, description="Size of the eyes")
    pupil: EnumProperty(name="Pupil", default='SLIT', update=changed, items=[('SLIT', "Slit", "Like a cat"), ('ROUND', "Round", "Like a person"), ('GOAT', "Goat", "A lying bar")])
    style: EnumProperty(name="Colors", default='FLESH', update=changed, items=[
        ('FLESH', "Flesh", "Red gums, yellow eyes"), ('VENOM', "Venom", "Green gums, red eyes"), ('VOID', "Void", "Purple gums, bright blue eyes"),
        ('CANDY', "Candy", "Pink and cheerful"), ('UNDEAD', "Undead", "Grey gums, green eyes")])
    seed: IntProperty(name="Variation", default=1, min=0, update=changed, description="Another number gives other teeth and extra eyes")
    detail: EnumProperty(name="Detail", default='MEDIUM', update=changed, description="How fine the new parts are", items=[
        ('LOW', "Low", "For phones, or a room full of mimics"), ('MEDIUM', "Medium", "For most games"), ('HIGH', "High", "For close-ups and film")])
    live: BoolProperty(name="Update While I Drag", default=True, description="Rebuild the selected mimic when you change a setting. Changes you made to the mimic by hand are lost")
    together: BoolProperty(name="Selection Is One Prop", default=False, description="On: all selected parts become one mimic. Off: every selected object becomes its own mimic")
    attached: BoolProperty(name="Include Attached Parts", default=True, description="A lid, door or drawer that is parented to the prop comes along, also when you did not click it")
    folder: StringProperty(name="Folder", subtype='DIR_PATH', default='', description="Where the files go. Empty: next to your Blender file, or in Downloads if you did not save it yet")
    mix: BoolProperty(name="Each One Different", default=True, description="Every mimic gets its own teeth, eyes and colors. Off: they all get the look you set below")
    shown: StringProperty(options={'HIDDEN'})     # the mimic the sliders belong to, and how they stood
    was: StringProperty(options={'HIDDEN'})
    kind: EnumProperty(name="File", items=[('GLB', "GLB", "For Godot, web and most engines"), ('FBX', "FBX", "For Unity and Unreal")])


class MimicSource(bpy.types.PropertyGroup):
    ob: PointerProperty(type=bpy.types.Object)


def look(s):
    return {k: getattr(s, k) for k in KEYS}


def mark(rig, s):
    s.shown, s.was = rig.get('mimic_id', ''), json.dumps(look(s))


def follow(context):
    """The sliders still stood on another mimic: take over the look of this one, and change only what was just dragged."""
    global _quiet
    s, rig = context.scene.mimic, rig_of(context.object)
    if not s.was or s.shown in {'*', rig.get('mimic_id')}:       # *: picked up with the eyedropper, for any mimic
        return
    was = json.loads(s.was)
    new = {k: v for k, v in look(s).items() if v != was.get(k)}
    restore(rig, s)
    _quiet = True
    try:
        for k, v in new.items():
            setattr(s, k, v)
    finally:
        _quiet = False


def shake(s, r, style=None):
    """Other teeth, eyes and colors."""
    global _quiet
    _quiet = True
    try:
        s.teeth = r.choice(['FANGS', 'FANGS', 'SHARK', 'NEEDLE', 'BLUNT'])
        s.pupil = r.choice(['SLIT', 'SLIT', 'ROUND', 'GOAT'])
        s.style = style or r.choice(list(build.STYLES))
        s.eyes = r.choice([1, 2, 2, 2, 3, 4, 6, 9])
        s.eye_size, s.tooth_size, s.tooth_count = r.uniform(.8, 1.3), r.uniform(.7, 1.4), r.uniform(.75, 1.3)
        s.smile, s.tongue_size, s.lips = r.uniform(-.4, 1), r.uniform(.6, 1.5), r.uniform(.7, 1.4)
        s.seed = r.randrange(10000)
    finally:
        _quiet = False


def store(rig, s, sources):
    rig['mimic_settings'] = look(s)
    mark(rig, s)
    rig.mimic_sources.clear()
    for o in sources:
        rig.mimic_sources.add().ob = o


def restore(rig, s):
    global _quiet
    _quiet = True
    try:
        for k, v in dict(rig.get('mimic_settings', {})).items():
            if k in KEYS:
                setattr(s, k, bool(v) if k in {'auto_height', 'tongue'} else v)
    finally:
        _quiet = False
    mark(rig, s)


def families(context, obs):
    """Split a selection into props. Meshes that are parented to each other are one prop."""
    def top(o):
        while o.parent and o.parent.type in SOURCES and usable(context, o.parent):
            o = o.parent
        return o
    out = {}
    for o in obs:
        out.setdefault(top(o), []).append(o)
    jobs = []
    for t, picked in out.items():
        rest = [c for c in t.children_recursive if c.type in SOURCES and usable(context, c) and top(c) == t]
        jobs.append([t] + rest)
    return jobs


def usable(context, o):
    return o.name in context.view_layer.objects and o.visible_get() and not rig_of(o)


def export_folder(s):
    if s.folder.strip():
        return bpy.path.abspath(s.folder) if bpy.data.filepath or not s.folder.startswith('//') else ''
    if bpy.data.filepath:
        return os.path.dirname(bpy.data.filepath)
    home = os.path.expanduser('~')
    down = os.path.join(home, 'Downloads')
    return down if os.path.isdir(down) else home


def object_mode(context):
    if context.object and context.object.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def purge(rig):
    """Take away one mimic: only things this add-on made."""
    for a in list(clips.of_rig(rig).values()):
        bpy.data.actions.remove(a)
    meshes = [c for c in rig.children if c.type == 'MESH' and c.name == rig.get('mimic_mesh')]
    colls = [c for c in rig.users_collection]
    arm = rig.data
    for c in meshes:
        me = c.data
        bpy.data.objects.remove(c)
        if not me.users:
            bpy.data.meshes.remove(me)
    bpy.data.objects.remove(rig)
    if not arm.users:
        bpy.data.armatures.remove(arm)
    for c in colls:
        if c.get('mimic') and not c.all_objects and not c.children:
            bpy.data.collections.remove(c)


def names(rig):
    return rig.name, {c: a.name for c, a in clips.of_rig(rig).items()}


def rename(rig, was):
    """A rebuilt mimic keeps its name, so the file for your game keeps its name too."""
    name, acts = was
    rig.name = rig.data.name = name
    for c in rig.children:
        if c.type == 'MESH' and c.name == rig.get('mimic_mesh'):
            c.name = name + ' Mesh'
            c.data.name = name
            rig['mimic_mesh'] = c.name
    for c in rig.users_collection:
        if c.get('mimic'):
            c.name = name
    for c, a in clips.of_rig(rig).items():
        a.name = acts.get(c, a.name)


def select(context, rigs):
    for o in context.selected_objects:
        o.select_set(False)
    for r in rigs:
        r.select_set(True)
    if rigs:
        context.view_layer.objects.active = rigs[-1]


# ---------------------------------------------------------------- buttons
class MIMIC_OT_make(bpy.types.Operator):
    """Turn the selected props into mimics. The originals are kept, only hidden"""
    bl_idname = 'mimic.make'
    bl_label = "Make Mimic"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return any(o.type in SOURCES and not rig_of(o) for o in context.selected_objects)

    def execute(self, context):
        s = context.scene.mimic
        object_mode(context)
        obs = [o for o in context.selected_objects if o.type in SOURCES and not rig_of(o)]
        jobs = [obs] if s.together else families(context, obs) if s.attached else [[o] for o in obs]
        made, bad, weak = [], [], []
        wm = context.window_manager
        mix, r, styles = s.mix and len(jobs) > 1, random.Random(), []
        wm.progress_begin(0, len(jobs))
        for i, job in enumerate(jobs):
            wm.progress_update(i)
            act = context.active_object if context.active_object in job else job[0]
            if mix:
                if not styles:                  # all colors come by before one comes back
                    styles = r.sample(list(build.STYLES), len(build.STYLES))
                shake(s, r, styles.pop())
            try:
                rig, info = build.make_mimic(context, job, s, act.name)
            except build.MimicError as e:
                bad.append((act.name, str(e)))
                continue
            store(rig, s, job)
            if info['weak']:
                weak.append(act.name)
            for o in job:
                o.hide_set(True)
                o.hide_render = True
            made.append(rig)
        wm.progress_end()
        if made:
            select(context, made)
        else:
            select(context, obs)
        if bad:
            more = f" (and {len(bad) - 1} more)" if len(bad) > 1 else ""
            self.report({'WARNING'}, f"{bad[0][0]}: {bad[0][1]}{more}. Made {len(made)}")
        elif weak:
            self.report({'WARNING'}, f"{weak[0]} is thin, so the mouth is small. Try another Mouth Height or Front")
        else:
            self.report({'INFO'}, f"Made {len(made)} mimic{'s' if len(made) != 1 else ''}. Press Space to see it move")
        return {'FINISHED'} if made else {'CANCELLED'}


class MIMIC_OT_rebuild(bpy.types.Operator):
    """Build this mimic again with the settings above. It keeps its place"""
    bl_idname = 'mimic.rebuild'
    bl_label = "Rebuild"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return rig_of(context.object) is not None

    def execute(self, context):
        object_mode(context)
        s = context.scene.mimic
        rig = rig_of(context.object)
        src = [q.ob for q in rig.mimic_sources if q.ob and q.ob.name in context.view_layer.objects]
        if not src or len(src) < len(rig.mimic_sources):
            self.report({'ERROR'}, "The original prop is gone, so this mimic can't be rebuilt. It still works as it is")
            return {'CANCELLED'}
        follow(context)
        clip = (rig.animation_data.action or {}).get('mimic_clip', 'Idle') if rig.animation_data else 'Idle'
        frame = context.scene.frame_current
        place, moved = rig.matrix_world.copy(), tuple(rig.get('mimic_place', ()))
        name = rig.get('mimic_name', src[0].name)
        hidden = [(o, o.hide_get(), o.hide_viewport) for o in src]
        for o in src:
            o.hide_viewport = False
            o.hide_set(False)
        context.view_layer.update()
        try:
            new, info = build.make_mimic(context, src, s, name)
        except build.MimicError as e:
            self.report({'WARNING'}, str(e))
            select(context, [rig])
            return {'CANCELLED'}
        finally:
            for o, h, v in hidden:
                o.hide_viewport = v
                o.hide_set(h)
        if moved and max(abs(a - b) for a, b in zip(moved, [x for r in place for x in r])) > 1e-6:
            fresh = new.matrix_world.copy()
            old = build.Matrix([moved[i * 4:i * 4 + 4] for i in range(4)])
            new.matrix_world = place @ old.inverted() @ fresh
        store(new, s, src)
        was = names(rig)
        purge(rig)
        rename(new, was)
        a = clips.of_rig(new)
        clips.show(context, new, a.get(clip) or a['Idle'])
        if frame <= context.scene.frame_preview_end:
            context.scene.frame_set(frame)
        select(context, [new])
        return {'FINISHED'}


class MIMIC_OT_random(bpy.types.Operator):
    """Surprise me: other teeth, eyes and colors"""
    bl_idname = 'mimic.random'
    bl_label = "Surprise Me"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        s = context.scene.mimic
        if rig_of(context.object):
            follow(context)
        shake(s, random.Random())
        if rig_of(context.object):
            return bpy.ops.mimic.rebuild('EXEC_DEFAULT')
        return {'FINISHED'}


class MIMIC_OT_play(bpy.types.Operator):
    """Show this clip in the viewport"""
    bl_idname = 'mimic.play'
    bl_label = "Play Clip"
    bl_options = {'REGISTER', 'UNDO'}
    clip: StringProperty()

    @classmethod
    def poll(cls, context):
        return rig_of(context.object) is not None

    def execute(self, context):
        rigs = {rig_of(o) for o in context.selected_objects + [context.object]} - {None}
        for rig in rigs:
            a = clips.of_rig(rig).get(self.clip)
            if a:
                clips.show(context, rig, a)
        if context.screen and not context.screen.is_animation_playing:
            bpy.ops.screen.animation_play()
        return {'FINISHED'}


class MIMIC_OT_back(bpy.types.Operator):
    """Take the mimic away and show the original prop again"""
    bl_idname = 'mimic.back'
    bl_label = "Back to the Prop"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return rig_of(context.object) is not None

    def execute(self, context):
        object_mode(context)
        rigs = {rig_of(o) for o in context.selected_objects + [context.object]} - {None}
        back = []
        for rig in rigs:
            src = [q.ob for q in rig.mimic_sources if q.ob and q.ob.name in context.view_layer.objects]
            if not src:
                self.report({'ERROR'}, f"The original of {rig.name} is gone, so the mimic stays")
                continue
            for o in src:
                o.hide_set(False)
                o.hide_render = False
            back += src
            purge(rig)
        select(context, back)
        return {'FINISHED'} if back else {'CANCELLED'}


class MIMIC_OT_export(bpy.types.Operator):
    """Save every selected mimic as its own file, with bones and all clips"""
    bl_idname = 'mimic.export'
    bl_label = "Export Selected Mimics"

    @classmethod
    def poll(cls, context):
        return rig_of(context.object) is not None

    def execute(self, context):
        object_mode(context)
        s = context.scene.mimic
        folder = export_folder(s)
        if not folder:
            self.report({'ERROR'}, "Save your Blender file first, or pick a folder")
            return {'CANCELLED'}
        if not os.path.isdir(folder):
            self.report({'ERROR'}, "That folder does not exist. Pick another one")
            return {'CANCELLED'}
        rigs = sorted({rig_of(o) for o in context.selected_objects + [context.object]} - {None}, key=lambda r: r.name)
        done = []
        for r in rigs:
            try:
                done.append(export.export(context, r, folder, s.kind))
            except (ValueError, RuntimeError, OSError) as e:
                self.report({'ERROR'}, f"{r.name}: {str(e).strip().splitlines()[-1]}")
                return {'CANCELLED'}
        self.report({'INFO'}, f"Saved {len(done)} file{'s' if len(done) != 1 else ''} in {folder}")
        return {'FINISHED'}


class MIMIC_OT_load(bpy.types.Operator):
    """Copy the look of this mimic to the panel. Then click another mimic and press the cube to give it the same look"""
    bl_idname = 'mimic.load'
    bl_label = "Read Settings From This Mimic"

    @classmethod
    def poll(cls, context):
        r = rig_of(context.object)
        return r is not None and 'mimic_settings' in r

    def execute(self, context):
        restore(rig_of(context.object), context.scene.mimic)
        context.scene.mimic.shown = '*'
        return {'FINISHED'}


# ---------------------------------------------------------------- panel
class Side:
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Mimic'


class MIMIC_PT_main(Side, bpy.types.Panel):
    bl_label = NAME

    def draw(self, context):
        L, s = self.layout, context.scene.mimic
        rig = rig_of(context.object)
        if rig:
            L.label(text=f"{rig.name}: {rig.get('mimic_tris', 0):,} triangles", icon='ARMATURE_DATA')
            row = L.row(align=True)
            row.scale_y = 1.5
            row.operator('mimic.random', icon='FILE_REFRESH')
            row.operator('mimic.rebuild', text="", icon='MOD_REMESH')
            row.operator('mimic.back', text="", icon='LOOP_BACK')
            if rig.get('mimic_faces', 0) > HEAVY:
                L.label(text="Big model: press the cube to rebuild", icon='INFO')
            else:
                L.prop(s, 'live')
        else:
            obs = [o for o in context.selected_objects if o.type in SOURCES and not rig_of(o)]
            n = len(families(context, obs)) if s.attached else len(obs)
            if not n:
                L.label(text="1. Click a prop, like a chest", icon='RESTRICT_SELECT_OFF')
            col = L.column()
            col.scale_y = 1.8
            col.operator('mimic.make', text="Make Mimic" if n < 2 or s.together else f"Make {n} Mimics", icon='GHOST_ENABLED')
            if len(obs) > 1:
                L.prop(s, 'together')
            if n > 1 and not s.together:
                L.prop(s, 'mix')
            if not s.together and any(o.parent or o.children for o in obs):
                L.prop(s, 'attached')
        L.prop(s, 'front')


class MIMIC_PT_look(Side, bpy.types.Panel):
    bl_label = "Look"
    bl_parent_id = 'MIMIC_PT_main'

    def draw(self, context):
        L, s = self.layout, context.scene.mimic
        L.use_property_split = True
        L.use_property_decorate = False
        L.prop(s, 'style')
        L.prop(s, 'seed')
        L.prop(s, 'detail')
        c = L.column(heading="Mouth", align=True)
        c.prop(s, 'auto_height')
        r = c.row()
        r.enabled = not s.auto_height
        r.prop(s, 'height')
        c.prop(s, 'opening')
        c.prop(s, 'smile')
        c.prop(s, 'lips')
        c.prop(s, 'mouth_depth')
        c = L.column(align=True)
        c.prop(s, 'teeth')
        if s.teeth != 'NONE':
            c.prop(s, 'tooth_size')
            c.prop(s, 'tooth_count')
        c = L.column(align=True)
        c.prop(s, 'eyes')
        if s.eyes:
            c.prop(s, 'eye_size')
            c.prop(s, 'pupil')
        c = L.column(align=True)
        c.prop(s, 'tongue')
        if s.tongue:
            c.prop(s, 'tongue_size')
        if rig_of(context.object):
            L.operator('mimic.load', icon='EYEDROPPER')


class MIMIC_PT_clips(Side, bpy.types.Panel):
    bl_label = "Clips"
    bl_parent_id = 'MIMIC_PT_main'

    @classmethod
    def poll(cls, context):
        return rig_of(context.object) is not None

    def draw(self, context):
        rig = rig_of(context.object)
        now = rig.animation_data.action.get('mimic_clip') if rig.animation_data and rig.animation_data.action else ''
        g = self.layout.grid_flow(columns=2, align=True, row_major=True, even_columns=True)
        for c, _, loop in clips.CLIPS:
            g.operator('mimic.play', text=c, depress=c == now, icon='FILE_REFRESH' if loop else 'PLAY').clip = c


class MIMIC_PT_export(Side, bpy.types.Panel):
    bl_label = "To Your Game"
    bl_parent_id = 'MIMIC_PT_main'

    @classmethod
    def poll(cls, context):
        return rig_of(context.object) is not None

    def draw(self, context):
        L, s = self.layout, context.scene.mimic
        L.row().prop(s, 'kind', expand=True)
        L.prop(s, 'folder', text="", placeholder="Next to your file" if bpy.data.filepath else "Downloads folder")
        L.operator('mimic.export', icon='EXPORT')


CLASSES = (MimicSettings, MimicSource, MIMIC_OT_make, MIMIC_OT_rebuild, MIMIC_OT_random, MIMIC_OT_play, MIMIC_OT_back, MIMIC_OT_export,
           MIMIC_OT_load, MIMIC_PT_main, MIMIC_PT_look, MIMIC_PT_clips, MIMIC_PT_export)


def register():
    for c in CLASSES:
        bpy.utils.register_class(c)
    bpy.types.Scene.mimic = PointerProperty(type=MimicSettings)
    bpy.types.Object.mimic_sources = CollectionProperty(type=MimicSource)


def unregister():
    if bpy.app.timers.is_registered(_later):
        bpy.app.timers.unregister(_later)
    del bpy.types.Object.mimic_sources
    del bpy.types.Scene.mimic
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
