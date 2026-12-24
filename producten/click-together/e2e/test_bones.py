"""Run: /tmp/v/bin/python tests/test_bones.py  (needs bpy for the real files; made-up rigs need numpy only)"""
import glob
import importlib.util
import json
import os
import struct
import sys
import tempfile
import types

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('ct_bones', os.path.join(HERE, '..', 'click_together', 'bones.py'))
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

SLOTS = ('sho', 'up', 'lo', 'ha', 'th', 'kn', 'fo')
MIX = dict(sho='Shoulder', up='Arm', lo='ForeArm', ha='Hand', th='UpLeg', kn='Leg', fo='Foot')
SIDES = (('L', 'Left'), ('R', 'Right'))
results = []


def check(label, got, want, problems, want_problem=None):
    bad = []
    for k, v in want.items():
        if got.get(k) != v:
            bad.append('%s: got %r want %r' % (k, got.get(k), v))
    if want_problem is None and problems:
        bad.append('problems: %s' % problems)
    if want_problem is not None and not any(want_problem in p for p in problems):
        bad.append('expected problem %r, got %s' % (want_problem, problems))
    results.append((label, not bad))
    print('ok  ' if not bad else 'FAIL', label, '' if not bad else '\n       ' + '\n       '.join(bad))


# ------------------------------------------------------------------ real files
def mix(a):
    return dict(hips=a + 'Hips', spine=[a + 'Spine', a + 'Spine1', a + 'Spine2'], neck=a + 'Neck', head=a + 'Head',
                **{s + k: a + S + v for s, S in SIDES for k, v in MIX.items()})


def sided(f, names, **c):
    return dict(c, **{s + k: f(s, n) if n else None for s in 'LR' for k, n in zip(SLOTS, names)})


KAY = sided(lambda s, n: n + '.' + s.lower(), (None, 'upperarm', 'lowerarm', 'wrist', 'upperleg', 'lowerleg', 'foot'),
            hips='hips', spine=['spine', 'chest'], neck=None, head='head')
RIGIFY = ('shoulder', 'upper_arm', 'forearm', 'hand', 'thigh', 'shin', 'foot')
VROID = sided(lambda s, n: 'J_Bip_%s_%s' % (s, n),
              ('Shoulder', 'UpperArm', 'LowerArm', 'Hand', 'UpperLeg', 'LowerLeg', 'Foot'), hips='J_Bip_C_Hips',
              spine=['J_Bip_C_Spine', 'J_Bip_C_Chest', 'J_Bip_C_UpperChest'], neck='J_Bip_C_Neck', head='J_Bip_C_Head')
ARM = 'Skeleton_arm_joint_'
REF = {
    'Barbarian': KAY, 'Mage': KAY, 'vroid': VROID,
    'seed': sided(lambda s, n: n + '.' + s, RIGIFY, hips='hips', spine=['spine', 'chest'], neck='neck', head='head 1'),
    'robot': sided(lambda s, n: n + '.' + s, ('Shoulder', 'UpperArm', 'LowerArm', 'Palm2', 'UpperLeg', 'LowerLeg', 'Foot'),
                   hips='Hips', spine=['Abdomen', 'Torso'], neck='Neck', head='Head'),
    'cesium': dict(hips='Skeleton_torso_joint_1', spine=['Skeleton_torso_joint_2', 'torso_joint_3'],
                   neck='Skeleton_neck_joint_1', head='Skeleton_neck_joint_2', Lsho=None, Rsho=None,
                   Lup=ARM + 'L__4_', Llo=ARM + 'L__3_', Lha=ARM + 'L__2_', Rup=ARM + 'R', Rlo=ARM + 'R__2_',
                   Rha=ARM + 'R__3_', **{s + k: 'leg_joint_%s_%d' % (s, i) for s in 'LR'
                                         for i, k in ((1, 'th'), (2, 'kn'), (3, 'fo'))}),
    'readyplayer': mix('')}


