"""Botten lezen zonder Blender: welk bot welk gewricht is, eindstop uit de rig, spiegelen, plek uit de romp en het
assenkruis van een gewricht uit het bot. Alleen numpy. Overgenomen uit Pro 1.2.16 (click_joints/betaald/rig.py),
de uitkomst is gelijk (kern/tests/test_pro_gelijk.py). Een matrix is een numpy-array 4x4 (wereld), een richting
of punt een array van 3.
"""
import math
import re

import numpy as np

STANDAARD = ("SHOULDER", "ELBOW", "HIP", "KNEE", "NECK")
NAMEN = {"SHOULDER": "shoulder", "ELBOW": "elbow", "HIP": "hip", "KNEE": "knee", "ANKLE": "ankle", "NECK": "neck"}
# Kern van de botnaam (kleine letters, zonder kant en voorvoegsel) -> preset
# 29 nov (#542, Retarget en MMD Tools): ook knee/elbow/ankle (CloudRig, gewone namen), neckLower (Daz 8) en de
# Japanse MMD-namen zoals MMD Tools ze standaard importeert (腕.L, ひじ.L, 足.L, ひざ.L, 足首.L, 首; 左/右 vooraan
# kan ook). 足 is bij MMD altijd het bovenbeen, dus de heup. 足D telt als 足 (zelfde plek), 足IK telt niet.
KERNEN = {
    "SHOULDER": ("upper_arm", "upperarm", "arm", "upper arm", "armupper", "shldrbend", "shldr", "腕", "うで"),
    "ELBOW": ("forearm", "lowerarm", "lower_arm", "fore_arm", "lower arm", "armlower", "forearmbend", "elbow", "ひじ", "肘"),
    "HIP": ("thigh", "upleg", "upperleg", "upper_leg", "up_leg", "upper leg", "legupper", "thighbend", "足"),
    "KNEE": ("shin", "calf", "leg", "lowerleg", "lower_leg", "lower leg", "leglower", "knee", "ひざ", "膝"),
    "ANKLE": ("foot", "ankle", "足首"),
    "NECK": ("neck", "spine.004", "spine_004", "neck_01", "neck01", "necktwist01", "neck1", "necklower", "首"),
}
# Een bot dat echt "knie" heet. Heeft dezelfde kant er een, dan is "leg" daar het bovenbeen (MMD in het Engels:
# Leg.L plus Knee.L), niet de knie (Mixamo: LeftUpLeg plus LeftLeg, geen knee). Zo doet Retarget het ook: eerst
# naar het hele skelet kijken (preset_handler.py r. 75 tot 104).
KNIE_ECHT = ("knee", "ひざ", "膝")
_BIPED = re.compile(r"^(valvebiped\.)?bip\d*[ _-]+")
VOORVOEGSELS = ("def-", "org-", "mch-", "cc_base_", "j_bip_")
# 29 nov (#526): elk Mixamo-voorvoegsel. Alles tot en met de laatste ":" is een FBX-namespace (mixamorig:,
# mixamorig7:, Armature_mixamorig:); "mixamorig<cijfers>_" vooraan is dezelfde namespace met een _ (na export
# naar formaten zonder ":"). Rigify, Unreal, Daz, CC, VRoid en ARP hebben geen ":", dus die blijven gelijk.
_MIXAMO_ = re.compile(r"^mixamorig\d*_")
# 16 nov run 13: ook Unreal (upperarm_l, calf_l, neck_01), Character Creator (CC_Base_L_Upperarm), VRoid
# (J_Bip_L_UpperArm), 3ds Max Biped (Bip01 L Thigh) en Daz (lShldrBend, lForearmBend, lThighBend, lShin).


def snipper_tekst(n, kleding_dik=False):
    """Melding voor de koper als Make watertight losse snippers wegliet (Daan #921 kan); leeg bij 0.
    kleding_dik (Pro 1.2.25, keuring M2): de dunne kleding kreeg al dikte en bleef, dus dan noemt de zin geen rok."""
    if n <= 0:
        return ""
    if kleding_dik:
        return (f"{n} loose bit{'s' if n > 1 else ''} thinner than the voxel left out (thin hair strands; to keep "
                "them, use a smaller Voxel when you click Make watertight)")
    return (f"{n} loose bit{'s' if n > 1 else ''} thinner than the voxel left out (thin hair strands, a skirt or "
            "frill; to keep them, give them thickness or use a smaller Voxel when you click Make watertight)")


