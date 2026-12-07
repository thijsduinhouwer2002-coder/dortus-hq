"""Runs with: blender -b --factory-startup --python lite/e2e/test_lite.py -- <lite zip> <click cuts zip or -> <skull.glb or ->
Installs Click Cuts Lite as an extension and makes one cut with pins on: a bare box (along X, Y and Z), Suzanne
(watertight copy made with the Lite button) and the skull (CC0, KhronosGroup). Checks per cut: 2 parts, both
watertight, every hole measured with rays (clearance 0.195 to 0.22 mm, deep enough), every hole in both parts,
pins equal to hole pairs and the right size. Plus: open Suzanne refuses with Make watertight copy, an unapplied
scale refuses with Apply scale, a plane outside the model refuses, the material sets the clearance, the shared
code is the same as in Click Cuts, and Click Cuts installed next to it (when its zip is given) does not clash.
Prints KLAAR <n> FOUT; exit 1 on any error."""
import json
import os
import sys
import traceback

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "e2e"))
from hulp import dicht, fouten, gat_maten, gat_vlak, log, pennen, stap  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:]
zip_pad, cc_zip, schedel_pad = args[0], args[1], args[2]


def op(f):
    """Runs an operator; an ERROR report (a refusal) raises RuntimeError in background mode."""
    try:
        return f()
    except RuntimeError as e:
        log(f"geweigerd: {e}")
        return {"CANCELLED"}


def leeg_mm():
    s = bpy.context.scene
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for col in list(bpy.data.collections):
        bpy.data.collections.remove(col)
    s.unit_settings.system = "METRIC"
    s.unit_settings.scale_length = 0.001
    s.unit_settings.length_unit = "MILLIMETERS"
    s.click_cuts_lite.uitslag = ""
    s.click_cuts_lite.bron = ""
    return s


def actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def plaat_er():
    return len([o for o in bpy.data.objects if "ccl_as" in o]) == 1


