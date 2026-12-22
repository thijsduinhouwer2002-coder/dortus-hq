"""Bouwt het gratis figuur D uit de echte STL-delen die kopers downloaden (AvatarSample_D, 10 delen, 9 gewrichten). De kit is de waarheid.
blender -b <vroid-d.blend> --factory-startup --python-exit-code 1 --python bouw_kit_d.py -- <map met AvatarSample_D_Body_*.stl> <uit.blend>
Uit de blend komt ALLEEN de avatar zelf (ORIG_), voor de kleur. De gesneden delen daarin zijn van een andere snede (schouder 25 in plaats van 20 graden)
en gaan weg. De STL's staan al op hun plek in het figuur. De draaipunten zijn op 22 dec uit de STL's gemeten (bol of cilinder gepast op beide delen).
Stopt als: een bestand niet precies uit de koperskit komt, kogel en kom (of tong en gleuf) niet om hetzelfde punt passen met 0,20 mm speling,
het figuur niet op de grond staat of geen 30 cm is, of de avatar niet op de delen ligt. Het deel boven "Blender" draait ook zonder Blender."""
import sys, os, glob, hashlib
import numpy as np
# sha256 (eerste 16) van de delen in AvatarSample_D_free_poseable_figure_30cm.zip, release printkit-d-30cm, opgehaald 22 dec 2026
KIT = {
    'head': '9e968ad08863f04d',
    'left_forearm': 'e71d4e56606c6633',
    'left_shin': '887baae31ccc1cd9',
    'left_thigh': '883a54fa32505a75',
    'left_upper_arm': 'e02ef8d94716b5d9',
    'right_forearm': 'df9cc543509b657f',
    'right_shin': '3d283f665ea29b73',
    'right_thigh': 'cb3766dac9463cc3',
    'right_upper_arm': 'd6a38a8b09a3ee4f',
    'torso': '08ce6ce2d4264c66',
}
X, Z = (1, 0, 0), (0, 0, 1)
# kind: (ouder, soort, midden, straal ouder, straal kind, as naar het kind, buigkant of None, scharnieras, graden volgens de README van de kit)
GEWRICHT = {
    'head': ('torso', 'KOGEL', (0.05, -2.55, 253.27), 4.49, 4.69, (-0.0, 0.0, 1.0), None, None, 15),
    'left_upper_arm': ('torso', 'KOGEL', (-31.74, 0.65, 233.48), 5.24, 5.44, (-0.999, 0.008, -0.047), None, None, 20),
    'right_upper_arm': ('torso', 'KOGEL', (31.15, 0.58, 233.66), 5.49, 5.69, (1.0, 0.0, -0.0), None, None, 20),
    'left_forearm': ('left_upper_arm', 'SCHARNIER', (-61.48, -2.33, 236.92), 2.95, 3.15, (-1, 0, 0), (0, 1, 0), Z, 130),
    'left_shin': ('left_thigh', 'SCHARNIER', (-10.81, -0.76, 97.18), 4.37, 4.57, (0, 0, -1), (0, -1, 0), X, 135),
    'right_forearm': ('right_upper_arm', 'SCHARNIER', (61.58, -2.33, 236.94), 2.95, 3.15, (1, 0, 0), (0, 1, 0), Z, 130),
    'right_shin': ('right_thigh', 'SCHARNIER', (10.86, -0.76, 97.18), 4.36, 4.56, (0, 0, -1), (0, -1, 0), X, 135),
    'left_thigh': ('torso', 'SCHARNIER', (-14.6, -3.35, 143.43), 5.03, 4.83, (0, 0, -1), (0, 1, 0), X, 60),
    'right_thigh': ('torso', 'SCHARNIER', (14.52, -3.39, 140.12), 4.93, 4.73, (0, 0, -1), (0, 1, 0), X, 60),
}
SPELING = 0.20

def lees_stl(p):
    with open(p, "rb") as f: b = f.read()
    n = int.from_bytes(b[80:84], "little"); t = np.frombuffer(b, np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), n, 84)["v"].astype(np.float64)
    k = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); a = np.linalg.norm(k, axis=1); g = a > 1e-9; return t, t[g].mean(1), k[g] / a[g][:, None], a[g] / 2
