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
import functools
import math
import re

from mathutils import Matrix, Vector

# Rekenwerk zonder Blender staat sinds #1018 in kern/botten.py (alleen numpy; de build zet kern/ in de zip):
# naamregels, eindstop, spiegelen, plek uit de romp en de redenen. Hier alleen wat Blender nodig heeft.
from ..kern.botten import (  # noqa: E402,F401  (namen blijven ook via rig. bereikbaar)
    KERNEN, KNIE_ECHT, NAMEN, OPENPOSE, OPENPOSE_STAART, SCHEEF_MAX, SCHEEF_MIN, SNEDE_MIS, STANDAARD, VOORVOEGSELS,
    ander_kant, eindstop, herken, kant_en_kern, knie_kanten, kogel_reden, reden_eerste, schuif_uit_romp,
    snipper_tekst, spiegel_stops)
from ..kern import botten as _kern  # noqa: E402


def gewrichten(armature, meer=False):
    """Lijst [(botnaam, preset, naam)] in de volgorde van de botten, standaard alleen STANDAARD; één per naam."""
    return _kern.gewrichten([b.name for b in armature.data.bones], meer, ouders_van(armature))


def ouders_van(armature):
    """{botnaam: naam van het ouderbot of None}, voor skeletten waar alleen de volgorde zegt welk bot wat is."""
    return {b.name: b.parent.name if b.parent else None for b in armature.data.bones}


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


# 1.2.13 (#859, VRoid AvatarSample_D, Blender 5.3): het gewone glTF-importeren (Bone Dir "Blender") laat elk bot
# van een .vrm recht omhoog wijzen, ook de armen in T-houding. De lidas uit de Y-as van het bot stond dan haaks op
# de onderarm: de elleboog mat 79 mm "breed" en 2 tot 3 mm "lang" en gaf Tight, op 400 mm hoog met een onderarm van
# 54 mm (GEZIEN). Staat het bot duidelijk scheef op de lijn naar zijn kind, dan wordt die lijn de lidas (kleinste
# draaiing van het hele assenkruis). Zo'n bot zegt niets over voor en achter, en deze avatar kijkt naar +Y: de elleboog
# boog dan naar de rug. Daarom kiest een elleboog op een scheef bot zonder grenzen de buigkant naar de voorkant van de
# figuur (figuur_voor, uit de voeten) en snijdt hij met omhulsel H, zoals het vangnet "gedraaid" (zonder H verloor de
# snede 14 tot 18% van het model, GEZIEN). Op 300 mm: 6 van 9 gewrichten in plaats van 3.
# Precies tegengesteld (een been met het bot omhoog) ligt op dezelfde lijn: dat werkte al en blijft zo.


@functools.lru_cache(maxsize=8)
def _rollen(skelet):
    """{botnaam: preset of ""} voor een heel skelet, skelet = ((naam, ouder), ...). Met de kenmerken van het skelet, want
    zonder die herkent herken() een naam met een Sketchfab-nummer ("Bip001_L_UpperArm_007") niet."""
    knie = knie_kanten([n for n, _o in skelet], dict(skelet))
    return {n: (herken(n, knie) or ("",))[0] for n, _o in skelet}


def _lid_kinderen(pose_bot):
    """De kindbotten waar het lid naartoe loopt. 1.2.38: bij de nek niet de kinderen waar een arm aan hangt. In een skelet
    uit 3ds Max (Biped) hangen de sleutelbeenderen aan de nek; de verste kop was dan een sleutelbeen, en de neksnede
    liep schuin door de hele borst (gezien op Microsoft Rocketbox, ook in 1.2.34)."""
    kinderen = list(pose_bot.children)
    if len(kinderen) > 1:
        arm = pose_bot.id_data
        rol = _rollen(tuple((n, o) for n, o in ouders_van(arm).items()))
        if rol.get(pose_bot.name) == "NECK":
            zonder_arm = [k for k in kinderen
                          if not any(rol.get(b.name) == "SHOULDER" for b in [k] + list(k.children_recursive))]
            return zonder_arm or kinderen
    return kinderen


def naar_kind(armature, pose_bot):
    """Richting van de botkop naar de verste kop van een kindbot (de volgende schakel van het lid), of None."""
    mw = armature.matrix_world
    kop = mw @ pose_bot.head
    verst = None
    for kind in _lid_kinderen(pose_bot):
        p = mw @ kind.head
        if (p - kop).length > 1e-6 and (verst is None or (p - kop).length > (verst - kop).length):
            verst = p
    return None if verst is None else (verst - kop).normalized()


KORT_BOT = 0.05  # een bot korter dan dit deel van de afstand tot zijn kind heeft geen echte lengte

LANG_BOT = 3.0  # en een bot langer dan dit aantal keer die afstand ook niet


def _kind_afstand(armature, pose_bot):
    """Afstand (wereld) van de botkop tot de verste kop van een kindbot, 0 zonder kind."""
    mw = armature.matrix_world
    kop = mw @ pose_bot.head
    return max((((mw @ k.head) - kop).length for k in _lid_kinderen(pose_bot)), default=0.0)


def bot_lengte(armature, pose_bot):
    """Lengte van het bot in de wereld. 23 dec: een glb waarvan de rig met schaal 100 is opgeslagen (Quaternius en veel
    andere FBX-omzettingen) komt in Blender binnen met botten van 1/100 van hun lengte; de koppen staan wel goed. De
    schouder- en heupkogel zochten dan op "this 0 mm bone" en vonden nooit een plek. Is het bot korter dan KORT_BOT keer
    de afstand tot zijn kind, dan telt die afstand. Een laatste bot (scheen zonder voet) krijgt dezelfde
    vergroting als zijn ouder: de importeur gaf het de lengte van die ouder. Elke andere rig: gewoon de botlengte.
    31 dec: andersom ook. Een Mixamo-glb in centimeters gaf na de import botten van 4 meter in een figuur van 300 mm
    (Michelle, Xbot, GEZIEN); "een stukje verder langs het bot" lag dan ver buiten het model."""
    mw = armature.matrix_world
    lengte = ((mw @ pose_bot.tail) - (mw @ pose_bot.head)).length
    kind = _kind_afstand(armature, pose_bot)
    if kind > 0:
        return kind if lengte < KORT_BOT * kind or lengte > LANG_BOT * kind else lengte
    ouder = pose_bot.parent
    if ouder is not None and not pose_bot.children:
        o_lengte = ((mw @ ouder.tail) - (mw @ ouder.head)).length
        o_kind = _kind_afstand(armature, ouder)
        if 0 < o_lengte < KORT_BOT * o_kind or 0 < o_kind < o_lengte / LANG_BOT:
            return lengte * o_kind / o_lengte
    return lengte


def bot_staart(armature, pose_bot):
    """Staart van het bot in de wereld, op bot_lengte van de kop (zie daar)."""
    mw = armature.matrix_world
    kop, staart = mw @ pose_bot.head, mw @ pose_bot.tail
    lengte = bot_lengte(armature, pose_bot)
    if abs(lengte - (staart - kop).length) <= 1e-9 * max(1.0, lengte):
        return staart
    if lengte < (staart - kop).length and naar_kind(armature, pose_bot) is not None:
        return kop + naar_kind(armature, pose_bot) * lengte  # te lang bot: ook zijn richting zegt niets
    return kop + ((mw @ pose_bot.matrix).to_3x3() @ Vector((0, 1, 0))).normalized() * lengte


def is_scheef(armature, pose_bot):
    """Staat het bot SCHEEF_MIN tot SCHEEF_MAX graden scheef op de lijn naar zijn kind? Dan zegt zijn rol niets."""
    d = naar_kind(armature, pose_bot)
    if d is None:
        return False
    by = ((armature.matrix_world @ pose_bot.matrix).to_3x3() @ Vector((0, 1, 0))).normalized()
    return SCHEEF_MIN <= math.degrees(by.angle(d)) <= SCHEEF_MAX


def _omgekeerd(armature, pose_bot):
    """Wijst het bot (bijna) precies van zijn kind af, meer dan SCHEEF_MAX graden? (glTF of FBX zonder botrichting.)"""
    d = naar_kind(armature, pose_bot)
    if d is None:
        return False
    by = ((armature.matrix_world @ pose_bot.matrix).to_3x3() @ Vector((0, 1, 0))).normalized()
    return math.degrees(by.angle(d)) > SCHEEF_MAX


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


def voor_uit_voetbot(armature, lijst):
    """23 dec (Quaternius-mensen, 250 mm): het voetbot heeft geen teen als kind, of hangt met IK los van de scheen
    (Foot.L onder Root). figuur_voor vond dan niets en de elleboog volgde de rol van het bot: hij boog zijwaarts naar
    buiten (adventurer, worker), als Good fit. Hier de voorkant uit het voetbot zelf (enkel naar teen), vlak gemaakt.
    None als er geen voetbot is of het niet plat ligt."""
    knie = knie_kanten((pb.name for pb in armature.pose.bones), ouders_van(armature))
    som = Vector((0.0, 0.0, 0.0))
    for botnaam, sleutel, naam in lijst:
        pb = armature.pose.bones.get(botnaam)
        if sleutel != "KNEE" or pb is None:
            continue
        enkel = ("ANKLE", naam.replace("knee", "ankle"))
        for voet in list(pb.children) or [b for b in armature.pose.bones if herken(b.name, knie) == enkel][:1]:
            y = ((armature.matrix_world @ voet.matrix).to_3x3() @ Vector((0, 1, 0))).normalized()
            if math.hypot(y.x, y.y) > 0.7:
                som += Vector((y.x, y.y, 0.0))
    return som.normalized() if som.length > 0.5 else None


def voor_uit_paar(armature, lijst, sleutel):
    """Voorkant uit de lijn tussen linker- en rechterschouder (of heup): haaks erop, vlak. None zonder zo'n paar. Een
    figuur met een uitgedraaide voet (adventurer) gaf uit de voet alleen een voorkant die 32 graden scheef stond."""
    koppen = {naam.split()[0]: armature.matrix_world @ armature.pose.bones[b].head for b, k, naam in lijst
              if k == sleutel and b in armature.pose.bones}
    if "Left" not in koppen or "Right" not in koppen:
        return None
    d = koppen["Left"] - koppen["Right"]
    voor = Vector((d.y, -d.x, 0.0))
    return voor.normalized() if voor.length > 1e-9 else None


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


def cursor_matrix(armature, pose_bot, kant=1, omgekeerd=False, precies=False):
    """Matrix voor de 3D-cursor: oorsprong op de botkop, X = scharnieras, Y = buigkant, Z = lidas (rechtshandig).
    Draaien om +X van het bot brengt de staart naar +Z, dus bij kant +1 is de buigkant +Z en de as -X.
    omgekeerd=True (kogels): wijst het bot precies van zijn kind af (meer dan SCHEEF_MAX), dan de lidas omdraaien.
    precies=True (alleen als terugval voor een kogel die mislukte): ook een klein verschil (0,5 tot SCHEEF_MIN graden)
    weg, lidas precies naar het kind."""
    m = armature.matrix_world @ pose_bot.matrix
    bx = (m.to_3x3() @ Vector((1, 0, 0))).normalized()
    by = (m.to_3x3() @ Vector((0, 1, 0))).normalized()
    bz = (m.to_3x3() @ Vector((0, 0, 1))).normalized()
    d = naar_kind(armature, pose_bot)
    if d is not None:
        hoek = math.degrees(by.angle(d))
        if omgekeerd and hoek > SCHEEF_MAX:
            # 8 dec (VRChat-FBX met CATS-namen, elk bot recht omhoog zoals het gewone FBX-importeren zonder
            # "Automatic Bone Orientation" ze neerzet): het dijbot wees omhoog de romp in, dus schoof de heupkogel
            # de romp in en vond hij geen plek (beide heupen weg, GEZIEN in e2e/toetsen_mens.py met CJ_RIG_FBX=1).
            # Een halve slag om de X-as van het bot: lidas naar het kind, scharnieras blijft gelijk. Alleen voor
            # kogels; een scharnier op zo'n bot (VRoid-knie) werkte al en blijft zoals hij was.
            by, bz = -by, -bz
            hoek = math.degrees(by.angle(d))
        if precies and 0.5 < hoek < SCHEEF_MIN:
            # Terugval voor kogels: ook een klein verschil weg (nek die naar voren helt, dij die schuin naar de knie
            # loopt). Rond een kogel doet de rol er niet toe. Op de FBX-toets lukte de nek pas zo (GEZIEN); als eerste
            # keus verloor AvatarSample_D (nek 7,35 graden scheef) juist zijn nek, dus alleen na een weigering.
            q = by.rotation_difference(d)
            bx, by, bz = (q @ bx).normalized(), d, (q @ bz).normalized()
        elif SCHEEF_MIN <= hoek <= SCHEEF_MAX:
            q = by.rotation_difference(d)
            bx, by, bz = (q @ bx).normalized(), d, (q @ bz).normalized()
    h, buig = (-bx, bz) if kant == 1 else (bx, -bz)
    uit = Matrix.Identity(4)
    for i, v in enumerate((h, buig, by)):
        uit.col[i][:3] = v
    uit.col[3][:3] = m.to_translation()
    return uit


KNIE_SCHUIN_MIN = 35  # graden tussen dij en scheen in rust; een mensenknie in een rig staat (bijna) recht
KNIE_SCHUIN_STAND, KNIE_SCHUIN_GRADEN = 90, 60  # zoals de VRoid-heup: kleinere zwaai-uitsnede in een schuine knie


def knie_schuin(armature, pose_bot, m):
    """#1073 (digitigrade benen, furry-avatars): staat de scheen in rust ver schuin op de dij (knie naar voren, scheen
    naar achteren, testfiguur 30 cm: 110 graden), dan snijdt een vlak haaks op de scheen ook de onderkant van de dij
    en blijft er een los stuk over ("the cut left a loose piece"). Dan dezelfde knie met het snijvlak op de
    middellijn van de hoek tussen dij en scheen: elk lid ligt even schuin aan zijn kant. Gedraaid om de scharnieras,
    dus as en buigkant blijven dezelfde kant op. None als de knie bijna recht staat of er geen dij is."""
    ouder = pose_bot.parent
    if ouder is None:
        return None
    mw = armature.matrix_world
    dij = (mw @ ouder.tail) - (mw @ ouder.head)
    lid = m.col[2].to_3d().normalized()
    if dij.length < 1e-9 or math.degrees(dij.angle(lid)) < KNIE_SCHUIN_MIN:
        return None
    h = m.col[0].to_3d().normalized()
    n = dij.normalized() + lid
    n = n - h * n.dot(h)
    if n.length < 1e-6:
        return None
    q = lid.rotation_difference(n.normalized())
    k = m.copy()
    for i in range(3):
        k.col[i][:3] = (q @ m.col[i].to_3d()).normalized()
    return k


# ---------- Operator "Figure from rig" (bpy alleen hieronder, zodat de naamregels zonder Blender te toetsen zijn) ----------
import bpy  # noqa: E402
from bpy.props import BoolProperty  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402
from ..gewricht import voortgang  # noqa: E402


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


