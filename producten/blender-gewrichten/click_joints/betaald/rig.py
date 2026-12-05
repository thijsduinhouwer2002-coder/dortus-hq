"""Pro 1.1 stap 2b "Figure from rig" (ontwerp-1.1.md): de rig lezen en per gekozen bot het juiste gewricht.

Botnamen: Rigify (metarig en DEF-/ORG-), Mixamo (elk voorvoegsel), MMD (Japans en Engels), en gewone namen
(upper_arm, forearm, thigh, shin, calf, knee, elbow, ...). De kant komt uit .L/_L/.R/_R/Left/Right. Standaard alleen schouders, ellebogen, heupen, knieën en de
nek; enkels via "More bones".

Per bot (pose-matrix in wereld, dus een geposeerde figuur telt zoals hij staat):
- snijpunt op de botkop, lidas langs het bot (kop naar staart), dus deel B is het lid voorbij het gewricht;
- scharnier: as langs de X-as van het bot (in Blender draait een knie of elleboog om de X-as van het bot);
  bereik uit Limit Rotation (X) of de IK-grenzen (X) van het pose-bot: de grootste kant wordt de eindstop
  (afgerond, 30 tot 150), en de kant bepaalt de buigkant: draaien om +X brengt de staart naar +Z van het bot.
  Geen grens in de rig: het preset (135 of 90), label "preset".
- kogel: het bereik meet de kern zelf; de rig zegt hier niets over, dus altijd label "preset".
"""
import math
import re

from mathutils import Matrix, Vector

STANDAARD = ("SHOULDER", "ELBOW", "HIP", "KNEE", "NECK")
NAMEN = {"SHOULDER": "shoulder", "ELBOW": "elbow", "HIP": "hip", "KNEE": "knee", "ANKLE": "ankle", "NECK": "neck"}
# Kern van de botnaam (kleine letters, zonder kant en voorvoegsel) -> preset
# 29 nov (#542, Retarget en MMD Tools): ook knee/elbow/ankle (CloudRig, gewone namen), neckLower (Daz 8) en de
# Japanse MMD-namen zoals MMD Tools ze standaard importeert (腕.L, ひじ.L, 足.L, ひざ.L, 足首.L, 首; 左/右 vooraan
# kan ook). 足 is bij MMD altijd het bovenbeen, dus de heup. 足D telt als 足 (zelfde plek), 足IK telt niet.
KERNEN = {
    "SHOULDER": ("upper_arm", "upperarm", "arm", "upper arm", "shldrbend", "shldr", "腕", "うで"),
    "ELBOW": ("forearm", "lowerarm", "lower_arm", "fore_arm", "lower arm", "forearmbend", "elbow", "ひじ", "肘"),
    "HIP": ("thigh", "upleg", "upperleg", "upper_leg", "up_leg", "upper leg", "thighbend", "足"),
    "KNEE": ("shin", "calf", "leg", "lowerleg", "lower_leg", "lower leg", "knee", "ひざ", "膝"),
    "ANKLE": ("foot", "ankle", "足首"),
    "NECK": ("neck", "spine.004", "spine_004", "neck_01", "neck01", "necktwist01", "neck1", "necklower", "首"),
}
# Een bot dat echt "knie" heet. Heeft dezelfde kant er een, dan is "leg" daar het bovenbeen (MMD in het Engels:
# Leg.L plus Knee.L), niet de knie (Mixamo: LeftUpLeg plus LeftLeg, geen knee). Zo doet Retarget het ook: eerst
# naar het hele skelet kijken (preset_handler.py r. 75 tot 104).
KNIE_ECHT = ("knee", "ひざ", "膝")
VOORVOEGSELS = ("def-", "org-", "mch-", "bip01 ", "bip ", "cc_base_", "j_bip_")
# 29 nov (#526): elk Mixamo-voorvoegsel. Alles tot en met de laatste ":" is een FBX-namespace (mixamorig:,
# mixamorig7:, Armature_mixamorig:); "mixamorig<cijfers>_" vooraan is dezelfde namespace met een _ (na export
# naar formaten zonder ":"). Rigify, Unreal, Daz, CC, VRoid en ARP hebben geen ":", dus die blijven gelijk.
_MIXAMO_ = re.compile(r"^mixamorig\d*_")
# 16 nov run 13: ook Unreal (upperarm_l, calf_l, neck_01), Character Creator (CC_Base_L_Upperarm), VRoid
# (J_Bip_L_UpperArm), 3ds Max Biped (Bip01 L Thigh) en Daz (lShldrBend, lForearmBend, lThighBend, lShin).


def snipper_tekst(n):
    """Melding voor de koper als Make watertight losse snippers wegliet (Daan #921 kan); leeg bij 0."""
    if n <= 0:
        return ""
    return (f"{n} loose bit{'s' if n > 1 else ''} thinner than the voxel left out (a thin skirt or frill: "
            "give it thickness or lower the voxel to keep it)")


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
    for v in VOORVOEGSELS:
        if n.startswith(v):
            n = n[len(v):]
    kant = ""
    m = re.match(r"^([lrc])[._ ]", n)  # kant vooraan: "l_upperarm" (CC, VRoid), "l thigh" (Biped); c = midden
    if m:
        return ("" if m.group(1) == "c" else m.group(1).upper()), n[m.end():].strip("._ ")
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


def knie_kanten(botnamen):
    """De kanten ("L", "R") met een bot dat echt knie heet (zie KNIE_ECHT), plus OPENPOSE als het skelet OpenPose is."""
    uit = set()
    for b in botnamen:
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


def gewrichten(armature, meer=False):
    """Lijst [(botnaam, preset, naam)] in de volgorde van de botten, standaard alleen STANDAARD; één per naam."""
    uit, gezien = [], set()
    knie = knie_kanten(b.name for b in armature.data.bones)
    for bot in armature.data.bones:
        h = herken(bot.name, knie)
        if h is None or (not meer and h[0] not in STANDAARD) or h[1] in gezien:
            continue
        # Rigify heeft dezelfde naam als DEF-, ORG- en metarig: de eerste met een vervormend bot gaat voor.
        gezien.add(h[1])
        uit.append((bot.name, h[0], h[1]))
    return uit


def grens_x(pose_bot):
    """(min, max) in graden om de X-as van het bot uit de rig, of None. Limit Rotation gaat voor de IK-grenzen."""
    for c in pose_bot.constraints:
        # Alleen in de eigen ruimte van het bot (LOCAL) is X de buigas; een grens in wereldruimte zegt dat niet.
        if (c.type == "LIMIT_ROTATION" and getattr(c, "use_limit_x", False) and not c.mute
                and getattr(c, "owner_space", "LOCAL") == "LOCAL"):
            return math.degrees(c.min_x), math.degrees(c.max_x)
    if getattr(pose_bot, "use_ik_limit_x", False):
        return math.degrees(pose_bot.ik_min_x), math.degrees(pose_bot.ik_max_x)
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


def naar_kind(armature, pose_bot):
    """Richting van de botkop naar de verste kop van een kindbot (de volgende schakel van het lid), of None."""
    mw = armature.matrix_world
    kop = mw @ pose_bot.head
    verst = None
    for kind in pose_bot.children:
        p = mw @ kind.head
        if (p - kop).length > 1e-6 and (verst is None or (p - kop).length > (verst - kop).length):
            verst = p
    return None if verst is None else (verst - kop).normalized()


def is_scheef(armature, pose_bot):
    """Staat het bot SCHEEF_MIN tot SCHEEF_MAX graden scheef op de lijn naar zijn kind? Dan zegt zijn rol niets."""
    d = naar_kind(armature, pose_bot)
    if d is None:
        return False
    by = ((armature.matrix_world @ pose_bot.matrix).to_3x3() @ Vector((0, 1, 0))).normalized()
    return SCHEEF_MIN <= math.degrees(by.angle(d)) <= SCHEEF_MAX


def figuur_voor(armature, lijst):
    """Voorkant van de figuur uit de voeten: vanaf elk kniebot het voetbot, en daarvan de richting enkel naar teen,
    vlak gemaakt. Zonder voeten -Y (de voorkant van Blender, zoals voorheen)."""
    som = Vector((0.0, 0.0, 0.0))
    for botnaam, sleutel, _naam in lijst:
        pb = armature.pose.bones.get(botnaam)
        if sleutel != "KNEE" or pb is None:
            continue
        for voet in pb.children:
            d = naar_kind(armature, voet)
            if d is not None:
                som += Vector((d.x, d.y, 0.0))
    return som.normalized() if som.length > 0.5 else Vector((0.0, -1.0, 0.0))


