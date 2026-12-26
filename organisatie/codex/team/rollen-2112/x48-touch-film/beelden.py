"""Beeldplan van de film: houding en camera per render. Geen bpy, zodat ook de kladversie dit kan lezen. Zelfde vorm als x46-touch-set/plan.py.
x en z: "hand" = midden van de handen, "mid" = midden van het paar, of een getal in meters. hm = zichtbare hoogte. hoek en hoog in graden."""
import math
HOUDING = {"handhold": "G_D_handhold_0", "handshake": "G_D_handshake_0", "highfive": "G_D_highfive_0", "punch": "G_D_punch_0", "hug": "G_D_hug_0", "shoulder": "D_G_shoulder_0"}
DOEK = dict(doek=(.036, .115, .125), gloed=(.62, .92, .90), vul=(.92, .93, .90))      # het blauwgroen uit de proef van X46
SFEER = dict(kijkaan=20, lach=.9)                                                      # hoofden naar elkaar en een glimlach: van ons, niet van de add-on
KAAL = dict(kijkaan=0, lach=0)
B = {
    "held":      dict(houding="handhold", **SFEER, k=dict(x="hand", z=1.17, hm=1.38, hoek=-10, hoog=1, lens=70)),
    "slot":      dict(houding="handhold", **SFEER, k=dict(x="mid", z=.93, hm=2.0, hoek=8, hoog=2, lens=70)),
    "start":     dict(houding="rust", **KAAL, k=dict(x="mid", z=.90, hm=2.06, hoek=0, hoog=2, lens=85)),
    "zweven":    dict(houding="handhold", **KAAL, k=dict(x="hand", z="hand", dz=-.01, hm=.42, hoek=10, hoog=4, lens=85), schuif=(.075, .02, .012)),
    "erdoor":    dict(houding="handhold", **KAAL, k=dict(x="hand", z="hand", dz=-.02, hm=.36, hoek=10, hoog=4, lens=85), schuif=(-.04, .012, .012)),
    "handshake": dict(houding="handshake", **KAAL, k=dict(x="mid", z=1.16, hm=1.34, hoek=10, hoog=1, lens=70)),
    "highfive":  dict(houding="highfive", kijkaan=0, lach=.9, k=dict(x="mid", z=1.23, hm=1.24, hoek=12, hoog=0, lens=70)),
    "punch":     dict(houding="punch", **KAAL, k=dict(x="mid", z=.93, hm=1.80, hoek=10, hoog=1, lens=70)),
    "hug":       dict(houding="hug", **KAAL, k=dict(x="mid", z=1.17, hm=1.34, hoek=10, hoog=1, lens=70)),
    "schouder":  dict(houding="shoulder", **KAAL, achter=True, k=dict(x="mid", z=1.17, hm=1.34, hoek=8, hoog=2, lens=70)),
    "schouder-dicht": dict(houding="shoulder", **KAAL, achter=True, k=dict(x=.06, z=1.15, hm=.66, hoek=8, hoog=4, lens=70)),
}
GROEP = {"beelden-hand": ["held", "slot", "start", "zweven", "erdoor"], "beelden-meer": ["handshake", "highfive", "punch"], "beelden-fout": ["hug", "schouder", "schouder-dicht"]}
# de eerste seconden: van het hele paar naar de handen toe. Verdeeld over jobs draai-1 tot draai-6.
DRAAI = dict(houding="handhold", **SFEER, van=dict(x="hand", z=1.17, hm=1.38, hoek=-10, hoog=1, lens=70), naar=dict(x="hand", z=.90, hm=.50, hoek=10, hoog=4, lens=70))
N_DRAAI, DELEN = 108, 6


def camera(k, hand):
    """Doel en plek van de camera in het vlak van het paar: x naar rechts in beeld, y naar achteren, z omhoog."""
    x = {"hand": hand[0], "mid": 0.}.get(k["x"], k["x"]); z = hand[2] if k["z"] == "hand" else k["z"]; y = hand[1] * k.get("diep", k["z"] == "hand")
    doel = (x, y, z + k.get("dz", 0)); ver = k["hm"] * k["lens"] / 24; a, e = math.radians(k["hoek"]), math.radians(k["hoog"])
    return doel, tuple(d + ver * q for d, q in zip(doel, (math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))))


def tussen(i, hand):
    """Camera van beeld i van de draai: zacht weg en zacht aankomen; eindigt op de handen."""
    t = i / (N_DRAAI - 1); t = t * t * t * (t * (6 * t - 15) + 10); a, b = DRAAI["van"], DRAAI["naar"]; m = lambda p, q: p + (q - p) * t
    return dict(x="hand", z=m(a["z"], hand[2] + .015), diep=t, hm=a["hm"] * (b["hm"] / a["hm"]) ** t, hoek=m(a["hoek"], b["hoek"]), hoog=m(a["hoog"], b["hoog"]), lens=m(a["lens"], b["lens"]))
