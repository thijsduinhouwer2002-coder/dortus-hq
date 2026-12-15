"""Maten van het gewricht: kogel, nek per hoekstand, klikopening, bolnaad, Auto-diameter en afstand tot een
ander gewricht. Afgesplitst uit gewricht.py (bestand bleef zo onder ±400 regels)."""
import math

from mathutils import Vector

from . import passing

SCHUIF_MM = 0.0137
BODEM_MM = 1.55  # minimale bodem van deel B naast de klikopening: net boven de grens van Good fit (1,5 mm)
# Klikopening van de kom (14 dec, eerste echte klantprint in PLA, gratis D-kit 30 cm): kogels van schouders en hoofd
# gingen er niet in en de nek brak. Bij een opening van 0,85 keer de kogel moet de rand 17,6% oprekken (12 mm kogel
# door 10,2 mm); dat kan PLA niet. Afgekeken: PLA-proef met een kogel van 20 mm (tara-bich, "3D Printing Ball Joints",
# steemit 2017): drie proeven met een opening van 0,980 keer de kogel gingen erin, 0,967 en lager niet; de proef
# zelf koos 0,985. Nu: KLIK = 0,98 (2% oprekken). Geen sleuven: de kom zit in het lijf, zonder vrije ruimte erachter
# kunnen vingers niet veren. Zonder extra speling, zodat de opening altijd kleiner is dan de kogel.
# Twee vormen per hoekstand (keuring 14 dec, besluit hoofdchat: Auto mag geen kleinere kogel kiezen, de nek mag niet
# dunner):
# - dik: trechter begint op de klikrand (KLIK); de nek wordt bij dezelfde stand veel dikker (30 graden: 0,68 in
#   plaats van 0,43 keer de kogel bij 12 mm), maar de trechter is wijder, dus de wand van deel B dunner;
# - smal: nek en trechter als voor 14 dec (trechter begint op OPENING_SMAL), alleen de klikrand is een korte cilinder
#   met straal KLIK * r tot waar de trechter zelf zo wijd is. Zelfde wand en dus zelfde Auto als voor 14 dec.
# beste_maat neemt per stand eerst dik, dan smal: de nek wordt nooit dunner dan voor 14 dec.
# Meetrun 14 dec (run 49354715779): dik werd op D en G nergens gekozen, de nek die brak bleef 4,95 mm. Daarom (VORMEN)
# ook twee tussenvormen (trechter begint op 0,94 en 0,90 keer de kogel): de dikste nek die nog Good fit geeft. Auto
# kiest de kogel met de vorm van voor 14 dec (dik="oud"), dus dezelfde kogel als voor 14 dec; de echte vorm kan dan
# Tight geven (Place joint meldt dat).
KLIK = 0.98
OPENING_SMAL = 0.85
VORMEN = (True, 0.94, 0.90, False)
# Steel als kegel (14 dec): onder de plek waar de nek bij de grootste buiging de rand raakt, wijkt de trechterwand nog
# MARGE_HOEK graden van de nek af. Daar mag de steel dus met STEEL_KEGEL graden (1 graad marge) dikker worden naar het
# lijf toe, waar een steel breekt (grootste hefboom). Recht tot minstens STEEL_RECHT keer de kogelstraal onder het
# kogelmidden (daar is de steel gelijk aan nek_r), dan de kegel tot in deel A (gewricht.steel_vorm).
STEEL_KEGEL = 2.0
STEEL_RECHT = 1.1
OPENING = KLIK  # vorm dik (standaard); zelfde getal als kern/kogel.py en de scad
# Harde ondergrens van de steel (nek van de kogel) in mm. De nek die bij de eerste klantprint brak was volgens de
# rekensom ±4,95 mm (kogel 8,5 mm, stand 20), en brak bij het indrukken door een te nauwe rand. 3 mm is een GOK (geen
# bron voor PLA gevonden; ontwerpgidsen noemen 0,8 mm als printgrens, niet als sterkte). Vorm smal met een dunnere
# steel kiest beste_maat alleen als geen stand een Good fit met een dikkere steel geeft (dan eerst een kleinere
# hoekstand, met dezelfde kogel). Figure from rig slaat pas een kogel over onder NEK_ONDER_MM.
NEK_MIN_MM = 3.0
# Ondergrens voor Figure from rig (hoofdchat 15 dec, GOK): pas onder 2,5 mm wordt een kogel overgeslagen. Daarboven
# gaat een wand van minstens 1,5 mm (Good fit, vaste regel; de klikrand rekt op bij het inklikken) voor een steel van
# 3 mm.
NEK_ONDER_MM = 2.5
# Figure from rig zet dit aan: geeft de gekozen Good fit een steel onder NEK_MIN_MM, dan zoekt beste_maat over alle
# standen en vormen de Good fit met een steel van minstens NEK_MIN_MM (grootste stand eerst), en anders de Good fit met
# de dikste steel; nooit Tight. Gezien in meetrun 49466828159 (MakeHuman in T-pose, bpy 5.3.0): schouderkogel 5 mm,
# Good fit alleen met een steel van 2,90 mm (als voor 14 dec), overgeslagen door de oude grens van 3 mm. Place joint
# zelf houdt de stand van voor 14 dec (e2e toetsen_teksten).
NEK_EERST = [False]
# Vorm v0.3 (8 nov, Bram): onder de klikrand een trechter (halve tophoek = grens + MARGE_HOEK), zodat de nek
# over het hele bereik vrij blijft. De naad tussen deel A en B is een bol om het kogelmidden (straal: grootste
# straal van het figuur rond de as plus NAAD_MARGE_MM).
# Regel Daan (8 nov, ronde j): drie vaste hoekstanden per gewricht, 30, 25 of 20 graden. Per stand rekenen we
# de nek uit zodat de grens (nek tegen klikrand) precies die hoek is: t = acos(n/(r+s)) - atan2(d, a), dus
# n = (r+s) * cos(t + atan2(d, a)). Bij r 2,5 en s 0,2 is dat zonder marge 0,40r (30), 0,49r (25) en 0,57r (20);
# met de marge van 0,5 graad (zie onder) 0,39r, 0,48r en 0,56r.
HOEKEN = (30, 25, 20)
NEK_PEN = 0.40
RANG = {"groen": 2, "oranje": 1, "rood": 0}
MARGE_HOEK = 3.0
MARGE_STAND = 0.5  # graden: berekende grens = stand + 0,5
NAAD_MARGE_MM = 0.5
# Kraag-naad (14 dec, na de eerste klantprint: de nek van D brak; meetrun: nek 5,66 mm bij de kogel, vrije steel ±14 mm,
# want de bolnaad van 17,6 mm straal omvatte de hele doorsnede rond de as). Afgekeken bij Dummy 13 (soozafone) en
# BJD-poppen: korte steel, de kogel diep in het deel met de kom, en tussen de delen een zichtbare spleet.
# Nu (instelling `kraag`, standaard aan): een kleine bol om de kom (deel B tot r + s + KRAAG_WAND_MM, de wand van de
# kom), en daarbuiten tot de oude bolnaad een kegelvormige spleet met de top in het kogelmidden: deel A zakt
# half de kraaghoek onder het vlak door het kogelmidden, deel B gaat half de kraaghoek erboven. Kraaghoek = grens
# (nek tegen klikrand) + MARGE_HOEK: draait B over de grens, dan draaien de kegels van B nog MARGE_HOEK graden vrij
# langs die van A (top in het draaipunt, dus exact). Alleen als de bol daardoor minstens KRAAG_WINST_MM kleiner wordt;
# in een dun lid (staaf van 10 mm) blijft alles zoals voor 14 dec.
KRAAG_WAND_MM = 2.0   # wand van deel B rond de kom: Good fit (1,5) plus 0,5 mm (GOK, geen bron voor PLA)
KRAAG_WINST_MM = 2.0  # mm: alleen waar het echt scheelt (staaf of arm van 10 mm met kogel 5: 0,9 tot 1,1 mm)
TE_DUN = "Too thin here for a ball joint. Try a thicker spot."