def doos(dx, dy, dz):
    import bmesh
    from mathutils import Matrix
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.transform(Matrix.Translation((0, 0, dz / 2)) @ Matrix.Diagonal((dx, dy, dz, 1.0)))
    me = bpy.data.meshes.new("Box")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("Box", me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def apen(breedte, sub=1):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_monkey(bm)
    me = bpy.data.meshes.new("Suzanne")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("Suzanne", me)
    bpy.context.scene.collection.objects.link(ob)
    if sub:
        ob.modifiers.new("sub", "SUBSURF").levels = sub
    f = breedte / ob.dimensions.x
    me.transform(__import__("mathutils").Matrix.Scale(f, 4))
    return ob


def snij(naam, ob, as_=None, plek=None, speling=0.2):
    s = bpy.context.scene
    inst = s.click_cuts_lite
    actief(ob)
    r = bpy.ops.click_cuts_lite.add_cut()
    if as_ is not None:
        inst.as_ = str(as_)
    if plek is not None:
        inst.plek_mm = plek
    inst.speling_mm = speling
    r2 = op(lambda: bpy.ops.click_cuts_lite.cut())
    log(f"{naam}: add {r} cut {r2} as {inst.as_ if as_ is None else as_} uitslag '{inst.uitslag}' "
        f"{s.get('ccl_duur_s')} s")
    delen = [o for o in bpy.data.objects if o.get("ccl_deel") and o.name.startswith(ob.name + " part")]
    pins = [o for o in bpy.data.objects if o.get("ccl_pennen")]
    return r2, delen, pins


def keur(naam, delen, pins, speling=0.2, min_pennen=1):
    stap(f"{naam}: 2 delen", len(delen) == 2, f"({len(delen)})")
    stap(f"{naam}: uitslag met vinkje", not bpy.context.scene.click_cuts_lite.uitslag.startswith("!")
         and not any(d.get("ccl_open") for d in delen), f"('{bpy.context.scene.click_cuts_lite.uitslag}')")
    alle = []
    for d in delen:
        ok, slecht, vol = dicht(d)
        stap(f"{naam}: {d.name} waterdicht", ok, f"(foute randen {slecht}, volume {vol:.0f})")
        gaten = json.loads(d.get("ccl_gaten", "[]"))
        for g in gaten:
            r, diepte = gat_maten(d, g)
            if r is None:
                stap(f"{naam}: gat in {d.name} gemeten", False, f"bij {g['p']}")
                continue
            sp = r - g["pen_d"] / 2.0
            stap(f"{naam}: speling gat {d.name}", speling - 0.005 <= sp <= speling + 0.02, f"({sp:.3f} mm)")
            stap(f"{naam}: diepte gat {d.name}", diepte is not None and diepte >= g["diepte"] - 0.05,
                 f"({diepte} tegen {g['diepte']:.2f})")
            if g.get("vorm") == "D":  # #695: flat of the D-hole keeps the clearance too
                vlak = gat_vlak(d, g)
                doel = 0.35 * g["pen_d"] + speling
                stap(f"{naam}: D-gat vlakke kant {d.name}", vlak is not None and doel - 0.005 <= vlak <= doel + 0.02,
                     f"({vlak} tegen {doel:.3f})")
            alle.append((round(g["p"][0], 2), round(g["p"][1], 2), round(g["p"][2], 2), g["teken"]))
    plekken = {}
    for x, y, z, t in alle:
        plekken.setdefault((x, y, z), set()).add(t)
    stap(f"{naam}: elk gat in beide delen", all(v == {1, -1} for v in plekken.values()), f"({len(plekken)} paren)")
    n_pen = sum(len(pennen(p)) for p in pins)
    stap(f"{naam}: pennen gelijk aan gatenparen", n_pen == len(plekken) and n_pen >= min_pennen,
         f"({n_pen} pennen, {len(plekken)} paren)")
    for p in pins:
        for r, lengte in pennen(p):
            d = p["ccl_pen_d"]
            stap(f"{naam}: pen {d:g} mm maat", d / 2 - 0.01 <= r <= d / 2 / 0.995 + 0.01 and abs(lengte - 12.0) < 0.01,
                 f"(r {r:.3f}, lengte {lengte:.2f})")


def gelijke_code():
    """The copied modules must stay the same as in Click Cuts (one place to fix a bug)."""
    cc = os.path.join(HIER, "..", "..", "split_joints")
    lite = os.path.join(HIER, "..", "click_cuts_lite")
    for f in ("doorsnede.py", "verbinders.py", "verbind_3d.py", "vormen.py"):
        a, b = open(os.path.join(cc, f)).read(), open(os.path.join(lite, f)).read()
        stap(f"code {f} gelijk aan Click Cuts", a == b)
    import ast
    bron = open(os.path.join(cc, "splitsen.py")).read() + open(os.path.join(cc, "gesloten.py")).read()
    cc_f = {n.name: ast.unparse(n) for n in ast.parse(bron).body if isinstance(n, ast.FunctionDef)}
    for n in ast.parse(open(os.path.join(lite, "snijden.py")).read()).body:
        if isinstance(n, ast.FunctionDef):
            stap(f"code snijden.{n.name} gelijk aan Click Cuts", cc_f.get(n.name) == ast.unparse(n))


def lees_stl(pad):
    """(triangles N x 3 x 3, normals N x 3) of a binary STL."""
    import numpy as np
    data = open(pad, "rb").read()
    n = int.from_bytes(data[80:84], "little")
    rij = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    t = np.frombuffer(data, dtype=rij, count=n, offset=84)
    return t["v"].astype(float), t["n"].astype(float)


def toets_geen_vraag():
    """Rejected 1 dec (approval queue): no rating window and no link to another product inside Blender."""
    lite = os.path.join(HIER, "..", "click_cuts_lite")
    stap("geen beoordeel.py meer", not os.path.exists(os.path.join(lite, "beoordeel.py")))
    bron = open(os.path.join(lite, "__init__.py")).read()
    stap("geen url_open, http, rate of Click Cuts in de knoppen",
         "url_open" not in bron and "http" not in bron and "rate_" not in bron and "Rate" not in bron
         and "rating" not in bron.lower() and "Click Cuts Lite" not in bron)
    stap("geen rate-knop geregistreerd", not hasattr(bpy.types, "CLICK_CUTS_LITE_OT_rate_prompt"))


def toets_export():
    """Export STL files: one file per part and per pin object, in mm, each part lying flat on its cut face
    (cut face area at z = 0, normals down), the parts stay where they were in the scene."""
    import numpy as np
    import tempfile
    inst = bpy.context.scene.click_cuts_lite
    for as_, plek in ((0, 30.0), (2, 70.0)):
        leeg_mm()
        r, delen, pins = snij(f"export as {as_}", doos(200, 120, 160), as_, plek)
        map_ = tempfile.mkdtemp(prefix="ccl_export_")
        inst.exportmap = map_
        voor = {d.name: d.matrix_world.copy() for d in delen}
        r = op(lambda: bpy.ops.click_cuts_lite.export())
        bestanden = sorted(f for f in os.listdir(map_) if f.endswith(".stl"))
        stap(f"export as {as_}: een STL per deel en pennen", r == {"FINISHED"} and len(bestanden) == len(delen) + len(pins)
             and len(delen) == 2, f"({r}, {bestanden})")
        stap(f"export as {as_}: delen blijven op hun plek", all(d.matrix_world == voor[d.name] for d in delen))
        stap(f"export as {as_}: uitslag in paneel", inst.export_uitslag.startswith(f"{len(bestanden)} STL files"),
             f"('{inst.export_uitslag}')")
        for d in delen:
            pad = os.path.join(map_, bpy.path.clean_name(d.name) + ".stl")
            if not os.path.exists(pad):
                stap(f"export as {as_}: {d.name} geschreven", False)
                continue
            v, n = lees_stl(pad)
            zmin = v[:, :, 2].min()
            onder = (np.abs(v[:, :, 2] - zmin).max(axis=1) < 0.01) & (n[:, 2] < -0.99)
            e1, e2 = v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]
            opp = 0.5 * np.linalg.norm(np.cross(e1, e2), axis=1)
            snijvlak = {0: 120 * 160, 2: 200 * 120}[as_]
            hoogte = v[:, :, 2].max() - zmin
            verwacht = {0: 130.0 if d["ccl_deel"] == 1 else 70.0, 2: 70.0 if d["ccl_deel"] == 1 else 90.0}[as_]
            # holes take a little of the cut face: at least 97 % of it lies flat on z = 0
            stap(f"export as {as_}: {d.name} plat op het snijvlak, in mm",
                 abs(zmin) < 0.01 and opp[onder].sum() > 0.97 * snijvlak and abs(hoogte - verwacht) < 0.2,
                 f"(zmin {zmin:.3f}, plat {opp[onder].sum():.0f} van {snijvlak}, hoogte {hoogte:.1f}, verwacht {verwacht})")
        inst.exportmap = ""


