# SPDX-License-Identifier: GPL-3.0-or-later
"""Click Together: pose two characters so that they really touch."""
import textwrap
import time

import bpy
from bpy.props import BoolProperty, EnumProperty, IntProperty, PointerProperty, StringProperty

from . import figure, poses

POSE_ITEMS = [
    ('handshake', 'Handshake', 'Both shake right hands'),
    ('highfive', 'High Five', 'Both right hands up, palms together'),
    ('handhold', 'Holding Hands', 'Side by side, hand in hand'),
    ('punch', 'Caught Punch', 'The first character punches, the second catches the fist'),
    # direct-only >
    ('hug', 'Hug (test)', 'Arms around each other. Goes wrong about half of the time'),
    ('shoulder', 'Arm on Shoulder (test)', 'Side by side. Goes wrong about half of the time'),
    # < direct-only
]
STATUS = {'progress': -1}     # percent while working, -1 when idle. Not saved in the file
HELP = 'https://dortus.com/touch/help/?utm_source=addon-extensions&utm_medium=panel'
# direct-only >
FEEDBACK = 'https://dortus.com/touch/?utm_source=addon&utm_medium=panel'
# < direct-only


def is_armature(self, obj):
    return obj.type == 'ARMATURE'


def armature_of(obj):
    if obj.type == 'ARMATURE':
        return obj
    for m in obj.modifiers:
        if m.type == 'ARMATURE' and m.object:
            return m.object
    while obj.parent:
        obj = obj.parent
        if obj.type == 'ARMATURE':
            return obj
    return None


def forget_result(self, _context):
    self.result = ''


def is_animated(obj):
    return bool(obj.animation_data and (obj.animation_data.action or obj.animation_data.nla_tracks))


class Settings(bpy.types.PropertyGroup):
    first: PointerProperty(name='First', type=bpy.types.Object, poll=is_armature,
                           description='Armature of the first character. This one stays where it is, and punches in Caught Punch')
    second: PointerProperty(name='Second', type=bpy.types.Object, poll=is_armature,
                            description='Armature of the second character. This one comes to the first')
    pose: EnumProperty(name='Pose', items=POSE_ITEMS, description='What the two characters do',
                       update=forget_result)
    variation: IntProperty(name='Variation', min=0, max=99,
                           update=forget_result,
                           description='Another number gives a slightly different outcome. Try this when it goes wrong')
    keyframe: BoolProperty(name='Keyframe if Animated', default=True,
                           description='When a character has an animation, such as a Mixamo file, store the pose as '
                                       'keyframes too. Otherwise the animation takes over again')
    result: StringProperty()
    good: BoolProperty()


class CLICKTOGETHER_OT_use_selected(bpy.types.Operator):
    bl_idname = 'click_together.use_selected'
    bl_label = 'Use Selected'
    bl_description = 'Fill in the two selected characters. The active one becomes the first'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        found = []
        active = context.active_object
        chosen = list(context.selected_objects)
        if active in chosen:
            chosen.remove(active)
            chosen.insert(0, active)
        for o in chosen:
            a = armature_of(o)
            if a and a not in found:
                found.append(a)
        if len(found) != 2:
            self.report({'ERROR'}, 'Select exactly two characters (found %d)' % len(found))
            return {'CANCELLED'}
        s = context.scene.click_together
        s.first, s.second = found
        s.result = ''
        return {'FINISHED'}


class CLICKTOGETHER_OT_swap(bpy.types.Operator):
    bl_idname = 'click_together.swap'
    bl_label = 'Swap'
    bl_description = 'Swap the first and the second character'
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        s = context.scene.click_together
        s.first, s.second = s.second, s.first
        s.result = ''
        return {'FINISHED'}


LOOK_AROUND = {'MOUSEMOVE', 'MIDDLEMOUSE', 'WHEELUPMOUSE', 'WHEELDOWNMOUSE', 'TRACKPADPAN', 'TRACKPADZOOM', 'NDOF_MOTION'}


