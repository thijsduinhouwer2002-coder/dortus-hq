"""Toets: modellen met fouten die echte gebruikers hebben (proef 23 dec 2026, gratis versie).

  python e2e/toetsen_fouten.py <zip>      (Blender als python-module; of blender -b --python ... -- <zip>)
Eisen: gaten in een mesh met gesplitste punten (GLB) geven geen holle kopie; binnenstebuiten wordt niet dikker; een deel
onder een scheve ouder houdt zijn vorm; een verdwaald punt verandert Convert to mm niet; losse dichte onderdelen door
elkaar heen wijzen naar Make watertight; elk deel krijgt een eigen bestand; geen rand met vier vlakken in de STL."""
import math
import os
import random
import sys
import tempfile
import traceback
from importlib import import_module

import bpy  # eerst: als python-module maakt bpy bmesh en mathutils pas vindbaar
import bmesh
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hulp import fouten, stap  # noqa: E402

C = bpy.context


def ob(naam, maak):
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    maak(bm)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(naam, me)
    C.scene.collection.objects.link(o)
    kies(o)
    return o


def kies(o):
    C.view_layer.update()
    for x in C.view_layer.objects:
        x.select_set(x is o)
    C.view_layer.objects.active = o


def staaf(r=12.0, lang=100.0, m=Matrix()):
    return lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=0.8 * r, depth=lang, matrix=m)


def wereld(o):
    """(volume, kleinste hoek, grootste hoek) in wereldmaat."""
    bm = bmesh.new()
    bm.from_mesh(o.evaluated_get(C.evaluated_depsgraph_get()).data)
    bm.transform(o.matrix_world)
    co = np.array([v.co for v in bm.verts if v.link_faces])
    v = abs(bm.calc_volume(signed=True))
    bm.free()
    return v, co.min(axis=0), co.max(axis=0)


def dicht():
    bpy.ops.click_joints.maak_gesloten()
    return C.view_layer.objects.active


