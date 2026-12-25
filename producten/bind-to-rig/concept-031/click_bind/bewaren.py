"""Click Bind: keep the work that is already on a mesh. Old weights go into a copy of the mesh before anything is
written. The same weights are saved once: binding again without painting in between makes no new copy. Other rigs and
props on a socket are left alone here too."""
import hashlib
import re

import bpy
import numpy as np

from .huid import _randen, stukken

KOPIE = "click_bind_copy"       # on a saved copy: fingerprint of its weights and shape
EIGEN = "click_bind_weights"    # on a bound mesh: fingerprint of the weights Click Bind wrote
ACHTER = " before Click Bind"
VAST = 0.99                     # a loose piece is a prop on a socket if every vertex has at least this share there
MIN_PROP = 4                    # fewer connected vertices than this is a stray point, not a prop
VERVANGT = 0.75                 # another rig with at least this share of the bone names is an older version of this rig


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


def bewaar(obj, oud, namen, altijd=False):
    """Save the old weights in a copy of the mesh. Returns the name of that copy, or None if there is nothing to save.
    Our own untouched result needs no copy, unless altijd: it was made for another rig."""
    me = obj.data
    if not oud or (me.get(EIGEN) == afdruk(oud) and not altijd):
        return None
    merk = afdruk(oud, me)
    for m in bpy.data.meshes:
        if m != me and m.library is None and m.get(KOPIE) == merk and _zelfde(m, namen, merk):
            m.use_fake_user = me.use_fake_user = True
            return m.name
    naam = re.sub(re.escape(ACHTER) + r"(\.\d+)?$", "", obj.name)
    if me.get(KOPIE):  # the user went back to a saved copy: this mesh gets its normal name, the new copy the other one
        del me[KOPIE]
        me.name = naam
    kopie = me.copy()
    kopie.name = naam.encode(errors="ignore")[:40].decode(errors="ignore") + ACHTER  # Blender 4.2 cuts names at 63 bytes
    # both stay in the file, also when no object uses them: whoever goes back to the copy keeps the new mesh as well
    kopie.use_fake_user = me.use_fake_user = True
    kopie[KOPIE] = merk
    if EIGEN in kopie:
        del kopie[EIGEN]
    return kopie.name


def _losse_stukken(obj):
    """Label per vertex: which loose piece it is in. Faces that only came apart at a hard edge or UV seam share a whole
    edge, so they count as one piece. A sword that touches the hand in a single point does not."""
    me = obj.data
    n = len(me.vertices)
    co = np.zeros(n * 3, dtype=np.float32)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    plek = np.unique(np.round(co / max(float(np.ptp(co, axis=0).max()) * 1e-5, 1e-12)).astype(np.int64), axis=0,
                     return_inverse=True)[1].reshape(-1)
    e = _randen(me)
    if not len(e):
        return np.arange(n)
    e = np.take_along_axis(e, np.argsort(plek[e], axis=1, kind="stable"), axis=1)  # same direction for the same two places
    _, eerste, nr = np.unique(plek[e], axis=0, return_index=True, return_inverse=True)
    zelfde = np.stack([e[:, 0], e[eerste[nr.reshape(-1)], 0]], axis=1)
    return np.unique(stukken(n, np.concatenate([e, zelfde])), return_inverse=True)[1].reshape(-1)


def vast_op(obj, oud, sockets):
    """{socket bone: vertices} of whole loose pieces that hang fully on that socket, such as a sword. They stay where
    they are. Skin that got weight from a socket is not a loose piece, so it is bound like the rest."""
    sockets = [s for s in sockets if s in oud]
    if not sockets:
        return {}
    n = len(obj.data.vertices)
    tot = np.zeros(n, dtype=np.float32)
    for p, w in oud.values():
        tot[p] += w
    stuk = _losse_stukken(obj)
    grootte, uit = np.bincount(stuk), {}
    for s in sockets:
        p, w = oud[s]
        aan = np.zeros(n, dtype=bool)
        aan[p] = w >= VAST * tot[p]
        heel = (np.bincount(stuk, weights=aan) == grootte) & (grootte >= MIN_PROP)
        if heel.any():
            uit[s] = np.flatnonzero(heel[stuk])
    return uit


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


def andere_rigs(obj, arm, namen):
    """[(rig, bone names it shares with namen)] for every other rig that moves this mesh. Shared names matter: both
    rigs would then use the same vertex groups."""
    uit = []
    for m in obj.modifiers:
        if m.type == "ARMATURE" and m.object is not None and m.object != arm and all(m.object != r for r, _ in uit):
            uit.append((m.object, [b.name for b in m.object.data.bones if b.use_deform and b.name in namen]
                        if m.use_vertex_groups else []))
    return uit


def vervangt(gedeeld, namen):
    """Does the chosen rig replace the other one? Yes if that one has most of the same bones. A face rig shares a few."""
    return bool(gedeeld) and len(gedeeld) >= VERVANGT * len(namen)


def modifier(obj, arm, vervangen=()):
    """The Armature modifier for this rig: its own one, else the one of a rig it replaces, else an empty one, else a new
    one. Modifiers of replaced rigs do not stay behind, those of other rigs are not touched. Returns [(kind, object name)]
    with what the user should know."""
    mods = [m for m in obj.modifiers if m.type == "ARMATURE"]
    oud = [m for m in mods if any(m.object == r for r in vervangen)]
    mod = next((m for m in mods if m.object == arm), None) or next(iter(oud), None) \
        or next((m for m in mods if m.object is None), None) or obj.modifiers.new("Armature", "ARMATURE")
    for m in oud:
        if m != mod:
            obj.modifiers.remove(m)
    mod.object = arm
    # a modifier that was turned off would leave a character that does not move
    uit = []
    if not (mod.show_viewport and mod.use_vertex_groups):
        mod.show_viewport = mod.show_render = mod.use_vertex_groups = True
        uit.append(("aan", obj.name))
    if mod.vertex_group:
        uit.append(("masker", obj.name))
    if sum(m.type == "ARMATURE" and m.object == arm for m in obj.modifiers) > 1:
        uit.append(("dubbel", obj.name))
    return uit


def oude_ouder(obj, arm, vervangen, objs):
    """(kind, text) if binding takes this object away from a parent the user will miss: a bone, or something outside
    this character. None if nothing is lost."""
    p = obj.parent
    if p is None:
        return None
    if obj.parent_type == "BONE":
        return "bot", f"'{obj.name}' (was on '{obj.parent_bone}')"
    boven = arm
    while boven is not None:  # the rig itself, or something the rig is under as well
        if boven == p:
            return None
        boven = boven.parent
    return None if any(p == x for x in (*vervangen, *objs)) else ("ouder", f"'{obj.name}' (was '{p.name}')")
