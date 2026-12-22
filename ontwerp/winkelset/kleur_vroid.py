"""Kleurroute voor VRoid-figuren van bouw_vroid.py: de echte textuur van de avatar op de Pro-delen. Atelier.py roept kleur() aan als de blend
het merk vroid_kleur draagt; alle andere figuren gaan hier langs. Alleen de render verandert: vorm en STL blijven zoals Pro ze maakte.
Per vlak zoeken we de buitenste laag van de avatar (stof boven huid) en geven elke vlakhoek de textuurplek van dat driehoekje. De print is
dus zo scherp als de textuur zelf, geen tinten per vlak en geen k-means. Ogen, wimpers en wenkbrauwen zijn losse doorzichtige lagen: daar
worden de vlakken fijner verdeeld en de lagen op elkaar gelegd, in dezelfde volgorde en met dezelfde afstanden als op het oude beeld van G
(pro-avatar-geposeerd/bron/geposeerd_render.py). Snijvlakken krijgen de kleur van het deel bij die snede; goud blijft het werk van atelier.py."""
import os, math
import numpy as np

OOG = (("EyeWhite", 0.8), ("EyeIris", 0.8), ("EyeHighlight", 0.8), ("Face_00_SKIN", 0.35), ("FaceEyeline", 0.8), ("FaceEyelash", 0.8), ("FaceBrow", 0.8))
LAAG = ("EyeWhite", "EyeIris", "EyeHighlight", "FaceEyeline", "FaceEyelash", "FaceBrow", "FaceMouth", "EyeExtra")   # nooit als gewone buitenkant
STOF = (0.955, 0.925, 0.945)   # sRGB: waar de stof van de avatar doorzichtig is (kanten zoom) heeft het figuur wel vorm; daar lichte stof, geen zwart
VER, VIJL = 0.9, 0.35          # mm: zo ver van het vlak mag de laag liggen; en zo gelijk moet zijn richting zijn op een gesneden stuk
def lin(x): x = np.asarray(x, dtype=np.float64); return np.where(x > 0.04045, ((x + 0.055) / 1.055) ** 2.4, x / 12.92)

class Bron:
    """Driehoeken van de avatar: V (n,3,3) in mm, UV (n,3,2), M (n) materiaalnummer; namen, beelden (H,W,4 sRGB of None) en tint per materiaal."""
    def __init__(s, V, UV, M, namen, beelden, tint):
        s.V, s.UV, s.M, s.namen, s.beelden, s.tint = V, UV, M, namen, beelden, tint
        e1, e2 = V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]; N = np.cross(e1, e2); q = (N * N).sum(1); goed = q > 1e-9
        q = np.where(goed, q, 1); s.N = N / np.sqrt(q)[:, None]
        b1, b2 = np.cross(e2, N) / q[:, None], np.cross(N, e1) / q[:, None]   # barycentrisch als vlakke afbeelding, ook net buiten het driehoekje
        s.b1, s.b2 = b1 * goed[:, None], b2 * goed[:, None]
        s.laag = np.array([any(w in n for w in LAAG) for n in namen])[M]
    def uv(s, tri, P, ruim=0.6):
        """Textuurplek van punten P op het vlak van driehoek tri. Bij een smal driehoekje hooguit `ruim` erbuiten, anders loopt de print weg."""
        r = P - s.V[tri, 0]; u, v = (r * s.b1[tri]).sum(1), (r * s.b2[tri]).sum(1); w = 1 - u - v
        W = np.clip(np.stack([w, u, v], 1), -ruim, 1 + 2 * ruim); W /= W.sum(1, keepdims=True)
        return (s.UV[tri] * W[:, :, None]).sum(1)
    def kleur(s, tri, uv):
        """Lineaire kleur en doorzichtigheid op uv."""
        uit = np.ones((len(tri), 4))
        for m in np.unique(s.M[tri]):
            i = s.M[tri] == m; b = s.beelden[m]; uit[i, :3] = s.tint[m]
            if b is None: continue
            h, w = b.shape[:2]; x = (uv[i, 0] % 1.0 * (w - 1)).astype(int); y = (uv[i, 1] % 1.0 * (h - 1)).astype(int); c = b[y, x]
            uit[i, :3] = lin(c[:, :3]) * s.tint[m]; uit[i, 3] = c[:, 3]
        return uit