def kant_en_kern(botnaam):
    """("L"/"R"/"", kern) uit een botnaam, bijvoorbeeld "mixamorig:LeftForeArm" -> ("L", "forearm")."""
    n = botnaam.strip().lower()
    n = _MIXAMO_.sub("", n.rsplit(":", 1)[-1]).strip()
    if n[:1] in ("左", "右"):  # MMD zonder omzetten naar .L/.R: 左腕, 右ひざ
        return ("L" if n[0] == "左" else "R"), n[1:].strip("._ ")
    # 17 nov run 25: Auto-Rig Pro (Lars, verhaal 26): "forearm_stretch.l", "c_leg_fk.r", "thigh_ref.l", "neck.x".
    # Kant .l/.r/.x achteraan, c_ vooraan alleen bij een ARP-achtervoegsel; twist-botten tellen niet (dubbel).
    m = re.match(r"^(c_)?([a-z]+?)(_stretch|_fk|_ref)?\.([lrx])$", n)
    if m and m.group(2) in _alle_kernen() and (m.group(3) or m.group(4) == "x" or not m.group(1)):
        return ("" if m.group(4) == "x" else m.group(4).upper()), m.group(2)
    # 1.2.38 (derde proef): 3ds Max noemt een skelet Bip01, Bip001 of Bip02, met een spatie, streepje of _ erachter. Alleen
    # "Bip01 " werd herkend, dus een figuur met de gewone naam van nu (Bip001) gaf 0 gewrichten.
    n = _BIPED.sub("", n)
    for v in VOORVOEGSELS:
        if n.startswith(v):
            n = n[len(v):]
    kant = ""
    m = re.match(r"^([lrc])[-._ ]", n)  # kant vooraan: "l_upperarm" (CC, VRoid), "l thigh" (Biped); c = midden
    if m:
        return ("" if m.group(1) == "c" else m.group(1).upper()), n[m.end():].strip("-._ ")
    if n not in _alle_kernen() and len(n) > 1 and n[0] in "lr" and n[1:] in _alle_kernen():
        return n[0].upper(), n[1:]  # Daz: kant vast aan de naam ("lshin", "rthighbend")
    m = re.search(r"[._ ]([lr])(\.\d+)?$", n)
    if m:
        kant, n = m.group(1).upper(), n[:m.start()] + (m.group(2) or "")
    else:
        m = re.match(r"^(left|right)[_ .]?", n)
        if m:
            kant, n = ("L" if m.group(1) == "left" else "R"), n[m.end():]
    n = n.strip("._ ")
    # CloudRig: volgnummer achteraan (DEF-Thigh_1.L, DEF-Knee_1.L); alleen weg als er dan een kern overblijft, want
    # neck_01 en spine_004 zijn zelf kernen.
    m = re.match(r"^(.+?)_\d+$", n)
    if m and n not in _alle_kernen() and m.group(1) in _alle_kernen():
        n = m.group(1)
    # 30 nov (#625): MPFB (MakeHuman) splitst elk lid in 01 (gewricht op de kop) en 02 (draaistuk midden in het lid):
    # upperarm01.L, lowerleg01.L. Alleen 01 direct vast aan een kern telt; upperarm02 en shoulder01 blijven onbekend,
    # neck01 is zelf een kern.
    if n.endswith("01") and n not in _alle_kernen() and n[:-2] in _alle_kernen():
        n = n[:-2]
    # MMD "D"-botten (足D.L, ひざD.L, 足首D.L): de vervormende kopie op dezelfde plek, dus hetzelfde gewricht.
    # Alleen bij Japanse kernen; 足IK blijft onbekend (IK is een doel, geen gewricht).
    if n.endswith("d") and not n[:-1].isascii() and n[:-1] in _alle_kernen():
        n = n[:-1]
    return kant, n


