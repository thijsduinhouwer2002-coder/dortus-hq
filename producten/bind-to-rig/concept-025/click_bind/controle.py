"""Click Bind: checks before binding. Anything unsafe is reported before the scene changes."""
from . import hulp


def _gelinkt(o):
    """Blender does not save changes to linked data, so new weights would be gone after reopening the file."""
    return o.library is not None or o.data.library is not None or o.data.override_library is not None


def _andere_rig(o, arm, namen):
    """(rig, bone names) of another rig that moves this mesh through the same vertex groups, or None."""
    for m in o.modifiers:
        if m.type == "ARMATURE" and m.object is not None and m.object != arm and m.use_vertex_groups:
            zelfde = [b.name for b in m.object.data.bones if b.use_deform and b.name in namen]
            if zelfde:
                return m.object, zelfde
    return None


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
        ander = _andere_rig(o, arm, eigen)
        if ander:
            uit.append(f"'{o.name}' already follows another rig, '{ander[0].name}', with the same bone names "
                       f"({', '.join(ander[1][:3])}). Remove that Armature modifier first, or bind to '{ander[0].name}'")
    return uit
