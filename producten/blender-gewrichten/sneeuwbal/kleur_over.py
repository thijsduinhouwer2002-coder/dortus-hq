"""Kleur van het personage op de delen zetten (sneeuwbal, 12 dec 2026).

Make watertight maakt een nieuw mesh zonder UV's, dus de textuur (gezicht, ogen, kleding) is weg. Het oude mesh met
UV's en textuur blijft verborgen in de scène staan. Hier krijgt elk hoekpunt van elk deel de kleur van het dichtstbijzijnde
punt op dat oude mesh (textuur op die UV, anders de kleur van het materiaal), als kleurattribuut "cj_kleur".
De vlakken van de gewrichten zelf (materialen "Click Joints ...") houden een eigen accentkleur, zodat je ze ziet.
Alleen voor het beeld: de vorm verandert niet. Workbench toont het met color_type "VERTEX".
"""
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform

ACCENT = (0.10, 0.62, 0.52)  # gewrichtsvlakken (sRGB)
NEUTRAAL = (0.86, 0.85, 0.83)  # model zonder textuur: licht grijs, zoals een print in lichtgrijs filament (sRGB)


def lineair(c):
    c = np.asarray(c, dtype=np.float32)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _factor(mat, start):
    """Kleurfactor (lineair) tussen de textuur en de uitvoer: een MULTIPLY-mix met een vaste kleur (glTF en VRM zetten
    zo baseColorFactor, bij VRoid-haar is de textuur grijs en zit de haarkleur hier)."""
    f = np.ones(3, dtype=np.float32)
    for n in mat.node_tree.nodes:
        if n.type == "MIX" and n.data_type == "RGBA" and n.blend_type == "MULTIPLY":
            for inp in n.inputs:
                if inp.enabled and inp.identifier in ("A_Color", "B_Color") and not inp.is_linked:
                    f *= np.array(inp.default_value[:3], dtype=np.float32)
        elif n.type == "MIX_RGB" and n.blend_type == "MULTIPLY":
            for inp in n.inputs[1:3]:
                if not inp.is_linked:
                    f *= np.array(inp.default_value[:3], dtype=np.float32)
    return f