def buitenlaag(bron, straal, dichtst, C, N, snede):
    """Per vlak (midden C, richting N) het driehoekje van de buitenste laag, of -1 voor een echt snijvlak. snede: vlakken van de add-on."""
    tri = np.full(len(C), -1); over = np.arange(len(C)); start = np.full(len(C), VER)
    for _ in range(3):   # een laag die dwars staat (rand van een lok of mouw) overslaan en verder kijken
        if not len(over): break
        k, t = straal(C[over] + N[over] * start[over][:, None], -N[over], start[over] + VER)
        raak = k >= 0; plat = np.zeros(len(over), bool); plat[raak] = np.abs((bron.N[k[raak]] * N[over][raak]).sum(1)) > VIJL
        tri[over[plat]] = k[plat]; start[over] -= np.where(raak, t + 0.02, 0); over = over[raak & ~plat & (start[over] > -VER)]
    rest = np.where((tri < 0) & ~snede)[0]
    if len(rest): tri[rest] = dichtst(C[rest])[0]
    return tri

def verborgen(bron, straal, ver):
    """Huid die binnen ver mm onder dekkende stof zit (arm in een mouw). Pro maakt een wijde mouw dicht; zonder dit schijnt daar huid door."""
    huid = np.where(np.array(["Body" in n and "SKIN" in n for n in bron.namen])[bron.M])[0]; stof = np.array(["CLOTH" in n for n in bron.namen])
    k, _t = straal(bron.V[huid].mean(1) + bron.N[huid] * 0.05, bron.N[huid], np.full(len(huid), float(ver))); raak = k >= 0; uit = np.zeros(len(bron.V), bool)
    if raak.any(): kk = k[raak]; m = bron.V[huid[raak]].mean(1) + bron.N[huid[raak]] * (0.05 + _t[raak])[:, None]; uit[huid[raak]] = stof[bron.M[kk]] & (bron.kleur(kk, bron.uv(kk, m))[:, 3] > 0.5)
    return uit

def soort(naam): n = naam.lower(); return "arm" if "arm" in n else "been" if "thigh" in n or "shin" in n else "romp"
ONDER = {"arm": 40, "romp": 5, "been": 0}   # mm: tot hoe ver onder de stof de huid op dit deel niet meetelt (been: onder de rok hoort huid)

def zoek_per_deel(bron, zoekers):
    """Per soort deel (straal, dichtst) over de lagen die daar mogen meedoen. zoekers(V) geeft de twee zoekfuncties over driehoeken V."""
    def maak(mag):
        nr = np.where(mag)[0]; st, di = zoekers(bron.V[nr])
        def straal(O, D, ver): k, t = st(O, D, ver); return np.where(k >= 0, nr[k], -1), t
        def dichtst(P): k, q, d = di(P); return nr[k], q, d
        return straal, dichtst
    alles = maak(~bron.laag); return {s: maak(~bron.laag & ~verborgen(bron, alles[0], ver)) if ver else alles for s, ver in ONDER.items()}

