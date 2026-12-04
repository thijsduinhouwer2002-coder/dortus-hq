"""Robot-actiefiguur voor de filmpjes van Click Joints Pro (23 nov 2026, opdracht hoofdchat ±14:35 NL: "het mensfiguur
is super nep, een robot of actiefiguur, maar dan goed gedaan").

Helemaal door ons gemaakt met dit script (geen download, geen AI-model, geen merk of bekend personage): strakke vormen
met afgeronde randen, wit pantser met oranje en blauw, metalen gewrichten, een helm met een donker vizier en
twee lichtblauwe oog-leds. De ledematen hebben de lengtes van het MakeHuman-figuur dat 8 tot 9 gewrichten gaf
(bovenarm, dij en scheen lang genoeg voor kogel plus scharnier), met een spleet tussen de dijen en tussen arm en romp.
Bij de gewrichten blijft het lid een gladde metalen buis; het pantser zit alleen in het midden van elk lid, zodat de
kogel of het scharnier van de add-on vrij kan draaien.

Gebruik (na het installeren van de Pro-zip, want Make watertight van de add-on maakt er één gesloten mesh van):
    import figuur_robot as R
    arm, fig, punten = R.laad_robot(220.0)              # stijl={"wit": "...", ...} mag
De rig heeft Mixamo-namen (zelfde rig als e2e/proef_mens.py: linkerknie 120 en linkerelleboog 140 in Limit Rotation).
Kijkt naar -y, links is +x, voeten op z=0, maten in mm (bij 220 mm hoog).
"""
import math
import os

import bpy
import bmesh
from mathutils import Matrix, Vector

import figuur_laden as FL

# Kleuren (sRGB hex). wit: pantser, oranje en blauw: accenten, metaal: gewrichten en handen, vizier en led: gezicht.
STIJL = {
    "wit": "F3F1EA", "oranje": "FF6A1F", "blauw": "1F44B0", "metaal": "8E95A3",
    "donker": "3A404D", "vizier": "15171E", "led": "4DF0FF",
}
STIJL_B = {"wit": "FFD23F", "oranje": "E8364F", "blauw": "1B1F3B", "metaal": "8A909C", "led": "7CFF6B"}
METAAL = ("metaal",)
GEWRICHT = "3A404D"   # kleur van kogel, kom en scharnier in de renders (studio.plastic gewricht="contrast")
LICHT = ("led",)


def punten(h=220.0):
    """Gewrichtspunten in mm bij hoogte h (zelfde sleutels als de MakeHuman-punten, voor maak_rig)."""
    f = h / 220.0
    p = {
        "pelvis": (0, 0, 118), "spine-4": (0, 0, 124), "spine-2": (0, 0, 145), "spine-1": (0, 0, 163),
        "neck": (0, 0, 180), "head": (0, 0, 192), "head-2": (0, 0, 219),
    }
    for k, s in (("l", 1), ("r", -1)):
        p.update({
            f"{k}-upper-leg": (17 * s, 0, 116), f"{k}-knee": (18.5 * s, -1, 57), f"{k}-ankle": (19.5 * s, 1, 14),
            f"{k}-foot-1": (19.5 * s, -17, 3),
            f"{k}-clavicle": (4 * s, 0, 175), f"{k}-shoulder": (30 * s, 0, 175), f"{k}-elbow": (50 * s, 1, 132),
            f"{k}-hand": (61 * s, -1, 103), f"{k}-hand-2": (64 * s, -2, 95),
        })
    return {n: Vector(c) * f for n, c in p.items()}


ELLEBOOG_R = 9.0   # straal van de buis bij de elleboog (mm bij 220 mm)
KNIE_R = 11.0      # straal van de buis bij de knie


def rig_punten(p, f=1.0):
    """Punten voor de rig: als die van de vormen, maar elleboog en knie dicht bij de huid aan de buigkant (4,4 mm),
    zoals bij een echte arm. Het scharnier van de add-on meet zijn stopvlakken vanaf het bot naar de buigkant; met het
    bot in het midden van een dikke buis reikt het ver langs het lid (elleboog 35 mm, proef 23 nov) en is er geen plek
    meer voor de kogel van schouder of heup. Elleboog buigt naar voren (-y), knie naar achteren (+y)."""
    q = dict(p)
    for k in "lr":
        q[f"{k}-elbow"] = p[f"{k}-elbow"] + Vector((0, -ELLEBOOG_R + 4.4, 0)) * f
        q[f"{k}-knee"] = p[f"{k}-knee"] + Vector((0, KNIE_R - 6.0, 0)) * f
    return q


