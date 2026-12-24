"""E51: zet Pro 1.2.30 meer gewrichten als de benen eerst uit elkaar staan? Alleen de hoofdchat draait dit (Blender).

  python -B -X utf8 e51-meet-benen.py --plan        wat er gemeten wordt, zonder Blender
  python -B -X utf8 e51-meet-benen.py               twee broekfiguren, zonder en met spreiden (4 runs, ongeveer 20 tot 50 minuten)
  python -B -X utf8 e51-meet-benen.py --jas         daarna de twee jassen erbij (4 runs)
  python -B -X utf8 e51-meet-benen.py --tabel       tabel over wat er ligt, zonder Blender
Extra: --alleen <figuur>  --hoek <graden>  --opnieuw  --bewaar (.blend per run, om te bekijken)  --tijd <s per run>  --wacht <min>
Doet wat een gebruiker doet: Pose Mode, elk dijbot naar buiten draaien, voet terugdraaien, Make watertight, Figure from rig.
Er wordt geen houding toegepast: Pro neemt het figuur zoals het in beeld staat. Slot, geheugengrens, zip, hervatten en STOP
komen uit e19-meet-vroid.py. Uitvoer: dortus-uitgaven/e51-benen-2412/. Wijzigt niets in de repo of in de Blender van Thijs."""
import argparse
import contextlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import time

HIER = os.path.dirname(os.path.abspath(__file__))
E19 = os.path.abspath(os.path.join(HIER, "../../../organisatie/codex/team/rollen-2112/e19-meet-vroid.py"))
UITG = "C:/Users/thijs/Projects/dortus-uitgaven"
VRM = UITG + "/e19-vroid-2412/vrm"
# figuur: (hoek met de meeste voorspelde gewrichten, cloudtelling zonder spreiden, voorspeld zonder, voorspeld met)
BROEK = {"Sakurada_Fumiriya": (10, 3, 5, 9), "AvatarSample_A": (15, 2, 2, 5)}
JAS = {"AvatarSample_B": (10, 0, 2, 5), "AvatarSample_C": (15, 3, 4, 5)}


# ------------------------------------------------------------------------------------------------ binnen Blender
def spreid(rig, graden):
    """Zoals met de hand in vooraanzicht: dijbot om de voor-achteras (wereld-Y) naar buiten, daarna de voet evenveel terug."""
    import bpy
    from math import radians
    from mathutils import Matrix
    mw = rig.matrix_world.copy()

    def kop(bot):
        return mw @ rig.pose.bones[bot].head

    def draai(bot, hoek):
        pb, p = rig.pose.bones[bot], kop(bot)
        m = Matrix.Translation(p) @ Matrix.Rotation(hoek, 4, "Y") @ Matrix.Translation(-p)
        pb.matrix = mw.inverted() @ m @ mw @ pb.matrix
        bpy.context.view_layer.update()
    mid = (kop("J_Bip_L_UpperLeg").x + kop("J_Bip_R_UpperLeg").x) / 2
    uit = {}
    for k in "LR":
        dij, voet = f"J_Bip_{k}_UpperLeg", f"J_Bip_{k}_Foot"
        kant, voor = (1 if kop(dij).x > mid else -1), kop(voet)
        draai(dij, -kant * radians(graden))
        draai(voet, kant * radians(graden))
        weg = (kop(voet).x - voor.x) * kant
        if weg <= 0:
            raise RuntimeError(f"{k}: de voet ging naar binnen ({weg:.1f} mm)")
        uit[k] = round(weg, 1)
    return uit


