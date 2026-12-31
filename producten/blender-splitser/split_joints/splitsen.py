"""Operator split_joints.split: cuts the model along the cut planes into pieces with pin holes and numbers.

Order: watertight check, one piece per grid cell (Boolean Intersect with a box), number the pieces
(bottom layer first), plan pins and labels on every shared face (verbind_3d.py), cut the holes and
the numbers (Boolean Difference), make the pins, check every piece (controle.py).
Booleans: Manifold solver on Blender 4.5+, else Exact, as in Click Joints."""
import json
import time

import bmesh
import bpy
import numpy as np
from mathutils import Vector

from . import binnenblok, brokken, controle, eigen_snedes, huid, kleuren, plan, snedes, uit_elkaar, verbind_3d, verbinders, vormen
from . import volgorde as volgorde_mod
from .eigenschappen import bed, eenheid_per_mm, maat_mm, verbind_opties
from .gesloten import foute_randen, is_gesloten
from .vertaal import t

STUKKEN = "Click Cuts pieces"
BUITEN_MM = 10.0  # outer boxes reach this far past the model
# The cut lies this far past the plane you set: a cut exactly through existing points gave open edges in
# Blender 4.2 (lesson from Click Joints, gewricht.py). Far below anything a printer can show.
SCHUIF_MM = 0.0137


def solver_naam():
    solvers = {s.identifier for s in bpy.types.BooleanModifier.bl_rna.properties["solver"].enum_items}
    if bpy.app.version >= (4, 5, 0) and "MANIFOLD" in solvers:
        return "MANIFOLD"
    return "EXACT"


def boolean(doel, gereedschap, actie, solver, zelf=False):
    m = doel.modifiers.new(f"sj_{actie}", "BOOLEAN")
    m.operation = actie
    m.object = gereedschap
    m.solver = solver
    if solver == "EXACT":
        m.use_self = zelf
        m.use_hole_tolerant = False
    gereedschap.hide_set(True)


def bak(ob, naam, collectie):
    """New object with the evaluated mesh of ob in world coordinates (identity matrix)."""
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    me.transform(ob.matrix_world)
    if ob.matrix_world.determinant() < 0:  # #529: mirrored (S X -1) would come out inside out
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
    me.name = naam
    uit = bpy.data.objects.new(naam, me)
    collectie.objects.link(uit)
    return uit


def splits_vierkant(bm):
    """Edges with 4 (or 6, ...) faces: two parts of the model touch each other exactly on a line in the cut
    plane (seen with Exact in 4.2 on the 1M face skull scan, ontwerp 14b). Not a hole, so merging points does
    not help. Every point of such an edge gets one copy per fan of faces around it (faces that are joined by
    an edge with exactly 2 faces), so each part gets its own edge with 2 faces. The shape does not change.
    Returns the number of points that were split."""
    bm.edges.ensure_lookup_table()
    punten = {v for e in bm.edges if len(e.link_faces) >= 4 and len(e.link_faces) % 2 == 0 for v in e.verts}
    vervang = {}  # face -> {old vert: new vert}
    gesplitst = 0
    for v in punten:
        vlakken = list(v.link_faces)
        ouder = {f: f for f in vlakken}

        def wortel(f):
            while ouder[f] is not f:
                ouder[f] = ouder[ouder[f]]
                f = ouder[f]
            return f

        for e in v.link_edges:
            if len(e.link_faces) == 2:
                a, b = (wortel(f) for f in e.link_faces)
                if a is not b:
                    ouder[a] = b
        groepen = {}
        for f in vlakken:
            groepen.setdefault(wortel(f), []).append(f)
        if len(groepen) < 2:
            continue
        for groep in list(groepen.values())[1:]:
            kopie = bm.verts.new(v.co)
            gesplitst += 1
            for f in groep:
                vervang.setdefault(f, {})[v] = kopie
    if not vervang:
        return 0
    oud = []
    for f, kaart in vervang.items():
        punten_f = [kaart.get(l.vert, l.vert) for l in f.loops]
        try:
            bm.faces.new(punten_f, f)
        except ValueError:
            continue
        oud.append(f)
    bmesh.ops.delete(bm, geom=oud, context="FACES_ONLY")
    los = [e for e in bm.edges if not e.link_faces]
    if los:
        bmesh.ops.delete(bm, geom=los, context="EDGES")
    los = [v for v in bm.verts if not v.link_edges]
    if los:
        bmesh.ops.delete(bm, geom=los, context="VERTS")
    return gesplitst


