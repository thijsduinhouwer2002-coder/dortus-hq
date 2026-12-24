"""Eigen fruit voor de Zipper Anything-film: banaan en watermeloen. Alles zelf gemaakt."""
import math
import os
import sys

import bpy
import bmesh  # noqa: I001
import numpy as np
from mathutils import Vector

VB = os.environ.get("ZA_VOORBEELD", "/tmp/w/z/producten/zipper-anything/voorbeeld")
sys.path[:0] = [VB, os.path.dirname(VB)]
import modellen as M  # noqa: E402


def _kleurhuid(ob, name, kleur_van, rough):
    """Kleur per punt, zodat de kleur bij het model hoort en in elk venster hetzelfde is."""
    me = ob.data
    at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    for i, v in enumerate(me.vertices):
        at.data[i].color = (*kleur_van[i], 1)
    m = M.stof(name, (1, 1, 1), rough, 0, sheen=0)
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    a = nt.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "Col"
    nt.links.new(a.outputs["Color"], b.inputs["Base Color"])
    me.materials.clear()
    me.materials.append(m)
    return ob


def meng(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def stap(x, a, b):
    t = min(1, max(0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def banaan():
    """Staande banaan, steel boven, bolle kant naar voren (-Y)."""
    R, half = 1.95, math.radians(50)                                  # kromme door een cirkelboog
    nu, nv = 320, 110
    bm = bmesh.new()
    rows, kl = [], []
    rng = np.random.default_rng(4)
    vlek = [(rng.uniform(.12, .86), rng.uniform(0, 2 * math.pi), rng.uniform(.004, .013)) for _ in range(34)]
    geel, groen, bruin, donker = (.96, .54, .02), (.55, .50, .04), (.16, .075, .02), (.035, .02, .012)
    for i in range(nu):
        t = i / (nu - 1)                                             # 0 = onderpunt, 1 = eind van de steel
        h = -half + 2 * half * t * 1.06
        mid = Vector((0, R - R * math.cos(h), R * math.sin(h))) + Vector((0, 0, 0))
        buiten = Vector((0, -math.cos(h), math.sin(h)))
        r = .47 * (1 - (1 - min(1, t / .30)) ** 2.4) ** .62 * (1 - .10 * stap(t, .5, .8))
        hals = min(1, max(0, (t - .72) / .22))
        r = r + (.105 - r) * (hals ** 3 * (hals * (6 * hals - 15) + 10)) + .02 * stap(t, .965, 1)
        r = max(r, .055 if t < .5 else .1)
        kant = .055 * (1 - .55 * stap(t, .82, .95))
        rij = []
        for j in range(nv):
            v = 2 * math.pi * j / nv
            rr = r * (1 + kant * math.cos(5 * v + .0))
            p = mid + buiten * (rr * math.cos(v)) + Vector((rr * math.sin(v), 0, 0))
            rij.append(bm.verts.new(p))
            c = meng(geel, groen, .75 * stap(t, .80, .95) + .25 * stap(1 - t, .86, .97))
            rib = max(0, math.cos(5 * v)) ** 24
            c = meng(c, (.62, .36, .02), .35 * rib)
            c = meng(c, donker, 1 - stap(t, .012, .045))
            c = meng(c, bruin, stap(t, .985, .995))
            for q, w, s in vlek:
                d = math.hypot((t - q) * 3.7, (abs((v - w + math.pi) % (2 * math.pi) - math.pi)) * r)
                if d < s * 1.6:
                    c = meng(c, bruin, .8 * (1 - stap(d, s * .7, s * 1.6)))
            kl.append(c)
        rows.append(rij)
    for a, b in zip(rows, rows[1:]):
        for j in range(nv):
            k = (j + 1) % nv
            bm.faces.new((a[j], a[k], b[k], b[j]))
    for rij, om in ((rows[0], False), (rows[-1], True)):
        m = bm.verts.new(sum((v.co for v in rij), Vector()) / nv)
        kl.append(kl[0] if not om else bruin)
        for j in range(nv):
            q = (rij[j], rij[(j + 1) % nv], m)
            bm.faces.new(q if om else q[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = M.zet("Banana", bm, None)
    return _kleurhuid(ob, "Peel", kl, .42)


def meloen():
    """Watermeloen, iets langwerpig, liggend."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=256, v_segments=160, radius=1)
    kl = []
    for v in bm.verts:
        x, y, z = v.co
        a = math.atan2(y, z)
        q = a * 11 / 2
        golf = .55 * math.sin(x * 9 + 2 * math.sin(a * 3)) + .35 * math.sin(x * 21 + a * 5)
        s = math.sin(q * 2 + golf)
        t = stap(s, -.15, .35)
        kl.append(meng((.30, .50, .13), (.018, .09, .025), t))
        v.co = Vector((x * 1.42, y, z)) * (1 + .006 * s)
    ob = M.zet("Watermelon", bm, None)
    return _kleurhuid(ob, "Rind", kl, .30)


def vruchtvlees():
    """Rood vruchtvlees met pitten, gaat als eigen object in de meloen."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=300, v_segments=200, radius=1)
    pitten = []
    for k in range(150):                                             # pitten gelijk verdeeld over de bol
        z = 1 - 2 * (k + .5) / 150
        a = k * math.pi * (3 - math.sqrt(5)) + .16 * math.sin(k * 7.3)
        q = math.sqrt(1 - z * z)
        pitten.append((q * math.cos(a), q * math.sin(a), z))
    pitten = np.array(pitten)
    kl = []
    for v in bm.verts:
        p = np.array(v.co)
        d = pitten - p
        i = int((d ** 2).sum(1).argmin())
        d = d[i]
        lang = abs(d[2] * .85 + d[0] * .5)
        kort = math.sqrt(max(0, float((d ** 2).sum()) - lang ** 2))
        e = math.hypot(lang / .047, kort / .024)
        ruis = .5 + .5 * math.sin(p[0] * 23 + 3 * math.sin(p[2] * 17)) * math.sin(p[1] * 19 + p[2] * 11)
        c = meng((.78, .035, .035), (.88, .085, .065), ruis)
        kl.append(meng((.02, .008, .006), c, stap(e, .85, 1.1)))
        v.co = Vector((v.co.x * 1.42, v.co.y, v.co.z)) * (1 + .010 * max(0, 1 - e) - .008 * max(0, 1 - abs(e - 1.4) * 2))
    ob = M.zet("Flesh", bm, None)
    return _kleurhuid(ob, "Flesh", kl, .35)