def hoekpunt(maat):
    """(x, h): de hoek van deel B waar de nek bij het buigen als eerste tegenaan komt, x van de as, h onder het
    kogelmidden. Vorm dik: de klikrand zelf (open_r, lip_d). Andere vormen (gewricht.klik_trechter): boven de plek
    waar de trechter KLIK * r breed is staat een cilinder met de straal van de klikrand, dus de oude rand
    (open_r, lip_d) bestaat niet meer; de nek raakt de onderkant van die cilinder (klik_r, lip_d + (klik_r - open_r) /
    tan(trechterhoek)). E2e 14 dec (toetsen_beweeg, run op 2c4a2f22): de rekensom volgde nog de oude rand en de echte
    vorm boog 0,5 graad verder (26,0 tegen 25,5)."""
    klik_r, open_r = maat.get("klik_r", 0.0), maat["open_r"]
    if klik_r <= open_r + 1e-9 * maat["r"]:
        return open_r, maat["lip_d"]
    return klik_r, maat["lip_d"] + (klik_r - open_r) / math.tan(math.radians(maat["trechter_graden"]))


def maten(inst, u, kogel_mm=None, hoek=HOEKEN[0], dik=True):
    """Maten bij een hoekstand. dik: True (trechter begint op de klikrand), False (vorm smal, OPENING_SMAL) of een
    getal: de trechter begint op dat getal keer de kogelstraal (tussenvorm, zie VORMEN)."""
    r = (inst.kogel_mm if kogel_mm is None else kogel_mm) / 2 * u
    s = inst.speling_mm * u
    klik = getattr(inst, "opening", KLIK)  # instelling Opening (standaard KLIK); dik: trechter begint daar
    if dik == "oud":
        # Vorm van voor 14 dec (rand en trechter op OPENING_SMAL, geen klikcilinder): alleen om de kogelmaat te kiezen
        # (kies_auto), zodat Auto dezelfde kogel kiest als voor 14 dec (besluit hoofdchat 14 dec).
        begin = klik = min(OPENING_SMAL, klik)
    elif dik is True:
        begin = klik
    elif dik is False:
        begin = min(OPENING_SMAL, klik)
    else:
        begin = min(float(dik), klik)
    maat = {"r": r, "s": s, "nek_r": NEK_PEN * r, "open_r": begin * r,
            "schuif": SCHUIF_MM * u, "onder_z": -0.4 * r, "midden_z": 1.4 * r, "top_z": 2.2 * r,
            "kraag_aan": bool(getattr(inst, "kraag", True))}
    if inst.soort == "PEN":
        maat["midden_z"] = maat["top_z"] / 2
        return maat
    # Ronde g: bij kleine kogels zet het kogelmidden zo hoog dat de bodem van deel B BODEM_MM is.
    rk, open_r = r + s, maat["open_r"]
    d_lip = math.sqrt(max(rk * rk - open_r * open_r, 0.0))
    maat["midden_z"] = max(maat["midden_z"], d_lip + maat["schuif"] + BODEM_MM * u)
    # Nek per hoekstand, gerekend voor de stand plus MARGE_STAND: precies op de stand raakt de nek de klikrand al
    # (beweegproef run 42475385547: stap 30 botste, gemeten 27,5). Zo is de stand zelf echt vrij.
    maat["nek_r"] = rk * math.cos(math.radians(hoek + MARGE_STAND) + math.atan2(d_lip, open_r))
    grens = math.degrees(math.acos(min(maat["nek_r"] / rk, 1.0)) - math.atan2(d_lip, open_r))
    maat["lip_d"] = d_lip            # begin van de trechter: zo ver onder het kogelmidden (dik: de klikrand zelf)
    maat["klik_r"] = klik * r        # klikrand: nauwste plek waar de kogel door moet
    maat["klik_d"] = math.sqrt(max(rk * rk - maat["klik_r"] ** 2, 0.0))  # klikrand: zo ver onder het kogelmidden
    maat["dik"] = begin >= klik - 1e-9
    if not maat["dik"]:
        # Vorm smal of tussenvorm: de nek uit de echte hoek van deel B (hoekpunt), niet uit de oude rand. De trechter
        # blijft gelijk (stand + MARGE_STAND + MARGE_HOEK), alleen de nek wordt iets dikker en de rekensom klopt.
        t = math.radians(hoek + MARGE_STAND)
        maat["trechter_graden"] = hoek + MARGE_STAND + MARGE_HOEK
        x, h = hoekpunt(maat)
        maat["nek_r"] = x * math.cos(t) - h * math.sin(t)
        grens = min(math.degrees(math.acos(min(maat["nek_r"] / math.hypot(x, h), 1.0)) - math.atan2(h, x)),
                    math.degrees(math.acos(min(maat["nek_r"] / rk, 1.0)) - math.atan2(maat["klik_d"], maat["klik_r"])))
    else:
        maat["trechter_graden"] = grens + MARGE_HOEK
    maat["hoek"] = hoek              # gekozen stand
    maat["grens_graden"] = grens     # rekensom: nek tegen de eerste hoek van deel B (minstens de stand)
    return maat