class Bouwer:
    """Verzamelt gesloten vormen in één bmesh, elk vlak met een materiaal-index."""

    def __init__(self, namen):
        self.bm = bmesh.new()
        self.namen = list(namen)
        self.laag = self.bm.faces.layers.int.new("vorm")   # nummer van de vorm, in volgorde van bouwen
        self.n = 0

    def _klaar(self, geom, mat, m):
        vs = [g for g in geom if isinstance(g, bmesh.types.BMVert)]
        bmesh.ops.transform(self.bm, matrix=m, verts=vs)
        fs = {f for v in vs for f in v.link_faces}
        i = self.namen.index(mat)
        self.n += 1
        for fc in fs:
            fc.material_index = i
            fc.smooth = True
            fc[self.laag] = self.n

    def doos(self, mid, maat, mat, rond=2.0, draai=None, seg=3, taps=None):
        """Afgeronde doos: maat (b, d, h) in mm, rond = straal van de randen. taps=(fx, fy): onderkant smaller."""
        bm = self.bm
        oud = set(bm.verts)
        r = bmesh.ops.create_cube(bm, size=1.0)
        vs = r["verts"]
        bmesh.ops.scale(bm, vec=Vector(maat), verts=vs)
        if taps:
            for v in vs:
                if v.co.z < 0:
                    v.co.x *= taps[0]
                    v.co.y *= taps[1]
        es = list({e for v in vs for e in v.link_edges})
        rond = min(rond, 0.49 * min(maat))
        if rond > 0.05:
            bmesh.ops.bevel(bm, geom=list(vs) + es, offset=rond, segments=seg, affect="EDGES", profile=0.5)
        nieuw = [v for v in bm.verts if v not in oud]
        m = Matrix.Translation(Vector(mid)) @ (draai.to_4x4() if draai is not None else Matrix.Identity(4))
        self._klaar(nieuw, mat, m)

    def bol(self, mid, r, mat, schaal=(1, 1, 1)):
        bm = self.bm
        oud = set(bm.verts)
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=r)
        nieuw = [v for v in bm.verts if v not in oud]
        self._klaar(nieuw, mat, Matrix.Translation(Vector(mid)) @ Matrix.Diagonal(Vector(schaal)).to_4x4())

    def buis(self, a, b, r1, r2, mat, bollen=True, seg=32):
        """Kegelbuis van a naar b (straal r1 bij a, r2 bij b), met bollen op de einden als bollen=True."""
        a, b = Vector(a), Vector(b)
        bm = self.bm
        oud = set(bm.verts)
        L = (b - a).length
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=L)
        nieuw = [v for v in bm.verts if v not in oud]
        q = (b - a).normalized().to_track_quat("Z", "Y")
        self._klaar(nieuw, mat, Matrix.Translation((a + b) / 2) @ q.to_matrix().to_4x4())
        if bollen:
            self.bol(a, r1, mat)
            self.bol(b, r2, mat)

    def schaal_langs(self, a, b, t0, t1, r0, r1, mat, rond=2.0, ovaal=(1.0, 1.0)):
        """Pantserschaal om een lid: stuk t0..t1 van a naar b, straal r0 naar r1, afgeronde randen."""
        a, b = Vector(a), Vector(b)
        p0, p1 = a.lerp(b, t0), a.lerp(b, t1)
        bm = self.bm
        oud = set(bm.verts)
        L = (p1 - p0).length
        bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=r0, radius2=r1, depth=L)
        nieuw = [v for v in bm.verts if v not in oud]
        es = list({e for v in nieuw for e in v.link_edges if len(e.link_faces) == 2 and
                   e.calc_face_angle(0) > 0.6})
        if es and rond > 0.05:
            bmesh.ops.bevel(bm, geom=es, offset=min(rond, 0.45 * L, 0.45 * min(r0, r1)), segments=3,
                            affect="EDGES", profile=0.5)
            nieuw = [v for v in bm.verts if v not in oud]
        for v in nieuw:
            v.co.x *= ovaal[0]
            v.co.y *= ovaal[1]
        self._klaar(nieuw, mat, Matrix.Translation((p0 + p1) / 2) @ _richting(p0, p1).to_4x4())


def _richting(a, b, op=Vector((0, -1, 0))):
    """Draaiing die z naar (b - a) zet en y zo veel mogelijk naar `op`."""
    z = (Vector(b) - Vector(a)).normalized()
    x = op.cross(z).normalized()
    y = z.cross(x).normalized()
    return Matrix((x, y, z)).transposed()