class CLICKTOGETHER_OT_touch(bpy.types.Operator):
    bl_idname = 'click_together.touch'
    bl_label = 'Make Them Touch'
    bl_description = 'Move both characters until they touch. Replaces their current pose. Esc stops'
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        s = context.scene.click_together
        if STATUS['progress'] >= 0:
            return False
        if s.first is None or s.second is None:
            cls.poll_message_set('Select two characters and press Use Selected first')
            return False
        return True

    def work(self, context):
        """Generator with progress from 0 to 1. Changes the scene only at the very end."""
        s = self.scene.click_together
        a, b = s.first, s.second
        for o in (a, b):
            if o.name not in context.view_layer.objects:
                raise figure.RigError('%s was deleted or is in another scene' % o.name)
            if o.library or o.data.library:
                raise figure.RigError('%s is linked from another file. Make a library override or local copy' % o.name)
        if a == b:
            raise figure.RigError('Pick two different characters')
        actions = [o.animation_data.action if o.animation_data else None for o in (a, b)]
        if s.keyframe and actions[0] is not None and actions[0] == actions[1]:
            raise figure.RigError('Both characters share one animation. Give the second its own copy: click the '
                                  'number next to the action name')
        one = figure.Figure(a)
        yield .03
        two = figure.Figure(b)
        yield .06
        D = poses.Pair(one, two)
        for f in (one, two):
            for _ in f.prepare():
                yield .1
        gen = poses.solve(D, s.pose, s.variation)
        while True:
            try:
                p = next(gen)
            except StopIteration as e:
                info = e.value
                break
            yield .1 + .9 * (p or 0)
        T = poses.to_scene(D, s.pose)
        if self.scene.frame_current != self.frame:
            self.scene.frame_set(self.frame)
        before = [(pb, pb.matrix_basis.copy()) for o in (a, b) for pb in o.pose.bones]
        off = max(f.apply(T) for f in (one, two))
        if off > .02:
            for pb, m in before:
                pb.matrix_basis = m
            raise figure.RigError('Something in the rig holds the bones back, such as a constraint. '
                                  'Only plain skeletons work for now')
        info['animated'] = [f.arm.name for f in (one, two) if is_animated(f.arm)]
        if s.keyframe:
            info['still'] = all([f.keyframe(self.frame) for f in (one, two) if is_animated(f.arm)])
        self.info = info
        yield 1

    def begin(self, context):
        self.t0 = time.time()
        self.info = None
        self.scene = context.scene
        self.frame = context.scene.frame_current
        self.scene.click_together.result = ''
        self.gen = self.work(context)

    def finish(self, error=None):
        s = self.scene.click_together
        if error:
            s.good, s.result = False, error
            self.report({'ERROR'}, error)
            return {'CANCELLED'}
        i = self.info
        s.good = i['ok']
        if i['ok']:
            s.result = 'They touch (%.0f s)' % (time.time() - self.t0)
        elif i['gap'] > .015:
            s.result = 'Not quite: they do not touch everywhere. Try another Variation'
        elif i['pen'] > .02:
            s.result = 'Not quite: they still overlap in places. Try another Variation'
        else:
            s.result = 'Not quite: an elbow bends too far. Try another Variation'
        if i['animated']:
            if s.keyframe and not i['still']:
                s.result += '. Keyframes set on frame %d only' % self.frame
            elif s.keyframe:
                s.result += '. Stored in the animation too'
            else:
                s.result += '. Careful: the animation will replace this pose'
        self.report({'INFO'} if i['ok'] else {'WARNING'}, s.result)
        return {'FINISHED'}

    def execute(self, context):
        self.begin(context)
        try:
            for _ in self.gen:
                pass
        except figure.RigError as e:
            return self.finish(str(e))
        return self.finish()

    def invoke(self, context, event):
        if bpy.app.background or context.window is None:
            return self.execute(context)
        if context.screen.is_animation_playing:
            bpy.ops.screen.animation_cancel(restore_frame=False)
        self.begin(context)
        STATUS['progress'] = 0
        self.workspace = context.workspace
        self.timer = context.window_manager.event_timer_add(.01, window=context.window)
        context.window_manager.modal_handler_add(self)
        self.workspace.status_text_set('Click Together is working. Esc: stop')
        return {'RUNNING_MODAL'}

    def clean(self, context):
        STATUS['progress'] = -1
        self.gen.close()
        context.window_manager.event_timer_remove(self.timer)
        try:
            self.workspace.status_text_set(None)
        except ReferenceError:
            context.workspace.status_text_set(None)
        self.redraw(context)

    @staticmethod
    def redraw(context):
        for w in context.window_manager.windows:
            for area in w.screen.areas:
                if area.type == 'VIEW_3D':
                    area.tag_redraw()

    def modal(self, context, event):
        if event.type == 'ESC' and event.value == 'PRESS':
            self.clean(context)
            self.report({'INFO'}, 'Stopped. Nothing was changed')
            return {'CANCELLED'}
        if event.type != 'TIMER':
            return {'PASS_THROUGH'} if event.type in LOOK_AROUND else {'RUNNING_MODAL'}
        end = time.time() + .12
        try:
            if context.scene != self.scene:
                raise figure.RigError('Stopped, because another scene was opened')
            while time.time() < end:
                STATUS['progress'] = int(100 * next(self.gen))
        except StopIteration:
            self.clean(context)
            return self.finish()
        except figure.RigError as e:
            self.clean(context)
            return self.finish(str(e))
        except ReferenceError:      # undone or removed under our hands, from another window
            self.clean(context)
            self.report({'WARNING'}, 'Stopped, because the scene was changed')
            return {'CANCELLED'}
        except Exception:
            self.clean(context)
            raise
        self.redraw(context)
        return {'RUNNING_MODAL'}

    def cancel(self, context):
        self.clean(context)