# 30 nov (#625): OpenPose (BODY_25, zoals MPFB hem maakt) noemt elk bot naar zijn eindpunt: LElbow loopt van de
# schouder naar de elleboog, LWrist van de elleboog naar de pols. Een bot LWrist kan alleen zo bestaan (na de pols komt
# in BODY_25 geen punt meer), dus een skelet met LWrist of RWrist lezen we zo. LShoulder en LHip lopen vanuit het midden
# van de romp en zijn geen gewricht.
OPENPOSE = "OPENPOSE"
OPENPOSE_STAART = {"elbow": "SHOULDER", "wrist": "ELBOW", "knee": "HIP", "ankle": "KNEE", "bigtoe": "ANKLE"}
_OPENPOSE_NAAM = re.compile(r"^([lr])(shoulder|elbow|wrist|hip|knee|ankle|bigtoe|smalltoe|heel|eye|ear)$")


# 28 dec 2026 (zeven figuren van Sketchfab): Sketchfab plakt in elke .glb een volgnummer achter elke botnaam:
# "upperarm_l_07", "L_knee_2_03", "Elbow.L_8". De kant staat dan niet meer achteraan en de kern klopt niet meer, dus drie
# van de zeven gaven 0 of 1 gewricht (GEZIEN). Alleen als bijna het hele skelet zo'n nummer heeft en de nummers bijna
# allemaal verschillen, telt het laatste nummer niet mee; neck_01, spine_004 en vingers houden hun eigen nummer.
VOLGNUMMER = "VOLGNUMMER"
NUMMER_ACHTER = "NUMMER_ACHTER"  # daarna nog een gelijk nummer achter de kern ("L_leg_2", "L_knee_2"), zonder tweede keus
_NUMMER = re.compile(r"^(.+?)_(\d+)$")


def _zonder_nummer(botnaam):
    m = _NUMMER.match(botnaam.strip())
    return m.group(1) if m else botnaam


def _nummers(botnamen):
    """De kenmerken VOLGNUMMER en NUMMER_ACHTER van dit skelet (zie hierboven), als set."""
    gevonden = [m.group(2) for m in map(_NUMMER.match, botnamen) if m]
    if len(botnamen) < 8 or len(gevonden) < 0.9 * len(botnamen) or len(set(gevonden)) < 0.9 * len(gevonden):
        return set()
    # Twee botten die alleen in het tweede nummer verschillen (leg_1 en leg_2): dan zegt dat nummer iets, afblijven.
    kaal = [n for n in map(_zonder_nummer, botnamen) if herken(n) is None and herken(_zonder_nummer(n)) is not None]
    dubbel = len({_zonder_nummer(n).lower() for n in kaal}) < len(kaal)
    return {VOLGNUMMER} if dubbel or not kaal else {VOLGNUMMER, NUMMER_ACHTER}


# 31 dec (proef met tien mensfiguren): Maya-riggers plakken "_bind_JNT" of "_jnt" achter elk bot en tellen met vier
# cijfers ("L_armUpper0001_bind_JNT", Bitmoji: 0 gewrichten, GEZIEN). Alleen als bijna het hele skelet zo'n staart heeft.
STAART = "STAART"
# 1 jan (Meebit: "LeftUpperArmBone", 0 gewrichten, GEZIEN): ook zonder streepje, maar dan alleen met een hoofdletter.
_STAART = re.compile(r"(?:_(?:bind|bnd|jnt|joint|jt|bone|skin))+$|(?-i:(?<=[a-z])(?:Bone|Joint|Jnt))$", re.I)
NUMMER_ZEGT = "NUMMER_ZEGT"  # L_leg0001, L_leg0002: hier zegt het nummer welk bot het is, dus niet weghalen (keuring 1 jan)
_EERSTE = re.compile(r"^(.*[^\d])0+1$")  # 0001 = het gewricht zelf, 0003 = een draaistuk verderop: dat telt niet


def _naam_voor(botnaam, knie):
    """De botnaam zonder de nummers en staarten die volgens de kenmerken in knie (knie_kanten) niets zeggen."""
    if STAART in knie:
        botnaam = _STAART.sub("", botnaam.strip())
        m = None if NUMMER_ZEGT in knie else _EERSTE.match(botnaam)
        if m and kant_en_kern(m.group(1))[1] in _alle_kernen():
            botnaam = m.group(1)
    if VOLGNUMMER in knie:
        botnaam = _zonder_nummer(botnaam)
        if NUMMER_ACHTER in knie and kant_en_kern(botnaam)[1] not in _alle_kernen():
            botnaam = _zonder_nummer(botnaam)
    return botnaam


