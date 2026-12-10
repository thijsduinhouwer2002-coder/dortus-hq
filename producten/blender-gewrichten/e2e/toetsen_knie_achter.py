"""Toets Pro 1.2.21 (9 dec): bij een knie ligt de as van het scharnier midden in het lid (scharnier_vorm.ACHTER_KNIE = 0).

Figure from rig, alleen knieën, twee keer op dezelfde figuur: eerst met de oude as (ACHTER_KNIE tijdelijk 0,15,
alleen als vergelijking), dan zoals de add-on uitkomt. Eisen voor de tweede keer:
- beide knieën geplaatst, met e = 0 (as midden in de knie);
- minder volume weg dan met de oude as;
- per knie hetzelfde bereik (hoogstens 1 graad minder dan met de oude as);
- wand naast de wangen (min(zij+ + e, zij- - e) - (Rn + s/2)) minstens 0,3 mm;
- alle delen gesloten en elk deel één stuk; na afloop staat ACHTER_NU weer op None;
- op Rigify: de extra zwaai-uitsparing (scharnier_zwaai) ontstaat bij elke knie (cj_zwaai_van) en het deel blijft heel.
Zonder snijden: plaats_gewricht zet ACHTER_KNIE alleen voor een gewone KNEE neer (de schuine knie, ELBOW en ANKLE
houden ACHTER), en probeert een knie alleen na "no watertight parts" nog eens met de oude as (niet na "overlap").
Op Rigify een derde keer met een nep-mislukte zwaai-uitsparing bij de as in het midden (zoals gezien in 4.2.23 met eerst
de ellebogen: open rand, knie 127 in plaats van 135): dan komt dezelfde knie er met de oude as, op het volle bereik.
Gemeten 9 dec (4.2.23, Pro 1.2.20 met ACHTER als proef): VRoid AvatarSample_D 11.020 naar 6.962 mm3, Rigify 4.333 naar
2.235 mm3, beide knieën 135 graden.

Gebruik: blender -b --factory-startup --python e2e/toetsen_knie_achter.py -- <betaalde zip> vroid <AvatarSample_D.vrm>
         ... -- <zip> mens <base.obj>      ... -- <zip> rigify
Uitslag: regels [cj-knie-achter], laatste regel "KLAAR n FOUT".
"""
import importlib
import os
import sys
import tempfile

import bmesh
import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index("--") + 1:]
ZIP, SOORT = ARGS[0], ARGS[1]
FOUT = []
P = "bl_ext.user_default.click_joints."