def vrm_of(path):
    b = open(path, 'rb').read()
    j = json.loads(b[20:20 + struct.unpack('<I', b[12:16])[0]])
    e = j['extensions']
    if 'VRM' in e:
        h = {x['bone']: x['node'] for x in e['VRM']['humanoid']['humanBones']}
    else:
        h = {k: v['node'] for k, v in e['VRMC_vrm']['humanoid']['humanBones'].items()}
    return {k: j['nodes'][v]['name'] for k, v in h.items()}


def turned(P, deg, scale=1.):
    a = np.radians(deg)
    return np.asarray(P, float) @ np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1]]) * scale


def anonymous(n):
    return ['Bone.%03d' % i for i in range(n)]


def fake_vrm(m, v0):
    """An object laid out like the property groups of the VRM add-on."""
    node = lambda b: types.SimpleNamespace(node=types.SimpleNamespace(bone_name=b))
    snake = lambda k: ''.join('_' + c.lower() if c.isupper() else c for c in k)
    zero = [types.SimpleNamespace(bone=k, node=types.SimpleNamespace(bone_name=v)) for k, v in m.items()] if v0 else []
    one = types.SimpleNamespace(**({} if v0 else {snake(k): node(v) for k, v in m.items()}))
    hum = lambda x: types.SimpleNamespace(humanoid=types.SimpleNamespace(human_bones=x))
    return types.SimpleNamespace(vrm_addon_extension=types.SimpleNamespace(
        spec_version='0.0' if v0 else '1.0', vrm0=hum(zero), vrm1=hum(one)))


def real():
    try:
        import bpy
    except ImportError:
        print('no bpy, real files skipped')
        return
    tmp = tempfile.mkdtemp()
    files = sorted(glob.glob('/tmp/ct/m/*.glb') + glob.glob('/tmp/c2/nieuw/*.fbx') + glob.glob('/tmp/c2/nieuw/v*.vrm'))
    for f in files:
        name = os.path.splitext(os.path.basename(f))[0]
        bpy.ops.wm.read_factory_settings(use_empty=True)
        if f.endswith('.fbx'):
            bpy.ops.import_scene.fbx(filepath=f)
        else:
            link = os.path.join(tmp, name + '.glb')
            os.symlink(f, link)
            bpy.ops.import_scene.gltf(filepath=link)
        arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
        vrm = vrm_of(f) if f.endswith('.vrm') else None
        ref = REF.get(name) or VROID
        if name not in REF and not vrm:  # the prefix differs per file (mixamorig:, mixamorig12:), as automap did
            ref = mix(next(b.name for b in arm.data.bones if b.name.lower().endswith('hips'))[:-4])
        m, p = B.from_armature(arm)
        check('real ' + name, m, ref, p)
        bones = list(arm.data.bones)
        ix = {b.name: i for i, b in enumerate(bones)}
        names, par = list(ix), [ix[b.parent.name] if b.parent else -1 for b in bones]
        W = arm.matrix_world
        H, T = np.array([W @ b.head_local for b in bones]), np.array([W @ b.tail_local for b in bones])
        if vrm:
            m, p = B.find(names, par, H, T, vrm)
            check('real %s with VRM mapping' % name, m, ref, p)
            hidden = {n: 'x%d' % i for i, n in enumerate(names)}  # mapping only, names say nothing
            m, p = B.find(list(hidden.values()), par, H, T, {k: hidden[v] for k, v in vrm.items()})
            want = {k: [hidden[x] for x in v] if isinstance(v, list) else hidden[v] for k, v in ref.items()}
            check('real %s VRM mapping, names hidden' % name, m, want, p)
            for v0 in (True, False):
                got = B._vrm_names(fake_vrm(vrm, v0))
                results.append(('vrm layout', all(got[k] == vrm[k] for k in got) and len(got) >= 18))
        # robot: its feet hang loose. Mousey: collarbone as long as the upper arm. Only names can tell there.
        if name not in ('robot', 'Mousey'):
            an = anonymous(len(names))
            for deg in (0, 137):
                m, p = B.find(an, par, turned(H, deg, 3.), turned(T, deg, 3.))
                want = {k: [an[ix[x]] for x in v] if isinstance(v, list) else v and an[ix[v]] for k, v in ref.items()}
                check('no names, turned %d: %s' % (deg, name), m, want, p)
    rigify(bpy)


