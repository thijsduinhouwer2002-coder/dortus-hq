"""Zitten de benen hier aan elkaar vast (broek, jas, rok), dan geen gewricht dat door allebei gaat.

Gezien in Pro 1.2.30 op VRoid-figuren van 200 mm (25 dec): op AvatarSample_A met een wijde broek gaven Place joint, de
knop Knee, het scharnier van 90 graden en Figure from rig een gewricht dwars door beide broekspijpen, met Good fit. Op
HairSample_Male kreeg de rechterheup een kogel waar beide onderbenen aan hingen. een_lid telt lussen: is de broek op
de snede een lus, dan sneed hij door alles.

De botten zeggen waar de benen zijn. Het stuk onder de snede waar de cursor bij hoort, mag niet beide onderbenen (of beide
voeten) bevatten. Zitten ook beide dijen in dat stuk, dan is het een taille en mag de snede, behalve bij de knop Hip.
Zonder rig met twee herkende benen is er geen oordeel en blijft alles zoals het was."""
import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from .. import een_lid

WAAR = "Steps to open them: top of the Click Joints panel"
MELD = f"The legs are joined here or lower down (trousers, coat or skirt), so this joint would cut both. {WAAR}"
MELD_VOETEN = f"The legs are joined near the feet, so this joint would hold both. {WAAR}"
MELDINGEN = {MELD: "BEEN", MELD_VOETEN: "VOET"}
# De stappen staan in het paneel, op regels die in de zijbalk passen. 25 dec (keuring): als een lange melding liepen ze
# van het scherm, en in de statusbalk stond alleen een stuk uit het midden.
UITLEG = {"BEEN": ("Trousers, coat or skirt join the legs,", "so a joint here would cut both."),
          "VOET": ("Feet, shoes or trouser legs touch.", "Both feet on one base? Split the base", "off the model first. Otherwise:")}
STAPPEN = ("1. Show your original model (eye icon", "    in the Outliner), hide the copies.",
           "2. Select the rig, go to Pose Mode.", "3. Turn each thigh 10-15\u00b0 outward and", "    each foot back.",
           "4. Object Mode, select the model,", "    Make watertight and try again.")
SLOT = ("To cut both on purpose: put the 3D", "cursor midway between the legs and", "click Place joint.")
KORT = "the legs are joined here too"
MELD_HEUP = ("This joint would take both legs. Put the 3D cursor lower on one thigh, where that leg is free, and click "
             "Hip again")
DIJ, SCHEEN = 0.3, 0.75  # deel van heup naar knie, en van knie naar enkel
MIDDEN = 0.35  # cursor dichter bij het midden tussen de benen dan dit deel van de halve afstand: bewust door allebei
LICHAAMSDEEL = [None]  # het preset tijdens plaats_gewricht (figuur.py); None bij Place joint en Place hinge
HIP_KNOP = [False]  # alleen de knop Hip: Figure from rig zoekt zelf lager op de dij verder (rig._beide_dijen)


def _soort(ob, scene):
    """De uitleg die bij het gekozen object hoort. Ook als de rig of het eerste model gekozen is: daar brengen stap 2 en 4
    je, en dan moeten de stappen blijven staan (nakeuring 25 dec)."""
    if ob.get("cj_benen_vast"):
        return ob["cj_benen_vast"]
    if ob.get("cj_deel"):
        return None
    arm = ob if ob.type == "ARMATURE" else arm_van(ob)
    if arm is None:
        return None
    return next((o["cj_benen_vast"] for o in scene.objects if o.get("cj_benen_vast") and arm_van(o) is arm), None)


def klaar(scene, arm):
    """Figure from rig lukte zonder vaste benen: nergens op deze rig nog de uitleg."""
    for o in scene.objects:
        if o.get("cj_benen_vast") and arm_van(o) is arm:
            onthoud(o, None)


def teken(layout, ob, scene):
    """Bovenaan het paneel: hoe je vaste benen losmaakt, zolang het gekozen model daarom een gewricht weigerde."""
    soort = _soort(ob, scene)
    if soort not in UITLEG:
        return
    vak = layout.box()
    vak.label(text="The legs are joined", icon="ERROR")
    kol = vak.column(align=True)
    kol.scale_y = 0.8
    for regel in UITLEG[soort] + STAPPEN + (SLOT if soort == "BEEN" else ()):
        kol.label(text=regel)


def onthoud(ob, soort):
    """Zet of wist de uitleg in het paneel voor dit model."""
    if soort:
        ob["cj_benen_vast"] = soort
    else:
        ob.pop("cj_benen_vast", None)


def arm_van(ob):
    """De rig van het figuur. Een gesneden deel heeft geen modifier meer: dan via cj_bron terug naar het model."""
    from .rig import zoek_armature
    gezien = set()
    while ob is not None and ob.name not in gezien:
        arm = zoek_armature(ob)
        if arm is not None:
            return arm
        gezien.add(ob.name)
        ob = bpy.data.objects.get(ob.get("cj_bron", ""))
    return None


