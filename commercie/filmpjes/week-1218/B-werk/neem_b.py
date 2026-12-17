"""Echte Blender-vensteropname voor reeks B (week 18 dec 2026), naar het voorbeeld van Codex' neem_neck_op.py.

blender --factory-startup --python neem_b.py -- <B1..B7> <werkmap> [proef]
Leest <werkmap>/tijdlijn.json (start en duur per zin, uit maak_b.py stem) en zet per beeld de scène in de stand van
dat moment: kijkrichting, selectie, modus en de echte operator (schalen, scheiden, origin, export, dikte, pose).
Beelden: <werkmap>/beelden/b0000.png ... (venster 586 x 1042, zoals de gekeurde Codex-opnames).
"""
import ctypes
import glob
import json
import math
import os
import struct
import sys
from ctypes import wintypes
from pathlib import Path

import bpy
import bmesh
from mathutils import Euler, Vector

args = sys.argv[sys.argv.index('--') + 1:]
NAAM, WERK = args[0], Path(args[1])
PROEF = len(args) > 2
UIT = WERK / ('proef' if PROEF else 'beelden')
UIT.mkdir(parents=True, exist_ok=True)
TL = json.loads((WERK / 'tijdlijn.json').read_text())
STARTS = [s['start'] for s in TL['stukken']]
LENGTE = TL['lengte']
FPS = 30
if PROEF:
    momenten = [s + 0.15 for s in STARTS] + [s + s2 * 0.0 for s, s2 in []]
    momenten = sorted(set([round(s + f * (e - s), 3) for s, e in zip(STARTS, STARTS[1:] + [LENGTE]) for f in (0.1, 0.9)]))
else:
    momenten = [i / FPS for i in range(int(LENGTE * FPS))]

HQ = Path(__file__).resolve().parents[4]
KNIGHT = HQ / 'commercie/filmpjes/monsters/blends/Knight.blend'
KIT = Path('C:/Users/thijs/dortus-lokaal/printkit-d-30cm-2026-12-16')
EXT = Path('C:/Users/thijs/dortus-lokaal/week-1218/b/ext')

sc = bpy.context.scene
prefs = bpy.context.preferences
prefs.view.ui_scale = 0.9
prefs.view.show_splash = False
prefs.system.viewport_aa = '16'
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
state = {'fase': 0, 'n': 0, 'gedaan': set()}
W, H = 586, 1042


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def stuk(t):
    i = 0
    for k, s in enumerate(STARTS):
        if t >= s:
            i = k
    e = STARTS[i + 1] if i + 1 < len(STARTS) else LENGTE
    return i, (t - STARTS[i]) / max(1e-6, e - STARTS[i])


def eenmalig(sleutel):
    if sleutel in state['gedaan']:
        return False
    state['gedaan'].add(sleutel)
    return True


def kies(objs, actief=None):
    for o in bpy.context.view_layer.objects:
        o.select_set(o in objs)
    bpy.context.view_layer.objects.active = actief


def mm():
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 0.001
    sc.unit_settings.length_unit = 'MILLIMETERS'


def knight_los():
    """Knight (Quaternius, CC0) als losse mesh in rusthouding, transformaties toegepast: staat rechtop, voeten op 0."""
    with bpy.data.libraries.load(str(KNIGHT)) as (src, dst):
        dst.objects = list(src.objects)
    for o in dst.objects:
        sc.collection.objects.link(o)
    k = bpy.data.objects['Knight']
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(k.evaluated_get(dg))
    me.transform(k.matrix_world)
    for o in list(dst.objects):
        bpy.data.objects.remove(o)
    z0 = min(v.co.z for v in me.vertices)
    cx = sum(v.co.x for v in me.vertices) / len(me.vertices)
    cy = sum(v.co.y for v in me.vertices) / len(me.vertices)
    for v in me.vertices:
        v.co -= Vector((cx, cy, z0))
    o = bpy.data.objects.new('Knight', me)
    sc.collection.objects.link(o)
    for p in me.polygons:
        p.use_smooth = False
    return o


def knight_rig():
    with bpy.data.libraries.load(str(KNIGHT)) as (src, dst):
        dst.objects = list(src.objects)
    for o in dst.objects:
        sc.collection.objects.link(o)
    return bpy.data.objects['HumanArmature'], bpy.data.objects['Knight']