def steel(maat):
    """(h0, voet_r, vrij): de steel is recht (nek_r) tot h0 onder het kogelmidden en wordt daaronder STEEL_KEGEL graden
    breder (zie STEEL_KEGEL). h0 is minstens de diepte waar de hoek van deel B bij de grootste buiging de nek raakt
    (hoekpunt, gedraaid over grens_graden): daaronder wijkt de trechterwand MARGE_HOEK graden af. voet_r: straal waar
    de steel het lijf (bolnaad van deel A) raakt; vrij: lengte van de vrije steel tussen kogel en lijf. Zonder
    bolnaad: voet_r = nek_r en vrij = -1."""
    r, n = maat["r"], maat["nek_r"]
    x, h = hoekpunt(maat)
    t = math.radians(maat["grens_graden"])
    h0 = max(x * math.sin(t) + h * math.cos(t), STEEL_RECHT * r)
    if "naad_r" not in maat:
        return h0, n, -1.0
    lijf = maat["naad_r"] + maat["s"] / 2
    voet_r = n + max(0.0, lijf - h0) * math.tan(math.radians(STEEL_KEGEL))
    vrij = math.sqrt(max(lijf * lijf - voet_r * voet_r, 0.0)) - math.sqrt(max(r * r - n * n, 0.0))
    return h0, voet_r, vrij