# 31 dec (Cesium Man: "Skeleton_arm_joint_L__4_", "leg_joint_R_2", 0 gewrichten, GEZIEN): de naam zegt alleen arm of been,
# het nummer zegt niets over de volgorde. Dan telt de keten zelf: het eerste arm-bot is de schouder, het volgende de
# elleboog; bij een been heup en knie. Alleen als het skelet met gewone namen niets oplevert, als beide kanten zo'n keten
# hebben, en als die keten nergens splitst (anders weten we het niet zeker).
KETEN = {"arm": ("SHOULDER", "ELBOW"), "leg": ("HIP", "KNEE")}
_KETEN_NAAM = re.compile(r"^(?:[a-z0-9]+[_. ]+)*?(arm|leg)(?:[_. ]+(?:joint|jnt|bone))?[_. ]+(l|r|left|right)(?:[_. ]+\d*)*$")

_KETEN_NIET = re.compile(r"(?:^|[_. ])(?:table|chair|wing|cloth|ik|ctrl|control|target|pole)(?:[_. ]|$)")  # geen arm of been van een mens
KETEN_MAX = 5  # meer stukken: gesplitste leden, dan is het tweede stuk niet de elleboog of knie
_KETEN_NEK = re.compile(r"^(?:[a-z0-9]+[_. ]+)*?neck(?:[_. ]+(?:joint|jnt|bone))?(?:[_. ]+\d*)*$")


def _ketens(botnamen, ouders):
    """{botnaam: (preset, naam)} uit de ketens hierboven, of {} als het niet zeker is. ouders: {bot: ouderbot of None}."""
    lid = {}
    for n in botnamen:
        m = _KETEN_NAAM.match(n.strip().lower())
        if m and not _KETEN_NIET.search(n.strip().lower()):
            lid[n] = (m.group(1), "L" if m.group(2)[0] == "l" else "R")
    uit = {}
    for soort, sleutels in KETEN.items():
        paar = {}
        for kant in "LR":
            eigen = [n for n in botnamen if lid.get(n) == (soort, kant)]
            begin = [n for n in eigen if lid.get(ouders.get(n)) != (soort, kant)]
            keten = begin[:1] if len(begin) == 1 else []
            while keten:
                kind = [n for n in eigen if ouders.get(n) == keten[-1]]
                if len(kind) != 1:
                    keten = keten if not kind else []
                    break
                keten.append(kind[0])
            if 3 <= len(keten) <= KETEN_MAX:  # zonder derde bot (hand of voet) is niet te zien waar het onderste lid ophoudt
                paar[kant] = keten
        if len(paar) == 2 and len(paar["L"]) == len(paar["R"]):
            for kant, keten in paar.items():
                for sleutel, n in zip(sleutels, keten):
                    uit[n] = (sleutel, f"{'Left' if kant == 'L' else 'Right'} {NAMEN[sleutel]}")
    nek = [n for n in botnamen if _KETEN_NEK.match(n.strip().lower())]
    begin = [n for n in nek if ouders.get(n) not in nek]
    if uit and len(begin) == 1 and not any(herken(n) for n in nek):
        uit[begin[0]] = ("NECK", "Neck")
    return uit


def _hoofd_als_nek(botnamen, knie):
    """1.2.39: een klein skelet zonder nekbot (KayKit: chest, dan meteen head) kreeg nooit een nek. Het hoofdbot begint daar
    op de plek van de nek. Alleen als beide schouders herkend zijn, er nergens een nek is en er precies een hoofdbot is."""
    rollen = [(n, herken(n, knie)) for n in botnamen]
    if any(r and r[0] == "NECK" for _n, r in rollen) or any("neck" in n.lower() for n in botnamen):
        return set()
    if {r[1] for _n, r in rollen if r and r[0] == "SHOULDER"} != {"Left shoulder", "Right shoulder"}:
        return set()
    hoofd = [n for n in botnamen if kant_en_kern(_naam_voor(n, knie)) == ("", "head")]
    return {(hoofd[0], ("NECK", "Neck"))} if len(hoofd) == 1 else set()