BARB = Path('C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen/Barbarian.glb')


def barbarian_rig():
    """Barbarian (KayKit Adventurers, CC0) met rig, wapens weg."""
    bpy.ops.import_scene.gltf(filepath=str(BARB), bone_heuristic='TEMPERANCE')
    arm = next(o for o in sc.objects if o.type == 'ARMATURE')
    meshes = [o for o in sc.objects if o.type == 'MESH']
    for o in list(sc.objects):
        if o.type == 'MESH' and any(w in o.name for w in ('Axe', 'Shield', 'Mug')):
            bpy.data.objects.remove(o)  # wapens en beker weg, hoed en cape blijven
    meshes = [o for o in sc.objects if o.type == 'MESH']
    for o in list(sc.objects):
        if o.type == 'EMPTY':
            o.hide_viewport = True
    if arm.animation_data:
        arm.animation_data.action = None
    for b in arm.pose.bones:
        b.rotation_mode = 'XYZ'
        b.rotation_euler = (0, 0, 0)
        b.location = (0, 0, 0)
        b.scale = (1, 1, 1)
        for c in b.constraints:
            c.mute = True
    bpy.context.view_layer.update()
    return arm, meshes


def barbarian_los():
    arm, meshes = barbarian_rig()
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    bm = bmesh.new()
    for o in meshes:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(o.matrix_world)
        bm.from_mesh(me)
    for o in list(sc.objects):
        bpy.data.objects.remove(o)
    me = bpy.data.meshes.new('Barbarian')
    bm.to_mesh(me)
    z0 = min(v.co.z for v in me.vertices)
    for v in me.vertices:
        v.co.z -= z0
    o = bpy.data.objects.new('Barbarian', me)
    sc.collection.objects.link(o)
    bpy.context.view_layer.update()
    return o


def kit():
    delen = []
    for p in sorted(KIT.glob('*.stl')):
        bpy.ops.wm.stl_import(filepath=str(p))
        o = bpy.context.object
        o.name = p.stem.replace('AvatarSample_D_', '').removeprefix('Body_')
        for f in o.data.polygons:
            f.use_smooth = True
        delen.append(o)
    return delen


# ---------------------------------------------------------------- per Short: opbouw en stand(t)
S = {}


def opbouw():
    if NAAM in ('B1', 'B2', 'B6'):
        k = knight_los() if NAAM != 'B6' else barbarian_los()
        S['k'] = k
        if NAAM == 'B2':
            mm()
        if NAAM == 'B6':
            mm()
            f = 300 / k.dimensions.z
            k.scale = (f, f, f)
            kies([k], k)
            bpy.ops.object.transform_apply(scale=True)
            sys.path.insert(0, str(EXT))
            import print3d_toolbox
            print3d_toolbox.register()
            sc.print3d_toolbox.thickness_min = 1.0
    elif NAAM in ('B3', 'B4', 'B5'):
        mm()
        delen = kit()
        if NAAM == 'B3':
            kies(delen, delen[0])
            bpy.ops.object.join()
            j = bpy.context.object
            j.name = 'AvatarSample_D'
            S['j'] = j
        else:
            S['delen'] = {o.name: o for o in delen}
            pr = bpy.ops.wm.stl_export.get_rna_type().properties
            print('LABELS', pr['use_batch'].name, '|', pr['export_selected_objects'].name, flush=True)
    elif NAAM == 'B7':
        mm()
        arm, ms = barbarian_rig()
        S['arm'], S['ms'] = arm, ms
        S['k'] = max(ms, key=lambda o: len(o.data.vertices))
        arm.show_in_front = True
        arm.data.display_type = 'STICK'
        for b in arm.data.bones:
            b.hide = not b.use_deform  # IK- en hulpbotten verbergen
        # welke as tilt de bovenarm omhoog? kies per arm de as waarbij de punt van het bot het hoogst komt
        for kant in ('l', 'r'):
            pb = arm.pose.bones['upperarm.' + kant]
            beste = None
            for ax in range(3):
                for tk in (1, -1):
                    e = [0, 0, 0]
                    e[ax] = math.radians(60) * tk
                    pb.rotation_euler = e
                    bpy.context.view_layer.update()
                    z = (arm.matrix_world @ pb.tail).z
                    if beste is None or z > beste[0]:
                        beste = (z, ax, tk)
            pb.rotation_euler = (0, 0, 0)
            S['as_' + kant] = beste[1:]
            print('AS', kant, beste, flush=True)
        bpy.context.view_layer.update()


