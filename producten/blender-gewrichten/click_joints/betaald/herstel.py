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


MAX_VORM_MM = 0.05  # vinnen_weg: zoveel mag een punt van een weggehaald paar hoogstens buiten de rest liggen


def _paren(me):
    """Tegengestelde paren in de driehoeken zoals Blender ze opdeelt (loop_triangles, net als de STL-export):
    twee driehoeken uit twee verschillende vlakken met dezelfde drie hoekpunten en omgekeerde winding.
    Geeft (driehoeken per vlak, lijst van paren als (t1, t2))."""
    import numpy as np
    me.calc_loop_triangles()
    n = len(me.loop_triangles)
    if n < 2:
        return None, []
    vi = np.empty(n * 3, np.int64)
    me.loop_triangles.foreach_get("vertices", vi)
    vi = vi.reshape(-1, 3)
    s = np.sort(vi, axis=1)
    _, inv, cnt = np.unique(s, axis=0, return_inverse=True, return_counts=True)
    inv = inv.reshape(-1)
    dubbel = np.flatnonzero(cnt[inv] == 2)
    if not len(dubbel):
        return None, []
    pi = np.empty(n, np.int64)
    me.loop_triangles.foreach_get("polygon_index", pi)
    groep = {}
    for t in dubbel:
        groep.setdefault(int(inv[t]), []).append(int(t))
    paren = []
    for t1, t2 in groep.values():
        if pi[t1] == pi[t2]:
            continue
        a, b = vi[t1].tolist(), vi[t2].tolist()[::-1]
        k = b.index(a[0])
        if b[k:] + b[:k] == a:  # omgekeerde winding: een plat paar zonder volume
            paren.append((t1, t2))
    return (vi, pi), paren


def vinnen_weg(ob, u=1.0):
    """1.2.31 (raakranden, 18 dec): haal alleen bewezen tegengestelde paren weg uit de driehoeken van een deel.

    Gemeten op AvatarSample_D, E en G (18 dec, GEZIEN): na een Manifold-snede delen een huidvlak en het snedevlak
    soms drie hoekpunten a-b-c langs de snederand. Bij het opdelen in driehoeken (loop_triangles en de STL-export)
    knippen beide vlakken dezelfde driehoek a-b-c af, met omgekeerde winding: in de STL een dubbele driehoek en een
    rand met vier driehoeken. De vlakken zelf zijn gesloten en zonder dubbel.
    Codex 18 dec: alleen ingrijpen bij bewezen paren, alle driehoeken zonder paar behouden. Daarom worden alleen de
    vlakken met zo'n paar vervangen door hun eigen driehoeken (zelfde punten, zelfde winding), zonder de twee van het
    paar; punten en randen die daarna los liggen gaan weg. Geen ander vlak, geen ander punt verandert.
    Alleen houden als het deel gesloten blijft, het volume (bijna) gelijk is en elk weggehaald punt hoogstens
    MAX_VORM_MM buiten de rand van het overgebleven deel ligt (vormcontrole per punt en op de omhullende doos).
    Geeft het aantal weggehaalde paren."""
    me = ob.data
    data, paren = _paren(me)
    if not paren:
        return 0
    vi, pi = data
    weg = {t for pr in paren for t in pr}
    vlakken = sorted({int(pi[t]) for t in weg})
    per_vlak = {}
    gekozen = set(vlakken)
    for t, p in enumerate(pi.tolist()):
        if p in gekozen:
            per_vlak.setdefault(p, []).append(t)
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    v0 = bm.calc_volume(signed=True)
    co0 = {v: v.co.copy() for v in bm.verts}
    oud = [bm.faces[p] for p in vlakken]
    nieuw = []
    for p in vlakken:
        for t in per_vlak[p]:
            if t not in weg:
                nieuw.append([bm.verts[int(i)] for i in vi[t]])
    bmesh.ops.delete(bm, geom=oud, context="FACES_ONLY")
    goed = True
    try:
        for hoeken in nieuw:
            bm.faces.new(hoeken)
    except ValueError:  # zelfde vlak bestaat al: niet bewezen, niets doen
        goed = False
    if goed:
        los_e = [e for e in bm.edges if not e.link_faces]
        if los_e:
            bmesh.ops.delete(bm, geom=los_e, context="EDGES")
        los_v = [v for v in bm.verts if not v.link_faces]
        rest = [v.co for v in bm.verts if v.link_faces]
        tol = MAX_VORM_MM * u
        # vormcontrole: elk weggehaald punt ligt binnen tol van de omhullende doos van wat blijft
        lo = [min(c[k] for c in rest) for k in range(3)] if rest else [0, 0, 0]
        hi = [max(c[k] for c in rest) for k in range(3)] if rest else [0, 0, 0]
        uit = max((max(lo[k] - v.co[k], v.co[k] - hi[k], 0.0) for v in los_v for k in range(3)), default=0.0)
        if los_v:
            bmesh.ops.delete(bm, geom=los_v, context="VERTS")
        verschoven = max(((v.co - co0[v]).length for v in bm.verts), default=0.0)
        goed = (len(bm.faces) > 0 and uit <= tol and verschoven == 0.0
                and all(len(e.link_faces) == 2 for e in bm.edges)
                and abs(bm.calc_volume(signed=True) - v0) <= 1e-6 * max(abs(v0), 1e-9) + 1e-9)
    if goed:
        bm.to_mesh(me)
        me.update()
        ob["cj_vinnen_weg"] = ob.get("cj_vinnen_weg", 0) + len(paren)
    bm.free()
    return len(paren) if goed else 0