def hand(B, ha, h2, sx, s):
    """Vuist in speelgoedstijl: handpalm, vier vingers als blokjes met een groefje ertussen (de knokkels naar buiten)
    en een duim die over de vingers ligt. Lokaal: z langs de onderarm naar de vingers, x naar buiten, y naar voren."""
    def P(*c):
        return Vector(c) * s
    dr = _richting(ha, h2)
    z = (h2 - ha).normalized()
    m0 = ha + z * 2.0 * s
    def L(x, y, zz):   # lokaal punt naar wereld (x naar buiten: spiegel voor rechts)
        return m0 + dr @ P(x * sx, y, zz)
    B.doos(L(0, 0, -1.5), P(16.5, 17.5, 4.0), "blauw", rond=1.6 * s, draai=dr)      # pols
    B.doos(L(-0.5, 0, 7.0), P(13.5, 15.5, 12.0), "metaal", rond=3.6 * s, draai=dr)   # handpalm
    for i, y in enumerate((-5.7, -1.9, 1.9, 5.7)):
        lang = (6.8, 7.4, 7.2, 6.4)[i]
        B.doos(L(1.0, y, 13.0 + lang / 2 - 1.0), P(11.0, 3.0, lang), "metaal", rond=1.3 * s, draai=dr)  # vinger
        B.doos(L(-4.2, y, 15.0 + lang / 2 - 2.5), P(5.0, 3.0, 5.0), "metaal", rond=1.3 * s, draai=dr)   # vingertop
    B.doos(L(-6.8, -5.0, 9.5), P(5.0, 5.4, 10.0), "metaal", rond=2.0 * s, draai=dr)    # duim