def log(t):
    print(f"[cj-knie-achter] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def _laad(naam, pad, weg=None):
    src = open(os.path.join(HIER, pad), encoding="utf-8").read()
    if weg:
        src = src[:src.index(weg)]
    g = {"__name__": naam, "__file__": os.path.join(HIER, pad)}
    exec(compile(src, pad, "exec"), g)
    return g


def figuur():
    """Bouwt de figuur, maakt de mesh actief en geeft de naam van de figuur."""
    if SOORT == "rigify":
        for k in ("CJ_ALLEEN", "CJ_HOOK", "CJ_NA"):
            os.environ.pop(k, None)
        _laad("proef_rigify", "proef_rigify.py", weg="import os\n_alleen")  # installeert de zip zelf
        return "held"
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    if SOORT == "vroid":
        g = _laad("vroid", "toetsen_vroid_heup.py", weg="\nmain()")
        return g["avatar"](ARGS[2])
    os.environ["CJ_HOOGTE"] = "300"
    m = _laad("proef_mens", "proef_mens.py", weg="\nmain()\n")
    a = m["A"]
    a["leeg"]()
    ob, punten = m["laad_mens"](ARGS[2])
    st = a["mesh_staat"](ob)
    if st["open_randen"] or st["randen_3plus"]:
        a["actief"](ob)
        bpy.ops.click_joints.maak_gesloten()
        nieuw = bpy.context.view_layer.objects.active
        if nieuw is not ob:
            bpy.data.objects.remove(ob)
            ob = nieuw
    ob.modifiers.new("Armature", "ARMATURE").object = m["maak_rig"](punten)
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    a["actief"](ob)
    return ob.name


def vol(o):
    b = bmesh.new()
    b.from_mesh(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh())
    b.transform(o.matrix_world)
    v = abs(b.calc_volume(signed=True))
    b.free()
    return v


def een_stuk(o):
    b = bmesh.new()
    b.from_mesh(o.data)
    b.verts.ensure_lookup_table()
    if not b.verts:
        b.free()
        return False
    gezien, rij = {b.verts[0].index}, [b.verts[0]]
    while rij:
        v = rij.pop()
        for e in v.link_edges:
            w = e.other_vert(v)
            if w.index not in gezien:
                gezien.add(w.index)
                rij.append(w)
    n = len(b.verts)
    b.free()
    return len(gezien) == n


def ronde(naam, achter_knie, nep_zwaai=False):
    """Eén keer Figure from rig. Geeft (weg mm3, {knie: (bereik, zwaai_van)}, [(sleutel, e/dikte, wand mm)], delen)."""
    vorm = importlib.import_module(P + "betaald.scharnier_vorm")
    figm = importlib.import_module(P + "betaald.figuur")
    u = importlib.import_module(P + "eigenschappen").eenheid_per_mm(bpy.context.scene)
    body = bpy.data.objects[naam]
    v0 = vol(body)
    echt_knie, echt_maten, echt_plaats = vorm.ACHTER_KNIE, vorm.maten, figm.plaats_gewricht
    nu, maten = [None], []

    def plaats(context, sleutel, *a, **k):
        nu[0] = sleutel
        return echt_plaats(context, sleutel, *a, **k)

    def meet(bvh, frame, s, stand, uu):
        m, r = echt_maten(bvh, frame, s, stand, uu)
        if m is not None:
            zij = [vorm.straal_tot_huid(bvh, frame, d) for d in ((0, 1, 0), (0, -1, 0))]
            wand = (min(zij[0] + m["e"], zij[1] - m["e"]) - (m["rn"] + s / 2)) / uu
            maten.append((nu[0], m["e"] / (2 * m["wy"]), wand))
        return m, r

    zw = importlib.import_module(P + "betaald.scharnier_zwaai")
    echt_zwaai = zw.uitsnijden

    def zwaai_nep(a, b, punt, h, buig, lid, bol, stand, voor, achter, *rest):
        if vorm.ACHTER_NU[0] is not None:
            return min(voor, stand - 8.0), achter, False
        return echt_zwaai(a, b, punt, h, buig, lid, bol, stand, voor, achter, *rest)

    if achter_knie is not None:
        vorm.ACHTER_KNIE = achter_knie
    vorm.maten, figm.plaats_gewricht = meet, plaats
    if nep_zwaai:
        zw.uitsnijden = zwaai_nep
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {str(e).strip()[:300]}"
    finally:
        vorm.ACHTER_KNIE, vorm.maten, figm.plaats_gewricht, zw.uitsnijden = echt_knie, echt_maten, echt_plaats, echt_zwaai
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
    weg = (v0 - sum(vol(o) for o in delen)) / u ** 3
    knie = {}
    for o in delen:
        for rec in figm.lees(o):
            if rec.get("preset") == "KNEE" and rec["naam"] not in knie:
                d = next((x for x in delen if x.get("cj_soort") == "SCHARNIER" and x.get("cj_snijpunt") is not None
                          and max(abs(c - q) for c, q in zip(x["cj_snijpunt"], rec["punt"])) < 1e-3), None)
                knie[rec["naam"]] = (rec.get("graden"), None if d is None else d.get("cj_zwaai_van"))
    over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), "")
    log(f"ACHTER_KNIE {vorm.ACHTER_KNIE if achter_knie is None else achter_knie}: {r}, {len(delen)} delen, "
        f"weg {weg:.0f} mm3, knieen {knie}, maten {[(s, round(e, 3), round(w, 2)) for s, e, w in maten]}, overgeslagen {over}")
    return weg, knie, maten, delen, vorm