def knie_kanten(botnamen, ouders=None):
    """De kanten ("L", "R") met een bot dat echt knie heet (zie KNIE_ECHT), plus OPENPOSE als het skelet OpenPose is en
    VOLGNUMMER/NUMMER_ACHTER als er nummers achter de namen staan die niets zeggen (Sketchfab), STAART (Maya) en, met
    ouders erbij, paren (botnaam, (preset, naam)) uit _ketens."""
    botnamen = list(botnamen)
    uit = _nummers(botnamen)
    if len(botnamen) >= 8 and sum(bool(_STAART.search(b)) for b in botnamen) >= 0.8 * len(botnamen):
        uit.add(STAART)
        kaal = {_STAART.sub("", b.strip()).lower() for b in botnamen}
        for n in kaal:
            m = _EERSTE.match(n)
            if m and kant_en_kern(m.group(1))[1] in KETEN and any(re.fullmatch(re.escape(m.group(1)) + r"0*[2-9]", k) for k in kaal):
                uit.add(NUMMER_ZEGT)
    if ouders and not any((herken(b, uit) or ("NECK",))[0] != "NECK" for b in botnamen):
        uit |= set(_ketens(botnamen, ouders).items())
    if ouders:
        uit |= _hoofd_als_nek(botnamen, uit)
    for b in botnamen:
        b = _naam_voor(b, uit)
        if b.strip().lower() in ("lwrist", "rwrist"):
            uit.add(OPENPOSE)
        kant, kern = kant_en_kern(b)
        if kern in KNIE_ECHT and kant:
            uit.add(kant)
    return frozenset(uit)


def _alle_kernen():
    return {k for kernen in KERNEN.values() for k in kernen}


def herken(botnaam, knie=frozenset()):
    """(preset, "Left knee") of None als het bot geen bekend gewricht is. knie: uitkomst van knie_kanten() voor het
    hele skelet; op die kanten is "leg" de heup, en met OPENPOSE erin geldt OPENPOSE_STAART."""
    for k in knie:
        if isinstance(k, tuple) and k[0] == botnaam:
            return k[1]
    botnaam = _naam_voor(botnaam, knie)
    if OPENPOSE in knie:
        m = _OPENPOSE_NAAM.match(botnaam.strip().lower())
        if m:
            sleutel = OPENPOSE_STAART.get(m.group(2))
            if sleutel is None:
                return None
            return sleutel, f"{'Left' if m.group(1) == 'l' else 'Right'} {NAMEN[sleutel]}"
    kant, kern = kant_en_kern(botnaam)
    if kern == "leg" and kant and kant in knie:
        return "HIP", f"{'Left' if kant == 'L' else 'Right'} hip"
    for sleutel, kernen in KERNEN.items():
        if kern in kernen:
            if sleutel != "NECK" and not kant:
                return None  # een arm of been zonder kant is geen gewricht dat we zeker herkennen
            woord = NAMEN[sleutel]
            naam = woord.capitalize() if not kant else f"{'Left' if kant == 'L' else 'Right'} {woord}"
            return sleutel, naam
    return None


def eindstop(grens, lo=30, hi=150):
    """(graden, kant) uit (min, max): de grootste kant, afgerond en tussen lo en hi; kant +1 of -1. None zonder grens
    of als de grootste kant onder 5 graden ligt (dan zegt de rig niets bruikbaars)."""
    if grens is None:
        return None
    mn, mx = grens
    kant = 1 if mx >= -mn else -1
    g = mx if kant == 1 else -mn
    if g < 5.0:
        return None
    return int(min(hi, max(lo, round(g)))), kant


def ander_kant(naam):
    """"Left knee" -> "Right knee" en andersom; None zonder kant (nek)."""
    for a, b in (("Left ", "Right "), ("Right ", "Left ")):
        if naam.startswith(a):
            return b + naam[len(a):]
    return None


def spiegel_stops(stops):
    """Spiegelen (hoofdchat 16 nov, onderzoek Thijs): {naam: stop of None} -> {naam: (stop, herkomst)}.

    Heeft maar één kant een grens in de rig (veel rigs zetten Limit Rotation alleen links), dan neemt de andere
    kant hetzelfde bereik, met herkomst "mirrored" in plaats van "preset". Een eigen grens gaat altijd voor; heeft
    geen van beide kanten een grens, dan blijft het preset. Buigkant blijft gelijk: een gespiegelde rig (Rigify,
    Mixamo, X-Axis Mirror) buigt aan beide kanten om dezelfde lokale X."""
    uit = {}
    for naam, stop in stops.items():
        if stop is not None:
            uit[naam] = (stop, "from rig")
            continue
        ander = ander_kant(naam)
        if ander is not None and stops.get(ander) is not None:
            uit[naam] = (stops[ander], "mirrored")
        else:
            uit[naam] = (None, "preset")
    return uit