def kijk(sp, doel, afstand, az, el, schuif=0.17):
    """schuif: het onderwerp iets naar links, zodat het zijpaneel (N) het niet bedekt."""
    r = sp.region_3d
    i_, u_ = stuk(state.get('t', 0))
    if i_ == len(STARTS) - 1:
        az += 55 * ease(u_)
        afstand *= 1 - 0.08 * ease(u_)
    q = Euler((math.radians(el), 0, math.radians(az))).to_quaternion()
    rechts = q @ Vector((1, 0, 0))
    r.view_location = Vector(doel) + rechts * (afstand * (schuif if state.get('paneel') else 0.0))
    r.view_distance = afstand
    r.view_rotation = q
    r.view_perspective = 'PERSP'


def tab(ar, naam):
    for reg in ar.regions:
        if reg.type == 'UI':
            try:
                if reg.active_panel_category != naam:
                    reg.active_panel_category = naam
            except Exception as e:
                print('tab', e)


def zet_type(ar, soort):
    if ar.type != soort:
        ar.type = soort
        return True
    return False


class B_MT_set_origin(bpy.types.Menu):
    """Het echte Set Origin-submenu van Blender (dezelfde operator-enum), los te openen."""
    bl_label = 'Set Origin'
    bl_idname = 'B_MT_set_origin'

    def draw(self, context):
        self.layout.operator_enum('object.origin_set', 'type')


bpy.utils.register_class(B_MT_set_origin)

# (stuk, vanaf u, actie): echte menu's open in beeld (coordinator 17 dec, regel 2)
STAPPEN = {
    'B2': [(5, 0.05, ('menu', 'VIEW3D_MT_object_apply', (200, 600))), (5, 0.42, ('esc',))],
    'B3': [(3, 0.08, ('separate',)), (3, 0.50, ('esc',))],
    'B4': [(3, 0.03, ('menu', 'VIEW3D_MT_object_context_menu', (180, 640))), (3, 0.30, ('esc',)),
           (3, 0.32, ('menu', 'B_MT_set_origin', (200, 600))), (3, 0.62, ('esc',))],
    'B5': [(2, 0.02, ('menu', 'TOPBAR_MT_file_export', (200, 600))), (2, 0.28, ('esc',))],
    'B7': [(5, 0.05, ('menu', 'VIEW3D_MT_object_apply', (200, 640))), (5, 0.55, ('esc',))],
}


def doe_stappen(t, w, ar):
    i, u = stuk(t)
    for k, (si, su, act) in enumerate(STAPPEN.get(NAAM, [])):
        if (i > si or (i == si and u >= su)) and k not in state['gedaan']:
            state['gedaan'].add(k)
            reg = next(r for r in ar.regions if r.type == 'WINDOW')
            if act[0] == 'esc':
                w.event_simulate(type='ESC', value='PRESS')
                w.event_simulate(type='ESC', value='RELEASE')
            elif act[0] == 'menu':
                x, y = act[2]
                w.event_simulate(type='MOUSEMOVE', value='NOTHING', x=x, y=y)
                with bpy.context.temp_override(window=w, area=ar, region=reg):
                    bpy.ops.wm.call_menu(name=act[1])
            elif act[0] == 'separate':
                w.event_simulate(type='MOUSEMOVE', value='NOTHING', x=200, y=600)
                with bpy.context.temp_override(window=w, area=ar, region=reg):
                    bpy.ops.mesh.separate('INVOKE_DEFAULT')
            return True
    return False


UITM = Path('C:/stl-export')  # pad zonder gebruikersnaam (coordinator 17 dec, regel 6)
UITM.mkdir(exist_ok=True)