def heeft_voeten(armature, lijst):
    """True als figuur_voor de voorkant echt uit de voeten haalde (niet de terugval -Y)."""
    som = Vector((0.0, 0.0, 0.0))
    for botnaam, sleutel, _naam in lijst:
        pb = armature.pose.bones.get(botnaam)
        if sleutel == "KNEE" and pb is not None:
            for voet in pb.children:
                d = naar_kind(armature, voet)
                if d is not None:
                    som += Vector((d.x, d.y, 0.0))
    return som.length > 0.5


def buig_naar(m, voor):
    """Zelfde plek en lidas, in kwartslagen om de lidas gedraaid tot de buigkant het meest naar voor wijst."""
    h, buig = m.col[0].to_3d(), m.col[1].to_3d()
    beste = m
    for nh, nb in ((h, buig), (buig, -h), (-h, -buig), (-buig, h)):
        k = m.copy()
        k.col[0][:3] = nh
        k.col[1][:3] = nb
        if nb.dot(voor) > beste.col[1].to_3d().dot(voor) + 1e-9:
            beste = k
    return beste


def cursor_matrix(armature, pose_bot, kant=1):
    """Matrix voor de 3D-cursor: oorsprong op de botkop, X = scharnieras, Y = buigkant, Z = lidas (rechtshandig).
    Draaien om +X van het bot brengt de staart naar +Z, dus bij kant +1 is de buigkant +Z en de as -X."""
    m = armature.matrix_world @ pose_bot.matrix
    bx = (m.to_3x3() @ Vector((1, 0, 0))).normalized()
    by = (m.to_3x3() @ Vector((0, 1, 0))).normalized()
    bz = (m.to_3x3() @ Vector((0, 0, 1))).normalized()
    d = naar_kind(armature, pose_bot)
    if d is not None:
        hoek = math.degrees(by.angle(d))
        if SCHEEF_MIN <= hoek <= SCHEEF_MAX:
            q = by.rotation_difference(d)
            bx, by, bz = (q @ bx).normalized(), d, (q @ bz).normalized()
    h, buig = (-bx, bz) if kant == 1 else (bx, -bz)
    uit = Matrix.Identity(4)
    for i, v in enumerate((h, buig, by)):
        uit.col[i][:3] = v
    uit.col[3][:3] = m.to_translation()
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


# ---------- Operator "Figure from rig" (bpy alleen hieronder, zodat de naamregels zonder Blender te toetsen zijn) ----------
import bpy  # noqa: E402
from bpy.props import BoolProperty  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402


def zoek_armature(mesh):
    """De armature van de mesh: uit een Armature-modifier, anders de ouder."""
    for mod in getattr(mesh, "modifiers", []):
        if mod.type == "ARMATURE" and mod.object is not None:
            return mod.object
    p = mesh.parent
    return p if p is not None and p.type == "ARMATURE" else None


def _snijpunten(bvh, punt, richting):
    """Hoe vaak een straal vanuit het punt de huid kruist (oneven: binnen)."""
    n, start = 0, punt.copy()
    for _ in range(200):
        plek, _nrm, _i, _afst = bvh.ray_cast(start, richting)
        if plek is None:
            break
        n += 1
        start = plek + richting * 1e-4
    return n


def binnen(ob, punt, dg):
    """Ligt het punt (wereld) in de mesh? Dichtstbijzijnde punt op de huid en de richting van de normaal."""
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        mw = ob.matrix_world
        punten = [mw @ v.co for v in me.vertices]
        bvh = BVHTree.FromPolygons(punten, [tuple(p.vertices) for p in me.polygons])
    finally:
        ev.to_mesh_clear()
    plek, normaal, _i, afst = bvh.find_nearest(punt)
    if plek is None:
        return False, None
    return (punt - plek).dot(normaal) < 0, afst


def binnen_streng(ob, punt, dg):
    """Strengere versie voor het vangnet (run 17). Het teken van de normaal op het dichtstbijzijnde punt is willekeurig
    als dat punt op een rand of hoek van een boolean-naad ligt; in de CI (5.2.3) lag zo een punt van het onderbeen
    "binnen" de romp en weigerde de rechterheup op Rigify vals ("both arms"). Hier moet ook een straaltelling in drie
    scheve richtingen (oneven is binnen, meerderheid) het zeggen. Niet voor deel_met: op een Make watertight-kopie
    met overlappende schillen klopt de straaltelling niet (4.2.23, man_backpack: linkerknie viel weg)."""
    ok, _afst = binnen(ob, punt, dg)
    if not ok:
        return False
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        mw = ob.matrix_world
        bvh = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    finally:
        ev.to_mesh_clear()
    richtingen = (Vector((0.5774, 0.5774, 0.5774)), Vector((-0.7071, 0.1, -0.7)).normalized(),
                  Vector((0.13, -0.98, 0.17)).normalized())
    return sum(_snijpunten(bvh, punt, r) % 2 for r in richtingen) >= 2


def bvh_van(ob, dg):
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        mw = ob.matrix_world
        return BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    finally:
        ev.to_mesh_clear()


def kogel_schuif(context, doel, m, lengte):
    """Kandidaten voor de cursor-matrix m van een kogel, met de oorsprong langs de lidas (kolom 2) uit de romp
    geschoven: eerst zo ver dat ook de bolnaad buiten de romp blijft (vol bereik), dan alleen vlak en kogelmidden
    buiten de romp (kleiner bereik, maar meer ruimte tot de knie). Lijst van (matrix, mm), zonder dubbele."""
    from .. import passing
    bvh = bvh_van(doel, context.evaluated_depsgraph_get())
    from ..eigenschappen import eenheid_per_mm
    u = eenheid_per_mm(context.scene)

    def straal_op(t):
        f = m.copy()
        f.col[3][:3] = m.to_translation() + m.col[2].to_3d().normalized() * t
        return passing.grootste_straal(bvh, f, (0.0,), n=24)

    t_vrij = schuif_uit_romp(straal_op, lengte, 0.5 * u, naad_vrij=True)
    t_oud = schuif_uit_romp(straal_op, lengte, 0.5 * u, naad_vrij=False)
    # Run 11: ook de plekken daartussen, per halve mm terug naar de romp. Op de Rigify-metarig is de plek met de
    # bolnaad vrij net te dicht bij de knie en botst de oude plek met de romp; ergens ertussen kan het passen.
    stappen = [t_vrij]
    t = t_vrij - 0.5 * u
    while t > t_oud + 1e-6 and len(stappen) < 8:
        stappen.append(t)
        t -= 0.5 * u
    stappen.append(t_oud)
    # 23 nov (Olaf, robot studio-2: lokaal 9 gewrichten, CI 8): dezelfde heupsnede gaf op een AMD-processor delen
    # die al in rust 1110 driehoeken overlappen ("blocked"), op een Intel-processor een gave heup (GEZIEN, run
    # 45206324187, meetregels DIAGMESH). De snede valt op zo'n plek per processor net anders uit. Als laatste
    # kandidaat daarom dezelfde plek 0,3 mm verder het lid in: komt alleen aan de beurt na een weigering, dus een
    # figuur waar het al lukte merkt niets.
    if t_vrij + 0.3 * u < 0.5 * lengte:
        stappen.append(t_vrij + 0.3 * u)
    uit = []
    for t in stappen:
        if any(abs(t / u - mm) < 1e-6 for _m, mm in uit):
            continue
        k = m.copy()
        o = m.to_translation() + m.col[2].to_3d().normalized() * t
        # Run 21 (17 nov): het kogelmidden in het midden van de doorsnede. Riggers zetten de heup en de schouder
        # vaak aan de rand van het lid (MakeHuman-mens 220 mm: dij 20,7 mm breed, maar het bot 2,8 mm van de
        # huid), en de automatische maat kiest dan een kogel van 2 tot 2,5 mm in een dij van 21 mm: hij past
        # (Good fit), maar breekt bij de eerste keer poseren.
        c = midden_doorsnede(bvh, o, k, u)
        k.col[3][:3] = c if c is not None else o
        uit.append((k, t / u))
    return uit


def midden_doorsnede(bvh, o, m, u):
    """Punt o in het midden van de doorsnede dwars op de lidas (kolom 2 van m): langs kolom 0 en 1 naar het midden
    tussen de twee huidtreffers, twee keer. None als een straal niets raakt of het punt buiten de mesh valt."""
    for _ in range(2):
        for kol in (0, 1):
            w = m.col[kol].to_3d().normalized()
            a, b = bvh.ray_cast(o, w), bvh.ray_cast(o, -w)
            if a[0] is None or b[0] is None:
                return None
            o = o + w * (a[3] - b[3]) / 2
    return o if _binnen_bvh(bvh, o) else None