def bouw_vormen(p, f=1.0):
    """Alle vormen van de robot (maten in mm bij 220 mm, f schaalt mee). Geeft (bmesh, namen)."""
    namen = ["wit", "oranje", "blauw", "metaal", "donker", "vizier", "led"]
    B = Bouwer(namen)
    s = f

    def P(*c):
        return Vector(c) * s

    # ---- romp ----
    B.doos(P(0, 0.5, 163), P(50, 27, 33), "wit", rond=7.5 * s, taps=(0.64, 0.86))   # borstkas, smal naar de taille
    B.doos(P(0, -11.6, 164), P(30, 8, 19), "oranje", rond=3.6 * s, taps=(0.78, 1.0))    # borstplaat
    B.buis(P(0, -14.8, 164), P(0, -16.6, 164), 7.0 * s, 6.6 * s, "donker", bollen=False)   # ring om de kern
    B.buis(P(0, -15.4, 164), P(0, -17.6, 164), 4.8 * s, 4.6 * s, "led", bollen=False)      # kern
    for k in (1, -1):
        B.doos(P(13 * k, 0.5, 174.5), P(13, 22, 5), "blauw", rond=2.2 * s)    # schouderranden op de borst
    B.doos(P(0, 0.5, 149.2), P(35, 27.6, 4.0), "blauw", rond=1.8 * s)          # band onder de borst
    B.doos(P(0, 1, 141.5), P(27, 19, 23), "metaal", rond=4 * s)                # buik, van bekken tot borst
    for z in (138.5, 143, 147.5):
        B.doos(P(0, 1, z), P(30, 21, 2.6), "donker", rond=1.2 * s)           # ribbels
    B.doos(P(0, 0.5, 127.5), P(43, 23, 11), "blauw", rond=4.5 * s, taps=(0.86, 0.95))   # bekken
    B.doos(P(0, -10.6, 127.5), P(11, 3, 7), "oranje", rond=1.5 * s)            # gesp
    B.doos(P(0, 1, 179), P(14, 12, 5), "metaal", rond=2 * s)                 # kraag
    # ---- nek en hoofd ----
    B.buis(p["neck"] - P(0, 0, 2), p["head"] - P(0, 0, 1), 5.6 * s, 5.2 * s, "metaal")
    B.doos(P(0, 0.5, 204), P(34, 31, 31), "wit", rond=10 * s)                 # helm
    B.doos(P(0, -12.9, 202.5), P(27, 6, 11), "vizier", rond=3.4 * s)         # vizier
    for k in (1, -1):
        B.doos(P(6.4 * k, -15.8, 203.0), P(6.4, 1.4, 3.2), "led", rond=0.6 * s)   # oog-leds
        B.buis(P(15.2 * k, 1, 203.5), P(17.6 * k, 1, 203.5), 5.4 * s, 4.8 * s, "blauw", bollen=False)   # oren
        B.buis(P(17.4 * k, 1, 203.5), P(18.4 * k, 1, 203.5), 2.7 * s, 2.7 * s, "oranje", bollen=False)
    B.doos(P(0, 1.5, 218.2), P(5, 18, 4.4), "oranje", rond=2.0 * s)            # kam
    B.doos(P(0, -14.6, 211.2), P(9, 3, 2.4), "blauw", rond=1.0 * s)          # voorhoofd
    B.doos(P(0, -12.9, 193.6), P(14, 4, 3.2), "donker", rond=1.2 * s)        # mondrooster
    # ---- armen ----
    # Elk lid: een dikke antraciet buis (bij de gewrichten blijft alleen een smalle ring zichtbaar) met pantser dat
    # bijna tot het gewricht loopt. Ronde 2 (hoofdchat 23 nov ±20:35): stoer en stevig, geen schriele buis.
    for k in "lr":
        sx = 1 if k == "l" else -1
        sh, el, ha, h2 = p[f"{k}-shoulder"], p[f"{k}-elbow"], p[f"{k}-hand"], p[f"{k}-hand-2"]
        B.buis(sh, el, 9.0 * s, ELLEBOOG_R * s, "donker")
        B.schaal_langs(sh, el, 0.24, 0.80, 11.0 * s, 10.6 * s, "wit", rond=2.6 * s, ovaal=(1.0, 0.94))
        B.schaal_langs(sh, el, 0.30, 0.36, 11.3 * s, 11.3 * s, "blauw", rond=0.6 * s, ovaal=(1.0, 0.94))
        B.buis(el, ha, ELLEBOOG_R * s, 8.0 * s, "donker")
        B.schaal_langs(el, ha, 0.28, 1.0, 10.8 * s, 12.0 * s, "oranje", rond=2.8 * s, ovaal=(0.94, 1.0))
        B.schaal_langs(el, ha, 0.50, 0.58, 11.6 * s, 11.8 * s, "blauw", rond=0.6 * s, ovaal=(0.94, 1.0))
        hand(B, ha, h2, sx, s)
        # ---- benen ----
        hp, kn, an = p[f"{k}-upper-leg"], p[f"{k}-knee"], p[f"{k}-ankle"]
        B.buis(hp, kn, 11.0 * s, KNIE_R * s, "donker")
        B.schaal_langs(hp, kn, 0.24, 0.84, 13.8 * s, 12.8 * s, "wit", rond=3.0 * s, ovaal=(0.88, 1.0))
        B.schaal_langs(hp, kn, 0.70, 0.76, 13.1 * s, 13.0 * s, "blauw", rond=0.6 * s, ovaal=(0.88, 1.0))
        # kniestuk aan de voorkant (-y): de knie buigt naar achteren
        B.doos(kn + P(0, -10.6, -2.5), P(17, 6, 17), "oranje", rond=3.0 * s, draai=_richting(hp, an))
        B.buis(kn, an, KNIE_R * s, 9.6 * s, "donker")
        # scheen: pantser vanaf vlak onder de knie, overloopt in een stevige laars
        B.schaal_langs(kn, an, 0.20, 0.60, 12.8 * s, 13.4 * s, "wit", rond=2.8 * s, ovaal=(0.95, 1.0))
        B.schaal_langs(kn, an, 0.56, 1.04, 13.6 * s, 14.0 * s, "blauw", rond=2.8 * s, ovaal=(0.95, 1.0))
        B.schaal_langs(kn, an, 0.54, 0.60, 13.9 * s, 13.9 * s, "oranje", rond=0.6 * s, ovaal=(0.95, 1.0))
        B.doos(P(19.5 * sx, -5, 8.5), P(25, 40, 15), "blauw", rond=5.5 * s)          # voet
        B.doos(P(19.5 * sx, -5.5, 2.0), P(26.4, 41.5, 4.0), "donker", rond=1.6 * s)   # zool
        B.doos(P(19.5 * sx, -21, 8.5), P(22, 9, 9.5), "oranje", rond=3.8 * s)         # neus
    return B.bm, namen