def op_vlak(C, N, g, r, teken, marge=0.12):
    """Vlakken die op de bol of cilinder met straal r om het gewricht liggen; teken +1 = bol, -1 = hol. Geeft (welke, afstand tot midden of as)."""
    _o, soort, m, _ro, _rk, _as, _b, ax, _g = g; q = C - np.array(m, float)
    if soort == "SCHARNIER": ax = np.array(ax, float); l = q @ ax; q = q - np.outer(l, ax); kan = (np.abs(N @ ax) < .05) & (np.abs(l) < 2.6 * r)
    else: kan = np.ones(len(C), bool)
    d = np.linalg.norm(q, axis=1); return kan & (np.abs(d - r) < marge) & ((q * N).sum(1) * teken > .97 * d), d
def keur(delen):
    """delen: naam -> (driehoeken, C, N, oppervlak). Geeft de lijst met fouten; leeg = de tien delen vormen samen het figuur."""
    fout, alle = [], np.concatenate([d[0].reshape(-1, 3) for d in delen.values()]); laag, hoog = alle[:, 2].min(), alle[:, 2].max()
    print(f"[kit-d] onderkant {laag:.2f} mm, hoogte {hoog - laag:.1f} mm (30 cm op het lichaam, haar iets erboven)")
    if abs(laag) > .5: fout.append(f"figuur staat niet op de grond: {laag:.2f} mm")
    if not 299 < hoog - laag < 306: fout.append(f"hoogte {hoog - laag:.1f} mm")
    for kind, g in GEWRICHT.items():
        uit = []
        for deel, r, teken in sorted(((g[0], g[3], 0), (kind, g[4], 0)), key=lambda x: x[1]):   # kleinste straal = bol of tong, de andere = kom of gleuf
            teken = 1 if r == min(g[3], g[4]) else -1
            _t, C, N, A = delen[deel]; op, d = op_vlak(C, N, g, r, teken); opp = A[op].sum(); vol = 4 * np.pi * r * r if g[1] == "KOGEL" else 2 * np.pi * r * r
            uit.append((float((d[op] * A[op]).sum() / opp) if opp else 0., opp / vol))
        sp = uit[1][0] - uit[0][0]; print(f"[kit-d] {kind} in {g[0]}: straal {uit[0][0]:.2f} en {uit[1][0]:.2f}, speling {sp:.2f} mm, bedekt {uit[0][1]:.2f} en {uit[1][1]:.2f}")
        if abs(sp - SPELING) > .03 or min(uit[0][1], uit[1][1]) < .33: fout.append(f"{kind} sluit niet aan op {g[0]}")
    return fout
def bij_gewricht(deel, C, N):
    """(vlakken binnen 20 mm van een gewricht van dit deel, vlakken die zeker op het gewricht zelf liggen)"""
    zone, zeker = np.zeros(len(C), bool), np.zeros(len(C), bool)
    for kind, g in GEWRICHT.items():
        if deel not in (kind, g[0]): continue
        zone |= np.linalg.norm(C - np.array(g[2], float), axis=1) < 20
        for r in (g[3], g[4]):
            for t in (1, -1): zeker |= op_vlak(C, N, g, r, t)[0]
    return zone | zeker, zeker