def vlag():
    """Zonder snijden: welke ACHTER_NU ziet de snede per geval, en staat hij daarna weer op None."""
    vorm = importlib.import_module(P + "betaald.scharnier_vorm")
    figm = importlib.import_module(P + "betaald.figuur")
    echt, gezien, nu = figm._snij, {}, [None, None]

    def snij(context, soort, stand, graden_vrij=0):
        rij = gezien.setdefault(nu[0], [])
        rij.append(vorm.ACHTER_NU[0])
        if nu[1] and len(rij) == 1:
            raise RuntimeError("Error: " + nu[1])
        return {"CANCELLED"}
    figm._snij = snij
    gevallen = (("KNEE open", "KNEE", "The cut gave no watertight parts (bad edges: part A 0, part B 3); the mesh is unchanged.", None),
                ("KNEE overlap", "KNEE", "The parts overlap before they move; the mesh is unchanged.", None),
                ("KNEE schuin", "KNEE", None, ("HINGE", 90)),
                ("ELBOW", "ELBOW", None, None), ("ANKLE", "ANKLE", None, None))
    try:
        for naam, sleutel, fout, over in gevallen:
            nu[:] = [naam, fout]
            figm.plaats_gewricht(bpy.context, sleutel, soort_over=over)
    finally:
        figm._snij = echt
    verwacht = {"KNEE open": [0.0, None], "KNEE overlap": [0.0], "KNEE schuin": [None], "ELBOW": [None], "ANKLE": [None]}
    check(gezien == verwacht and vorm.ACHTER_NU[0] is None and not vorm.TERUG[0],
          f"alleen een gewone knie krijgt ACHTER_KNIE; alleen na open randen nog eens met de oude as ({gezien}), daarna None")


def main():
    naam = figuur()
    vlag()
    rigm = importlib.import_module(P + "betaald.rig")
    echt = rigm.gewrichten
    rigm.gewrichten = lambda a, meer=False: [x for x in echt(a, meer) if "knee" in x[2].lower()]
    pad = os.path.join(tempfile.mkdtemp(), "figuur.blend")
    bpy.ops.wm.save_as_mainfile(filepath=pad, copy=True)
    weg_oud, knie_oud, _m, _d, _v = ronde(naam, 0.15)
    bpy.ops.wm.open_mainfile(filepath=pad)
    weg, knie, maten, delen, vorm = ronde(naam, None)
    if SOORT == "rigify":
        delen_ok = all(importlib.import_module(P + "gesloten").is_gesloten(o)[0] and een_stuk(o) for o in delen)
        bpy.ops.wm.open_mainfile(filepath=pad)
        _w, knie_nep, maten_nep, delen_nep, _v = ronde(naam, None, nep_zwaai=True)
        ke = [round(e, 3) for s, e, _w2 in maten_nep if s == "KNEE"]
        check(len(knie_nep) == 2 and all(g is not None and g >= knie_oud.get(n, (999, 0))[0] - 1.0
                                         for n, (g, _z) in knie_nep.items()) and 0.15 in ke,
              f"zwaai mislukt bij de as in het midden: knie met de oude as op vol bereik ({knie_nep}, e per poging {ke})")
        check(all(importlib.import_module(P + "gesloten").is_gesloten(o)[0] and een_stuk(o) for o in delen_nep),
              f"na de terugval {len(delen_nep)} delen, alle gesloten en één stuk")
    rigm.gewrichten = echt
    log(f"Blender {bpy.app.version_string}, {SOORT}")
    check(vorm.ACHTER_KNIE == 0.0 and vorm.ACHTER_NU[0] is None, "ACHTER_KNIE is 0 en ACHTER_NU staat na afloop op None")
    check(len(knie) == 2, f"beide knieën geplaatst ({sorted(knie)})")
    km = [(e, w) for s, e, w in maten if s == "KNEE"]
    check(bool(km) and all(abs(e) < 1e-9 for e, _w in km), f"knie: as midden in het lid, e = 0 ({[round(e, 3) for e, _w in km]})")
    check(bool(km) and all(w >= 0.3 for _e, w in km), f"knie: wand minstens 0,3 mm ({[round(w, 2) for _e, w in km]})")
    if SOORT == "rigify":
        check(len(knie) == 2 and all(z is not None for _g, z in knie.values()),
              f"zwaai-uitsparing bij elke knie ({ {n: z for n, (_g, z) in knie.items()} })")
    check(weg < weg_oud, f"minder volume weg: {weg:.0f} mm3 tegen {weg_oud:.0f} met de oude as")
    for n, (g, _z) in knie.items():
        g_oud = knie_oud.get(n, (None, None))[0]
        check(g is not None and g_oud is not None and g >= g_oud - 1.0, f"{n}: bereik {g} tegen {g_oud} met de oude as")
    if SOORT != "rigify":
        ges = importlib.import_module(P + "gesloten")
        delen_ok = all(ges.is_gesloten(o)[0] and een_stuk(o) for o in delen)
    check(delen_ok, f"{len(delen)} delen, alle gesloten en één stuk")
    log(f"KLAAR {len(FOUT)} FOUT")


main()