def kleur_vormen(bron_me, doel, diep=0.25, herstel=False):
    """Kleur per vlak van de gesloten mesh: de vorm waar het vlak (een fractie naar binnen) in zit, en zitten er meer
    vormen, de laatst gebouwde (details liggen over de basis: kern over borstplaat over borstkas). Strakker dan het
    dichtstbijzijnde vlak (FL.kleur_terug), dat bij een uitstekende plaat soms de borstkas eronder koos (witte
    snippers op de randen, studio-2 eerste run). Buiten elke vorm (vulhoekjes van de remesh): dichtstbijzijnde vlak.
    herstel=True: voor een deel na Figure from rig. Alleen vlakken met een toy_-materiaal, de materialen van het deel
    blijven staan (kogel, kom en scharnier houden hun kleur van de add-on)."""
    from mathutils.bvhtree import BVHTree
    vorm = [a.value for a in bron_me.attributes["vorm"].data]
    per = {}
    for poly, v in zip(bron_me.polygons, vorm):
        per.setdefault(v, []).append(poly)
    cel = 8.0
    rooster, vormen = {}, {}
    for v, polys in per.items():
        idx = sorted({i for p in polys for i in p.vertices})
        nieuw = {i: k for k, i in enumerate(idx)}
        co = [bron_me.vertices[i].co.copy() for i in idx]
        bvh = BVHTree.FromPolygons(co, [tuple(nieuw[i] for i in p.vertices) for p in polys])
        lo = Vector((min(c.x for c in co), min(c.y for c in co), min(c.z for c in co)))
        hi = Vector((max(c.x for c in co), max(c.y for c in co), max(c.z for c in co)))
        vormen[v] = (bvh, lo, hi, polys[0].material_index)
        for gx in range(int(math.floor(lo.x / cel)), int(math.floor(hi.x / cel)) + 1):
            for gy in range(int(math.floor(lo.y / cel)), int(math.floor(hi.y / cel)) + 1):
                for gz in range(int(math.floor(lo.z / cel)), int(math.floor(hi.z / cel)) + 1):
                    rooster.setdefault((gx, gy, gz), []).append(v)
    alles = BVHTree.FromPolygons([v.co for v in bron_me.vertices], [tuple(p.vertices) for p in bron_me.polygons])
    mats = [p.material_index for p in bron_me.polygons]
    if herstel:
        slot = {m.name: i for i, m in enumerate(doel.data.materials) if m is not None}
        naar = [slot.get(m.name, -1) for m in bron_me.materials]
        toy = {i for i, m in enumerate(doel.data.materials) if m is not None and m.name.startswith("toy_")}
    else:
        doel.data.materials.clear()
        for m in bron_me.materials:
            doel.data.materials.append(m)
        naar = list(range(len(bron_me.materials)))
        toy = None
    mw = doel.matrix_world
    buiten = 0
    binnen_i, huid_bvh = None, None
    if herstel:   # vlakken die niet op de oude buitenkant liggen (kogel, kom, snede) worden antraciet
        binnen_i = next((i for i, m in enumerate(doel.data.materials) if m is not None and m.name == "toy_donker"), None)
        huid = bpy.data.meshes.get(HUID)
        if huid is not None:
            huid_bvh = BVHTree.FromPolygons([v.co for v in huid.vertices], [tuple(p.vertices) for p in huid.polygons])
    for f in doel.data.polygons:
        if toy is not None and f.material_index not in toy:
            continue
        if binnen_i is not None:
            if huid_bvh is not None:
                _l, _n, _i, d = huid_bvh.find_nearest(mw @ f.center)
                grens = 0.05
            else:
                _l, _n, _i, d = alles.find_nearest(mw @ f.center)
                grens = 1.8
            if d is None or d > grens:
                f.material_index = binnen_i
                continue
        q = mw @ (f.center - f.normal * diep)
        beste = None
        for v in rooster.get((int(math.floor(q.x / cel)), int(math.floor(q.y / cel)), int(math.floor(q.z / cel))), ()):
            bvh, lo, hi, mi = vormen[v]
            if beste is not None and v < beste:
                continue
            if not (lo.x <= q.x <= hi.x and lo.y <= q.y <= hi.y and lo.z <= q.z <= hi.z):
                continue
            loc, nor, _i, _d = bvh.find_nearest(q)
            if loc is not None and (q - loc).dot(nor) < 0:
                beste = v
        if beste is not None:
            mi = vormen[beste][3]
        else:
            buiten += 1
            _l, _n, i, _d = alles.find_nearest(mw @ f.center)
            mi = mats[i] if i is not None else 0
        if naar[mi] >= 0:
            f.material_index = naar[mi]
        f.use_smooth = True
    doel.data.update()
    FL.log(f"kleuren per vorm: {len(doel.data.polygons)} vlakken, {buiten} buiten elke vorm")