def binnen(ob, punt, dg, mw=None):
    """Ligt het punt (wereld) in de mesh? Dichtstbijzijnde punt op de huid en de richting van de normaal."""
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        mw = ob.matrix_world if mw is None else mw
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
    met overlappende schillen klopt de straaltelling niet (4.2.23, man_backpack: linkerknie viel weg).
    23 dec: op de echte plek. Met Exploded view (de standaard) staat deel B verschoven; het bot lag dan in geen van beide
    delen en deze wachter keurde alles goed (goblin: een "left shin" met beide benen)."""
    from ..uit_elkaar import echte_matrix
    mw = echte_matrix(ob)
    ok, _afst = binnen(ob, punt, dg, mw)
    if not ok:
        return False
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        bvh = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    finally:
        ev.to_mesh_clear()
    richtingen = (Vector((0.5774, 0.5774, 0.5774)), Vector((-0.7071, 0.1, -0.7)).normalized(),
                  Vector((0.13, -0.98, 0.17)).normalized())
    return sum(_snijpunten(bvh, punt, r) % 2 for r in richtingen) >= 2


def bvh_van(ob, dg, echt=False):
    """BVH van het geëvalueerde object in wereldcoördinaten. echt=True: op de echte plek, zonder de verschuiving van
    Exploded view (1.2.24, zie verloren_stuk)."""
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        if echt:
            from ..uit_elkaar import echte_matrix
            mw = echte_matrix(ob)
        else:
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


def onder_kruis(context, doel, arm, pb, m, al):
    """31 dec (Michelle, Xbot, HVGirl, Soldier: heup werd een lijmnaad, GEZIEN): extra plekken voor de heupkogel, net onder
    het kruis, waar de dij los van het andere been staat. Bij de botkop zelf nam de snede beide benen mee of mat Auto een
    kogel voor een half bekken. al: de gewone plekken; wat daar minder dan 1 mm vandaan ligt, telt niet. Komt alleen
    aan de beurt na een weigering, dus een heup waar het al lukte merkt er niets van."""
    from ..eigenschappen import eenheid_per_mm
    u, mw = eenheid_per_mm(context.scene), arm.matrix_world
    heup, knie = mw @ pb.head, min([mw @ c.head for c in pb.children], key=lambda v: v.z, default=None)
    if knie is None or heup.z - knie.z < 10 * u:
        return []
    bvh = bvh_van(doel, context.evaluated_depsgraph_get())
    x_mid, dij = mw.translation.x, heup.z - knie.z
    z, top = knie.z + 0.35 * dij, heup.z + 0.3 * dij
    if _binnen_bvh(bvh, Vector((x_mid, heup.y, z))):
        return []  # de benen zitten tot ver omlaag vast: daar helpt een lagere plek niet
    while z < top and not _binnen_bvh(bvh, Vector((x_mid, heup.y, z))):
        z += 0.5 * u
    uit, oud = [], [k.to_translation() for k, _mm in al]
    for diep in (1.0, 3.0, 5.0, 8.0):
        t = (heup.z - (z - diep * u)) / dij
        if not 0.05 < t < 0.6:
            continue
        k = m.copy()
        c = midden_doorsnede(bvh, heup.lerp(knie, t), k, u)
        # Boven een kuiltje in het kruis schuift midden_doorsnede naar het midden van het bekken: dat is geen dij.
        if c is None or abs(c.x - x_mid) < 0.4 * abs(heup.x - x_mid) or any((c - o).length < 1.0 * u for o in oud):
            continue
        k.col[3][:3] = c
        oud.append(c)
        uit.append((k, t * dij / u))
    return uit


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


def _dij_diepte(bvh, heup, knie, x_mid, onder, boven, u):
    """#1163 (AvatarSample_F, jurk): de spleet van benen_los ging 80 mm diep in y en sneed zo ook voor en achter door
    de rok. Nu alleen zo diep als de dijen: op een paar hoogtes langs het dijbot (en gespiegeld voor de andere dij)
    stralen naar voor en achter; de eerste raak is de huid van de dij, de rok ligt verder weg. Hoogtes waar het bot
    buiten de mesh ligt tellen niet; een uitschieter (dij aan de rok vastgegroeid) ook niet. Geeft (y_midden, diepte)
    of (None, None)."""
    as_dij = knie - heup
    if abs(as_dij.z) < 1e-9:
        return None, None
    voor, achter = Vector((0, 1, 0)), Vector((0, -1, 0))
    maten = []
    for i in range(6):
        z = onder + (boven - onder) * (i + 0.5) / 6
        p = heup + as_dij * ((z - heup.z) / as_dij.z)
        for x in (p.x, 2 * x_mid - p.x):
            q = Vector((x, p.y, z))
            if not _binnen_bvh(bvh, q):
                print(f"[cj-spleet] z={z / u:.1f} mm x={x / u:.1f}: bot buiten de dij")
                continue
            a, b = bvh.ray_cast(q, voor), bvh.ray_cast(q, achter)
            if a[0] is None or b[0] is None:
                continue
            maten.append((b[0].y, a[0].y))
            print(f"[cj-spleet] z={z / u:.1f} mm x={x / u:.1f}: dij y {b[0].y / u:.1f} tot {a[0].y / u:.1f} mm")
    if not maten:
        return None, None
    dieptes = sorted(v - a for a, v in maten)
    mediaan = dieptes[len(dieptes) // 2]
    goed = [m for m in maten if m[1] - m[0] <= 1.6 * mediaan]
    lo, hi = min(m[0] for m in goed) - 1.5 * u, max(m[1] for m in goed) + 1.5 * u
    print(f"[cj-spleet] spleet y {lo / u:.1f} tot {hi / u:.1f} mm ({len(goed)} van {len(maten)} maten)")
    return (lo + hi) / 2, hi - lo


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
    y_mid, diep = _dij_diepte(bvh, heup, knie, x_mid, onder, boven, u)
    if diep is None:  # dij niet te meten (bot ligt niet in de dij): oude spleet dwars door alles
        y_mid, diep = heup.y, 80 * u
    me = bpy.data.meshes.new("cj_spleet")
    import bmesh as _bm
    b = _bm.new()
    _bm.ops.create_cube(b, size=1.0)
    b.to_mesh(me)
    b.free()
    gat = bpy.data.objects.new("cj_spleet", me)
    context.scene.collection.objects.link(gat)
    gat.location = (x_mid, y_mid, (onder + boven) / 2)
    gat.scale = (breed, diep, boven - onder)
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


SCHOUDER_MIN = 30.0  # graden: minder bereik dan dit is geen bruikbare schouder


def heup_scharnier(context, arm, pb, mesh, fig, lengte, voorkant, naam, herkomst, sleutel="HIP"):
    """1.2.39: ook voor een schouder (sleutel) waar geen kogel past; die buigt omlaag als de arm opzij staat (T-houding),
    anders naar voren. En voor beide een tweede ronde met de as midden in het lid, zoals bij een knie: op een arm of been
    van 7 mm dik was het scharnier anders "too thin" (Mint van 100Avatars, GEZIEN).
    1.2.15 (#881): heup als scharnier, buigkant naar de voorkant van de figuur (de dij gaat naar voren), op 10 tot
    40% van het dijbot. Elke plek met een los stuk of verlies boven VERLOREN_MAX wordt teruggedraaid. Geeft
    (ok, matrix, nieuwe delen)."""
    from . import afstand, figuur, geheugen, korte_arm, scharnier_vorm, verlies
    from ..eigenschappen import eenheid_per_mm
    from ..gewricht import solver_naam
    u = eenheid_per_mm(context.scene)
    m0 = cursor_matrix(arm, pb, 1)
    heup = sleutel == "HIP"
    opzij = not heup and abs(m0.col[2].to_3d().normalized().z) < 0.5
    m0 = buig_naar(m0, Vector((0, 0, -1)) if opzij else voorkant)
    delen = [o for o in context.scene.objects if o.type == "MESH" and o.visible_get()
             and (o is mesh or o.get("cj_figuur") == fig)]
    doel = deel_met(context, delen, m0.to_translation() + m0.col[2].to_3d().normalized() * 0.25 * lengte)
    if doel is None:
        print(f"[cj-rig] {naam}, hinge instead of a ball: no limb here", flush=True)
        return False, None, None
    if heup:
        benen_los(context, doel, arm, pb, u)
    context.view_layer.update()
    cursor = context.scene.cursor
    graden_ = HEUP_GRADEN if heup else HEUP_STAND
    midden, dicht, gezien = [False], [not heup], set()
    kort = [False]  # 1.2.41: naast de knie telt alleen de knokkel plus een wand, met bewijs (korte_arm.buren_heel)
    # Het dijbot kan kort zijn (VRoid met Temperance: 13 mm op een figuur van 300 mm, GEZIEN): reken met de afstand
    # tot de knie (kop van het kindbot) en zoek op 10 tot 35% daarvan, waar de dij los van het bekken staat.
    mw = arm.matrix_world
    dij = max([((mw @ c.head) - (mw @ pb.head)).length for c in pb.children] + [lengte]) if heup else lengte
    plekken = scharnier_plekken(context, doel, m0, dij, (0.10, 0.15, 0.20, 0.25, 0.30, 0.35))[1:]
    kruis = context.scene.get("cj_kruis_z")
    if heup and kruis is not None:  # boven het kruis zitten de dijen nog aan elkaar: daar raakt de snede ook de andere dij
        plekken = [p for p in plekken if p[0].to_translation().z < kruis - 1.0 * u]
        if not plekken:
            print(f"[cj-rig] {naam}, hinge instead of a ball: no spot below the crotch ({kruis / u:.0f} mm)", flush=True)
    def probeer(mk):
        for o in [o for o in context.view_layer.objects if o is not None]:
            o.select_set(False)
        doel.select_set(True)
        context.view_layer.objects.active = doel
        cursor.rotation_mode = "QUATERNION"
        cursor.matrix = mk
        voor = {o.name for o in bpy.data.objects}
        verlies.STRENG[0] = max(0.6 * lengte, 15 * u)
        scharnier_vorm.ACHTER_NU[0] = scharnier_vorm.ACHTER_KNIE if midden[0] else None  # plaats_gewricht zet hem terug
        scharnier_vorm.KORT_MM[0] = korte_arm.WAND_MM if kort[0] else None
        afstand.dicht_op[0] = dicht[0]  # naast de nek telt dan alleen de kogel met zijn bolnaad; bewijs met kogel_heel
        try:
            ok, _melding, nieuw = figuur.plaats_gewricht(context, sleutel, naam, graden_, herkomst,
                                                         soort_over=("HINGE", HEUP_STAND))
        finally:
            afstand.dicht_op[0] = False
            scharnier_vorm.KORT_MM[0] = None
        if not ok:
            print(f"[cj-rig] {naam}, hinge instead of a ball: {_melding}", flush=True)
            gezien.update(t for t in ("too thin", "too close to another joint") if t in (_melding or "").lower())
            return None, voor, None
        kapot = los_door_snede(nieuw, doel)
        if not kapot and dicht[0]:
            # Bewijs dat de nek heel bleef: elke kogel van de figuur beweegt nog even ver (zie afstand.dicht_op).
            kapot = (not heup and (kogel_fout(context, arm, naam, nieuw, doel) is not None
                                  or (heup_bereik(nieuw) or 0.0) < SCHOUDER_MIN)
                     or not all(kogel_heel(context, fig, b) for b in kogels_van_figuur(context.scene, fig)))
            if kapot:
                print(f"[cj-rig] {naam}, hinge instead of a ball: undone, range {heup_bereik(nieuw)}", flush=True)
        if not kapot and heup:  # #953 (Shino): de snede nam beide dijen mee (benen raken elkaar), dus geen eigen been
            from .heup_lijm import beide_dijen
            kapot = beide_dijen(context, arm, [d for d in nieuw or [] if d.get("cj_deel") in ("A", "B")]) is not None
        if not kapot and kort[0]:
            kapot = ((heup_bereik(nieuw) or 0.0) < SCHOUDER_MIN
                     or not korte_arm.buren_heel(context, fig, doel, nieuw, mk.to_translation(), 1.5 * dij, u))
        weg = verloren_stuk(context, doel, nieuw, mk.to_translation(), max(0.6 * lengte, 15 * u))
        if kapot or weg > VERLOREN_MAX or ver_weg(doel, nieuw, u, mk.to_translation(), max(verlies.STRENG[0], verlies.BEREIK[0])):
            print(f"[cj-rig] {naam}, hinge instead of a ball: cut, but undone (broken {kapot}, lost {weg:.3f})", flush=True)
            draai_terug(context, doel, voor)
            geheugen.afgekeurd("fout", "cut, but undone")
            return None, voor, None
        return nieuw, voor, heup_bereik(nieuw)

    # 1.2.15 (#881, run 3): de eerste plek die lukt is niet altijd de beste. Op AvatarSample_D (300 mm) gaf de eerste plek
    # van de rechterheup 0 tot 28 graden tegen 60 links (GEZIEN). Haalt een plek de eindstop niet (op 5 graden na),
    # dan onthouden, terugdraaien en de volgende plekken ook proberen; aan het eind de plek met het grootste bereik.
    beste, n = None, len(plekken)  # (graden, mk)
    for rang, (mk, _mm) in enumerate(plekken * 4):
        if rang in (n, 2 * n, 3 * n) and n:
            if beste is not None:
                break
            # 1.2.39, alleen als niets lukte: eerst dichter bij de nek (Prototype Pete: heup "keep 142 mm apart" van een nek
            # met een grote kraag, GEZIEN), dan met de as midden in het lid als het te dun was.
            if "too close to another joint" in gezien and not dicht[0]:
                dicht[0] = True
            elif "too thin" in gezien and not midden[0]:
                midden[0] = True
            elif heup and "too close to another joint" in gezien and solver_naam() == "MANIFOLD" and not kort[0]:
                kort[0] = True  # korte dij: PossumEnjoyer en het Rocketbox-kind (ronde 2, GEZIEN)
            else:
                break
        nieuw, voor, g = probeer(mk)
        if nieuw is None:
            continue
        if g is None or g >= graden_ - 5:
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


def schuin_voor(m, voor):
    """25 dec: dezelfde plek met het scharnier een achtste slag om de lidas, naar beide kanten; wat het meest naar voor
    buigt eerst, en alleen standen die echt naar voren buigen (minstens 0,5 op voor). Rechtshandig zoals gedraaid."""
    h, buig = m.col[0].to_3d().normalized(), m.col[1].to_3d().normalized()
    uit = []
    for t in (1.0, -1.0):
        k = m.copy()
        k.col[0][:3] = (h - buig * t).normalized()
        k.col[1][:3] = (buig + h * t).normalized()
        if k.col[1].to_3d().dot(voor) >= 0.5:
            uit.append(k)
    uit.sort(key=lambda k: -k.col[1].to_3d().dot(voor))
    return uit


def _binnen_bvh(bvh, punt):
    richtingen = (Vector((0.5774, 0.5774, 0.5774)), Vector((-0.7071, 0.1, -0.7)).normalized(),
                  Vector((0.13, -0.98, 0.17)).normalized())
    return sum(_snijpunten(bvh, punt, r) % 2 for r in richtingen) >= 2


BUUR = {"shoulder": "elbow", "hip": "knee"}


MAX_VLAKKEN_ZELF = 600_000  # dichte kopie die de knop zelf maakt van een open mesh: hooguit zoveel vlakken
ELLEBOOG_KRAP = 90  # graden van de elleboog als de schouder er anders niet naast past


# 1 jan (toetsen_vroid_haar en _heup, CI 5.3.0): draait een heupkogel minder dan dit, en haalt een scharnier op dezelfde
# dij minstens HEUP_SCHARNIER_MIN naar voren, dan het scharnier: met 10 graden kan een figuur niet zitten of lopen. Niet
# in de ronde met krappe knieën: op Michelle verdwenen dan beide heupen (terug naar 135, en daar past niets, GEZIEN).
HEUP_KOGEL_MIN, HEUP_SCHARNIER_MIN = 12.0, 50.0
KNIE_KRAP = 90  # 31 dec: graden van de knie als de heup er anders niet naast past


def arm_voor_arm(lijst, hoofd_nek=()):
    """Volgorde voor de ronde met krappe ellebogen: knieën en enkels, nek, dan per arm elleboog en schouder, dan heupen.
    Zo is een elleboog terug te draaien zonder de rest van het figuur over te doen. hoofd_nek: nekken die vooraan moeten
    blijven, omdat ze na de knieën geen plek meer hadden."""
    def plek(x):
        _bot, sleutel, naam = x
        if _bot in hoofd_nek:
            return -1, False
        if sleutel in ("ELBOW", "SHOULDER"):
            return 3 if naam.startswith("Left") else 4, sleutel != "ELBOW"
        return {"KNEE": 0, "ANKLE": 1, "NECK": 2}.get(sleutel, 5), False
    return sorted(lijst, key=plek)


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


def kogel_graden(nieuw):
    """Gemeten bereik van een net geplaatste kogel (graden, slechtste richting); niet gemeten telt als genoeg."""
    from .figuur import graden
    for d in nieuw or []:
        if d.get("cj_deel") in ("A", "B") and d.get("cj_soort", "KOGEL") == "KOGEL":
            g = graden(d)[1]
            return 180.0 if g is None else g
    return 180.0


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
    """Naam van de figuur zonder wat de knoppen er zelf aan plakten: "Dog_watertight_A_A" -> "Dog".
    Bestanden van voor 1.2.35 hebben nog _gesloten."""
    uit = fig
    while True:
        kort = re.sub(r"(_watertight|_gesloten|_[AB])$", "", uit)
        if kort == uit or not kort:
            return uit
        uit = kort


def ver_langs(punten, punt, richting):
    """Index van het punt dat het verst langs richting voorbij punt ligt (het midden van het lid voorbij het gewricht)."""
    return max(range(len(punten)), key=lambda i: (punten[i] - punt).dot(richting))
KLEINE_KOGEL_MIN_MM = 3.0  # #953: de schouder probeert geen kogel kleiner dan dit (breekt bij poseren)
KLEINE_KOGEL_DEEL = 0.75  # #1137: de kleinste kogel die de schouder probeert, als deel van de Auto-maat
KLEINE_KOGEL_STAPPEN = 6  # even veel pogingen als sinds #953 (elke poging is een hele ronde plekken)


def kleinere_maten(d0):
    """#1137: de kleinere schoudermaten na "too close", van iets onder Auto tot 0,75 keer Auto.
    Eerst zakte dit vast hooguit 3 mm (6 x 0,5); op AvatarSample_F 50 cm (Auto rond 16 mm) was dat te weinig en
    vielen beide schouders weg terwijl 40 cm wel paste. Nu schaalt de stap mee: nooit kleiner dan 0,5 mm,
    zo dat de laatste poging op 0,75 keer Auto ligt; onder KLEINE_KOGEL_MIN_MM nooit."""
    stap = max(0.5, d0 * (1 - KLEINE_KOGEL_DEEL) / KLEINE_KOGEL_STAPPEN)
    return [round(d0 - stap * k, 3) for k in range(1, KLEINE_KOGEL_STAPPEN + 1) if d0 - stap * k >= KLEINE_KOGEL_MIN_MM]
KOGEL_MIN_DEEL = 0.4  # kleinste kogel (diameter) als deel van de breedte van het lid bij de snede
# Pro 1.2.25 (CI 48974493866, GEZIEN 12 dec): bij de nek telt het haar mee in de breedte. Op AvatarSample_D (gids, scène
# in meters) smelt de remesh het haar achter tegen de nek; de "nek" is dan 18,5 tot 19,3 mm. Of de kogel 8,5 of 7 mm
# werd, hing af van een verschil in de voxel van 0,0001 mm (0,002693 goed, 0,0027 mis, 0,002716 goed; met en zonder
# dikte van de rok precies gelijk bij dezelfde voxel). Een kogel van 7 mm in die nek is goed; 0,4 wees hem af.
KOGEL_MIN_DEEL_NEK = 0.35
BEIDE_GENOEG = 4  # zoveel plekken achter elkaar met "both legs"


# 14 dec (eerste klantprint in PLA): harde ondergrens van de steel. Sinds 15 dec (hoofdchat) maat.NEK_ONDER_MM (2,5
# mm, GOK): een Good fit met een steel van 2,5 tot 3 mm gaat voor Tight met een dikkere steel. Daaronder slaat
# Figure from rig de kogel over met een melding.
from ..maat import NEK_ONDER_MM  # noqa: E402


def steel_te_dun(nieuw, u):
    """True als de steel (nek) van de nieuwe kogel dunner is dan NEK_ONDER_MM. Zonder gegevens: False."""
    for d in nieuw or []:
        if d.get("cj_deel") == "A" and d.get("cj_soort", "KOGEL") == "KOGEL" and "cj_nek_r" in d:
            return 2 * float(d["cj_nek_r"]) / u < NEK_ONDER_MM - 1e-6
    return False


def _log_maat(naam, nieuw, u, fout):
    """Nakeuring 4 (15 dec, M1): een regel per kogel in de console (e2e-log): diameter, breedte bij de snede,
    Auto-keuze, passing en de verhouding kogel gedeeld door breedte. Alleen lezen, verandert niets."""
    for d in nieuw or []:
        if d.get("cj_deel") in ("A", "B") and d.get("cj_soort", "KOGEL") == "KOGEL":
            dia, b = 2 * float(d.get("cj_kogel_r", 0.0)) / u, float(d.get("cj_breedte_mm", -1.0))
            print(f"cj-maat {naam}: kogel {dia:.2f} mm, breedte {b:.2f} mm, verhouding "
                  f"{dia / b if b > 0 else -1:.2f}, auto {d.get('cj_auto_keuze', '?')}, passing "
                  f"{d.get('cj_passing', d.get('cj_kleur', '?'))}, wand {float(d.get('cj_wand_mm', -1)):.2f} mm, stand {d.get('cj_hoek', '?')}, nek "
                  f"{2 * float(d.get('cj_nek_r', 0.0)) / u:.2f} mm, pogingen {d.get('cj_pogingen', '')}, "
                  f"{('overgeslagen: ' + fout) if fout else 'geplaatst'}", flush=True)
            return


def kogel_te_klein(nieuw, u, deel=None):
    """Pro 1.1 (run 21): True als de automatische maat een kogel koos die veel kleiner is dan het lid (diameter onder
    0,4 keer de breedte bij de snede). Gezien op de MakeHuman-mens: kogel van 2,5 mm in een dij van 20,7 mm, Good
    fit volgens de wand, maar zo'n kogel breekt bij het poseren. Zonder gegevens: False."""
    for d in nieuw or []:
        if d.get("cj_deel") in ("A", "B") and d.get("cj_soort", "KOGEL") == "KOGEL":
            b, r = float(d.get("cj_breedte_mm", -1.0)), float(d.get("cj_kogel_r", 0.0)) / u
            return b > 0 and 2 * r < (KOGEL_MIN_DEEL if deel is None else deel) * b
    return False


# 1 jan (Big Vegas: een kogel van 9 mm onder een dikke buik; de beweegspleet liep 53 mm door en nam een wig van 38 cm3 uit
# de buik mee, 99 keer de kogel en 2,9% van het figuur. Xbot-nek: 84 keer, 3,9%, de bovenkant van de schouders).
# De nek van VRoid A: 98 keer, 3,2%. Gewone kogels op 24 figuren zaten op hooguit 15 keer (GEZIEN, 5.3.0). Beide grenzen tellen.
WIG_KOGELS, WIG_DEEL = 20.0, 0.02


def wig_weg(context, bron, nieuw):
    """True als een kogelsnede veel meer van het figuur weghaalt dan het gewricht zelf nodig heeft: de inhoud van bron
    min die van deel A en B, tegen de inhoud van de kogel. verloren_stuk (6% van de punten) ziet zo'n wig niet."""
    import bmesh
    delen = {d.get("cj_deel"): d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")}
    r = float(delen["B"].get("cj_kogel_r", 0.0)) if len(delen) == 2 else 0.0
    if r <= 0:
        return False

    dg = context.evaluated_depsgraph_get()

    def inhoud(ob):
        bm = bmesh.new()
        bm.from_object(ob, dg)  # met modifiers, net als verloren_stuk
        v = abs(bm.calc_volume(signed=True) * ob.matrix_world.determinant())
        bm.free()
        return v
    heel = inhoud(bron)
    weg = heel - sum(inhoud(d) for d in delen.values())
    return weg > WIG_KOGELS * 4 / 3 * math.pi * r ** 3 and weg > WIG_DEEL * heel


def stukken(ob):
    """Aantal losse stukken (via gedeelde randen) van een mesh-object."""
    from .scharnier_zwaai import stukken as tel
    return tel(ob.data)


def los_door_snede(delen, bron):
    """Liet de snede een stuk los achter? Losse onderdelen die al in `bron` zaten (een haarpunt, een oog) tellen niet mee:
    een schone snede maakt er precies een stuk bij. Voor 25 dec telde elk los stuk, en kreeg een figuur met drie losse
    haarpunten (Avatar_Orion.vrm) na twintig minuten geen enkel gewricht. Zelfde regel als scharnier.los_stuk."""
    twee = [d for d in delen or [] if d.get("cj_deel") in ("A", "B") and d.type == "MESH"]
    aantal = [stukken(d) for d in twee]
    if max(aantal, default=1) <= 1:
        return False
    if sum(aantal) > stukken(bron) + 1:
        return True
    from .. import los_stuk
    from ..eigenschappen import eenheid_per_mm
    mes = [_echte_mesh(d) for d in [bron, *twee]]
    try:
        return los_stuk.nieuwe_brokken(mes[0], mes[1:], eenheid_per_mm(bpy.context.scene)) > 0
    finally:
        for me in mes:
            bpy.data.meshes.remove(me)


def _echte_mesh(ob):
    """Kopie van de mesh zoals hij in beeld gevormd is (Armature-modifier), op zijn echte plek in de wereld."""
    from ..uit_elkaar import echte_matrix
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.transform(echte_matrix(ob))
    return me


RAND_MM = 1.0  # zoveel mag de buitenmaat van het figuur in een richting krimpen
RICHTINGEN = [Vector(r).normalized() for r in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1),
                                               (0, 1, 1), (0, 1, -1), (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))]


