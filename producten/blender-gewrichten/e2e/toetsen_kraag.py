"""Toetsen kraag-naad (14 dec, na de eerste klantprint: de nek van D brak, vrije steel ±14 mm).

Ontwerp (maat.KRAAG_WAND_MM): kleine bol om de kom, daarbuiten een kegelvormige spleet met de top in het kogelmidden.
Op een lid dat veel breder is dan de kogel (rond 24 mm, en een platte nek 16 x 32 mm zoals de nek van D met haar):
- twee gesloten delen (elke rand twee vlakken), de spleet echt open: geen punt van A of B in de kegelvormige spleet;
- kraaghoek = grens + 3 graden en minstens 20 + 3, verdeeld over de kegel van A en die van B;
- rand van deel A (kleine bol tot de huid, net onder de kegel van A) in de mesh gemeten minstens 1,5 mm (hoofdchat
  14 dec: bij een platte nek was die 0,5 tot 0,9 mm);
- vrije steel in de mesh gemeten (van de kogel tot het lijf van A) korter dan 8 mm, of de nek bij de kogel 6,5 mm of
  meer; gelijk aan cj_vrije_steel_mm (0,3 mm);
- wand van deel B rond de kom in de mesh gemeten (stralen vanuit het kogelmidden net onder en boven de evenaar):
  1,5 mm of meer, en de passing Good fit;
- opening 0,97 tot 0,995 keer de kogel, in de mesh gemeten zoals hulp.toets_opening (stralen vanaf de as rond de
  klikrand). Niet hulp.toets_opening zelf: die meet de nek op 1,05 tot 1,35 keer de kogelstraal onder het midden, en
  met de korte steel ligt daar al het lijf van A (zie toets "vrije steel");
- draaien: hele delen, deel B 20 graden om het kogelmidden in 8 richtingen, geen botsing (BVH-overlap);
  alleen de kraag (vlakken buiten de kleine bol): tot de kraaghoek min 1 graad geen botsing, en 2 graden voorbij de
  kraaghoek wel (zo weten we dat de toets kan falen);
- met de instelling uit (kraag False): geen kraag (cj_kraag_r -1), een langere vrije steel dan met kraag en een steel
  die niet dikker is dan met kraag (maat.beste_maat kiest met de kraag de dikste steel met Good fit);
- afstand (keuring 14 dec, moet 4): maat.te_dicht en, in de Pro-zip, betaald/afstand.py rekenen de spleet zijwaarts
  tot kraag_r. Een gewricht in de spleet van een ander, of met zijn eigen spleet over het andere, heet te dicht; ver
  langs de as aan de komkant (zoals de elleboog bij de schouder) niet. Rekentoets zonder snede."""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

import figuren
from hulp import addon, delen, log, meting, stap, u, weg


