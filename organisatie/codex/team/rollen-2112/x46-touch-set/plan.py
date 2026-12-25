"""Beeldplan van X46 als code: houding, uitsnede en achtergrond per beeld. Geen bpy: ook voorkijk.py en samenstellen.py lezen dit.
Maten in meters in het vlak van het paar: x naar rechts in beeld, z omhoog. hm = zichtbare hoogte."""
import math

# doek = kleur van de achtergrond, gloed = lamp erop, vul = zacht licht van alle kanten (allemaal lineair rgb)
ACHTER = {
    "teal":  dict(doek=(.036, .115, .125), gloed=(.62, .92, .90), vul=(.92, .93, .90)),
    "lucht": dict(doek=(.150, .280, .400), gloed=(1., .93, .82), vul=(1., .93, .86)),
    "salie": dict(doek=(.130, .190, .140), gloed=(1., .92, .74), vul=(1., .92, .82)),
}
# Lampen in watt, zelfde plekken als eerst. De proef van 25 dec (125, 26, 95, wereld .42) gaf dichtgelopen wit; dit is ongeveer de helft. Gemeten in Blender op klein formaat: hooguit 1% van het figuur boven 250.
# eigen = zelflicht van stof en huid. gezicht = klein lampje aan de camerakant voor het gezicht rechts.
LICHT = {
    "helder": dict(zon=73.5, vul=19, rand=35.5, hand=.7, gezicht=1.95, wereld=.26, stof=.036, huid=.083, gloed=135),
    "rustig": dict(zon=54, vul=14, rand=26, hand=.5, gezicht=1.4, wereld=.19, stof=.025, huid=.06, gloed=125),
}
UITSNEDE = ("wijd", "dicht")
HOUDING = {"handhold": "G_D_handhold_0", "handshake": "G_D_handshake_0", "highfive": "G_D_highfive_0", "punch": "G_D_punch_0", "hug": "G_D_hug_0", "shoulder": "D_G_shoulder_0"}
# x en z: "hand" = midden van de handen die elkaar raken, "mid" = midden van het paar, of een getal.
# hoofd = per figuur (draai, knik, ogen) in graden. draai: naast elkaar = naar de ander, tegenover elkaar = naar de camera. knik + = omlaag. ogen + = zelfde kant als draai.
# lach = gezichtsstanden en hoe sterk. Leeg = niets veranderd.
LACH = {"BRW_Fun": 1., "MTH_Fun": 1.}
BIJ_ELKAAR = dict(hoofd={"G": (34, 6, 8), "D": (34, -7, 8)}, lach=LACH)
HIGHFIVE = dict(houding="highfive", hoofd={"G": (12, 3, -6), "D": (30, -4, -12)}, lach=LACH)
BEELD = {
    "highfive":     dict(px=(1200, 630), **HIGHFIVE, wijd=dict(x="hand", z=1.40, hm=.92, hoek=0, hoog=0, lens=70), dicht=dict(x="hand", z=1.42, hm=.78, hoek=0, hoog=-2, lens=70)),
    "hf-vierkant":  dict(px=(1200, 1200), **HIGHFIVE, wijd=dict(x="hand", z=1.40, hm=1.16, hoek=0, hoog=0, lens=70), dicht=dict(x="hand", z=1.45, hm=1.10, hoek=0, hoog=-2, lens=70)),
    "hf-breed":     dict(px=(1280, 720), **HIGHFIVE, wijd=dict(x="hand", z=1.40, hm=.94, hoek=0, hoog=0, lens=70), dicht=dict(x="hand", z=1.42, hm=.80, hoek=0, hoog=-2, lens=70)),
    "held":      dict(houding="handhold", px=(1200, 630), **BIJ_ELKAAR, wijd=dict(x="hand", z=1.11, hm=1.36, hoek=3, hoog=1, lens=70), dicht=dict(x="hand", z=1.235, hm=1.06, hoek=6, hoog=-2, lens=60)),
    "mini":      dict(houding="handhold", px=(1280, 720), wijd=dict(x="hand", dx=-.10, z="hand", dz=.02, hm=.40, hoek=8, hoog=3, lens=85), dicht=dict(x="hand", dx=-.08, z="hand", dz=.0, hm=.30, hoek=8, hoog=3, lens=85)),
    "raken":     dict(houding="handhold", px=(900, 900), wijd=dict(x="hand", z="hand", dz=-.02, hm=.36, hoek=8, hoog=4, lens=85), dicht=dict(x="hand", z="hand", dz=-.03, hm=.27, hoek=8, hoog=4, lens=85)),
    "resultaat": dict(houding="handhold", px=(500, 770), wijd=dict(x="mid", z=.92, hm=2.06, hoek=0, hoog=2, lens=85)),
    "start":     dict(houding="rust", px=(1100, 770), wijd=dict(x="mid", z=.92, hm=2.06, hoek=0, hoog=2, lens=85)),
}
for _p in HOUDING:   # zes vakjes voor het overzicht: heel figuur of vanaf de knie
    BEELD["vak-" + _p] = dict(houding=_p, px=(600, 600), wijd=dict(x="mid", z=.90, hm=2.0, hoek=8, hoog=3, lens=85), dicht=dict(x="mid", z=1.14, hm=1.45, hoek=8, hoog=1, lens=85))