def b5_export(i, u, w, ar):
    """Het echte STL-exportvenster (in het hoofdvenster), vinkjes zetten, Enter."""
    if ar.type != 'FILE_BROWSER':
        return
    op = ar.spaces.active.active_operator
    if op is not None:
        if i >= 3 and u > 0.25:
            op.use_batch = True
        if i >= 3 and u > 0.55:
            op.export_selected_objects = True
    if i >= 4 or (i == 3 and u > 0.92):
        if op is not None:
            op.use_batch = True
            op.export_selected_objects = True
        w.event_simulate(type='MOUSEMOVE', value='NOTHING', x=300, y=500)
        w.event_simulate(type='RET', value='PRESS')
        w.event_simulate(type='RET', value='RELEASE')
        state['exp'] = 'klaar'
        return 'again'


def stand(t, w, ar):
    i, u = stuk(t)
    sp = ar.spaces.active
    if ar.type == 'VIEW_3D' and not state.get('exp') and doe_stappen(t, w, ar):
        return 'again'

    if NAAM == 'B1':
        k = S['k']
        h = 5.597
        if i in (3, 4, 5):
            zet_type(ar, 'PROPERTIES')
            ar.spaces.active.context = 'SCENE'
            ar.spaces.active.search_filter = 'Units'
            if i >= 4 and u > 0.35:
                sc.unit_settings.scale_length = 0.001
            if i >= 5 and u > 0.3:
                sc.unit_settings.length_unit = 'MILLIMETERS'
            return
        zet_type(ar, 'VIEW_3D')
        sp = ar.spaces.active
        kies([k], k)
        az = 195 + 6 * t
        afst = h * (1.75 - 0.4 * ease(t / 2.0))
        kijk(sp, (0, 0, h * 0.55), afst, az, 82, 0.2)
        return

    if NAAM == 'B2':
        k = S['k']
        kies([k], k)
        h0 = 5.597
        f = 53.6
        if i < 3:
            s = 1
        elif i == 3:
            s = 1 + (f - 1) * ease((u - 0.45) / 0.45)
        else:
            s = f
        if state.get('toegepast'):
            pass
        elif i < 5 or u < 0.45:
            k.scale = (s, s, s)
        elif eenmalig('apply'):
            state['toegepast'] = True
            k.scale = (f, f, f)
            bpy.ops.object.transform_apply(scale=True)
        h = h0 * s if (i < 5 or u < 0.45) else h0 * f
        az = 200 + 5 * t
        kijk(sp, (0, 0, h * 0.55), max(h0 * 1.45, h * 1.45), az, 82, 0.2)
        return

    if NAAM in ('B3', 'B4', 'B5'):
        if NAAM == 'B5' and state.get('exp') == 'open':
            return b5_export(i, u, w, ar)
        if not (NAAM == 'B5' and i == 4):
            zet_type(ar, 'VIEW_3D')
            sp = ar.spaces.active
        if ar.type == 'VIEW_3D':
            sp.shading.color_type = 'RANDOM' if (NAAM != 'B3' or (i >= 4)) else 'SINGLE'
        doel, afst = (0, 0, 150), 330
        az = 195 + 6 * t
        if NAAM == 'B3':
            j = S.get('j')
            if i == 0:
                kies([j], j) if u > 0.12 else kies([], None)
            elif i == 1:
                kies([j], j)
            elif i in (2, 3):
                if bpy.context.object.mode != 'EDIT':
                    kies([j], j)
                    bpy.ops.object.mode_set(mode='EDIT')
                    bpy.ops.mesh.select_all(action='DESELECT')
                if i == 2 and u > 0.6:
                    bpy.ops.mesh.select_all(action='SELECT')
                if i == 3 and u > 0.56 and eenmalig('sep'):
                    bpy.ops.mesh.select_all(action='SELECT')
                    bpy.ops.mesh.separate(type='LOOSE')
                    state['gekleurd'] = True
            elif i == 4:
                if bpy.context.object and bpy.context.object.mode == 'EDIT':
                    bpy.ops.object.mode_set(mode='OBJECT')
                    kies([], None)
                    kleur_alles()
                    S['kop'] = max((o for o in sc.objects if o.type == 'MESH'), key=lambda o: max((o.matrix_world @ Vector(c)).z for c in o.bound_box))
            else:
                hd = S['kop']
                kies([hd], hd) if u > 0.15 else kies([], None)
                hd.location.z = 40 * ease((u - 0.3) / 0.4)
            kijk(sp, doel, afst, az, 82)
            return
        d = S['delen']
        if NAAM == 'B4':
            arm = d.get('left_forearm') or d[sorted(d)[0]]
            sp.overlay.show_object_origins_all = True
            if i == 0:
                kies([arm], arm)
                arm.rotation_euler = (math.radians(-35 * ease(u / 0.8)), 0, 0)
            elif i == 1:
                arm.rotation_euler = (math.radians(-35 * (1 - ease(u / 0.5))), 0, 0)
                kies([], None)
            elif i == 2:
                arm.rotation_euler = (0, 0, 0)
                kies(list(d.values()), arm) if u > 0.4 else kies([], None)
            elif i == 3:
                kies(list(d.values()), arm)
                if u > 0.64 and eenmalig('origin'):
                    bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='MEDIAN')
            elif i == 4:
                kies([arm], arm)
                arm.rotation_euler = (math.radians(-35 * ease((u - 0.2) / 0.6)), 0, 0)
            else:
                kies([], None)
            if i in (0, 1, 4):
                bb = [arm.matrix_world @ Vector(c) for c in arm.bound_box]
                m = sum(bb, Vector()) / 8
                doel, afst = (m.x * 0.8, m.y * 0.8, 205), 210
            kijk(sp, doel, afst, az, 82)
            return
        if NAAM == 'B5':
            if i == 0:
                kies([], None)
            elif i == 1:
                kies(list(d.values()), d['torso'] if 'torso' in d else None) if u > 0.5 else kies([], None)
            elif i in (2, 3):
                kies(list(d.values()), d.get('torso'))
            if i == 2 and u > 0.3 and not state.get('exp') and ar.type == 'VIEW_3D':
                for f in UITM.glob('*.stl'):
                    f.unlink()
                prefs.view.filebrowser_display_type = 'SCREEN'
                w.event_simulate(type='MOUSEMOVE', value='NOTHING', x=200, y=600)
                with bpy.context.temp_override(window=w, area=ar, region=next(r for r in ar.regions if r.type == 'WINDOW')):
                    bpy.ops.wm.stl_export('INVOKE_DEFAULT', filepath=str(UITM / 'vroid_.stl'))
                state['exp'] = 'open'
                return 'again'
            if i == 4:
                uitm = UITM
                if zet_type(ar, 'FILE_BROWSER'):
                    state['fbw'] = 0
                    return 'again'
                fb = ar.spaces.active
                if fb.params and fb.params.directory != str(uitm).encode() + b'\\':
                    fb.params.directory = str(uitm).encode()
                    fb.params.display_type = 'LIST_VERTICAL'
                if state.get('fbw', 9) < 6:
                    state['fbw'] = state.get('fbw', 0) + 1
                    return 'again'
                return
            zet_type(ar, 'VIEW_3D')
            kijk(ar.spaces.active, doel, afst, az, 82)
            return

    if NAAM == 'B6':
        k = S['k']
        if i < 3:
            if bpy.context.object and bpy.context.object.mode == 'EDIT' and i == 0 and u > 0.9:
                pass
        if i == 0:
            # het resultaat eerst: dunne vlakken al geselecteerd (hook)
            if eenmalig('voor'):
                kies([k], k)
                bpy.ops.object.mode_set(mode='EDIT')
                bpy.ops.mesh.select_mode(type='FACE')
                bpy.ops.mesh.select_all(action='DESELECT')
                with bpy.context.temp_override(window=w, area=ar, region=next(r for r in ar.regions if r.type == 'WINDOW')):
                    bpy.ops.mesh.print3d_check_thick()
                    bpy.ops.mesh.print3d_select_report(index=0)
            tab(ar, '3D Print')
        elif i in (1, 2):
            if bpy.context.object.mode == 'EDIT':
                bpy.ops.object.mode_set(mode='OBJECT')
            kies([k], k)
        else:
            if bpy.context.object.mode != 'EDIT':
                bpy.ops.object.mode_set(mode='EDIT')
                bpy.ops.mesh.select_mode(type='FACE')
                bpy.ops.mesh.select_all(action='DESELECT')
            tab(ar, '3D Print')
            if i >= 4 and (i > 4 or u > 0.75) and eenmalig('dik'):
                with bpy.context.temp_override(window=w, area=ar, region=next(r for r in ar.regions if r.type == 'WINDOW')):
                    bpy.ops.mesh.print3d_check_thick()
                    bpy.ops.mesh.print3d_select_report(index=0)
        h = 300
        kijk(sp, (0, 0, h * 0.55), h * 1.3, 200 + 5 * t, 80, 0.2)
        return

    if NAAM == 'B7':
        arm, ms = S['arm'], S['ms']
        pb = arm.pose.bones
        l, r = pb.get('upperarm.l'), pb.get('upperarm.r')

        aL = 60 * ease((u - 0.3) / 0.6) if i == 2 else (60 if i > 2 else 0)
        aR = 60 * ease((u - 0.2) / 0.6) if i == 3 else (60 if i > 3 else 0)
        if not state.get('omgezet'):
            for b, a, kant in ((l, aL, 'l'), (r, aR, 'r')):
                ax, tk = S['as_' + kant]
                e = [0, 0, 0]
                e[ax] = math.radians(a) * tk
                b.rotation_euler = e
        if i in (1, 2, 3):
            if arm.mode != 'POSE' and (i > 1 or u > 0.4):
                kies([arm], arm)
                bpy.ops.object.mode_set(mode='POSE')
            elif i == 1 and u <= 0.4:
                kies([arm], arm)
            for b in pb:
                zet = (i == 2 and b.name == 'upperarm.l') or (i == 3 and b.name == 'upperarm.r')
                try:
                    b.select = zet
                except Exception:
                    b.bone.select = zet
        elif i >= 4:
            if arm.mode == 'POSE':
                bpy.ops.object.mode_set(mode='OBJECT')
            kies(ms, ms[0])
            if i == 5 and u > 0.6 and eenmalig('omzet'):
                bpy.ops.object.convert(target='MESH')
                state['omgezet'] = True
            if i >= 6:
                # bewijs: rig terug in rust, de barbarian houdt zijn pose
                for b in pb:
                    b.rotation_euler = (0, 0, 0)
                kies(ms, ms[0])
        else:
            kies([], None)
        if 'h' not in S:
            S['h'] = max((o.matrix_world @ Vector(c)).z for o in ms for c in o.bound_box)
        h = S['h']
        kijk(sp, (0, 0, h * 0.5), h * 1.45, 195 + 5 * t, 85, 0.2)
        return