def rigify(bpy):
    sys.path = [q for q in sys.path if os.path.basename(q) != 'tests']
    import addon_utils
    bpy.ops.wm.read_factory_settings(use_empty=True)
    addon_utils.enable('rigify', default_set=True)
    from rigify import generate
    for op in ('armature_human_metarig_add', 'armature_basic_human_metarig_add'):
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o)
        getattr(bpy.ops.object, op)()
        meta = bpy.context.object
        want = lambda d: sided(lambda s, n: d + n + '.' + s, RIGIFY, hips=d + 'spine', head=d + 'spine.006',
                               spine=[d + 'spine.00%d' % i for i in (1, 2, 3)], neck=d + 'spine.004')
        m, p = B.from_armature(meta)
        check('real ' + op, m, want(''), p)
        generate.generate_rig(bpy.context, meta)
        rig = [o for o in bpy.data.objects if o.type == 'ARMATURE' and o is not meta][0]
        m, p = B.from_armature(rig)
        check(op + ' generated (control rig, warns)', m, want('DEF-'), p, 'control rig')
        # the same rig as a game export: deform bones only
        bones = [b for b in rig.data.bones if b.name.startswith('DEF-')]
        ix = {b.name: i for i, b in enumerate(bones)}

        def up(b):
            q = b.parent
            while q:
                for n in (q.name, q.name.replace('ORG-', 'DEF-')):
                    if n in ix and n != b.name:
                        return ix[n]
                q = q.parent
            return -1
        par = [up(b) for b in bones]
        order = sorted(range(len(bones)), key=lambda i: depth(par, i))
        new = {o: i for i, o in enumerate(order)}
        m, p = B.find([bones[o].name for o in order], [new.get(par[o], -1) for o in order],
                      [bones[o].head_local for o in order], [bones[o].tail_local for o in order])
        check(op + ' deform bones only', m, want('DEF-'), p)


def depth(par, i):
    d = 0
    while par[i] >= 0:
        i, d = par[i], d + 1
    return d


# -------------------------------------------------------------- made-up rigs
POS = dict(hips=(0, 0, 1.), neck=(0, .02, 1.48), head=(0, 0, 1.58), sho=(.03, .01, 1.42), up=(.17, .02, 1.42),
           lo=(.44, .03, 1.40), ha=(.69, .01, 1.39), th=(.10, 0, .95), kn=(.11, -.01, .52), fo=(.11, .03, .10),
           toe=(.12, -.11, .02))


class Made:
    def __init__(s):
        s.n, s.p, s.h = [], [], []

    def add(s, name, parent, pos):
        assert name not in s.n, name
        s.p.append(-1 if parent is None else s.n.index(parent))
        s.n.append(name)
        s.h.append(pos)
        return name


def made(side, limbs, hips, spine, neck, head, root=None, toe=None, extra=(), clav_parent=None, flip=1):
    """side(s, n) builds a name. limbs: 7 names (the first may be None)."""
    g = Made()
    q = None
    if root:
        q = g.add(root, None, (0, 0, 0))
    q = g.add(hips, q, POS['hips'])
    for i, n in enumerate(spine):
        q = g.add(n, q, (0, 0, 1.08 + .3 * i / len(spine)))
    chest = q
    if neck:
        q = g.add(neck, q, POS['neck'])
    g.add(head, q, POS['head'])
    m = dict(hips=hips, spine=list(spine), neck=neck, head=head)
    for s, x in (('L', 1), ('R', -1)):
        q = clav_parent or chest
        for k, n in zip(SLOTS, limbs):
            if k == 'th':
                q = hips
            m[s + k] = None if n is None else side(s, n)
            if n:
                P = POS[k]
                q = g.add(m[s + k], q, (P[0] * x * flip, P[1], P[2]))
        if toe:
            P = POS['toe']
            g.add(side(s, toe), q, (P[0] * x * flip, P[1], P[2]))
    for name, parent, off in extra:
        P = np.array(g.h[g.n.index(parent)]) if parent else np.zeros(3)
        g.add(name, parent, tuple(P + off))
    return g, m


