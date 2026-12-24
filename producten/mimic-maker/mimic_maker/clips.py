# SPDX-License-Identifier: GPL-3.0-or-later
"""The eight game clips. Every clip starts and ends in a pose another clip can pick up."""
import math
import bpy

# name, seconds, loops
CLIPS = (('Disguise', 1.0, True), ('Wake', 1.5, False), ('Idle', 3.0, True), ('Hop', .85, True),
         ('Chomp', 1.15, False), ('Hurt', .6, False), ('Hide', 1.0, False), ('Death', 1.6, False))
TAU = 2 * math.pi


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def curve(t, *keys):
    """Smooth line through (time, value) pairs."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, u), (b, v) in zip(keys, keys[1:]):
        if t <= b:
            return u + (v - u) * ease((t - a) / (b - a))
    return keys[-1][1]


def bump(t, c, w):
    return ease(1 - abs(t - c) / w) if abs(t - c) < w else 0.0


class Pose(dict):
    def put(self, bone, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
        self[bone] = (loc, tuple(math.radians(a) for a in rot), scale)


def pose(m, opt, jaw=1.0, alive=1.0, eyes=None, sq=1.0, hop=0.0, fwd=0.0, tilt=0.0, roll=0.0, yaw=0.0, blink=0.0,
         look=(0, 0), lick=0.0, sway=0.0, limp=0.0, grow=None, teeth=None):
    """jaw: 1 = resting open. alive: 0 = nothing to see from outside."""
    p = Pose()
    S = m.S
    eyes = alive if eyes is None else eyes
    teeth = alive if teeth is None else teeth
    grow = alive if grow is None else grow
    p.put('root', loc=(0, -fwd * S, hop * S))
    w = 1 / math.sqrt(max(sq, .2))
    # leaning over goes over the edge it stands on, so no corner sinks into the floor
    front, back, side = m.foot
    lift = ((front if tilt > 0 else back) * abs(math.sin(math.radians(tilt))) + side * abs(math.sin(math.radians(roll)))) * w
    p.put('body', loc=(0, 0, lift), rot=(tilt, roll, yaw), scale=(w, w, sq))
    p.put('jaw', rot=(-m.open * jaw, 0, 0))
    g = .003 + .997 * ease(alive * 3)     # asleep, all flesh shrinks to a dot inside the prop
    for b in ('gum_low', 'gum_up'):
        p.put(b, scale=(g, g, g))
    for b in ('teeth_low', 'teeth_up'):
        p.put(b, scale=(1, 1, max(teeth, .02)))
    if opt.tongue:
        n = 8
        size = max(grow, .02)
        lip = m.tlip / (m.tl * size)      # part of the tongue that lies in the mouth: all of it while it is small
        last = 0
        bend = []
        for i in range(n):
            t = (i + .5) / n
            a = -13 * (1 - limp) * min(1, t / max(lip * .6, .1)) if t < lip * .92 else 78 * ease((t - lip * .92) / .30) + limp * 8
            if t > lip:
                a -= lick * 95 * ease((t - lip) / (1 - lip + 1e-6))
            bend.append(a)
        bend = above_floor(m, bend, sq, tilt, hop * S + lift, size)
        for i, a in enumerate(bend):
            t = (i + .5) / n
            z = sway * 9 * math.sin(TAU * (t * .55 - .12)) * t
            k = max(grow, .02)
            p.put(f'tongue_{i + 1}', rot=(a - last, 0, z), scale=(k, k, k) if i == 0 else (1, 1, 1))
            last = a
    for i, (c, r, sink) in enumerate(m.eyes, 1):
        e = f'eye_{i}'
        k = max(eyes, .01)
        p.put(e, loc=tuple(q * (1 - min(eyes, 1)) for q in sink), scale=(k, k, k))
        side = -1 if c[0] < m.xc else 1
        p.put(e + '_ball', rot=(look[1] - 3, 0, look[0]))
        brow = 13 * side if abs(c[0] - m.xc) > r * .3 else 0
        b = min(1, max(0, blink if i < 3 else blink * .8))
        up = -(54 - (i * 7 % 11)) * (1 - b)
        p.put(e + '_lid_up', rot=(up, brow * (1 - b), 0))
        p.put(e + '_lid_low', rot=(40 * (1 - b), 0, 0))
    return p


def above_floor(m, bend, sq, tilt, lift, size=1.0):
    """Bend the tongue up until it stays above the floor and above what sticks out below the mouth."""
    step, thick = m.tl * size / len(bend), .05 * m.S * size
    si, co = math.sin(math.radians(tilt)), math.cos(math.radians(tilt))
    mid = (m.yback + m.yfront) / 2

    def fits(k):
        y, z = m.ty, m.tz
        for a in bend:
            a = math.radians(a if a < 0 else a * k)
            y, z = y - math.cos(a) * step, z - math.sin(a) * step
            if z < m.floor + (thick if m.floor else 0) or (z * co * sq + (y - mid) * si + lift) < thick:
                return False
        return True
    if fits(1):
        return bend
    lo, hi = -.4, 1                       # below zero: curl up, for a mouth close to the floor
    for _ in range(9):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if fits(k) else (lo, k)
    return [a if a < 0 else a * lo for a in bend]


def clip_pose(name, t, m, opt):
    a = t * TAU
    if name == 'Disguise':
        return pose(m, opt, jaw=0, alive=0)
    if name == 'Idle':
        lx = curve(t, (0, 0), (.08, 0), (.16, 20), (.40, 20), (.48, -18), (.78, -18), (.88, 0), (1, 0))
        return pose(m, opt, jaw=1 + .16 * math.sin(a), sq=1 + .022 * math.sin(a), look=(lx, 3 * math.sin(a)),
                    blink=max(bump(t, .44, .035), bump(t, .92, .035)), sway=math.sin(a), lick=.25 * bump(t, .62, .2), roll=.8 * math.sin(a))
    if name == 'Wake':
        shake = math.sin(t * 95) * 2.2 * (bump(t, .10, .08) + bump(t, .27, .08) * 1.6)
        al = curve(t, (0, 0), (.32, 0), (.52, 1), (1, 1))
        return pose(m, opt, alive=al, jaw=curve(t, (0, 0), (.06, 0), (.10, .14), (.16, 0), (.22, 0), (.27, .2), (.34, .02), (.52, 1.75), (.66, .75), (.80, 1.12), (1, 1)),
                    roll=shake, eyes=curve(t, (0, 0), (.42, 0), (.58, 1.18), (.70, .95), (.8, 1), (1, 1)), blink=curve(t, (0, 1), (.60, 1), (.72, 0), (1, 0)),
                    grow=curve(t, (0, 0), (.40, 0), (.62, 1.1), (.78, 1), (1, 1)), teeth=curve(t, (0, 0), (.36, 0), (.50, 1.12), (.6, 1), (1, 1)),
                    hop=.22 * bump(t, .46, .10), sq=curve(t, (0, 1), (.30, 1), (.37, .86), (.46, 1.12), (.56, .88), (.68, 1.04), (.8, 1), (1, 1)))
    if name == 'Hide':
        al = curve(t, (0, 1), (.30, 1), (.58, 0), (1, 0))
        return pose(m, opt, alive=al, jaw=curve(t, (0, 1), (.15, 1.25), (.58, 0), (1, 0)), blink=curve(t, (0, 0), (.18, 1), (1, 1)),
                    eyes=curve(t, (0, 1), (.15, 1), (.42, 0), (1, 0)), grow=curve(t, (0, 1), (.10, 1), (.40, 0), (1, 0)),
                    sq=curve(t, (0, 1), (.52, 1.05), (.62, .93), (.75, 1.02), (.88, 1), (1, 1)))
    if name == 'Hop':
        air = max(0, math.sin(math.pi * min(1, max(0, (t - .22) / .52)))) if .22 < t < .74 else 0
        return pose(m, opt, hop=.42 * air, sq=curve(t, (0, 1), (.15, .80), (.28, 1.14), (.50, 1.03), (.72, 1.08), (.82, .82), (1, 1)),
                    jaw=curve(t, (0, 1), (.15, .45), (.45, 1.55), (.74, 1.3), (.84, .35), (1, 1)), tilt=curve(t, (0, 0), (.15, 5), (.34, -9), (.72, 5), (.86, 4), (1, 0)),
                    lick=curve(t, (0, 0), (.45, .7), (.80, -.05), (1, 0)), look=(0, 4 * math.sin(math.pi * t)))
    if name == 'Chomp':
        return pose(m, opt, jaw=curve(t, (0, 1), (.30, 2.1), (.42, 2.2), (.50, .22), (.56, .34), (.62, .2), (.70, .34), (1, 1)),
                    fwd=curve(t, (0, 0), (.30, -.16), (.38, -.16), (.50, .75), (.70, .72), (1, 0)), hop=.26 * bump(t, .43, .09) + .10 * bump(t, .85, .12),
                    tilt=curve(t, (0, 0), (.30, -13), (.38, -13), (.50, 13), (.70, 8), (1, 0)), sq=curve(t, (0, 1), (.28, .84), (.42, 1.14), (.52, .88), (.62, 1), (1, 1)),
                    yaw=9 * math.sin((t - .52) * 60) * bump(t, .61, .09), lick=curve(t, (0, 0), (.30, .9), (.46, .9), (.56, .1), (1, 0)),
                    grow=curve(t, (0, 1), (.36, 1), (.47, .45), (.66, .45), (.9, 1), (1, 1)), blink=curve(t, (0, 0), (.40, 0), (.49, .75), (.66, .6), (.8, 0), (1, 0)))
    if name == 'Hurt':
        k = curve(t, (0, 0), (.16, 1), (.35, .75), (1, 0))
        return pose(m, opt, fwd=-.24 * k, tilt=-12 * k, jaw=1 + .8 * k, sq=1 - .10 * k, blink=curve(t, (0, 0), (.14, 1), (.6, 1), (.9, 0), (1, 0)),
                    lick=.6 * k, yaw=6 * math.sin(t * 40) * k)
    if name == 'Death':
        k = curve(t, (0, 0), (.45, 1), (1, 1))
        sag = curve(t, (0, 1), (.12, 1.08), (.42, .74), (.54, .84), (.68, .78), (1, .78))
        return pose(m, opt, jaw=curve(t, (0, 1), (.18, 2.0), (.50, .35), (.62, .60), (.78, .48), (1, .48)), sq=sag, limp=k, blink=curve(t, (0, 0), (.30, .5), (.55, 1), (1, 1)),
                    roll=5 * curve(t, (0, 0), (.45, 1.3), (.6, .9), (1, 1)), look=(0, -30 * k), hop=.10 * bump(t, .13, .10))
    raise KeyError(name)


def make_all(context, rig, m, opt, name):
    fps = context.scene.render.fps / context.scene.render.fps_base
    rig.animation_data_create()
    acts = []
    for clip, sec, loop in CLIPS:
        n = max(2, round(sec * fps))
        act = bpy.data.actions.new(f'{name}_{clip}')
        act.use_fake_user = True
        act['mimic_loop'] = loop
        act['mimic_clip'] = clip
        act['mimic_id'] = rig['mimic_id']
        rig.animation_data.action = act
        step = max(1, round(fps / 24))
        frames = sorted(set(range(0, n + 1, step)) | {n})
        tracks = {}
        for f in frames:
            for b, trs in clip_pose(clip, f / n, m, opt).items():
                for path, val in zip(('location', 'rotation_euler', 'scale'), trs):
                    for i, x in enumerate(val):
                        tracks.setdefault((b, path, i), []).append(x)
        for f_curves, key, vals in fcurves_for(rig, act, tracks):
            fc = f_curves.new(f'pose.bones["{key[0]}"].{key[1]}', index=key[2]) if not hasattr(f_curves, 'ensure') else \
                f_curves.ensure(f'pose.bones["{key[0]}"].{key[1]}', index=key[2])
            still = max(vals) - min(vals) < 1e-7
            fr, va = ([0], vals[:1]) if still else (frames, vals)
            fc.keyframe_points.add(len(fr))
            fc.keyframe_points.foreach_set('co', [c for pair in zip(fr, va) for c in pair])
            for k in fc.keyframe_points:
                k.interpolation = 'LINEAR'
            fc.update()
        act.use_frame_range = True
        act.frame_start, act.frame_end = 0, n
        act.use_cyclic = loop
        acts.append(act)
    show(context, rig, next(a for a in acts if a['mimic_clip'] == 'Idle'))
    return acts


def fcurves_for(rig, act, tracks):
    """Works with the old (4.2) and the new (4.4 and later) way Blender stores actions."""
    if hasattr(act, 'slots'):
        slot = act.slots.new(id_type='OBJECT', name=rig.name)
        layer = act.layers.new('Layer')
        strip = layer.strips.new(type='KEYFRAME')
        fcs = strip.channelbag(slot, ensure=True).fcurves
        rig.animation_data.action_slot = slot
    else:
        fcs = act.fcurves
    for k, v in tracks.items():
        yield fcs, k, v


def of_rig(rig):
    """The clips that belong to this mimic, by clip name."""
    k = rig.get('mimic_id')
    return {a['mimic_clip']: a for a in bpy.data.actions if k and a.get('mimic_id') == k}


def show(context, rig, act):
    rig.animation_data.action = act
    if hasattr(act, 'slots') and len(act.slots):
        rig.animation_data.action_slot = act.slots[0]
    sc = context.scene
    # the preview range, so the start and end of your own scene stay as they are
    sc.use_preview_range = True
    sc.frame_preview_start, sc.frame_preview_end = 0, int(act.frame_end) - (1 if act.use_cyclic else 0)
    sc.frame_set(0)
