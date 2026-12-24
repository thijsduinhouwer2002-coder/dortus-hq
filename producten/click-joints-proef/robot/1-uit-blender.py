"""Haalt de robot uit het Blender-bestand dat Click Joints Pro heeft gemaakt.

Draaien: python 1-uit-blender.py <robot-na-de-klik-9-gewrichten.blend> <werkmap>   (met `pip install bpy scipy`)
Leest alleen vormen en maten. Er komt niets van de code van Pro mee.
"""
import json, os, sys
import bpy
import numpy as np
from scipy.spatial import cKDTree

blend, werk = sys.argv[1:3]
os.makedirs(werk, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)

NAMEN = ["body", "head", "left upper arm", "left forearm", "right upper arm", "right forearm",
         "left thigh", "left shin", "right thigh", "right shin"]
OUDER = {"head": "body", "left upper arm": "body", "right upper arm": "body", "left thigh": "body", "right thigh": "body",
         "left forearm": "left upper arm", "right forearm": "right upper arm", "left shin": "left thigh", "right shin": "right thigh"}
KREUK = np.cos(np.radians(38))


def lees(ob):
    m = ob.data
    m.calc_loop_triangles()
    v = np.empty(len(m.vertices) * 3, "f4"); m.vertices.foreach_get("co", v)
    t = np.empty(len(m.loop_triangles) * 3, "i4"); m.loop_triangles.foreach_get("vertices", t)
    k = np.empty(len(m.loop_triangles), "i4"); m.loop_triangles.foreach_get("material_index", k)
    return v.reshape(-1, 3), t.reshape(-1, 3), k


def hoeken(v, t, k):
    """Gladde richtingen, met een scherpe rand waar twee vlakken meer dan de kreukhoek schelen."""
    n = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])
    lengte = np.linalg.norm(n, axis=1, keepdims=True)
    een = n / np.maximum(lengte, 1e-12)
    hoek_v = t.ravel(); vlak = np.repeat(np.arange(len(t)), 3)
    volg = np.argsort(hoek_v, kind="stable"); begin = np.searchsorted(hoek_v[volg], np.arange(len(v) + 1))
    aantal = (begin[1:] - begin[:-1])[hoek_v]
    a = np.repeat(np.arange(len(hoek_v)), aantal)
    stap = np.arange(len(a)) - np.repeat(np.cumsum(aantal) - aantal, aantal)
    b = vlak[volg[begin[hoek_v[a]] + stap]]
    mee = (een[vlak[a]] * een[b]).sum(1) > KREUK
    som = np.stack([np.bincount(a[mee], n[b[mee], i], len(hoek_v)) for i in range(3)], 1)
    som /= np.maximum(np.linalg.norm(som, axis=1, keepdims=True), 1e-12)
    rij = np.concatenate([hoek_v[:, None], np.round(som * 60).astype("i4"), k[vlak][:, None]], 1)
    _, eerst, terug = np.unique(rij, axis=0, return_index=True, return_inverse=True)
    return v[hoek_v[eerst]], som[eerst], k[vlak[eerst]], terug.reshape(-1, 3)


def schrijf(naam, v, t, k):
    p, n, m, i = hoeken(v, t, k)
    np.concatenate([p, n, m[:, None]], 1).astype("<f4").tofile(f"{werk}/{naam}.punten")
    i.astype("<u4").tofile(f"{werk}/{naam}.vlakken")


heel = lees(bpy.data.objects["Figuur"])
delen = {n: lees(bpy.data.objects["Figuur " + n]) for n in NAMEN}
boom = cKDTree(heel[0])
# Pro kleurt een pasring op het model. Hier krijgt de oude huid zijn eigen kleur terug en wordt alleen goud (7) wat Pro heeft gemaakt.
hv, ht, hk = heel
hoek = hv[ht]
kleur = cKDTree(hoek.mean(1))
haaks = np.cross(hoek[:, 1] - hoek[:, 0], hoek[:, 2] - hoek[:, 0])
haaks /= np.maximum(np.linalg.norm(haaks, axis=1, keepdims=True), 1e-12)


def van_huid(p):
    """Afstand tot het oppervlak van de dichte robot (tot de vlakken, niet tot de punten)."""
    ver, bij = kleur.query(p, k=10)
    plat = np.abs(((p[:, None] - hoek[bij, 0]) * haaks[bij]).sum(2))
    plat[ver > 0.75] = 9
    return np.minimum(plat.min(1), boom.query(p)[0])


for naam, (dv, dt, dk) in delen.items():
    nieuw = (van_huid(dv) > 0.06)[dt].any(1) | (van_huid(dv[dt].mean(1)) > 0.06)
    delen[naam] = (dv, dt, np.where(nieuw, 7, hk[kleur.query(dv[dt].mean(1))[1]]))
gewrichten = []
for naam in NAMEN[1:]:
    ob = bpy.data.objects["Figuur " + naam]
    kogel = ob["cj_soort"] == "KOGEL"
    gewrichten.append({
        "deel": naam, "ouder": OUDER[naam], "kogel": kogel,
        "midden": list(ob["cj_centrum" if kogel else "cj_scharnier_punt"]),
        "as": list(ob["cj_as"]),
        "scharnier": None if kogel else list(ob["cj_scharnier_as"]),
        "buigkant": None if kogel else list(ob["cj_buigkant"]),
        "graden": ob["cj_hoek"] if kogel else ob["cj_stand"],
        "uit": list(ob.matrix_world.translation),
    })

# Hoe ver rond elk gewricht heeft Pro de vorm veranderd? Per kant, want de onderarm verandert verder dan de bovenarm.
for g in gewrichten:
    for kant, deel in (("straal_ouder", g["ouder"]), ("straal_deel", g["deel"])):
        v, t, k = delen[deel]
        anders = v[np.unique(t[k == 7])]
        eigen = [h for h in gewrichten if deel in (h["ouder"], h["deel"])]
        r = np.stack([np.linalg.norm(anders - np.array(h["midden"]), axis=1) for h in eigen], 1)
        van_mij = r.argmin(1) == eigen.index(g)
        g[kant] = float(r[van_mij, eigen.index(g)].max()) + 0.8

# De dichte robot, verdeeld over de delen: het stukje huid dat je ziet zolang een gewricht er nog niet is.
v, t, k = heel
midden = v[t].mean(1)
afstand = np.stack([cKDTree(delen[n][0]).query(midden)[0] for n in NAMEN], 1)
van = afstand.argmin(1)
for naam, (dv, dt, dk) in delen.items():
    schrijf(naam.replace(" ", "_"), dv, dt, dk)
for i, g in enumerate(gewrichten):
    bij = np.linalg.norm(midden - np.array(g["midden"]), axis=1)
    mee = ((van == NAMEN.index(g["ouder"])) & (bij < g["straal_ouder"] + 1.5)) | ((van == NAMEN.index(g["deel"])) & (bij < g["straal_deel"] + 1.5))
    schrijf(f"huid_{i}", v, t[mee], k[mee])
json.dump({"delen": NAMEN, "gewrichten": gewrichten}, open(f"{werk}/robot.json", "w"), indent=1)
print(json.dumps(gewrichten, indent=1))