def run(label, g, m, problem=None, turns=(0, 90, 200), scale=(1, 100, .01), vrm=None, tails=None):
    for d, sc in zip(turns, scale):
        got, p = B.find(g.n, g.p, turned(g.h, d, sc), tails, vrm)
        check('made %s, turned %d' % (label, d), got, m, p, problem)


def lr(fmt, l='l', r='r'):
    return lambda s, n: fmt.format(n=n, s=l if s == 'L' else r)


def two(names, side):
    """extra helpers on both sides"""
    return [(side(s, n), side(s, q) if q else None, np.array(o) * (1 if s == 'L' else -1, 1, 1))
            for s in 'LR' for n, q, o in names]


def madeup():
    LR, Lr = lr('{n}.{s}', 'L', 'R'), lr('{s}{n}', 'Left', 'Right')
    MX = tuple(MIX.values())
    for pre in ('mixamorig1:', 'mixamorig9:', 'Armature|mixamorig:', 'Bob_'):
        run('Mixamo ' + pre, *made(lambda s, n: pre + Lr(s, n), MX, pre + 'Hips', [pre + 'Spine', pre + 'Spine1', pre + 'Spine2'],
                                   pre + 'Neck', pre + 'Head', toe='ToeBase', extra=[(pre + 'HeadTop_End', pre + 'Head', (0, 0, .2))]))
    s = lr('{s} {n}', 'Left', 'Right')
    CATS = ('shoulder', 'arm', 'elbow', 'wrist', 'leg', 'knee', 'ankle')
    run('CATS', *made(s, CATS, 'Hips', ['Spine', 'Chest'], 'Neck', 'Head', toe='toe', extra=[
        ('Hair_L', 'Head', (.1, 0, .1)), ('Skirt_L_1', 'Hips', (.1, 0, -.1)), ('Breast_L', 'Chest', (.1, -.1, 0)),
        ('LeftEye', 'Head', (.03, -.1, .1))] + two([('arm twist', 'arm', (.1, 0, 0)), ('sleeve', 'elbow', (.1, 0, -.1))], s)))
    s = lr('{n}_{s}', 'L', 'R')
    U = ('Shoulder', 'UpperArm', 'LowerArm', 'Hand', 'UpperLeg', 'LowerLeg', 'Foot')
    run('Unity _L', *made(s, U, 'Hips', ['Spine', 'Chest', 'UpperChest'], 'Neck', 'Head', toe='Toes', extra=two(
        [('UpperArm_Twist', 'UpperArm', (.1, 0, 0)), ('Handslot', 'Hand', (.1, 0, 0))], s)))
    run('Unity Wrist_L', *made(s, ('Shoulder', 'UpperArm', 'LowerArm', 'Wrist', 'UpperLeg', 'LowerLeg', 'Ankle'), 'Hips',
                               ['Spine', 'Chest'], 'Neck', 'Head'))
    run('Shoulder.L Arm.L', *made(LR, ('Shoulder', 'Arm', 'Elbow', 'Wrist', 'Leg', 'Knee', 'Ankle'), 'Hips',
                                  ['Spine', 'Chest'], 'Neck', 'Head'))
    s = lr('{n}_{s}')
    UE = ('clavicle', 'upperarm', 'lowerarm', 'hand', 'thigh', 'calf', 'foot')
    tw = [('upperarm_twist_01', 'upperarm', (.1, 0, 0)), ('lowerarm_twist_01', 'lowerarm', (.1, 0, 0)),
          ('thigh_twist_01', 'thigh', (0, 0, -.2)), ('calf_twist_01', 'calf', (0, 0, -.2)),
          ('thumb_01', 'hand', (.03, -.03, 0)), ('index_01', 'hand', (.09, -.03, 0))]
    ik = [('ik_foot_root', 'root', (0, 0, 0)), ('ik_foot_l', 'ik_foot_root', (.11, 0, .1)),
          ('ik_foot_r', 'ik_foot_root', (-.11, 0, .1)), ('ik_hand_root', 'root', (0, 0, 0)),
          ('ik_hand_gun', 'ik_hand_root', (-.69, 0, 1.39)), ('ik_hand_l', 'ik_hand_gun', (1.38, 0, 0)),
          ('ik_hand_r', 'ik_hand_gun', (0, 0, 0))]
    run('Unreal UE4', *made(s, UE, 'pelvis', ['spine_01', 'spine_02', 'spine_03'], 'neck_01', 'head', root='root',
                            toe='ball', extra=two(tw, s) + ik))
    g, m = made(s, UE, 'pelvis', ['spine_0%d' % i for i in range(1, 6)], 'neck_01', 'head', root='root', toe='ball',
                extra=two(tw + [('upperarm_correctiveRoot', 'upperarm', (0, 0, 0)), ('wrist_inner', 'hand', (0, 0, 0))], s))
    run('Unreal UE5', g, m)
    s = lr('{n}.{s}')
    AR = ('shoulder', 'arm_stretch', 'forearm_stretch', 'hand', 'thigh_stretch', 'leg_stretch', 'foot')
    run('Auto-Rig Pro export', *made(s, AR, 'root.x', ['spine_01.x', 'spine_02.x', 'spine_03.x'], 'neck.x', 'head.x', toe='toes_01',
        extra=two([('arm_twist', 'arm_stretch', (.1, 0, 0)), ('forearm_twist', 'forearm_stretch', (.1, 0, 0)),
                   ('thigh_twist', 'thigh_stretch', (0, 0, -.1)), ('leg_twist', 'leg_stretch', (0, 0, -.2))], s)))
    for pre in ('Bip001', 'Bip01'):
        s = lr(pre + ' {s} {n}', 'L', 'R')
        BI = ('Clavicle', 'UpperArm', 'Forearm', 'Hand', 'Thigh', 'Calf', 'Foot')
        c = dict(root=pre, toe='Toe0', clav_parent=pre + ' Neck', extra=[
            (pre + ' Footsteps', pre + ' Pelvis', (0, 0, -1)), (pre + ' HeadNub', pre + ' Head', (0, 0, .2)),
            (pre + ' Ponytail1', pre + ' Head', (0, .1, .1))] + two([('Toe0Nub', 'Toe0', (0, -.05, 0)), ('Finger0', 'Hand', (.05, 0, 0))], s))
        g, m = made(s, BI, pre + ' Pelvis', [pre + ' Spine', pre + ' Spine1'], pre + ' Neck', pre + ' Head', **c)
        run('Biped ' + pre, g, m)
        for x in 'LR':  # older files hang the thighs under the spine
            g.p[g.n.index('%s %s Thigh' % (pre, x))] = g.n.index(pre + ' Spine')
        run('Biped %s, legs under spine' % pre, g, m)
    s = lr('ValveBiped.Bip01_{s}_{n}', 'L', 'R')
    v = 'ValveBiped.Bip01_'
    run('Source engine', *made(s, ('Clavicle', 'UpperArm', 'Forearm', 'Hand', 'Thigh', 'Calf', 'Foot'), v + 'Pelvis',
                               [v + 'Spine', v + 'Spine1', v + 'Spine2', v + 'Spine4'], v + 'Neck1', v + 'Head1', toe='Toe0'))
    for pre in ('', 'CC_Base_'):  # Tripo and Character Creator
        s = lr(pre + '{s}_{n}', 'L', 'R')
        g, m = made(s, ('Clavicle', 'Upperarm', 'Forearm', 'Hand', 'Thigh', 'Calf', 'Foot'), pre + 'Hip',
                    [pre + 'Waist', pre + 'Spine01', pre + 'Spine02'], pre + 'NeckTwist01', pre + 'Head', root=pre + 'Root', toe='ToeBase',
                    extra=[(pre + 'Pelvis', pre + 'Hip', (0, 0, -.02))] + two(
                        [('ThighTwist01', 'Thigh', (0, 0, 0)), ('CalfTwist01', 'Calf', (0, 0, 0)), ('UpperarmTwist01', 'Upperarm', (0, 0, 0)),
                         ('ElbowShareBone', 'Forearm', (0, 0, 0))], s))
        g.n += [pre + 'NeckTwist02']
        g.p += [g.n.index(pre + 'NeckTwist01')]
        g.h += [(0, .01, 1.53)]
        g = reorder(g, {pre + 'Head': pre + 'NeckTwist02', **{pre + x + '_Thigh': pre + 'Pelvis' for x in 'LR'}})
        run('Tripo / Character Creator ' + pre, g, m)
    run('Meshy', *made(Lr, MX, 'Hips', ['Spine02', 'Spine01', 'Spine'], 'neck', 'Head', toe='ToeBase', extra=[
        ('head_end', 'Head', (0, 0, .2)), ('headfront', 'Head', (0, -.1, .05))]))
    s = lr('{s}{n}')
    run('Daz Genesis 8', *made(s, ('Collar', 'ShldrBend', 'ForearmBend', 'Hand', 'ThighBend', 'Shin', 'Foot'), 'hip',
                               ['abdomenLower', 'abdomenUpper', 'chestLower', 'chestUpper'], 'neckLower', 'head', toe='Toe',
                               extra=two([('ShldrTwist', 'ShldrBend', (.1, 0, 0)), ('ThighTwist', 'ThighBend', (0, 0, -.2))], s)))
    run('glued lower case', *made(lr('{s}{n}'), ('clavicle', 'upperarm', 'forearm', 'hand', 'thigh', 'calf', 'foot'), 'hips',
                                  ['spine', 'chest'], 'neck', 'head'))
    run('Clavicle Shoulder Elbow Wrist', *made(LR, ('Clavicle', 'Shoulder', 'Elbow', 'Wrist', 'Hip', 'Knee', 'Ankle'), 'Pelvis',
                                               ['Spine'], 'Neck', 'Head'))
    run('Shoulder is the upper arm', *made(LR, (None, 'Shoulder', 'Elbow', 'Wrist', 'Thigh', 'Knee', 'Ankle'), 'Hips',
                                           ['Spine'], None, 'Head'))
    run('Quaternius', *made(LR, ('Shoulder', 'UpperArm', 'LowerArm', 'Palm', 'UpperLeg', 'LowerLeg', 'Foot'), 'Hips',
                            ['Abdomen', 'Torso'], 'Neck', 'Head', root='Bone', extra=two(
                                [('PoleTarget', None, (.1, -1, .5)), ('Middle1', 'Palm', (.1, 0, 0))], LR)))
    mmd()
    odd(LR, U)


