"""Click Bind: checks before binding. Anything unsafe is reported before the scene changes."""
import numpy as np
from mathutils import Vector

from . import bewaren, hulp


def _gelinkt(o):
    """Blender does not save changes to linked data, so new weights would be gone after reopening the file."""
    return o.library is not None or o.data.library is not None or o.data.override_library is not None


RUIM = 0.35     # the middle of an object may lie this share of the rig's size outside the rig (a cape, a halo, a sword)
TE_GROOT = 1.6  # an object more than this many times as large as the rig is a floor or a background


def _doos(objs):
    p = np.array([(o.matrix_world @ Vector(c))[:] for o in objs for c in o.bound_box])
    return p.min(axis=0), p.max(axis=0)


def _rigdoos(arm):
    p = np.array([(arm.matrix_world @ x)[:] for b in arm.data.bones if b.use_deform for x in (b.head_local, b.tail_local)])
    return p.min(axis=0), p.max(axis=0)


def ernaast(objs, arm):
    """Objects that do not belong to this rig: far away from it, or much larger, such as a floor. An object that touches
    the character stays (a big head on a small rig), and so does everything if the rest does not cover the rig."""
    kop = np.array([arm.matrix_world @ b.head_local for b in arm.data.bones])
    lo, hi = _rigdoos(arm)
    maat = max(float((hi - lo).max()), 1e-9)
    ver, uit = [], []
    for o in objs:
        a, b = _doos([o])
        weg = float(np.maximum((a + b) / 2 - hi, lo - (a + b) / 2).max())  # how far its middle lies outside the rig
        if float((b - a).max()) > TE_GROOT * maat:
            uit.append(o)
        elif weg > RUIM * maat:
            ver.append((o, a, b, weg))
    rest = [o for o in objs if o not in uit and o not in [v[0] for v in ver]]
    for _ in ver if rest else ():  # an eye touches the head and the head touches the body
        ra, rb = _doos(rest)
        bij = [o for o, a, b, weg in ver if o not in rest and weg <= maat
               and (a <= rb + 0.02 * maat).all() and (b >= ra - 0.02 * maat).all()]
        if not bij:
            break
        rest += bij
    uit += [v[0] for v in ver if v[0] not in rest]
    rest = [o for o in objs if o not in uit]
    if not uit or not rest:
        return []
    ra, rb = _doos(rest)
    return uit if ((kop > ra - 0.05 * maat) & (kop < rb + 0.05 * maat)).all(axis=1).mean() > 0.6 else []


def naast_rig(objs, arm):
    """Do the character and the rig lie apart? Then every weight would be nonsense."""
    lo, hi = _rigdoos(arm)
    a, b = _doos(objs)
    maat = max(float((hi - lo).max()), float((b - a).max()), 1e-9)
    return bool((a > hi + RUIM * maat).any() or (b < lo - RUIM * maat).any())


def in_pose(arm):
    """Is a bone of this rig posed?"""
    if arm.pose is None or arm.data.pose_position == "REST":
        return False
    return any((p.matrix.translation - p.bone.matrix_local.translation).length > 1e-3 * max(arm.dimensions.length, 1e-9)
               or p.matrix.to_quaternion().rotation_difference(p.bone.matrix_local.to_quaternion()).angle > 0.02
               for p in arm.pose.bones if p.bone.use_deform)


def problemen(objs, arm):
    """List of messages for the user. Empty means safe to bind."""
    uit = []
    if arm is None or arm.type != "ARMATURE" or not arm.data.bones:
        return ["the armature has no bones"]
    vervormend = {b.name for b in arm.data.bones if b.use_deform}
    if not vervormend:
        uit.append("no bone has Deform turned on (Bone Properties > Deform)")
    if not objs or not any(len(o.data.vertices) for o in objs):
        uit.append("select at least one mesh with vertices")
    elif not any(len(o.data.polygons) for o in objs):
        uit.append("the selected mesh has no faces")
    elif vervormend and naast_rig([o for o in objs if len(o.data.vertices)], arm):
        uit.append(f"the character and rig '{arm.name}' do not lie in the same place. Move the rig into the character first")
    eigen = vervormend - hulp.overslaan(arm)
    for o in objs:
        me = o.data
        if _gelinkt(o):
            uit.append(f"'{o.name}' is linked from another file, so Blender would not save its new weights. Use Object > "
                       "Relations > Make Local > Selected Objects and Data, or bind it in the original file")
            continue
        gebruikers = me.users - (1 if me.use_fake_user else 0)
        if gebruikers > 1:
            uit.append(f"'{o.name}' shares its mesh data with {gebruikers - 1} other object(s): "
                       "use Object > Relations > Make Single User first")
        slot = [g.name for g in o.vertex_groups if g.lock_weight and g.name in vervormend]
        if slot:
            uit.append(f"'{o.name}' has locked vertex groups ({', '.join(slot[:3])}): unlock them or work on a copy")
        spiegel = [m.name for m in o.modifiers if m.type == "MIRROR"]
        if spiegel:
            uit.append(f"'{o.name}' has a Mirror modifier ({spiegel[0]}): Click Bind uses the mesh without "
                       "modifiers, apply or remove the Mirror first")
        for rig, zelfde in bewaren.andere_rigs(o, arm, eigen):
            if zelfde and not bewaren.vervangt(zelfde, eigen):  # some shared names: both rigs would move the same weights
                botten = ", ".join(zelfde[:3]) + (f" and {len(zelfde) - 3} more" if len(zelfde) > 3 else "")
                uit.append(f"'{o.name}' also follows rig '{rig.name}', and both rigs have {botten}. To keep both rigs, turn off "
                           f"Deform on {'that bone' if len(zelfde) == 1 else 'those bones'} in '{rig.name}'. If '{arm.name}' "
                           f"replaces '{rig.name}', remove the Armature modifier of '{rig.name}' instead")
    return uit