def dun_selecteren(k):
    sys.path.insert(0, str(EXT))
    from print3d_toolbox import lib
    bpy.ops.object.mode_set(mode='OBJECT')
    idx = set(lib.bmesh_check_thick_object(k, sc.print3d_toolbox.thickness_min))
    for p in k.data.polygons:
        p.select = p.index in idx
    bpy.ops.object.mode_set(mode='EDIT')


# ---------------------------------------------------------------- venster en opname (zoals Codex)
def venster():
    u = ctypes.windll.user32
    pid = ctypes.windll.kernel32.GetCurrentProcessId()
    hs = []
    cbtype = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def cb(h, _):
        p = wintypes.DWORD()
        u.GetWindowThreadProcessId(h, ctypes.byref(p))
        if p.value == pid:
            hs.append(h)
        return True
    u.EnumWindows(cbtype(cb), 0)
    return hs


KLEUREN = [(1.0, 0.35, 0.05, 1), (0.05, 0.75, 1.0, 1), (1.0, 0.8, 0.05, 1), (0.95, 0.1, 0.45, 1),
           (0.2, 0.9, 0.3, 1), (0.6, 0.3, 1.0, 1), (1.0, 0.5, 0.75, 1), (0.1, 0.45, 1.0, 1),
           (0.95, 0.95, 0.95, 1), (1.0, 0.15, 0.1, 1), (0.0, 0.85, 0.7, 1)]
