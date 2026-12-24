"""Click Bind: keep the work that is already on a mesh. Old weights go into a copy of the mesh before anything is
written. The same weights are saved once: binding again without painting in between makes no new copy."""
import hashlib
import re

import bpy
import numpy as np

KOPIE = "click_bind_copy"       # on a saved copy: fingerprint of its weights and shape
EIGEN = "click_bind_weights"    # on a bound mesh: fingerprint of the weights Click Bind wrote
ACHTER = " before Click Bind"
VAST = 0.99                     # a vertex with at least this share on a socket bone is part of a prop, not skin


def lees(obj, namen):
    """{group name: (vertex numbers, weights)} for the groups in namen that hold any weight."""
    nr = {g.index: g.name for g in obj.vertex_groups if g.name in namen}
    uit = {}
    if nr:
        for i, vtx in enumerate(obj.data.vertices):
            for g in vtx.groups:
                if g.weight > 0 and g.group in nr:
                    p, w = uit.setdefault(nr[g.group], ([], []))
                    p.append(i)
                    w.append(g.weight)
    return {n: (np.array(p, dtype=np.int32), np.array(w, dtype=np.float32)) for n, (p, w) in uit.items()}


def afdruk(oud, me=None):
    """Fingerprint of the weights, and of the shape if a mesh is given."""
    h = hashlib.sha1()
    for n in sorted(oud):
        h.update(n.encode(errors="surrogateescape") + b"\0" + oud[n][0].tobytes() + oud[n][1].tobytes())
    if me is not None:
        co = np.zeros(len(me.vertices) * 3, dtype=np.float32)
        me.vertices.foreach_get("co", co)
        h.update(co.tobytes())
    return h.hexdigest()


def _zelfde(me, namen, merk):
    """Is this saved copy still what it was? A mesh only shows its group names through an object."""
    tijdelijk = bpy.data.objects.new("cb_read", me)
    try:
        return afdruk(lees(tijdelijk, namen), me) == merk
    finally:
        bpy.data.objects.remove(tijdelijk)


def bewaar(obj, oud, namen):
    """Save the old weights in a copy of the mesh. Returns the name of that copy, or None if there is nothing to save."""
    me = obj.data
    if not oud or me.get(EIGEN) == afdruk(oud):
        return None
    merk = afdruk(oud, me)
    for m in bpy.data.meshes:
        if m != me and m.library is None and m.get(KOPIE) == merk and _zelfde(m, namen, merk):
            m.use_fake_user = True
            return m.name
    naam = re.sub(re.escape(ACHTER) + r"(\.\d+)?$", "", obj.name)
    if me.get(KOPIE):  # the user went back to a saved copy: this mesh gets its normal name, the new copy the other one
        del me[KOPIE]
        me.use_fake_user = False
        me.name = naam
    kopie = me.copy()
    kopie.name = naam.encode(errors="ignore")[:40].decode(errors="ignore") + ACHTER  # Blender 4.2 cuts names at 63 bytes
    kopie.use_fake_user = True  # stays in the file although no object uses it
    kopie[KOPIE] = merk
    if EIGEN in kopie:
        del kopie[EIGEN]
    return kopie.name


def vast_op(oud, sockets, n):
    """{socket bone: vertices} that hang fully on that socket, such as a sword. They stay where they are."""
    tot = np.zeros(n, dtype=np.float32)
    for p, w in oud.values():
        tot[p] += w
    uit = {s: oud[s][0][oud[s][1] >= VAST * tot[oud[s][0]]] for s in sockets if s in oud}
    return {s: p for s, p in uit.items() if len(p)}


def ruim(obj, oud, skip, vast):
    """Take old weights off the skipped bones, otherwise they still pull on the skin. The groups themselves stay.
    Returns the names of the bones that lost weights."""
    uit = set()
    for n in skip:
        if n not in oud:
            continue
        weg = np.setdiff1d(oud[n][0], vast.get(n, []))
        if len(weg):
            obj.vertex_groups[n].remove(weg.tolist())
            uit.add(n)
    return uit


def modifier(obj, arm):
    """The Armature modifier for this rig: its own one, else an empty one, else a new one. Never one of another rig."""
    mods = [m for m in obj.modifiers if m.type == "ARMATURE"]
    mod = next((m for m in mods if m.object == arm), None) or next((m for m in mods if m.object is None), None) \
        or obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    return mod