# 1.2.13 (#859, VRoid AvatarSample_D, Blender 5.3): het gewone glTF-importeren (Bone Dir "Blender") laat elk bot
# van een .vrm recht omhoog wijzen, ook de armen in T-houding. De lidas uit de Y-as van het bot stond dan haaks op
# de onderarm: de elleboog mat 79 mm "breed" en 2 tot 3 mm "lang" en gaf Tight, op 400 mm hoog met een onderarm van
# 54 mm (GEZIEN). Staat het bot duidelijk scheef op de lijn naar zijn kind, dan wordt die lijn de lidas (kleinste
# draaiing van het hele assenkruis). Zo'n bot zegt niets over voor en achter, en deze avatar kijkt naar +Y: de elleboog
# boog dan naar de rug. Daarom kiest een elleboog op een scheef bot zonder grenzen de buigkant naar de voorkant van de
# figuur (figuur_voor, uit de voeten) en snijdt hij met omhulsel H, zoals het vangnet "gedraaid" (zonder H verloor de
# snede 14 tot 18% van het model, GEZIEN). Op 300 mm: 6 van 9 gewrichten in plaats van 3.
# Precies tegengesteld (een been met het bot omhoog) ligt op dezelfde lijn: dat werkte al en blijft zo.
SCHEEF_MIN, SCHEEF_MAX = 20.0, 170.0
def gewrichten(botnamen, meer=False, ouders=None):
    """Lijst [(botnaam, preset, naam)] in de volgorde van de botten, standaard alleen STANDAARD; één per naam.
    botnamen: alle botnamen van het skelet in de volgorde van de rig (Blender: armature.data.bones)."""
    botnamen = list(botnamen)
    uit, gezien = [], set()
    knie = knie_kanten(botnamen, ouders)
    for naam in botnamen:
        h = herken(naam, knie)
        if h is None or (not meer and h[0] not in STANDAARD) or h[1] in gezien:
            continue
        # Rigify heeft dezelfde naam als DEF-, ORG- en metarig: de eerste met een vervormend bot gaat voor.
        gezien.add(h[1])
        uit.append((naam, h[0], h[1]))
    return uit


def _eenheid(v):
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    return v / n if n > 0 else v


def _hoek(a, b):
    """Hoek in radialen tussen twee richtingen (zoals mathutils Vector.angle)."""
    return math.acos(max(-1.0, min(1.0, float(np.dot(_eenheid(a), _eenheid(b))))))


def _draai(van, naar, v):
    """v gedraaid met de kleinste draaiing die richting van op richting naar brengt (Vector.rotation_difference)."""
    van, naar = _eenheid(van), _eenheid(naar)
    as_ = np.cross(van, naar)
    s, c = np.linalg.norm(as_), float(np.dot(van, naar))
    if s < 1e-12:
        return np.asarray(v, dtype=float)
    k = as_ / s
    v = np.asarray(v, dtype=float)
    return v * c + np.cross(k, v) * s + k * np.dot(k, v) * (1 - c)


def naar_kind(kop, kind_koppen):
    """Richting van de botkop naar de verste kop van een kindbot (de volgende schakel van het lid), of None.
    kop en kind_koppen in wereldcoördinaten."""
    kop = np.asarray(kop, dtype=float)
    verst = None
    for p in kind_koppen:
        p = np.asarray(p, dtype=float)
        lengte = np.linalg.norm(p - kop)
        if lengte > 1e-6 and (verst is None or lengte > np.linalg.norm(verst - kop)):
            verst = p
    return None if verst is None else _eenheid(verst - kop)


def is_scheef(bot_m, kind_koppen):
    """Staat het bot SCHEEF_MIN tot SCHEEF_MAX graden scheef op de lijn naar zijn kind? Dan zegt zijn rol niets.
    bot_m: 4x4 wereldmatrix van het pose-bot (armature.matrix_world @ pose_bot.matrix)."""
    bot_m = np.asarray(bot_m, dtype=float)
    d = naar_kind(bot_m[:3, 3], kind_koppen)
    if d is None:
        return False
    by = _eenheid(bot_m[:3, 1])
    return SCHEEF_MIN <= math.degrees(_hoek(by, d)) <= SCHEEF_MAX


