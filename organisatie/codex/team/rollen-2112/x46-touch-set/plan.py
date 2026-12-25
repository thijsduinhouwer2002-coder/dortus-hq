"""Beeldplan van X46 als code: houding, uitsnede en achtergrond per beeld. Geen bpy: ook voorkijk.py en samenstellen.py lezen dit.
Maten in meters in het vlak van het paar: x naar rechts in beeld, z omhoog. hm = zichtbare hoogte."""
import math

# doek = kleur van de achtergrond, gloed = lamp erop, vul = zacht licht van alle kanten (allemaal lineair rgb)
ACHTER = {
    "teal":  dict(doek=(.036, .115, .125), gloed=(.62, .92, .90), vul=(.92, .93, .90)),
    "lucht": dict(doek=(.150, .280, .400), gloed=(1., .93, .82), vul=(1., .93, .86)),
    "salie": dict(doek=(.130, .190, .140), gloed=(1., .92, .74), vul=(1., .92, .82)),
}
UITSNEDE = ("wijd", "dicht")
HOUDING = {"handhold": "G_D_handhold_0", "handshake": "G_D_handshake_0", "highfive": "G_D_highfive_0", "punch": "G_D_punch_0", "hug": "G_D_hug_0", "shoulder": "D_G_shoulder_0"}
# x en z: "hand" = midden van de handen die elkaar raken, "mid" = midden van het paar, of een getal. kijkaan = hoofden naar elkaar (graden), lach 0 tot 1.
SFEER = dict(kijkaan=26, lach=.9)
BEELD = {
    "held":      dict(houding="handhold", px=(1200, 630), **SFEER, wijd=dict(x="hand", z=1.11, hm=1.36, hoek=3, hoog=1, lens=70), dicht=dict(x="hand", z=1.235, hm=1.06, hoek=6, hoog=-2, lens=60)),
    "vierkant":  dict(houding="handhold", px=(1200, 1200), **SFEER, wijd=dict(x="hand", z=1.29, hm=1.66, hoek=3, hoog=1, lens=70), dicht=dict(x="hand", z=1.26, hm=1.42, hoek=6, hoog=-3, lens=60)),
    "mini":      dict(houding="handhold", px=(1280, 720), **SFEER, wijd=dict(x="hand", z=1.17, hm=1.36, hoek=3, hoog=0, lens=70), dicht=dict(x="hand", z=1.17, hm=1.36, hoek=3, hoog=0, lens=70)),
    "raken":     dict(houding="handhold", px=(900, 900), kijkaan=0, lach=0, wijd=dict(x="hand", z="hand", dz=-.02, hm=.36, hoek=8, hoog=4, lens=85), dicht=dict(x="hand", z="hand", dz=-.03, hm=.27, hoek=8, hoog=4, lens=85)),
    "resultaat": dict(houding="handhold", px=(500, 770), kijkaan=0, lach=0, wijd=dict(x="mid", z=.92, hm=2.06, hoek=0, hoog=2, lens=85), dicht=dict(x="mid", z=.92, hm=2.06, hoek=0, hoog=2, lens=85)),
    "start":     dict(houding="rust", px=(1100, 770), kijkaan=0, lach=0, wijd=dict(x="mid", z=.92, hm=2.06, hoek=0, hoog=2, lens=85), dicht=dict(x="mid", z=.92, hm=2.06, hoek=0, hoog=2, lens=85)),
    "highfive":  dict(houding="highfive", px=(1200, 800), kijkaan=0, lach=.9, wijd=dict(x="mid", z=1.23, hm=1.22, hoek=12, hoog=0, lens=70), dicht=dict(x="hand", z=1.38, hm=.80, hoek=12, hoog=-3, lens=70)),
}
for _p in HOUDING:   # zes vakjes voor het overzicht: heel figuur of vanaf de knie
    BEELD["vak-" + _p] = dict(houding=_p, px=(600, 600), kijkaan=0, lach=0, wijd=dict(x="mid", z=.90, hm=2.0, hoek=8, hoog=3, lens=85), dicht=dict(x="mid", z=1.14, hm=1.45, hoek=8, hoog=1, lens=85))
BEELD["vak-shoulder"]["achter"] = True                  # van achteren zie je dat de arm door het lijf gaat
BEELD["zweven"] = dict(BEELD["raken"], zweef=True)      # nagemaakt: tweede figuur .075 m opzij


def beelden(houding):
    """Alle beelden voor een job; rust hoort bij handhold, zweven als laatste want dat verschuift een figuur."""
    b = [n for n, w in BEELD.items() if w["houding"] == houding or (houding == "handhold" and w["houding"] == "rust")]
    return sorted(b, key=lambda n: (BEELD[n]["houding"] == "rust", bool(BEELD[n].get("zweef"))))


def keus(tekst):
    """'teal,wijd,held-dicht' -> achtergrond, en per beeld een uitsnede. Fout woord = stoppen."""
    a, u, los = "teal", "wijd", {}
    for w in [q.strip() for q in tekst.split(",") if q.strip()]:
        if w in ACHTER: a = w
        elif w in UITSNEDE: u = w
        elif w.rpartition("-")[0] in BEELD and w.rpartition("-")[2] in UITSNEDE: los[w.rpartition("-")[0]] = w.rpartition("-")[2]
        else: raise SystemExit(f"onbekende keus: {w}")
    return a, {n: los.get(n, los.get("raken", u) if n == "zweven" else los.get("resultaat", u) if n == "start" else u) for n in BEELD}


def camera(k, hand, mid):
    """Doel en plek van de camera. hand en mid zijn (x, y, z) in het vlak van het paar; y loopt naar achteren."""
    x = {"hand": hand[0], "mid": mid[0]}.get(k["x"], k["x"]); z = hand[2] if k["z"] == "hand" else k["z"]; y = hand[1] if k["z"] == "hand" else mid[1]
    doel = (x + k.get("dx", 0), y, z + k.get("dz", 0)); ver = k["hm"] * k["lens"] / 24; a, e = math.radians(k["hoek"]), math.radians(k["hoog"])
    r = (math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))
    return doel, tuple(d + ver * q for d, q in zip(doel, r))