def kieren(bron, tri, C, N, lok, zelf, dichtbij=4.0, breed=6.5):
    """Openingen tussen haarlokken boven de wenkbrauwen: daar is de grijze binnenkap (HairBack) of het voorhoofd te zien. Die vlakken krijgen de verf van
    de dichtstbijzijnde lok; de vorm en de schaduw in de kier blijven. Huid telt alleen als er links en rechts binnen `breed` mm haar staat (de lokken
    liggen ongeveer 2 mm boven de huid, dus op een paar hoogtes kijken); het voorhoofd en de wenkbrauw onder de pony blijven zo ongemoeid. Geeft (nummers van de vlakken, driehoekje van de lok)."""
    is_ = lambda *w: np.array([any(x in n for x in w) for n in bron.namen])[bron.M]
    lokken, brauw = np.where(is_("_HAIR_0"))[0], bron.V[is_("FaceBrow")].reshape(-1, 3); niks = np.zeros(0, int)
    if not len(lokken) or not len(brauw): return niks, niks
    onder = np.full(len(C), np.median(brauw[:, 2])); z = np.where((tri >= 0) & (C[:, 2] > brauw[:, 2].min()))[0]
    for i in range(0, len(z), 20000):   # onderkant van de wenkbrauw ter hoogte van dit vlak
        q = z[i:i + 20000]; bij = np.abs(C[q, 0][:, None] - brauw[None, :, 0]) < 1.5; h = np.where(bij, brauw[None, :, 2], np.inf).min(1); onder[q] = np.where(np.isfinite(h), h, onder[q])
    kap, huid, haar = is_("HairBack"), is_("Face_00_SKIN"), is_("HAIR"); k = z[(C[z, 2] > onder[z]) & (kap | huid)[tri[z]]]
    if not len(k): return niks, niks
    n, _q, d = lok(C[k]); k, n = k[d < dichtbij], n[d < dichtbij]; ok = kap[tri[k]]; h = np.where(~ok)[0]
    if len(h):
        zij = np.cross(N[k[h]], [0, 0, 1.0]); lang = np.linalg.norm(zij, axis=1); zij /= np.maximum(lang, 1e-9)[:, None]; goed = np.zeros(len(h), bool); is_haar = (tri >= 0) & haar[np.maximum(tri, 0)]
        buur = [[zelf(C[k[h]] + N[k[h]] * hoog, zij * kant, np.full(len(h), breed))[0] for kant in (1, -1)] for hoog in (0.8, 1.3, 1.8, 2.3)]
        for _ in range(3):   # een wand die zelf net haarkleur kreeg, telt daarna ook als haar
            for f in buur: goed |= (lang > 0.2) & np.all([(x >= 0) & is_haar[x] for x in f], 0)
            is_haar[k[h[goed]]] = True
        ok[h] = goed
    return k[ok], lokken[n[ok]]

def oogkleur(bron, lagen, P, basis):
    """Kleur van punten P in de oogzone: de lagen van achter naar voren over de huidkleur `basis` heen."""
    uit = basis.copy()
    for naam, ver, tri, dichtst in lagen:
        k, q, d = dichtst(P); i = np.where(d < ver)[0]
        if not len(i): continue
        t = tri[k[i]]; c = bron.kleur(t, bron.uv(t, q[i], 0.0)); a = c[:, 3:4]
        uit[i] = uit[i] * (1 - a) + c[:, :3] * a
    return uit

# ---------- Blender ----------
def _beeld(m):
    """(pixels, tint, image) van een VRoid-materiaal zoals de glTF-import het zet: textuur x tint op een lichtgevend materiaal."""
    if m is None or not m.use_nodes: return None, np.ones(3), None
    im = [n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image and n.image.size[0] > 0]
    im = next((i for i in im if "Shader_None" not in i.name and "Matcap" not in i.name), im[0] if im else None); tint = np.ones(3)
    for n in m.node_tree.nodes:
        if n.type == "MIX" and getattr(n, "blend_type", "") == "MULTIPLY":
            los = [i for i in n.inputs if i.type == "RGBA" and i.enabled and not i.is_linked]
            if los: tint = np.array(los[0].default_value[:3])
    if "HAIR" in m.name.upper() and os.environ.get("HAARTINT") != "1": tint = np.ones(3)   # haar zonder de gele tint van de avatar, zoals op het oude beeld van G: wit met roze punten
    if im is None: return None, tint, None
    a = np.empty(im.size[0] * im.size[1] * 4, dtype=np.float32); im.pixels.foreach_get(a)
    return a.reshape(im.size[1], im.size[0], 4), tint, im