def _voet_som(voet_richtingen):
    som = np.zeros(3)
    for d in voet_richtingen:
        if d is not None:
            som += np.array((d[0], d[1], 0.0))
    return som


def figuur_voor(voet_richtingen):
    """Voorkant van de figuur uit de voeten: per voetbot onder een knie de richting enkel naar teen (naar_kind van
    de voet), vlak gemaakt. Zonder voeten -Y (de voorkant van Blender)."""
    som = _voet_som(voet_richtingen)
    return _eenheid(som) if np.linalg.norm(som) > 0.5 else np.array((0.0, -1.0, 0.0))


def heeft_voeten(voet_richtingen):
    """True als figuur_voor de voorkant echt uit de voeten haalde (niet de terugval -Y)."""
    return bool(np.linalg.norm(_voet_som(voet_richtingen)) > 0.5)


def buig_naar(m, voor):
    """Zelfde plek en lidas, in kwartslagen om de lidas gedraaid tot de buigkant het meest naar voor wijst."""
    m = np.asarray(m, dtype=float)
    voor = np.asarray(voor, dtype=float)
    h, buig = m[:3, 0].copy(), m[:3, 1].copy()
    beste = m
    for nh, nb in ((h, buig), (buig, -h), (-h, -buig), (-buig, h)):
        k = m.copy()
        k[:3, 0], k[:3, 1] = nh, nb
        if float(np.dot(nb, voor)) > float(np.dot(beste[:3, 1], voor)) + 1e-9:
            beste = k
    return beste


def cursor_matrix(bot_m, kind_koppen, kant=1, omgekeerd=False, precies=False):
    """Assenkruis van het gewricht: oorsprong op de botkop, X = scharnieras, Y = buigkant, Z = lidas (rechtshandig).
    Draaien om +X van het bot brengt de staart naar +Z, dus bij kant +1 is de buigkant +Z en de as -X.
    Staat het bot scheef op de lijn naar zijn kind (VRoid-import), dan wordt die lijn de lidas.
    omgekeerd=True (kogels, 8 dec, VRChat-FBX met elk bot omhoog): wijst het bot van zijn kind af (boven SCHEEF_MAX),
    dan een halve slag om de X-as van het bot. precies=True (terugval voor een kogel die mislukte): ook een klein
    verschil weg, lidas precies naar het kind. Gelijk aan click_joints/betaald/rig.py."""
    bot_m = np.asarray(bot_m, dtype=float)
    bx, by, bz = (_eenheid(bot_m[:3, i]) for i in range(3))
    d = naar_kind(bot_m[:3, 3], kind_koppen)
    if d is not None:
        hoek = math.degrees(_hoek(by, d))
        if omgekeerd and hoek > SCHEEF_MAX:
            by, bz = -by, -bz
            hoek = math.degrees(_hoek(by, d))
        if precies and 0.5 < hoek < SCHEEF_MIN:
            bx, bz = _eenheid(_draai(by, d, bx)), _eenheid(_draai(by, d, bz))
            by = d
        elif SCHEEF_MIN <= hoek <= SCHEEF_MAX:
            bx, bz = _eenheid(_draai(by, d, bx)), _eenheid(_draai(by, d, bz))
            by = d
    h, buig = (-bx, bz) if kant == 1 else (bx, -bz)
    uit = np.eye(4)
    uit[:3, 0], uit[:3, 1], uit[:3, 2] = h, buig, by
    uit[:3, 3] = bot_m[:3, 3]
    return uit