def toets_proef():
    """Make fit test: a small block cut in two with the chosen pin and clearance, both parts closed, one or more
    pins of the chosen size, holes with the chosen clearance."""
    inst = bpy.context.scene.click_cuts_lite
    for mat, pen in (("PLA", 5.0), ("RESIN", 8.0)):
        leeg_mm()
        inst.materiaal = mat
        inst.pen_mm = pen
        r = op(lambda: bpy.ops.click_cuts_lite.fit_test())
        delen = [o for o in bpy.data.objects if o.get("ccl_deel")]
        pins = [o for o in bpy.data.objects if o.get("ccl_pennen")]
        stap(f"fit test {mat}: 2 delen, pen {pen:g} mm, blok weg", r == {"FINISHED"} and len(delen) == 2 and pins
             and all(abs(p["ccl_pen_d"] - pen) < 1e-6 for p in pins) and "Fit test" not in bpy.data.objects
             and inst.uitslag.startswith("Fit test: 2 parts"), f"({r} '{inst.uitslag}')")
        keur(f"fit test {mat}", delen, pins, speling=inst.speling_mm)
    inst.materiaal = "PLA"
    inst.pen_mm = 5.0
    leeg_mm()
    ob = doos(200, 120, 160)
    actief(ob)
    bpy.ops.click_cuts_lite.add_cut()
    inst.as_ = "2"
    inst.plek_mm = 55.0
    r = op(lambda: bpy.ops.click_cuts_lite.fit_test())
    p = bpy.data.objects.get("Pin Cut plane")
    stap("fit test houdt je eigen vlak", r == {"FINISHED"} and p is not None and inst.bron == "Box"
         and inst.as_ == "2" and abs(inst.plek_mm - 55.0) < 0.01, f"({r}, {inst.bron}, {inst.as_}, {inst.plek_mm})")


