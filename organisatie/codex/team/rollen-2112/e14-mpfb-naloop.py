"""E14: loopt de stappen van e14-mpfb-pagina.md na in Blender 5.3 zonder scherm, met de GRATIS Click Joints.
Nog niet gedraaid (E14 mocht geen Blender starten); alleen de schrijfwijze is gecontroleerd.

Draaien vanuit Git Bash in de repomap, één Blender tegelijk. BLENDER_USER_RESOURCES is verplicht: anders zet de gratis
zip zich over de Click Joints Pro in het echte profiel heen.
  P=organisatie/codex/team/rollen-2112; U=$(cygpath -m "$(mktemp -d)")
  BLENDER_USER_RESOURCES=$U/profiel PYTHONUTF8=1 C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe \
    -b --offline-mode --factory-startup --python $P/e14-mpfb-naloop.py -- \
    producten/blender-gewrichten/uitgave/click_joints-0.1.14.zip \
    commercie/filmpjes/studio/modellen/makehuman-base.obj $U/uit [mpfb-2.0.18.zip]

Zonder vierde argument: de CC0-basis van MakeHuman (die staat in onze repo) met een kale rig met de botnamen van MPFB.
Dat is dezelfde vorm als waar MPFB mee begint, maar niet een echte MPFB-mens: N1 en N2 worden dan niet nagelopen.
Met de zip van MPFB: echte mens, standaardrig, het pak uit e2e/mpfb, en de echte knop Create export copy.

Omgeving: E14_HOOGTES (mm, standaard 300,360,420; stopt bij de eerste hoogte met twee goede ellebogen),
E14_VOXEL (0.8), E14_NAAKT=1 (alleen bij MPFB: zonder pak).
Uitslag: regels [e14], <uitmap>/uitslag.json, laatste regel "KLAAR n FOUT". N1 tot N7 zijn de merktekens in de pagina.
"""
import importlib
import json
import os
import shutil
import struct
import sys
import time
import traceback

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
PAK = os.path.join(REPO, "producten", "blender-gewrichten", "e2e", "mpfb", "clothes", "male_casualsuit02")
HOOGTES = [float(x) for x in os.environ.get("E14_HOOGTES", "300,360,420").split(",")]
VOXEL = float(os.environ.get("E14_VOXEL", "0.8"))
KIJK = Vector((0.0, 1.0, 0.0))  # vooraanzicht (Numpad 1): je kijkt langs +Y
# Waar op het lid klikken: 0 = op het gewricht, daarna verder de onderarm in, als laatste iets de bovenarm in.
PLEKKEN = {"elbow": (0.0, 0.15, 0.3, -0.15), "knee": (0.0, 0.1, -0.1)}
FOUT, UITSLAG = [], {"hoogtes": []}