def zet_naad(maat, bvh, frame, u):
    """Straal van de bolnaad: grootste afstand van de as tot de huid (snijvlak en kogelmidden) plus marge.
    Zonder treffer (punt buiten het figuur) blijft de naad weg; de passing geeft dan toch rood."""
    straal = passing.grootste_straal(bvh, frame, (maat["schuif"] * 2, maat["midden_z"]))
    if straal is None:
        return maat
    maat["naad_r"] = max(straal + (NAAD_MARGE_MM * u) + maat["s"], maat["r"] + maat["s"] + 1.0 * u)
    zet_kraag(maat, u, bvh, frame)
    maat["onder_z"] = min(maat["onder_z"], maat["midden_z"] - maat["naad_r"] - 0.4 * maat["r"])
    return maat


def kraag_rand(bvh, frame, maat, graden, n=36):
    """Dikte van de rand van deel A (kleine bol naad_r + s/2 tot de huid) langs de kegel van A, graden onder het vlak
    door het kogelmidden, 36 richtingen; de dunste. None als een straal niets raakt."""
    rot, c = frame.to_3x3(), frame @ Vector((0, 0, maat["midden_z"]))
    f = math.radians(graden)
    kleinste = math.inf
    for i in range(n):
        d = Vector((math.cos(2 * math.pi * i / n) * math.cos(f), math.sin(2 * math.pi * i / n) * math.cos(f), -math.sin(f)))
        hit = passing.straal(bvh, c, (rot @ d).normalized())
        if hit[0] is None:
            return None
        kleinste = min(kleinste, hit[3])
    return kleinste - (maat["naad_r"] + maat["s"] / 2)


