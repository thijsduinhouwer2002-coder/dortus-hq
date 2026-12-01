"""Render #699: de Ranger van Quaternius (CC0, met hoofd uit Universal Base Characters, CC0) door de echte knop
Figure from rig van Click Joints Pro, in de studio van ontwerp/pro-hoofdbeeld-robot/bron/hoofdbeeld.py.

Zelfde stappen als hoofdbeeld.py (dat bestand wordt hier ingelezen zonder zijn main()), met drie verschillen:
  1. de figuur is <ranger.blend> uit maak_figuur.py, armen PG_ARMEN graden omlaag (T naar A, want de schouders zijn
     kogels van ±20 graden), gesloten met Make watertight van de add-on (voxel PG_VOXEL mm);
  2. na Make watertight krijgt de nieuwe mesh de UV's van het origineel terug (Data Transfer, dichtstbijzijnd vlak),
     zodat de kleuren van het model blijven (leer, stof, gespen) in plaats van één kleur plastic;
  3. plastic: alleen glans en laklaag erbij, de textuur blijft; de vlakken van de gewrichten worden antraciet en dicht
     bij een gewricht goud (goud_gewrichten van hoofdbeeld.py).
Niets aan kogels, kommen of scharnieren is nagetekend: het zijn de vormen die de add-on sneed.

    blender -b --factory-startup --python render_personage.py -- <pro-zip> <uitmap> <samples> <schaal%> <ranger.blend>
Alle HB_* variabelen van hoofdbeeld.py werken (HB_POSE, HB_KNIE_CAM, HB_NAAM, HB_DRAAI, ...).
"""
import os
import sys
import time

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
HB = os.path.abspath(os.path.join(HIER, "..", "..", "pro-hoofdbeeld-robot", "bron", "hoofdbeeld.py"))
args = sys.argv[sys.argv.index("--") + 1:]
BLEND = args[4]
os.environ["HB_FIGUUR"] = BLEND
os.environ.setdefault("HB_FIGUUR_BRON", "Quaternius Modular Character Outfits Fantasy, Male Ranger (CC0 1.0) met hoofd uit "
                      "Quaternius Universal Base Characters (CC0 1.0); zie ontwerp/pro-galerij-personage/LEESMIJ.md")
src = open(HB, encoding="utf-8").read()
src = src[:src.rindex("\nmain()")]
G = {"__name__": "hoofdbeeld_personage", "__file__": HB}
exec(compile(src, HB, "exec"), G)
FL, S, R, meting, log = G["FL"], G["S"], G["R"], G["meting"], G["log"]

ARMEN = float(os.environ.get("PG_ARMEN", "50"))
VOXEL = float(os.environ.get("PG_VOXEL", "0.5"))
_laad = FL.laad
def laad_ranger(pad, hoogte_mm=220.0, weg=(), **_kw):   # laad_figuur geeft armen=0 mee; hier telt PG_ARMEN
    return _laad(pad, hoogte_mm, weg, watertight="ja", armen=ARMEN, voxel_mm=VOXEL)


FL.laad = laad_ranger

BENEN = float(os.environ.get("PG_BENEN", "7"))
_armen = FL.armen_omlaag


def armen_en_benen(arm, graden):
    """Armen omlaag zoals altijd, en de dijen PG_BENEN graden naar buiten: in de T-houding raken de laarzen elkaar,
    dan zegt Figure from rig bij de knieen "joined to another part of the mesh on both sides" (GEZIEN proef 3)."""
    import math
    from mathutils import Matrix
    _armen(arm, graden)
    if not BENEN:
        return
    mw = arm.matrix_world
    for pb in arm.pose.bones:
        if not pb.name.lower().startswith("thigh"):
            continue
        kop = mw @ pb.head
        teken = 1.0 if kop.x > 0 else -1.0
        r = Matrix.Translation(kop) @ Matrix.Rotation(-math.radians(BENEN) * teken, 4, "Y") @ Matrix.Translation(-kop)
        pb.matrix = mw.inverted() @ r @ mw @ pb.matrix
        bpy.context.view_layer.update()
    log(f"benen {BENEN} graden naar buiten")


FL.armen_omlaag = armen_en_benen
meting["benen_buiten"] = BENEN
meting["armen_omlaag"] = ARMEN
meting["voxel_mm"] = VOXEL

_kleur_terug = FL.kleur_terug


