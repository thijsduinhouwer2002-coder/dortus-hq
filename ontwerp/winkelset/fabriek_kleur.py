"""Kleuren voor de filmfabriek. Make watertight gooit textuur en materialen weg, en Figure from rig laat daarna lege materiaalvakken achter (GEZIEN 23 dec
bij de hond: grijze vlakken en een materiaal dat niet werd bewaard). Daarom: een klein palet effen kleuren per vlak, met een vaste kopie ORIGINEEL in het bestand
waar elke volgende stap de kleur van terughaalt. Alleen de weergave verandert, vorm en STL blijven zoals Pro ze maakte."""
import numpy as np

KERN = None


def lin(x): x = np.asarray(x, np.float64); return np.where(x > 0.04045, ((x + 0.055) / 1.055) ** 2.4, x / 12.92)
def srgb(x): x = np.clip(np.asarray(x, np.float64), 0, 1); return np.where(x > 0.0031308, 1.055 * x ** (1 / 2.4) - 0.055, x * 12.92)
def hexk(h): h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def botten():
    """De botnaamcode van Pro zelf, zonder Blender te gebruiken."""
    global KERN
    if KERN is None:
        import importlib.util
        import os
        pad = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "producten", "blender-gewrichten", "kern", "botten.py")
        spec = importlib.util.spec_from_file_location("fab_botten", pad); KERN = importlib.util.module_from_spec(spec); spec.loader.exec_module(KERN)
    return KERN


def herkend(rig):
    """{botnaam: (soort, Engelse naam)} voor de botten die Pro kent."""
    K = botten(); namen = [b.name for b in rig.data.bones]; knie = K.knie_kanten(namen)
    return {n: h for n in namen if (h := K.herken(n, knie))}


def punten(me, mw):
    c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", c); m = np.array(mw)
    return c.reshape(-1, 3).astype(np.float64) @ m[:3, :3].T + m[:3, 3]


def middens(me, mw):
    c, n = np.empty(len(me.polygons) * 3, np.float32), np.empty(len(me.polygons) * 3, np.float32)
    me.polygons.foreach_get("center", c); me.polygons.foreach_get("normal", n); m = np.array(mw)
    n = n.reshape(-1, 3).astype(np.float64) @ np.linalg.inv(m[:3, :3]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    return c.reshape(-1, 3).astype(np.float64) @ m[:3, :3].T + m[:3, 3], n


def boom(me, mw):
    """(zoekboom over driehoeken, driehoek naar vlak, hoekpunten, uv per hoek)."""
    from mathutils.bvhtree import BVHTree
    me.calc_loop_triangles(); n = len(me.loop_triangles); V = punten(me, mw)
    vi, li, pi = np.empty(n * 3, np.int32), np.empty(n * 3, np.int32), np.empty(n, np.int32)
    me.loop_triangles.foreach_get("vertices", vi); me.loop_triangles.foreach_get("loops", li); me.loop_triangles.foreach_get("polygon_index", pi)
    uv = None
    if me.uv_layers.active:
        u = np.empty(len(me.loops) * 2, np.float32); me.uv_layers.active.uv.foreach_get("vector", u); uv = u.reshape(-1, 2)[li].reshape(-1, 3, 2)
    return BVHTree.FromPolygons(V.tolist(), vi.reshape(-1, 3).tolist()), pi, V[vi].reshape(-1, 3, 3), uv


def dichtst(b, P):
    from mathutils import Vector
    k, q, d, nm = np.zeros(len(P), int), np.zeros((len(P), 3)), np.full(len(P), 1e9), np.zeros((len(P), 3))
    for i, p in enumerate(P.tolist()):
        r = b.find_nearest(Vector(p))
        if r[2] is not None: q[i], nm[i], k[i], d[i] = r[0], r[1], r[2], r[3]
    return k, q, d, nm


def _plaatje(im):
    if im is None or im.size[0] == 0: return None
    a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], 4)


def verf_van(m):
    """(plaatje of None, effen kleur in sRGB) van een materiaal: het plaatje dat echt aan Base Color hangt, anders het eerste dat geen normaalkaart is."""
    if m is None: return None, np.full(3, 0.7)
    vlak = srgb(m.diffuse_color[:3])
    if not m.node_tree: return None, vlak
    nt = m.node_tree; b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None); im = None
    if b:
        ink = b.inputs["Base Color"]; vlak = srgb(ink.default_value[:3]); rij, gezien = [l.from_node for l in ink.links], set()
        while rij and im is None:
            n = rij.pop(0)
            if n in gezien: continue
            gezien.add(n)
            if n.type == "TEX_IMAGE" and n.image: im = n.image
            rij += [l.from_node for s in n.inputs for l in s.links]
    if im is None:
        im = next((n.image for n in nt.nodes if n.type == "TEX_IMAGE" and n.image and not any(w in n.image.name.lower() for w in ("norm", "_n.", "spec", "_s.", "matcap", "shader_none", "rough", "metal", "occl", "emis", "height"))), None)
    return _plaatje(im), vlak