def zet_kraag(maat, u, bvh=None, frame=None):
    """Kraag-naad (zie KRAAG_WAND_MM): naad_r wordt de kleine bol om de kom, kraag_r de oude bolnaad (tot daar loopt
    de kegelvormige spleet), kraag_graden de hele openingshoek van de spleet. Alleen bij een kogel met hoekstand, met
    de instelling aan, en als de bol minstens KRAAG_WINST_MM kleiner wordt.
    Rand van deel A (opdracht hoofdchat 14 dec: bij een platte nek werd die 0,5 tot 0,9 mm): A krijgt eerst de helft
    van de kraaghoek; is de rand van A (kleine bol tot de huid, langs de kegel van A) daar dunner dan Good fit
    (passing.GRENS_ORANJE_MM), dan zakt de kegel van A per graad verder, hooguit tot de hele kraaghoek, en krijgt B de
    rest (kraag_b_graden = kraag - kraag_a, nooit onder 0). Haalt de rand het niet, dan geen kraag (de bolnaad van voor
    14 dec). Meetrun 49392412913 (A tot 45 graden, B mocht onder het vlak): bij de nek van D zakte A naar 35,75 en B
    naar -12,25 graden; de kegel sneed de borst weg en de rechterschouder viel weg ("joint outside the mesh"). Zonder bvh (alleen rekenen): de helft."""
    if not maat.get("kraag_aan") or "grens_graden" not in maat:
        return maat
    s = maat["s"]
    klein = maat["r"] + s + KRAAG_WAND_MM * u + s / 2  # deel B eindigt op naad_r - s/2 = r + s + wand
    if klein > maat["naad_r"] - KRAAG_WINST_MM * u:
        return maat
    kraag = maat["grens_graden"] + MARGE_HOEK
    proef = dict(maat, naad_r=klein)
    a, rand = kraag / 2, None
    if bvh is not None:
        while a <= kraag + 1e-9:  # hooguit de hele kraaghoek voor A (B dan 0, nooit onder het vlak)
            rand = kraag_rand(bvh, frame, proef, a)
            if rand is None or rand >= passing.GRENS_ORANJE_MM * u:
                break
            a += 1.0
        if rand is None or rand < passing.GRENS_ORANJE_MM * u:
            return maat  # geen dikke genoeg rand van A: bolnaad
    maat["kraag_r"] = maat["naad_r"]
    maat["naad_r"] = klein
    maat["kraag_graden"] = kraag
    maat["kraag_a_graden"] = a
    maat["kraag_b_graden"] = kraag - a
    if rand is not None:
        maat["kraag_rand"] = rand
    return maat


def kraag_reik(maat):
    """Hoe ver de kegelvormige spleet langs de as van het vlak door het kogelmidden reikt (bij kraag_r)."""
    t = max(math.tan(math.radians(maat["kraag_a_graden"])), abs(math.tan(math.radians(maat["kraag_b_graden"]))))
    return maat["kraag_r"] * t


def kraag_profielen(maat, groot, n_boog=24):
    """Profielen (straal, z) in het gewrichtsframe voor vormen.draai, of None zonder kraag.
    weg_a: wat deel A kwijtraakt (boven de bovenkant van A: bol naad_r + s/2, kegel kraag_a_graden onder het vlak
    door het kogelmidden tot kraag_r, daarbuiten het vlakke snijvlak). weg_b: wat deel B kwijtraakt (onder de
    onderkant van B: bol naad_r - s/2, kegel kraag_b_graden boven het vlak tot kraag_r, daarbuiten het snijvlak)."""
    if "kraag_r" not in maat:
        return None
    mz, s, R = maat["midden_z"], maat["s"], maat["kraag_r"]
    vlak = mz + maat["schuif"]
    ha, hb = math.radians(maat["kraag_a_graden"]), math.radians(maat["kraag_b_graden"])
    ra, rb = maat["naad_r"] + s / 2, maat["naad_r"] - s / 2
    boog_a = [(ra * math.cos(f), mz + ra * math.sin(f))
              for f in (-math.pi / 2 + (math.pi / 2 - ha) * i / n_boog for i in range(n_boog + 1))]
    weg_a = boog_a + [(R, mz - R * math.tan(ha)), (R, vlak), (groot, vlak), (groot, groot), (0.0, groot)]
    boog_b = [(rb * math.cos(f), mz + rb * math.sin(f))
              for f in (hb - (math.pi / 2 + hb) * i / n_boog for i in range(n_boog + 1))]
    weg_b = [(0.0, -groot), (groot, -groot), (groot, vlak), (R, vlak), (R, mz + R * math.tan(hb))] + boog_b
    return weg_a, weg_b