def been_punten(arm):
    """[{dij, knie, scheen, enkel, voet} links, {...} rechts] in de wereld, of None zonder twee herkende benen."""
    from .rig import herken, knie_kanten, ouders_van
    kanten = knie_kanten((pb.name for pb in arm.pose.bones), ouders_van(arm))
    mw, plek = arm.matrix_world, {}
    for pb in arm.pose.bones:
        h = herken(pb.name, kanten)
        if h is not None and h[0] in ("HIP", "KNEE"):
            plek.setdefault((h[1].split()[0], h[0]), pb)
    uit = []
    for kant in ("Left", "Right"):
        dij, scheen = plek.get((kant, "HIP")), plek.get((kant, "KNEE"))
        if dij is None or scheen is None:
            return None
        heup, knie = mw @ dij.head, mw @ scheen.head
        bot = min(scheen.children, key=lambda c: (mw @ c.head).z, default=None)
        enkel = mw @ (bot.head if bot is not None else scheen.tail)
        voet = enkel.lerp(mw @ bot.tail, 0.5) if bot is not None else enkel
        uit.append({"dij": heup.lerp(knie, DIJ), "knie": knie, "scheen": knie.lerp(enkel, SCHEEN), "enkel": enkel, "voet": voet})
    return uit


def _stuk(start, z, grens):
    """Nummers van alle vlakken die aan `start` vastzitten zonder het vlak op hoogte z over te steken. grens(punt): True
    waar het zoeken ook stopt."""
    kant = een_lid._kant(start, z)
    uit, rij = {start.index}, [start]
    while rij:
        for e in rij.pop().edges:
            for f in e.link_faces:
                if f.index not in uit and een_lid._kant(f, z) == kant and not grens(f.calc_center_median()):
                    uit.add(f.index)
                    rij.append(f)
    return uit


def samen(me, frame, vlak_z, benen, bij_cursor=True, taille_mag=True):
    """Zitten beide benen vast in het stuk aan de kant van de voeten? "BEEN": al boven de enkel (broek, jas). "VOET":
    alleen bij de voeten (voetstuk, hakken). "": nee, of ook beide dijen zitten erin en taille_mag. bij_cursor: alleen
    als de lus rond de cursor aan dat stuk vastzit (een elleboog naast een dichte broek mag gewoon)."""
    from .heup_lijm import _binnen
    om = frame.inverted()
    p = [{k: om @ v for k, v in b.items()} for b in benen]

    def onder(k):
        return {b[k].z < vlak_z for b in p}
    dijen, raak = onder("dij"), [_kruising(b, vlak_z) for b in p]
    # Een snede laag in de scheen of bij de enkel: dan zeggen de schenen niets en tellen de voeten.
    soort = next((k for k in ("scheen", "voet") if len(onder(k)) == 1 and (dijen != onder(k) or not taille_mag)), None)
    if soort is None and None in raak:
        return ""
    bm = bmesh.new()
    try:
        bm.from_mesh(me)
        bm.transform(om)
        grootte = max((v.co.length for v in bm.verts), default=1.0)
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-7 * grootte,
                               plane_co=(0, 0, vlak_z), plane_no=(0, 0, 1))
        bm.verts.index_update()
        bm.faces.index_update()
        bm.faces.ensure_lookup_table()
        tol = 1e-6 * grootte
        lussen = een_lid._groepen([e for e in bm.edges if all(abs(v.co.z - vlak_z) <= tol for v in e.verts)])
        rond = [l for l in lussen if een_lid._binnen(l)]
        gekozen = [min(rond, key=een_lid._maat)] if rond else lussen  # zonder lus om de cursor gaat de snede door alles
        if None not in raak and any(all(_om(l, q) for q in raak) for l in gekozen):
            return "BEEN"  # de snede loopt om beide benen heen, ook als ze er net onder los zijn (zoom van een rok)
        if soort is None:
            return ""
        boom = BVHTree.FromBMesh(bm)
        # Alleen een been dat echt in dit deel zit telt. Is het andere onderbeen al los (na de eerste knie), dan ligt het
        # dichtstbijzijnde vlak op het verkeerde been (toetsen_rig: de tweede knie werd zo onterecht geweigerd).
        if not all(_binnen(boom, b[soort]) for b in p):
            return ""
        links, rechts = (boom.find_nearest(b[soort])[2] for b in p)
        stuk = _stuk(bm.faces[links], vlak_z, lambda _c: False)
        if rechts not in stuk or (taille_mag and all(boom.find_nearest(b["dij"])[2] in stuk for b in p)):
            return ""
        if bij_cursor and not any(f.index in stuk for l in gekozen for e in l for f in e.link_faces):
            return ""
        if soort == "voet":
            return "VOET"
        # Zonder alles voorbij de enkel: hangen de schenen dan nog aan elkaar, dan is het de broek en niet een voetstuk.
        knie, enkel = ((p[0][k] + p[1][k]) / 2 for k in ("knie", "enkel"))
        as_ = (enkel - knie).normalized()
        eind = max((b["enkel"] - knie).dot(as_) for b in p) - 0.1 * (enkel - knie).length
        return "BEEN" if rechts in _stuk(bm.faces[links], vlak_z, lambda c: (c - knie).dot(as_) > eind) else "VOET"
    finally:
        bm.free()