def schuif_uit_romp(straal_op, lengte, stap, naad_vrij=True):
    """Pro 1.1: hoe ver het snijvlak van een kogel langs het bot moet schuiven (vanaf de botkop) om uit de romp te
    komen. Riggers zetten de kop van dij en bovenarm in het bekken en de borst; een kogel daar krijgt een bolnaad zo
    groot als de romp (proef met armen: naad 31 mm in een been van 8 mm) en botst met alles. straal_op(t) geeft de
    grootste afstand van de botas tot de huid op t langs het bot (None buiten de mesh). Grens: 1,3 keer de kleinste
    straal op de eerste helft van het bot plus een stap. Geeft de eerste t waar het vlak en het kogelmidden (t + 0,84 keer de
    lidstraal, het midden ligt 1,4 r verder en r is 0,6 keer de lidstraal) allebei binnen de grens liggen; zoekt tot
    de helft van het bot, anders 0 (niets gevonden: dan zegt de kern zelf wat er misgaat)."""
    # Lidstraal: de kleinste gemeten straal op de eerste helft van het bot. Niet alleen halverwege: daar kan al de
    # sleuf van het scharnier verderop liggen (geen treffer; gezien op de Rigify-metarig, bovenarm van 29 mm).
    metingen = [straal_op(lengte * i / 20) for i in range(11)]
    metingen = [g for g in metingen if g is not None and g > 0]
    if not metingen:
        return 0.0
    lid = min(metingen)
    grens = 1.3 * lid + stap
    t = 0.0
    while t <= lengte / 2:
        a, b = straal_op(t), straal_op(t + 0.84 * lid)
        if a is not None and b is not None and a <= grens and b <= grens and (
                not naad_vrij or _naad_vrij(straal_op, t, lid, a, b, grens, stap)):
            return t
        t += stap
    return 0.0


def _naad_vrij(straal_op, t, lid, a, b, grens, stap):
    """Pro 1.1 (run 9): de bolnaad (straal: lidstraal plus marge, zie maat.zet_naad) mag niet in de romp steken.
    Anders laat `een_lid` de romp heel en houdt deel A een plat stuk romp binnen de naad, waar het lid na een paar
    graden tegenaan komt (toetsfiguur: heup ±14 in plaats van ±30, romp 7,5 mm boven het kogelmidden, naad 9,1).
    Toets twee punten terug vanaf het kogelmidden (richting botkop): halverwege en net voorbij de naad. Buiten de
    mesh (None) is vrij."""
    midden = t + 0.84 * lid
    naad = max(a, b) + 2 * stap  # 2 stappen = 1 mm: naadmarge 0,5 + speling 0,2 + halve speling + wat ruimte
    for terug in (0.5 * naad, naad + stap):
        if midden - terug < 0:
            continue  # voor de botkop: de kern meet daar zelf
        g = straal_op(midden - terug)
        if g is not None and g > grens:
            return False
    return True


def kogel_reden(sleutel, melding):
    """Pro 1.1 (run 16): een leesbare reden als een heup- of schouderkogel op geen enkele plek lukt en de kern alleen
    "too thin" of "nothing was cut" zegt. Gezien op AI-figuren van 150 mm (Meshy): de dijen raken elkaar tot vlak boven
    de knie en de dij is 35 tot 38 mm, korter dan kogel plus knie nodig hebben; een spleet tussen de benen hielp niet
    (proef run 16). Dan weet de koper waar hij moet bijsturen. Andere meldingen blijven zoals ze zijn."""
    if sleutel not in ("HIP", "SHOULDER", "NECK") or (melding or "nothing was cut") not in (
            "too thin here for a ball joint", "nothing was cut"):
        return melding
    if sleutel == "NECK":
        # 23 nov (Olaf, studio-figuren): "Neck (not placed)" zonder reden op 4 van 6 Quaternius-figuren (korte, dikke
        # nek in het hoofd, bot 14 mm op de knight).
        return "no clean spot for a neck ball (the neck is short or sits inside the head), place it by hand"
    if sleutel == "HIP":
        return "no clean spot for a hip ball on this thigh (legs touch or the thigh is short), place it by hand"
    return "no clean spot for a shoulder ball on this upper arm (arm touches the body or is short), place it by hand"


# Pro 1.2.4 (Olaf, 24 nov, kleding-figuur in 4.2, run 45295977807): de rechterknie mislukte op de plek op het bot met
# "overlap before they move", daarna kwamen noodplekken verder van het bot, en de lijst toonde de reden van de laatste
# ("Tight ... Try a spot further from the end"). Wie dat volgt, zoekt op de verkeerde plek. Mislukte de snede zelf op
# de eerste plek, dan is dat de echte reden en wint die. Andere eerste redenen (te dun, te dicht) laten de oude
# volgorde staan, want daar zeggen latere plekken vaak meer.
SNEDE_MIS = ("overlap before they move", "no watertight parts", "the cut failed")


def reden_eerste(eerste, laatste):
    """De reden voor de lijst: die van de eerste kandidaat als daar de snede zelf misging, anders de laatste."""
    if eerste and any(s in eerste.lower() for s in SNEDE_MIS):
        return eerste
    return laatste