def stl_randen(pad):
    d = open(pad, "rb").read()
    n = int.from_bytes(d[80:84], "little")
    p = np.frombuffer(d[84:], dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")], count=n)["v"].reshape(-1, 3) + 0.0
    t = np.unique(p, axis=0, return_inverse=True)[1].reshape(-1, 3)
    e = np.sort(np.vstack([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), axis=1)
    return np.unique(np.unique(e, axis=0, return_counts=True)[1]).tolist()


def alles():
    sc = C.scene
    for x in list(bpy.data.objects):  # ook na andere toetsen (test_achtergrond.py) met een lege scene en de standaard beginnen
        bpy.data.objects.remove(x)
    for naam in sc.click_joints.bl_rna.properties.keys():
        if naam not in ("rna_type", "name"):
            sc.click_joints.property_unset(naam)
    sc.cursor.matrix = Matrix()
    sc.unit_settings.scale_length = 0.001

    def glb(bm):  # bol met gaatjes, alle punten gesplitst
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=30)
        bmesh.ops.delete(bm, geom=random.Random(1).sample(list(bm.faces), 5), context="FACES")
        bmesh.ops.split_edges(bm, edges=bm.edges[:])
    v = wereld(dicht_van(ob("glb", glb)))[0]
    vol = 4 / 3 * math.pi * 30 ** 3
    stap(f"gesplitste punten met gaten: kopie is massief ({v:.0f} van {vol:.0f} mm3)", v > 0.95 * vol)

    o = ob("om", staaf())
    voor = wereld(o)
    o.data.flip_normals()
    na = wereld(dicht_van(o))
    stap("binnenstebuiten: kopie even dik", np.abs(na[2] - voor[2]).max() < 0.5 and np.abs(na[1] - voor[1]).max() < 0.5)

    e = bpy.data.objects.new("ouder", None)
    sc.collection.objects.link(e)
    e.scale = (1, 1, 2)
    o = ob("scheef", staaf())
    o.parent, o.rotation_euler = e, (0, 0.8, 0)
    kies(o)
    voor = wereld(o)
    na = wereld(dicht_van(o))
    stap("scheve ouder: kopie houdt de vorm", np.abs(na[2] - voor[2]).max() < 1 and np.abs(na[1] - voor[1]).max() < 1)

    sc.unit_settings.scale_length = 1.0

    def punt(bm):
        staaf(0.2, 1.7)(bm)
        bm.verts.new((60, 0, 0))
    ob("punt", punt)
    bpy.ops.click_joints.zet_om_mm()
    stap("verdwaald punt: een figuur van 1,7 m wordt 170 mm", abs(sc.unit_settings.scale_length - 0.1) < 1e-6)

    sc.unit_settings.scale_length = 0.001

    def pop(bm):
        staaf(20, 80)(bm)
        staaf(9, 70, Matrix.Translation((40, 0, 20)) @ Matrix.Rotation(math.pi / 2, 4, "Y"))(bm)
    o = ob("pop", pop)
    bpy.ops.click_joints.controleer()
    stap("arm door romp: Check mesh wijst naar Make watertight", not o["cj_gesloten"] and o["cj_in_elkaar"] == 2)
    k = dicht()
    bpy.ops.click_joints.controleer()
    stap("arm door romp: na Make watertight in orde", bool(k["cj_gesloten"]))

    for x in list(bpy.data.objects):
        bpy.data.objects.remove(x)
    for i, naam in enumerate(("Arm:L", "Arm_L", "arm_l")):
        o = ob(naam, staaf())
        o.location.x = 60 * i
        kies(o)
        sc.cursor.location = (60 * i, 0, 0)
        bpy.ops.click_joints.plaats(kijk_richting=(0, 0, 1))
    sc.click_joints.exportmap = map_ = tempfile.mkdtemp()
    for fm in ("STL", "3MF"):
        sc.click_joints.formaat = fm
        bpy.ops.click_joints.exporteer()
        n = {f.casefold() for f in os.listdir(map_) if f.endswith(fm.lower())}
        stap(f"{fm}: elk deel een eigen bestand, ook op Windows ({len(n)} van 6)", len(n) == 6)
    stap("STL: elke rand precies twee vlakken",
         all(stl_randen(os.path.join(map_, f)) == [2] for f in os.listdir(map_) if f.endswith(".stl")))

    # Blender zonder werkende Manifold (pakket van Ubuntu): de proefsnede valt af en Exact neemt het over.
    g = import_module(next(a.module for a in C.preferences.addons if a.module.endswith("click_joints")) + ".gewricht")
    nieuw = bpy.app.version >= (4, 5, 0)
    stap("proefsnede: officiële Blender kiest zijn gewone solver", g.solver_naam() == ("MANIFOLD" if nieuw else "EXACT"))
    stap("proefsnede ruimt zichzelf op", not any(o.name.startswith("cj_proef") for o in bpy.data.objects))
    if nieuw:
        g._manifold_goed[0] = False
        stap("zonder werkende Manifold: Exact", g.solver_naam() == "EXACT")
        g._manifold_goed[0] = None

    # Een kruimel uit het model die in de snede verdwijnt, mag geen los brok goedpraten (Seed-san, keuring 24 dec).
    los = import_module(g.__package__ + ".los_stuk")

    def blok(maat, z):
        return lambda bm: bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((0, 0, z)) @ Matrix.Diagonal((*maat, 1)))

    def met(*blokken):
        return lambda bm: [blok(*b)(bm) for b in blokken]
    werk = ob("werk", met(((10, 10, 60), 0), ((0.5, 0.5, 0.5), 50)))
    a, b = ob("deel_a", met(((10, 10, 28), -16))), ob("deel_b", met(((10, 10, 28), 16), ((2.4, 2.4, 2.4), 40)))
    stap("kruimel in het model verdwenen: los brok van 14 mm3 toch gezien", los.ruim(werk, a, b, 1.0)[1] == [13.8])

    # los_stuk.kwijt: een dunne laag ver van de snede telt als kwijt, een snipper op de rand van de snede niet.
    hulp = bpy.data.collections.new("toets_hulp")
    sc.collection.children.link(hulp)
    for naam, b in (("cj_naad_a", ((80, 80, 60.1), 29.95)), ("cj_snij_b", ((80, 80, 60.1), -29.95))):
        hulp.objects.link(ob(naam, blok(*b)))
    werk, a = ob("werk2", blok((10, 10, 60), 0)), ob("deel_a2", blok((10, 10, 29.9), -15.05))

    def weg(onder, boven):
        return los.kwijt(hulp, werk, a, ob("deel_b2", blok((10, 10, boven - onder), (boven + onder) / 2)), 1.0)
    stap("kwijt: gewone snede, niets weg", weg(0.1, 30) == 0)
    laag = weg(0.1, 29.7)
    stap(f"kwijt: laag van 0,3 mm ver van de snede telt mee ({laag:.0f} van 100 mm2)", 80 < laag < 130)
    stap("kwijt: snipper van 0,45 mm op de rand van de snede telt niet mee", weg(0.55, 30) == 0)
    stap("kwijt: halve deel B weg telt mee", weg(0.1, 15) > 500)

    # Keuring 24 dec: het paneel vraagt de maat bij elke tekening; bij een groot figuur niet telkens alle punten nalopen.
    schaal = import_module(g.__package__ + ".schaal")
    reus = ob("reus", staaf(300, 3000))
    echt_grootste, keren = schaal.grootste, []
    schaal.grootste = lambda o: keren.append(1) or echt_grootste(o)
    try:
        maten = [schaal.maat_mm(reus, sc) for _ in range(5)]
        reus.scale = (2, 2, 2)
        C.view_layer.update()
        maten.append(schaal.maat_mm(reus, sc))
    finally:
        schaal.grootste = echt_grootste
    stap(f"maat in het paneel: vijf keer tekenen rekent een keer, na schalen opnieuw ({len(keren)}, {maten[0]:.0f}, {maten[-1]:.0f})",
         len(keren) == 2 and abs(maten[-1] - 2 * maten[0]) < 1)
    bpy.data.objects.remove(reus)

    # Keuring 24 dec: een pen naast een ander been. Het gat moet vrij zijn, anders zegt pen_in_b nee.
    pen_blok = ob("pen_blok", blok((40, 40, 40), 20))
    bvh = BVHTree.FromPolygons([v.co for v in pen_blok.data.vertices], [p.vertices for p in pen_blok.data.polygons])
    stap("pen: zonder gat zit hij vast", los.pen_in_b(bvh, Matrix(), {"r": 4.0, "top_z": 12.0}, 0.0, 1.0))
    boor = ob("pen_boor", staaf(5.5, 40, Matrix.Translation((0, 0, 0))))
    m = pen_blok.modifiers.new("gat", "BOOLEAN")
    m.operation, m.object, m.solver = "DIFFERENCE", boor, "EXACT"
    kies(pen_blok)
    bpy.ops.object.modifier_apply(modifier="gat")
    bvh = BVHTree.FromPolygons([v.co for v in pen_blok.data.vertices], [p.vertices for p in pen_blok.data.polygons])
    stap("pen: met gat is hij vrij", not los.pen_in_b(bvh, Matrix(), {"r": 4.0, "top_z": 12.0}, 0.0, 1.0))

    # Tweede gewricht via de knop, met Exploded view aan: de cursor staat op deel B zoals het in beeld staat.
    inst = sc.click_joints
    inst.soort, inst.as_bron, inst.kogel_auto, inst.uit_elkaar = "KOGEL", "CURSOR", True, True
    lang = ob("lang", staaf(10, 200))
    for x in [x for x in bpy.data.objects if x.get("cj_deel")]:
        bpy.data.objects.remove(x)
    sc.cursor.matrix = Matrix.Translation((0, 0, -50))
    bpy.ops.click_joints.plaats()
    b = next((x for x in bpy.data.objects if x.get("cj_deel") == "B"), None)
    schuif = b.delta_location.z if b else 0.0
    kies(b)
    sc.cursor.matrix = Matrix.Translation((0, 0, 40 + schuif))
    # Zonder venster slaat Blender invoke over; in_beeld is precies wat invoke zet.
    r = bpy.ops.click_joints.plaats(in_beeld=True)
    tweede = [x for x in bpy.data.objects if x.get("cj_deel") and x.name.startswith("lang_B_")]
    plek = tweede[0]["cj_centrum"][2] if tweede else None
    stap(f"tweede gewricht met Exploded view: op de echte plek ({r}, {schuif:.0f} mm verschoven, kogel op {plek})",
         schuif > 5 and len(tweede) == 2 and abs(plek - 40) < 12)
    for x in [x for x in bpy.data.objects if x.name.startswith("lang")]:
        bpy.data.objects.remove(x)
    inst.uit_elkaar = False

    # Keuring 24 dec: 220 losse knoopjes van 1 mm op het figuur mogen niet stil verdwijnen.
    inst = sc.click_joints
    inst.soort, inst.as_bron, inst.kogel_auto = "KOGEL", "CURSOR", True
    sc.cursor.matrix = Matrix.Translation((0, 0, -10))
    # Los ernaast, en half in het lijf. Dat laatste kan Exact in 4.2 niet: dan is niets snijden ook goed.
    for hoe, y, mag in (("los op het figuur", 16.0, (222,)), ("half in het figuur", 14.8, (222, 0))):
        def knopen(bm):
            bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((30, 30, 100, 1)))
            for i in range(220):
                bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((-14 + 2 * (i % 15), y, 12 + 2.2 * (i // 15))))
        o = ob("knopen", knopen)
        r = bpy.ops.click_joints.plaats()
        heel = 0
        for x in [x for x in bpy.data.objects if x.get("cj_deel") and x.name.startswith("knopen")]:
            heel += len(los._stukken(x.data)[0])
            bpy.data.objects.remove(x)
        bpy.data.objects.remove(o)
        stap(f"220 knoopjes {hoe}: geen een verdwijnt ({r}, {heel} stukken)", heel in mag)

    # Kleinste geval van een kogel die vastzat met Good fit: twee gladde benen onder een blok, weinig hoekpunten.
    for x in list(bpy.data.objects):
        bpy.data.objects.remove(x)
    o = ob("benen", blok((50, 20, 20), 40))
    for x in (-13, 13):
        c = ob("been", staaf(8, 35, Matrix.Translation((x, 0, 14.5))))
        m = o.modifiers.new("u", "BOOLEAN")
        m.operation, m.object, m.solver = "UNION", c, "EXACT"
        kies(o)
        bpy.ops.object.modifier_apply(modifier="u")
        bpy.data.objects.remove(c)
    sc.click_joints.as_bron, sc.click_joints.uit_elkaar = "CURSOR", False
    sc.cursor.location = (13, 0, 8)
    kies(o)
    bpy.ops.click_joints.plaats()
    d = {x["cj_deel"]: x for x in bpy.data.objects if x.get("cj_deel")}
    stap("twee gladde benen: gewricht geplaatst", len(d) == 2)
    if len(d) == 2:
        bm = bmesh.new()
        bm.from_mesh(d["B"].data)
        boom = BVHTree.FromBMesh(bm)
        bm.free()
        stap("twee gladde benen: de kogel is vrij in deel B",
             not los.kogel_in_b(boom, Vector(d["A"]["cj_centrum"]), d["A"]["cj_kogel_r"], (0, 0, 1), 1.0))

        # Zelfde stand als de STL-export van deze Blender: vanaf 5.2 voor renderen, daarvoor die van het scherm.
        m = d["A"].modifiers.new("Subdivision", "SUBSURF")
        m.levels, m.render_levels = 0, 1
        sc.click_joints.formaat, sc.click_joints.exportmap = "STL", tempfile.mkdtemp()
        bpy.ops.click_joints.exporteer()
        ons = os.path.getsize(d["A"]["cj_stl"])
        stap("STL met Subdivision: de modifier staat weer zoals hij stond", m.levels == 0)
        kies(d["A"])
        zelf = os.path.join(sc.click_joints.exportmap, "blender.stl")
        bpy.ops.wm.stl_export(filepath=zelf, export_selected_objects=True, apply_modifiers=True)
        stap("STL met Subdivision: evenveel driehoeken als de export van Blender zelf", ons == os.path.getsize(zelf))

    for x in [x for x in bpy.data.objects if x.get("cj_deel")]:
        bpy.data.objects.remove(x)
    o.hide_set(False)
    kies(o)
    sc.click_joints.soort = "PEN"
    r = bpy.ops.click_joints.plaats()
    d = {x["cj_deel"]: x for x in bpy.data.objects if x.get("cj_deel")}
    vrij = False
    if len(d) == 2:
        # onafhankelijk nagerekend: delen A en B mogen geen gedeelde inhoud hebben
        m = d["A"].modifiers.new("samen", "BOOLEAN")
        m.operation, m.object, m.solver = "INTERSECT", d["B"], "EXACT"
        ev = d["A"].evaluated_get(C.evaluated_depsgraph_get())
        bm = bmesh.new()
        bm.from_mesh(ev.to_mesh())
        vrij = abs(bm.calc_volume()) < 1.0
        bm.free()
        d["A"].modifiers.remove(m)
    stap(f"pen naast een ander been: past los in het gat, of niets gesneden ({r}, {len(d)} delen)", vrij or not d)
    sc.click_joints.soort = "KOGEL"

    # Blender 4.2 en 4.4 lieten met Exact soms een stuk van het figuur weg; de delen waren wel dicht ("Good fit").
    def hoogte():
        return [round(max(v.co.z for v in x.data.vertices), 1) for x in bpy.data.objects if x.get("cj_deel") == "B"]

    echt, keer = g.snij, [0, 0]  # [aantal sneden, aantal dat een stuk kwijtraakt]

    def kapot(*args):
        deel_a, deel_b = echt(*args)
        keer[0] += 1
        if keer[0] <= keer[1]:
            for v in deel_b.data.vertices:
                v.co.z = min(v.co.z, 40.0) if v.co.z > 45 else v.co.z
        return deel_a, deel_b
    g.snij = kapot
    try:
        # Self Intersection geeft op dit figuur open randen in 4.2: dan is niets snijden ook goed.
        mag = ([50.0],) if nieuw else ([50.0], [])
        for stuk, tekst, klopt in ((1, "stuk weg bij de eerste snede: opnieuw gesneden, geen half figuur", mag),
                                   (99, "stuk steeds weg: niets gesneden, geen Good fit", ([],))):
            for x in [x for x in bpy.data.objects if x.get("cj_deel")]:
                bpy.data.objects.remove(x)
            o.hide_set(False)
            kies(o)
            keer[:] = 0, stuk
            bpy.ops.click_joints.plaats()
            stap(tekst, hoogte() in klopt and keer[0] > 1)
    finally:
        g.snij = echt
    stap("na de extra pogingen staat Self Intersection weer uit", g.EXACT_ZELF is False)


def dicht_van(o):
    kies(o)
    return dicht()


if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.extensions.package_install_files(filepath=os.path.abspath(sys.argv[-1]), repo="user_default", enable_on_install=True)
    import_module(next(a.module for a in C.preferences.addons if a.module.endswith("click_joints")))
    try:
        alles()
    except Exception:  # een vastloper is ook een fout
        traceback.print_exc()
        fouten.append("uitzondering")
    print(f"KLAAR {len(fouten)} FOUT", flush=True)
    os._exit(1 if fouten else 0)