def binnen():
    import importlib
    import bmesh
    import bpy
    pad, zip_, vrm, hoek, bewaar_blend = sys.argv[sys.argv.index("--") + 1:][:5]
    hoek, hoogte, t0, u = float(hoek), 300.0, time.time(), {"status": "BEZIG"}

    def bewaar(**k):
        u.update(k, sec=round(time.time() - t0, 1))
        with open(pad, "w", encoding="utf-8") as f:
            json.dump(u, f, indent=1, ensure_ascii=False)

    def kies(obs, actief):
        for o in bpy.context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        for o in obs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = actief
        bpy.context.view_layer.update()

    # Tot en met samenvoegen gelijk aan e19-meet-vroid.py, zodat 0 graden met die meting te vergelijken is.
    bpy.ops.extensions.package_install_files(filepath=zip_, repo="user_default", enable_on_install=True)
    if not hasattr(bpy.types, "CLICK_JOINTS_OT_figuur_uit_rig"):
        raise RuntimeError("Pro niet geladen")
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.import_scene.gltf(filepath=vrm, bone_heuristic="TEMPERANCE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o)
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    body = bpy.data.objects.get("Body") or max(meshes, key=lambda o: len(o.data.polygons))
    bpy.context.view_layer.update()
    rig.scale = rig.scale * (hoogte / body.dimensions.z)
    bpy.context.view_layer.update()
    kies(list(bpy.context.scene.objects), rig)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    kies(meshes, body)
    if len(meshes) > 1:
        bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    if not any(m.type == "ARMATURE" and m.object is rig for m in body.modifiers):
        raise RuntimeError("het lichaam zit niet met een Armature-modifier op de rig, spreiden zou niets doen")
    if hoek:  # het enige verschil met de run zonder spreiden
        u["voet_naar_buiten_mm"] = spreid(rig, hoek)
    inst = bpy.context.scene.click_joints
    inst.voxel_mm = 0.5
    try:
        bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        u["dicht_geweigerd"] = str(e).strip()[:400]
    body = bpy.context.view_layer.objects.active
    if not any(m.type == "ARMATURE" for m in body.modifiers):
        body.modifiers.new("Armature", "ARMATURE").object = rig
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    bpy.context.view_layer.update()
    bewaar(vlakken=len(body.data.polygons), voxel_echt=round(float(body.get("cj_voxel", 0)), 3), maat=[round(x, 1) for x in body.dimensions])

    # Staat hij recht? Per kant de laagste punten van de voet: hoeveel mm van de zool raakt de grond.
    mw, knie = body.matrix_world, {k: rig.matrix_world @ rig.pose.bones[f"J_Bip_{k}_LowerLeg"].head for k in "LR"}
    punten = [mw @ v.co for v in body.data.vertices]
    grond, mid = min(p.z for p in punten), (knie["L"].x + knie["R"].x) / 2
    u["zool_mm"] = {}
    for k in "LR":
        laag = [p for p in punten if p.z < grond + 0.6 and (p.x - mid) * (knie[k].x - mid) > 0]
        u["zool_mm"][k] = [round(max(p[i] for p in laag) - min(p[i] for p in laag), 1) for i in (0, 1)] if laag else None
    # Zitten de benen aan elkaar op kniehoogte? Zelfde proef als e19: ligt links in dezelfde lus als rechts?
    bm = bmesh.new()
    bm.from_mesh(body.data)
    bm.transform(mw)
    snee = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, knie["L"].z), plane_no=(0, 0, 1),
                                  clear_inner=True, clear_outer=True)["geom_cut"]
    ouder = {v: v for v in snee if isinstance(v, bmesh.types.BMVert)}

    def top(v):
        while ouder[v] is not v:
            ouder[v] = v = ouder[ouder[v]]
        return v
    for e in snee:
        if isinstance(e, bmesh.types.BMEdge):
            ouder[top(e.verts[0])] = top(e.verts[1])
    lus = {}
    for v in ouder:
        lus.setdefault(top(v), []).append(v.co.x)
    x0, x1 = sorted((knie["L"].x, knie["R"].x))
    u["knie_samen"] = any(min(x) < x0 and max(x) > x1 for x in lus.values())
    bm.free()
    bewaar()

    kies([body], body)
    fignaam = body.name
    try:
        u["knop"] = str(bpy.ops.click_joints.figuur_uit_rig())
    except RuntimeError as e:
        u["knop"] = "fout: " + str(e).strip()[:400]
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    ges = importlib.import_module("bl_ext.user_default.click_joints.gesloten")
    eigen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == fignaam and o.type == "MESH"]
    delen = [o for o in eigen if o.visible_get()]
    over = next((o["cj_rig_overgeslagen"] for o in delen + eigen if o.get("cj_rig_overgeslagen")), "")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, fignaam)
    if bewaar_blend == "1":
        bpy.ops.wm.save_as_mainfile(filepath=pad[:-5] + ".blend", compress=True)
    bewaar(gewrichten=[fig.regel(x) for x in alle], aantal=len(alle), overgeslagen=over, delen=len(delen),
           open=[o.name for o in delen if not ges.is_gesloten(o)[0]], status="KLAAR")
    print("E51 KLAAR", len(alle), "gewrichten; overgeslagen:", over, flush=True)


# ------------------------------------------------------------------------------------------------ buiten Blender
def laad_e19():
    spec = importlib.util.spec_from_file_location("e19", E19)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def naam(f, hoek):
    return f"{f}__{hoek:g}"