def _kruising(been, z):
    """Waar dit been (van dij tot voet) door het vlak op hoogte z gaat, of None."""
    lijn = [been[k] for k in ("dij", "knie", "scheen", "enkel", "voet")]
    for a, b in zip(lijn, lijn[1:]):
        if (a.z < z) != (b.z < z):
            return a.lerp(b, (z - a.z) / (b.z - a.z))
    return None


def _om(lus, q):
    """Ligt punt q binnen de lus? Zoals een_lid._binnen, maar voor een ander punt dan de cursor."""
    tel = 0
    for e in lus:
        (x1, y1), (x2, y2) = e.verts[0].co.xy, e.verts[1].co.xy
        if (y1 > q.y) != (y2 > q.y) and x1 + (q.y - y1) * (x2 - x1) / (y2 - y1) > q.x:
            tel += 1
    return tel % 2 == 1


def schenen_vast(context, arm, ob):
    """De melding als de benen onder de knie nog aan elkaar zitten, anders "". Dan heeft een los dijbeen geen zin: ook met
    alleen de schoenen aan elkaar bleven de onderbenen als los blok over (HairSample_Male, 200 mm)."""
    benen = been_punten(arm)
    if benen is None:
        return ""
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(context.evaluated_depsgraph_get()))
    try:
        me.transform(ob.matrix_world)
        z = min(b["knie"].z - 0.1 * (b["enkel"] - b["knie"]).length for b in benen)
        vast = samen(me, Matrix.Translation(Vector((0, 0, z))), 0.0, benen, bij_cursor=False)
        return {"BEEN": MELD, "VOET": MELD_VOETEN}.get(vast, "")
    finally:
        bpy.data.meshes.remove(me)


def knie_vast(context, arm, ob):
    """1.2.40: True als de benen net boven de knie aan elkaar zitten (wijde broekspijpen die elkaar daar raken), ook als de
    schenen los zijn. schenen_vast kijkt onder de knie en zag dat niet: bij Male_Adult_01 van Rocketbox vielen beide
    knieën en een heup af (GEZIEN)."""
    from .benen_open import rest_vast
    benen = been_punten(arm)
    return benen is not None and rest_vast(context, ob, benen)


def _cursor():
    """De 3D-cursor op de echte plek, ook als het deel in beeld verschoven staat (gewricht.NAAR_ECHT)."""
    from .. import gewricht
    plek = bpy.context.scene.cursor.location
    return plek if gewricht.NAAR_ECHT[0] is None else gewricht.NAAR_ECHT[0] @ plek


def _bewust(cursor, frame, vlak_z, benen):
    """True als de 3D-cursor midden tussen de benen staat: dan wil de gebruiker door allebei (een jurk). Gemeten waar de
    benen door het snijvlak gaan: in looppas ligt een dij anders dicht bij het midden van de onderbenen."""
    om = frame.inverted()
    a, b = (_kruising({k: om @ v for k, v in been.items()}, vlak_z) for been in benen)
    if a is None or b is None:
        return False
    half = (b - a) / 2
    return half.length > 1e-9 and abs((om @ cursor - a - half).dot(half.normalized())) < MIDDEN * half.length


def bewaak(bereid):
    """een_lid.bereid met deze controle erachter. Weigert bereid zelf al om een andere reden dan de benen, dan blijft zijn
    melding staan."""
    def met_controle(werk, frame, vlak_z, diepte, marge, solver, hulp):
        from .scharnier import EIGEN_FRAME  # die redding rekent in een ander assenstelsel, na een plek die hier al mocht
        ok, melding = bereid(werk, frame, vlak_z, diepte, marge, solver, hulp)
        if een_lid.HEEL_VLAK[0] or EIGEN_FRAME[0]:
            return ok, melding
        ob = bpy.context.view_layer.objects.active
        if ob is not None:
            onthoud(ob, None)
        arm = arm_van(ob) if ob is not None else None
        benen = been_punten(arm) if arm is not None else None
        if benen is None or (LICHAAMSDEEL[0] is None and _bewust(_cursor(), frame, vlak_z, benen)):
            return ok, melding
        vast = samen(werk.data, frame, vlak_z, benen)
        if vast == "BEEN":
            melding = MELD
        elif vast == "VOET":
            melding = MELD_VOETEN
        elif ok and HIP_KNOP[0] and samen(werk.data, frame, vlak_z, benen, taille_mag=False):
            melding = MELD_HEUP
        else:
            return ok, melding
        een_lid.reset()
        onthoud(ob, MELDINGEN.get(melding))
        ob["cj_weigering"] = melding  # ook bij een kogel: figuur.py leest hier de reden
        return False, melding
    return met_controle