def main():
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    stap("Lite geïnstalleerd", hasattr(bpy.context.scene, "click_cuts_lite"))
    gelijke_code()

    # bare box along each axis, cut off the middle
    for as_, plek in ((0, 40.0), (1, -10.0), (2, 70.0)):
        leeg_mm()
        r, delen, pins = snij(f"doos as {as_}", doos(200, 120, 160), as_, plek)
        keur(f"doos as {as_}", delen, pins, min_pennen=2)
        if as_ == 2 and len(delen) == 2:
            hoog = sorted(d.dimensions.z for d in delen)
            stap("doos as 2: snede op 70 mm", abs(hoog[0] - 70.0) < 0.1 and abs(hoog[1] - 90.0) < 0.1, f"({hoog})")

    # default axis is the longest side, plane in the middle
    leeg_mm()
    ob = doos(300, 100, 80)
    actief(ob)
    bpy.ops.click_cuts_lite.add_cut()
    inst = bpy.context.scene.click_cuts_lite
    stap("Add cut: langste as en midden", inst.as_ == "0" and abs(inst.plek_mm) < 0.01, f"(as {inst.as_}, {inst.plek_mm})")

    # material sets the clearance
    inst.materiaal = "PETG"
    stap("PETG zet speling 0.25", abs(inst.speling_mm - 0.25) < 1e-6)
    inst.materiaal = "RESIN"
    stap("Resin zet speling 0.10", abs(inst.speling_mm - 0.10) < 1e-6)
    inst.materiaal = "PLA"

    # #566 A4: the plane is orange in the standard Solid view (colour from its material), A3: the side that
    # becomes part 2 lights up and moves with the plane
    p = bpy.data.objects.get("Pin Cut plane")
    kant = [o for o in bpy.data.objects if "ccl_kant" in o]
    mat = p.data.materials[0] if p is not None and p.data.materials else None
    stap("vlak oranje en zichtbaar", p is not None and p.display_type == "SOLID" and mat is not None
         and mat.diffuse_color[0] > 0.9 and 0.3 < mat.diffuse_color[1] < 0.6 and mat.diffuse_color[2] < 0.2,
         f"({p.display_type if p else None}, {tuple(round(c, 2) for c in mat.diffuse_color) if mat else None})")
    bpy.context.view_layer.update()

    def kant_klopt():
        ks = [o for o in bpy.data.objects if "ccl_kant" in o]
        if len(ks) != 1 or ks[0].parent is not p:
            return False, f"({len(ks)} kanten)"
        a = int(p["ccl_as"])
        hoeken = [ks[0].matrix_world @ __import__("mathutils").Vector(c) for c in ks[0].bound_box]
        lo_k, hi_k = min(h[a] for h in hoeken), max(h[a] for h in hoeken)
        mod = bpy.data.objects["Box"]
        hi_m = max((mod.matrix_world @ __import__("mathutils").Vector(c))[a] for c in mod.bound_box)
        vs = [o for o in bpy.data.objects if "ccl_voorbeeld" in o]
        if len(vs) != 1 or vs[0].data is not mod.data:
            return False, f"({len(vs)} voorbeelden)"
        ev = vs[0].evaluated_get(bpy.context.evaluated_depsgraph_get())
        me = ev.to_mesh()
        zs = [(ev.matrix_world @ v.co)[a] for v in me.vertices]
        kleur = me.materials[0].diffuse_color if me.materials else None
        ev.to_mesh_clear()
        ok = abs(lo_k - p.location[a]) < 1e-4 and hi_k > hi_m and zs and abs(min(zs) - p.location[a]) < 0.01 \
            and abs(max(zs) - hi_m) < 0.01 and kleur is not None and kleur[0] > 0.9 and kleur[2] < 0.2
        return ok, (f"(kant {lo_k:.1f} tot {hi_k:.1f}, vlak {p.location[a]:.1f}, model tot {hi_m:.1f}, oranje deel "
                    f"{min(zs) if zs else None:.1f} tot {max(zs) if zs else 0:.1f})")
    ok, extra = kant_klopt()
    stap("deel 2 licht oranje op (voorbeeld)", len(kant) == 1 and ok, extra)
    inst.plek_mm = -120.0
    bpy.context.view_layer.update()
    ok, extra = kant_klopt()
    stap("kant schuift mee met het vlak", ok, extra)
    inst.as_ = "1"
    p = bpy.data.objects.get("Pin Cut plane")
    bpy.context.view_layer.update()
    ok, extra = kant_klopt()
    stap("andere as: nieuwe kant, oude weg", ok, extra)

    # plane outside the model
    inst.as_ = "2"
    inst.plek_mm = 500.0
    r = op(lambda: bpy.ops.click_cuts_lite.cut())
    stap("vlak buiten het model weigert", r == {"CANCELLED"} and "outside" in inst.uitslag, f"({r} '{inst.uitslag}')")

    # #566 A2: a part with open edges after the Booleans is never reported with a tick
    mod_s = next(m for n, m in sys.modules.items() if n.endswith("click_cuts_lite.snijden"))
    echt = mod_s.verschil

    keer = []

    def kapot(*a, **k):
        import bmesh
        uit, telling = echt(*a, **k)
        keer.append(1)
        if len(keer) != 2:  # only part 2 breaks
            return uit, telling
        bm = bmesh.new()
        bm.from_mesh(uit.data)
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[0]], context="FACES_ONLY")
        bm.to_mesh(uit.data)
        bm.free()
        return uit, telling + [3]
    mod_s.verschil = kapot
    try:
        leeg_mm()
        r, delen, pins = snij("nep: deel met open randen", doos(200, 120, 160), 2, 80.0)
    finally:
        mod_s.verschil = echt
    stap("open deel: rode uitslag met deel en wat te doen", r == {"FINISHED"} and inst.uitslag.startswith("!")
         and "Part 2 has" in inst.uitslag and "open edges" in inst.uitslag and "Ctrl+Z" in inst.uitslag
         and [d["ccl_deel"] for d in delen if d.get("ccl_open")] == [2], f"('{inst.uitslag}')")
    stap("open deel: vlak en kant weg na de snede", not [o for o in bpy.data.objects if "ccl_as" in o or "ccl_kant" in o])

    # unapplied scale
    leeg_mm()
    ob = doos(100, 100, 100)
    ob.scale = (2.0, 1.0, 1.0)
    actief(ob)
    bpy.ops.click_cuts_lite.add_cut()
    r = op(lambda: bpy.ops.click_cuts_lite.cut())
    stap("schaal niet toegepast weigert", r == {"CANCELLED"} and "scale" in inst.uitslag.lower(), f"('{inst.uitslag}')")
    r = op(lambda: bpy.ops.click_cuts_lite.apply_scale())
    bpy.context.view_layer.update()
    vs = [o for o in bpy.data.objects if "ccl_voorbeeld" in o]
    stap("Apply scale houdt vlak en oranje deel", plaat_er() and len(vs) == 1 and vs[0].data is ob.data
         and abs(vs[0].matrix_world.to_scale().x - 1.0) < 1e-6, f"({r})")
    r2, delen, pins = snij("doos na Apply scale", ob, 0, 0.0)
    stap("Apply scale en dan snijden", r == {"FINISHED"} and r2 == {"FINISHED"} and abs(ob.dimensions.x - 200) < 0.01)
    keur("doos na Apply scale", delen, pins)

    # open Suzanne: refuses, then the button makes a watertight copy
    leeg_mm()
    ob = apen(300.0, sub=1)  # open, with Subdivision: a fine voxel leaks, the ladder must catch it
    actief(ob)
    bpy.ops.click_cuts_lite.add_cut()
    r = op(lambda: bpy.ops.click_cuts_lite.cut())
    stap("open Suzanne weigert", r == {"CANCELLED"} and "watertight" in inst.uitslag.lower(), f"('{inst.uitslag}')")
    r = op(lambda: bpy.ops.click_cuts_lite.make_watertight())
    kopie = bpy.context.view_layer.objects.active
    vs = [o for o in bpy.data.objects if "ccl_voorbeeld" in o]
    stap("na watertight copy: oranje deel van de kopie", len(vs) == 1 and vs[0].data is kopie.data
         and len([o for o in bpy.data.objects if "ccl_as" in o]) == 1)
    _ok, _slecht, vol = dicht(kopie)
    stap("Make watertight copy", r == {"FINISHED"} and kopie.name.endswith("_watertight") and inst.bron == kopie.name
         and vol > 2.0e6, f"({kopie.name}, bron {inst.bron}, volume {vol:.0f}, pogingen "
         f"{bpy.context.scene.get('ccl_dicht_pogingen')})")
    r2 = op(lambda: bpy.ops.click_cuts_lite.cut())
    delen = [o for o in bpy.data.objects if o.get("ccl_deel")]
    pins = [o for o in bpy.data.objects if o.get("ccl_pennen")]
    log(f"Suzanne: {r2} '{inst.uitslag}'")
    keur("Suzanne", delen, pins)

    # cut a part again (piece by piece)
    if delen:
        deel = max(delen, key=lambda d: d.dimensions.x * d.dimensions.y * d.dimensions.z)
        voor = len([o for o in bpy.data.objects if o.get("ccl_deel")])
        r, d2, p2 = snij("deel opnieuw", deel, 2, None)
        stap("deel opnieuw snijden geeft 2 nieuwe delen", r == {"FINISHED"} and len(d2) == 2, f"({len(d2)}, eerst {voor})")

    # skull (CC0) with its own watertight step
    if schedel_pad != "-":
        leeg_mm()
        voor = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=schedel_pad)
        nieuw = [o for o in bpy.data.objects if o not in voor and o.type == "MESH"]
        ob = max(nieuw, key=lambda o: len(o.data.vertices))
        for o in nieuw:
            if o is not ob:
                bpy.data.objects.remove(o)
        mw = ob.matrix_world.copy()
        ob.parent = None
        ob.matrix_world = mw
        actief(ob)
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        f = 300.0 / ob.dimensions.y
        ob.data.transform(__import__("mathutils").Matrix.Scale(f, 4))
        actief(ob)
        bpy.ops.click_cuts_lite.add_cut()
        if inst.uitslag == "" and op(lambda: bpy.ops.click_cuts_lite.cut()) == {"CANCELLED"}:
            op(lambda: bpy.ops.click_cuts_lite.make_watertight())
        ob = bpy.context.view_layer.objects.active
        r, delen, pins = snij("schedel", ob)
        keur("schedel", delen, pins)

    toets_geen_vraag()
    toets_export()
    toets_proef()

    # Click Cuts next to it
    if cc_zip != "-":
        bpy.ops.extensions.package_install_files(filepath=cc_zip, repo="user_default", enable_on_install=True)
        stap("Click Cuts ernaast geïnstalleerd", hasattr(bpy.context.scene, "split_joints")
             and hasattr(bpy.context.scene, "click_cuts_lite"))
        leeg_mm()
        r, delen, pins = snij("doos naast Click Cuts", doos(200, 120, 160), 0, 0.0)
        keur("doos naast Click Cuts", delen, pins)


try:
    main()
except Exception:
    traceback.print_exc()
    fouten.append("uitzondering")
log(f"KLAAR {len(fouten)} FOUT {fouten}")
print(f"KLAAR {len(fouten)} FOUT", flush=True)
sys.exit(1 if fouten else 0)