def meet(f, hoek, a, e19):
    pad = os.path.join(a.uit, naam(f, hoek) + ".json")
    if (e19.lees(pad) or {}).get("status") in ("KLAAR", "GESTOPT") and not a.opnieuw:
        return
    vrm = os.path.join(VRM, f + ".vrm")
    if not os.path.exists(vrm):
        return e19.zeg(f"{f}: bestand ontbreekt in {VRM}")
    huis = os.path.join(a.uit, "bl")
    env = {k: v for k, v in os.environ.items() if not k.startswith("BLENDER_USER_")}
    env.update(BLENDER_USER_RESOURCES=huis, BLENDER_USER_CONFIG=huis + "/config", BLENDER_USER_EXTENSIONS=huis + "/extensions")
    for d in ("config", "extensions"):
        os.makedirs(os.path.join(huis, d), exist_ok=True)
    with e19.blenderslot(a):
        with contextlib.suppress(OSError):
            os.remove(pad)
        t = time.time()
        with open(pad[:-5] + ".log", "w", encoding="utf-8") as log:
            try:
                rc = subprocess.run([*a.blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--",
                                     pad, e19.VERSIES["1.2.30"], vrm, str(hoek), "1" if a.bewaar else "0"], env=env, stdout=log,
                                    stderr=subprocess.STDOUT, timeout=a.tijd).returncode
            except subprocess.TimeoutExpired:
                rc = f"langer dan {a.tijd} s"
    u = e19.lees(pad) or {}
    if u.get("status") != "KLAAR":
        u.update(status="GESTOPT", reden=str(rc))
    u.update(figuur=f, hoek=hoek, totaal_s=round(time.time() - t))
    e19.schrijf(pad, u)
    e19.zeg(naam(f, hoek), u["status"], u.get("aantal", u.get("reden")), "van 9,", u["totaal_s"], "s;", u.get("overgeslagen", "")[:160])


def tabel(a, e19):
    r = [x for x in (e19.lees(os.path.join(a.uit, n)) for n in sorted(os.listdir(a.uit)) if n.endswith(".json") and "__" in n) if x and "figuur" in x]
    uit = ["# Gewrichten van de 9, Pro 1.2.30, 30 cm, Blender 5.3.0 (GEZIEN)", "", "| figuur | hoek | gewrichten | knie en heup | voorspeld | benen samen bij de knie | open delen | zool links, rechts (mm) | s |", "|---" * 9 + "|"]
    for x in sorted(r, key=lambda x: (x["figuur"], x["hoek"])):
        v = {**BROEK, **JAS}.get(x["figuur"], (None, "?", "?", "?"))
        ok = x["status"] == "KLAAR"
        been = sum(1 for g in x.get("gewrichten") or [] if re.search(r"hip|knee", str(g), re.I))
        uit.append(f"| {x['figuur']} | {x['hoek']:g} | {str(x['aantal']) + ('*' if x.get('dicht_geweigerd') else '') if ok else 'gestopt: ' + x.get('reden', '')} | {been if ok else '-'} | "
                   f"{v[2] if not x['hoek'] else v[3] if x['hoek'] == v[0] else '-'} | {x.get('knie_samen')} | {len(x.get('open') or [])} | {x.get('zool_mm')} | {x.get('totaal_s')} |")
    uit += ["", "* = Make watertight weigerde.", ""]
    uit += [f"- {x['figuur']} {x['hoek']:g}: overgeslagen: {x.get('overgeslagen') or 'niets'}" for x in r]
    paar = {}
    for x in r:
        if x["status"] == "KLAAR":
            paar.setdefault(x["figuur"], {})[x["hoek"]] = x["aantal"]
    winst = {f: max(n for h, n in p.items() if h) - p[0] for f, p in paar.items() if 0 in p and len(p) > 1}
    uit += ["", "Winst door spreiden: " + (", ".join(f"{f} {n:+d}" for f, n in winst.items()) or "nog niet te zeggen") + "."]
    with open(os.path.join(a.uit, "tabel.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(uit) + "\n")
    print("\n".join(uit))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for vlag in ("--plan", "--tabel", "--opnieuw", "--jas", "--bewaar"):
        p.add_argument(vlag, action="store_true")
    p.add_argument("--alleen")
    p.add_argument("--hoek", type=float, help="deze hoek in plaats van de voorspelde beste")
    p.add_argument("--uit", default=UITG + "/e51-benen-2412")
    p.add_argument("--blender", nargs="+")
    p.add_argument("--slot")
    p.add_argument("--tijd", type=int, default=2700)
    p.add_argument("--wacht", type=float, default=600)
    p.add_argument("--pauze", type=float, default=15)
    p.add_argument("--vrij", type=int, default=4500, help="MB vrij geheugen voor een start")
    a = p.parse_args()
    e19 = laad_e19()
    a.blender, a.slot = a.blender or [e19.BLENDER], a.slot or e19.SLOT
    fig = {**BROEK, **(JAS if a.jas else {})}
    if a.alleen:
        fig = {f: v for f, v in {**BROEK, **JAS}.items() if f == a.alleen}
    # eerst met spreiden, dan zonder: zo is na een kwartier al bekend of het iets doet
    runs = [(f, h) for f, v in fig.items() for h in (a.hoek if a.hoek is not None else float(v[0]), 0.0)]
    if a.plan:
        for f, h in runs:
            print(naam(f, h), (e19.lees(os.path.join(a.uit, naam(f, h) + ".json")) or {}).get("status", "nog doen"))
        return print(len(runs), "runs")
    os.makedirs(a.uit, exist_ok=True)
    if not a.tabel:
        for f, h in runs:
            meet(f, h, a, e19)
    tabel(a, e19)


if __name__ == "__main__":
    binnen() if "bpy" in sys.modules else main()