def ver_weg(bron, nieuw, u, centrum, straal):
    """Haalde het scharnier ver van het gewricht iets weg? 25 dec (keuring, Soldier.glb van 300 mm): de wangen van een
    elleboog liepen langs de scharnieras door het hoofd, de kruin was eraf en het scharnier zei "Hinge placed" met een
    waarschuwing die Figure from rig niet liet zien. verloren_stuk (6%) zag het niet. Met Manifold weigert verlies.py
    zo'n snede al (STRENG). Hier voor elke versie: buiten de bol om het gewricht steekt het figuur in een van 13
    richtingen meer dan RAND_MM verder uit dan de delen samen."""
    twee = [d for d in nieuw or [] if d.get("cj_deel") in ("A", "B") and d.type == "MESH"]
    import numpy as np
    r = np.array([list(v) for v in RICHTINGEN])
    maten = []
    for ob in [bron, *twee]:
        me = _echte_mesh(ob)
        co = np.empty(len(me.vertices) * 3, dtype=np.float32)
        me.vertices.foreach_get("co", co)
        bpy.data.meshes.remove(me)
        if not len(co):
            return False
        co = co.reshape(-1, 3)
        if ob is bron:
            co = co[np.linalg.norm(co - np.array(centrum), axis=1) > straal]
            if not len(co):
                return False
        ver = co @ r.T
        maten.append((ver.min(0), ver.max(0)))
    laag, hoog = np.min([m[0] for m in maten[1:]], axis=0), np.max([m[1] for m in maten[1:]], axis=0)
    return bool(max((laag - maten[0][0]).max(), (maten[0][1] - hoog).max()) > RAND_MM * u)


LOS_DEEL = 0.15  # een los stuk telt als het minstens zo'n deel van de lengte van zijn deel is (kleiner: snipper)
LOS_TEKST = "a loose piece with no joint stayed inside this part; check it before you print"


def los_stukken(ob):
    """Mixamo-proef 10 dec (punt 1): na Figure from rig zat een los onderbeen in het romp-deel, zonder melding (de knie
    was overgeslagen: "the cut lost part of the model"). Telt de losse stukken naast het grootste die minstens LOS_DEEL
    van de langste maat van het deel zijn. Kleinere stukjes zijn snippers (snippers.py) of details zoals oogbollen."""
    import bmesh
    if ob.type != "MESH" or not ob.data.vertices:
        return 0
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.verts.ensure_lookup_table()
    gezien, maten = set(), []
    for v in bm.verts:
        if v.index in gezien:
            continue
        lo, hi = Vector(v.co), Vector(v.co)
        rij = [v]
        gezien.add(v.index)
        while rij:
            w = rij.pop()
            for i in range(3):
                lo[i], hi[i] = min(lo[i], w.co[i]), max(hi[i], w.co[i])
            for e in w.link_edges:
                o = e.other_vert(w)
                if o.index not in gezien:
                    gezien.add(o.index)
                    rij.append(o)
        maten.append(max(hi - lo))
    bm.free()
    if len(maten) < 2:
        return 0
    maten.sort(reverse=True)
    return sum(1 for m in maten[1:] if m >= LOS_DEEL * maten[0])


