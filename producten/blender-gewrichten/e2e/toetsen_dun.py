"""Toets R9 (Pro 1.2.25, 12 dec): dunne kleding (rokpanelen zonder dikte) blijft, met dikte, in plaats van weg te vallen.

Op AvatarSample_D (300 mm) haalde naden.vrije_vellen_weg de rokpanelen weg vóór de remesh: 92% van de rok ontbrak in
de STL's (GEZIEN 12 dec). Nu krijgen ze standaard een schil (betaald/dun.py); alleen bij "Leave it out" gaan ze weg.

Eisen (zonder VRM, een paar seconden):
(a) lijf plus 8 losse rokpanelen (stroken zonder dikte, vrij hangend): standaard 8 vellen met dikte, daarna geen open
    rand, de panelen staan er nog en het figuur wordt nergens meer dan de dikte breder;
(b) een vel met een scherpe vouw (zoals de schoenvellen van D): geen enkel nieuw punt verder dan de dikte van het vel
    (bmesh.ops.solidify gaf daar op D punten 100 mm onder de voet);
(c) Thin clothing op "Leave it out": de panelen zijn weg;
(d) Make watertight op een object met rok: de kopie houdt de rok (breedte), telt cj_vellen_dik en de melding zegt het;
(e) een klein los vel (2 mm, zoals de stukjes achter in de nek van D) gaat ook bij Add thickness weg: met dikte sloeg
    Figure from rig op D de nek over (CI 48974493866);
(f) R10 (1.2.26): een zichtbare kopie van de mesh op dezelfde rig gaat niet mee in Make watertight (zelfde vorm op
    dezelfde plek), de rok houdt zijn dikte en de meldingen noemen de overgeslagen kopie, zonder oude stand;
(g) een mouw die aan een jurk met een vrije zoom vastzit, blijft gevuld.
Gebruik: blender -b --factory-startup --python e2e/toetsen_dun.py -- <betaalde zip>
"""
import math
import sys

import bmesh
import bpy
from mathutils import Vector

FOUT = []


def eis(ok, tekst):
    print(("OK   " if ok else "FOUT ") + tekst)
    if not ok:
        FOUT.append(tekst)


def lijf(bm):
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=15, radius2=15, depth=120)


def panelen(bm, n=8, rijen=6):
    """n losse stroken stof (twee punten breed), boven bij het lijf, onder wijd uit: elk punt ligt op een open rand."""
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 0.8) / n
        vorige = None
        for j in range(rijen + 1):
            t = j / rijen
            r, z = 17.0 + 23.0 * t, 20.0 - 50.0 * t
            rij = [bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for a in (a0, a1)]
            if vorige:
                bm.faces.new((vorige[0], vorige[1], rij[1], rij[0]))
            vorige = rij


def vouw(bm, x=0.0, z=-80.0):
    """Een vel met een scherpe vouw (bijna 180 graden), los onder het lijf."""
    a = [bm.verts.new((x + i * 4.0, 0.0, z)) for i in range(4)]
    b = [bm.verts.new((x + i * 4.0, 10.0, z)) for i in range(4)]
    c = [bm.verts.new((x + i * 4.0, 0.3, z - 0.5)) for i in range(4)]  # terug gevouwen
    for p, q in ((a, b), (b, c)):
        for i in range(3):
            bm.faces.new((p[i], p[i + 1], q[i + 1], q[i]))


def breedte(bm):
    xs = [v.co.x for v in bm.verts]
    return max(xs) - min(xs)