VORMEN = "cj_robot_vormen"
HUID = "cj_robot_huid"     # de gesloten buitenkant voor Figure from rig, om nieuwe vlakken van de add-on te herkennen


def _grensvlakken(bm, toy):
    """Vlakken met een toy-kleur die aan een vlak met een andere toy-kleur grenzen."""
    uit = set()
    for e in bm.edges:
        fs = e.link_faces
        if len(fs) == 2 and fs[0].material_index != fs[1].material_index and \
                fs[0].material_index in toy and fs[1].material_index in toy:
            uit.update(fs)
    return uit


def kleur_herstel(delen, fijn=2):
    """Na Figure from rig, alleen voor renders: de add-on zet de kleuren van de delen na elke snede terug per
    dichtstbijzijnd vlak, en dan schuiven kleine details (kern op de borst, randen van platen) een beetje (GEZIEN 23 nov:
    na de schouders werd een deel van de antraciet ring rond de kern oranje en lichtblauw). Hier krijgt elk gewoon vlak
    weer de kleur van zijn vorm. Doe dit in rusthouding (voor het poseren), zoals S.plastic.
    fijn: zo vaak worden de vlakken langs een kleurgrens in vieren gedeeld en opnieuw gekleurd (ronde 2): de grens
    volgt dan de vorm op 0,5 / 2^fijn mm in plaats van de trapjes van de voxels (0,5 mm). De vorm verandert niet,
    de nieuwe punten liggen in de oude vlakken."""
    bron = bpy.data.meshes.get(VORMEN)
    if bron is None:
        return
    for o in delen:
        mats = list(o.data.materials)
        leeg = {i for i, m in enumerate(mats) if m is None}
        donker = next((i for i, m in enumerate(mats) if m is not None and m.name == "toy_donker"), None)
        if leeg and donker is not None:   # vlakken zonder materiaal (naad van de add-on) renderen anders wit
            for f in o.data.polygons:
                if f.material_index in leeg:
                    f.material_index = donker
        kleur_vormen(bron, o, herstel=True)
        toy = {i for i, m in enumerate(o.data.materials) if m is not None and m.name.startswith("toy_")}
        for _ in range(fijn):
            bm = bmesh.new()
            bm.from_mesh(o.data)
            grens = _grensvlakken(bm, toy)
            if not grens:
                bm.free()
                break
            randen = list({e for f in grens for e in f.edges})
            bmesh.ops.subdivide_edges(bm, edges=randen, cuts=1, use_grid_fill=True)
            bm.to_mesh(o.data)
            bm.free()
            kleur_vormen(bron, o, herstel=True)


# ---------- pose en uit elkaar, voor renders (ronde 2) ----------
# Heldenpose: breed staan, linkervuist omhoog, rechtervuist klaar op heuphoogte, kin omhoog. Kogels: (as in wereld, graden), binnen het bereik dat de
# add-on meldt (schouders en heupen ±30, nek ±20; draaien om de lengteas mag altijd). Scharnieren: graden buigen.
HELD = {
    "Left hip": [((0, 1, 0), -9.0)], "Right hip": [((0, 1, 0), 9.0)],
    "Left knee": 6.0, "Right knee": 6.0,
    "Left shoulder": [((1, 0, 0), -28.0), ((0, 1, 0), 6.0)],
    "Left elbow": 125.0,
    "Right shoulder": [((1, 0, 0), 14.0), ((0, 1, 0), -6.0)],
    "Right elbow": 95.0,
    "Neck": [((0, 0, 1), -14.0), ((1, 0, 0), -6.0)],
}
KETEN = {"Neck": None, "Left shoulder": None, "Right shoulder": None, "Left hip": None, "Right hip": None,
         "Left elbow": "Left shoulder", "Right elbow": "Right shoulder", "Left knee": "Left hip", "Right knee": "Right hip"}


def _deel_b(naam):
    for o in bpy.context.scene.objects:
        if o.type == "MESH" and o.get("cj_naam") == naam and o.get("cj_deel") == "B":
            return o
    return None


def _deel(naam, letter):
    """Zichtbaar deel A of B van een gewricht, anders None."""
    for o in bpy.context.scene.objects:
        if o.type == "MESH" and o.get("cj_naam") == naam and o.get("cj_deel") == letter and o.visible_get():
            return o
    return None