def reorder(g, move):
    """change parents, then put parents before children again"""
    p = [g.n[q] if q >= 0 else None for q in g.p]
    p = [move.get(n, q) for n, q in zip(g.n, p)]
    par = [g.n.index(q) if q else -1 for q in p]
    order = sorted(range(len(g.n)), key=lambda i: depth(par, i))
    o = Made()
    for i in order:
        o.add(g.n[i], p[i], g.h[i])
    return o


def mmd():
    JP = ('肩', '腕', 'ひじ', '手首', '足', 'ひざ', '足首')
    EN = ('shoulder', 'arm', 'elbow', 'wrist', 'leg', 'knee', 'ankle')
    dot, pre = lr('{n}.{s}', 'L', 'R'), lr('{s}{n}', '左', '右')
    for label, s, L, c in (('MMD .L', dot, JP, 0), ('MMD 左', pre, JP, 0), ('MMD English', lr('{n}_{s}', 'L', 'R'), EN, 1)):
        root, cen, up1, up2, low, neck, head = (('全ての親', 'センター', '上半身', '上半身2', '下半身', '首', '頭'),
                                                ('mother', 'center', 'upper body', 'upper body2', 'lower body', 'neck', 'head'))[c]
        g, m = made(s, L, cen, [up1, up2], neck, head, root=root, extra=[(low, cen, (0, 0, .05))])
        g = reorder(g, {s(x, L[4]): low for x in 'LR'})
        if not c:
            for x, sg in (('L', 1), ('R', -1)):
                for n, q, P in (('肩P', '上半身2', (.03, 0, 1.42)), ('肩C', '肩', (.17, .02, 1.42)), ('腕捩', '腕', (.3, 0, 1.41)),
                                ('手捩', 'ひじ', (.6, 0, 1.4)), ('足D', '下半身', (.1, 0, .95)), ('ひざD', '足D', (.11, -.01, .52)),
                                ('足首D', 'ひざD', (.11, .03, .1)), ('足ＩＫ', '全ての親', (.11, .03, .1)), ('つま先ＩＫ', '足ＩＫ', (.11, -.1, 0)),
                                ('親指０', '手首', (.72, -.03, 1.38)), ('人指１', '手首', (.78, -.02, 1.39)), ('袖', 'ひじ', (.5, 0, 1.3))):
                    g.add(s(x, n), q if q in g.n else s(x, q), (P[0] * sg, P[1], P[2]))
            g = reorder(g, {k: v for x in 'LR' for k, v in ((s(x, '肩'), s(x, '肩P')), (s(x, '腕'), s(x, '肩C')),
                                                           (s(x, 'ひじ'), s(x, '腕捩')), (s(x, '手首'), s(x, '手捩')))})
        run(label, g, m)


