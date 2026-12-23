# SPDX-License-Identifier: GPL-3.0-or-later
"""One file per mimic with the mesh, the bones and all clips."""
import os
import re
import bpy
from mathutils import Matrix
from . import clips


def safe(name):
    return re.sub(r'[^\w\-]+', '_', name).strip('_') or 'mimic'


def export(context, rig, folder, kind):
    """kind: GLB or FBX. Returns the path."""
    acts = clips.of_rig(rig)
    if not acts:
        raise ValueError("This mimic has no clips left. Rebuild it first")
    path = os.path.join(folder, safe(rig.name) + '.' + kind.lower())
    meshes = [o for o in rig.children if o.type == 'MESH']
    vl = context.view_layer
    was_sel, was_act = list(context.selected_objects), vl.objects.active
    was_hidden = [(o, o.hide_get()) for o in [rig] + meshes]
    ad = rig.animation_data
    was_action, was_mat, frame = ad.action, rig.matrix_world.copy(), context.scene.frame_current
    preview = context.scene.use_preview_range
    rng = (context.scene.frame_start, context.scene.frame_end)
    tracks = []
    try:
        ad.action = None
        context.scene.use_preview_range = False
        context.scene.frame_start, context.scene.frame_end = 0, int(max(a.frame_end for a in acts.values()))
        for clip, _, _ in clips.CLIPS:
            if clip not in acts:
                continue
            a = acts[clip]
            t = ad.nla_tracks.new()
            t.name = clip
            st = t.strips.new(clip, 0, a)
            st.name = clip
            if hasattr(st, 'action_slot') and len(a.slots):
                st.action_slot = a.slots[0]
            st.action_frame_start, st.action_frame_end = 0, a.frame_end
            tracks.append(t)
        for o, _ in was_hidden:
            o.hide_set(False)
        bpy.ops.object.select_all(action='DESELECT')
        for o in [rig] + meshes:
            o.select_set(True)
        vl.objects.active = rig
        # in the file every mimic stands on the zero point and looks the same way, that is what a game wants
        rig.matrix_world = Matrix.Diagonal((*rig.matrix_world.to_scale(), 1))
        vl.update()
        if kind == 'GLB':
            bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_animations=True,
                                      export_animation_mode='NLA_TRACKS', export_force_sampling=True, export_yup=True,
                                      export_def_bones=False, export_extras=False, export_optimize_animation_size=False)
        else:
            bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False,
                                     bake_anim=True, bake_anim_use_nla_strips=True, bake_anim_use_all_actions=False,
                                     bake_anim_simplify_factor=0, bake_anim_force_startend_keying=True, path_mode='COPY', embed_textures=True,
                                     mesh_smooth_type='FACE', use_armature_deform_only=False)
    finally:
        for t in tracks:
            ad.nla_tracks.remove(t)
        ad.action = was_action
        if was_action and hasattr(was_action, 'slots') and len(was_action.slots):
            ad.action_slot = was_action.slots[0]
        rig.matrix_world = was_mat
        for o, h in was_hidden:
            o.hide_set(h)
        for o in context.selected_objects:
            o.select_set(False)
        for o in was_sel:
            try:
                o.select_set(True)
            except (ReferenceError, RuntimeError):
                pass
        vl.objects.active = was_act
        context.scene.use_preview_range = preview
        context.scene.frame_start, context.scene.frame_end = rng
        context.scene.frame_set(frame)
    return path
