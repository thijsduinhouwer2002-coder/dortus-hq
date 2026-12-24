# SPDX-License-Identifier: GPL-3.0-or-later
"""One file per mimic with the mesh, the bones and all clips."""
import os
import re
import bpy
import numpy as np
from mathutils import Matrix
from . import clips


def safe(name):
    return re.sub(r'[^\w\-]+', '_', name).strip('_') or 'mimic'


def one_material(me, name):
    """All flesh, teeth and eyes in one material with a small picture of flat colors, so a game draws them in one go.
    Changes this mesh. Returns what to throw away afterwards."""
    ids = []
    for i, mt in enumerate(me.materials):
        if mt and mt.get('mimic') and mt.node_tree:
            b = next((n for n in mt.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
            if b and not b.inputs['Base Color'].is_linked:      # your own texture on it: stays a material of its own
                ids.append((i, b))
    if len(ids) < 2:
        return []
    W, cols = 64, 4
    rows = -(-len(ids) // cols)
    color, glow = np.zeros((W, W, 4), np.float32), np.zeros((W, W, 4), np.float32)
    color[..., 3] = glow[..., 3] = 1
    spot, dw, dh = {}, W // cols, W // rows
    for k, (i, b) in enumerate(ids):
        x, y = k % cols, k // cols
        rgb = np.array(b.inputs['Base Color'].default_value[:3])
        gl = np.array(b.inputs['Emission Color'].default_value[:3]) * b.inputs['Emission Strength'].default_value
        color[y * dh:(y + 1) * dh, x * dw:(x + 1) * dw, :3] = srgb(rgb)
        glow[y * dh:(y + 1) * dh, x * dw:(x + 1) * dw, :3] = srgb(gl)
        spot[i] = ((x + .5) * dw / W, (y + .5) * dh / W)
    mt = bpy.data.materials.new(name + ' Flesh')
    if mt.node_tree is None:
        mt.use_nodes = True
    nt = mt.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = .3
    trash = [mt]
    for px, sock, tail in ((color, 'Base Color', 'color'), (glow, 'Emission Color', 'glow')):
        if tail == 'glow' and glow[..., :3].max() == 0:
            continue
        im = bpy.data.images.new(f'{safe(name)}_{tail}', W, W)
        im.pixels.foreach_set(px.ravel())
        im.update()
        im.pack()
        t = nt.nodes.new('ShaderNodeTexImage')
        t.image = im
        nt.links.new(t.outputs['Color'], b.inputs[sock])
        trash.append(im)
        if tail == 'glow':
            b.inputs['Emission Strength'].default_value = 1
    uv = me.uv_layers.active or me.uv_layers.new(name='UVMap')
    n = len(me.polygons)
    mi, tot = np.empty(n, np.int32), np.empty(n, np.int32)
    me.polygons.foreach_get('material_index', mi)
    me.polygons.foreach_get('loop_total', tot)
    co = np.empty(len(me.loops) * 2, np.float32)
    uv.data.foreach_get('uv', co)
    co = co.reshape(-1, 2)
    lm = np.repeat(mi, tot)
    for i, p in spot.items():
        co[lm == i] = p
    uv.data.foreach_set('uv', co.ravel())
    first = ids[0][0]
    mi[np.isin(mi, list(spot))] = first
    me.materials[first] = mt
    # leave only the materials that are in use
    used = sorted(set(mi.tolist()))
    keep = [me.materials[i] for i in used]
    me.materials.clear()
    for k in keep:
        me.materials.append(k)
    me.polygons.foreach_set('material_index', np.searchsorted(used, mi).astype(np.int32))
    me.update()
    return trash


def srgb(c):
    c = np.clip(c, 0, 1)
    return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)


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
    tracks, trash, named = [], [], []
    own = [(o, o.data) for o in meshes]
    try:
        for o, me in own:
            o.data = me.copy()
            trash += [o.data] + one_material(o.data, rig.name)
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
            # Blender 4.x names a packed picture after its path. No path means that all pictures get the same name
            for im in {n.image for o in meshes for m in o.data.materials if m and m.node_tree
                       for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image}:
                if im.packed_file and not im.filepath_raw:
                    named.append(im)
                    im.filepath_raw = f'//{safe(rig.name)}_{len(named)}_{safe(im.name)}.png'
            bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False,
                                     bake_anim=True, bake_anim_use_nla_strips=True, bake_anim_use_all_actions=False,
                                     bake_anim_simplify_factor=0, bake_anim_force_startend_keying=True, path_mode='COPY', embed_textures=True,
                                     mesh_smooth_type='FACE', use_armature_deform_only=False)
    finally:
        for im in named:
            im.filepath_raw = ''
        for o, me in own:
            o.data = me
        for t in trash:
            {bpy.types.Mesh: bpy.data.meshes, bpy.types.Material: bpy.data.materials, bpy.types.Image: bpy.data.images}[type(t)].remove(t)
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