def kleur_en_uv_terug(bron_me, bron_mw, doel):
    t0 = time.time()
    log(f"kleur_terug start ({len(doel.data.polygons)} vlakken)")
    if not bron_me.uv_layers:
        _kleur_terug(bron_me, bron_mw, doel)
        return
    # Eigen overdracht (Data Transfer bleef op 190.000 vlakken na 10 minuten hangen): per vlak van de gesloten mesh het
    # dichtstbijzijnde driehoekje van het origineel, en per hoek de UV uit de barycentrische plek op dat driehoekje.
    import bmesh
    import numpy as np
    from mathutils.bvhtree import BVHTree
    t0 = time.time()
    bm = bmesh.new()
    bm.from_mesh(bron_me)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    uvl = bm.loops.layers.uv.get("UVMap") or bm.loops.layers.uv.active
    bm.faces.ensure_lookup_table()
    # Vlakken van het lijf (materiaal PG_LIJF uit maak_figuur.py) tellen niet mee: kleur en UV komen van kleding en hoofd.
    lijf = {i for i, m in enumerate(bron_me.materials) if m is not None and m.name.startswith("PG_LIJF")}
    faces = [f for f in bm.faces if f.material_index not in lijf] or list(bm.faces)
    meting["lijf_vlakken_overgeslagen"] = len(bm.faces) - len(faces)
    pos = [[bron_mw @ l.vert.co for l in f.loops] for f in faces]
    tri_p = np.array([[tuple(v) for v in t] for t in pos], dtype=np.float64)
    tri_uv = np.array([[tuple(l[uvl].uv) for l in f.loops] for f in faces], dtype=np.float64)
    tri_mat = np.array([f.material_index for f in faces], dtype=np.int64)
    # Kleurlaag van de glTF (COLOR_0) ook mee: MI_Ranger.001 (mouwen) is textuur x kleurlaag; zonder die laag werden
    # de bovenarmen wit (GEZIEN proef 11 en r1 1 dec). Per hoek, zoals de UV.
    kl = (bm.loops.layers.float_color.active or bm.loops.layers.color.active)
    kv = None if kl else (bm.verts.layers.float_color.active or bm.verts.layers.color.active)
    if kl is not None:
        tri_kl = np.array([[tuple(l[kl]) for l in f.loops] for f in faces], dtype=np.float64)
    elif kv is not None:
        tri_kl = np.array([[tuple(l.vert[kv]) for l in f.loops] for f in faces], dtype=np.float64)
    else:
        tri_kl = None
    kl_naam = next((a.name for a in bron_me.color_attributes), "Color") if tri_kl is not None else None
    bvh = BVHTree.FromPolygons([tuple(v) for t in pos for v in t], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(pos))])
    bm.free()
    me = doel.data
    mw = doel.matrix_world
    n_f = len(me.polygons)
    centra = np.empty(n_f * 3)
    me.polygons.foreach_get("center", centra)
    centra = centra.reshape(-1, 3)
    m3 = np.array(mw.to_3x3()); tr = np.array(mw.translation)
    centra = centra @ m3.T + tr
    tri_i = np.empty(n_f, dtype=np.int64)
    for i, c in enumerate(centra):
        _p, _n, k, _d = bvh.find_nearest(c)
        tri_i[i] = k if k is not None else 0
    me.materials.clear()
    for m in bron_me.materials:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", tri_mat[tri_i].astype(np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(n_f, dtype=bool))
    log(f"kleur_terug klaar {time.time() - t0:.0f} s")
    tot =np.empty(n_f, dtype=np.int64)
    me.polygons.foreach_get("loop_total", tot)
    per_loop = np.repeat(tri_i, tot)
    lv = np.empty(len(me.loops), dtype=np.int64)
    me.loops.foreach_get("vertex_index", lv)
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3) @ m3.T + tr
    p = co[lv]
    A, B, C = tri_p[per_loop, 0], tri_p[per_loop, 1], tri_p[per_loop, 2]
    v0, v1, v2 = B - A, C - A, p - A
    d00 = (v0 * v0).sum(1); d01 = (v0 * v1).sum(1); d11 = (v1 * v1).sum(1)
    d20 = (v2 * v0).sum(1); d21 = (v2 * v1).sum(1)
    den = d00 * d11 - d01 * d01
    den[np.abs(den) < 1e-20] = 1e-20
    v = (d11 * d20 - d01 * d21) / den
    w = (d00 * d21 - d01 * d20) / den
    v = np.clip(v, 0.0, 1.0); w = np.clip(w, 0.0, 1.0 - v)  # r2: niet buiten het driehoekje (witte mouwen)
    u = 1 - v - w
    uv = tri_uv[per_loop, 0] * u[:, None] + tri_uv[per_loop, 1] * v[:, None] + tri_uv[per_loop, 2] * w[:, None]
    while me.uv_layers:
        me.uv_layers.remove(me.uv_layers[0])
    laag = me.uv_layers.new(name="UVMap")
    laag.data.foreach_set("uv", uv.astype(np.float32).ravel())
    if tri_kl is not None:
        k = tri_kl[per_loop, 0] * u[:, None] + tri_kl[per_loop, 1] * v[:, None] + tri_kl[per_loop, 2] * w[:, None]
        for ca in list(me.color_attributes):
            me.color_attributes.remove(ca)
        ca = me.color_attributes.new(name=kl_naam, type="FLOAT_COLOR", domain="CORNER")
        ca.data.foreach_set("color", np.clip(k, 0, 1).astype(np.float32).ravel())
        meting["kleurlaag_terug"] = kl_naam
        log(f"kleurlaag {kl_naam} terug")
    me.update()
    log(f"uv terug op {doel.name}: {n_f} vlakken in {time.time() - t0:.0f} s")
    # Alleen de grootste schil houden: holtes tussen lijf en kleding worden zo vol, losse kruimels gaan weg.
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    gezien, stukken = set(), []
    for f in bm.faces:
        if f.index in gezien:
            continue
        stuk, rij = [], [f]
        gezien.add(f.index)
        while rij:
            g = rij.pop()
            stuk.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in gezien:
                        gezien.add(h.index)
                        rij.append(h)
        stukken.append(stuk)
    stukken.sort(key=len, reverse=True)
    weg = [f for st in stukken[1:] for f in st]
    bmesh.ops.delete(bm, geom=weg, context="FACES")
    bm.to_mesh(me)
    bm.free()
    me.update()
    meting["schillen_weg"] = {"aantal": len(stukken) - 1, "vlakken": len(weg)}
    log(f"schillen: {len(stukken)}, gehouden {len(stukken[0])} vlakken, weg {len(weg)}")