def laad(map_):
    pad = {os.path.basename(p).split("_Body_")[1][:-4]: p for p in glob.glob(os.path.join(map_, "AvatarSample_D_Body_*.stl"))}; fout = []
    if set(pad) != set(KIT): return pad, {}, [f"tien delen verwacht, gevonden {sorted(pad)}"]
    for n, p in pad.items():
        with open(p, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest()[:16] != KIT[n]: fout.append(f"{n} is niet het bestand uit de koperskit")
    d = {n: lees_stl(p) for n, p in pad.items()}; return pad, d, fout + keur(d)

# ---------- Blender ----------
def bouw(map_, uit):
    import bpy
    from mathutils import Matrix
    sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kleur_vroid as KV
    sc = bpy.context.scene
    def log(t): print(f"[kit-d] {t}", flush=True)
    def stop(t): log("FOUT " + t); sys.stdout.flush(); os._exit(1)
    pad, delen, fout = laad(map_)
    if fout: stop("; ".join(fout))
    orig = [o for o in sc.objects if o.type == "MESH" and o.name.startswith("ORIG_")]
    if not orig: stop("geen avatar (ORIG_) in de blend voor de kleur")
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o.get("cj_figuur")]: bpy.data.objects.remove(o, do_unlink=True)   # de andere snede
    for o in orig: o.hide_viewport = False; o.hide_set(False)
    bpy.context.view_layer.update(); bron, _ims = KV._lees(bpy, orig); ZOEK = KV.zoek_per_deel(bron, KV._zoekers)
    huid = bpy.data.materials.new("kit_buitenkant"); snij = bpy.data.materials.new("cj_snijvlak")
    for n, p in pad.items():
        voor = set(bpy.data.objects); bpy.ops.wm.stl_import(filepath=p, global_scale=1.0, use_scene_unit=False); o = next(iter(set(bpy.data.objects) - voor)); me = o.data
        bpy.context.view_layer.update(); me.transform(o.matrix_world); o.matrix_world = Matrix(); naam = "Body " + n.replace("_", " "); o.name = naam; bpy.context.view_layer.update()
        if o.name != naam: stop(f"naam {naam} is bezet")
        me.materials.clear(); me.materials.append(huid); me.materials.append(snij); _P, _v, C, N, _m = KV._lees_deel(o); t = delen[n][0].reshape(-1, 3)
        if np.abs(np.r_[C.min(0) - delen[n][1].min(0), C.max(0) - delen[n][1].max(0)]).max() > .5: stop(f"{n} staat na het inlezen op een andere plek of schaal dan in de STL")
        zone, zeker = bij_gewricht(n, C, N); z = np.where(zone & ~zeker)[0]; tri = KV.buitenlaag(bron, *ZOEK[KV.soort(naam)], C[z], N[z], np.ones(len(z), bool)); mi = zeker.astype(np.int32); mi[z] = tri < 0
        if n == "head": mi[~zeker & (np.linalg.norm(C - np.array(GEWRICHT[n][2]), axis=1) > 9)] = 0   # vliezen tussen haar en kraag: kleur van de dichtstbijzijnde laag, geen huidvlek
        ver = np.random.default_rng(1).permutation(np.where(mi == 0)[0])[:1500]; af = float(np.median(ZOEK["romp"][1](C[ver])[2])) if len(ver) >= 200 else 99.; log(f"{naam}: {len(C)} vlakken, snijvlak {int(mi.sum())}, midden van de afstand tot de avatar {af:.2f} mm")
        if not af <= .6: stop(f"de avatar ligt niet op {n} ({af:.2f} mm): de kleur zou verschuiven")
        me.polygons.foreach_set("material_index", mi); me.update(); o["cj_figuur"] = "Body"
        if n in GEWRICHT:
            ou, s, m, ro, rk, a, b, _ax, gr = GEWRICHT[n]; o["cj_soort"] = s; o["cj_as"] = [float(x) for x in a]
            if s == "KOGEL": o["cj_centrum"] = [float(x) for x in m]; o["cj_kogel_r"] = float(min(ro, rk)); o["cj_hoek"] = float(gr)
            else: o["cj_scharnier_punt"] = [float(x) for x in m]; o["cj_buigkant"] = [float(x) for x in b]; o["cj_knokkel_r"] = float(min(ro, rk)); o["cj_bereik_graden"] = float(gr)
    sc["vroid_kleur"] = "textuur"; os.makedirs(os.path.dirname(os.path.abspath(uit)), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=uit, compress=True); log("KLAAR 10 delen uit de koperskit, 9 gewrichten")
if __name__ == "__main__":
    A = sys.argv[sys.argv.index("--") + 1:]
    if len(A) == 1: f = laad(A[0])[2]; print("[kit-d] " + ("; ".join(f) or "GOED")); sys.exit(bool(f))   # python3 bouw_kit_d.py -- <map>: alleen keuren
    bouw(*A[:2])