BEELD["vak-shoulder"]["achter"] = True                  # van achteren zie je dat de arm door het lijf gaat
BEELD["zweven"] = dict(BEELD["raken"], zweef=True)      # nagemaakt: tweede figuur .075 m opzij


for _w in BEELD.values(): _w.setdefault("dicht", _w["wijd"])
KEUS = dict(achter="teal", licht="helder", los={"highfive": "dicht", "hf-vierkant": "dicht", "hf-breed": "dicht", "held": "dicht", "mini": "dicht", "raken": "dicht"})   # besluit hoofdchat 25 dec; de rest is wijd
PROEF2 = ("highfive", "hf-vierkant", "hf-breed", "held", "mini", "raken", "zweven")                    # raken en zweven zitten in de rondjes
HOUDINGEN = {"proef": list(HOUDING), "groot": list(HOUDING), "proef2": ["handhold", "highfive"]}


def beelden(houding, soort="groot"):
    """Alle beelden voor een job; rust hoort bij handhold, zweven na de rest want dat verschuift een figuur."""
    b = [n for n, w in BEELD.items() if w["houding"] == houding or (houding == "handhold" and w["houding"] == "rust")]
    return sorted([n for n in b if soort != "proef2" or n in PROEF2], key=lambda n: (BEELD[n]["houding"] == "rust", bool(BEELD[n].get("zweef"))))


def keus(tekst):
    """'teal,helder,held-wijd' -> achtergrond, licht, en per beeld een uitsnede. Leeg = het besluit in KEUS. Fout woord = stoppen."""
    a, l, los = KEUS["achter"], KEUS["licht"], dict(KEUS["los"])
    for w in [q.strip() for q in tekst.split(",") if q.strip()]:
        n, _, u = w.rpartition("-")
        if w in ACHTER: a = w
        elif w in LICHT: l = w
        elif n in BEELD and u in UITSNEDE: los[n] = u
        else: raise SystemExit(f"onbekende keus: {w}")
    los.setdefault("zweven", los["raken"]); return a, l, {n: los.get(n, "wijd") for n in BEELD}


def taken(naam, soort, tekst):
    """(achtergrond, uitsnede, licht) per render van een beeld."""
    a, l, u = keus(tekst); w = BEELD[naam]
    if soort == "groot": return [(a, u[naam], l)]
    if soort == "proef2": return [(a, u[naam], q) for q in LICHT]
    return [(q, v, l) for v in UITSNEDE for q in ACHTER if v == "wijd" or w["wijd"] != w["dicht"]]


def bestand(naam, soort, taak): return naam + ".jpg" if soort == "groot" else "__".join((naam, *taak)) + ".jpg"


def camera(k, hand, mid):
    """Doel en plek van de camera. hand en mid zijn (x, y, z) in het vlak van het paar; y loopt naar achteren."""
    x = {"hand": hand[0], "mid": mid[0]}.get(k["x"], k["x"]); z = hand[2] if k["z"] == "hand" else k["z"]; y = hand[1] if k["z"] == "hand" else mid[1]
    doel = (x + k.get("dx", 0), y, z + k.get("dz", 0)); ver = k["hm"] * k["lens"] / 24; a, e = math.radians(k["hoek"]), math.radians(k["hoog"])
    r = (math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))
    return doel, tuple(d + ver * q for d, q in zip(doel, r))


def hoofd(stand, voor, kant, draai):
    """[(bot, 3x3 in de wereld)] voor een hoofd dat van `voor` richting `kant` draait. draai(as, hoek in radialen) geeft de matrix."""
    yaw, knik, ogen = (math.radians(q) for q in stand); t = 1 if voor[0] * kant[1] - voor[1] * kant[0] > 0 else -1
    a = t * yaw; f = (voor[0] * math.cos(a) - voor[1] * math.sin(a), voor[0] * math.sin(a) + voor[1] * math.cos(a)); links = (-f[1], f[0], 0.)
    nek = draai((0., 0., 1.), a * .4); kop = draai(links, knik) @ draai((0., 0., 1.), a * .6); oog = draai((0., 0., 1.), t * ogen)
    return [("J_Bip_C_Neck", nek), ("J_Bip_C_Head", kop), ("J_Adj_L_FaceEye", oog), ("J_Adj_R_FaceEye", oog)]


def lampen(l, hand, gezicht):
    """(plek, watt, kleur) in het vlak van het paar, op volgorde zon, vul, rand, hand, gezicht."""
    return [((2.3, -2.9, 3.0), l["zon"], (1, .92, .82)), ((-2.8, -2.8, 1.6), l["vul"], (1, .90, .85)), ((-1.9, 1.4, 2.7), l["rand"], (1, .84, .68)),
            ((hand[0] + .12, hand[1] - 1., hand[2] + .3), l["hand"], (1, .86, .70)), ((gezicht[0] - .55, gezicht[1] - .95, gezicht[2] + .10), l["gezicht"], (1, .92, .84))]