def beste_maat(inst, u, bvh, frame, kogel_mm=None, vormen=None):
    """(maat, kleur, wand, uitleg). Kogel: de grootste hoekstand (30, 25, 20) met Good fit; geen Good fit,
    dan de grootste met Tight; ook geen Tight, dan de stand 20 (rood: niet snijden, melding TE_DUN).
    Stand en vorm zoals voor 14 dec (dik, dan smal), daarna bij die stand de dikste tussenvorm uit VORMEN met Good
    fit. vormen: alleen deze vormen per stand (kies_auto: "oud", de vorm van voor 14 dec).
    Op de maat staat "pogingen": per geprobeerde stand en vorm de kleur, wand en nek (voor cj_pogingen)."""
    if inst.soort != "KOGEL":
        m = maten(inst, u, kogel_mm)
        return (m,) + tuple(passing.beoordeel(bvh, frame, m, inst.soort, u))
    if vormen is None:
        # Eerst de stand zoals voor 14 dec (dik, dan smal; e2e toetsen_teksten: staaf 10 mm, kogel 5 blijft stand 25),
        # dan bij die stand de dikste tussenvorm die ook Good fit geeft (zie VORMEN).
        m, kleur, wand, uitleg = beste_maat(inst, u, bvh, frame, kogel_mm, vormen=(True, False))
        pogingen = [m["pogingen"]]
        if kleur == "groen" and not m["dik"]:
            for dik in VORMEN[1:-1]:
                t = zet_naad(maten(inst, u, kogel_mm, m["hoek"], dik), bvh, frame, u)
                tk, tw, tu = passing.beoordeel(bvh, frame, t, inst.soort, u)
                pogingen.append(f"{m['hoek']}/{dik:.2f}:{tk[0]}{tw:.2f}/n{2 * t['nek_r'] / u:.2f}")
                if tk == "groen":
                    m, kleur, wand, uitleg = t, tk, tw, tu
                    break
        if "kraag_r" in m:
            # Kraag-naad (meetrun 14 dec, run 49385273920): met de kraag haalde de nek van D stand 30 met tussenvorm
            # 0,90 en werd de steel dunner (4,35 mm, was 5,66). Met de kraag daarom de dikste steel die Good fit geeft,
            # over alle standen en vormen (bij gelijke steel de grootste stand): de korte steel moet ook dik zijn.
            beste = (m, kleur, wand, uitleg) if kleur == "groen" else None
            for hoek in HOEKEN:
                for dik in VORMEN:
                    t = zet_naad(maten(inst, u, kogel_mm, hoek, dik), bvh, frame, u)
                    if "kraag_r" not in t or (beste and t["nek_r"] <= beste[0]["nek_r"] + 1e-9 * u):
                        continue
                    tk, tw, tu = passing.beoordeel(bvh, frame, t, inst.soort, u)
                    pogingen.append(f"k{hoek}/{t['open_r'] / t['r']:.2f}:{tk[0]}{tw:.2f}/n{2 * t['nek_r'] / u:.2f}")
                    if tk == "groen":
                        beste = (t, tk, tw, tu)
            if beste is not None:
                m, kleur, wand, uitleg = beste
        if NEK_EERST[0] and kleur == "groen" and 2 * m["nek_r"] < (NEK_MIN_MM - 1e-6) * u:
            beste = None  # Good fit met de dikste steel, als geen enkele NEK_MIN_MM haalt
            for hoek in HOEKEN:
                for dik in VORMEN:
                    t = zet_naad(maten(inst, u, kogel_mm, hoek, dik), bvh, frame, u)
                    tk, tw, tu = passing.beoordeel(bvh, frame, t, inst.soort, u)
                    nek = 2 * t["nek_r"] / u
                    pogingen.append(f"nek-eerst:{hoek}/{t['open_r'] / t['r']:.2f}:{tk[0]}{tw:.2f}/n{nek:.2f}")
                    if tk != "groen":
                        continue
                    if nek >= NEK_MIN_MM - 1e-6:
                        beste = (t, tk, tw, tu)
                        break
                    if beste is None or nek > 2 * beste[0]["nek_r"] / u + 1e-6:
                        beste = (t, tk, tw, tu)
                if beste is not None and 2 * beste[0]["nek_r"] / u >= NEK_MIN_MM - 1e-6:
                    break
            if beste is not None and beste[0]["nek_r"] > m["nek_r"]:
                m, kleur, wand, uitleg = beste
        m["pogingen"] = " ".join(pogingen)
        return m, kleur, wand, uitleg
    krap = laatste = dun = None
    pogingen = []  # meetrun 14 dec: welke vorm faalde waarop (cj_pogingen op deel A)

    def klaar(uit):
        uit[0]["pogingen"] = " ".join(pogingen)
        return uit

    for hoek in HOEKEN:
        for dik in vormen:  # van dikke naar dunne nek (zie VORMEN)
            m = zet_naad(maten(inst, u, kogel_mm, hoek, dik), bvh, frame, u)
            kleur, wand, uitleg = passing.beoordeel(bvh, frame, m, inst.soort, u)
            pogingen.append(f"{hoek}/{m['open_r'] / m['r']:.2f}:{kleur[0]}{wand:.2f}/n{2 * m['nek_r'] / u:.2f}")
            if kleur == "groen" and 2 * m["nek_r"] < (NEK_MIN_MM - 1e-6) * u:
                dun = dun or (m, kleur, wand, uitleg)  # Good fit, maar steel onder NEK_MIN_MM: liever een kleinere stand
                continue
            if kleur == "groen":
                return klaar((m, kleur, wand, uitleg))
            if dik is vormen[0]:
                laatste = (m, kleur, wand, uitleg)
            if kleur == "oranje" and krap is None:
                krap = (m, kleur, wand, uitleg)
    # Geen Good fit met een steel van NEK_MIN_MM of meer: zoals voor 14 dec (Figure from rig slaat hem dan over).
    return klaar(dun or krap or laatste)