# regisseur-62 (More bones, ankles too): het onderbeen (deel B van de knie) is daarna nog eens gesneden bij de enkel.
# Dan is het oude onderbeen verborgen; het zichtbare onderbeen is deel A van de enkel en de voet deel B. Die volgen de knie.
ENKEL = {"Left knee": "Left ankle", "Right knee": "Right ankle"}


def poseer(delen, pose=None, uit=0.0, scharnier=None):
    """Zet de delen in een pose en/of uit elkaar, als vaste lichamen in een keten (romp, dan schouder en elleboog,
    heup en knie, nek). Kogels draaien om hun kogelmidden (cj_centrum). Scharnieren: `scharnier(naam, graden)` buigt
    met de schuif van de add-on en hier wordt die draaiing overgenomen (wereldmatrix van deel B voor en na), daarna
    staat de schuif weer op 0. uit: elk deel B schuift zo veel mm langs de as van zijn gewricht (cj_as), bovenop het
    deel waar het aan zit; zo zie je in één tel hoe hij in elkaar zit (de knop van de add-on schuift 1,5 keer de
    kogel, ±12 mm). Alle delta's van de add-on gaan eerst op 0. Daarna staat het laagste punt op z = 0.
    Geeft de gebruikte graden per gewricht."""
    from mathutils import Matrix, Quaternion
    pose = pose or {}
    for o in delen:
        o.delta_location = (0, 0, 0)
        o.delta_rotation_euler = (0, 0, 0)
        o.delta_rotation_quaternion = (1, 0, 0, 0)
    bpy.context.view_layer.update()
    rust = {}
    for o in delen:   # rusthouding één keer onthouden (anders stapelen pose en uit elkaar op elkaar)
        if "cj_rust" not in o:
            o["cj_rust"] = [x for rij in o.matrix_world for x in rij]
        v = list(o["cj_rust"])
        rust[o.name] = Matrix([v[0:4], v[4:8], v[8:12], v[12:16]])
        o.matrix_world = rust[o.name]
    bpy.context.view_layer.update()
    lokaal, gebruikt = {}, {}
    for naam, ouder in KETEN.items():
        b = _deel_b(naam)
        if b is None:
            continue
        m = Matrix.Identity(4)
        waarde = pose.get(naam)
        if b.get("cj_soort") == "KOGEL" and waarde:
            c = Vector(b["cj_centrum"])
            q = Quaternion()
            for as_, g in waarde:
                q = Quaternion(Vector(as_).normalized(), math.radians(g)) @ q
            m = Matrix.Translation(c) @ q.to_matrix().to_4x4() @ Matrix.Translation(-c)
            gebruikt[naam] = round(math.degrees(q.angle), 1)
        elif b.get("cj_soort") == "SCHARNIER" and waarde and scharnier is not None:
            voor = b.matrix_world.copy()
            scharnier(naam, waarde)
            bpy.context.view_layer.update()
            m = b.matrix_world @ voor.inverted()
            gebruikt[naam] = round(float(b.get("cj_pose_graden", waarde)), 1)
            scharnier(naam, 0.0)
            b.delta_location = (0, 0, 0)
            b.delta_rotation_euler = (0, 0, 0)
            b.delta_rotation_quaternion = (1, 0, 0, 0)
            bpy.context.view_layer.update()
        if uit and "cj_as" in b:
            m = Matrix.Translation(Vector(b["cj_as"]).normalized() * uit) @ m
        lokaal[naam] = (b, ouder, m)
    # regisseur-62 r2 (Daan #831 M1): de enkel zelf buigen. Deel B van de enkel is de voet, die hangt aan de knie.
    # Alleen als de pose een enkel noemt; zonder enkel in de pose verandert er niets aan oude opnames.
    for knie, enkel in ENKEL.items():
        waarde = pose.get(enkel)
        voet = _deel(enkel, "B")
        if not waarde or voet is None or knie not in lokaal or scharnier is None:
            continue
        voor = voet.matrix_world.copy()
        scharnier(enkel, waarde)
        bpy.context.view_layer.update()
        m = voet.matrix_world @ voor.inverted()
        gebruikt[enkel] = round(float(voet.get("cj_pose_graden", waarde)), 1)
        scharnier(enkel, 0.0)
        voet.delta_location = (0, 0, 0)
        voet.delta_rotation_euler = (0, 0, 0)
        voet.delta_rotation_quaternion = (1, 0, 0, 0)
        bpy.context.view_layer.update()
        lokaal[enkel] = (voet, knie, m)
    wereld = {}

    def w(naam):
        if naam not in wereld:
            b, ouder, m = lokaal[naam]
            wereld[naam] = (w(ouder) if ouder in lokaal else Matrix.Identity(4)) @ m
        return wereld[naam]
    for naam, (b, _o, _m) in lokaal.items():
        if b.name in rust:
            b.matrix_world = w(naam) @ rust[b.name]
        enkel = ENKEL.get(naam)
        if enkel and b.name not in rust:   # regisseur-62: onderbeen en voet hangen aan de knie
            for letter in ("A", "B"):
                if letter == "B" and enkel in lokaal:   # de voet staat al goed via de eigen enkel (zie boven)
                    continue
                d = _deel(enkel, letter)
                if d is not None and d.name in rust:
                    d.matrix_world = w(naam) @ rust[d.name]
    bpy.context.view_layer.update()
    laag = min((o.matrix_world @ v.co).z for o in delen for v in o.data.vertices)
    for o in delen:
        o.matrix_world = Matrix.Translation((0, 0, -laag)) @ o.matrix_world
    bpy.context.view_layer.update()
    return gebruikt