def scharnier_plekken(context, doel, m, lengte, factoren=(0.0, 0.1, 0.2)):
    """Pro 1.1 (17 nov run 18): kandidaten voor een scharnier. Rigs zetten het bot van knie en elleboog vaak niet in
    het midden van het lid (MakeHuman-mens op 180 mm: elleboog 2,75 mm tot de voorkant en 6,55 tot de achterkant),
    en het scharnier meet de dikte als de kortste kant (scharnier_vorm.maten). Daarom eerst de botkop in het midden
    van de doorsnede (langs de scharnieras en de buigkant), dan dezelfde plek iets verder het onderste lid in (10 en
    20% van het bot), waar onderarm en scheen meestal dikker zijn. Lijst van (matrix, mm langs het lid)."""
    from ..eigenschappen import eenheid_per_mm
    bvh = bvh_van(doel, context.evaluated_depsgraph_get())
    u = eenheid_per_mm(context.scene)
    as_l = m.col[2].to_3d().normalized()
    uit = [(m, 0.0)]
    for f in factoren:
        o = m.to_translation() + as_l * f * lengte
        for _ in range(2):  # twee keer: na de eerste schuif ligt het midden langs de andere as iets anders
            for kol in (0, 1):
                w = m.col[kol].to_3d().normalized()
                a, b = bvh.ray_cast(o, w), bvh.ray_cast(o, -w)
                if a[0] is None or b[0] is None:
                    break
                o = o + w * (a[3] - b[3]) / 2
        if not _binnen_bvh(bvh, o):
            continue
        k = m.copy()
        k.col[3][:3] = o
        if all((k.to_translation() - x.to_translation()).length > 0.2 * u for x, _mm in uit):
            uit.append((k, f * lengte / u))
    return uit


HEUP_STAND = 90  # vorm van het scharnier (keuze 90, 115 of 135)
HEUP_GRADEN = 60  # eindstop: lopen en stappen; 90 (zitten) haalde te veel van het bekken weg (verlies 6,3%, GEZIEN)


def benen_los(context, doel, arm, pb, u):
    """1.2.15 (#881): raken de dijen elkaar (VRoid na Make watertight), dan raakt elke heupsnede ook de andere dij.
    Eén keer per deel: een dunne spleet in het midden tussen de benen, van net boven de knie tot het kruis (het
    laagste punt op de middenlijn dat binnen de mesh ligt). Zonder kruis onder de heup: niets doen."""
    fig = doel.get("cj_figuur", doel.name)
    if context.scene.get("cj_benen_los") == fig:  # één keer per figuur: na de eerste heup is het deel een nieuw object
        return
    context.scene["cj_benen_los"] = fig
    mw = arm.matrix_world
    heup = mw @ pb.head
    knie = min([mw @ c.head for c in pb.children], key=lambda v: v.z, default=None)
    if knie is None:
        return
    x_mid = mw.translation.x
    bvh = bvh_van(doel, context.evaluated_depsgraph_get())
    stap = 0.5 * u
    z, kruis = knie.z + 2 * u, None
    # #953 (Sendagaya Shino, 30 cm): daar ligt het kruis boven de heupkop (VRoid, Temperance), dus de zoektocht tot de
    # heupkop vond niets, kwam er geen spleet en nam de heupsnede via de brug in het kruis beide dijen mee
    # (GEZIEN exploded.jpg #932). Nu tot 30% van de dij boven de heupkop.
    while z < heup.z + 0.3 * (heup.z - knie.z):
        if _binnen_bvh(bvh, Vector((x_mid, heup.y, z))):
            kruis = z
            break
        z += stap
    if kruis is not None and kruis <= knie.z + 3 * u:
        # #953 (Sendagaya Shino, 30 cm): de dijen raken elkaar tot aan de knie, dan ligt de middenlijn meteen boven
        # de knie al binnen en is er geen kruis te vinden. Toen kwam er geen spleet, en de heupsnede nam beide dijen
        # mee. Nu de spleet tot een kwart onder de heupkop (VRoid: ruim onder het bekken).
        kruis = heup.z - 0.25 * (heup.z - knie.z)
    if kruis is None or kruis <= knie.z + 3 * u:
        return
    context.scene["cj_kruis_z"] = kruis  # heup_scharnier zoekt alleen onder het kruis
    breed = max(0.6, 2 * context.scene.click_joints.speling_mm) * u
    onder, boven = knie.z + 2 * u, kruis + 0.5 * u
    me = bpy.data.meshes.new("cj_spleet")
    import bmesh as _bm
    b = _bm.new()
    _bm.ops.create_cube(b, size=1.0)
    b.to_mesh(me)
    b.free()
    gat = bpy.data.objects.new("cj_spleet", me)
    context.scene.collection.objects.link(gat)
    gat.location = (x_mid, heup.y, (onder + boven) / 2)
    gat.scale = (breed, 80 * u, boven - onder)
    context.view_layer.update()
    oud_data = doel.data.copy()  # terug als de spleet de mesh openbreekt
    mod = doel.modifiers.new("cj_spleet", "BOOLEAN")
    mod.operation, mod.object, mod.solver = "DIFFERENCE", gat, "EXACT"
    for o in [o for o in context.view_layer.objects if o is not None]:
        o.select_set(False)
    doel.select_set(True)
    context.view_layer.objects.active = doel
    for m in list(doel.modifiers):  # alleen de spleet toepassen; een Armature-modifier blijft staan
        if m.name != "cj_spleet":
            continue
        bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.data.objects.remove(gat)
    bpy.data.meshes.remove(me)
    from ..gesloten import is_gesloten
    if not is_gesloten(doel)[0]:  # toets rig_omhoog: de spleet gaf open randen; dan geen spleet
        kapot = doel.data
        doel.data = oud_data
        bpy.data.meshes.remove(kapot)
        context.scene.pop("cj_kruis_z", None)
        return
    bpy.data.meshes.remove(oud_data)


def heup_scharnier(context, arm, pb, mesh, fig, lengte, voorkant, naam, herkomst):
    """1.2.15 (#881): heup als scharnier, buigkant naar de voorkant van de figuur (de dij gaat naar voren), op 10 tot
    40% van het dijbot. Elke plek met een los stuk of verlies boven VERLOREN_MAX wordt teruggedraaid. Geeft
    (ok, matrix, nieuwe delen)."""
    from . import figuur
    from ..eigenschappen import eenheid_per_mm
    u = eenheid_per_mm(context.scene)
    m0 = buig_naar(cursor_matrix(arm, pb, 1), voorkant)
    delen = [o for o in context.scene.objects if o.type == "MESH" and o.visible_get()
             and (o is mesh or o.get("cj_figuur") == fig)]
    doel = deel_met(context, delen, m0.to_translation() + m0.col[2].to_3d().normalized() * 0.25 * lengte)
    if doel is None:
        return False, None, None
    benen_los(context, doel, arm, pb, u)
    context.view_layer.update()
    cursor = context.scene.cursor
    # Het dijbot kan kort zijn (VRoid met Temperance: 13 mm op een figuur van 300 mm, GEZIEN): reken met de afstand
    # tot de knie (kop van het kindbot) en zoek op 10 tot 35% daarvan, waar de dij los van het bekken staat.
    mw = arm.matrix_world
    dij = max([((mw @ c.head) - (mw @ pb.head)).length for c in pb.children] + [lengte])
    plekken = scharnier_plekken(context, doel, m0, dij, (0.10, 0.15, 0.20, 0.25, 0.30, 0.35))[1:]
    kruis = context.scene.get("cj_kruis_z")
    if kruis is not None:  # boven het kruis zitten de dijen nog aan elkaar: daar raakt de snede ook de andere dij
        plekken = [p for p in plekken if p[0].to_translation().z < kruis - 1.0 * u]
    def probeer(mk):
        for o in [o for o in context.view_layer.objects if o is not None]:
            o.select_set(False)
        doel.select_set(True)
        context.view_layer.objects.active = doel
        cursor.rotation_mode = "QUATERNION"
        cursor.matrix = mk
        voor = {o.name for o in bpy.data.objects}
        ok, _melding, nieuw = figuur.plaats_gewricht(context, "HIP", naam, HEUP_GRADEN, herkomst,
                                                     soort_over=("HINGE", HEUP_STAND))
        if not ok:
            return None, voor, None
        kapot = any(stukken(d) > 1 for d in nieuw or [] if d.get("cj_deel") in ("A", "B") and d.type == "MESH")
        if not kapot:  # #953 (Shino): de snede nam beide dijen mee (benen raken elkaar), dus geen eigen been
            from .heup_lijm import beide_dijen
            kapot = beide_dijen(context, arm, [d for d in nieuw or [] if d.get("cj_deel") in ("A", "B")]) is not None
        verlies = verloren_stuk(context, doel, nieuw, mk.to_translation(), max(0.6 * lengte, 15 * u))
        if kapot or verlies > VERLOREN_MAX:
            draai_terug(context, doel, voor)
            return None, voor, None
        return nieuw, voor, heup_bereik(nieuw)

    # 1.2.15 (#881, run 3): de eerste plek die lukt is niet altijd de beste. Op AvatarSample_D (300 mm) gaf de eerste plek
    # van de rechterheup 0 tot 28 graden tegen 60 links (GEZIEN). Haalt een plek de eindstop niet (op 5 graden na),
    # dan onthouden, terugdraaien en de volgende plekken ook proberen; aan het eind de plek met het grootste bereik.
    beste = None  # (graden, mk)
    for mk, _mm in plekken:
        nieuw, voor, g = probeer(mk)
        if nieuw is None:
            continue
        if g is None or g >= HEUP_GRADEN - 5:
            return True, mk, nieuw
        if beste is None or g > beste[0]:
            beste = (g, mk)
        draai_terug(context, doel, voor)
    if beste is not None:
        nieuw, _voor, _g = probeer(beste[1])
        if nieuw is not None:
            return True, beste[1], nieuw
    return False, None, None