def kies_auto(inst, u, bvh, frame, breedte_mm):
    """Automatische diameter (Daan, tussenreactie 2): de grootste kogel met Good fit (bij welke hoekstand ook),
    gerekend met de vorm van voor 14 dec (dik="oud"). De echte vorm (klikrand KLIK) kan daarna Tight geven; keuze
    "goed" belooft dus geen Good fit van het geplaatste gewricht (gewricht.py meldt het dan).

    Begint bij 0,6 keer de smalste breedte (afgerond op 0,5 mm, de bovengrens) en zakt in stappen van
    0,5 mm tot 2 mm, tot de passing groen is. Lukt groen nergens, dan de grootste met Tight; is ook dat er
    niet, dan de 0,6-regel (die geeft rood en er wordt niet gesneden).
    Geeft (diameter in mm, keuze): keuze is "goed", "krap" of "regel"."""
    boven = passing.auto_diameter(breedte_mm)
    kandidaten = []
    d = boven
    while d >= passing.AUTO_MIN_MM - 1e-9:
        kandidaten.append(round(d, 3))
        d -= passing.AUTO_STAP_MM
    eerste_krap = None
    for d in kandidaten:
        _, kleur, _, _ = beste_maat(inst, u, bvh, frame, d, vormen=("oud",))  # vorm van voor 14 dec: zelfde kogel
        if kleur == "groen":
            return d, "goed"
        if kleur == "oranje" and eerste_krap is None:
            eerste_krap = d
    if eerste_krap is not None:
        return eerste_krap, "krap"
    return boven, "regel"


def spleet_afstand(punt, centrum, as_, kraag_r, a_graden, b_graden):
    """Afstand van punt tot de kegelvormige spleet van een kraag-naad (Blender-eenheden). In (rho, h) om de as (h langs
    as_, naar de kom) is de spleet de driehoek (0, 0), (R, -R tan a), (R, R tan b): tussen de kegel van A en die van B,
    tot kraag_r. 0 als het punt erin ligt."""
    rel = Vector(punt) - Vector(centrum)
    as_ = Vector(as_).normalized()
    h = rel.dot(as_)
    q = ((rel - as_ * h).length, h)
    R = kraag_r
    hoeken = [(0.0, 0.0), (R, -R * math.tan(math.radians(a_graden))), (R, R * math.tan(math.radians(b_graden)))]

    def kruis(o, p1, p2):
        return (p1[0] - o[0]) * (p2[1] - o[1]) - (p1[1] - o[1]) * (p2[0] - o[0])
    d = [kruis(hoeken[i], hoeken[(i + 1) % 3], q) for i in range(3)]
    if all(x >= 0 for x in d) or all(x <= 0 for x in d):
        return 0.0

    def tot_lijn(p1, p2):
        vx, vy = p2[0] - p1[0], p2[1] - p1[1]
        lengte2 = vx * vx + vy * vy
        f = 0.0 if lengte2 == 0 else max(0.0, min(1.0, ((q[0] - p1[0]) * vx + (q[1] - p1[1]) * vy) / lengte2))
        return math.hypot(q[0] - p1[0] - f * vx, q[1] - p1[1] - f * vy)
    return min(tot_lijn(hoeken[i], hoeken[(i + 1) % 3]) for i in range(3))


