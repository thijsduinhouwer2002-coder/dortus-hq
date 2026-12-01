"""Exploded view: the pieces stand a little apart in the viewport (delta_location), the mesh stays put.
echte_plek sets the shift to zero for a moment, so the export always has the real position."""
from contextlib import contextmanager

import bpy
from mathutils import Vector

from .eigenschappen import eenheid_per_mm

FACTOR = 0.25  # each piece moves this part of its distance from the middle outward


def stukken(scene):
    return [o for o in scene.objects if o.get("sj_stuk")]


def zet(scene):
    from . import clip
    clip.wis(scene)  # #722: the toggle (and a new split) ends an Assemble clip
    u = eenheid_per_mm(scene)
    aan = scene.split_joints.uit_elkaar
    midden = Vector(scene.get("sj_midden_mm", (0.0, 0.0, 0.0)))
    for o in stukken(scene):
        if aan:
            o.delta_location = (Vector(o.get("sj_midden_mm", midden)) - midden) * FACTOR * u
        else:
            o.delta_location = (0.0, 0.0, 0.0)


def _actie_af(o):
    """#722: an Assemble clip animates delta_location; take the action off, or the next update puts it back."""
    ad = o.animation_data
    act = ad.action if ad else None
    if act is None:
        return None
    slot = getattr(ad, "action_slot", None)
    ad.action = None
    return act, slot


def _actie_terug(o, bewaard):
    if bewaard is None:
        return
    act, slot = bewaard
    ad = o.animation_data or o.animation_data_create()
    ad.action = act
    if slot is not None and getattr(ad, "action_slot", None) != slot:
        try:
            ad.action_slot = slot
        except (TypeError, AttributeError, RuntimeError):
            pass


@contextmanager
def echte_plek(lijst):
    oud = [tuple(o.delta_location) for o in lijst]
    acties = [_actie_af(o) for o in lijst]
    for o in lijst:
        o.delta_location = (0.0, 0.0, 0.0)
    bpy.context.view_layer.update()
    try:
        yield
    finally:
        for o, d, a in zip(lijst, oud, acties):
            try:
                _actie_terug(o, a)
                o.delta_location = d
            except ReferenceError:  # a piece that was replaced in the meantime (free cut)
                pass
        bpy.context.view_layer.update()