def main():
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    naden = [m for k, m in sys.modules.items() if k.endswith(".betaald.naden")][0]
    dun = [m for k, m in sys.modules.items() if k.endswith(".betaald.dun")][0]
    wm = bpy.context.window_manager
    eis(wm.cj_dunne_kleding == "KEEP", f"(a) standaard Keep it: {wm.cj_dunne_kleding}")

    # (a) rokpanelen krijgen dikte
    dun.begin(0.5)
    bm = bmesh.new()
    lijf(bm)
    panelen(bm)
    b0 = breedte(bm)
    n = naden.vrije_vellen_weg(bm)
    t = dun.STAND["dikte"]
    eis(n == 8 and dun.STAND["dik"] == 8, f"(a) 8 panelen met dikte: {n}, dik {dun.STAND['dik']}, dikte {t:.2f}")
    naden.dicht_gaten(bm)
    open_ = sum(1 for e in bm.edges if e.is_boundary)
    eis(open_ == 0, f"(a) daarna geen open rand: {open_}")
    rok = sum(1 for f in bm.faces if f.calc_center_median().xy.length > 30.0)
    eis(rok > 0, f"(a) de panelen staan er nog: {rok} vlakken wijd uit")
    eis(breedte(bm) <= b0 + 2 * t + 1e-3, f"(a) nergens breder dan de dikte: {breedte(bm):.2f} tegen {b0:.2f}")
    bm.free()

    # (b) scherpe vouw: geen pieken
    dun.begin(0.5)
    bm = bmesh.new()
    lijf(bm)
    vouw(bm)
    oud = [v.co.copy() for v in bm.verts]
    voor = set(bm.verts)
    naden.vrije_vellen_weg(bm)
    t = dun.STAND["dikte"]
    ver = max((min((v.co - o).length for o in oud) for v in bm.verts if v not in voor), default=-1.0)
    eis(0.0 <= ver <= t * 1.01, f"(b) vouw zonder pieken: verste nieuwe punt {ver:.2f} mm, dikte {t:.2f}")
    bm.free()

    # (e) klein vel weg, ook bij Keep
    dun.begin(0.5)
    bm = bmesh.new()
    lijf(bm)
    panelen(bm)
    k = [bm.verts.new((x, 18.0, 40.0 + z)) for x, z in ((0, 0), (2, 0), (2, 2), (0, 2))]
    bm.faces.new(k)
    n = naden.vrije_vellen_weg(bm)
    over = sum(1 for v in bm.verts if abs(v.co.y - 18.0) < 1.0 and 39.0 < v.co.z < 43.0 and v.co.x > -0.5)
    eis(n == 9 and dun.STAND["dik"] == 8 and over == 0, f"(e) klein vel weg, panelen dik: {n} vellen, dik {dun.STAND['dik']}, over {over}")
    # 31 dec: het kleine vel is hier het laatste eiland; dan ging ook de hele schil van de panelen weg.
    rok = [e for e in bm.edges if sum(v.co.xy.length > 20.0 for v in e.verts) == 2]
    los = sum(1 for e in rok if len(e.link_faces) != 2)
    eis(rok and not los, f"(e) de panelen hebben hun dikte nog: {len(rok)} randen, {los} open")
    bm.free()

    # (g) 31 dec (AvatarSample_B): een jurk met een vrije zoom krijgt dikte, de mouwen die eraan genaaid zijn niet. Een
    # holle mouw om een arm geeft geen elleboog (2 naar 0 gewrichten).
    dun.begin(0.5)
    bm = bmesh.new()

    def buis(ringen, dicht=False):  # ringen: lijsten van 16 punten, elk een eigen lap
        rr = [[bm.verts.new(q) for q in r] for r in ringen]
        for r1, r2 in zip(rr, rr[1:]):
            for i in range(16):
                bm.faces.new((r1[i], r1[(i + 1) % 16], r2[(i + 1) % 16], r2[i]))
        if dicht:
            bm.faces.new(rr[-1])
    h = [2 * math.pi * i / 16 for i in range(16)]
    for sx in (-1, 1):  # benen, ver van de zoom
        buis([[(sx * 5 + 2 * math.cos(a), 2 * math.sin(a), z) for a in h] for z in (0, 60, 120)], True)
    # jurk met een wijde zoom, erboven een mouw op een ring van 12 mm (rechtop, dat maakt voor de regel niet uit)
    buis([[(x + r * math.cos(a), r * math.sin(a), z) for a in h] for x, r, z in ((0, 40, 60), (0, 25, 110), (0, 6, 150))])
    buis([[(6 * math.cos(a), 6 * math.sin(a), z) for a in h] for z in (150, 170, 200)], True)  # mouw, eigen punten
    naden.dicht_gaten(bm)
    mouw = [round(v.co.xy.length, 1) for v in bm.verts if 160 < v.co.z < 180]
    rok = [e for e in bm.edges if all(55 < v.co.z < 115 and v.co.xy.length > 15 for v in e.verts)]
    eis(len(mouw) == 16 and len({round(v.co.xy.length, 1) for e in rok for v in e.verts}) >= 4 and not any(
        e.is_boundary for e in bm.edges), f"(g) jurk dik, mouw gevuld: {len(mouw)} punten halverwege de mouw")
    bm.free()

    # (c) Leave it out
    wm.cj_dunne_kleding = "LEAVE"
    dun.begin(0.5)
    bm = bmesh.new()
    lijf(bm)
    panelen(bm)
    n = naden.vrije_vellen_weg(bm)
    rok = sum(1 for f in bm.faces if f.calc_center_median().xy.length > 20.0)
    eis(n == 8 and rok == 0 and dun.STAND["weg"] == 8, f"(c) Leave it out: {n} weg, {rok} vlakken over")
    bm.free()
    wm.cj_dunne_kleding = "KEEP"

    # (d) Make watertight houdt de rok
    sc = bpy.context.scene
    sc.unit_settings.system, sc.unit_settings.scale_length = "METRIC", 0.001
    for o in list(sc.objects):
        bpy.data.objects.remove(o)
    me = bpy.data.meshes.new("rokfiguur")
    bm = bmesh.new()
    lijf(bm)
    panelen(bm)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("rokfiguur", me)
    sc.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    r = bpy.ops.click_joints.maak_gesloten()
    kopie = bpy.context.view_layer.objects.active
    eis(r == {"FINISHED"} and kopie is not ob, f"(d) Make watertight: {r}, {kopie.name}")
    eis(int(kopie.get("cj_vellen_dik", 0)) == 8, f"(d) cj_vellen_dik {kopie.get('cj_vellen_dik')}")
    eis(kopie.dimensions.x > 70.0, f"(d) rok in de kopie: breedte {kopie.dimensions.x:.1f} mm (lijf 30, rok 80)")
    mm = float(kopie.get("cj_vel_dikte_mm", 0.0))
    eis(0.7 <= mm <= 1.0, f"(d) dikte {mm} mm")
    tekst = dun.tekst(kopie)
    eis(tekst.startswith("Thin clothing kept: 8 thin pieces"), f"(d) melding: {tekst}")
    eis("Leave it out" in dun.tekst(kopie, ["Left hip (x)"]), "(d) bij een overgeslagen gewricht: tip Leave it out")

    # (f) R10 (1.2.26): een zichtbare kopie op dezelfde rig laat de rok niet meer wegvallen
    for o in list(sc.objects):
        bpy.data.objects.remove(o)
    arm = bpy.data.objects.new("rig", bpy.data.armatures.new("rig"))
    sc.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    bot = arm.data.edit_bones.new("Spine")
    bot.head, bot.tail = (0, 0, -60), (0, 0, 60)
    bpy.ops.object.mode_set(mode="OBJECT")
    me = bpy.data.meshes.new("rokfiguur")
    bm = bmesh.new()
    lijf(bm)
    panelen(bm)
    bm.to_mesh(me)
    bm.free()
    figuren = []
    for naam, data in (("rokfiguur", me), ("rokfiguur_kopie", me.copy())):
        o = bpy.data.objects.new(naam, data)
        sc.collection.objects.link(o)
        o.modifiers.new("Armature", "ARMATURE").object = arm
        figuren.append(o)
    ob, dub = figuren
    for o in sc.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    r = bpy.ops.click_joints.maak_gesloten()
    kopie = bpy.context.view_layer.objects.active
    eis(r == {"FINISHED"} and kopie is not ob, f"(f) Make watertight met kopie op de rig: {r}, {kopie.name}")
    eis(list(kopie.get("cj_dubbel", None) or []) == [dub.name], f"(f) kopie overgeslagen: {list(kopie.get('cj_dubbel', None) or [])}")
    eis(int(kopie.get("cj_vellen_dik", 0)) == 8, f"(f) rok houdt dikte: cj_vellen_dik {kopie.get('cj_vellen_dik')}")
    eis(kopie.dimensions.x > 70.0, f"(f) rok in de kopie: breedte {kopie.dimensions.x:.1f} mm")
    # De melding: zoals Make watertight en Figure from rig het doen (eerst dichte_kopie, dan delen_tekst). Keuring
    # 2026-12-12-pro-1226 M2: alleen de namen van dit moment, en daarna geen oude stand meer.
    gesloten = [m for k, m in sys.modules.items() if k.endswith("click_joints.gesloten")][0]
    for o in (ob, dub):
        o.hide_set(False)
    eis("duplicate" not in gesloten.delen_tekst([ob, dub], []), "(f) vóór dichte_kopie geen oude stand in de melding")
    k2, _f = gesloten.dichte_kopie(bpy.context, [ob, dub], 0.5, "rokfiguur_gesloten2")
    samen = gesloten.delen_tekst([ob, dub], [])
    eis(k2 is not None and samen == "rokfiguur, 1 duplicate mesh skipped (rokfiguur_kopie)",
        f"(f) melding na dichte_kopie noemt de kopie: {samen}")
    nog = gesloten.delen_tekst([ob, dub], [])
    eis("duplicate" not in nog, f"(f) tweede keer geen oude stand: {nog}")
    eis(dun.tekst(kopie).startswith("Skipped 1 duplicate mesh"), f"(f) melding Figure from rig: {dun.tekst(kopie)}")

    print(f"[toetsen_dun] KLAAR {len(FOUT)} FOUT")
    if FOUT:
        sys.exit(1)


main()