def verloren_stuk(context, bron, nieuw, centrum, straal, n=400):
    """Pro 1.1 vangnet (17 nov run 19, Blender 4.2.23): na een gelukte scharniersnede kan een ver lid helemaal weg
    zijn (toetsfiguur met armen: de rechterscheen zat in geen enkel deel meer, daarna "joint outside the mesh").
    Neem tot n punten van de bron, 0,6 mm naar binnen geschoven; buiten een bol rond het gewricht moet elk punt in een
    van de nieuwe delen liggen. Geeft het deel van de punten dat nergens ligt (0.0 tot 1.0). Gemeten 17 nov: een
    verloren scheen 9 tot 12%; Make watertight-kopieën (knight_yellow) 3 tot 6% door binnenschillen die de UNION
    terecht weghaalt. Daarom de grens 6%.
    11 dec (MakeHuman-mens van een koper, rig in rust plat op de grond): de punten komen uit de mesh zoals hij er in de
    pose bij staat (geëvalueerd, met de Armature-modifier), net als de BVH van de bron en de delen. Eerst las dit de
    rust (bron.data): bij een rig waarvan rust en pose verschillen lagen de proefpunten dan ergens anders dan de delen."""
    from ..eigenschappen import eenheid_per_mm
    delen = [d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")]
    if not delen or not bron.data.vertices:
        return 0.0
    dg = context.evaluated_depsgraph_get()
    # 1.2.24 (R2, kopersreis 11 dec): de delen op hun echte plek. Met Exploded view aan (de standaard) stond deel B
    # 1,5 kogel verder; op de VRoid-voorbeeldavatar telde de nek daardoor 14 tot 18% "verloren" (het hele hoofd lag
    # 11 mm verschoven), met Exploded view uit 0,2% op dezelfde snede (GEZIEN). Toetsen draaiden met Exploded view uit.
    bvhs = [bvh_van(d, dg, echt=True) for d in delen]
    eigen = bvh_van(bron, dg, echt=True)  # ook de bron: een gewricht op een verschoven deel B (keuring 1.2.24 K1)
    u = eenheid_per_mm(context.scene)
    from ..uit_elkaar import echte_matrix
    mw = echte_matrix(bron)
    rot = mw.to_3x3()
    ev = bron.evaluated_get(dg)
    me = ev.to_mesh()
    try:
        vs = [(v.co.copy(), v.normal.copy()) for v in me.vertices]
    finally:
        ev.to_mesh_clear()
    stap = max(1, len(vs) // n)
    geteld = mis = 0
    for co, normaal_v in vs[::stap]:
        p = mw @ co - (rot @ normaal_v).normalized() * 0.6 * u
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


def _houd_stand(arm, lijst):
    """Voor recht_bot.recht: een bot met eigen grenzen blijft zoals het is, want die gelden om zijn eigen X-as. Het bot
    aan de andere kant dan ook: dat krijgt dezelfde grens en buigkant (spiegel_stops). Zonder dit boog de knie zonder
    grens opzij (keuring 28 dec, M1)."""
    met = {sleutel for b, sleutel, _n in lijst if grens_x(arm.pose.bones[b]) is not None}
    vast = {b for b, sleutel, _n in lijst if sleutel in met}
    return lambda pb: pb.name in vast or grens_x(pb) is not None


def driekwart(armature, pose_bot):
    """Punt (wereld) op driekwart van het bot: zeker in het lid, voorbij het gewricht.
    8 dec: wijst het bot niet naar zijn kind (FBX of glTF zonder botrichting: dijbot recht omhoog), dan lag dit
    punt in de romp, en de romp bevat de andere heup: vals "both legs" (GEZIEN, toetsen_mens.py CJ_RIG_FBX=1).
    Dan driekwart van de botkop naar de kop van het kind."""
    mw = armature.matrix_world
    kop, eind = mw @ pose_bot.head, bot_staart(armature, pose_bot)
    if (getattr(pose_bot, "cj_recht", False) and pose_bot.children  # 28 dec: rechtgezet, maar nog even kort
            or is_scheef(armature, pose_bot) or _omgekeerd(armature, pose_bot)):
        eind = max((mw @ c.head for c in pose_bot.children), key=lambda v: (v - kop).length)
    return kop + 0.75 * (eind - kop)


def driekwart_lid(armature, pb, knie):
    """Als driekwart, maar bij een dij of bovenarm gemeten naar de kop van de herkende knie of elleboog. 1 jan (VRoid met
    Temperance): het dijbot is daar 13 mm, want het wijst naar een hulpbotje; de knie ligt op 65 mm. Driekwart van 13 mm
    lag nog in het bekken, op de rand van de kom. Dan keurde kogel_fout een goede heup de ene keer af ("both legs") en
    de andere keer niet, met dezelfde zip en hetzelfde figuur (GEZIEN, AvatarSample_D)."""
    h = herken(pb.name, knie)
    verder = {"HIP": "KNEE", "SHOULDER": "ELBOW"}.get(h[0]) if h else None
    if verder:
        rij = list(pb.children)
        while rij:
            c = rij.pop(0)
            hc = herken(c.name, knie)
            if hc and hc[0] == verder and hc[1].split()[0] == h[1].split()[0]:
                kop = armature.matrix_world @ pb.head
                return kop + 0.75 * (armature.matrix_world @ c.head - kop)
            rij += list(c.children)
    return driekwart(armature, pb)


def _door_romp(context, armature, naam, delen):
    """1.2.38 (gewone mens, Microsoft Rocketbox): True als een schouder- of neksnede door de romp gaat: dan liggen botten van
    de romp in beide delen. Romp: de wervels onder het gewricht (niet het bot er vlak onder), bij een schouder ook de nek,
    bij een nek ook de schouders en heupen. Los van waar het lid zelf ligt: dat meetpunt viel in de spleet van de
    elleboog, en toen sloeg kogel_fout zichzelf stil over (arm met borst en hoofd eraan, als gelukt gemeld)."""
    knie = knie_kanten((pb.name for pb in armature.pose.bones), ouders_van(armature))
    soort = {pb.name: (herken(pb.name, knie) or ("", "")) for pb in armature.pose.bones}
    eigen = next((pb for pb in armature.pose.bones if soort[pb.name][1] == naam), None)
    if eigen is None or soort[eigen.name][0] not in ("SHOULDER", "NECK"):
        return False
    erbij = ("NECK",) if soort[eigen.name][0] == "SHOULDER" else ("SHOULDER", "HIP")
    romp = list(eigen.parent_recursive[1:]) + [pb for pb in armature.pose.bones if soort[pb.name][0] in erbij]
    dg = context.evaluated_depsgraph_get()
    punten = [armature.matrix_world @ pb.head for pb in romp]
    return sum(any(binnen_streng(d, q, dg) for q in punten) for d in delen) > 1


def _stuk_hoofd(armature, arm_deel, eigen, knie, bron):
    """1.2.41 (Rogue, ronde 2, GEZIEN): de schoudersnede liep omhoog door het haar en de arm kreeg de zijkant van het hoofd
    mee. Een arm die zelf niet omhoog staat, hoort dicht bij de hals niet ver boven de nek uit te komen."""
    from ..uit_elkaar import echte_matrix
    mw = armature.matrix_world
    nek = next((mw @ pb.head for pb in armature.pose.bones if (herken(pb.name, knie) or ("",))[0] == "NECK"), None)
    if nek is None:
        return False
    hoog = max((echte_matrix(bron) @ Vector(c)).z for c in bron.bound_box) - min((mw @ pb.head).z for pb in armature.pose.bones)
    botten = [eigen, *eigen.children_recursive]
    if max(max((mw @ pb.head).z, (mw @ pb.tail).z) for pb in botten) > nek.z + 0.03 * hoog:
        return False
    elleboog = min((mw @ c.head for c in eigen.children), key=lambda p: abs(p.x - nek.x), default=mw @ eigen.tail)
    breed, m = abs(elleboog.x - nek.x), echte_matrix(arm_deel)
    return any(p.z > nek.z + 0.12 * hoog and abs(p.x - nek.x) < breed for p in (m @ v.co for v in arm_deel.data.vertices))


def kogel_fout(context, armature, naam, nieuw, bron):
    """Pro 1.1 vangnet (run 14, echte Meshy-figuren): een kogel die meer dan zijn eigen lid meeneemt of een los stuk
    achterlaat is kapot, ook als de delen gesloten zijn. Gezien op knight_yellow: de heupkogel nam beide benen mee (de
    tuniek verbindt ze) en liet een blokje van 5 mm in het kruis achter. Geeft een melding, of None als het goed is.
    Meer dan zijn lid: deel B (het lid voorbij het gewricht) bevat de kop van een herkend bot van de andere kant."""
    delen = [d for d in nieuw or [] if d.get("cj_deel") in ("A", "B") and d.type == "MESH"]
    if los_door_snede(delen, bron):
        return "the cut left a loose piece here, place it by hand"
    from . import nek_taille
    if delen and nek_taille.door_gezicht(context, naam, delen):
        return "the cut would go through the face here, place it by hand"
    ander = ander_kant(naam)
    if delen and _door_romp(context, armature, naam, delen):
        return "the cut would go through the body here, place it by hand"
    if not delen or ander is None:
        return None
    andere_kant = ander.split()[0]  # "Left" of "Right"
    dg = context.evaluated_depsgraph_get()
    # Het lid is het deel waar het eigen bot (op driekwart) in ligt, niet vast deel B: welke kant A of B heet hangt
    # aan de stand van de cursor, en in 5.2.3 was B bij de linkerheup de romp (run 15: vals "both arms").
    knie = knie_kanten((pb.name for pb in armature.pose.bones), ouders_van(armature))
    eigen = next((pb for pb in armature.pose.bones if (herken(pb.name, knie) or (None, ""))[1] == naam), None)
    b = None
    if eigen is not None:
        p = driekwart_lid(armature, eigen, knie)
        b = next((d for d in delen if binnen_streng(d, p, dg)), None)
    if b is None:
        return None
    # Alleen botten van hetzelfde soort lid tellen (een heup kan geen arm meenemen; run 17 gaf vals "both arms").
    benen = ("HIP", "KNEE", "ANKLE")
    eigen_soort = (herken(eigen.name, knie) or ("",))[0]
    # 31 dec (Ready Player Me-avatar, keuring 1.2.35 A1): een kogel van 24 mm in de oksel sneed schuin door de romp en
    # gaf een "arm" met beide benen eraan. Een arm met een been erin is altijd fout, ook als de andere arm vrij is.
    if eigen_soort in ("SHOULDER", "ELBOW"):
        for pb in armature.pose.bones:
            if (herken(pb.name, knie) or ("",))[0] in ("HIP", "KNEE") and any(
                    binnen_streng(b, q, dg) for q in (armature.matrix_world @ pb.head, driekwart_lid(armature, pb, knie))):
                return "the cut would go through the body here, place it by hand"
        if _stuk_hoofd(armature, b, eigen, knie, bron):
            return "the cut would take a piece of the head along, place it by hand"
    for pb in armature.pose.bones:
        h = herken(pb.name, knie)
        if h is None or not h[1].startswith(andere_kant + " "):
            continue
        if (h[0] in benen) != (eigen_soort in benen):
            continue
        # 23 dec (goblin, 150 mm): de schoudersnede ging dwars door de borst; de kop van de andere arm lag net boven de
        # snede, zijn hand eronder. Het kwam als gelukte "left upper arm" uit de knop, met hoofd en al. Daarom ook
        # driekwart van het andere bot.
        if any(binnen_streng(b, q, dg) for q in (armature.matrix_world @ pb.head, driekwart_lid(armature, pb, knie))):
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


def onthoud_alles(context):
    """Wat er staat voordat de knop begint. Op het object zelf, niet op naam: noem_delen hernoemt ook oudere delen, en
    op naam gingen die na een fout weg uit het bestand (nakeuring 29 dec, nagespeeld)."""
    laag = context.view_layer.objects
    return ({o.as_pointer() for o in bpy.data.objects}, {o.as_pointer(): (o.hide_get(), o.select_get()) for o in laag},
            context.active_object)


def alles_terug(context, stond):
    """Na een fout: weg wat de knop maakte, en in beeld en gekozen wat dat was (nakeuring 29 dec: losse delen bleven
    over het model heen staan). stond: uit onthoud_alles."""
    er_was, staat, actief = stond
    for ob in [o for o in bpy.data.objects if o.as_pointer() not in er_was]:
        me = ob.data if ob.type == "MESH" else None
        bpy.data.objects.remove(ob, do_unlink=True)
        if me is not None and me.users == 0:
            bpy.data.meshes.remove(me)
    for o in context.view_layer.objects:
        verborgen, gekozen = staat.get(o.as_pointer(), (o.hide_get(), False))
        o.hide_set(verborgen)
        if not verborgen:
            o.select_set(gekozen)
    if actief is not None:
        context.view_layer.objects.active = actief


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


def _past_op_kind(arm, b):
    """Eindigt het bot bij de kop van een kindbot (binnen een kwart van die afstand)? Zo niet, dan zegt zijn staart niets
    over waar het lid loopt: na glTF-import wijst elk bot omhoog of is het veel langer dan het lid."""
    mw = arm.matrix_world
    kop, staart = mw @ b.head, mw @ b.tail
    return any((staart - mw @ k.head).length <= 0.25 * (mw @ k.head - kop).length for k in b.children)


def bot_midden(arm, b):
    """Het midden van een bot (wereld), voor bot_punten. 1.2.37 (Meebit): eindigt het bot niet bij een kind, dan het
    midden tussen zijn kop en de kop van het verste kind. Het midden van het scheenbot lag anders vlak bij de heup, in de
    romp, en romp, dij en been kregen elkaars naam. Een laatste bot (hand) heeft geen kind; past het bot erboven al
    niet, dan telt alleen zijn kop."""
    mw = arm.matrix_world
    if naar_kind(arm, b) is not None:
        if not _past_op_kind(arm, b):
            return mw @ b.head + naar_kind(arm, b) * (0.5 * _kind_afstand(arm, b))
    elif b.parent is not None and not _past_op_kind(arm, b.parent):
        return mw @ b.head
    return mw @ ((b.head + b.tail) / 2)


def bot_punten(arm, pb, punt):
    """#879: punten die zeker aan de kant van het lid liggen (het midden van elk bot eronder: hoofd, hand, vingers,
    voet; zonder botten eronder het verre deel van het bot zelf) en punten die zeker aan de kant van de romp liggen (het midden van de twee
    botten erboven). Bij een kogel ligt het midden van de kogel diep in de kom, dus punten dicht bij de snede zeggen
    niets; daarom tellen de botten eronder en erboven mee."""
    mw = arm.matrix_world
    kop, staart = mw @ pb.head, bot_staart(arm, pb)
    rest = (staart - kop).normalized().dot(staart - punt)
    voorbij = [bot_midden(arm, b) for k in _lid_kinderen(pb) for b in [k] + list(k.children_recursive)]
    if not voorbij and rest > 0:
        # Alleen zonder botten eronder het verre deel van het bot zelf: na glTF-import wijst een bot recht omhoog,
        # bij een scheenbeen dus terug naar de dij (gezien in toetsen_rig_omhoog.py: de romp heette "right shin").
        voorbij = [punt + (staart - punt) * f for f in (0.6, 0.8, 0.95)]
    erboven, b = [], pb.parent
    for _ in range(2):
        if b is None:
            break
        erboven.append(bot_midden(arm, b))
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

    def in_bol(q):
        # 23 dec (kikker): het hoofdbot ligt vlak voorbij de nek, dus in de kogel, en die hoort bij het andere deel. Zo'n
        # punt zegt niets; anders kregen hoofd en romp elkaars naam (ook in de bestandsnaam van de STL).
        d = delen[0]
        return (d.get("cj_soort", "KOGEL") == "KOGEL" and "cj_centrum" in d
                and (q - Vector(d["cj_centrum"])).length < 1.05 * float(d.get("cj_kogel_r", 0.0)))

    if botten is not None:
        score = [0, 0]
        for punten, teken in ((botten[0], 1), (botten[1], -1)):
            for q in punten:
                if in_bol(q):
                    continue
                # 23 dec (kikker): met Exploded view (de standaard) staat deel B al verschoven; het hoofdbot lag dan in
                # de kogel van de romp en hoofd en romp kregen elkaars naam. De botten staan op de echte plek.
                raak = deel_met(context, delen, q, echt=True)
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
        raak = None if in_bol(p) else deel_met(context, delen, p, echt=True)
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


def _in_kader(ob, punt, mw=None):
    hoeken = [(ob.matrix_world if mw is None else mw) @ Vector(h) for h in ob.bound_box]
    return all(min(h[i] for h in hoeken) - 1e-4 <= punt[i] <= max(h[i] for h in hoeken) + 1e-4 for i in range(3))


def deel_met(context, kandidaten, punt, echt=False):
    """Het deel van de figuur waar het punt in ligt (het diepste, als het in meer ligt), of None.
    echt=True: de delen op hun echte plek, zonder de verschuiving van Exploded view (zie bvh_van)."""
    from ..uit_elkaar import echte_matrix
    context.view_layer.update()  # kader van een net gesneden deel is anders nog oud
    dg = context.evaluated_depsgraph_get()
    beste = None
    for ob in kandidaten:
        mw = echte_matrix(ob) if echt else None
        if not _in_kader(ob, punt, mw):
            # Run 18 (MakeHuman-mens, 220 mm): het teken van de normaal is op een naad soms vals; een ver deel (de
            # onderarm) "bevatte" zo de knie en won als diepste. Een punt buiten het kader van een deel ligt er nooit in.
            continue
        ok, afst = binnen(ob, punt, dg, mw)
        if ok and (beste is None or afst > beste[1]):
            beste = (ob, afst)
    return None if beste is None else beste[0]


class CLICK_JOINTS_OT_figuur_uit_rig(bpy.types.Operator):
    bl_idname = "click_joints.figuur_uit_rig"
    bl_label = "Figure from rig"
    bl_description = ("Read the rig of this mesh and place the right joint on each main bone: ball joints for "
                      "shoulders and neck, hinges with an end stop for elbows and knees. Hips get a ball joint, "
                      "or a hinge that swings forward where no ball fits")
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
            with voortgang(context.window_manager, 100) as self._stap:
                # 11 dec (MakeHuman-mens van een koper): verliest een snede op de fijne mesh een stuk, dan nog eens
                # op een dichte kopie (rig_dicht.py). Het eindbericht komt pas na die keuze.
                from .rig_dicht import met_dichte_kopie
                from .. import gewricht
                self._uitslag = None
                from .. import maat
                from . import afstand, een_lid_diep, geheugen, verlies
                from .benen_open import herstel, klaar
                een_lid_diep.RIG[0] = True
                geheugen.begin()
                from . import nek_taille
                nek_taille.GRENS[0] = None
                gewricht.STIL[0] = True  # 1.2.24 (R1): geen tussenmeldingen van elke poging, alleen het eindbericht
                maat.NEK_EERST[0] = True  # 15 dec: steel van 3 mm gaat voor de grootste stand (maat.NEK_EERST)
                try:
                    self._eigen_kopie = False
                    stond = onthoud_alles(context)
                    uit = met_dichte_kopie(self, context)
                    klaar(self._eigen_kopie)  # pas hier: rig_dicht kan een ronde met open benen nog terugdraaien
                except Exception:
                    try:
                        herstel(context)  # de rig van de koper niet open laten staan
                    finally:
                        alles_terug(context, stond)
                    raise
                finally:
                    verlies.STRENG[0] = None
                    een_lid_diep.RIG[0] = False
                    geheugen.klaar()
                    afstand.kk_uit[0], afstand.dicht_op[0], afstand.kraag_weg[0] = False, False, False  # ook na een fout halverwege
                    gewricht.STIL[0] = False
                    maat.NEK_EERST[0] = False
                if self._uitslag is not None:
                    self.report(*self._uitslag)
                return uit
        finally:
            if inst.as_bron != oud_as:
                inst.as_bron = oud_as

    def _benen_open(self, context, arm, lijst, mesh):
        """(mesh, graden): staan de benen vast aan elkaar, dan een nieuwe dichte kopie met de benen open (benen_open).
        De oude kopie blijft verborgen staan tot benen_open.klaar of benen_open.herstel."""
        from ..eigenschappen import eenheid_per_mm
        from ..gesloten import dichte_kopie
        from .benen_open import open_benen
        voxel = mesh.get("cj_voxel") or context.scene.click_joints.voxel_mm * eenheid_per_mm(context.scene)

        def nieuwe_kopie(bronnen):
            kopie, _fout = dichte_kopie(context, bronnen, voxel, mesh.name)
            if kopie is not None:
                kopie.modifiers.new("Armature", "ARMATURE").object = arm
                kopie["cj_gesloten"] = True
                kopie["cj_bron"] = mesh.get("cj_bron", bronnen[0].name)
                if len(bronnen) > 1:
                    kopie["cj_delen"] = [o.name for o in bronnen]
            return kopie

        nieuw, graden = open_benen(context, arm, mesh, figuur_voor(arm, lijst), nieuwe_kopie,
                                   knie_ook=self._knie_ook)
        if graden:
            mesh.hide_set(True)
            mesh.select_set(False)
            nieuw.select_set(True)
            context.view_layer.objects.active = nieuw
            context.view_layer.update()
        return nieuw, graden

    _knie_ook = False  # 1.2.40: een knie viel af omdat de broekspijpen elkaar daar raken; dan ook daarvoor de benen open

    def _uit_rig(self, context):
        from . import figuur
        from ..eigenschappen import eenheid_per_mm
        mesh = context.active_object
        arm = zoek_armature(mesh)
        if arm is None:
            self.report({"WARNING"}, "No rig found: this mesh has no Armature modifier or armature parent.")
            return {"CANCELLED"}
        begin, bron = {o.name for o in bpy.data.objects}, mesh
        lijst = gewrichten(arm, self.meer)
        if not lijst:
            self.report({"WARNING"}, f"No shoulders, elbows, hips, knees or neck found in the bone names of {arm.name}.")
            return {"CANCELLED"}
        context.view_layer.update()  # pose-matrices pas na een evaluatie betrouwbaar
        # Issue 675: een personage is zelden één mesh (MPFB: haar, ogen en elk kledingstuk apart op de rig). Staan er
        # meer zichtbare meshes op deze rig, dan eerst één dichte mesh van alles samen, zodat de broek bij de knie mee
        # gesneden wordt. Eén mesh: precies zoals voor 675.
        from ..gesloten import dichte_kopie, delen_tekst, figuur_delen, fout_tekst, is_gesloten
        mee, buiten = figuur_delen(context, mesh)
        # 28 dec (Mech Suit van Sketchfab, 1 mesh met 23.768 open randen): elke snede weigerde met "Click Make watertight
        # first". Dan maakt de knop die kopie zelf, net als bij meer meshes. Lukt dat niet, dan blijft het zoals het was.
        open_mesh = len(mee) == 1 and not mesh.get("cj_deel") and not mesh.get("cj_gesloten") and not is_gesloten(
            mesh, context.evaluated_depsgraph_get())[0]
        samen = delen_tekst(mee, buiten)
        samengevoegd = len(mee) > 1 or open_mesh
        kopie = None
        if samengevoegd:
            voxel = context.scene.click_joints.voxel_mm * eenheid_per_mm(context.scene)
            kopie, fout = dichte_kopie(context, mee, voxel, mesh.name + "_watertight")
            if open_mesh and kopie is not None and len(kopie.data.polygons) > MAX_VLAKKEN_ZELF:
                # Mech Suit (300 mm, armen wijd): 1,26 miljoen vlakken, 5 GB geheugen en 20 s per snede (GEZIEN).
                voxel = kopie["cj_voxel"] * (len(kopie.data.polygons) / MAX_VLAKKEN_ZELF) ** 0.5 * 1.05
                draai_terug(context, mesh, {o.name for o in bpy.data.objects if o is not kopie})
                kopie, fout = dichte_kopie(context, mee, voxel, mesh.name + "_watertight")
            if kopie is None and not open_mesh:
                self.report({"ERROR"}, f"Could not join {samen} into one watertight mesh: " + fout_tekst(fout))
                return {"CANCELLED"}
        if kopie is not None:
            samen = delen_tekst(mee, buiten)  # R10 (1.2.26, keuring M2): pas nu weet de tekst welke dubbele mesh wegbleef
            gekozen = context.scene.click_joints.voxel_mm * eenheid_per_mm(context.scene)
            if kopie["cj_voxel"] > gekozen * 1.001:  # groot model: grotere voxel tegen geheugen vol (veilige_voxel)
                samen += (", " if samen else "") + (
                    f"voxel {kopie['cj_voxel'] / eenheid_per_mm(context.scene):.2f} mm for this large model")
            kopie.modifiers.new("Armature", "ARMATURE").object = arm  # zonder vertex groups: blijft in deze pose
            kopie["cj_gesloten"] = True
            kopie["cj_bron"] = mesh.name
            kopie["cj_delen"] = [o.name for o in mee]
            for o in mee:
                o.hide_set(True)
            mesh = kopie
            context.view_layer.update()
        self._eigen_kopie = self._eigen_kopie or kopie is not None
        self._al_dicht = kopie is not None or bool(mesh.get("cj_voxel"))  # rig_dicht: dan geen tweede poging
        mesh, geopend = self._benen_open(context, arm, lijst, mesh)  # 28 dec: voeten of broekspijpen tegen elkaar
        echte_arm = arm
        if heeft_voeten(arm, lijst):  # 28 dec: botten die niet langs hun lid liggen (recht_bot.py)
            from .recht_bot import recht
            arm = recht(arm, _houd_stand(arm, lijst))
        # Daan #921 kan: de rok van AvatarSample_D viel zonder melding weg (717 snippers, naden.zonder_snippers). De
        # kopie komt uit Make watertight of uit de samenvoeging hierboven; beide houden het aantal bij.
        from . import dun  # R9 (12 dec): wat er met dunne kleding (rok, cape) gebeurde; mesh is na de sneden weg
        kleding_bron = {k: mesh.get(k, 0) for k in ("cj_vellen_dik", "cj_vellen_weg", "cj_vel_dikte_mm")}
        # R10 (1.2.26): de dubbele meshes; staan ze al in samen (samengevoegd in deze run), dan niet nog eens
        kleding_bron["cj_dubbel"] = [] if "duplicate mesh" in samen else list(mesh.get("cj_dubbel", None) or [])
        snippers = snipper_tekst(int(mesh.get("cj_snippers_weg", 0)), kleding_dik=bool(kleding_bron["cj_vellen_dik"]))
        # Scharnieren eerst (ellebogen, knieën, enkels), dan de kogels: het bereik uit de rig zit in de scharnieren.
        # Liggen een schouder en een elleboog te dicht bij elkaar, dan valt zo de kogel af en niet het bereik
        # (proef met armen 16 nov: andersom vielen beide ellebogen af). Binnen elke groep de volgorde van de rig.
        # 1.2.39: is het hoofdbot de nek (KayKit, kern._hoofd_als_nek), dan de nek als allereerste: met het grote hoofd er
        # nog aan zat het de schouder ("keep 181 mm apart") en de ellebogen in de weg (Rogue van KayKit, GEZIEN).
        from . import afstand
        from ..kern.botten import kant_en_kern
        hoofd_nek = {x[0] for x in lijst if x[1] == "NECK" and kant_en_kern(x[0])[1] == "head"}
        afstand.kraag_weg[0] = bool(hoofd_nek)
        lijst = sorted(lijst, key=lambda x: (x[0] not in hoofd_nek, figuur.PER_SLEUTEL[x[1]][2] != "HINGE"))
        fig = figuur.figuur_naam(mesh)
        mesh["cj_figuur"] = fig
        cursor = context.scene.cursor
        oud_cursor = cursor.matrix.copy()
        gelukt, overgeslagen, vaste_benen = [], [], None
        # Opruimen na afloop: alleen meshes die tijdens deze knop zijn ontstaan en door niets meer gebruikt
        # worden (17 nov run 25: 172 lege tussenmeshes bleven in het bestand). Oude data van de koper blijft.
        al_er = set(bpy.data.meshes[:])
        # Spiegelen: eerst alle grenzen lezen, dan krijgt een kant zonder grens die van de andere kant.
        stops = {naam: (eindstop(grens_x(arm.pose.bones.get(b))) if figuur.PER_SLEUTEL[k][2] == "HINGE" else None)
                 for b, k, naam in lijst}
        per_naam = spiegel_stops(stops)
        voorkant = figuur_voor(arm, lijst)
        uit_voeten = heeft_voeten(arm, lijst)
        voetbot = None if uit_voeten else voor_uit_voetbot(arm, lijst)  # alleen voor de buigkant, niet voor de heup
        # 28 dec (VRoid met wijde mouwen, Sketchfab): een elleboog tot 135 graden snijdt zo ver door dat er op een korte
        # bovenarm geen schouder meer naast past; tot 90 graden wel (HairSample_Male 300 mm: 4 naar 6, GEZIEN). Alleen
        # als een schouder daarop strandt begint de ronde opnieuw, nu arm voor arm met ellebogen tot 90. Past de schouder
        # dan nog niet, dan krijgt die arm zijn gewone elleboog terug. Een grens uit de rig blijft altijd staan.
        # Alleen met Manifold (4.5 en nieuwer): met Exact liep die extra ronde in CI 4.2.23 twee keer vol op een
        # MPFB-mens van 1700 mm (14,9 GB). In 4.2 blijft de uitslag dus die van 1.2.33.
        from ..gewricht import solver_naam
        mag_krap = solver_naam() == "MANIFOLD"
        krap, gewoon, arm_begin = False, set(), None
        korte_arm_gehad = set()
        korte_armen = []  # 1.2.40: armen waar schouder en elleboog alleen samen pasten (korte_arm.py)
        # 0 nog niet nodig; 1 proefronde met knieën tot KNIE_KRAP; 2 hielp de heup die erom vroeg niet, dus weer gewone
        # knieën; 3 die andere heup lukt alleen met krappe knieën (krap_goed), dus die ronde blijft.
        knie_krap, krap_om, krap_goed = 0, None, set()
        schuine = set()  # heupen met een schuine snede (1.2.41)
        heup_sch, kogel_blijft = False, set()  # een heup werd een scharnier (dan de andere ook); heup waar dat niet lukte
        voor_lus = {o.name for o in bpy.data.objects}
        context.scene.pop("cj_benen_los", None)  # benen_los: één spleet per ronde, niet per bestand

        def gewone_elleboog(elleboog):
            """In de krappe ronde past ook naast 90 graden geen schouder: die elleboog straks opnieuw, zonder grens."""
            draai_terug(context, arm_begin[0], arm_begin[1])
            gelukt.remove(elleboog)
            gewoon.add(elleboog)
            rij.insert(i_stap, arm_begin[3])

        from . import afstand, benen_vast

        def nek_eerst():
            """Alles terug en de nek als eerste."""
            nonlocal hoofd_nek, lijst, gelukt, overgeslagen, vaste_benen, arm_begin, heup_sch, rij, i_stap
            print("[cj-rig] no room for the neck next to the elbows: again with the neck first", flush=True)
            draai_terug(context, mesh, voor_lus)
            hoofd_nek = {_b for _b, k, _n in lijst if k == "NECK"}
            afstand.kraag_weg[0] = True
            lijst = sorted(lijst, key=lambda x: x[0] not in hoofd_nek)
            gelukt, overgeslagen, vaste_benen, arm_begin, heup_sch = [], [], None, None, False
            context.scene.pop("cj_benen_los", None)
            context.scene.pop("cj_kruis_z", None)
            gewoon.clear()
            kogel_blijft.clear(), schuine.clear()
            rij, i_stap = arm_voor_arm(lijst, hoofd_nek) if krap else list(lijst), 0

        def geplaatst(doel, nieuw, m, pb, sleutel, naam):
            gelukt.append(naam)
            noem_lid(context, doel, nieuw, m.to_translation(), arm.matrix_world @ pb.head,
                     bot_staart(arm, pb), sleutel, naam, bot_punten(arm, pb, m.to_translation()))
            weer = [x for x in lijst if sleutel == "NECK" and x[1] == "ELBOW"
                    and any(o.startswith(x[2] + " (") for o in overgeslagen)]
            if weer:
                # 1.2.41 (Kringle van 100Avatars, GEZIEN): vlechten van het hoofd liggen op de mouwen, dus voor de nek zaten
                # de ellebogen "aan beide kanten vast". Nu het hoofd eraf is, kunnen ze alsnog.
                print(f"[cj-rig] the head is off: again {' and '.join(x[2] for x in weer)}", flush=True)
                overgeslagen[:] = [o for o in overgeslagen if not any(o.startswith(x[2] + " (") for x in weer)]
                rij[i_stap:i_stap] = weer
                afstand.kraag_weg[0] = True

        rij, i_stap = list(lijst), 0
        while i_stap < len(rij):
            if i_stap == 0:  # ook na "again with ...": dan zijn alle armen weer heel
                korte_arm_gehad.clear()
                korte_armen.clear()
            botnaam, sleutel, naam = rij[i_stap]
            self._stap(1 + int(98 * i_stap / len(rij)))  # Mixamo-proef 10 dec (punt 5): 745 s zonder voortgang
            i_stap += 1
            pb = arm.pose.bones.get(botnaam)
            soort = figuur.PER_SLEUTEL[sleutel][2]
            stop, herkomst = per_naam[naam]
            graden = stop[0] if stop else 0
            if krap and sleutel == "ELBOW" and stop is None and naam not in gewoon:
                graden = ELLEBOOG_KRAP
            if knie_krap in (1, 3) and sleutel == "KNEE" and stop is None:
                graden = KNIE_KRAP
            m = cursor_matrix(arm, pb, stop[1] if stop else 1, omgekeerd=soort != "HINGE")
            naar_voren = sleutel == "ELBOW" and stop is None and is_scheef(arm, pb)
            op_voeten = False  # elleboog al naar voren gezet met de voorkant uit de voeten
            if naar_voren:
                m = buig_naar(m, voorkant)
            elif stop is None and uit_voeten and sleutel in ("KNEE", "ELBOW"):
                # 1.2.14 (#870/#872): op een VRoid-avatar boog de knie naar voren, ook met Bone Dir "Temperance" en
                # ook met de avatar naar -Y gedraaid (GEZIEN, AvatarSample_D 300 mm): de rol van het scheenbot
                # wijst daar naar de voorkant. Met "Temperance" (bot niet scheef) boog de elleboog naar de rug.
                # Zonder grens uit de rig buigt een knie nu naar de achterkant van de figuur en een elleboog naar
                # de voorkant (voorkant uit de voeten). Bij een rig die al goed stond verandert er niets.
                m = buig_naar(m, -voorkant if sleutel == "KNEE" else voorkant)
                op_voeten = sleutel == "ELBOW"
            op_voetbot = False
            if stop is None and voetbot is not None and sleutel in ("KNEE", "ELBOW") and not naar_voren:
                # Alleen als de rol van het bot echt de verkeerde kant op wijst (meer dan 60 graden ernaast); anders
                # blijft alles zoals het was (de yeti verloor anders zijn nek en bereik in de elleboog, GEZIEN).
                front = voor_uit_paar(arm, lijst, "HIP" if sleutel == "KNEE" else "SHOULDER") or voetbot
                kant_op = -front if sleutel == "KNEE" else front
                if m.col[1].to_3d().normalized().dot(kant_op) < 0.5:
                    m, op_voetbot = buig_naar(m, kant_op), True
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
            if doel is None and soort != "HINGE":
                # 28 dec (AvatarSample_A 300 mm): na de nek lag de kop van de bovenarm 0,3 mm naast het lijf, in de holte
                # onder de capuchon. De kogel schuift toch het lid in, dus kijk een stukje verder langs het bot.
                kop, eind = m.to_translation(), bot_staart(arm, pb)
                doel = next((d for d in (deel_met(context, delen, kop.lerp(eind, f)) for f in (0.1, 0.2, 0.3)) if d), None)
            if doel is None:
                overgeslagen.append(f"{naam} (joint outside the mesh)")
                if krap and sleutel == "SHOULDER" and arm_begin is not None and arm_begin[2] == naam.replace(
                        "shoulder", "elbow") and arm_begin[2] in gelukt:
                    gewone_elleboog(arm_begin[2])
                continue
            if sleutel == "NECK" and mag_krap:
                from . import nek_taille
                t_ok, t_m, t_nieuw = nek_taille.probeer(context, arm, doel, m, naam, herkomst)
                if t_ok:
                    geplaatst(doel, t_nieuw, t_m, pb, sleutel, naam)
                    continue
                if t_m == nek_taille.TE_DICHT and gelukt and not hoofd_nek:
                    # Zoekt hij nu gewoon verder, dan komt de snede alsnog in het gezicht (Kringle, GEZIEN).
                    nek_eerst()
                    continue
            if sleutel == "HIP" and soort != "HINGE" and schuine:
                # De andere heup kreeg een schuine snede: dan deze eerst ook zo, anders staat het figuur scheef (GEZIEN).
                from . import heup_schuin
                h_ok, h_m, h_nieuw = heup_schuin.probeer(context, arm, pb, mesh, fig, naam, herkomst)
                if h_ok:
                    schuine.add(naam)
                    geplaatst(doel, h_nieuw, h_m, pb, sleutel, naam)
                    continue
            if graden == ELLEBOOG_KRAP and krap and sleutel == "ELBOW":
                arm_begin = doel, {o.name for o in bpy.data.objects}, naam, rij[i_stap - 1]
            kandidaten, schuin, precies_vanaf, extra_vanaf, kruis_vanaf = [(m, 0.0)], None, None, None, None
            zoom_vanaf = math.inf  # 1.2.40: vanaf hier knieplekken net onder een rokzoom
            lengte = bot_lengte(arm, pb)
            vang_lengte = bot_lengte(arm, vang_bot)
            if soort != "HINGE":
                # Kogel: uit de romp schuiven (de botkop van dij en bovenarm ligt meestal in bekken of borst).
                # Eerst met de hele bolnaad buiten de romp (vol bereik); is het daar te dicht bij de knie, dan de
                # oude plek (bereik kleiner, eerlijk in de lijst door de beweegproef).
                kandidaten = kogel_schuif(context, doel, m, lengte)
                # 8 dec (VRChat-FBX, elk bot omhoog): wijkt de lidas een beetje af van de lijn naar het kind, dan
                # daarna dezelfde plekken met de lidas precies naar het kind. Komt alleen aan de beurt na een
                # weigering, dus een rig waar het al lukte merkt niets.
                mp = cursor_matrix(arm, pb, stop[1] if stop else 1, omgekeerd=True, precies=True)
                if mp.col[2].to_3d().angle(m.col[2].to_3d()) > math.radians(0.5):
                    precies_vanaf = len(kandidaten)
                    kandidaten = kandidaten + kogel_schuif(context, doel, mp, lengte)
                ruw = (arm.matrix_world @ pb.tail - arm.matrix_world @ pb.head).length
                if sleutel == "NECK" and ruw > LANG_BOT * lengte:
                    # 31 dec (HVGirl): met de goede botlengte schoof de kogel omhoog, een dunne nek in, en viel hij af. Bij de
                    # botkop zelf (waar hij met de veel te lange botten altijd bleef) paste hij wel.
                    kandidaten = kandidaten + kogel_schuif(context, doel, m, ruw)[:1]
                if sleutel == "NECK":
                    # 1.2.30: na alle gewone plekken het ruimste punt van het snijvlak (nek_ruim.py), eerst met de
                    # lidas precies naar het kind. Komt alleen aan de beurt na een weigering.
                    eerst = [kandidaten[precies_vanaf]] if precies_vanaf is not None else []
                    from .nek_ruim import nek_ruim_plekken
                    kandidaten = kandidaten + nek_ruim_plekken(context, doel, eerst + [kandidaten[0]])
                if sleutel == "HIP":
                    kruis_vanaf = len(kandidaten)
                    kandidaten = kandidaten + onder_kruis(context, doel, arm, pb, m, kandidaten)
                if sleutel == "SHOULDER":
                    # 28 dec (VRoid via de VRM Add-on, 300 mm): daar loopt het bot tot aan de elleboog. De zoektocht
                    # mat dan een langer stuk van de arm en schoof de kogel 7,5 tot 12,8 mm het lid in, te dicht bij de
                    # elleboog. Met de korte botten van de glTF-import was het 4 mm en paste hij. Daarom als laatste
                    # ook de plekken van een half zo lang bot. Plekken bij de botkop zelf niet: dan vond de zoektocht
                    # niets en ligt de kogel in de romp. Lukken deze ook niet, dan telt de uitslag van daarvoor.
                    al = [mm for _k, mm in kandidaten]
                    extra_vanaf = len(kandidaten)
                    kandidaten = kandidaten + [(k, mm) for k, mm in kogel_schuif(context, doel, m, lengte / 2)
                                               if mm > 0.5 and all(abs(mm - x) > 0.2 for x in al)]
            else:
                kandidaten = scharnier_plekken(context, doel, m, lengte) or [(m, 0.0)]
                if sleutel == "KNEE":
                    # #1073: digitigrade knie, pas na de gewone plekken (een rig waar het al lukte merkt er niets van)
                    schuin = knie_schuin(arm, pb, m)
                    if schuin is not None:
                        schuin_vanaf = len(kandidaten)
                        kandidaten = kandidaten + (scharnier_plekken(context, doel, schuin, lengte) or [(schuin, 0.0)])
                if sleutel == "KNEE" and pb.parent is not None:
                    # 1.2.40 (Skeleton Rogue van KayKit: een scheenplaat staat om de knie heen, vlak erboven is het been vrij,
                    # GEZIEN): als laatste ook iets boven de knie, hooguit 30% van de dij en 3,5% van de lengte van het figuur.
                    dij = (arm.matrix_world @ pb.head - arm.matrix_world @ pb.parent.head).length
                    hoog = min(0.3 * dij, 0.035 * doel.dimensions.z)
                    kandidaten = kandidaten + [(k, mm) for k, mm in scharnier_plekken(
                        context, doel, m, lengte, tuple(-f for f in (0.1, 0.2, 0.3, 0.45) if f * lengte <= hoog))
                        if mm < 0]
                    # En net onder een rokzoom (Rocketbox met kokerrok: knie 10 mm boven de zoom): hooguit een derde de scheen in.
                    # Daar tot 60 graden: met 135 nam de zwaairuimte twee happen uit de achterkant van de rok (GEZIEN).
                    zoom_vanaf = len(kandidaten)
                    if stop is None:
                        kandidaten = kandidaten + scharnier_plekken(context, doel, m, lengte, (0.27, 0.34))[1:]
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
                    if op_voetbot:  # buigt al naar voren: dezelfde plekken, nu met H
                        kandidaten = kandidaten + kandidaten
                    elif op_voeten:
                        # 25 dec (koperscontrole, readyplayer.me met de armen omlaag): m wijst hier al naar voren. Een
                        # kwartslag verder boog de elleboog opzij, de buik in: 0 tot 135 beloofd, geraakt voor 67 graden
                        # (GEZIEN). Zelfde reden als #859. Dus eerst dezelfde plekken met H, dan een achtste slag.
                        kandidaten = (kandidaten + kandidaten
                                      + [(q, mm) for k, mm in kandidaten for q in schuin_voor(k, voorkant)])
                    elif not naar_voren:
                        kandidaten = kandidaten + [(gedraaid(k)[0], mm) for k, mm in kandidaten]
            geblokkeerd, vangnet = False, None
            if schuin is None:
                schuin_vanaf = len(kandidaten)
            if soort != "HINGE" or sleutel != "ELBOW":
                eigen_n = len(kandidaten)
            from . import afstand, benen_vast, een_lid_diep, geheugen, scharnier_heel, verlies
            from .. import gesloten
            eerste_kand = None  # 1.2.4: kernmelding van de eerste plek (op het bot), zie reden_eerste
            # #953 (VRoid AvatarSample_F, 300 mm): de schouderkogel strandde op "keep 34 mm apart" met 30,7 mm tot
            # de elleboog (reik elleboog 26,9 + bolnaad 6,4, GEZIEN). Een kleinere kogel heeft een kleinere bolnaad.
            # Daarom bij een schouder die alleen op "too close" strandt: dezelfde plekken nog eens met een kogel 0,5
            # tot 3 mm kleiner. De gewone wachters blijven (passing niet rood, kogel_te_klein, beweegproef, verlies).
            maten, kleiner, d_gewoon, te_dicht = [None], 0, None, False
            klein_gezien, ruim_voor = False, None
            over_beide = False  # plekken overgeslagen omdat de dijen daar aan elkaar zitten
            beide, beide_vast = 0, False  # hoe vaak achter elkaar een snede beide benen meenam; dan helpt kleiner niet
            inst = context.scene.click_joints
            oud_auto, oud_mm = inst.kogel_auto, inst.kogel_mm
            while True:
              if maten[kleiner] is not None:
                  inst.kogel_mm = maten[kleiner]  # zet Auto uit (eigenschappen.py)
              try:
                    andere, eerste, dicht_gezien = [], None, False
                    for poging_kk in ((0, 1, 2) if soort != "HINGE" else (0,)):
                        if poging_kk:
                            # Run 21: tweede poging zonder de kernregel kogel naast kogel. Die regel rekent met bollen en ziet
                            # niet dat twee heupen op twee benen zitten (MakeHuman-mens: heupen 33 mm uit elkaar, regel 34 mm).
                            # Alleen als de eerste poging op "too close" strandde, en daarna bewijzen: elke andere kogel van
                            # de figuur beweegt nog even ver (beweegproef opnieuw), anders terugdraaien.
                            # Poging 2 (1 jan, korte armen en benen): ook dichter bij knie of elleboog (afstand.dicht_op), met
                            # hetzelfde soort bewijs voor die scharnieren (scharnier_heel). Ook de nek: naast ellebogen tot
                            # 135 graden viel die anders af (Knight van three.js, GEZIEN).
                            # dicht_gezien: ook als maar een deel van de plekken zo strandde en de laatste reden iets anders zegt
                            # (linkerheup van Michelle: "too thin", GEZIEN).
                            if ok:
                                break
                            strandde = "too close" in ((eerste[0] if eerste else melding) or "").lower()
                            andere = kogels_van_figuur(context.scene, fig)
                            if poging_kk == 1 and not (strandde and andere):
                                continue
                            if poging_kk == 2 and not ((strandde or dicht_gezien) and afstand.scharnieren(doel)):
                                break
                            if eerste is None:
                                eerste = (melding, vangnet, geblokkeerd)
                            afstand.kk_uit[0], afstand.dicht_op[0] = True, poging_kk == 2
                        sla_tot, voor_sprong, voor_extra = 0, None, None
                        plekken_klein, plekken_n, plekken_dicht = 0, 0, 0
                        d_gewoon = None  # per ronde: alleen de maat van deze ronde telt voor de kleinere kogels
                        for i, (m, _mm) in enumerate(kandidaten):
                            if i < sla_tot:
                                continue
                            if beide >= BEIDE_GENOEG:
                                # 1.2.41 (Rocketbox-kind met korte broek, GEZIEN): de dijen zitten hier aan elkaar vast. De plekken
                                # liggen een halve mm uit elkaar en kosten elk een halve minuut: 45 keer hetzelfde antwoord.
                                # Wel altijd nog de eerste plek onder het kruis en de laagste plek: bij de Ready Player Me-avatar
                                # past daar wel een heup, die 20 graden draait in plaats van 7 (GEZIEN).
                                ver = kruis_vanaf if kruis_vanaf is not None and i < kruis_vanaf else len(kandidaten) - 1
                                if i < ver:
                                    sla_tot, beide, over_beide = ver, BEIDE_GENOEG - 1, True
                                    continue
                            plekken_n += 1
                            if kruis_vanaf is not None and kleiner > 0 and i < kruis_vanaf:
                                continue  # heup met een kleinere kogel: alleen onder het kruis
                            if i == extra_vanaf:
                                if kleiner > 0:
                                    break  # de extra plekken alleen met de gewone maat
                                voor_extra, d_gewoon = (melding, vangnet, geblokkeerd), inst.kogel_mm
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
                            verlies.STRENG[0] = max(0.6 * vang_lengte, 15 * eenheid_per_mm(context.scene))
                            try:
                                if i >= min(schuin_vanaf, zoom_vanaf):  # #1073: schuine knie, scharnier 0 tot 60 zoals de VRoid-heup
                                    ok, melding, nieuw = figuur.plaats_gewricht(
                                        context, sleutel, naam, KNIE_SCHUIN_GRADEN, herkomst,
                                        soort_over=("HINGE", KNIE_SCHUIN_STAND))
                                else:
                                    afstand.klein_deel[0] = (None if soort == "HINGE" else KOGEL_MIN_DEEL_NEK if sleutel == "NECK"
                                                             else KOGEL_MIN_DEEL)
                                    ok, melding, nieuw = figuur.plaats_gewricht(context, sleutel, naam, graden, herkomst)
                            finally:
                                afstand.klein_deel[0] = None
                                een_lid_diep.ALTIJD_H[0] = False
                            if not ok and sleutel in ("HIP", "SHOULDER", "NECK"):  # e2e-log: waarom een plek afviel, met de maten
                                print(f"[cj-rig] {naam}, spot {i + 1} of {len(kandidaten)} ({_mm:.1f} mm): {melding}", flush=True)
                            if not ok and geheugen.NA[0] is not None:  # 1.2.41: deze snede viel eerder al af, en waarom
                                soort_na, fout = geheugen.NA[0]
                                if soort_na == "vast":
                                    melding, geblokkeerd = None, True
                                elif soort_na == "dicht":
                                    dicht_gezien = True
                                else:
                                    beide = beide + 1 if "both legs" in fout else 0
                                    melding = vangnet = fout
                                    klein_gezien = klein_gezien or fout == afstand.KLEIN_TEKST
                                    plekken_klein += fout == afstand.KLEIN_TEKST
                                continue
                            if not ok and melding == afstand.KLEIN_TEKST:  # 1.2.39: zelfde vervolg als na de snede
                                vangnet, klein_gezien = melding, True
                                plekken_klein += 1
                                continue
                            dicht_gezien = dicht_gezien or (not ok and "too close" in (melding or "").lower())
                            plekken_dicht += not ok and "too close to another joint" in (melding or "").lower()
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
                                geheugen.afgekeurd("vast", None)
                                ok, melding, geblokkeerd = False, None, True
                                continue
                            if ok and not all(gesloten.is_gesloten(d.data)[0] for d in nieuw or []
                                              if d.type == "MESH" and d.get("cj_deel") in ("A", "B")):
                                # 1.2.39 (CI 53176193267, 4.2.23, knight_yellow): een knie gaf een deel met 4 open randen, en beide
                                # heupen vielen daarna af. De snede zelf was dicht; het kleuren of opruimen erna opende hem.
                                fout = "the cut left open edges here, place it by hand"
                            elif ok and soort == "HINGE" and los_door_snede(nieuw, doel):
                                # Run 17 (CI 4.2.23, knight_yellow): ook een scharnier kan losse stukken achterlaten; dan
                                # terugdraaien met eerlijke reden in plaats van een deel uit vier stukken.
                                fout = "the cut left a loose piece here, place it by hand"
                            elif ok and verloren_stuk(context, doel, nieuw, m.to_translation(),
                                                      max(0.6 * vang_lengte, 15 * eenheid_per_mm(context.scene))) > VERLOREN_MAX:
                                # 1.2.3 (keuring Betrouwbaarheid A, M1): ook bij een kogel, want die krijgt nu soms het voxel-
                                # omhulsel (omhulsel.py); verliest de snede meer dan 6% van het model, dan de volgende plek.
                                fout = "the cut lost part of the model here, place it by hand"
                            elif ok and soort == "HINGE" and ver_weg(doel, nieuw, eenheid_per_mm(context.scene), m.to_translation(),
                                                                      max(verlies.STRENG[0], verlies.BEREIK[0])):
                                fout = "the cut lost part of the model here, place it by hand"
                            elif ok and soort != "HINGE" and wig_weg(context, doel, nieuw):
                                fout = "the cut lost part of the model here, place it by hand"
                            elif ok and sleutel == "HIP" and _beide_dijen(context, arm, nieuw):
                                fout = "the cut would take both legs (they touch here), place it by hand"
                            elif ok and soort != "HINGE" and kogel_te_klein(
                                    nieuw, eenheid_per_mm(context.scene), KOGEL_MIN_DEEL_NEK if sleutel == "NECK" else None):
                                fout = afstand.KLEIN_TEKST
                            elif ok and soort != "HINGE" and steel_te_dun(nieuw, eenheid_per_mm(context.scene)):
                                fout = (f"the neck of the ball would be thinner than {NEK_ONDER_MM:.1f} mm and could break "
                                        "when printed, place it by hand")
                            else:
                                if ok and poging_kk == 2 and not scharnier_heel.heel(context, fig, doel, nieuw, eenheid_per_mm(context.scene)):
                                    draai_terug(context, doel, voor)
                                    geheugen.afgekeurd("dicht", "too close to another joint")
                                    ok, melding = False, "too close to another joint"
                                    continue
                                # 23 dec (goblin): ook een scharnier; de knie nam beide benen en de handen mee ("left shin").
                                fout = kogel_fout(context, arm, naam, nieuw, doel) if ok else None
                            if soort != "HINGE":
                                _log_maat(naam, nieuw, eenheid_per_mm(context.scene), fout)
                            if fout:
                                draai_terug(context, doel, voor)
                                geheugen.afgekeurd("fout", fout)
                                beide = beide + 1 if "both legs" in fout else 0
                                ok, melding, vangnet = False, fout, fout
                                klein_gezien = klein_gezien or fout == afstand.KLEIN_TEKST
                                plekken_klein += fout == afstand.KLEIN_TEKST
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
                                      or "loose piece" in laag or "lost part of the model" in laag
                                      # 25 dec: gewricht.py weigert nu zelf een snede met een los stuk, een vaste kogel
                                      # of een verdwenen stuk ("..., so nothing was cut"). Vroeger zag kogel_vast of
                                      # verloren_stuk dat achteraf en ging de lus door; dat blijft zo.
                                      or "so nothing was cut" in laag
                                      # 1.2.39: de kogel zegt zijn reden soms alleen op de statusbalk ("Another part of the mesh is
                                      # too close to this limb"). Dat geldt voor deze ene plek, dus ook dan de volgende.
                                      or (melding is None and soort != "HINGE")
                                      or melding == benen_vast.MELD
                                      # 1.2.40 (Rocketbox Male_Adult_01, GEZIEN): op de knie zelf loopt de zoom van de broek door het
                                      # snijvlak ("joined to another part ... on both sides"); 6,5 mm lager gaat het goed.
                                      or (soort == "HINGE" and "on both sides of the cut" in laag)
                                      or (soort == "HINGE" and ("too thin" in laag or "tight" in laag)))
                            if not ok and not verder and precies_vanaf is not None and i < precies_vanaf:
                                # #1153 (VRChat-FBX, elk bot omhoog): de nek strandde op de eerste plek op "too thin
                                # here for a ball joint", en dat stopte de lus voor de terugval met de lidas precies naar
                                # het kind aan de beurt kwam (GEZIEN, 8 van 9). Dan de overige gewone plekken overslaan
                                # (die waren toch niet geprobeerd) en de terugval proberen. Lukt die ook niet, dan telt
                                # de reden van de gewone plek, zoals voorheen.
                                sla_tot, voor_sprong = precies_vanaf, (melding, vangnet, geblokkeerd)
                                continue
                            if kruis_vanaf is not None and i < len(kandidaten) - 1:
                                verder = True  # een heup probeert altijd ook de plekken onder het kruis
                            if ok or i == len(kandidaten) - 1 or not verder:
                                break
                        if not ok and voor_extra is not None:
                            melding, vangnet, geblokkeerd = voor_extra
                        if not ok and voor_sprong is not None:
                            melding, vangnet, geblokkeerd = voor_sprong
                    afstand.kk_uit[0], afstand.dicht_op[0] = False, False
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
              # Eerst te_dicht: ook al zitten de dijen hogerop vast, naast een krappere knie past het lager soms wel (Rocketbox, GEZIEN).
              te_dicht = te_dicht or (dicht and kruis_vanaf is not None and len(kandidaten) > kruis_vanaf)
              beide_vast = beide_vast or not ok and beide >= BEIDE_GENOEG
              dicht = dicht and not beide_vast
              # 1.2.40: paste er in de ruimste poging op elke plek alleen een te kleine kogel, dan helpt een nog kleinere niet. Op
              # poppetjes met dikke, korte armen kostte dat zes ronden per schouder.
              # In de laatste ronde (midden in het lid) is één te kleine kogel genoeg, als geen plek meer op de afstand strandt:
              # de heupen van Noel Garland kostten zo twintig minuten zonder kans (GEZIEN).
              dicht = dicht and not (not ok and plekken_n and (
                  plekken_klein == plekken_n or ruim_voor is not None and plekken_klein and not plekken_dicht))
              klaar = ok or sleutel not in ("SHOULDER", "HIP") or soort == "HINGE" or (kleiner == 0 and not dicht)
              if not klaar and kleiner > 0 and not dicht:  # kleiner liep op iets anders stuk (te kleine kogel): verder heeft geen zin
                  melding, vangnet, geblokkeerd = eerste_ronde
                  klaar = True
              elif not klaar:
                  if kleiner == 0:
                      eerste_ronde = (melding, vangnet, geblokkeerd)
                      d0 = inst.kogel_mm if d_gewoon is None else d_gewoon  # de maat die Auto bij de laatste gewone plek koos
                      # Midden in het lid (1.2.39) alleen elke derde maat: op KayKit kost elke maat daar minuten.
                      maten += kleinere_maten(d0)[:: 3 if ruim_voor is not None else 1]
                  kleiner += 1
                  if kleiner >= len(maten):
                      melding, vangnet, geblokkeerd = eerste_ronde  # niets kleiners paste: de eerlijke eerste reden
                      klaar = True
              if klaar:
                  # 1.2.39 (poppetjes met dikke, korte leden): het bot ligt daar vaak vlak onder de huid, dus alleen een te kleine
                  # kogel, terwijl er midden in het lid ruimte is. Dan dezelfde hoogtes met de kogel op het ruimste punt
                  # (nek_ruim.py). Pas na alles, dus een figuur waar het al lukte merkt niets. Lukt dit niet: de oude reden.
                  # Overgeslagen plekken kunnen ook een te kleine kogel hebben gehad, dat weten we dan niet.
                  ruim_zin = klein_gezien or over_beide and not beide_vast
                  if ok or ruim_voor is not None or not ruim_zin or sleutel not in ("SHOULDER", "HIP") or soort == "HINGE":
                      if not ok and ruim_voor is not None:
                          melding, vangnet, geblokkeerd = ruim_voor
                      break
                  from .nek_ruim import nek_ruim_plekken
                  ruimer = []
                  for k, mm in nek_ruim_plekken(context, doel, kandidaten):
                      if all((k.to_translation() - a.to_translation()).length > 0.5 * eenheid_per_mm(context.scene) for a, _ in ruimer):
                          ruimer.append((k, mm))
                  if not ruimer:
                      break
                  ruim_voor = (melding, vangnet, geblokkeerd)
                  kandidaten, eigen_n, precies_vanaf, extra_vanaf, kruis_vanaf = ruimer, len(ruimer), None, None, None
                  maten, kleiner, d_gewoon, melding, vangnet, geblokkeerd = [None], 0, None, None, None, False
                  print(f"[cj-rig] {naam}: again in the middle of the limb ({len(ruimer)} spots)", flush=True)
                  continue
              log_kleiner = f"{naam}: smaller ball {maten[kleiner]:.1f} mm"
              print(f"[cj-rig] {log_kleiner}", flush=True)
            if not ok:
                melding = reden_eerste(eerste_kand, melding)  # 1.2.4: de plek op het bot, niet de noodplek
            # 1.2.41: het vangnet hieronder verving "te dicht op de elleboog" door "te kleine kogel" van een latere plek. Dan kwam de
            # ronde met krappe ellebogen nooit (Bitmoji: twee schouders kwijt, GEZIEN).
            naast = "" if ok else geen_ruimte(melding, naam, lengte / eenheid_per_mm(context.scene)) or ""
            if not ok and vangnet:
                melding = vangnet  # de echte reden; latere plekken zeggen vaak alleen "nothing was cut"
            if not ok and soort != "HINGE":
                melding = geen_ruimte(melding, naam, lengte / eenheid_per_mm(context.scene)) or melding
            if not ok and not geblokkeerd:
                melding = kogel_reden(sleutel, melding)
            if not ok and geblokkeerd and not melding:
                melding = "no room for a ball joint that can move here (it would be blocked)"
            # 31 dec (Michelle 300 mm: 2 mm tekort, GEZIEN): naast een knie tot 135 graden past onder het kruis soms net
            # geen heupkogel, naast een knie tot 90 wel. Dan opnieuw met krappe knieën. Die blijven alleen als de heup die
            # erom vroeg er echt een kogel door krijgt (1 jan, keuring: AvatarSample_D verloor 45 graden per knie en hield
            # dezelfde heupscharnieren). Een scharnier of lijmnaad komt pas hieronder en telt hier dus niet mee.
            knie = naam.replace("hip", "knee")
            if ok and sleutel == "HIP" and soort != "HINGE" and uit_voeten and knie_krap in (0, 2) and naam not in kogel_blijft and (
                    heup_sch or kogel_graden(nieuw) < HEUP_KOGEL_MIN):
                draai_terug(context, doel, voor)
                voor_h = {o.name for o in bpy.data.objects}
                h_ok, h_m, h_nieuw = heup_scharnier(context, arm, pb, mesh, fig, lengte, voorkant, naam, herkomst)
                if h_ok and (heup_bereik(h_nieuw) or 0.0) >= HEUP_SCHARNIER_MIN:
                    m, nieuw, heup_sch = h_m, h_nieuw, True
                    print(f"[cj-rig] {naam}: hinge instead of a ball that hardly moves", flush=True)
                else:  # geen goed scharnier: dezelfde heup nog eens, en dan blijft het de kogel
                    draai_terug(context, doel, voor_h)
                    kogel_blijft.add(naam)
                    i_stap -= 1
                    continue
            schuin_al = False
            from . import heup_schuin
            if (not ok and sleutel == "HIP" and soort != "HINGE" and mag_krap and te_dicht and knie_krap == 0
                    and heup_schuin.kort_been(context, arm, pb, doel)):
                # 1.2.41: voor het hele figuur opnieuw gaat met krappere knieën (op de Wendigo drie keer, samen een half uur).
                # Op een lang been helpen die knieën vaak wel, en dan draait de heup 20 graden in plaats van 7 (Rocketbox, GEZIEN).
                schuin_al = True
                h_ok, h_m, h_nieuw = heup_schuin.probeer(context, arm, pb, mesh, fig, naam, herkomst)
                if h_ok:
                    ok, m, nieuw = True, h_m, h_nieuw
                    schuine.add(naam)
            if sleutel == "HIP" and ok and knie_krap == 1:
                krap_goed.add(naam)
            if (not ok and sleutel == "HIP" and mag_krap and knie in gelukt and per_naam[knie][0] is None
                    and (knie_krap == 0 and te_dicht and not heup_sch and not schuine or knie_krap == 2 and naam in krap_goed)):
                knie_krap, krap_om = knie_krap + 1, naam
            elif (sleutel == "HIP" and knie_krap == 1 and krap_om not in krap_goed
                    and not any(k == "HIP" for _b, k, _n in rij[i_stap:])):
                knie_krap = 2
            else:
                knie = ""
            if knie:
                print(f"[cj-rig] {naam}: again with knees up to {KNIE_KRAP if knie_krap in (1, 3) else 135}", flush=True)
                draai_terug(context, mesh, voor_lus)
                gelukt, overgeslagen, vaste_benen, arm_begin = [], [], None, None
                context.scene.pop("cj_benen_los", None)
                context.scene.pop("cj_kruis_z", None)
                gewoon.clear()
                heup_sch = False
                kogel_blijft.clear(), schuine.clear()
                rij, i_stap = arm_voor_arm(lijst, hoofd_nek) if krap else list(lijst), 0
                continue
            if (not ok and sleutel == "NECK" and gelukt and not hoofd_nek
                    and ("too close" in (melding or "") or "no room on this" in (melding or ""))):
                # 1.2.39 (Carol North: groot hoofd, korte armen): de neksnede is zo breed als het hoofd en mocht niet meer naast
                # de ellebogen. Eén keer opnieuw met de nek als eerste; de ellebogen passen er daarna wel onder.
                nek_eerst()
                continue
            vast = benen_vast.schenen_vast(context, arm, doel) if not ok and sleutel == "HIP" else ""
            if vast:
                melding = vast  # ook geen scharnier of lijmnaad: het onderbeen zit nog aan het andere vast
            elif not ok and sleutel == "HIP":
                # 1.2.15 (#881, VRoid): op alle drie geteste VRoid-avatars past aan de heup geen kogel die beweegt
                # ("only a tiny ball", "blocked"): de dijen staan dicht tegen elkaar en tegen het bekken. Dan een
                # scharnier dat de dij naar voren laat zwaaien (zitten en lopen), iets het been in waar de dij vrij is.
                # 1.2.40: niet meer alleen bij zulke skeletten. De Mage van KayKit (dij van 25 mm naast de knie) hield anders
                # twee stijve heupen (GEZIEN). De lijmnaad blijft wel alleen daar.
                h_ok, h_m, h_nieuw = heup_scharnier(context, arm, pb, mesh, fig, lengte, voorkant, naam, herkomst)
                if h_ok:
                    ok, m, nieuw, heup_sch = True, h_m, h_nieuw, True
                elif not schuin_al:  # 1.2.41: korte, dikke benen
                    h_ok, h_m, h_nieuw = heup_schuin.probeer(context, arm, pb, mesh, fig, naam, herkomst)
                    if h_ok:
                        ok, m, nieuw = True, h_m, h_nieuw
                        schuine.add(naam)
                if not h_ok and uit_voeten:
                    # #953 (Shino): ook geen scharnier, dan toch een eigen dij met een vlakke naad om te lijmen.
                    from .heup_lijm import heup_lijm, LIJM_TEKST
                    if heup_lijm(context, arm, pb, mesh, fig, naam):
                        overgeslagen.append(f"{naam} ({LIJM_TEKST})")
                        continue
            elleboog = naam.replace("shoulder", "elbow")
            if not ok and sleutel == "SHOULDER" and elleboog in gelukt and per_naam[elleboog][0] is None:
                if mag_krap and not krap and "next to the elbow" in (melding or "") + naast:
                    print("[cj-rig] no room for a shoulder next to the elbow: again with elbows up to 90", flush=True)
                    draai_terug(context, mesh, voor_lus)
                    gelukt, overgeslagen, vaste_benen, krap = [], [], None, True
                    context.scene.pop("cj_benen_los", None)  # keuring 28 dec: anders geen spleet meer tussen de dijen
                    context.scene.pop("cj_kruis_z", None)
                    heup_sch = False
                    kogel_blijft.clear(), schuine.clear()
                    rij, i_stap = arm_voor_arm(lijst, hoofd_nek), 0
                    continue
            if not ok and sleutel == "SHOULDER":
                voor = {o.name for o in bpy.data.objects}
                s_ok, s_m, s_nieuw = heup_scharnier(context, arm, pb, mesh, fig, lengte, voorkant, naam, herkomst, "SHOULDER")
                if s_ok:
                    ok, m, nieuw = True, s_m, s_nieuw
                    print(f"[cj-rig] {naam}: hinge, no ball fits here", flush=True)
            if not ok and sleutel == "SHOULDER" and mag_krap and naam not in korte_arm_gehad:
                # 1.2.40: eerst nog schouder en elleboog samen op een korte arm (korte_arm.py), pas dan alleen de elleboog. Ook
                # als de elleboog zelf niet lukte (Noel Garland: een strik over de elleboog, GEZIEN).
                na_krap = krap and arm_begin is not None and arm_begin[2] == elleboog and elleboog in gelukt
                bot_e = next((b for b, _s, n in lijst if n == elleboog), None)
                zonder = elleboog not in gelukt and any(x.startswith(elleboog + " (") for x in overgeslagen)
                if bot_e and per_naam[elleboog][0] is None and stop is None and (na_krap or zonder):
                    from . import korte_arm
                    korte_arm_gehad.add(naam)
                    if na_krap:
                        draai_terug(context, arm_begin[0], arm_begin[1])
                    arm_paar = korte_arm.probeer(context, arm, mesh, fig, pb, arm.pose.bones.get(bot_e), voorkant, naam,
                                                 elleboog, herkomst, ook_alleen=zonder)
                    for d_, n_, p_, b_, s_, naam_ in arm_paar or []:
                        noem_lid(context, d_, n_, p_, arm.matrix_world @ b_.head, bot_staart(arm, b_), s_, naam_,
                                 bot_punten(arm, b_, p_))
                        if naam_ not in gelukt:
                            gelukt.append(naam_)
                        overgeslagen = [x for x in overgeslagen if not x.startswith(naam_ + " (")]
                    if naam in gelukt:
                        korte_armen.append(naam.split()[0].lower())
                        continue
                    if na_krap:
                        gewone_elleboog(elleboog)
            if ok:
                geplaatst(doel, nieuw, m, pb, sleutel, naam)
            else:
                from .. import een_lid
                if (sleutel == "KNEE" and not geopend and not self._knie_ook and melding is not None
                        and any(melding[:40] == t[:40] for t in (een_lid.MELD_VAST, een_lid.MELD_DICHT))
                        and benen_vast.knie_vast(context, echte_arm, mesh)):
                    print("[cj-rig] legs are joined at the knee: again with the legs open", flush=True)
                    cursor.matrix = oud_cursor
                    context.scene.pop("cj_benen_los", None)
                    context.scene.pop("cj_kruis_z", None)
                    from .rig_dicht import _terug
                    _terug(context, bron, begin)
                    for o in mee:
                        o.hide_set(False)
                    self._knie_ook = True
                    return self._uit_rig(context)
                from .redenen import leesbaar  # 1.2.3: wat de koper kan doen als de snede zelf misging
                if melding in benen_vast.MELDINGEN:
                    al = vaste_benen is not None
                    vaste_benen = vaste_benen or benen_vast.MELDINGEN[melding]
                    melding = benen_vast.KORT if al else melding  # de uitleg staat al bij het eerste gewricht
                overgeslagen.append(f"{naam} ({leesbaar(melding) or 'not placed'})")
        cursor.matrix = oud_cursor
        if geopend and not gelukt:  # niets gelukt: rig en model zoals ze waren, en geen melding dat de benen open staan
            from .benen_open import herstel
            geopend, mesh = 0, herstel(context) or mesh
            mesh["cj_figuur"] = fig
        alle = figuur.figuur_gewrichten(context.scene.objects, fig)
        tekst = figuur.samenvatting(alle) if alle else "No joints placed"
        if vaste_benen:  # vooraan: de statusbalk laat van een lange melding het midden weg
            tekst += " (legs are joined: steps at the top of the panel)"
        noem_delen(list(context.scene.objects), fig)  # #858: "Dog body" in plaats van "Dog_A_A_A_A"
        from . import heel_bereik
        minder = heel_bereik.bijwerken(context, fig) if gelukt else {}  # 28 dec: een jas of rok houdt het lid eerder tegen
        for o in context.scene.objects:  # Mixamo-proef 10 dec (punt 1): een los lid in een deel nooit meer stil
            if o.get("cj_figuur") == fig and o.get("cj_deel") and o.visible_get() and los_stukken(o):
                overgeslagen.append(f"{o.name} ({LOS_TEKST})")
        # Een zichtbaar deel actief maken: de eerste met cj_deel kan een al weer gesneden, verborgen tussendeel zijn
        # (dan staan de knoppen grijs en is de lijst leeg; gezien op plaatje 16).
        mesh_of_deel = next((o for o in context.scene.objects if o.get("cj_figuur") == fig and o.get("cj_deel")
                             and o.visible_get()), None)
        # Ook op het ongesneden model als er niets lukte: anders waren de redenen nergens meer te lezen
        # (CI 4.2.23 run 44045946302, knight_yellow: "No joints placed" en een lege lijst).
        for o in context.scene.objects:
            if o.get("cj_figuur") == fig and (o.get("cj_deel") or o.type == "MESH"):
                o["cj_rig_overgeslagen"] = "; ".join(overgeslagen)
                benen_vast.onthoud(o, vaste_benen)
        if not vaste_benen:
            benen_vast.klaar(context.scene, echte_arm)
        if mesh_of_deel is not None:
            context.view_layer.objects.active = mesh_of_deel
        else:
            # 25 dec (cryptovoxels.vrm): geen enkel gewricht, en na het terugdraaien was er geen actief object meer: alle
            # knoppen grijs. Het hele model weer kiezen, dan kan de koper meteen met de hand verder.
            heel = next((o for o in context.scene.objects if o.type == "MESH" and o.get("cj_figuur") == fig
                         and o.visible_get()), None)
            if heel is not None:
                heel.select_set(True)
                context.view_layer.objects.active = heel
        if gelukt:
            # Daan punt 1: na de knop de hele figuur met zijn bereiken in beeld (scharnierbogen en kogelwaaiers).
            context.scene.click_joints.toon_bereik = True
            if hasattr(context.window_manager, "cj_scharnier_boog"):
                context.window_manager.cj_scharnier_boog = True
        for m in [m for m in bpy.data.meshes if m not in al_er and m.users == 0]:
            bpy.data.meshes.remove(m)
        if open_mesh and kopie is not None:
            tekst += " (on a watertight copy, your model had open edges" + (f"; {samen})" if samen else ")")
        elif samen:
            tekst += f" (one mesh from {samen})"
        if krap and any(n.endswith("elbow") and n not in gewoon and per_naam[n][0] is None for n in gelukt):
            tekst += f". Elbows bend up to {ELLEBOOG_KRAP}\u00b0, so the shoulders fit next to them"
        if korte_armen:
            tekst += (f". Short arm ({' and '.join(korte_armen)}): the shoulder is a hinge and the elbow sits a little closer to "
                      "the hand, so both fit")
        if knie_krap in (1, 3) and any(n.endswith("knee") and per_naam[n][0] is None for n in gelukt):
            tekst += f". Knees bend up to {KNIE_KRAP}\u00b0, so the hips fit next to them"
        if geopend:
            from .benen_open import tekst as open_tekst
            tekst += f". {open_tekst(geopend)}"
        if minder:
            tekst += f". {heel_bereik.tekst(minder)}"
        if snippers:
            tekst += f". {snippers}"
        kleding = dun.tekst(kleding_bron, overgeslagen)
        if kleding:
            tekst += f". {kleding}"
        if not gelukt:
            tekst = met_maat(tekst, mesh, context.scene)
        self._gelukt = len(gelukt)
        self._verloren = sum("lost part of the model" in o for o in overgeslagen)
        self._tekst, self._overgeslagen = tekst, overgeslagen
        if overgeslagen:
            self._uitslag = ({"WARNING"}, f"{tekst}. Skipped: {'; '.join(overgeslagen)}")
        else:
            self._uitslag = ({"INFO"}, f"{tekst}.")
        return {"FINISHED"} if gelukt else {"CANCELLED"}


def met_maat(tekst, mesh, scene):
    """12 dec (Pro-koper, Blender 4.2): een figuur van 17,5 mm gaf bij Figure from rig alleen "Too thin", zonder de maat
    te noemen. Lukt er niets en is het hele figuur kleiner dan 50 mm, dan komt de maat en de uitweg erbij."""
    from .. import schaal
    try:
        noot = schaal.klein_noot(mesh, scene)
    except ReferenceError:  # mesh al weg (kopie opgeruimd): dan geen extra zin
        noot = ""
    return tekst + "." + noot.rstrip(".") if noot else tekst


KLASSEN = (CLICK_JOINTS_OT_figuur_uit_rig,)
