"""M39 dagproef volumesnede. Alleen eigen vormen, geen productcode. NOG NIET GEDRAAID (alleen op schrijffouten nagekeken).
  blender -b --factory-startup --python m39-volumesnede-2312.py -- maak  <map>            modellen als STL, voor EasySlice
  blender -b --factory-startup --python m39-volumesnede-2312.py -- eigen <map>            ruwe eigen snede, meten, STL's
  blender -b --factory-startup --python m39-volumesnede-2312.py -- meet  <map> <1-5> <pennen per naad>
"meet" leest alle STL's in <map> (de delen van EasySlice, niet verplaatst) en legt ze langs dezelfde lat."""
import math
import sys
import time
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

GAP, SPELING, WAND = 0.2, 0.2, 1.2  # mm: naad rondom het stuk, speling per kant van de pen, kleinste wand
MAX_S, MAX_RAAK = 60.0, 0.5         # seconden per geval, mm3 die delen elkaar mogen raken
V = Vector


# ---------- vormen ----------
def obj(naam, bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def doos(lo, hi, m=None):
    lo, hi = V(lo), V(hi)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.transform((m or Matrix()) @ Matrix.Translation((lo + hi) / 2) @ Matrix.Diagonal((*(hi - lo), 1.0)))
    return obj("doos", bm)


def kader(p, n):
    return Matrix.Translation(V(p)) @ V(n).normalized().to_track_quat("Z", "Y").to_matrix().to_4x4()


def staaf(p, n, r, voor, achter=0.0):
    """Cilinder langs n, van p - achter tot p + voor."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r, depth=voor + achter)
    bm.transform(kader(p, n) @ Matrix.Translation((0, 0, (voor - achter) / 2)))
    return obj("staaf", bm)


def bol(r, midden=(0, 0, 0), schaal=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=48, radius=r)
    bm.transform(Matrix.Translation(V(midden)) @ Matrix.Diagonal((*schaal, 1.0)))
    return obj("bol", bm)


def kraag(gap, n=32, half=30.0, boven=130.0):
    """Eigen snijmesh: zadelvormige onderkant om de hals, plat van boven."""
    bm = bmesh.new()

    def z(x, y):
        f = min(1.0, 16.0 / max(1e-6, math.hypot(x, y)))
        return 66.0 + gap + 0.02 * ((x * f) ** 2 - (y * f) ** 2)

    c = [half * (2 * i / n - 1) for i in range(n + 1)]
    onder = [[bm.verts.new((x, y, z(x, y))) for y in c] for x in c]
    top = [[bm.verts.new((x, y, boven)) for y in c] for x in c]
    for i in range(n):
        for j in range(n):
            for g in (onder, top):
                bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
    rand = [(i, 0) for i in range(n)] + [(n, j) for j in range(n)] + [(i, n) for i in range(n, 0, -1)] + \
           [(0, j) for j in range(n, 0, -1)]
    for (a, b), (d, e) in zip(rand, rand[1:] + rand[:1]):
        bm.faces.new((onder[a][b], onder[d][e], top[d][e], top[a][b]))
    return obj("kraag", bm)


# ---------- rekenen en meten ----------
def boolean(a, b, actie):
    """Nieuw object a <actie> b; a en b blijven staan."""
    namen = {e.identifier for e in bpy.types.BooleanModifier.bl_rna.properties["solver"].enum_items}
    m = a.modifiers.new("b", "BOOLEAN")
    m.operation, m.object, m.solver = actie, b, "MANIFOLD" if "MANIFOLD" in namen else "EXACT"
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(a.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    a.modifiers.remove(m)
    uit = bpy.data.objects.new(f"{a.name}_{actie[:3]}", me)
    bpy.context.scene.collection.objects.link(uit)
    return uit


def keten(a, delen, actie):
    for d in delen:
        a = boolean(a, d, actie)
    return a


def meet_mesh(ob):
    """(slechte randen, volume mm3, losse schillen, zwaartepunt van de punten)"""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    slecht = sum(1 for e in bm.edges if not e.is_manifold)
    vol = abs(bm.calc_volume(signed=True)) if bm.faces else 0.0
    gezien, schillen = set(), 0
    for v in bm.verts:
        if v in gezien:
            continue
        schillen += 1
        rij = [v]
        gezien.add(v)
        while rij:
            for e in rij.pop().link_edges:
                for w in e.verts:
                    if w not in gezien:
                        gezien.add(w)
                        rij.append(w)
    mid = sum((v.co for v in bm.verts), V()) / max(1, len(bm.verts))
    bm.free()
    return slecht, vol, schillen, mid


def raakt(a, b):
    return meet_mesh(boolean(a, b, "INTERSECT"))[1]


def schuift_eruit(los, vast, richting):
    """Grootste overlap terwijl het losse deel eruit schuift (0 tot 20 mm)."""
    ergst = 0.0
    for s in (0.0, 0.5, 2.0, 6.0, 12.0, 20.0):
        k = bpy.data.objects.new("schuif", los.data.copy())
        bpy.context.scene.collection.objects.link(k)
        k.data.transform(Matrix.Translation(V(richting).normalized() * s))
        ergst = max(ergst, *(raakt(k, v) for v in vast))
    return ergst


def wand_om_gat(model, p, n, r, diepte):
    """Kleinste afstand van de gatwand tot de huid van het model; negatief is buiten het model."""
    bm = bmesh.new()
    bm.from_mesh(model.data)
    boom = BVHTree.FromBMesh(bm)
    m, kleinst = kader(p, n), 1e9
    for z in (-diepte, -diepte / 2, 0.0, diepte / 2, diepte):
        for k in range(16):
            h = 2 * math.pi * k / 16
            q = m @ V((r * math.cos(h), r * math.sin(h), z))
            co, no, _i, d = boom.find_nearest(q)
            kleinst = min(kleinst, d if (q - co).dot(no) < 0 else -d)
    bm.free()
    return kleinst


# ---------- de vijf gevallen ----------
ARM_R = V((math.cos(math.radians(35)), 0, -math.sin(math.radians(35))))
ARM_N = V((math.cos(math.radians(20)), 0, -math.sin(math.radians(20))))  # snede 15 graden schuin op de arm
ARM_P = V((15, 0, 70)) + ARM_R * 30


def model(nr):
    if nr == 1:
        return boolean(staaf((0, 0, 0), (0, 0, 1), 25, 90), staaf((15, 0, 70), ARM_R, 12, 70), "UNION")
    if nr == 2:
        romp = boolean(staaf((0, 0, 0), (0, 0, 1), 30, 60), staaf((0, 0, 50), (0, 0, 1), 14, 35), "UNION")
        return boolean(romp, bol(24, (0, 0, 98)), "UNION")
    if nr == 3:
        return bol(1, (0, 0, 60), (45, 30, 60))
    if nr == 4:
        schil = boolean(bol(110), bol(107), "DIFFERENCE")
        return boolean(schil, doos((-130, -130, -130), (130, 130, 0)), "DIFFERENCE")
    bm = bmesh.new()  # 5: bovenkant open, en een losse staaf die er dwars doorheen steekt
    bmesh.ops.create_cube(bm, size=1.0)
    bm.transform(Matrix.Translation((0, 0, 40)) @ Matrix.Diagonal((60, 40, 80, 1)))
    bmesh.ops.delete(bm, geom=[max(bm.faces, key=lambda f: f.calc_center_median().z)], context="FACES_ONLY")
    bm.from_mesh(staaf((-45, 0, 25), (1, 0, 0), 8, 90).data)
    me = bpy.data.meshes.new("kapot")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("kapot", me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


# per geval: aantal delen, pennen per naad, en welke delen (op hun midden) in welke richting los moeten
LAT = {
    1: (2, 2, [(lambda c: c.x > 28, lambda c: c.x <= 28, ARM_N)]),
    2: (2, 1, [(lambda c: c.z > 75, lambda c: c.z <= 75, (0, 0, 1))]),
    3: (2, 2, [(lambda c: c.y < -15, lambda c: c.y >= -15, (0, -1, 0))]),
    4: (4, 2, [(lambda c: c.x > 0 and c.y > 0, lambda c: c.x > 0 and c.y < 0, (0, 1, 0)),
               (lambda c: c.x < 0 and c.y > 0, lambda c: c.x < 0 and c.y < 0, (0, 1, 0)),
               (lambda c: c.x > 0, lambda c: c.x < 0, (1, 0, 0))]),
    5: (2, 1, [(lambda c: c.z > 50 and c.x > 5, lambda c: not (c.z > 50 and c.x > 5), (0, 0, 1))]),
}

# het losse stuk moet minstens zo groot zijn (x, y, z in mm): een ondiep schijfje is geen luik
MAAT = {3: (38, 12, 34), 5: (23, 18, 28)}


def maak_dicht(ob, voxel=0.5):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    dicht = obj("dicht", bm)
    m = dicht.modifiers.new("v", "REMESH")
    m.mode, m.voxel_size = "VOXEL", voxel
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(dicht.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    uit = bpy.data.objects.new("dicht_voxel", me)
    bpy.context.scene.collection.objects.link(uit)
    return uit


def eigen(nr):
    """-> (model waarin gemeten wordt, delen, pennen [(punt, richting, d, diepte)])"""
    m = model(nr)
    if nr == 4:  # dunne wand: blokjes aan de binnenkant, daarna vier kwarten
        pennen = []
        for as_, dwars in (((1, 0, 0), (0, 1, 0)), ((-1, 0, 0), (0, 1, 0)), ((0, 1, 0), (1, 0, 0)), ((0, -1, 0), (1, 0, 0))):
            for h in (25, 60):
                p = 106.1 * (V(as_) * math.cos(math.radians(h)) + V((0, 0, math.sin(math.radians(h)))))
                pennen.append((p, V(dwars), 3.0, 6.0))
        m = keten(m, [staaf(p, n, 3.3, 8, 8) for p, n, _d, _l in pennen], "UNION")
        g = GAP / 2
        kwart = [((g if sx > 0 else -130, g if sy > 0 else -130, -1), (130 if sx > 0 else -g, 130 if sy > 0 else -g, 130))
                 for sx in (1, -1) for sy in (1, -1)]
        delen = [boolean(m, doos(lo, hi), "INTERSECT") for lo, hi in kwart]
    else:
        if nr == 5:
            m = maak_dicht(m)
        snij = {1: lambda g: doos((-14, -14, g), (14, 14, 80), kader(ARM_P, ARM_N)),
                2: kraag,
                3: lambda g: doos((-20 + g, -40, 42 + g), (20 - g, -14 - g, 78 - g)),
                5: lambda g: doos((5 + g, -40, 50 + g), (60, -g, 120))}[nr]
        pennen = {1: [(ARM_P + V((0, y, 0)), ARM_N, 4.0, 6.0) for y in (-5.5, 5.5)],
                  2: [(V((0, 0, 66)), V((0, 0, 1)), 6.0, 8.0)],
                  3: [(V((x, -14, 60)), V((0, -1, 0)), 5.0, 6.0) for x in (-10, 10)],
                  5: [(V((17.5, -10, 50)), V((0, 0, 1)), 5.0, 6.0)]}[nr]
        delen = [boolean(m, snij(GAP), "INTERSECT"), boolean(m, snij(0.0), "DIFFERENCE")]
    gaten = [staaf(p, n, d / 2 + SPELING, l + 0.3, l + 0.3) for p, n, d, l in pennen]
    return m, [keten(d, gaten, "DIFFERENCE") for d in delen], pennen


def keur(nr, delen, pennen_per_naad, seconden=None):
    n_delen, n_pen, stappen = LAT[nr]
    fout, info = [], [(d, *meet_mesh(d)) for d in delen]
    if len(delen) != n_delen:
        fout.append(f"{len(delen)} delen, nodig {n_delen}")
    for d, slecht, vol, schil, _mid in info:
        if slecht or vol < 1 or schil != 1:
            fout.append(f"{d.name}: {slecht} slechte randen, {vol:.0f} mm3, {schil} schillen")
    if pennen_per_naad < n_pen:
        fout.append(f"{pennen_per_naad} pennen per naad, nodig {n_pen}")
    for los, vast, richting in stappen:
        a, b = [i[0] for i in info if los(i[4])], [i[0] for i in info if vast(i[4])]
        if not a or not b:
            fout.append("het gevraagde stuk zit niet los")
            continue
        if nr in MAAT and any(x < y for x, y in zip(a[0].dimensions, MAAT[nr])):
            fout.append("stuk te klein: " + " x ".join(f"{x:.0f}" for x in a[0].dimensions) + " mm")
        r = max(schuift_eruit(x, b, richting) for x in a)
        if r > MAX_RAAK:
            fout.append(f"schuift niet vrij: {r:.1f} mm3 overlap")
    if seconden is not None and seconden > MAX_S:
        fout.append(f"{seconden:.0f} s")
    print(f"GEVAL {nr}: {'JA' if not fout else 'NEE'} {'; '.join(fout)}")
    return not fout


def schrijf(ob, pad):
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.wm.stl_export(filepath=str(pad), export_selected_objects=True)


def schoon():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    s = bpy.context.scene
    s.unit_settings.system, s.unit_settings.scale_length = "METRIC", 0.001


def main():
    wat, map_, *rest = sys.argv[sys.argv.index("--") + 1:]
    map_ = Path(map_)
    map_.mkdir(parents=True, exist_ok=True)
    schoon()
    if wat == "maak":
        for nr in LAT:
            schrijf(model(nr), map_ / f"model-{nr}.stl")
    elif wat == "meet":
        delen = []
        for f in sorted(map_.glob("*.stl")):
            bpy.ops.wm.stl_import(filepath=str(f))
            delen.append(bpy.context.object)
        keur(int(rest[0]), delen, int(rest[1]))
    elif wat == "eigen":
        goed = 0
        for nr in LAT:
            schoon()
            t = time.time()
            m, delen, pennen = eigen(nr)
            sec = time.time() - t
            wand = min(wand_om_gat(m, p, n, d / 2 + SPELING, l + 0.3) for p, n, d, l in pennen)
            print(f"geval {nr}: {sec:.1f} s, kleinste wand om een gat {wand:.2f} mm")
            goed += keur(nr, delen, LAT[nr][1], sec) and wand >= WAND
            for i, d in enumerate(delen):
                schrijf(d, map_ / f"eigen-{nr}-{i}.stl")
        print(f"EIGEN: {goed} van 5")


main()