def log(t):
    print(f"[e14] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)
    return ok


def ververs():
    bpy.context.view_layer.update()


def kies(ob):
    ververs()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def staat(ob):
    """(foute randen, losse stukken) van de mesh."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    fout = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    gezien, stukken = set(), 0
    for v in bm.verts:
        if v.index in gezien:
            continue
        stukken += 1
        gezien.add(v.index)
        stapel = [v]
        while stapel:
            w = stapel.pop()
            for e in w.link_edges:
                x = e.other_vert(w)
                if x.index not in gezien:
                    gezien.add(x.index)
                    stapel.append(x)
    bm.free()
    return fout, stukken


def bvh_van(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.transform(ob.matrix_world)
    boom = BVHTree.FromBMesh(bm)
    bm.free()
    return boom


def wereld_z(ob):
    zs = [(ob.matrix_world @ v.co).z for v in ob.data.vertices]
    return min(zs), max(zs)


def zichtbaar():
    return [o for o in bpy.context.view_layer.objects if o.type == "MESH" and o.visible_get()]


def schone_scene():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 1.0, "METERS"  # zoals een nieuw Blender-bestand


# ---------- de mens, op ware grootte in meters ----------
def mens_basis(obj):
    bpy.ops.wm.obj_import(filepath=obj, use_split_groups=True, use_split_objects=True)
    lijf = next(o for o in bpy.data.objects if o.name == "body")
    kies(lijf)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    p = {}
    for o in bpy.data.objects:
        if o.name.startswith("joint-"):
            vs = [o.matrix_world @ v.co for v in o.data.vertices]
            p[o.name[6:]] = sum(vs, Vector()) / len(vs)
    for o in list(bpy.data.objects):
        if o is not lijf:
            bpy.data.objects.remove(o)
    laag = min(v.co.z for v in lijf.data.vertices)

    def zet(c):
        return Vector((c.x, c.y, c.z - laag)) * 0.1  # het bestand staat in decimeters, met de voeten onder nul

    for v in lijf.data.vertices:
        v.co = zet(v.co)
    lijf.data.update()
    lijf.name = "Human"
    p = {k: zet(c) for k, c in p.items()}
    data = bpy.data.armatures.new("Human.rig")
    rig = bpy.data.objects.new("Human.rig", data)
    bpy.context.scene.collection.objects.link(rig)
    kies(rig)
    bpy.ops.object.mode_set(mode="EDIT")
    for k, z in (("l", "L"), ("r", "R")):
        for naam, a, b in ((f"upperarm01.{z}", f"{k}-shoulder", f"{k}-elbow"), (f"lowerarm01.{z}", f"{k}-elbow", f"{k}-hand"),
                           (f"upperleg01.{z}", f"{k}-upper-leg", f"{k}-knee"), (f"lowerleg01.{z}", f"{k}-knee", f"{k}-ankle")):
            bot = data.edit_bones.new(naam)
            bot.head, bot.tail = p[a], p[b]
    bpy.ops.object.mode_set(mode="OBJECT")
    lijf.parent = rig
    lijf.modifiers.new("Armature", "ARMATURE").object = rig  # geen gewichten: de vorm blijft zoals hij is
    ververs()
    return lijf, rig


def mens_mpfb():
    mod = "bl_ext.user_default.mpfb"
    HS = importlib.import_module(mod + ".services.humanservice").HumanService
    lijf = HS.create_human(scale=0.1)  # 0.1 = knop Scale factor: Meter
    HS.add_builtin_rig(lijf, "default_no_toes")
    if os.environ.get("E14_NAAKT") != "1":
        doel = os.path.join(bpy.utils.extension_path_user(mod, create=True), "data", "clothes", os.path.basename(PAK))
        if not os.path.isdir(doel):
            shutil.copytree(PAK, doel)
        HS.add_mhclo_asset(os.path.join(doel, os.path.basename(PAK) + ".mhclo"), lijf, asset_type="Clothes", subdiv_levels=0)
    ververs()
    oud = set(bpy.data.objects)
    kies(lijf)
    r = bpy.ops.mpfb.export_copy()  # stap 2 van de pagina, met de standaardkeuzes
    nieuw = [o for o in bpy.data.objects if o not in oud]
    log(f"export copy: {r}, nieuw {[(o.name, o.type) for o in nieuw]}")
    rig = next((o for o in nieuw if o.type == "ARMATURE"), None)
    kopie = next((o for o in nieuw if o.type == "MESH" and o.name == lijf.name + "_export_copy"), None)  # niet het pak
    if not check(rig is not None and kopie is not None, "N1 Create export copy geeft een kopie met rig en lijf"):
        raise RuntimeError("geen export copy")
    for o in list(bpy.context.view_layer.objects):
        if o in oud:
            o.hide_set(True)
    ververs()
    return kopie, rig


def bot_punt(rig, naam, eind="head"):
    return rig.matrix_world @ getattr(rig.pose.bones[naam], eind)


def punten(rig):
    p = {}
    for z in "LR":
        pols = f"lowerarm02.{z}" if f"lowerarm02.{z}" in rig.pose.bones else f"lowerarm01.{z}"
        enkel = f"lowerleg02.{z}" if f"lowerleg02.{z}" in rig.pose.bones else f"lowerleg01.{z}"
        p[f"elbow_{z}"] = (bot_punt(rig, f"lowerarm01.{z}"), bot_punt(rig, pols, "tail"), bot_punt(rig, f"upperarm01.{z}"))
        p[f"knee_{z}"] = (bot_punt(rig, f"lowerleg01.{z}"), bot_punt(rig, enkel, "tail"), bot_punt(rig, f"upperleg01.{z}"))
    return p


# ---------- één gewricht, zoals een gebruiker het doet ----------
def klik(boom, p):
    """Shift + rechtsklik in vooraanzicht: cursor op de huid vóór p, Z-as naar de kijker. False als de klik mist."""
    treffer = boom.ray_cast(Vector((p.x, p.y - 10.0, p.z)), KIJK)
    if treffer[0] is None:
        return False
    bpy.context.scene.cursor.matrix = Matrix.Translation(treffer[0]) @ (-KIJK).to_track_quat("Z", "Y").to_matrix().to_4x4()
    return True


def gewricht(naam, bron, p, paneel):
    """Probeert de plekken op volgorde. Geeft (regel, deel met het lid, rest); delen None als niets lukte."""
    kop, eind, boven = p
    boom = bvh_van(bron)
    pogingen = []
    for t in PLEKKEN[naam.split("_")[0]]:
        plek = kop.lerp(eind, t) if t >= 0 else kop.lerp(boven, -t)
        rij = {"plek": t}
        pogingen.append(rij)
        if not klik(boom, plek):
            rij["uitslag"] = "klik mist het figuur"
            continue
        kies(bron)
        voor, t0 = set(bpy.data.objects), time.time()
        try:
            rij["knop"] = str(bpy.ops.click_joints.plaats(kijk_richting=tuple(KIJK)))
        except RuntimeError as e:
            rij["knop"] = "fout: " + str(e).strip()[:200]
        rij["s"] = round(time.time() - t0, 1)
        nieuw = [o for o in bpy.data.objects if o not in voor]
        a = next((o for o in nieuw if o.get("cj_deel") == "A"), None)
        b = next((o for o in nieuw if o.get("cj_deel") == "B"), None)
        if a is None or b is None:
            rij["uitslag"] = "Too thin" if any("_joint_too_thin" in o.name for o in nieuw) else "geweigerd (zie melding hierboven)"
            for o in nieuw:
                bpy.data.objects.remove(o)
            bron.hide_set(False)
            log(f"{naam} op {t:+.2f}: {rij['uitslag']} {rij['knop']}")
            continue
        schaal = bpy.context.scene.unit_settings.scale_length * 1000.0
        rij.update(uitslag={"groen": "Good fit", "oranje": "Tight"}.get(a["cj_passing"], a["cj_passing"]),
                   kogel_mm=round(2 * a["cj_kogel_r"] * schaal, 2), wand_mm=round(a["cj_wand_mm"], 2),
                   paneel=paneel.buig_tekst(a), dicht=[staat(a)[0] == 0, staat(b)[0] == 0], bijgesteld=a.get("cj_bijgesteld", ""))
        # Het lid is het deel waar de pols of enkel het dichtst bij ligt.
        lid, rest = sorted((a, b), key=lambda o: bvh_van(o).find_nearest(eind)[3])
        rij["lid_mm"] = [round(x * schaal, 1) for x in lid.dimensions]
        log(f"{naam} op {t:+.2f}: {rij['uitslag']}, kogel {rij['kogel_mm']} mm, wand {rij['wand_mm']} mm, {rij['paneel']}, "
            f"dicht {rij['dicht']}, lid {rij['lid_mm']} mm, {rij['s']} s, cursor: {rij['bijgesteld']}")
        if rij["uitslag"] == "Good fit":
            return {"gewricht": naam, "goed": rij, "pogingen": pogingen}, lid, rest
        for o in (a, b):
            bpy.data.objects.remove(o)
        bron.hide_set(False)
    return {"gewricht": naam, "goed": None, "pogingen": pogingen}, None, bron


def stl_maat(pad):
    """(driehoeken, breedte, diepte, hoogte) van een binaire STL, in de eenheid van het bestand."""
    with open(pad, "rb") as f:
        f.seek(80)
        n = struct.unpack("<I", f.read(4))[0]
        lo, hi = [1e18] * 3, [-1e18] * 3
        for _ in range(n):
            w = struct.unpack("<12fH", f.read(50))
            for i in range(9):
                lo[i % 3], hi[i % 3] = min(lo[i % 3], w[3 + i]), max(hi[i % 3], w[3 + i])
    return [n] + [round(hi[i] - lo[i], 1) for i in range(3)]


def ronde(hoogte, obj, met_mpfb, uit, cj):
    log(f"===== figuur van {hoogte:.0f} mm =====")
    r = {"hoogte_mm": hoogte, "gewrichten": []}
    UITSLAG["hoogtes"].append(r)
    schone_scene()
    lijf, rig = mens_mpfb() if met_mpfb else mens_basis(obj)
    sc = bpy.context.scene
    inst = sc.click_joints
    r["standaard"] = {k: getattr(inst, k) for k in ("as_bron", "soort", "kogel_auto", "speling_mm", "formaat")}
    check(r["standaard"]["as_bron"] == "KIJK" and r["standaard"]["soort"] == "KOGEL" and inst.kogel_auto and inst.formaat == "STL",
          f"standaardkeuzes zijn View direction, Ball, Auto, STL: {r['standaard']}")

    # Stap 3: rig kiezen, S, factor. In een bestand in meters is 0,3 eenheid 300 mm.
    lijf_mm = max(lijf.dimensions) * 1000.0
    factor = hoogte / lijf_mm
    kies(rig)
    rig.scale = rig.scale * factor  # wat S met een getal doet: om het eigen middelpunt van de rig, de voeten staan op nul
    ververs()
    r.update(voor_mm=round(lijf_mm), factor=round(factor, 4), na_mm=round(max(lijf.dimensions) * 1000.0, 1))
    check(abs(r["na_mm"] - hoogte) < 1.0, f"N2 rig schalen met S {factor:.3f} maakt van {lijf_mm:.0f} mm {r['na_mm']} mm")
    check(not cj["schaal"].buiten_bereik(lijf, sc), "N2 daarna geen Convert to mm in het paneel")
    p = punten(rig)
    voet = rig.pose.bones.get("foot.L")
    if voet is not None:
        check((rig.matrix_world @ voet.tail).y < (rig.matrix_world @ voet.head).y, "N4 vooraanzicht (Numpad 1) toont de voorkant")

    # Stap 4: Check mesh, Make watertight.
    kies(lijf)
    mee, buiten = cj["gesloten"].figuur_delen(bpy.context, lijf)
    log(f"paneel: + {len(mee) - 1} delen op deze rig, buiten: {buiten}")
    r["mee"] = [o.name for o in mee]
    bpy.ops.click_joints.controleer()
    r["al_dicht"] = bool(lijf["cj_gesloten"])
    if met_mpfb:
        check(not r["al_dicht"], "N3 Check mesh zegt niet dicht, dus de knop Make watertight verschijnt")
    else:
        log(f"Check mesh op de kale basis: dicht {r['al_dicht']} (telt niet: een MPFB-lijf is open bij mond en ogen)")
    inst.voxel_mm = VOXEL
    # Zoals op de pagina: Exploded view uit. Aan staat deel B verschoven in beeld, en gewricht.py rekent de cursor niet terug.
    inst.uit_elkaar = False
    bpy.ops.click_joints.maak_gesloten()
    figuur = bpy.context.view_layer.objects.active
    fout, stukken = staat(figuur)
    r.update(vlakken=len(figuur.data.polygons), stukken=stukken, voxel_mm=round(figuur.get("cj_voxel", 0) * 1000.0, 2))
    check(figuur is not lijf and fout == 0, f"N3 Make watertight: {figuur.name}, {r['vlakken']} vlakken, {stukken} stuk(ken), voxel {r['voxel_mm']} mm")
    lo, hi = wereld_z(figuur)
    r["figuur_mm"] = round((hi - lo) * 1000.0, 1)

    # Stap 5 en 6: linkerelleboog, rechterelleboog, daarna een knie als vergelijking.
    leden, rest = [], figuur
    for naam in ("elbow_L", "elbow_R", "knee_L"):
        rij, lid, rest = gewricht(naam, rest, p[naam], cj["paneel"])
        r["gewrichten"].append(rij)
        if lid is not None:
            leden.append(lid)
            m = rij["goed"]
            check(all(m["dicht"]), f"N5 {naam}: beide delen dicht")
            check(max(m["lid_mm"]) < 0.4 * hoogte, f"N5 {naam}: alleen het lid is los, grootste maat {max(m['lid_mm'])} mm")
    goed = {g["gewricht"] for g in r["gewrichten"] if g["goed"]}
    r["ellebogen"] = len(goed & {"elbow_L", "elbow_R"})
    log(f"N5 op {hoogte:.0f} mm goed: {sorted(goed) or 'niets'}")

    # Stap 7: export, en de bestanden teruglezen.
    if leden:
        doel = os.path.join(uit, f"stl-{hoogte:.0f}")
        shutil.rmtree(doel, ignore_errors=True)
        inst.exportmap = doel
        bpy.ops.click_joints.exporteer()
        r["stl"] = {n: stl_maat(os.path.join(doel, n)) for n in sorted(os.listdir(doel)) if n.endswith(".stl")}
        for n, m in r["stl"].items():
            log(f"stl {n}: {m[0]} driehoeken, {m[1]} x {m[2]} x {m[3]} mm")
        check(len(r["stl"]) == len(leden) + 1, f"N6 {len(leden) + 1} delen, {len(r['stl'])} STL-bestanden")
        grootst = max((max(m[1:]) for m in r["stl"].values()), default=0)
        check(0.5 * hoogte < grootst < 1.05 * hoogte, f"N6 STL staat in millimeters: grootste deel {grootst} mm")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uit, f"e14-{hoogte:.0f}.blend"), copy=True)
    return r["ellebogen"] == 2


def main():
    a = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, obj, uit = (os.path.abspath(x) for x in a[:3])
    mpfb_zip = os.path.abspath(a[3]) if len(a) > 3 else None
    if not os.environ.get("BLENDER_USER_RESOURCES"):
        raise SystemExit("[e14] Zet eerst BLENDER_USER_RESOURCES op een lege map, anders overschrijft dit Click Joints Pro.")
    os.makedirs(uit, exist_ok=True)
    os.makedirs(os.environ["BLENDER_USER_RESOURCES"], exist_ok=True)
    for z in (zip_pad, mpfb_zip):
        if z:
            bpy.ops.extensions.package_install_files(filepath=z, repo="user_default", enable_on_install=True)
    assert "figuur_uit_rig" not in dir(bpy.ops.click_joints), "dit is niet de gratis zip"
    cj = {m: importlib.import_module("bl_ext.user_default.click_joints." + m) for m in ("gesloten", "paneel", "schaal")}
    UITSLAG.update(blender=bpy.app.version_string, addon=os.path.basename(zip_pad),
                   mens="MPFB" if mpfb_zip else "MakeHuman-basis (CC0) met nagebouwde rig")
    log(f"Blender {UITSLAG['blender']}, {UITSLAG['addon']}, mens: {UITSLAG['mens']}")
    klaar = None
    for h in HOOGTES:
        if ronde(h, obj, bool(mpfb_zip), uit, cj):
            klaar = h
            break
    UITSLAG["eerste_hoogte_met_twee_ellebogen_mm"] = klaar
    check(klaar is not None, f"N7 twee ellebogen met Good fit, eerste hoogte: {klaar} mm (geprobeerd: {HOOGTES})")


if __name__ == "__main__":
    try:
        main()
    except Exception:  # noqa: BLE001
        FOUT.append("gestopt door een fout")
        traceback.print_exc()
    UITSLAG["fout"] = FOUT
    if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 3:
        map_ = os.path.abspath(sys.argv[sys.argv.index("--") + 3])
        if os.path.isdir(map_):
            with open(os.path.join(map_, "uitslag.json"), "w", encoding="utf-8") as fh:
                json.dump(UITSLAG, fh, indent=1, default=str)
    log(f"KLAAR {len(FOUT)} FOUT")
    sys.stdout.flush()
    os._exit(1 if FOUT else 0)