FL.kleur_terug = kleur_en_uv_terug


BUITEN = float(os.environ.get("PG_BUITEN", "1.2"))


def buitenkant_terug(delen):
    """Proef 9 (GEZIEN, insp5): na de sneden had een groot stuk mouw het materiaal van de gewrichten, zodat de hele
    bovenarm goud werd. Vlakken die op de buitenkant van de gesloten mesh liggen (binnen PG_BUITEN mm; proef 10 met 0,3 mm liet de mouw nog goud) zijn geen snijvlak:
    die krijgen het materiaal van het dichtstbijzijnde vlak van de gesloten mesh terug. Alleen echte snijvlakken
    (binnen in het volume) houden de kleur van het gewricht. De vorm verandert niet."""
    from mathutils.bvhtree import BVHTree
    bron = bpy.data.objects.get("Figuur_gesloten")
    if bron is None:
        return
    me = bron.data
    mw = bron.matrix_world
    bvh = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    bmats = [m.name if m else "" for m in me.materials]
    bidx = [p.material_index for p in me.polygons]
    terug = 0
    for o in delen:
        namen = [m.name if m else "" for m in o.data.materials]
        gew = {i for i, n in enumerate(namen) if n.startswith("Click Joints") or n.startswith("pla_grijs") or not n}
        if not gew:
            continue
        omw = o.matrix_world
        for p in o.data.polygons:
            if p.material_index not in gew:
                continue
            _c, _n, k, d = bvh.find_nearest(omw @ p.center)
            if k is None or d > BUITEN:
                continue
            n = bmats[bidx[k]]
            if n in namen:
                p.material_index = namen.index(n)
                terug += 1
        o.data.update()
    meting["buitenkant_terug"] = terug
    log(f"buitenkant terug: {terug} vlakken")


def plastic_met_textuur(delen, gewricht="contrast", gewricht_kleur=None):
    buitenkant_terug(delen)
    gezien = set()
    for o in delen:
        for i, m in enumerate(o.data.materials):
            if m is None:
                continue
            if m.name.startswith("Click Joints") or m.name.startswith("pla_grijs"):
                nieuw = bpy.data.materials.get("studio_gewricht") or bpy.data.materials.new("studio_gewricht")
                nieuw.diffuse_color = S.srgb(gewricht_kleur or R.GEWRICHT)
                o.data.materials[i] = nieuw
                m = nieuw
                if m.name not in gezien:
                    gezien.add(m.name)
                    S._plastic_nodes(S._mat(m.name), tuple(m.diffuse_color))
                continue
            if m.name in gezien or not m.use_nodes:
                continue
            gezien.add(m.name)
            b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if b is None:
                continue
            # r1-proef (1 dec): de glTF-import hangt Metallic aan de ORM-textuur; zo werd het figuur zwart metaal in
            # de donkere studio. Plastic is niet metallic: die link eruit.
            for l in list(m.node_tree.links):
                if l.to_node == b and l.to_socket.name == "Metallic":
                    m.node_tree.links.remove(l)
            # De echte oorzaak van het zwarte figuur (GEZIEN 1 dec, insp.py): de glTF-import zet Base Color op
            # Mix(textuur, Color Attribute). Na Make watertight heeft de nieuwe mesh die kleurlaag niet meer, dus de
            # Mix gaf zwart. De textuur gaat nu direct naar Base Color.
            nt = m.node_tree
            for l in list(nt.links):
                if l.to_node == b and l.to_socket.name == "Base Color" and l.from_node.type == "MIX" and not meting.get("kleurlaag_terug"):
                    mix = l.from_node
                    tex = next((k.from_socket for k in nt.links if k.to_node == mix
                                and k.from_node.type == "TEX_IMAGE"), None)
                    if tex is not None:
                        nt.links.remove(l)
                        nt.links.new(tex, b.inputs["Base Color"])
            for k, v in (("Roughness", 0.5), ("Coat Weight", 0.18), ("Coat Roughness", 0.2), ("Metallic", 0.0)):
                if k in b.inputs and not b.inputs[k].is_linked:
                    b.inputs[k].default_value = v
    meting["materialen"] = sorted(gezien)


S.plastic = plastic_met_textuur
G["main"]()