def heup_bereik(nieuw):
    """Gemeten bereik (graden) van een net geplaatst heupscharnier, of None als het niet gemeten is."""
    for d in nieuw or []:
        if d.get("cj_soort") == "SCHARNIER" and d.get("cj_bereik_graden") is not None:
            return float(d["cj_bereik_graden"])
    return None


def gedraaid(m, voor=Vector((0, -1, 0))):
    """Pro 1.1 (22 nov, Chris: Quaternius-monsters): dezelfde plek met het scharnier 90 graden om de lidas gedraaid.
    Game-rigs in T-houding zetten de X-as van de onderarm vaak voor-achter, dan buigt de elleboog omhoog en haalt de
    snede een stuk van het hoofd weg (Yeti 150 mm: 16% van de punten kwijt, alles boven z 126 mm, GEZIEN). Gedraaid
    buigt hij horizontaal. Eerst de stand die naar voren buigt (Blender: voorkant is -Y), dan de andere. Rechtshandig:
    (h, buig, lid) naar (buig, -h, lid) of (-buig, h, lid)."""
    h, buig = m.col[0].to_3d(), m.col[1].to_3d()
    uit = []
    for nh, nb in ((buig, -h), (-buig, h)):
        k = m.copy()
        k.col[0][:3] = nh
        k.col[1][:3] = nb
        uit.append(k)
    uit.sort(key=lambda k: -k.col[1].to_3d().dot(voor))
    return uit


def _binnen_bvh(bvh, punt):
    richtingen = (Vector((0.5774, 0.5774, 0.5774)), Vector((-0.7071, 0.1, -0.7)).normalized(),
                  Vector((0.13, -0.98, 0.17)).normalized())
    return sum(_snijpunten(bvh, punt, r) % 2 for r in richtingen) >= 2


BUUR = {"shoulder": "elbow", "hip": "knee"}


def geen_ruimte(melding, naam, bot_mm):
    """Pro 1.1 (run 11): een eerlijke reden als een kogel "too close" krijgt omdat het bot te kort is. De kern zegt dan
    "keep 99 mm apart" (Rigify-metarig: bovenarm 29 mm, de bolnaad van een kogel in de borst is zo groot als de romp),
    en dat helpt een koper niet. Is de nodige afstand langer dan het bot, dan: geen plek op dit bot naast de elleboog
    of knie. Anders None (de oude melding blijft)."""
    import re
    m = re.search(r"too close to another joint, keep (\d+) mm apart", melding or "")
    # Run 16: ook als de afstand meer dan 0,8 keer het bot is. De kogel moet uit de romp (op AI-figuren pas na ±40%
    # van de dij), dus "keep 36 mm apart" op een dij van 38 mm past nooit (man_backpack, Meshy).
    if not m or int(m.group(1)) <= 0.8 * bot_mm:
        return None
    kern = naam.split()[-1].lower()
    buur = BUUR.get(kern, "next joint")
    return (f"no room on this {bot_mm:.0f} mm bone for a ball joint next to the {buur}, "
            f"place it by hand or give the {buur} a smaller range")


def kogel_vast(nieuw):
    """Pro 1.1 vangnet: True als een net geplaatste kogel volgens de beweegproef (vrijwel) niet kan bewegen
    (paneel "±0° (blocked)"). Zonder gemeten delen: False (dan beslist de rest, zoals voorheen)."""
    from .figuur import graden
    for d in nieuw or []:
        if d.get("cj_deel") in ("A", "B") and d.get("cj_soort", "KOGEL") == "KOGEL":
            _s, g = graden(d)
            return g is not None and g < 1.0
    return False


VERLOREN_MAX = 0.06  # grens van verloren_stuk, voor scharnier en (sinds 1.2.3) kogel

# #858 (Daan, Short 66): elke snede plakte _A of _B aan de naam van het gesneden deel, dus na Figure from rig heette
# de romp "Dog_A_A_A_A_A_A_A_A_A" (paneel en STL-naam). Nu krijgt elk deel een lid: het stuk voorbij het gewricht
# het lid onder dat gewricht, het andere stuk houdt het lid van het gesneden deel (eerst "body"). Na de knop heten
# de zichtbare delen "<figuur> <lid>", bijvoorbeeld "Dog body", "Dog left shin".
LID_ONDER = {"SHOULDER": "upper arm", "ELBOW": "forearm", "HIP": "thigh", "KNEE": "shin", "ANKLE": "foot",
             "NECK": "head"}


def lid_naam(sleutel, naam):
    """"left shin" voor ("KNEE", "Left knee"), "head" voor ("NECK", "Neck"), of None bij een onbekend gewricht."""
    woord = LID_ONDER.get(sleutel)
    if woord is None:
        return None
    eerste = (naam or "").split(" ", 1)[0].lower()
    return f"{eerste} {woord}" if eerste in ("left", "right") else woord


def basis_naam(fig):
    """Naam van de figuur zonder wat de knoppen er zelf aan plakten: "Dog_gesloten_A_A" -> "Dog"."""
    uit = fig
    while True:
        kort = re.sub(r"(_gesloten|_[AB])$", "", uit)
        if kort == uit or not kort:
            return uit
        uit = kort


def ver_langs(punten, punt, richting):
    """Index van het punt dat het verst langs richting voorbij punt ligt (het midden van het lid voorbij het gewricht)."""
    return max(range(len(punten)), key=lambda i: (punten[i] - punt).dot(richting))
KLEINE_KOGEL_MIN_MM = 3.0  # #953: de schouder probeert geen kogel kleiner dan dit (breekt bij poseren)
KOGEL_MIN_DEEL = 0.4  # kleinste kogel (diameter) als deel van de breedte van het lid bij de snede


def kogel_te_klein(nieuw, u):
    """Pro 1.1 (run 21): True als de automatische maat een kogel koos die veel kleiner is dan het lid (diameter onder
    0,4 keer de breedte bij de snede). Gezien op de MakeHuman-mens: kogel van 2,5 mm in een dij van 20,7 mm, Good
    fit volgens de wand, maar zo'n kogel breekt bij het poseren. Zonder gegevens: False."""
    for d in nieuw or []:
        if d.get("cj_deel") in ("A", "B") and d.get("cj_soort", "KOGEL") == "KOGEL":
            b, r = float(d.get("cj_breedte_mm", -1.0)), float(d.get("cj_kogel_r", 0.0)) / u
            return b > 0 and 2 * r < KOGEL_MIN_DEEL * b
    return False


def stukken(ob):
    """Aantal losse stukken (via gedeelde randen) van een mesh-object."""
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    gezien, n = set(), 0
    for v in bm.verts:
        if v.index in gezien:
            continue
        n += 1
        rij = [v]
        gezien.add(v.index)
        while rij:
            w = rij.pop()
            for e in w.link_edges:
                o = e.other_vert(w)
                if o.index not in gezien:
                    gezien.add(o.index)
                    rij.append(o)
    bm.free()
    return n


