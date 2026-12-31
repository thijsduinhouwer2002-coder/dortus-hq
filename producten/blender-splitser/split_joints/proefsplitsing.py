"""Cuts the model for real on a few candidate plans, before one of them is chosen (uit_hoofd.py).

The search counts on a coarse voxel grid. Two parts that only touch look like one there, and a crumb of a millimeter is
invisible. So the last word is the same work Split does: cut the cells, look for loose chunks (brokken.py), place the
connectors (verbind_3d.py). Review of 29 dec 2026: a skirt of 52 cm3 ended up without a single pin."""
import bpy

from . import brokken, controle, plan, verbind_3d

KRUIM_MM3 = 1000.0   # a part smaller than this (a cube of 10 mm) is a crumb
LIJM_DEEL = 0.05     # so much more of the model may hang on glue only than with the plan through the head: a forearm, no more


def tel(punten, tri, snedes, bed, u, opties, solver, hele_delen):
    """{"los": share of the volume in parts without any connector, "kruimels": parts under KRUIM_MM3} for these cuts
    ([(axis, mm)]), or None when cutting does not work out here: then Split has its own way around."""
    from .splitsen import snij_cellen, weg
    from .huid import als_object
    lijst, grenzen = plan.cellen(tuple(punten.min(axis=0)), tuple(punten.max(axis=0)), snedes)
    hulp = bpy.data.collections.new("sj_proef")
    bpy.context.scene.collection.children.link(hulp)
    try:
        ruw, cellen = snij_cellen(als_object(punten, tri, u, hulp), lijst, [len(g) - 1 for g in grenzen], u, hulp, solver)
        if len(ruw) < 2:
            return None
        delen = brokken.regel(ruw, grenzen, bed, u, hulp, solver, True) if hele_delen else None
        if delen is not None:
            ruw = delen.ruw
        gaten = verbind_3d.plan_alles(punten, tri, cellen, {k: i + 1 for i, k in enumerate(ruw)}, grenzen, opties, False,
                                      delen)[0]
        vol = {k: abs(controle.volume_mm3(o, u)) for k, o in ruw.items()}
        return {"los": sum(x for k, x in vol.items() if not gaten.get(k)) / max(sum(vol.values()), 1e-9),
                "kruimels": sum(1 for x in vol.values() if x < KRUIM_MM3)}
    finally:
        for o in list(hulp.objects):
            weg(o)
        bpy.data.collections.remove(hulp)


def slechter(nieuw, oud):
    """True when this plan is no fair trade for the plan through the head."""
    if nieuw is None or oud is None:
        return nieuw is None
    return nieuw["los"] > oud["los"] + LIJM_DEEL or nieuw["kruimels"] > oud["kruimels"]