def spleet_van(ob_of_maat):
    """(kraag_r, a_graden, b_graden) van een deel (cj_-sleutels) of een maat, of None zonder kraag."""
    g = ob_of_maat
    if "kraag_r" in g:
        return g["kraag_r"], g["kraag_a_graden"], g["kraag_b_graden"]
    if g.get("cj_kraag_r", -1.0) > 0 and g.get("cj_kraag_a_graden", -1.0) >= 0:
        return g["cj_kraag_r"], g["cj_kraag_a_graden"], g["cj_kraag_b_graden"]
    return None


def grote_naad(naad_r, ob_of_maat):
    """Hoe ver de snede zijwaarts reikt: kraag_r bij een kraag-naad (de spleet loopt tot daar, zoals de bolnaad van
    voor 14 dec), anders naad_r."""
    spleet = spleet_van(ob_of_maat)
    return max(naad_r, spleet[0]) if spleet else naad_r


def te_dicht(bron, centrum, richting, maat, u):
    """Nodige afstand in mm (naar boven afgerond) als het nieuwe gewricht te dicht bij het gewricht op `bron`
    ligt, anders None. Rekensom (afstand tussen de kogelmiddens):
    - nieuw: de bolnaad (naad_r) en de nek eronder (tot naad_r + 0,4r onder het kogelmidden);
    - oud, aan de kant van de kom (boven het oude kogelmidden langs de oude as): kom r + s;
    - oud, aan de kant van het snijvlak: trechter en nek tot de oude bolnaad, naad_r + 0,4r.
    Komt de bolnaad van het nieuwe gewricht in kom of trechter van het oude, dan gaan de delen stuk
    (run 42471820202: tweede gewricht 8 mm verder gaf 0 delen).
    Kraag-naad (keuring 14 dec, moet 4): de spleet loopt zijwaarts tot kraag_r. Voor de reik telt dan kraag_r in plaats
    van naad_r, zoals voor 14 dec (nieuw: kraag_r + 0,4r; oud aan de snijvlakkant: kraag_r + 0,4r). Aan de komkant
    van een oud gewricht met kraag ligt ook de kegel van B boven het vlak: het nieuwe gewricht moet met zijn reik ook
    buiten die spleet blijven (spleet_afstand), niet alleen buiten de kom."""
    if "cj_centrum" not in bron or bron.get("cj_soort", "KOGEL") != "KOGEL" or "naad_r" not in maat:
        return None
    oud_c, oud_as = Vector(bron["cj_centrum"]), Vector(bron["cj_as"])
    oud_r = bron.get("cj_kogel_r", 0.0)
    oud_s = bron.get("cj_speling_mm", 0.2) * u
    oud_naad = bron.get("cj_naad_r", -1.0)
    verschil = centrum - oud_c
    nieuw_bereik = grote_naad(maat["naad_r"], maat) + 0.4 * maat["r"]
    komkant = verschil.dot(oud_as) >= 0 or oud_naad < 0
    if komkant:
        oud_bereik = oud_r + oud_s
    else:
        oud_bereik = grote_naad(oud_naad, bron) + 0.4 * oud_r
    nodig = (oud_bereik + nieuw_bereik) / u
    spleet = spleet_van(bron) if komkant and oud_naad > 0 else None
    if spleet is not None:
        tekort = nieuw_bereik - spleet_afstand(centrum, oud_c, oud_as, *spleet)
        if tekort > 0:
            nodig = max(nodig, (verschil.length + tekort) / u)
    if verschil.length / u >= nodig - 1e-9:
        return None
    return math.ceil(nodig - 1e-9)