def laad_robot(hoogte_mm=220.0, stijl=None, methode=None, voxel_mm=0.5):
    """Bouwt de robot, maakt er één gesloten mesh van en hangt de rig eraan. Geeft (rig, figuur, punten).
    methode "voxel" (standaard): Make watertight van de add-on
    (voxel-remesh, kleuren terug per vlak). "boolean": echte vereniging van de vormen, strakker, maar daarop gaf
    Figure from rig maar 4 gewrichten (proef 23 nov: "parts overlap"). Knop: CJ_ROBOT_MESH."""
    methode = methode or os.environ.get("CJ_ROBOT_MESH", "voxel")
    stijl = dict(STIJL, **(stijl or {}))
    voxel_mm = float(os.environ.get("CJ_VOXEL", voxel_mm))
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    f = hoogte_mm / 220.0
    p = punten(hoogte_mm)
    bm, namen = bouw_vormen(p, f)
    me = bpy.data.meshes.new("Figuur")
    bm.to_mesh(me)
    bm.free()
    for n in namen:
        m = FL.toy_mat(n, stijl[n])
        if n in METAAL:
            m["cj_metaal"] = 1
        if n in LICHT:
            m["cj_licht"] = 1
        me.materials.append(m)
    fig = bpy.data.objects.new("Figuur", me)
    bpy.context.scene.collection.objects.link(fig)
    FL.log(f"robot: {len(me.vertices)} punten voor de remesh, maat {tuple(round(d, 1) for d in fig.dimensions)}")
    if methode == "boolean":
        # Alle vormen samen tot één gesloten huid met een echte vereniging (Boolean, Exact, zelfdoorsnijding): strakke
        # randen en kleurgrenzen precies op de vorm, geen trapjes zoals na een voxel-remesh. ±20 s.
        leeg = bpy.data.collections.new("cj_robot_leeg")
        mod = fig.modifiers.new("vereniging", "BOOLEAN")
        mod.operation, mod.operand_type, mod.collection, mod.solver = "UNION", "COLLECTION", leeg, "EXACT"
        mod.use_self = True
        FL.actief(fig)
        bpy.ops.object.modifier_apply(modifier="vereniging")
        bpy.data.collections.remove(leeg)
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
        st = FL.mesh_staat(fig)
        if st["open_randen"] or st["stukken"] != 1:
            FL.log(f"vereniging niet gesloten ({st}), terug naar voxel-remesh")
            methode = "voxel"
    if methode != "boolean":
        bron_me = fig.data.copy()
        bron_mw = fig.matrix_world.copy()
        bpy.context.scene.click_joints.voxel_mm = voxel_mm
        FL.actief(fig)
        bpy.ops.click_joints.maak_gesloten()
        nieuw = bpy.context.view_layer.objects.active
        if nieuw is not fig:
            bpy.data.objects.remove(fig)
            fig = nieuw
        kleur_vormen(bron_me, fig)
        bron_me.name = VORMEN
        bron_me.use_fake_user = True   # voor kleur_herstel na Figure from rig
        huid = fig.data.copy()
        huid.name = HUID
        huid.use_fake_user = True
    fig.name = fig.data.name = "Figuur"
    FL.log(f"robot na {methode}: {len(fig.data.vertices)} punten, {FL.mesh_staat(fig)}")
    M = FL._mens_module(hoogte_mm)
    arm = M["maak_rig"](rig_punten(p, f))
    arm.data.display_type = "STICK"
    fig.modifiers.new("Armature", "ARMATURE").object = arm
    return arm, fig, p