def plat_lid(naam, ry, rz, lengte=60.0, n=128):
    """Lid langs X met een elliptische doorsnede (halve assen ry, rz)."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=1.0, radius2=1.0, depth=lengte)
    bm.transform(Matrix.Rotation(math.pi / 2, 4, "Y"))
    for v in bm.verts:
        v.co.y *= ry
        v.co.z *= rz
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def punten(ob):
    m = addon("uit_elkaar").echte_matrix(ob)
    return [m @ v.co for v in ob.data.vertices]


def bvh_van(co, ob, houd=None):
    """houd: functie (midden van het vlak) -> bool; alleen die vlakken."""
    vlakken = [list(p.vertices) for p in ob.data.polygons
               if houd is None or houd(sum((co[i] for i in p.vertices), Vector()) / len(p.vertices))]
    return BVHTree.FromPolygons(co, vlakken) if vlakken else None


def richtingen(as_, n=8):
    e1 = as_.orthogonal().normalized()
    return [Matrix.Rotation(2 * math.pi * k / n, 3, as_) @ e1 for k in range(n)]


def botst(a, b, c, as_, hoek, buiten=None):
    """Raakt deel B (om c gedraaid over hoek graden, per richting) deel A? Met buiten: alleen vlakken waarvan het midden
    verder dan buiten van c ligt (de kegelvlakken lopen van de kleine bol tot de huid, dus niet "elk punt": dan viel
    bij de platte nek de hele kraag weg en botste 2 graden voorbij de kraaghoek niets meer). Geeft de lijst
    richtingen (index) met overlap."""
    pa, pb = punten(a), punten(b)
    houd = (lambda m: (m - c).length > buiten) if buiten else None
    bvh_a = bvh_van(pa, a, houd)
    raak = []
    for k, d in enumerate(richtingen(as_)):
        rot = Matrix.Rotation(math.radians(hoek), 3, as_.cross(d))
        gedraaid = [c + rot @ (p - c) for p in pb]
        houd_b = (lambda m, rot=rot: (m - c).length > buiten) if buiten else None
        bvh_b = bvh_van(gedraaid, b, houd_b)
        if bvh_a is not None and bvh_b is not None and bvh_a.overlap(bvh_b):
            raak.append(k)
    return raak


def vrije_steel(a, c, as_, r, n):
    """Vrije steel in mm, gemeten: vanaf de onderkant van de kogel langs de as omlaag (stap 0,05 mm) tot de stralen
    loodrecht op de as (8 richtingen) verder dan 2 keer de steelstraal komen: daar begint het lijf van A."""
    bvh = bvh_van(punten(a), a)
    start = math.sqrt(max(r * r - n * n, 0.0))
    h, stap_h = start, 0.05 * u()
    while h < start + 40 * u():
        o = c - as_ * h
        afst = []
        for d in richtingen(as_):
            hit = bvh.ray_cast(o, d)
            afst.append(hit[3] if hit[0] is not None else math.inf)
        if min(afst) > 2.0 * n:
            return (h - start) / u()
        h += stap_h
    return math.inf


def wand_b(b, c, as_, rk):
    """Kleinste dikte van deel B rond de kom, gemeten: stralen vanuit het kogelmidden op 5 graden onder en 30 graden
    boven de evenaar (8 richtingen): eerste treffer is de kom (r + s), dan door B tot de buitenkant."""
    bvh = bvh_van(punten(b), b)
    dikste = []
    for hoogte in (-5.0, 30.0):
        for d in richtingen(as_):
            r = (d * math.cos(math.radians(hoogte)) + as_ * math.sin(math.radians(hoogte))).normalized()
            hit = bvh.ray_cast(c, r)
            if hit[0] is None or abs(hit[3] - rk) > 0.05 * rk:
                return -1.0
            uit = bvh.ray_cast(c + r * (hit[3] + 1e-4 * u()), r)
            if uit[0] is None:
                return -1.0
            dikste.append(uit[3] + 1e-4 * u())
    return min(dikste) / u()


def klikopening(b, c, as_, r, a):
    """Nauwste opening van deel B rond de klikrand in keer de kogeldiameter: stralen vanaf de as op 8 hoogtes van
    0,2r onder tot 0,15r boven de klikrand, 32 richtingen (zoals hulp.toets_opening)."""
    bvh = bvh_van(punten(b), b)
    lip = a["cj_lip_d"] / r
    klik = a.get("cj_klik_d", -1.0) / r if a.get("cj_klik_d", -1.0) > 0 else lip
    z0, z1 = -max(lip, klik) - 0.2, -min(lip, klik) + 0.15
    kleinste = math.inf
    for i in range(8):
        o = c + as_ * (r * (z0 + (z1 - z0) * (i + 0.5) / 8))
        for d in richtingen(as_, 32):
            hit = bvh.ray_cast(o, d)
            if hit[0] is not None:
                kleinste = min(kleinste, hit[3])
    return kleinste / r


def spleet_leeg(a, b, c, as_):
    """Geen punt van A boven en geen punt van B onder zijn kegel, buiten de kleine bol en binnen kraag_r.
    Geeft (aantal punten van A, aantal van B) in de spleet."""
    naad, s = a["cj_naad_r"], a["cj_speling_mm"] * u()
    R = a["cj_kraag_r"]
    ta, tb = math.tan(math.radians(a["cj_kraag_a_graden"])), math.tan(math.radians(a["cj_kraag_b_graden"]))
    eps = 1e-3 * u()

    def tel(pts, rand, is_a):
        n = 0
        for p in pts:
            rel = p - c
            h = rel.dot(as_)
            rho = (rel - as_ * h).length
            # 0,99 R: de draaivorm is een veelhoek (64 stappen), de rand bij kraag_r ligt op een koorde
            fout = h > -rho * ta + eps if is_a else h < rho * tb - eps  # A boven zijn kegel, B onder de zijne
            if rel.length > rand + eps and rho < 0.99 * R and fout:
                n += 1
        return n
    return tel(punten(a), naad + s / 2, True), tel(punten(b), naad - s / 2, False)


def rand_a(a, c, as_):
    """Dikte van de rand van deel A, gemeten: stralen vanuit het kogelmidden 0,5 graad onder de kegel van A
    (16 richtingen): eerst de holte (kleine bol), dan door A tot de huid."""
    bvh = bvh_van(punten(a), a)
    f = math.radians(a["cj_kraag_a_graden"] + 0.5)
    ra = a["cj_naad_r"] + a["cj_speling_mm"] * u() / 2
    dun = math.inf
    for d in richtingen(as_, 16):
        r = (d * math.cos(f) - as_ * math.sin(f)).normalized()
        hit = bvh.ray_cast(c + r * (ra - 0.05 * u()), r)
        if hit[0] is None:
            return -1.0
        uit = bvh.ray_cast(hit[0] + r * 1e-4 * u(), r)
        if uit[0] is None:
            return -1.0
        dun = min(dun, uit[3] + 1e-4 * u())
    return dun / u()


def een(label, ob, kraag=True):
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.soort, inst.as_bron, inst.kogel_auto = 0.2, "KOGEL", "CURSOR", True
    inst.uit_elkaar, inst.kraag = False, kraag
    figuren.zet_cursor((0, 0, 0), (1, 0, 0))
    figuren.maak_actief(ob)
    bpy.ops.click_joints.plaats()
    lijst = delen()
    # Geen hulp.gesloten_delen: de ring-toets daarin eist vlakken van B binnen 2,9 mm van de cursor, en bij een kogel
    # van 9,5 tot 14,5 mm ligt deel B daar niet (ook niet zonder kraag, GEZIEN 14 dec in 5.3.0).
    stap(f"{label}: precies twee delen (gevonden {len(lijst)})", len(lijst) == 2)
    for d in lijst:
        fout, vol = meting(d)
        log(f"{label}: deel {d.name} foute_randen={fout} volume={vol:.2f}mm3")
        stap(f"{label}: {d.name} gesloten (elke rand twee vlakken)", fout == 0 and vol > 0)
    if len(lijst) != 2:
        return lijst, None
    a = next(d for d in lijst if d["cj_deel"] == "A")
    b = next(d for d in lijst if d["cj_deel"] == "B")
    c, as_ = Vector(a["cj_centrum"]), Vector(a["cj_as"]).normalized()
    r, n, s = a["cj_kogel_r"], a["cj_nek_r"], a["cj_speling_mm"] * u()
    vrij = vrije_steel(a, c, as_, r, n)
    log(f"KRAAG {label}: kogel={2 * r / u():.2f}mm nek={2 * n / u():.2f}mm stand={a['cj_hoek']} "
        f"grens={a['cj_grens_graden']} naad_r={a['cj_naad_r'] / u():.2f}mm kraag_r={a.get('cj_kraag_r', -1) / u():.2f}mm "
        f"kraag_graden={a.get('cj_kraag_graden')} A/B={a.get('cj_kraag_a_graden')}/{a.get('cj_kraag_b_graden')} "
        f"rand_A={a.get('cj_kraag_rand_mm')}mm vrije_steel gemeten={vrij:.2f}mm rekensom={a.get('cj_vrije_steel_mm')}mm "
        f"wand={a.get('cj_wand_mm')}mm passing={a.get('cj_passing')}")
    return lijst, (a, b, c, as_, r, n, s, vrij)


def toets_kraag(label, lijst, m):
    a, b, c, as_, r, n, s, vrij = m
    stap(f"{label}: kraag gekozen (cj_kraag_r > 0)", a.get("cj_kraag_r", -1.0) > 0)
    if a.get("cj_kraag_r", -1.0) <= 0:
        return
    kg = a["cj_kraag_graden"]
    stap(f"{label}: kraaghoek {kg} = grens {a['cj_grens_graden']} + 3 en minstens 23",
         abs(kg - (a["cj_grens_graden"] + 3.0)) < 0.02 and kg >= 23.0 - 1e-6)
    ka, kb = a["cj_kraag_a_graden"], a["cj_kraag_b_graden"]
    stap(f"{label}: kegel A {ka} + kegel B {kb} = kraaghoek, B nooit onder het vlak", kb >= -1e-9 and abs(ka + kb - kg) < 0.01)
    ra = rand_a(a, c, as_)
    stap(f"{label}: rand van deel A gemeten {ra:.2f} mm, minstens 1,5 (add-on {a.get('cj_kraag_rand_mm')})", ra >= 1.5)
    in_a, in_b = spleet_leeg(a, b, c, as_)
    stap(f"{label}: spleet open (punten van A {in_a}, van B {in_b} in de spleet)", in_a == 0 and in_b == 0)
    nek_mm = 2 * n / u()
    stap(f"{label}: vrije steel {vrij:.2f} mm korter dan 8 mm of nek {nek_mm:.2f} mm minstens 6,5",
         vrij < 8.0 or nek_mm >= 6.5)
    stap(f"{label}: vrije steel gemeten {vrij:.2f} mm gelijk aan de rekensom {a.get('cj_vrije_steel_mm')} (0,3 mm)",
         abs(vrij - float(a.get("cj_vrije_steel_mm", -99))) <= 0.3)
    w = wand_b(b, c, as_, r + s)
    stap(f"{label}: wand van B rond de kom gemeten {w:.2f} mm, minstens 1,5", w >= 1.5)
    stap(f"{label}: passing Good fit (wand {a.get('cj_wand_mm')} mm)", a.get("cj_passing") == "groen"
         and float(a.get("cj_wand_mm", 0)) >= 1.5)
    opening = klikopening(b, c, as_, r, a)
    stap(f"{label}: opening {opening:.3f} x kogel, tussen 0,97 en 0,995", 0.97 <= opening <= 0.995)
    raak = botst(a, b, c, as_, 20.0)
    stap(f"{label}: hele delen 20 graden gedraaid in 8 richtingen zonder botsing (raak: {raak})", not raak)
    buiten = a["cj_naad_r"] + s
    raak = botst(a, b, c, as_, kg - 1.0, buiten)
    stap(f"{label}: kraag tot {kg - 1.0:.1f} graden vrij (raak: {raak})", not raak)
    raak = botst(a, b, c, as_, kg + 2.0, buiten)
    stap(f"{label}: kraag 2 graden voorbij de kraaghoek botst wel (de toets kan falen; raak: {raak})", bool(raak))


def toets_afstand():
    """Rekentoets: twee gewrichten in elkaars spleet. Oud gewricht in de oorsprong, as +X (komkant +X), kogel 11 mm,
    kraag_r 16,8 mm, kegels 20,75 en 2,75 graden (zoals de schouder van D, meetrun 49401149880)."""
    maat_m, ee = addon("maat"), u()
    s = 0.2 * ee
    oud = {"cj_centrum": [0.0, 0.0, 0.0], "cj_as": [1.0, 0.0, 0.0], "cj_soort": "KOGEL", "cj_kogel_r": 5.5 * ee,
           "cj_speling_mm": 0.2, "cj_naad_r": 7.8 * ee, "cj_kraag_r": 16.8 * ee, "cj_kraag_a_graden": 20.75,
           "cj_kraag_b_graden": 2.75}
    klein = {"r": 3.0 * ee, "s": s, "naad_r": 6.0 * ee}
    # 1. klein gewricht 16 mm opzij, 0,3 mm aan de komkant: in de spleet (die is daar 0,77 mm hoog). Voor deze
    # reparatie: komkant alleen r + s, nodig 5,7 + 7,2 = 12,9 mm, 16 mm leek ver genoeg.
    n1 = maat_m.te_dicht(oud, Vector((0.3 * ee, 16.0 * ee, 0.0)), Vector((0, 1, 0)), klein, ee)
    stap(f"afstand: gewricht in de spleet van een kraag heet te dicht (nodig {n1} mm)", n1 is not None and n1 > 16)
    # 2. 26 mm langs de as aan de komkant (elleboog bij de schouder, afstand.py): ver genoeg
    n2 = maat_m.te_dicht(oud, Vector((26.0 * ee, 0.0, 0.0)), Vector((1, 0, 0)), klein, ee)
    stap(f"afstand: 26 mm langs de as aan de komkant niet te dicht (nodig {n2})", n2 is None)
    # 3. nieuw gewricht met kraag 20 mm van een oud zonder kraag, aan de snijvlakkant van het oude: de nieuwe spleet
    # reikt 16,8 mm opzij; met naad_r (7,8) leek 17,4 mm genoeg
    oud2 = {"cj_centrum": [0.0, 0.0, 0.0], "cj_as": [1.0, 0.0, 0.0], "cj_soort": "KOGEL", "cj_kogel_r": 3.0 * ee,
            "cj_speling_mm": 0.2, "cj_naad_r": 7.0 * ee}
    groot = {"r": 5.5 * ee, "s": s, "naad_r": 7.8 * ee, "kraag_r": 16.8 * ee, "kraag_a_graden": 20.75,
             "kraag_b_graden": 2.75}
    n3 = maat_m.te_dicht(oud2, Vector((-20.0 * ee, 0.0, 0.0)), Vector((0, 1, 0)), groot, ee)
    stap(f"afstand: eigen spleet tot kraag_r telt mee (nodig {n3} mm, 20 mm is te dicht)", n3 is not None and n3 > 20)
    try:
        afst = addon("betaald.afstand")
    except ImportError:
        log("afstand: betaald/afstand.py niet in deze zip (gratis), alleen de kern getoetst")
        return
    # 4. scharnier (reik 4 mm) 16 mm opzij aan de komkant van de kraag: te dicht; 26 mm langs de as niet
    _c, reik4 = afst.kogel_van(oud, ee, Vector((0.3 * ee, 16.0 * ee, 0.0)))
    stap(f"afstand (Pro): scharnier in de spleet, kogelreik {reik4 / ee:.2f} mm + 4 > 16 mm", reik4 + 4 * ee > 16 * ee)
    _c, reik5 = afst.kogel_van(oud, ee, Vector((26.0 * ee, 0.0, 0.0)))
    stap(f"afstand (Pro): scharnier 26 mm langs de as, kogelreik {reik5 / ee:.2f} mm + 4 < 26 mm", reik5 + 4 * ee < 26 * ee)
    _c, reik6 = afst.kogel_van(oud, ee, Vector((-20.0 * ee, 0.0, 0.0)))
    stap(f"afstand (Pro): snijvlakkant reikt tot kraag_r + 0,4 r ({reik6 / ee:.2f} mm)",
         abs(reik6 / ee - (16.8 + 0.4 * 5.5)) < 1e-6)


def alles():
    figuren.mm_scene()
    toets_afstand()
    inst = bpy.context.scene.click_joints
    oud = (inst.uit_elkaar, inst.kraag, inst.kogel_auto)
    try:
        for label, maak in (("kraag rond 24 mm", lambda: figuren.staaf("kraag_rond", 12.0, 60.0)),
                            ("kraag platte nek 16 x 32 mm", lambda: plat_lid("kraag_nek", 16.0, 8.0))):
            ob = maak()
            lijst, m = een(label, ob)
            vrij_aan = m[-1] if m else None
            nek_aan = 2 * m[5] / u() if m else None
            if m:
                toets_kraag(label, lijst, m)
            weg(lijst)
            ob2 = maak()
            lijst, m = een(label + " (kraag uit)", ob2, kraag=False)
            if m:
                stap(f"{label}: kraag uit geeft de bolnaad (cj_kraag_r -1)", m[0].get("cj_kraag_r", -1.0) < 0)
                if vrij_aan is not None:
                    stap(f"{label}: vrije steel met kraag {vrij_aan:.2f} mm korter dan zonder {m[-1]:.2f} mm",
                         vrij_aan < m[-1])
                    # meetrun 14 dec (run 49385273920): met de kraag koos de nek van D eerst een dunnere steel
                    stap(f"{label}: steel met kraag {nek_aan:.2f} mm niet dunner dan zonder {2 * m[5] / u():.2f} mm",
                         nek_aan >= 2 * m[5] / u() - 1e-3)
            weg(lijst)
            for o in (ob, ob2):
                me = o.data
                bpy.data.objects.remove(o)
                if me.users == 0:
                    bpy.data.meshes.remove(me)
    finally:
        inst.uit_elkaar, inst.kraag, inst.kogel_auto = oud
