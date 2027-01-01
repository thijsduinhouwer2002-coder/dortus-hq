"""#953 (Shino, VRoid): een heup die niet kan, mag nooit twee dijen aan elkaar laten.

Gezien in proef #932 (Sendagaya Shino, 30 cm): de rechterheup werd overgeslagen en beide dijen zaten in één deel,
zodat de benen niet los konden. Twee dingen:
- beide_dijen: zit een punt midden in de linkerdij en een punt midden in de rechterdij in hetzelfde deel? Dan is de
  figuur fout. Figure from rig draait daarmee een heupsnede terug die beide dijen meeneemt, en de levering
  (levering/maak_kit.py) en de toets (e2e/toetsen_vroid_dijen.py) falen erop.
- heup_lijm: lukt aan de heup geen kogel en geen scharnier, dan toch een vlakke naad dwars door de dij, net onder het
  kruis, alleen aan de kant van dit been. De dij wordt een eigen deel; de koper lijmt de naad ("glue this joint").
"""
import bpy
from mathutils import Vector

LIJM_TEKST = "glued seam: no room for a moving joint here, glue this joint"


def dij_punten(arm):
    """{"Left": punt, "Right": punt}: op 60% van heupkop naar knie (wereld), onder het kruis. Alleen herkende heupen
    met een kindbot (de knie)."""
    from .rig import herken, knie_kanten, ouders_van
    knie = knie_kanten((pb.name for pb in arm.pose.bones), ouders_van(arm))
    mw = arm.matrix_world
    uit = {}
    for pb in arm.pose.bones:
        h = herken(pb.name, knie)
        if h is None or h[0] != "HIP" or not pb.children:
            continue
        kant = h[1].split()[0]
        if kant in uit:
            continue
        kop = mw @ pb.head
        k = min([mw @ c.head for c in pb.children], key=lambda v: v.z)
        uit[kant] = kop + 0.6 * (k - kop)
    return uit


def _binnen(bvh, punt):
    """Punt in de mesh: normaal van het dichtstbijzijnde punt en straaltelling in drie richtingen moeten het eens zijn
    (zoals rig.binnen_streng, maar met één BVH per deel)."""
    from .rig import _snijpunten
    plek, normaal, _i, _a = bvh.find_nearest(punt)
    if plek is None or (punt - plek).dot(normaal) >= 0:
        return False
    richtingen = (Vector((0.5774, 0.5774, 0.5774)), Vector((-0.7071, 0.1, -0.7)).normalized(),
                  Vector((0.13, -0.98, 0.17)).normalized())
    return sum(_snijpunten(bvh, punt, r) % 2 for r in richtingen) >= 2


def beide_dijen(context, arm, delen):
    """Het deel (object) waarin beide dijen zitten, of None. Zonder twee herkende heupen: None."""
    from .rig import bvh_van
    p = dij_punten(arm)
    if len(p) < 2:
        return None
    dg = context.evaluated_depsgraph_get()
    for d in delen:
        if d is None or d.type != "MESH" or not d.data.polygons:
            continue
        bvh = bvh_van(d, dg, echt=True)  # 23 dec: met Exploded view stond deel B verschoven en telde de dij niet
        if all(_binnen(bvh, q) for q in p.values()):
            return d
    return None


def _voet(arm, pb, knie):
    """De enkel (laagste kop onder de knie), of recht onder de knie als de rig daar geen bot meer heeft."""
    k = min(pb.children, key=lambda c: (arm.matrix_world @ c.head).z)
    lager = [arm.matrix_world @ c.head for c in k.children if (arm.matrix_world @ c.head).z < knie.z]
    return min(lager, key=lambda v: v.z) if lager else arm.matrix_world @ k.tail


def _snijdoos(context, naam, midden, maat):
    import bmesh
    me = bpy.data.meshes.new(naam)
    b = bmesh.new()
    bmesh.ops.create_cube(b, size=1.0)
    b.to_mesh(me)
    b.free()
    ob = bpy.data.objects.new(naam, me)
    context.scene.collection.objects.link(ob)
    ob.location, ob.scale = midden, maat
    return ob


def _pas_toe(context, ob, doos, operatie):
    mod = ob.modifiers.new("cj_lijm", "BOOLEAN")
    mod.operation, mod.object, mod.solver = operatie, doos, "EXACT"
    for o in [o for o in context.view_layer.objects if o is not None]:
        o.select_set(False)
    ob.select_set(True)
    context.view_layer.objects.active = ob
    bpy.ops.object.modifier_apply(modifier=mod.name)


def klein_weg(me, max_deel=0.05):
    """Houd alleen het grootste stuk als de andere samen klein zijn (rokflarden of haarpunten in de doos, op Shino 1 tot
    3 extra stukken). Anders niets doen: dan faalt de toets op stukken en gaat alles terug."""
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    eilanden, gezien = [], set()
    for v in bm.verts:
        if v.index in gezien:
            continue
        rij, eiland = [v], [v]
        gezien.add(v.index)
        while rij:
            w = rij.pop()
            for e in w.link_edges:
                o = e.other_vert(w)
                if o.index not in gezien:
                    gezien.add(o.index)
                    rij.append(o)
                    eiland.append(o)
        eilanden.append(eiland)
    eilanden.sort(key=len, reverse=True)
    rest = sum(len(e) for e in eilanden[1:])
    if rest <= max_deel * len(bm.verts):
        bmesh.ops.delete(bm, geom=[v for e in eilanden[1:] for v in e], context="VERTS")
        bm.to_mesh(me)
    bm.free()