def _beeld_van(mat):
    """(image of None, lineaire kleur of factor) van een materiaal."""
    if mat is None:
        return None, np.array((0.5, 0.5, 0.5), dtype=np.float32)
    kleur = np.array(mat.diffuse_color[:3], dtype=np.float32)
    if not mat.use_nodes or mat.node_tree is None:
        return None, kleur
    beelden = [n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE" and n.image is not None and n.image.size[0] > 0]
    for n in mat.node_tree.nodes:
        if n.type == "BSDF_PRINCIPLED":
            inp = n.inputs.get("Base Color")
            if inp is not None and not inp.is_linked:
                kleur = np.array(inp.default_value[:3], dtype=np.float32)
            if inp is not None and inp.is_linked and inp.links[0].from_node.type == "TEX_IMAGE":
                return inp.links[0].from_node.image, _factor(mat, n)
    # unlit (glTF/VRM: Emission) en andere: de grootste textuur die geen normal- of maskerkaart is
    goed = [n.image for n in beelden if not any(w in n.image.name.lower() for w in ("normal", "nrm", "mask", "matcap", "emission", "rim"))]
    if goed:
        return max(goed, key=lambda b: b.size[0] * b.size[1]), _factor(mat, None)
    return None, kleur


class Bron:
    def __init__(self, ob):
        dg = bpy.context.evaluated_depsgraph_get()
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        me.calc_loop_triangles()
        mw = ob.matrix_world
        self.co = [mw @ v.co for v in me.vertices]
        self.tri = [tuple(t.vertices) for t in me.loop_triangles]
        self.loops = [tuple(t.loops) for t in me.loop_triangles]
        self.mat_idx = [t.material_index for t in me.loop_triangles]
        uv = me.uv_layers.active
        self.uv = [tuple(d.uv) for d in uv.data] if uv else None
        self.mats = [_beeld_van(m) for m in ob.data.materials] or [(None, np.array((0.5, 0.5, 0.5), dtype=np.float32))]
        ev.to_mesh_clear()
        self.bvh = BVHTree.FromPolygons(self.co, self.tri)
        self.pix = {}

    def _pixels(self, img):
        if img.name not in self.pix:
            w, h = img.size
            p = np.empty(w * h * 4, dtype=np.float32)
            img.pixels.foreach_get(p)
            self.pix[img.name] = p.reshape(h, w, 4)
        return self.pix[img.name]

    def _texel(self, i, p):
        """(lineaire kleur, alpha) van driehoek i op punt p."""
        img, f = self.mats[min(self.mat_idx[i], len(self.mats) - 1)]
        if img is None or self.uv is None:
            return f, 1.0
        a, b, c = (self.co[k] for k in self.tri[i])
        ua, ub, uc = (Vector((*self.uv[k], 0)) for k in self.loops[i])
        uv = barycentric_transform(p, a, b, c, ua, ub, uc)
        px = self._pixels(img)
        h, w = px.shape[:2]
        r, g, bl, al = px[int((uv.y % 1.0) * (h - 1)), int((uv.x % 1.0) * (w - 1))]
        # Image.pixels geeft de opgeslagen waarden (sRGB bij gewone texturen); de factor is al lineair
        return lineair((r, g, bl)) * f, float(al)

    def kleur(self, p, marge):
        """Lineaire kleur van het oppervlak dichtst bij punt p (wereld). Een doorzichtig stukje (oogrand, wimper,
        haarpunt met alpha) slaan we over als er binnen `marge` verder weg een dicht oppervlak ligt."""
        hit, _n, i, d = self.bvh.find_nearest(p)
        if hit is None:
            return np.array((0.5, 0.5, 0.5), dtype=np.float32)
        kl, al = self._texel(i, hit)
        if al >= 0.5:
            return kl
        for hit2, _n2, i2, _d2 in sorted(self.bvh.find_nearest_range(p, d + marge), key=lambda t: t[3]):
            k2, a2 = self._texel(i2, hit2)
            if a2 >= 0.5:
                return k2
        return kl


def zoek_bron(delen):
    """Het oude mesh met UV's waar Make watertight van uitging (cj_bron van de delen, anders het grootste met UV's)."""
    namen = {str(o.get("cj_bron", "")) for o in delen}
    kandidaten = [o for o in bpy.context.scene.objects if o.type == "MESH" and not o.get("cj_deel")
                  and len(o.data.uv_layers) > 0 and len(o.data.materials) > 0]
    for o in kandidaten:
        if o.name in namen:
            return o
    return max(kandidaten, key=lambda o: len(o.data.polygons), default=None)


def kleur_delen(delen):
    """Zet "cj_kleur" (POINT, lineaire kleur) op elk deel. Geeft het aantal hoekpunten met de kleur van de textuur;
    0 als er geen oud mesh met UV's is (dan krijgt alles NEUTRAAL, de gewrichten wel hun accent)."""
    bron_ob = zoek_bron(delen)
    bron = Bron(bron_ob) if bron_ob is not None else None
    acc = lineair(ACCENT)
    neutraal = lineair(NEUTRAAL)
    marge = 0.0
    if bron_ob is not None:
        ws = [bron_ob.matrix_world @ Vector(c) for c in bron_ob.bound_box]
        marge = 0.01 * (max(v.z for v in ws) - min(v.z for v in ws))  # 1% van de hoogte (3 mm op 300 mm)
    n = 0
    for o in delen:
        me = o.data
        mw = o.matrix_world
        cols = np.zeros((len(me.vertices), 4), dtype=np.float32)
        cols[:, 3] = 1
        if bron is None:
            cols[:, :3] = neutraal
        else:
            for v in me.vertices:
                cols[v.index, :3] = bron.kleur(mw @ v.co, marge)
        gewricht = {i for i, m in enumerate(me.materials) if m is not None and m.name.startswith("Click Joints")}
        if gewricht:
            for p in me.polygons:
                if p.material_index in gewricht:
                    for k in p.vertices:
                        cols[k, :3] = acc
        if "cj_kleur" in me.color_attributes:
            me.color_attributes.remove(me.color_attributes["cj_kleur"])
        at = me.color_attributes.new("cj_kleur", "FLOAT_COLOR", "POINT")
        at.data.foreach_set("color", cols.ravel())
        me.color_attributes.active_color = at
        n += len(me.vertices) if bron is not None else 0
    return n


def effen(ob, kleur_srgb, helder=1.0):
    """Effen kleur voor tekst, label en vloer in de VERTEX-weergave: tekst eerst naar een mesh omzetten."""
    if ob.type == "FONT":
        me = bpy.data.meshes.new_from_object(ob)
        nieuw = bpy.data.objects.new(ob.name, me)
        bpy.context.scene.collection.objects.link(nieuw)
        nieuw.parent, nieuw.matrix_parent_inverse, nieuw.location = ob.parent, ob.matrix_parent_inverse, ob.location
        bpy.data.objects.remove(ob)
        ob = nieuw
    me = ob.data
    at = me.color_attributes.new("cj_kleur", "FLOAT_COLOR", "POINT")
    c = np.tile(np.array([*(lineair(kleur_srgb[:3]) * helder), 1.0], dtype=np.float32), len(me.vertices))
    at.data.foreach_set("color", c)
    me.color_attributes.active_color = at
    return ob