def _lees(bpy, orig):
    dg = bpy.context.evaluated_depsgraph_get(); V, UV, M, namen, beelden, tint, ims = [], [], [], [], [], [], []
    for o in orig:
        oe = o.evaluated_get(dg); me = oe.to_mesh(); me.calc_loop_triangles(); n = len(me.loop_triangles); basis = len(namen)
        lt, vi, mi = np.empty(n * 3, np.int32), np.empty(n * 3, np.int32), np.empty(n, np.int32)
        me.loop_triangles.foreach_get("loops", lt); me.loop_triangles.foreach_get("vertices", vi); me.loop_triangles.foreach_get("material_index", mi)
        co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", co); mw = np.array(o.matrix_world); co = co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]
        uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers.active.uv.foreach_get("vector", uv)
        V.append(co[vi].reshape(-1, 3, 3)); UV.append(uv.reshape(-1, 2)[lt].reshape(-1, 3, 2)); M.append(mi + basis)
        for m in o.data.materials: b, t, im = _beeld(m); namen.append(m.name if m else ""); beelden.append(b); tint.append(t); ims.append(im)
        oe.to_mesh_clear()
    return Bron(np.concatenate(V).astype(np.float64), np.concatenate(UV).astype(np.float64), np.concatenate(M), namen, beelden, tint), ims

def _zoekers(V):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    b = BVHTree.FromPolygons(V.reshape(-1, 3).tolist(), np.arange(len(V) * 3).reshape(-1, 3).tolist())
    def straal(O, D, ver):
        k, t = np.full(len(O), -1), np.zeros(len(O))
        for i, (o, d, m) in enumerate(zip(O.tolist(), D.tolist(), ver.tolist())):
            r = b.ray_cast(Vector(o), Vector(d), m)
            if r[2] is not None: k[i], t[i] = r[2], r[3]
        return k, t
    def dichtst(P):
        k, q, a = np.zeros(len(P), int), np.zeros((len(P), 3)), np.full(len(P), 1e9)
        for i, p in enumerate(P.tolist()):
            r = b.find_nearest(Vector(p))
            if r[2] is not None: k[i], q[i], a[i] = r[2], r[0], r[3]
        return k, q, a
    return straal, dichtst