def herstel(ob, u):
    """Repair after a Boolean that left a few bad edges (seen with Exact in 4.2): merge points that lie on top
    of each other and dissolve slivers. Returns the number of bad edges after the repair."""
    fout = foute_randen(ob.data)
    if fout == 0:
        return 0
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0005 * u)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.0005 * u)
    bm.to_mesh(ob.data)
    ob.data.update()
    fout = foute_randen(ob.data)
    if fout and splits_vierkant(bm):
        # only keep the split when it leaves fewer bad edges (a sliver can turn into open edges instead)
        me = bpy.data.meshes.new("sj_herstel")
        bm.to_mesh(me)
        if foute_randen(me) < fout:
            ob.data.clear_geometry()
            bm.to_mesh(ob.data)
            ob.data.update()
            fout = foute_randen(ob.data)
        bpy.data.meshes.remove(me)
    bm.free()
    if fout:
        fout = klepjes_weg(ob, fout)
    return fout


def klepjes_weg(ob, fout):
    """Two faces back to back on the same points enclose nothing, but give an edge with four faces (skull scan in 4.2,
    25 dec 2026). Remove such pairs: the shape does not change. Only kept when it leaves fewer bad edges. Returns the
    number of bad edges."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    groepen = {}
    for f in bm.faces:
        groepen.setdefault(frozenset(f.verts), []).append(f)
    paar = [f for g in groepen.values() if len(g) == 2 and g[0].normal.dot(g[1].normal) < 0.0 for f in g]
    if paar:
        bmesh.ops.delete(bm, geom=paar, context="FACES")
        me = bpy.data.meshes.new("sj_herstel")
        bm.to_mesh(me)
        nieuw = foute_randen(me)
        bpy.data.meshes.remove(me)
        if nieuw < fout:
            ob.data.clear_geometry()
            bm.to_mesh(ob.data)
            ob.data.update()
            fout = nieuw
    bm.free()
    return fout


KWIJT = 1_000_000  # added to the bad edges when a Boolean lost a part
POGINGEN = ("gewoon", "driehoeken", "zelf", "gaten", "schuif")


def verschil(doel, gereedschap, solver, naam, collectie, u, voxel_mm=None, actie="DIFFERENCE", minstens=None):
    """Boolean (Difference unless told otherwise), baked. Exact (4.2) sometimes leaves a few open edges around small shapes such as
    the numbers (every "4" of the built-in font gave 4 open edges, run 45212458120); then we try again: the
    tool as a fine voxel copy (voxel_mm, only for the numbers), target in triangles, Self Intersection on,
    Hole Tolerant on, and the tool shifted 0.002 mm. minstens: the volume (mm3) that must be left; Exact sometimes
    gives a clean but (nearly) empty mesh (skull scan in 4.2, 25 dec 2026), which counts as KWIJT bad edges.
    Only for Exact: Manifold does not lose parts, and it joins shells that overlap, so the volume (which counts an
    overlap twice) drops without any loss (review of 25 dec 2026: hollow models came out red or filled).
    Returns (new object, bad edges per try); the first try without bad edges wins."""
    telling, beste = [], None
    pogingen = POGINGEN if solver == "EXACT" else POGINGEN[:1]
    if solver == "EXACT" and voxel_mm:
        pogingen = ("gewoon", "voxel") + POGINGEN[1:]
    for poging in pogingen:
        remesh = None
        if poging == "voxel":
            remesh = gereedschap.modifiers.new("sj_voxel", "REMESH")
            remesh.mode = "VOXEL"
            remesh.voxel_size = voxel_mm * u
        werk = bak(doel, naam, collectie)
        if poging == "driehoeken":
            bm = bmesh.new()
            bm.from_mesh(werk.data)
            bmesh.ops.triangulate(bm, faces=bm.faces)
            bm.to_mesh(werk.data)
            bm.free()
        oud = gereedschap.location.copy()
        if poging == "schuif":
            gereedschap.location = oud + Vector((0.0013, 0.0017, 0.0011)) * u
        boolean(werk, gereedschap, actie, solver)
        m = werk.modifiers[-1]
        if poging == "zelf":
            m.use_self = True
        if poging == "gaten":
            m.use_hole_tolerant = True
        uit = bak(werk, naam, collectie)
        gereedschap.location = oud
        if remesh is not None:
            gereedschap.modifiers.remove(remesh)
        weg(werk)
        fout = herstel(uit, u)
        if solver == "EXACT" and minstens is not None and controle.volume_mm3(uit, u) < minstens:
            fout += KWIJT
        telling.append(fout)
        if beste is None or fout < beste[0]:
            if beste is not None:
                weg(beste[1])
            beste = (fout, uit)
        else:
            weg(uit)
        if fout == 0:
            break
    return beste[1], telling


def gaten_los(stuk, gaten, solver, u, hulp):
    """Drill the holes one by one. Exact (4.2) can choke on many holes at once in a scan; one at a time each hole gets
    all tries. Returns the new piece, or None when a hole still fails."""
    werk = bak(stuk, "sj_werk2", hulp)
    for g in gaten:
        gat = gat_object("sj_gat", [g], u, hulp)
        minstens = controle.volume_mm3(werk, u) * (1.0 - VERLIES) - 1.01 * controle.volume_mm3(gat, u) - 1.0
        nieuw, f = verschil(werk, gat, solver, "sj_werk2", hulp, u, minstens=minstens)
        if min(f):  # the other way around, as with the numbers: the piece times a box that already has the hole
            doos = kader_doos(werk, u, hulp)
            lijf, f0 = verschil(doos, gat, solver, "sj_doos_gat", hulp, u)
            ander, f2 = verschil(werk, lijf, solver, "sj_werk2", hulp, u, actie="INTERSECT", minstens=minstens)
            weg(lijf)
            if min(f2) < min(f) and not min(f0):
                weg(nieuw)
                nieuw, f = ander, f2
            else:
                weg(ander)
        weg(werk)
        weg(gat)
        werk = nieuw
        if min(f):
            weg(werk)
            return None
    return werk


def nummers_los(stuk, labels, diepte_mm, solver, u, hulp):
    """Engrave the numbers one by one in the rough piece. A number that damages the piece is left out and marked
    "weg". Returns (new piece, how many were left out)."""
    werk, mist = bak(stuk, "sj_werk", hulp), 0
    for lb in labels:
        tekst = label_object("sj_label", [lb], diepte_mm, u, hulp, [])
        if tekst is None:
            continue
        minstens = controle.volume_mm3(werk, u) * (1.0 - VERLIES) - 1.01 * controle.volume_mm3(tekst, u) - 1.0
        nieuw, f = verschil(werk, tekst, solver, "sj_werk", hulp, u, voxel_mm=max(0.05, lb["h"] / 40.0),
                            minstens=minstens)
        weg(tekst)
        if min(f):
            weg(nieuw)
            lb["weg"] = True
            mist += 1
        else:
            weg(werk)
            werk = nieuw
    return werk, mist


def weg(ob):
    me = ob.data
    bpy.data.objects.remove(ob)
    if me is not None and me.users == 0:
        bpy.data.meshes.remove(me)


def ruim_oud_op(scene):
    col = bpy.data.collections.get(STUKKEN)
    if col is not None:
        for ob in list(col.objects):
            weg(ob)
        bpy.data.collections.remove(col)


def cel_doos(ijk, cel, n_ijk, u, collectie):
    """Box of one cell; at the outside of the grid it reaches BUITEN_MM past the model."""
    mn, mx = cel
    bmn = [mn[a] - (BUITEN_MM if ijk[a] == 0 else 0.0) for a in range(3)]
    bmx = [mx[a] + (BUITEN_MM if ijk[a] == n_ijk[a] - 1 else 0.0) for a in range(3)]
    return vormen.doos("sj_doos", bmn, bmx, u, collectie)


STOF_MM = 0.3  # a cell with only a speck smaller than a nozzle line is empty, not "Piece 01" (30 dec 2026: 0.002 mm)


def snij_cellen(ob, lijst, n_ijk, u, hulp, solver):
    """The raw piece per cell: (ijk -> object, ijk -> (lowest, highest corner in mm)). Empty cells are left out."""
    ruw, cellen = {}, {}
    for ijk, mn, mx in lijst:
        doos = cel_doos(ijk, (mn, mx), n_ijk, u, hulp)
        kopie = bak(ob, "sj_kopie", hulp)
        boolean(kopie, doos, "INTERSECT", solver)
        stuk = bak(kopie, "sj_ruw", hulp)
        weg(kopie)
        weg(doos)
        if len(stuk.data.polygons) == 0 or max(stuk.dimensions) < STOF_MM * u:
            weg(stuk)
            continue
        stuk["sj_fout"] = [foute_randen(stuk.data), herstel(stuk, u)]
        ruw[ijk], cellen[ijk] = stuk, (mn, mx)
    return ruw, cellen


VERLIES = 0.002  # more than this part of the volume gone after cutting: something fell out


def mesh_mm_kaal(ob, u):
    """(points in mm, triangles) of a baked object."""
    from .brokken import lees
    v, f, _vlak = lees(ob, u)
    return v, f


def verloren(ob, punten, tri, ruw, cellen, lijst, u):
    """True when cutting lost a part of the model (25 dec 2026). Exact (4.2 to 4.4) drops shells that pass through
    each other, like eyes in a head: a test bust lost 60 % of its volume and every piece was green. Checked two
    ways: the volume, and per cell that is empty now but holds points of the model more than 1 mm inside it."""
    from .brokken import _volume
    heel = abs(_volume(punten, tri))
    if abs(sum(controle.volume_mm3(o, u) for o in ruw.values()) - heel) > VERLIES * heel + 1.0:
        return True
    p = punten[np.unique(tri)]
    return any(ijk not in cellen and bool(np.any(np.all((p > np.array(mn) + 1.0) & (p < np.array(mx) - 1.0), axis=1)))
               for ijk, mn, mx in lijst)


def zonder_overlap(ob, lo, hi, u, hulp):
    """Copy of the model with parts that pass through each other joined into one skin (Exact with Self
    Intersection), or None when that is not watertight. The rest of the surface keeps its detail."""
    ruim = 2.0 * BUITEN_MM
    doos = vormen.doos("sj_doos", [x - ruim for x in lo], [x + ruim for x in hi], u, hulp)
    kopie = bak(ob, "sj_kopie", hulp)
    boolean(kopie, doos, "INTERSECT", "EXACT", zelf=True)
    uit = bak(kopie, "sj_schoon", hulp)
    weg(kopie)
    weg(doos)
    if len(uit.data.polygons) == 0 or herstel(uit, u):
        weg(uit)
        return None
    return uit


def kader_mm(ob, u):
    """(lowest, highest) corner of a baked object in mm."""
    co = np.empty(len(ob.data.vertices) * 3)
    ob.data.vertices.foreach_get("co", co)
    p = co.reshape(-1, 3) / u
    return tuple(float(x) for x in p.min(axis=0)), tuple(float(x) for x in p.max(axis=0))


def kader_doos(ob, u, collectie):
    """Box around a part that is not one whole cell, BUITEN_MM past it on every side."""
    mn, mx = kader_mm(ob, u)
    return vormen.doos("sj_doos", [x - BUITEN_MM for x in mn], [x + BUITEN_MM for x in mx], u, collectie)


def nieuwe_collectie(naam, scene):
    col = bpy.data.collections.new(naam)
    scene.collection.children.link(col)
    return col


def gat_object(naam, gaten, u, col):
    bm = bmesh.new()
    for g in gaten:
        vormen.gat_bmesh(bm, g["p"], g["as"], g["r_gat"], g["diepte"], u, g.get("vlak"), g.get("vlak_as"))
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    col.objects.link(ob)
    return ob


def label_object(naam, labels, diepte, u, col, meldingen):
    bm = bmesh.new()
    for lb in labels:
        me, _breedte = vormen.label_mesh(lb["tekst"], lb["h"], diepte, lb["p"], lb["as"], lb["teken"], u,
                                         max_breedte=lb.get("breed"), richting=lb.get("richting"))
        if me is None or foute_randen(me):
            meldingen.append(t("Piece {}: the number {} could not be made as a closed shape and was left out", lb['tekst'].split('-')[0], lb['tekst']))
            lb["weg"] = True
            if me is not None:
                bpy.data.meshes.remove(me)
            continue
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    if not bm.verts:
        bm.free()
        return None
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    col.objects.link(ob)
    return ob


def pen_naam(d, aantal, vorm="rond"):
    """Name of a pin plate: "Pins 5 mm x6", or "D-pins 5 mm x2" for pins with a flat side."""
    return f"{'D-pins' if vorm == 'D' else 'Pins'} {d:g} mm x{aantal}"


def pennen_object(naam, d, aantal, lengte, voet_mm, u, col, vorm="rond"):
    """All pins of one diameter (and shape) standing on a small grid, ready to print in one go."""
    vlak = verbinders.d_vlak_pen(d) if vorm == "D" else None
    bm = bmesh.new()
    kol = max(1, int(aantal ** 0.5 + 0.999))
    stap = d + 4.0
    for k in range(aantal):
        x = voet_mm[0] + (k % kol) * stap
        y = voet_mm[1] + (k // kol) * stap
        vormen.pen_bmesh(bm, (x, y, voet_mm[2]), d, lengte, u, vlak)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    col.objects.link(ob)
    return ob, kol * stap


class SPLIT_JOINTS_OT_split(bpy.types.Operator):
    bl_idname = "split_joints.split"
    bl_label = "Split"
    bl_description = "Cut the model along the cut planes into pieces with pin holes and engraved numbers"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        t0 = time.time()
        scene = context.scene
        inst = scene.split_joints
        ob = snedes.model(context)
        if ob is None:
            self.report({"ERROR"}, "Select the model first")
            return {"CANCELLED"}
        melding = snedes.te_groot_tekst(ob, scene)
        if melding:
            self.report({"ERROR"}, melding)
            return {"CANCELLED"}
        ok, fout = is_gesloten(ob)
        if not ok:
            scene["sj_geweigerd"] = f"open:{fout}"
            self.report({"ERROR"}, t("{} is not watertight ({} bad edges). Use Make watertight first.", ob.name, fout))
            return {"CANCELLED"}
        u = eenheid_per_mm(scene)
        punten, tri = snedes.mesh_mm(ob, scene)
        lo, hi = tuple(punten.min(axis=0)), tuple(punten.max(axis=0))
        sn = [(a, pos + SCHUIF_MM) for a, pos in snedes.lees(scene)]
        n_cellen = plan.aantal_cellen(lo, hi, sn)
        if n_cellen > plan.MAX_CELLEN:
            scene["sj_geweigerd"] = f"cellen:{n_cellen}"
            self.report({"ERROR"}, t("These cuts make {} cells (limit {}). Remove cuts or plan again", n_cellen, plan.MAX_CELLEN))
            return {"CANCELLED"}
        scene["sj_geweigerd"] = ""
        inst.uitslag = ""
        lijst, grenzen = plan.cellen(lo, hi, sn)
        # keuring K5: a model split before that is not this one comes back into view (its pieces go)
        vorig = bpy.data.objects.get(scene.get("sj_gesneden_model", ""))
        if vorig is not None and vorig is not ob:
            eigen = bpy.data.objects.get(vorig.get("sj_bron", ""))  # a watertight copy: show the own model
            if eigen is not None and eigen is not ob and eigen.name in context.view_layer.objects:
                vorig = eigen
            if vorig.name in context.view_layer.objects:
                vorig.hide_set(False)
        ruim_oud_op(scene)
        col = nieuwe_collectie(STUKKEN, scene)
        hulp = nieuwe_collectie("sj_hulp", scene)
        solver = solver_naam()
        meldingen = []
        n_ijk = [len(g) - 1 for g in grenzen]
        vorm = ob  # the mesh that is cut: the model, or a copy with its overlaps joined
        een, gewoon = huid.bekijk(punten, tri, u, solver)
        if een is not None:
            punten, tri = een
            vorm = huid.als_object(punten, tri, u, hulp)
        ruw, cellen = snij_cellen(vorm, lijst, n_ijk, u, hulp, solver)
        # Exact (4.2 to 4.4) drops shells that pass through each other, so it must not go on without one skin
        overlap = solver == "EXACT" and brokken.door_elkaar(punten, tri)
        if solver == "EXACT" and (overlap or verloren(vorm, punten, tri, ruw, cellen, lijst, u)):
            schoon = zonder_overlap(ob, lo, hi, u, hulp)
            if schoon is not None:
                net = mesh_mm_kaal(schoon, u)
                if brokken.schil_kwijt(punten, tri, *net) or gewoon == "hol" and not huid.volume_klopt(punten, tri, *net):
                    weg(schoon)
                    schoon = None
            if schoon is not None:
                for o in ruw.values():
                    weg(o)
                vorm, overlap = schoon, False
                gewoon = "" if gewoon == "los" else gewoon  # one skin after all
                punten, tri = mesh_mm_kaal(vorm, u)
                ruw, cellen = snij_cellen(vorm, lijst, n_ijk, u, hulp, solver)
        if not ruw or overlap or solver == "EXACT" and verloren(vorm, punten, tri, ruw, cellen, lijst, u):
            # #426: a closed model with parts that pass through each other (eyes in a head) gives nothing with
            # Exact (4.2 to 4.4). Say why and what to do, never "0 pieces, all fit"; Split to fit retries itself.
            # Or (25 dec 2026) only some cells came out: a part of the model would be gone without a word.
            for o in list(hulp.objects):
                weg(o)
            bpy.data.collections.remove(hulp)
            bpy.data.collections.remove(col)
            scene["sj_geweigerd"] = "leeg"
            self.report({"ERROR"}, t("No pieces came out of {}: parts of it overlap. Use Make watertight, then Split again", ob.name))
            return {"CANCELLED"}
        # #511: numbers as build order, every next piece shares a cut face with one you already have
        opties = dict(verbind_opties(inst), label_diepte=inst.label_diepte_mm)
        b = bed(scene)
        opties["als_1121"] = bool(gewoon)  # a hollow model: pins and numbers too as in 1.1.21
        delen = None
        if inst.hele_delen and not gewoon:
            ons = snedes.eigen_plan(scene)
            delen = brokken.regel(ruw, grenzen, b, u, hulp, solver, ons or snedes.mag_plakken(scene))
            if ons:
                snedes.onthoud_geplakt(scene, delen.geplakt if delen is not None else ())
        if delen is None:  # every cell is one solid part
            paren = volgorde_mod.buren(punten, tri, cellen, grenzen)
            volgorde = volgorde_mod.bouwvolgorde(cellen, paren)
            randen = {(p, q, next(a for a in range(3) if p[a] != q[a])) for p, q in paren}  # p is the lower one (buren)
        else:
            ruw, paren = delen.ruw, delen.paren
            volgorde, randen = volgorde_mod.bouwvolgorde(ruw, paren), delen.randen
        nummers = {ijk: i + 1 for i, ijk in enumerate(volgorde)}
        scene["sj_stappen"] = json.dumps(volgorde_mod.lijmstappen(nummers.values(), *(
            [(nummers[p], nummers[q], a) for p, q, a in rij] for rij in (randen, brokken.hinder(ruw, randen, u)))))
        scene["sj_buren"] = json.dumps(sorted([nummers[p], nummers[q]] for p, q in paren))
        gaten, labels, pennen, m2 = verbind_3d.plan_alles(punten, tri, cellen, nummers, grenzen, opties, inst.labels,
                                                          delen)
        meldingen += m2
        for sl in delen.los if delen else ():
            meldingen.append(t("Piece {}: has a bit that touches nothing, it was already loose in your model", nummers[sl]))
        alleen = delen.alleen if delen else [k for k in ruw if len(ruw) > 1 and not any(k in p for p in paren)]
        for sl in alleen:
            meldingen.append(t("Piece {}: touches no other piece, it was already loose in your model", nummers[sl]))
        bron_ob, naven = vorm, binnenblok.naven_uit(gaten)
        if naven:  # thin walls: the model with its inner bosses, and the cells with a boss cut again
            bron_ob, nfout = binnenblok.met_naven(vorm, naven, u, hulp, solver)
            heel = {k: v for k, v in cellen.items() if delen is None or k in delen.gewoon}
            if bron_ob is not None and delen is not None:
                nfout = binnenblok.plak_erbij(ruw, [k for k in ruw if k not in heel], gaten, u, hulp, solver)
            if bron_ob is None or nfout:
                for o in list(hulp.objects):  # the rough pieces live here too
                    weg(o)
                bpy.data.collections.remove(hulp)
                return self._zonder_naven(context, nfout)
            binnenblok.snij_opnieuw(bron_ob, ruw, heel, gaten, n_ijk, u, hulp, solver)
        stukken = []
        for ijk in volgorde:
            nr = nummers[ijk]
            stuk = ruw[ijk]
            fout = list(stuk["sj_fout"])
            kwijt = False  # a step where every try lost a part of the model
            lbo = label_object("sj_labels", labels.get(ijk, []), inst.label_diepte_mm, u, hulp, meldingen) \
                if labels.get(ijk) else None
            if lbo is not None:
                # Numbers first, in the box: box minus the numbers (simple shapes), then model times that box.
                # Subtracting the numbers from the finished piece left open edges with Exact in 4.2
                # (run 45213448129), even with a voxel copy of the text.
                kleinste = min(lb["h"] for lb in labels[ijk])
                hele_cel = delen is None or ijk in delen.gewoon  # one whole cell: its own box is enough
                doos = cel_doos(ijk, cellen[ijk], n_ijk, u, hulp) if hele_cel else kader_doos(stuk, u, hulp)
                gesneden, f1 = verschil(doos, lbo, solver, "sj_doos_nummers", hulp, u, voxel_mm=max(0.05, kleinste / 40.0))
                # Manifold (4.5+) handles the coplanar cut faces, so the rough piece is enough (speed test
                # 24 nov: the whole model a second time per piece was a third of the time on 1M polygons).
                bron = stuk if solver == "MANIFOLD" or not hele_cel else bron_ob
                ruw_mm3 = controle.volume_mm3(stuk, u)
                minstens = ruw_mm3 * (1.0 - VERLIES) - 1.01 * controle.volume_mm3(lbo, u) - 1.0
                werk, f2 = verschil(bak(bron, "sj_kopie", hulp), gesneden, solver, "sj_werk", hulp, u, actie="INTERSECT",
                                    minstens=minstens)
                if f2[-1] and bron is not stuk:  # Exact failed on the whole model: the rough piece in a wider box
                    doos = kader_doos(stuk, u, hulp)
                    gesneden, _f = verschil(doos, lbo, solver, "sj_doos_nummers", hulp, u,
                                            voxel_mm=max(0.05, kleinste / 40.0))
                    ander, f3 = verschil(bak(stuk, "sj_kopie", hulp), gesneden, solver, "sj_werk", hulp, u,
                                         actie="INTERSECT", minstens=minstens)
                    if min(f3) < min(f2):
                        werk, f2 = ander, f3
                if min(f2) and not foute_randen(stuk.data):  # all at once failed: one number at a time
                    weg(werk)
                    werk, mist = nummers_los(stuk, labels[ijk], inst.label_diepte_mm, solver, u, hulp)
                    f2 = [0]
                    if mist:  # a part without a number beats a broken or lost part
                        meldingen.append(t("Piece {}: left out {}, engraving it would damage the part", nr,
                                           ", ".join(lb["tekst"] for lb in labels[ijk] if lb.get("weg"))))
                kwijt = min(f2) >= KWIJT
                fout += f1 + f2
            else:
                werk = bak(stuk, "sj_werk", hulp)
            if gaten.get(ijk):
                vorig = werk
                gat_ob = gat_object("sj_gaten", gaten[ijk], u, hulp)
                minstens = controle.volume_mm3(werk, u) * (1.0 - VERLIES) - 1.01 * controle.volume_mm3(gat_ob, u) - 1.0
                werk, f = verschil(werk, gat_ob, solver, "sj_werk2", hulp, u, minstens=minstens)
                if min(f) and not foute_randen(vorig.data):  # all at once failed: one hole at a time
                    los = gaten_los(vorig, gaten[ijk], solver, u, hulp)
                    if los is not None:
                        weg(werk)
                        werk, f = los, f + [0]
                weg(vorig)
                kwijt = kwijt or min(f) >= KWIJT
                fout += f
            af = bak(werk, f"Piece {nr:02d}", col)
            af["sj_fout_stappen"] = fout  # bad edges per step and per try (cut, holes, numbers)
            af["sj_stuk"] = nr
            af["sj_cel"] = list(ijk[:3])
            if delen is None or ijk in delen.gewoon:
                mn, mx = cellen[ijk]
            else:
                mn, mx = kader_mm(stuk, u)
            af["sj_midden_mm"] = [(mn[a] + mx[a]) / 2.0 for a in range(3)]
            af["sj_gaten"] = json.dumps(gaten.get(ijk, []))
            af["sj_labels"] = json.dumps([lb for lb in labels.get(ijk, []) if not lb.get("weg")])
            af["sj_label_diepte_mm"] = inst.label_diepte_mm
            af["sj_solver"] = solver
            controle.keur(af, stuk, b, u, opties["wand"])
            if kwijt:  # never call that green
                controle.kleur(af, "rood")
                meldingen.append(t("Piece {}: a part of the model got lost while cutting. Use Make watertight, then Split again", nr))
            stukken.append(af)
        ruw_vol = {nummers[ijk]: controle.volume_mm3(ruw[ijk], u) for ijk in volgorde}
        for af in stukken:
            af["sj_volume_ruw_mm3"] = ruw_vol[af["sj_stuk"]]
        for o in list(hulp.objects):
            weg(o)
        bpy.data.collections.remove(hulp)
        x = hi[0] + 20.0
        for d, vorm, aantal in pennen:
            pob, breed = pennen_object(pen_naam(d, aantal, vorm), d, aantal, inst.pen_lengte_mm, (x, lo[1], lo[2]), u,
                                       col, vorm)
            pob["sj_pennen"] = aantal
            pob["sj_pen_d"] = d
            pob["sj_pen_vorm"] = vorm
            pob["sj_pen_lengte"] = inst.pen_lengte_mm
            controle.kleur(pob, "groen")
            x += breed + 10.0
        ob.hide_set(True)
        scene["sj_gesneden_model"] = ob.name
        eigen_snedes.onthoud(ob, scene)
        scene["sj_snedes_bij_split"] = json.dumps(snedes.handtekening(scene))
        scene["sj_speling_bij_split"] = round(inst.speling_mm, 3)  # result box names what was cut (#227)
        scene["sj_maat_bij_split"] = round(maat_mm(ob), 3)  # #692: size changed after
        for s in snedes.snede_objecten(scene):
            s.hide_set(True)
        scene["sj_midden_mm"] = [(lo[a] + hi[a]) / 2.0 for a in range(3)]
        uit_elkaar.zet(scene)
        kleuren.zet(scene)
        inst.meldingen = "\n".join(dict.fromkeys(meldingen))  # #923: each line once (helmet: 37 lines, 21 the same)
        context.view_layer.update()
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        if stukken:
            context.view_layer.objects.active = stukken[0]
        rood = sum(1 for s in stukken if s.get("sj_status") == "rood")
        scene["sj_duur_s"] = round(time.time() - t0, 2)
        if opties.get("soort") == "magneet":
            n_mag = sum(len(gaten.get(ijk, [])) for ijk in volgorde)
            tekst = t("{} pieces, holes for {} magnets of {} mm", len(stukken), n_mag, inst.magneet)
        elif opties.get("soort") == "staaf":
            n_st = sum(len(gaten.get(ijk, [])) for ijk in volgorde) // 2
            tekst = t("{} pieces, holes for {} rods of {} mm", len(stukken), n_st, opties["staaf"])
        else:
            tekst = t("{} pieces, {} pins", len(stukken), sum(a for _d, _v, a in pennen))
            if naven:
                tekst += t(" ({} in inner bosses)", len(naven))
        scene["sj_naven"] = len(naven)
        tekst += t(", {} need attention", rood) if rood else t(", all fit")
        noten = [r for r in dict.fromkeys(meldingen) if not binnenblok.is_info(r)]  # bosses placed: info, no note
        if noten:
            tekst += t(". {} notes in the panel", len(noten))
        self.report({"WARNING"} if rood or noten else {"INFO"}, tekst)
        return {"FINISHED"}

    def _zonder_naven(self, context, fout):
        """The union with the bosses was not watertight: split again without them (as before 1.1.20)."""
        inst = context.scene.split_joints
        inst.naven = False
        try:
            uit = self.execute(context)
        finally:
            inst.naven = True
        inst.meldingen = (inst.meldingen + "\n" if inst.meldingen else "") + t(
            "Inner bosses left out: the model with bosses was not watertight ({} bad edges)", fout)
        return uit


KLASSEN = (SPLIT_JOINTS_OT_split,)
