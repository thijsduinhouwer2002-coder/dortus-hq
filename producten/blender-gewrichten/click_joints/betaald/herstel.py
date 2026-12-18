"""Pro 1.2.3 (Betrouwbaarheid, 23 nov): een snede met de Exact-solver die een paar randen met 4 vlakken geeft.

Gemeten in Blender 4.2.23 (alleen Exact; runs 45255097554 en 45256924126 op tak claude/betrouwbaar-rig, GEZIEN): na
een snede heeft een deel soms één rand met 4 vlakken, vaak ver van het gewricht (27 tot 93 mm), op een plek waar
twee stukken huid precies tegen elkaar komen. De melding is dan "no watertight parts" en het gewricht valt weg.
Zo'n rand is twee keer twee vlakken die elkaar in een lijn raken; Blender's "split edges" maakt er twee randen van,
elk met 2 vlakken. De vorm verandert niet (geen punt verschuift), alleen de verbinding. Daarna moet het hele deel
gesloten zijn (elke rand 2 vlakken, positief volume), anders blijft alles zoals het was.
Alleen bij weinig zulke randen (`MAX_RANDEN`) en geen enkele andere foute rand: meer is een echt kapotte snede.
"""
import bmesh

MAX_RANDEN = 4


def splits_vier(ob):
    """True als het deel nu gesloten is door randen met 4 vlakken te splitsen; de mesh blijft anders gelijk."""
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    vier = [e for e in bm.edges if len(e.link_faces) == 4]
    anders = sum(1 for e in bm.edges if len(e.link_faces) not in (2, 4))
    if not vier or anders or len(vier) > MAX_RANDEN:
        bm.free()
        return False
    bmesh.ops.split_edges(bm, edges=vier)
    goed = all(len(e.link_faces) == 2 for e in bm.edges) and bm.calc_volume(signed=True) > 0
    if goed:
        bm.to_mesh(me)
        me.update()
        ob["cj_herstel_randen"] = ob.get("cj_herstel_randen", 0) + len(vier)
    bm.free()
    return goed


def herstel(delen):
    """Probeert elk open deel te herstellen; geeft het aantal herstelde delen."""
    from ..gesloten import is_gesloten
    n = 0
    for d in delen:
        if not is_gesloten(d.data)[0] and splits_vier(d):
            n += 1
    return n


SNAP_MM = 1e-4  # punten dichter bij elkaar dan dit (in mm) zijn voor de Exact-solver van 4.2 hetzelfde punt


def opschonen(ob, u=1.0):
    """1.2.3, alleen na een Exact-snede (4.2): punten die (bijna) op elkaar liggen samenvoegen en platte vlakjes weghalen.

    Gemeten op de robot van studio-3 in 4.2.23 (run 45273407326, GEZIEN): na de elleboogsnede ligt in deel A bij de
    elleboog een vlakje met twee punten op 0 mm van elkaar. Het deel telt als gesloten, maar elke volgende Exact-snede
    op dat deel maakt er een gat van 3 randen van (lengte 0 en twee keer 6,2 mm), ver van het nieuwe gewricht: nek, knieën,
    schouder en heup vielen daardoor weg (2 gewrichten in plaats van 4). Alleen houden als het deel daarna nog gesloten is
    en het volume (bijna) gelijk is; anders blijft de mesh zoals hij was. Geeft True als er iets veranderde."""
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    v0, n0 = bm.calc_volume(signed=True), len(bm.verts)
    d = SNAP_MM * u
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=d)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=d)
    veranderd = len(bm.verts) != n0
    goed = (veranderd and all(len(e.link_faces) == 2 for e in bm.edges)
            and abs(bm.calc_volume(signed=True) - v0) <= 1e-6 * max(abs(v0), 1e-9) + 1e-9)
    if goed:
        bm.to_mesh(me)
        me.update()
        ob["cj_opgeschoond"] = ob.get("cj_opgeschoond", 0) + (n0 - len(bm.verts))
    bm.free()
    return goed


def na_exact(delen, u=1.0):
    """Na een Exact-snede: eerst open delen herstellen, dan elk gesloten deel opschonen."""
    from ..gesloten import is_gesloten
    herstel(delen)
    for d in delen:
        if is_gesloten(d.data)[0]:
            opschonen(d, u)


def _heeft_tweepunt(me):
    """Snelle voortoets (numpy): is er een hoekpunt met precies twee randen?"""
    import numpy as np
    if len(me.edges) < 3:
        return False
    ev = np.empty(len(me.edges) * 2, np.int64)
    me.edges.foreach_get("vertices", ev)
    return bool((np.bincount(ev, minlength=len(me.vertices)) == 2).any())


def vinnen_weg(ob):
    """1.2.31 (raakranden, 18 dec): haal de punten weg waar de STL een dubbele driehoek en een raakrand krijgt.

    Gemeten op AvatarSample_D (18 dec, GEZIEN): na een Manifold-snede ligt op de rand van het snedevlak soms een
    hoekpunt b met maar twee randen (a-b en b-c), gedeeld door een huidvlak (5 tot 7 hoeken) en het grote snedevlak
    (tot 1295 hoeken). De mesh zelf is gesloten en heeft geen dubbele vlakken. Maar bij het opdelen in driehoeken
    (loop_triangles en de STL-export) knippen beide vlakken dezelfde driehoek a-b-c af, met tegengestelde winding:
    in de STL een dubbele driehoek en een rand a-c met vier driehoeken. Weg gaan alleen zulke punten (precies twee
    randen en twee vlakken); de twee vlakken delen dan de rand a-c. Alleen houden als het deel daarna gesloten is en
    het volume (bijna) gelijk; anders blijft de mesh zoals hij was. Geeft het aantal weggehaalde punten."""
    me = ob.data
    if not _heeft_tweepunt(me):
        return 0
    bm = bmesh.new()
    bm.from_mesh(me)
    twee = [v for v in bm.verts if len(v.link_edges) == 2 and len(v.link_faces) == 2]
    if not twee:
        bm.free()
        return 0
    v0 = bm.calc_volume(signed=True)
    bmesh.ops.dissolve_verts(bm, verts=twee)
    goed = (len(bm.faces) > 0 and all(len(e.link_faces) == 2 for e in bm.edges)
            and all(len(f.verts) >= 3 for f in bm.faces)
            and abs(bm.calc_volume(signed=True) - v0) <= 1e-6 * max(abs(v0), 1e-9) + 1e-9)
    if goed:
        bm.to_mesh(me)
        me.update()
        ob["cj_vinnen_weg"] = ob.get("cj_vinnen_weg", 0) + len(twee)
    bm.free()
    return len(twee) if goed else 0