def _zelf(me, o):
    """Straal op het deel zelf (om te zien wat er links en rechts van een vlak staat)."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    mw = o.matrix_world; b = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    def straal(O, D, ver):
        k, t = np.full(len(O), -1), np.zeros(len(O))
        for i, (p, d, m) in enumerate(zip(O.tolist(), D.tolist(), ver.tolist())):
            r = b.ray_cast(Vector(p), Vector(d), m)
            if r[2] is not None: k[i], t[i] = r[2], r[3]
        return k, t
    return straal

def _materiaal(bpy, naam, im=None, tint=(1, 1, 1), vlak=None, attr=None, ruw=0.6):
    m = bpy.data.materials.new(naam); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = ruw; b.inputs["Specular IOR Level"].default_value = 0.25
    if vlak is not None: b.inputs["Base Color"].default_value = (*vlak, 1); return m
    kit = os.environ.get("KIT_KLEUR") == "1"   # gratis kit D: ogen even diep en vol als de huid eromheen, en geen witte stof op doorzichtig haar. Uit = zoals de goedgekeurde beelden van G
    def vol(uit):   # iets dieper en voller, zodat een lichte jurk in het winkellicht niet uitbijt (alleen de render, niet de STL)
        h = nt.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value = float(os.environ.get("VROID_VOL", "1.45")); h.inputs["Value"].default_value = float(os.environ.get("VROID_DIEP", "0.74"))
        nt.links.new(uit, h.inputs["Color"]); nt.links.new(h.outputs["Color"], b.inputs["Base Color"])
    if attr:
        a = nt.nodes.new("ShaderNodeVertexColor"); a.layer_name = attr
        if kit: vol(a.outputs["Color"])
        else: nt.links.new(a.outputs["Color"], b.inputs["Base Color"])
        return m
    u = nt.nodes.new("ShaderNodeUVMap"); u.uv_map = "vroid_uv"; t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; nt.links.new(u.outputs["UV"], t.inputs["Vector"])
    k = nt.nodes.new("ShaderNodeMix"); k.data_type, k.blend_type = "RGBA", "MULTIPLY"; k.inputs[0].default_value = 1; k.inputs[7].default_value = (*tint, 1); nt.links.new(t.outputs["Color"], k.inputs[6])
    if kit and "HAIR" in naam.upper(): vol(k.outputs[2]); return m
    s = nt.nodes.new("ShaderNodeMix"); s.data_type = "RGBA"; s.inputs[6].default_value = (*lin(STOF), 1); nt.links.new(t.outputs["Alpha"], s.inputs[0]); nt.links.new(k.outputs[2], s.inputs[7])
    vol(s.outputs[2]); return m

def _lees_deel(o):
    me = o.data; nv, nl, nf = len(me.vertices), len(me.loops), len(me.polygons); mw = np.array(o.matrix_world)
    co, lv, ls, lt, mi, no = np.empty(nv * 3, np.float32), np.empty(nl, np.int32), np.empty(nf, np.int32), np.empty(nf, np.int32), np.empty(nf, np.int32), np.empty(nf * 3, np.float32)
    me.vertices.foreach_get("co", co); me.loops.foreach_get("vertex_index", lv); me.polygons.foreach_get("loop_start", ls); me.polygons.foreach_get("loop_total", lt)
    me.polygons.foreach_get("material_index", mi); me.polygons.foreach_get("normal", no)
    co = co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]; no = no.reshape(-1, 3) @ np.linalg.inv(mw[:3, :3]); no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-12
    vlak = np.repeat(np.arange(nf), lt); P = co[lv].astype(np.float64); C = np.stack([np.bincount(vlak, P[:, a], nf) for a in range(3)], 1) / lt[:, None]
    return P, vlak, C, no.astype(np.float64), mi

def kleur(bpy, delen, orig, log):
    """Zet materialen, textuurplekken en ooglagen op de delen. Geeft per objectnaam het oude materiaalnummer per vlak (0 = buitenkant van de
    avatar, anders gemaakt door de add-on), want door het fijner verdelen bij de ogen klopt een eerder gelezen lijst niet meer."""
    import bmesh
    bron, ims = _lees(bpy, orig); ZOEK = zoek_per_deel(bron, _zoekers)
    lagen = []
    for naam, ver in OOG:
        t = np.where([naam in bron.namen[m] for m in bron.M])[0]
        if len(t): lagen.append((naam, ver, t, _zoekers(bron.V[t])[1]))
    echt = [l for l in lagen if "SKIN" not in l[0]]; lokken = np.where([("_HAIR_0" in bron.namen[m]) for m in bron.M])[0]; lok = _zoekers(bron.V[lokken])[1] if len(lokken) else None
    doos = np.concatenate([bron.V[l[2]].reshape(-1, 3) for l in echt]) if echt else np.zeros((0, 3)); log(f"vroid: {len(bron.V)} driehoeken, lagen {[l[0] for l in lagen]}")
    MAT, SNIJ = {}, {}
    def maak(i):
        if i not in MAT: MAT[i] = _materiaal(bpy, "vroid_" + bron.namen[i], ims[i], bron.tint[i]) if ims[i] else _materiaal(bpy, "vroid_" + bron.namen[i], vlak=bron.tint[i])
        return MAT[i]
    OOGMAT = _materiaal(bpy, "vroid_oog", attr="vroid_kleur")
    def bij_oog(C):
        if not len(doos): return np.zeros(len(C), bool)
        uit = ((C > doos.min(0) - 1) & (C < doos.max(0) + 1)).all(1); i = np.where(uit)[0]; ok = np.zeros(len(i), bool)
        for _n, ver, _t, zoek in echt: ok |= zoek(C[i])[2] < ver + 0.4
        uit[i] = ok; return uit
    for o in delen:
        me = o.data; van = np.array([0 if m is not None and m.name in bron.namen else i for i, m in enumerate(me.materials)] or [0]); van[0] = 0   # 0: van de avatar, anders van de add-on
        P, vlak, C, N, mi = _lees_deel(o); mi = van[np.minimum(mi, len(van) - 1)]; oog = bij_oog(C) & (mi == 0)
        if oog.any():   # fijner verdelen: 0,5 mm wordt ongeveer 0,13 mm; de nieuwe punten liggen in de oude vlakken
            bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); rand = list({e for i in np.where(oog)[0] for e in bm.faces[i].edges})
            bmesh.ops.subdivide_edges(bm, edges=rand, cuts=3, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bm.to_mesh(me); bm.free()
            P, vlak, C, N, mi = _lees_deel(o); mi = van[np.minimum(mi, len(van) - 1)]; oog = bij_oog(C) & (mi == 0)
        tri = buitenlaag(bron, *ZOEK[soort(o.name)], C, N, mi != 0); buiten = tri >= 0; kier = np.zeros(len(C), bool)
        if lok and soort(o.name) == "romp" and os.environ.get("KIER", "1") == "1":   # KIER=0: zonder deze stap, om voor en na te vergelijken
            k, n = kieren(bron, tri, C, N, lok, _zelf(me, o)); tri[k] = n; kier[k] = True; oog &= ~kier; log(f"vroid {o.name}: {int(kier.sum())} vlakken in kieren tussen haarlokken in haarkleur")
        tl = tri[vlak]; ok = tl >= 0; uv = np.zeros((len(P), 2)); uv[ok] = bron.uv(tl[ok], P[ok]); kh = np.where(kier[vlak])[0]
        if len(kh): uv[kh] = bron.uv(tl[kh], P[kh], 0.0)   # niet buiten het driehoekje van de lok lezen
        laag = me.uv_layers.get("vroid_uv") or me.uv_layers.new(name="vroid_uv"); laag.uv.foreach_set("vector", uv.astype(np.float32).ravel())
        at = me.color_attributes.get("vroid_kleur") or me.color_attributes.new("vroid_kleur", "FLOAT_COLOR", "CORNER"); al = np.ones((len(P), 4), np.float32); io = np.where(oog[vlak] & ok)[0]
        if len(io): al[io, :3] = oogkleur(bron, lagen, P[io], bron.kleur(tl[io], uv[io])[:, :3])
        at.data.foreach_set("color", al.ravel())
        # snijvlak: middelste kleur van de buitenkant van dit deel, dicht bij die snede
        mk = np.full((len(C), 3), np.nan); b = np.where(buiten & ~oog)[0]
        if len(b): k = bron.kleur(tri[b], bron.uv(tri[b], C[b])); mk[b] = np.where(k[:, 3:4] > 0.5, k[:, :3], lin(STOF))
        punten = [np.array(q[s]) for q in delen for s in (("cj_scharnier_punt",) if q.get("cj_soort") == "SCHARNIER" else ("cj_centrum",)) if s in q]
        if punten: zone = np.argmin(np.stack([((C - p) ** 2).sum(1) for p in punten], 1), 1)
        else: zone = np.zeros(len(C), int)
        lijst, index = [], np.zeros(len(C), np.int32)
        def plek(m):
            if m not in lijst: lijst.append(m)
            return lijst.index(m)
        for m in np.unique(bron.M[tri[buiten]]): index[buiten & (bron.M[np.maximum(tri, 0)] == m)] = plek(maak(int(m)))
        if oog.any(): index[oog & buiten] = plek(OOGMAT)
        for z in np.unique(zone[~buiten]):
            i = ~buiten & (zone == z); p = punten[z] if punten else C[i].mean(0); d = ((C[b] - p) ** 2).sum(1); dicht = b[np.argsort(d)[:1500]]
            kl = np.median(mk[dicht], 0) if len(dicht) else lin((0.85, 0.80, 0.80)); index[i] = plek(_materiaal(bpy, f"vroid_snijvlak_{o.name}_{z}", vlak=[float(x) for x in kl]))
        me.materials.clear(); [me.materials.append(m) for m in lijst]; me.polygons.foreach_set("material_index", index); me.update(); SNIJ[o.name] = [int(x) for x in mi]
        log(f"vroid {o.name}: {len(C)} vlakken, buitenkant {int(buiten.sum())}, snijvlak {int((~buiten).sum())}, oogzone {int(oog.sum())}, {len(lijst)} materialen")
    return SNIJ