def las(ob, u):
    """1 jan 2027 (toetspop met dijen tegen elkaar, voxel 1 mm): de boolean gaf 4 open randen ver van de naad, bij de schouder:
    twee punten op precies dezelfde plek (GEZIEN). De naad viel weg en daarna ook de andere heup. Zulke punten aan een open
    rand weer samen; blijft er iets open, dan weigert heup_lijm zoals altijd."""
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    punten = list({v for e in bm.edges if len(e.link_faces) != 2 for v in e.verts})
    if punten:
        bmesh.ops.remove_doubles(bm, verts=punten, dist=0.001 * u)
        bm.to_mesh(ob.data)
    bm.free()


def heup_lijm(context, arm, pb, mesh, fig, naam):
    """Vlakke naad dwars door de dij van deze heup, net onder het kruis, alleen aan de kant van dit been (de doos
    begint in het midden tussen de benen). Geeft True als de dij nu een eigen, gesloten deel is; anders alles terug."""
    from .rig import deel_met, stukken, lid_naam
    from ..eigenschappen import eenheid_per_mm
    from ..gesloten import is_gesloten
    u = eenheid_per_mm(context.scene)
    mw = arm.matrix_world
    if not pb.children:
        return False
    heup = mw @ pb.head
    knie = min([mw @ c.head for c in pb.children], key=lambda v: v.z)
    if heup.z - knie.z < 6 * u:
        return False
    x_mid = mw.translation.x
    kant = 1.0 if heup.x >= x_mid else -1.0
    dij = heup + 0.6 * (knie - heup)
    delen = [o for o in context.scene.objects if o.type == "MESH" and o.visible_get()
             and (o is mesh or o.get("cj_figuur") == fig)]
    doel = deel_met(context, delen, dij)
    if doel is None:
        return False
    kruis = context.scene.get("cj_kruis_z")
    z = heup.z - 0.30 * (heup.z - knie.z)
    if kruis is not None:
        z = min(z, kruis - 1.5 * u)
    z = max(z, knie.z + 0.35 * (heup.z - knie.z))  # ruim boven de knie (die snede is er al)
    breed = abs(heup.x - x_mid) * 3 + 25 * u  # alleen dit been, geen hand of mouw ver naast de figuur
    onder = knie.z - 10 * u
    # 31 dec (Mech Suit, keuring 1.2.35): zit de scheen nog aan de dij (knie overgeslagen), dan sneed de doos hem bij de
    # knie af en bleef hij als los stuk zweven in het deel van de romp. Dan gaat de doos door tot onder de voet.
    if deel_met(context, delen, knie + 0.4 * (_voet(arm, pb, knie) - knie)) is doel:
        onder = min((doel.matrix_world @ Vector(c)).z for c in doel.bound_box) - 1 * u
    doos = _snijdoos(context, "cj_lijm_doos", (x_mid + kant * breed / 2, heup.y, (z + onder) / 2),
                     (breed, 80 * u, z - onder))
    context.view_layer.update()
    oud, waren = doel.data.copy(), stukken(doel)
    dij_me = doel.data.copy()
    dij_ob = bpy.data.objects.new(f"{fig} {naam} thigh", dij_me)
    context.scene.collection.objects.link(dij_ob)
    dij_ob.matrix_world = doel.matrix_world.copy()
    for k in list(dij_ob.keys()):
        del dij_ob[k]
    ok = False
    try:
        _pas_toe(context, dij_ob, doos, "INTERSECT")
        if dij_me.polygons and stukken(dij_ob) > 1:
            klein_weg(dij_me)
        if dij_me.polygons and stukken(dij_ob) == 1 and is_gesloten(dij_ob)[0]:
            for m in list(doel.modifiers):
                if m.type == "BOOLEAN":
                    doel.modifiers.remove(m)
            _pas_toe(context, doel, doos, "DIFFERENCE")
            las(doel, u)
            ok = is_gesloten(doel)[0] and stukken(doel) <= waren and deel_met(context, [doel, dij_ob], dij) is dij_ob
    finally:
        bpy.data.objects.remove(doos)
    if not ok:
        bpy.data.objects.remove(dij_ob)
        if dij_me.users == 0:
            bpy.data.meshes.remove(dij_me)
        kapot = doel.data
        doel.data = oud
        if kapot is not oud and kapot.users == 0:
            bpy.data.meshes.remove(kapot)
        context.view_layer.update()
        return False
    bpy.data.meshes.remove(oud)
    dij_ob["cj_figuur"] = fig
    dij_ob["cj_deel"] = "LIJM"
    dij_ob["cj_lid"] = lid_naam("HIP", naam) or "thigh"
    dij_ob["cj_lijm_naad"] = naam
    if not doel.get("cj_lid"):
        doel["cj_lid"] = "body"
    if not doel.get("cj_deel"):
        doel["cj_deel"] = "A"
    context.view_layer.update()
    return True