def verloren_stuk(context, bron, nieuw, centrum, straal, n=400):
    """Pro 1.1 vangnet (17 nov run 19, Blender 4.2.23): na een gelukte scharniersnede kan een ver lid helemaal weg
    zijn (toetsfiguur met armen: de rechterscheen zat in geen enkel deel meer, daarna "joint outside the mesh").
    Neem tot n punten van de bron, 0,6 mm naar binnen geschoven; buiten een bol rond het gewricht moet elk punt in een
    van de nieuwe delen liggen. Geeft het deel van de punten dat nergens ligt (0.0 tot 1.0). Gemeten 17 nov: een
    verloren scheen 9 tot 12%; Make watertight-kopieën (knight_yellow) 3 tot 6% door binnenschillen die de UNION
    terecht weghaalt. Daarom de grens 6%."""
    from ..eigenschappen import eenheid_per_mm
    delen = [d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")]
    if not delen or not bron.data.vertices:
        return 0.0
    dg = context.evaluated_depsgraph_get()
    bvhs = [bvh_van(d, dg) for d in delen]
    eigen = bvh_van(bron, dg)
    u = eenheid_per_mm(context.scene)
    mw, rot = bron.matrix_world, bron.matrix_world.to_3x3()
    vs = bron.data.vertices
    stap = max(1, len(vs) // n)
    geteld = mis = 0
    for v in list(vs)[::stap]:
        p = mw @ v.co - (rot @ v.normal).normalized() * 0.6 * u
        if (p - centrum).length < straal:
            continue
        plek, normaal, _i, _a = eigen.find_nearest(p)
        if plek is None or (p - plek).dot(normaal) >= 0:
            continue  # de toets zegt zelfs in de bron "buiten" (dunne stof, overlappende schillen): niet meetellen
        geteld += 1
        for bvh in bvhs:
            plek, normaal, _i, _a = bvh.find_nearest(p)
            if plek is not None and (p - plek).dot(normaal) < 0:
                break
        else:
            mis += 1
    return mis / geteld if geteld else 0.0


def kogel_fout(context, armature, naam, nieuw):
    """Pro 1.1 vangnet (run 14, echte Meshy-figuren): een kogel die meer dan zijn eigen lid meeneemt of een los stuk
    achterlaat is kapot, ook als de delen gesloten zijn. Gezien op knight_yellow: de heupkogel nam beide benen mee (de
    tuniek verbindt ze) en liet een blokje van 5 mm in het kruis achter. Geeft een melding, of None als het goed is.
    Meer dan zijn lid: deel B (het lid voorbij het gewricht) bevat de kop van een herkend bot van de andere kant."""
    delen = [d for d in nieuw or [] if d.get("cj_deel") in ("A", "B") and d.type == "MESH"]
    for d in delen:
        if stukken(d) > 1:
            return "the cut left a loose piece here, place it by hand"
    ander = ander_kant(naam)
    if not delen or ander is None:
        return None
    andere_kant = ander.split()[0]  # "Left" of "Right"
    dg = context.evaluated_depsgraph_get()
    # Het lid is het deel waar het eigen bot (op driekwart) in ligt, niet vast deel B: welke kant A of B heet hangt
    # aan de stand van de cursor, en in 5.2.3 was B bij de linkerheup de romp (run 15: vals "both arms").
    knie = knie_kanten(pb.name for pb in armature.pose.bones)
    eigen = next((pb for pb in armature.pose.bones if (herken(pb.name, knie) or (None, ""))[1] == naam), None)
    b = None
    if eigen is not None:
        mw = armature.matrix_world
        p = mw @ (eigen.head + 0.75 * (eigen.tail - eigen.head))
        b = next((d for d in delen if binnen_streng(d, p, dg)), None)
    if b is None:
        return None
    # Alleen botten van hetzelfde soort lid tellen (een heup kan geen arm meenemen; run 17 gaf vals "both arms").
    benen = ("HIP", "KNEE", "ANKLE")
    eigen_soort = (herken(eigen.name, knie) or ("",))[0]
    for pb in armature.pose.bones:
        h = herken(pb.name, knie)
        if h is None or not h[1].startswith(andere_kant + " "):
            continue
        if (h[0] in benen) != (eigen_soort in benen):
            continue
        if binnen_streng(b, armature.matrix_world @ pb.head, dg):
            limb = "legs" if h[0] in ("HIP", "KNEE", "ANKLE") else "arms"
            return f"the cut would take both {limb} (they touch here), place it by hand"
    return None


def _beide_dijen(context, arm, nieuw):
    """#953: True als een van de twee nieuwe delen beide dijen bevat."""
    from .heup_lijm import beide_dijen
    return beide_dijen(context, arm, [d for d in nieuw or [] if d.get("cj_deel") in ("A", "B")]) is not None


def draai_terug(context, bron, voor):
    """Haal alles weg wat de laatste snede maakte (objecten die niet in `voor` stonden) en zet de bron terug."""
    for ob in [o for o in bpy.data.objects if o.name not in voor]:
        me = ob.data if ob.type == "MESH" else None
        bpy.data.objects.remove(ob, do_unlink=True)
        if me is not None and me.users == 0:
            bpy.data.meshes.remove(me)
    bron.hide_set(False)
    bron.pop("cj_te_dicht_mm", None)
    bron.pop("cj_weigering", None)
    context.view_layer.update()


def kogels_van_figuur(scene, fig):
    """Alle zichtbare kogeldelen B van de figuur (elke kogel één keer)."""
    return [o for o in scene.objects if o.type == "MESH" and o.visible_get() and o.get("cj_figuur") == fig
            and o.get("cj_deel") == "B" and o.get("cj_soort", "KOGEL") == "KOGEL" and o.get("cj_buig_graden")]


def kogel_heel(context, fig, b, marge=0.5):
    """Pro 1.1 (run 21): meet de beweegproef van kogel b opnieuw tegen het deel waarin zijn midden nu ligt, en geef
    True als hij in geen richting meer dan `marge` graden verloor. Op een tijdelijke kopie, de echte delen houden hun
    getallen. Zonder deel om tegen te meten: True (niets veranderd aan zijn kant)."""
    from .. import beweeg
    from ..eigenschappen import eenheid_per_mm
    oud = list(b["cj_buig_graden"])
    c = Vector(b["cj_centrum"])
    context.view_layer.update()
    tegen = [o for o in context.scene.objects if o.type == "MESH" and o.visible_get() and o is not b
             and o.get("cj_figuur") == fig and _in_kader(o, c)]
    for o in tegen:
        kopie = o.copy()
        kopie.data = o.data.copy()
        context.scene.collection.objects.link(kopie)
        for k in ("cj_centrum", "cj_as", "cj_kogel_r", "cj_speling_mm", "cj_naad_r"):
            if k in b:
                kopie[k] = b[k]
        try:
            nieuw = beweeg.meet(kopie, b, b.get("cj_eenheid_per_mm", eenheid_per_mm(context.scene)))
        finally:
            me = kopie.data
            bpy.data.objects.remove(kopie, do_unlink=True)
            bpy.data.meshes.remove(me)
        b["cj_buig_graden"] = oud  # meet schrijft ook op b
        if any(n < g - marge for n, g in zip(nieuw, oud)):
            return False
    return True


def kader_midden(ob):
    hoeken = [ob.matrix_world @ Vector(h) for h in ob.bound_box]
    return sum(hoeken, Vector()) / len(hoeken)


def lid_punt(punt, kop, staart, lengte):
    """Punt midden in het lid voorbij het gewricht: halverwege de snede en de staart van het bot. Een kogel kan uit de
    romp geschoven zijn tot dicht bij de staart; dan een kwart botlengte voorbij de snede."""
    richting = (staart - kop).normalized()
    rest = (staart - punt).dot(richting)
    return punt + richting * max(0.5 * rest, 0.25 * lengte)


def bot_punten(arm, pb, punt):
    """#879: punten die zeker aan de kant van het lid liggen (het midden van elk bot eronder: hoofd, hand, vingers,
    voet; zonder botten eronder het verre deel van het bot zelf) en punten die zeker aan de kant van de romp liggen (het midden van de twee
    botten erboven). Bij een kogel ligt het midden van de kogel diep in de kom, dus punten dicht bij de snede zeggen
    niets; daarom tellen de botten eronder en erboven mee."""
    mw = arm.matrix_world
    kop, staart = mw @ pb.head, mw @ pb.tail
    rest = (staart - kop).normalized().dot(staart - punt)
    voorbij = [mw @ ((b.head + b.tail) / 2) for b in pb.children_recursive]
    if not voorbij and rest > 0:
        # Alleen zonder botten eronder het verre deel van het bot zelf: na glTF-import wijst een bot recht omhoog,
        # bij een scheenbeen dus terug naar de dij (gezien in toetsen_rig_omhoog.py: de romp heette "right shin").
        voorbij = [punt + (staart - punt) * f for f in (0.6, 0.8, 0.95)]
    erboven, b = [], pb.parent
    for _ in range(2):
        if b is None:
            break
        erboven.append(mw @ ((b.head + b.tail) / 2))
        b = b.parent
    return voorbij, erboven


def noem_lid(context, doel, nieuw, punt, kop, staart, sleutel, naam, botten=None):
    """#858: zet cj_lid op de twee delen van een geslaagde snede (zie LID_ONDER). #879: het deel voorbij het gewricht is
    het deel waarin de meeste punten van de botten onder het gewricht liggen min die van de botten erboven (botten =
    bot_punten). Geeft dat geen winnaar, dan zoals in #858: het deel waar lid_punt in ligt, en anders het deel waarvan
    het midden het verst langs het bot ligt. Op de VRoid-avatar lag lid_punt bij een kogel (nek, schouders) in de romp,
    zodat het hoofd "body" heette en de romp "head"."""
    delen = [d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")]
    lengte = (staart - kop).length
    if len(delen) != 2 or lengte < 1e-9:
        return
    oud = doel.get("cj_lid", "body") if doel is not None else "body"
    ver = None
    if botten is not None:
        score = [0, 0]
        for punten, teken in ((botten[0], 1), (botten[1], -1)):
            for q in punten:
                raak = deel_met(context, delen, q)
                if raak is not None:
                    score[delen.index(raak)] += teken
        if score[0] != score[1]:
            ver = 0 if score[0] > score[1] else 1
    if ver is None and botten is not None and botten[0]:
        # 1.2.15 (#881): wijst het bot van zijn kinderen af (glTF-import: elk bot omhoog, ook de dij), dan ligt het
        # lid in de richting van de botten eronder, niet langs het bot. Gezien in toetsen_rig_omhoog.py: na het
        # heupscharnier lag geen bot eronder in een van beide delen (de knie was al gesneden), lid_punt viel in de romp
        # en de romp heette "left thigh".
        d = sum(botten[0], Vector()) / len(botten[0]) - punt
        if d.length > 1e-9 and d.dot(staart - kop) < 0:
            staart = kop + d.normalized() * lengte
    if ver is None:
        p = lid_punt(punt, kop, staart, lengte)
        raak = deel_met(context, delen, p)
        ver = delen.index(raak) if raak is not None else ver_langs([kader_midden(d) for d in delen], punt,
                                                                   (staart - kop).normalized())
    delen[1 - ver]["cj_lid"] = oud
    delen[ver]["cj_lid"] = lid_naam(sleutel, naam) or oud


def noem_delen(objecten, fig):
    """#858: zichtbare delen van de figuur met een lid heten "<figuur> <lid>". Eerst allemaal een tijdelijke naam, zodat
    een tweede keer de knop geen ".001" geeft omdat de naam nog bij een ander deel stond."""
    delen = [o for o in objecten if o.get("cj_figuur") == fig and o.get("cj_deel") and o.get("cj_lid")
             and o.visible_get()]
    basis = basis_naam(fig)
    for i, o in enumerate(delen):
        o.name = f"cj_naam_{i}"
    for o in delen:
        lid = o["cj_lid"]
        if lid.lower() == basis.lower():
            lid = "torso"  # #879: VRoid noemt het mesh "Body"; dan "Body torso" in plaats van "Body body"
        nieuw = f"{basis} {lid}"
        o.name = nieuw
        if o.data is not None and o.data.users == 1:
            o.data.name = nieuw


def _in_kader(ob, punt):
    hoeken = [ob.matrix_world @ Vector(h) for h in ob.bound_box]
    return all(min(h[i] for h in hoeken) - 1e-4 <= punt[i] <= max(h[i] for h in hoeken) + 1e-4 for i in range(3))


def deel_met(context, kandidaten, punt):
    """Het deel van de figuur waar het punt in ligt (het diepste, als het in meer ligt), of None."""
    context.view_layer.update()  # kader van een net gesneden deel is anders nog oud
    dg = context.evaluated_depsgraph_get()
    beste = None
    for ob in kandidaten:
        if not _in_kader(ob, punt):
            # Run 18 (MakeHuman-mens, 220 mm): het teken van de normaal is op een naad soms vals; een ver deel (de
            # onderarm) "bevatte" zo de knie en won als diepste. Een punt buiten het kader van een deel ligt er nooit in.
            continue
        ok, afst = binnen(ob, punt, dg)
        if ok and (beste is None or afst > beste[1]):
            beste = (ob, afst)
    return None if beste is None else beste[0]


class CLICK_JOINTS_OT_figuur_uit_rig(bpy.types.Operator):
    bl_idname = "click_joints.figuur_uit_rig"
    bl_label = "Figure from rig"
    bl_description = ("Read the rig of this mesh and place the right joint on each main bone: ball joints for "
                      "shoulders, hips and neck, hinges with an end stop for elbows and knees")
    bl_options = {"REGISTER", "UNDO"}

    meer: BoolProperty(name="More bones", default=False, description="Also the ankles")

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == "MESH"

    def execute(self, context):
        # 1.2.13 (#549, Regisseur 29 nov): de assen komen hier altijd uit de rig (cursor_matrix per bot). Met Axis op
        # View direction, de standaard, sneed elke kogel in een venster langs de kijkrichting in plaats van langs het
        # bot: in vooraanzicht 4 scharnieren en geen kogel ("no room on this 48 mm bone ..."). In de toetsen zonder
        # venster viel KIJK vanzelf terug op de cursor, daarom zagen we het niet. Tijdens de knop dus 3D cursor, daarna
        # de keuze van de koper terug.
        inst = context.scene.click_joints
        oud_as = inst.as_bron
        inst.as_bron = "CURSOR"
        try:
            return self._uit_rig(context)
        finally:
            if inst.as_bron != oud_as:
                inst.as_bron = oud_as

    def _uit_rig(self, context):
        from . import figuur
        from ..eigenschappen import eenheid_per_mm
        mesh = context.active_object
        arm = zoek_armature(mesh)
        if arm is None:
            self.report({"WARNING"}, "No rig found: this mesh has no Armature modifier or armature parent.")
            return {"CANCELLED"}
        lijst = gewrichten(arm, self.meer)
        if not lijst:
            self.report({"WARNING"}, f"No shoulders, elbows, hips, knees or neck found in the bone names of {arm.name}.")
            return {"CANCELLED"}
        context.view_layer.update()  # pose-matrices pas na een evaluatie betrouwbaar
        # Issue 675: een personage is zelden één mesh (MPFB: haar, ogen en elk kledingstuk apart op de rig). Staan er
        # meer zichtbare meshes op deze rig, dan eerst één dichte mesh van alles samen, zodat de broek bij de knie mee
        # gesneden wordt. Eén mesh: precies zoals voor 675.
        from ..gesloten import dichte_kopie, delen_tekst, figuur_delen, fout_tekst
        mee, buiten = figuur_delen(context, mesh)
        samen = delen_tekst(mee, buiten)
        if len(mee) > 1:
            kopie, fout = dichte_kopie(context, mee, context.scene.click_joints.voxel_mm * eenheid_per_mm(context.scene),
                                       mesh.name + "_gesloten")
            if kopie is None:
                self.report({"ERROR"}, f"Could not join {samen} into one watertight mesh: " + fout_tekst(fout))
                return {"CANCELLED"}
            gekozen = context.scene.click_joints.voxel_mm * eenheid_per_mm(context.scene)
            if kopie["cj_voxel"] > gekozen * 1.001:  # groot model: grotere voxel tegen geheugen vol (veilige_voxel)
                samen += f", voxel {kopie['cj_voxel'] / eenheid_per_mm(context.scene):.2f} mm for this large model"
            kopie.modifiers.new("Armature", "ARMATURE").object = arm  # zonder vertex groups: blijft in deze pose
            kopie["cj_gesloten"] = True
            kopie["cj_bron"] = mesh.name
            kopie["cj_delen"] = [o.name for o in mee]
            for o in mee:
                o.hide_set(True)
            mesh = kopie
            context.view_layer.update()
        # Daan #921 kan: de rok van AvatarSample_D viel zonder melding weg (717 snippers, naden.zonder_snippers). De
        # kopie komt uit Make watertight of uit de samenvoeging hierboven; beide houden het aantal bij.
        snippers = snipper_tekst(int(mesh.get("cj_snippers_weg", 0)))
        # Scharnieren eerst (ellebogen, knieën, enkels), dan de kogels: het bereik uit de rig zit in de scharnieren.
        # Liggen een schouder en een elleboog te dicht bij elkaar, dan valt zo de kogel af en niet het bereik
        # (proef met armen 16 nov: andersom vielen beide ellebogen af). Binnen elke groep de volgorde van de rig.
        lijst = sorted(lijst, key=lambda x: figuur.PER_SLEUTEL[x[1]][2] != "HINGE")
        fig = figuur.figuur_naam(mesh)
        mesh["cj_figuur"] = fig
        cursor = context.scene.cursor
        oud_cursor = cursor.matrix.copy()
        gelukt, overgeslagen = [], []
        # Opruimen na afloop: alleen meshes die tijdens deze knop zijn ontstaan en door niets meer gebruikt
        # worden (17 nov run 25: 172 lege tussenmeshes bleven in het bestand). Oude data van de koper blijft.
        al_er = set(bpy.data.meshes[:])
        # Spiegelen: eerst alle grenzen lezen, dan krijgt een kant zonder grens die van de andere kant.
        stops = {naam: (eindstop(grens_x(arm.pose.bones.get(b))) if figuur.PER_SLEUTEL[k][2] == "HINGE" else None)
                 for b, k, naam in lijst}
        per_naam = spiegel_stops(stops)
        voorkant = figuur_voor(arm, lijst)
        uit_voeten = heeft_voeten(arm, lijst)
        for botnaam, sleutel, naam in lijst:
            pb = arm.pose.bones.get(botnaam)
            soort = figuur.PER_SLEUTEL[sleutel][2]
            stop, herkomst = per_naam[naam]
            m = cursor_matrix(arm, pb, stop[1] if stop else 1)
            naar_voren = sleutel == "ELBOW" and stop is None and is_scheef(arm, pb)
            if naar_voren:
                m = buig_naar(m, voorkant)
            elif stop is None and uit_voeten and sleutel in ("KNEE", "ELBOW"):
                # 1.2.14 (#870/#872): op een VRoid-avatar boog de knie naar voren, ook met Bone Dir "Temperance" en
                # ook met de avatar naar -Y gedraaid (GEZIEN, AvatarSample_D 300 mm): de rol van het scheenbot
                # wijst daar naar de voorkant. Met "Temperance" (bot niet scheef) boog de elleboog naar de rug.
                # Zonder grens uit de rig buigt een knie nu naar de achterkant van de figuur en een elleboog naar
                # de voorkant (voorkant uit de voeten). Bij een rig die al goed stond verandert er niets.
                m = buig_naar(m, -voorkant if sleutel == "KNEE" else voorkant)
            vang_bot = pb  # bot waarvan de bol van verloren_stuk zijn maat krijgt
            if sleutel == "ANKLE" and pb.parent is not None:
                # 1.2.5 (Regisseur 24 nov: robot en MakeHuman kregen nooit een enkel): de voet staat haaks op de
                # scheen, dus langs de lidas van het voetbot ligt achter de enkel alleen de hiel ("too little limb").
                # Neem de assen van het scheenbot (lidas omlaag langs de scheen) op de plek van de enkel: dan is
                # deel A de scheen en deel B de voet, zoals bij een knie.
                m = cursor_matrix(arm, pb.parent, stop[1] if stop else 1)
                m.col[3][:3] = (arm.matrix_world @ pb.matrix).to_translation()
                # 1.2.6 (robot van de studio, Olaf 24 nov): dan ook de bol van het vangnet "lost part" naar de scheen,
                # zoals bij de knie (0,6 keer het bot van de assen). Met het korte voetbot was die bol 15 mm, kleiner
                # dan de uitsnede voor 0-90 graden buigen op een blokvoet: 13% "verloren" dat gewoon zwaairuimte was.
                # Gemeten op de robot (scheenbot 43 mm, bol 26 mm): 0% verloren;
                # een weggevallen voet geeft 32 tot 35% (toets A3 in e2e/toetsen_robot_meer.py).
                vang_bot = pb.parent
            delen = [o for o in context.scene.objects if o.type == "MESH" and o.visible_get()
                     and (o is mesh or o.get("cj_figuur") == fig)]
            doel = deel_met(context, delen, m.to_translation())
            if doel is None:
                overgeslagen.append(f"{naam} (joint outside the mesh)")
                continue
            kandidaten = [(m, 0.0)]
            lengte = ((arm.matrix_world @ pb.tail) - (arm.matrix_world @ pb.head)).length
            vang_lengte = ((arm.matrix_world @ vang_bot.tail) - (arm.matrix_world @ vang_bot.head)).length
            if soort != "HINGE":
                # Kogel: uit de romp schuiven (de botkop van dij en bovenarm ligt meestal in bekken of borst).
                # Eerst met de hele bolnaad buiten de romp (vol bereik); is het daar te dicht bij de knie, dan de
                # oude plek (bereik kleiner, eerlijk in de lijst door de beweegproef).
                kandidaten = kogel_schuif(context, doel, m, lengte)
            else:
                kandidaten = scharnier_plekken(context, doel, m, lengte) or [(m, 0.0)]
                # Vangnet: lukt geen plek met de as uit de rig (de snede verliest een stuk), dan dezelfde plekken met
                # het scharnier gedraaid, alleen naar voren buigend, en met omhulsel H (een_lid_diep.ALTIJD_H), want
                # zonder H sneed de wig de voorkant van de romp weg. Nooit naar achteren: een elleboog die naar de rug
                # buigt is een kapot figuur (keuring Daan 22 nov). Komt alleen aan de beurt na een weigering, dus een
                # rig waar het al lukte merkt er niets van. Alleen de elleboog: een knie of enkel die zijwaarts buigt
                # is fout, die slaan we liever eerlijk over (keuring 86800a6, A5).
                # #859 (CI 4.2.23, run 47384769803): een elleboog die al naar voren is gezet (naar_voren) krijgt dit
                # vangnet niet: 90 graden verder buigt hij omhoog of omlaag, precies wat het vangnet moet voorkomen.
                if sleutel == "ELBOW":
                    eigen_n = len(kandidaten)
                    if not naar_voren:
                        kandidaten = kandidaten + [(gedraaid(k)[0], mm) for k, mm in kandidaten]
            geblokkeerd, vangnet = False, None
            if soort != "HINGE" or sleutel != "ELBOW":
                eigen_n = len(kandidaten)
            from . import afstand, een_lid_diep
            eerste_kand = None  # 1.2.4: kernmelding van de eerste plek (op het bot), zie reden_eerste
            # #953 (VRoid AvatarSample_F, 300 mm): de schouderkogel strandde op "keep 34 mm apart" met 30,7 mm tot
            # de elleboog (reik elleboog 26,9 + bolnaad 6,4, GEZIEN). Een kleinere kogel heeft een kleinere bolnaad.
            # Daarom bij een schouder die alleen op "too close" strandt: dezelfde plekken nog eens met een kogel 0,5
            # tot 3 mm kleiner. De gewone wachters blijven (passing niet rood, kogel_te_klein, beweegproef, verlies).
            maten, kleiner = [None], 0
            inst = context.scene.click_joints
            oud_auto, oud_mm = inst.kogel_auto, inst.kogel_mm
            while True:
              if maten[kleiner] is not None:
                  inst.kogel_mm = maten[kleiner]  # zet Auto uit (eigenschappen.py)
              try:
                    andere, eerste = [], None
                    for poging_kk in ((0, 1) if soort != "HINGE" else (0,)):
                        if poging_kk == 1:
                            # Run 21: tweede poging zonder de kernregel kogel naast kogel. Die regel rekent met bollen en ziet
                            # niet dat twee heupen op twee benen zitten (MakeHuman-mens: heupen 33 mm uit elkaar, regel 34 mm).
                            # Alleen als de eerste poging op "too close" strandde, en daarna bewijzen: elke andere kogel van
                            # de figuur beweegt nog even ver (beweegproef opnieuw), anders terugdraaien.
                            if ok or "too close" not in (melding or "").lower():
                                break
                            andere = kogels_van_figuur(context.scene, fig)
                            if not andere:
                                break
                            eerste = (melding, vangnet, geblokkeerd)
                            afstand.kk_uit[0] = True
                        for i, (m, _mm) in enumerate(kandidaten):
                            # Run 19 (CI 2569d26, 4.2.23): na een mislukte snede kan de lijst van de view layer in 4.2 nog een
                            # leeg plekje (None) hebben voor een weggehaald object; dat liet de knop vastlopen.
                            for o in [o for o in context.view_layer.objects if o is not None]:
                                o.select_set(False)
                            doel.select_set(True)
                            context.view_layer.objects.active = doel
                            cursor.rotation_mode = "QUATERNION"
                            cursor.matrix = m
                            voor = {o.name for o in bpy.data.objects}
                            een_lid_diep.ALTIJD_H[0] = i >= eigen_n or naar_voren
                            try:
                                ok, melding, nieuw = figuur.plaats_gewricht(context, sleutel, naam, stop[0] if stop else 0, herkomst)
                            finally:
                                een_lid_diep.ALTIJD_H[0] = False
                            if i == 0 and not ok and eerste_kand is None:
                                eerste_kand = melding
                            if ok:
                                # Run 27: ook zonder H (een_lid) kan een snede een kruimel van 0,1 mm achterlaten, ver van het
                                # gewricht (MakeHuman-mens: 4 punten bij de rechterelleboog na de rechterschoudersnede). Zelfde
                                # opruimregel als na een snede met H (alleen dunne, kleine losse stukken), dan pas tellen.
                                from .snippers import ruim_snippers
                                for d in nieuw or []:
                                    if d.type == "MESH" and d.get("cj_deel") in ("A", "B") and stukken(d) > 1:
                                        d["cj_snippers"] = d.get("cj_snippers", 0) + ruim_snippers(d, eenheid_per_mm(context.scene))
                            if ok and soort != "HINGE" and kogel_vast(nieuw):
                                # Vangnet (16 nov run 11): een kogel die volgens de beweegproef niet beweegt is een kapot
                                # gewricht (gezien: Rigify-heup naast de knie). Snede terugdraaien, volgende plek proberen.
                                draai_terug(context, doel, voor)
                                ok, melding, geblokkeerd = False, None, True
                                continue
                            if ok and soort == "HINGE" and any(stukken(d) > 1 for d in nieuw or []
                                                               if d.get("cj_deel") in ("A", "B") and d.type == "MESH"):
                                # Run 17 (CI 4.2.23, knight_yellow): ook een scharnier kan losse stukken achterlaten; dan
                                # terugdraaien met eerlijke reden in plaats van een deel uit vier stukken.
                                fout = "the cut left a loose piece here, place it by hand"
                            elif ok and verloren_stuk(context, doel, nieuw, m.to_translation(),
                                                      max(0.6 * vang_lengte, 15 * eenheid_per_mm(context.scene))) > VERLOREN_MAX:
                                # 1.2.3 (keuring Betrouwbaarheid A, M1): ook bij een kogel, want die krijgt nu soms het voxel-
                                # omhulsel (omhulsel.py); verliest de snede meer dan 6% van het model, dan de volgende plek.
                                fout = "the cut lost part of the model here, place it by hand"
                            elif ok and sleutel == "HIP" and _beide_dijen(context, arm, nieuw):
                                fout = "the cut would take both legs (they touch here), place it by hand"
                            elif ok and soort != "HINGE" and kogel_te_klein(nieuw, eenheid_per_mm(context.scene)):
                                fout = "only a tiny ball fits here (the bone sits near the skin), place it by hand"
                            else:
                                fout = kogel_fout(context, arm, naam, nieuw) if ok and soort != "HINGE" else None
                            if fout:
                                draai_terug(context, doel, voor)
                                ok, melding, vangnet = False, fout, fout
                                continue
                            laag = (melding or "").lower()
                            # 23 nov (Olaf, studio-figuur: CI 8 gewrichten, lokaal 9): "no watertight parts" is vaak één
                            # slechte rand uit de booleaanse snede op een bijna platte driehoek, en die valt per machine net
                            # anders uit. Stoppen bij zo'n snede maakte de uitslag toeval; dus net als bij "too close" de
                            # volgende plek proberen. De mesh is dan nog onveranderd (gewricht.py zegt dat zelf).
                            # 1.2.3 (Betrouwbaarheid): in 4.2 (alleen Exact) gaf een scharniersnede soms delen die al in rust
                            # overlappen; de mesh is dan onveranderd, dus ook dan de volgende plek.
                            # 1.2.8 (issue 14): het scharnier weigert nu zelf een snede met een los stuk; net als vroeger de volgende plek.
                            verder = ("too close" in laag or "no watertight parts" in laag or "overlap before they move" in laag
                                      or "loose piece" in laag
                                      or (soort == "HINGE" and ("too thin" in laag or "tight" in laag)))
                            if ok or i == len(kandidaten) - 1 or not verder:
                                break
                    afstand.kk_uit[0] = False
                    if ok and eerste is not None:
                        if not all(kogel_heel(context, fig, b) for b in andere if b.name in bpy.data.objects):
                            draai_terug(context, doel, voor)
                            ok = False
                    if not ok and eerste is not None:
                        melding, vangnet, geblokkeerd = eerste  # de reden van de eerste poging telt
              finally:
                  if maten[kleiner] is not None:
                      inst.kogel_mm = oud_mm
                      inst.kogel_auto = oud_auto
              dicht = "too close" in (melding or "").lower()
              if ok or sleutel != "SHOULDER" or soort == "HINGE" or (kleiner == 0 and not dicht):
                  break
              if kleiner > 0 and not dicht:  # kleiner liep op iets anders stuk (te kleine kogel): verder heeft geen zin
                  melding, vangnet, geblokkeerd = eerste_ronde
                  break
              if kleiner == 0:
                  eerste_ronde = (melding, vangnet, geblokkeerd)
                  d0 = inst.kogel_mm  # de maat die Auto bij de laatste plek koos
                  maten += [round(d0 - 0.5 * k, 3) for k in range(1, 7) if d0 - 0.5 * k >= KLEINE_KOGEL_MIN_MM]
              kleiner += 1
              if kleiner >= len(maten):
                  melding, vangnet, geblokkeerd = eerste_ronde  # niets kleiners paste: de eerlijke eerste reden
                  break
              log_kleiner = f"{naam}: smaller ball {maten[kleiner]:.1f} mm"
              print(f"[cj-rig] {log_kleiner}", flush=True)
            if not ok:
                melding = reden_eerste(eerste_kand, melding)  # 1.2.4: de plek op het bot, niet de noodplek
            if not ok and vangnet:
                melding = vangnet  # de echte reden; latere plekken zeggen vaak alleen "nothing was cut"
            if not ok and soort != "HINGE":
                melding = geen_ruimte(melding, naam, lengte / eenheid_per_mm(context.scene)) or melding
            if not ok and not geblokkeerd:
                melding = kogel_reden(sleutel, melding)
            if not ok and geblokkeerd and not melding:
                melding = "no room for a ball joint that can move here (it would be blocked)"
            if not ok and sleutel == "HIP" and uit_voeten:
                # 1.2.15 (#881, VRoid): op alle drie geteste VRoid-avatars past aan de heup geen kogel die beweegt
                # ("only a tiny ball", "blocked"): de dijen staan dicht tegen elkaar en tegen het bekken. Dan een
                # scharnier dat de dij naar voren laat zwaaien (zitten en lopen), iets het been in waar de dij vrij is.
                h_ok, h_m, h_nieuw = heup_scharnier(context, arm, pb, mesh, fig, lengte, voorkant, naam, herkomst)
                if h_ok:
                    ok, m, nieuw = True, h_m, h_nieuw
                else:
                    # #953 (Shino): ook geen scharnier, dan toch een eigen dij met een vlakke naad om te lijmen.
                    from .heup_lijm import heup_lijm, LIJM_TEKST
                    if heup_lijm(context, arm, pb, mesh, fig, naam):
                        overgeslagen.append(f"{naam} ({LIJM_TEKST})")
                        continue
            if ok:
                gelukt.append(naam)
                noem_lid(context, doel, nieuw, m.to_translation(), arm.matrix_world @ pb.head,
                         arm.matrix_world @ pb.tail, sleutel, naam, bot_punten(arm, pb, m.to_translation()))
            else:
                from .redenen import leesbaar  # 1.2.3: wat de koper kan doen als de snede zelf misging
                overgeslagen.append(f"{naam} ({leesbaar(melding) or 'not placed'})")
        cursor.matrix = oud_cursor
        alle = figuur.figuur_gewrichten(context.scene.objects, fig)
        tekst = figuur.samenvatting(alle) if alle else "No joints placed"
        noem_delen(list(context.scene.objects), fig)  # #858: "Dog body" in plaats van "Dog_A_A_A_A"
        # Een zichtbaar deel actief maken: de eerste met cj_deel kan een al weer gesneden, verborgen tussendeel zijn
        # (dan staan de knoppen grijs en is de lijst leeg; gezien op plaatje 16).
        mesh_of_deel = next((o for o in context.scene.objects if o.get("cj_figuur") == fig and o.get("cj_deel")
                             and o.visible_get()), None)
        # Ook op het ongesneden model als er niets lukte: anders waren de redenen nergens meer te lezen
        # (CI 4.2.23 run 44045946302, knight_yellow: "No joints placed" en een lege lijst).
        for o in context.scene.objects:
            if o.get("cj_figuur") == fig and (o.get("cj_deel") or o.type == "MESH"):
                o["cj_rig_overgeslagen"] = "; ".join(overgeslagen)
        if mesh_of_deel is not None:
            context.view_layer.objects.active = mesh_of_deel
        if gelukt:
            # Daan punt 1: na de knop de hele figuur met zijn bereiken in beeld (scharnierbogen en kogelwaaiers).
            context.scene.click_joints.toon_bereik = True
            if hasattr(context.window_manager, "cj_scharnier_boog"):
                context.window_manager.cj_scharnier_boog = True
        for m in [m for m in bpy.data.meshes if m not in al_er and m.users == 0]:
            bpy.data.meshes.remove(m)
        if samen:
            tekst += f" (one mesh from {samen})"
        if snippers:
            tekst += f". {snippers}"
        if overgeslagen:
            self.report({"WARNING"}, f"{tekst}. Skipped: {'; '.join(overgeslagen)}")
        else:
            self.report({"INFO"}, f"{tekst}.")
        return {"FINISHED"} if gelukt else {"CANCELLED"}


KLASSEN = (CLICK_JOINTS_OT_figuur_uit_rig,)