EEN_KLEUR = {'B1': 0, 'B2': 0, 'B6': 1}
PANEEL = {'B1': {0, 1, 2, 6}, 'B2': {0, 4, 5}, 'B6': {3, 4, 5}}


def kleur_alles():
    """Huisstijl (coordinator 17 dec): elk deel een eigen verzadigde filamentkleur."""
    ms = sorted((o for o in sc.objects if o.type == 'MESH'), key=lambda o: o.name)
    for k, o in enumerate(ms):
        o.color = KLEUREN[EEN_KLEUR.get(NAAM, k) % len(KLEUREN)]


def thema():
    th = prefs.themes[0].view_3d.space.gradients
    th.background_type = 'LINEAR'
    th.high_gradient = (0.13, 0.15, 0.22)
    th.gradient = (0.02, 0.02, 0.04)
    try:
        v = prefs.themes[0].view_3d
        v.wire_edit = (0.78, 0.8, 0.86)
        v.vertex = (0.85, 0.86, 0.9)
        v.vertex_size = 1
    except Exception as e:
        print('thema', e)


def schaduw(sp):
    sp.shading.type = 'SOLID'
    sp.shading.light = 'STUDIO'
    sp.shading.color_type = 'SINGLE' if (NAAM == 'B3' and not state.get('gekleurd')) else 'OBJECT'
    sp.shading.single_color = (0.75, 0.75, 0.78)
    sp.shading.background_type = 'THEME'
    sp.clip_start, sp.clip_end = 0.01, 100000
    ov = sp.overlay
    ov.show_floor = False
    ov.show_axis_x = ov.show_axis_y = ov.show_axis_z = False
    ov.show_cursor = False
    ov.show_text = False
    ov.show_stats = False
    ov.show_object_origins = NAAM == 'B4'
    ov.show_object_origins_all = NAAM == 'B4'
    sp.show_gizmo = False