def groepen(C, k, zaad=22):
    """Kleine k-means in numpy, altijd dezelfde uitkomst."""
    r = np.random.default_rng(zaad); S = C[r.choice(len(C), min(20000, len(C)), replace=False)]; M = [S.mean(0)]
    for _ in range(k - 1):
        d = np.min([((S - m) ** 2).sum(1) for m in M], 0)
        if np.quantile(d, 0.995) < 0.0015: break                       # alle kleuren zijn al gedekt
        M.append(S[r.choice(len(S), p=d / d.sum())])
    M = np.array(M)
    for _ in range(12):
        w = ((S[:, None] - M[None]) ** 2).sum(2).argmin(1); M = np.array([S[w == i].mean(0) if (w == i).any() else M[i] for i in range(len(M))])
    return M, np.concatenate([((d[:, None] - M[None]) ** 2).sum(2).argmin(1) for d in np.array_split(C, max(1, len(C) // 50000))])


def gladstrijken(me, nr, k, keer=2):
    """Losse spikkels weg: elk vlak neemt de kleur die de meeste buren hebben."""
    if len(me.polygons) < 4: return nr
    le, vl = np.empty(len(me.loops), np.int32), np.empty(len(me.polygons), np.int32); me.loops.foreach_get("edge_index", le); me.polygons.foreach_get("loop_total", vl)
    vlak = np.repeat(np.arange(len(vl)), vl); o = np.argsort(le, kind="stable"); le, vlak = le[o], vlak[o]; i = np.where(le[1:] == le[:-1])[0]; a, b = vlak[i], vlak[i + 1]
    for _ in range(keer):
        st = np.zeros((len(nr), k), np.float32); np.add.at(st, (a, nr[b]), 1); np.add.at(st, (b, nr[a]), 1); st[np.arange(len(nr)), nr] += 1.5; nr = st.argmax(1)
    return nr


def materiaal(naam, kleur):
    import bpy
    m = bpy.data.materials.new(naam); m.use_nodes = True; c = (*[float(x) for x in lin(kleur)], 1.0); m.diffuse_color = c; m.roughness = 0.5
    p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = c; p.inputs["Roughness"].default_value = 0.5
    m.use_fake_user = True                               # anders is het na de knop weg uit het bestand (fout van de hond, 23 dec)
    return m


def zet(doel, kleuren, nr):
    me = doel.data; me.materials.clear()
    for i, k in enumerate(kleuren): me.materials.append(materiaal(f"fab_{i + 1:02d}", k))
    me.polygons.foreach_set("material_index", np.asarray(nr, np.int32)); me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool)); me.update()


def zones(doel, rig):
    """Per vlak: 0 kop, 1 romp, 2 bovenarm, 3 onderarm, 4 dij, 5 scheen; het dichtstbijzijnde bot beslist."""
    SOORT = {"NECK": 0, "SHOULDER": 2, "ELBOW": 3, "HIP": 4, "KNEE": 5, "ANKLE": 5}; H = herkend(rig); groep = {}
    def g(b):
        if b.name not in groep: groep[b.name] = SOORT[H[b.name][0]] if b.name in H else 0 if "head" in b.name.lower() else g(b.parent) if b.parent else 1
        return groep[b.name]
    C, _ = middens(doel.data, doel.matrix_world); best, nr = np.full(len(C), 1e9), np.ones(len(C), int); mw = np.array(rig.matrix_world)
    for b in rig.data.bones:
        if not b.use_deform and b.name not in H: continue
        a, e = (mw[:3, :3] @ np.array(p) + mw[:3, 3] for p in (b.head_local, b.tail_local)); r = e - a
        t = np.clip((C - a) @ r / max(1e-9, r @ r), 0, 1); d = np.linalg.norm(C - a - t[:, None] * r, axis=1); w = d < best; best[w] = d[w]; nr[w] = g(b)
    return nr


def verf(bron_me, bron_mw, mats, doel, rig, tinten=None, textuur=None, altijd=False, k=14, log=print):
    """Geeft het dichte figuur `doel` de kleuren van het model. Heeft het model geen leesbare kleur, dan zes tinten per lichaamsdeel. Geeft de lijst kleuren (hex)."""
    import bpy
    C, _ = middens(doel.data, doel.matrix_world); kleur = None
    if not altijd:
        b, pi, T, uv = boom(bron_me, bron_mw); tri, plek, _d, _n = dichtst(b, C)
        mi = np.empty(len(bron_me.polygons), np.int32); bron_me.polygons.foreach_get("material_index", mi); mi = mi[pi[tri]]
        vast = _plaatje(bpy.data.images.load(textuur, check_existing=True)) if textuur else None
        bronnen = [verf_van(m) for m in mats] or [(None, np.full(3, 0.7))]; kleur = np.zeros((len(C), 3))
        if uv is not None:                               # plek in het plaatje, met gewichten van de drie hoeken
            A = T[tri]; e1, e2, r = A[:, 1] - A[:, 0], A[:, 2] - A[:, 0], plek - A[:, 0]
            d11, d12, d22, r1, r2 = (e1 * e1).sum(1), (e1 * e2).sum(1), (e2 * e2).sum(1), (r * e1).sum(1), (r * e2).sum(1); no = np.maximum(d11 * d22 - d12 ** 2, 1e-12)
            v, w = (d22 * r1 - d12 * r2) / no, (d11 * r2 - d12 * r1) / no; W = np.clip(np.stack([1 - v - w, v, w], 1), 0, 1); W /= W.sum(1, keepdims=True); U = (uv[tri] * W[:, :, None]).sum(1)
        for q in np.unique(mi):
            i = mi == q; beeld, vlak = bronnen[min(q, len(bronnen) - 1)]; beeld = vast if vast is not None else beeld
            if beeld is None or uv is None: kleur[i] = vlak; continue
            h, br = beeld.shape[:2]; kleur[i] = beeld[(U[i, 1] % 1.0 * (h - 1)).astype(int), (U[i, 0] % 1.0 * (br - 1)).astype(int), :3]
        grijs = float(np.median(kleur.max(1) - kleur.min(1))); spreiding = float(kleur.std(0).max()); log(f"kleur uit het model: spreiding {spreiding:.3f}, verzadiging {grijs:.3f}")
        if spreiding < 0.03: kleur = None; log("LET OP: het model heeft geen leesbare kleur, ik kleur per lichaamsdeel")
    if kleur is None:
        P = np.array([hexk(h) for h in (tinten or ["F4E6D2", "E8506A", "F4E6D2", "3F7BFF", "F4E6D2", "3F7BFF"])]); nr = zones(doel, rig)
    else: P, nr = groepen(np.clip(kleur, 0, 1), k)
    nr = gladstrijken(doel.data, nr, len(P)); zet(doel, P, nr)
    return ["%02X%02X%02X" % tuple(int(round(float(x) * 255)) for x in p) for p in P], (np.bincount(nr, minlength=len(P)) / len(nr)).round(3).tolist()


def bewaar_origineel(fig):
    """Verborgen kopie zonder rig en zonder gegevens van Pro; atelier.py herkent de naam als kleurbron."""
    import bpy
    o = fig.copy(); o.data = fig.data.copy(); o.modifiers.clear(); mw = fig.matrix_world.copy(); o.parent = None; o.matrix_world = mw
    for k in [k for k in o.keys() if k.startswith("cj_")]: del o[k]
    o.name = o.data.name = "ORIGINEEL"; bpy.context.scene.collection.objects.link(o); o.hide_set(True); o.hide_render = True; return o


def huid_terug(delen, org, log=print):
    """Na Figure from rig: elk vlak zonder materiaal krijgt de kleur van het ongesneden figuur. De groene ringen van Pro blijven staan."""
    b, pi, _T, _u = boom(org.data, org.matrix_world); mi = np.empty(len(org.data.polygons), np.int32); org.data.polygons.foreach_get("material_index", mi); aantal = 0
    for o in delen:
        me = o.data; ms = list(me.materials); nr = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get("material_index", nr)
        leeg = np.ones(len(nr), bool) if not ms else np.isin(nr, [i for i, m in enumerate(ms) if m is None]) | (nr >= len(ms))
        if not leeg.any(): continue
        basis = len(ms)
        for m in org.data.materials: me.materials.append(m)
        C, _ = middens(me, o.matrix_world); nr[leeg] = basis + mi[pi[dichtst(b, C[leeg])[0]]]; me.polygons.foreach_set("material_index", nr); me.update(); aantal += int(leeg.sum())
    log(f"kleur terug op {aantal} vlakken")