def odd(LR, U):
    base = lambda **k: made(LR, U, 'Hips', ['Spine', 'Chest'], 'Neck', 'Head', toe='Toe', **k)
    g, m = base()
    run('mirrored names keep the names', *base(flip=-1))
    # one hand is missing
    g2 = Made()
    for n, p, h in zip(g.n, g.p, g.h):
        if n != 'Hand.L':
            g2.add(n, g.n[p] if p >= 0 else None, h)
    run('no left hand', g2, dict(m, Lha=None), 'No left hand bone found')
    # wrong VRM entries are ignored
    ok = dict(leftUpperArm='nope', leftHand='UpperArm.L', hips='Toe.L')
    run('broken VRM mapping', g, m, vrm=ok)
    # one oddly named bone is found through the other side
    for lost, key in (('UpperArm.L', 'Lup'), ('LowerArm.R', 'Rlo'), ('Hand.L', 'Lha'), ('UpperLeg.R', 'Rth'), ('Foot.L', 'Lfo')):
        g4, m4 = base()
        g4.n[g4.n.index(lost)] = 'zzz'
        run('odd name for ' + lost, g4, dict(m4, **{key: 'zzz'}))
    # arms swapped against legs
    g3, m3 = base()
    g3.n = [n[:-1] + dict(L='R', R='L')[n[-1]] if n[:-2] in U[:4] else n for n in g3.n]
    run('arms swapped', g3, {}, 'swapped')
    # lying down, four legs, a sword, one bone, nothing
    P = np.array(g.h)[:, [0, 2, 1]]
    m0, p = B.find(g.n, g.p, P)
    check('lying down is refused', {}, {}, p, 'upright')
    dog = Made()
    for a in (('b0', None, (0, .5, .6)), ('b1', 'b0', (0, 0, .62)), ('b2', 'b1', (0, -.5, .65)), ('b3', 'b2', (0, -.8, .75)), ('b4', 'b3', (0, -1., .8))):
        dog.add(*a)
    for x in (1, -1):
        for c, y in (('b0', .5), ('b2', -.5)):
            q = c
            for i, z in enumerate((.55, .3, .08, .02)):
                q = dog.add('%s_%d_%d' % (c, x, i), q, (.12 * x, y - .05 * (i == 3), z))
    m0, p = B.find(dog.n, dog.p, dog.h)
    results.append(('dog refused', bool(p)))
    print('ok  ' if p else 'FAIL', 'four-legged animal is refused:', p)
    for n, q, h in (([], [], []), (['Bone'], [-1], [(0, 0, 0)]), (['a', 'b'], [-1, 0], [(0, 0, 0), (0, 0, 1)]),
                    (['Left arm', 'Left arm'], [-1, 0], [(0, 0, 0), (0, 0, 0)])):
        m0, p = B.find(n, q, np.array(h).reshape(-1, 3))
        results.append(('tiny', bool(p)))
        print('ok  ' if p else 'FAIL', 'refused:', n, len(p), 'problems')


if __name__ == '__main__':
    madeup()
    if '--fast' not in sys.argv:
        real()
    bad = [n for n, k in results if not k]
    print('\n%d checks, %d failed' % (len(results), len(bad)))
    for n in bad:
        print('  FAILED', n)
    sys.exit(bool(bad))