import time
T0 = time.time()
MAX_S = 180  # vangnet: nooit langer dan 3 minuten per opname


def tik():
    try:
        if time.time() - T0 > MAX_S:
            raise RuntimeError('te lang bezig')
        return _tik()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.stdout.flush()
        os._exit(1)


def _tik():
    w = bpy.context.window_manager.windows[0]
    if (w.width, w.height) != (W, H):
        for h in venster():
            ctypes.windll.user32.ShowWindow(h, 9)
            ctypes.windll.user32.SetWindowPos(h, 0, -9, 0, W + 18, H + 47, 0x0004 | 0x0010)
        state['tries'] = state.get('tries', 0) + 1
        if state['tries'] > 40:
            raise RuntimeError(f'Venster {w.width}x{w.height}')
        return 0.6
    ar = max(w.screen.areas, key=lambda a: a.width * a.height)
    if state['fase'] == 0:
        ar.type = 'VIEW_3D'
        with bpy.context.temp_override(window=w, area=ar, region=next(r for r in ar.regions if r.type == 'WINDOW')):
            bpy.ops.screen.screen_full_area(use_hide_panels=True)
        state['fase'] = 1
        return 0.5
    if state['fase'] == 1:
        thema()
        opbouw()
        kleur_alles()
        schaduw(ar.spaces.active)
        ar.spaces.active.show_region_ui = False
        state['fase'] = 2
        return 0.5
    n = state['n']
    if n == len(momenten):
        (UIT / 'opname.json').write_text(json.dumps({'fps': FPS, 'n': n, 'blender': bpy.app.version_string}, indent=2))
        bpy.ops.wm.quit_blender()
        return None
    state['t'] = momenten[n]
    with bpy.context.temp_override(window=w, area=ar):
        r = stand(momenten[n], w, ar)
    groot = 1.9 if ar.type == 'PROPERTIES' else 0.9
    if abs(prefs.view.ui_scale - groot) > 0.01:
        prefs.view.ui_scale = groot  # leesbaar op een telefoon (keuring v1)
        return 0.3
    if ar.type == 'VIEW_3D':
        schaduw(ar.spaces.active)
        wil = stuk(momenten[n])[0] in PANEEL.get(NAAM, set())
        if ar.spaces.active.show_region_ui != wil:
            ar.spaces.active.show_region_ui = wil
        state['paneel'] = wil
        if wil and NAAM != 'B6':
            tab(ar, 'Item')
    bpy.context.view_layer.update()
    if r == 'again':
        return 0.2
    with bpy.context.temp_override(window=w):
        bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)
        bpy.ops.screen.screenshot(filepath=str(UIT / f'b{n:04d}.png'), check_existing=False)
    if struct.unpack('>II', (UIT / f'b{n:04d}.png').read_bytes()[16:24]) != (W, H):
        return 0.6
    state['n'] += 1
    return 0.01


bpy.app.timers.register(tik, first_interval=2)