class CLICKTOGETHER_PT_panel(bpy.types.Panel):
    bl_label = 'Click Together'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Click Together'

    def draw(self, context):
        s = context.scene.click_together
        col = self.layout.column()
        busy = STATUS['progress'] >= 0
        body = col.column()
        body.enabled = not busy
        body.operator('click_together.use_selected', icon='RESTRICT_SELECT_OFF')
        body.prop(s, 'first')
        body.prop(s, 'second')
        body.operator('click_together.swap', icon='ARROW_LEFTRIGHT')
        body.separator()
        body.prop(s, 'pose')
        body.prop(s, 'variation')
        body.prop(s, 'keyframe')
        col.separator()
        if busy:
            col.progress(factor=STATUS['progress'] / 100, text='Working: %d%%' % STATUS['progress'])
            col.label(text='Press Esc to stop')
        else:
            row = col.row()
            row.scale_y = 1.5
            row.operator('click_together.touch', icon='CONSTRAINT')
        if s.result and not busy:
            box = col.box().column(align=True)
            width = max(16, int(context.region.width / context.preferences.system.ui_scale / 7.5) - 6)
            for k, line in enumerate(textwrap.wrap(s.result, width)):
                box.label(text=line, icon=('CHECKMARK' if s.good else 'ERROR') if k == 0 else 'BLANK1')
        col.separator()
        # direct-only >
        col.label(text='Free early version')
        col.operator('wm.url_open', text='Tell Us What You Miss', icon='URL').url = FEEDBACK
        # < direct-only
        col.operator('wm.url_open', text='Help and Problems (opens browser)', icon='URL').url = HELP


CLASSES = (Settings, CLICKTOGETHER_OT_use_selected, CLICKTOGETHER_OT_swap, CLICKTOGETHER_OT_touch,
           CLICKTOGETHER_PT_panel)


def register():
    for c in CLASSES:
        bpy.utils.register_class(c)
    bpy.types.Scene.click_together = PointerProperty(type=Settings)
    STATUS['progress'] = -1


def unregister():
    del bpy.types.Scene.click_together
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
