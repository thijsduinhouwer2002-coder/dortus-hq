"""Blijft er een stuk van het hoofd aan de romp vastzitten als de nek op het smalste punt gesneden is? (1.2.41)

2 jan 2027 (Wendigo van Halloween Rising, 300 mm, GEZIEN op het plaatje van opzij): de hals is het smalst net onder de schedel,
maar de onderkaak hangt daar 15 mm onder en zit aan de hals. De bovenkaak ging mee met het hoofd en de onderkaak bleef aan de
borst, zonder melding. De punten van het model weten zelf bij welk bot ze horen, dus dat is na te meten."""
from mathutils.bvhtree import BVHTree

KAAK = 0.03      # zoveel van de huid van het hoofd mag hooguit aan de romp blijven (sjaal van Xmas 13: 0,02; Wendigo: 0,05)
HEEL = 0.9       # zoveel van de kaak moet bij een lagere snede mee met het hoofd
DICHTBIJ = 0.6   # mm: zo dicht bij de huid van de romp hoort een vlak daarbij


def _hoofd(arm):
    """Namen van het hoofdbot en alles eronder (oren, kaak, staartjes), of None."""
    def diep(b):
        return len(b.parent_recursive)
    botten = [b for b in arm.data.bones if "head" in b.name.lower()]
    if not botten:
        return None
    b = min(botten, key=diep)
    return {b.name} | {k.name for k in b.children_recursive}


def huid(context, arm):
    """[(midden, oppervlak)] van de oorspronkelijke vlakken die bij het hoofd horen, in de wereld; [] als het niet te zien is."""
    namen = _hoofd(arm)
    if not namen:
        return []
    bron = [o for o in context.scene.objects if o.type == "MESH" and not o.get("cj_deel")]
    # Maakte de knop zelf een dichte kopie, dan heeft die geen gewichten; anders is het figuur zelf de bron.
    return (_huid(context, arm, namen, [o for o in bron if not o.get("cj_figuur")])
            or _huid(context, arm, namen, [o for o in bron if o.get("cj_figuur")]))


def _huid(context, arm, namen, bron):
    dg, uit = context.evaluated_depsgraph_get(), []
    for o in bron:
        # Niet vergelijken met arm zelf: de knop rekent met een rechtgezette kopie van het skelet (recht_bot.py).
        aan_bot = o.parent is not None and o.parent.type == "ARMATURE" and o.parent_type == "BONE"
        if not aan_bot and not any(m.type == "ARMATURE" and m.object and namen <= set(m.object.data.bones.keys()) for m in o.modifiers):
            continue
        groep = {g.index for g in o.vertex_groups if g.name in namen}
        if not (o.parent_bone in namen if aan_bot else groep):
            continue
        ev = o.evaluated_get(dg)
        me, w = ev.to_mesh(), ev.matrix_world.copy()
        hoort = [aan_bot or any(g.group in groep and g.weight > 0.5 * sum(h.weight for h in v.groups) for g in v.groups)
                 for v in me.vertices]
        co = [w @ v.co for v in me.vertices]
        for p in me.polygons:
            v = list(p.vertices)
            if sum(hoort[i] for i in v) * 2 <= len(v):
                continue
            for i in range(1, len(v) - 1):  # driehoeken, een gespiegeld of geschaald model klopt dan ook
                a, b, c = co[v[0]], co[v[i]], co[v[i + 1]]
                uit.append(((a + b + c) / 3, (b - a).cross(c - a).length / 2))
        ev.to_mesh_clear()
    return uit


def _vlakbij(deel, matrix, vlakken, u):
    me = deel.data
    bvh = BVHTree.FromPolygons([matrix @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    return [(p, s) for p, s in vlakken if bvh.find_nearest(p, DICHTBIJ * u)[0] is not None]


def op_romp(hoofdhuid, deel_a, midden, as_, straal, u):
    """De vlakken van het hoofd die aan de romp bleven, buiten de hals; [] als het minder dan KAAK van het hoofd is."""
    genoeg = KAAK * sum(s for _p, s in hoofdhuid)
    onder = [(p, s) for p, s in hoofdhuid if (p - midden).dot(as_) < -u
             and (p - midden - as_ * (p - midden).dot(as_)).length > 1.05 * straal]
    if sum(s for _p, s in onder) <= genoeg:
        return []
    vast = _vlakbij(deel_a, deel_a.matrix_world, onder, u)
    return vast if sum(s for _p, s in vast) > genoeg else []


def mee(kaak, deel_b, u):
    """Gaat de kaak (de vlakken uit op_romp) bij een lagere snede echt heel mee met het hoofd? Een doorgezaagde kaak niet."""
    from .. import uit_elkaar
    bij = _vlakbij(deel_b, uit_elkaar.echte_matrix(deel_b), kaak, u)
    return sum(s for _p, s in bij) >= HEEL * sum(s for _p, s in kaak)


def hoogtes(kaak, midden, as_, schuin, u):
    """Hoe ver onder de taille de snede moet: net onder de kaak, en zo laag dat ook de schuinte eronder blijft."""
    import math
    hr = [((p - midden).dot(as_), (p - midden - as_ * (p - midden).dot(as_)).length) for p, _s in kaak]
    return [min(h for h, _r in hr) - u, min(h - r * math.tan(math.radians(schuin)) for h, r in hr) - u]
