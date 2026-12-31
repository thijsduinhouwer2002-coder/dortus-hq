"""Test of the pure logic (plan, cross-section, pins) without Blender: python3 -I e2e/test_logica.py
Loads the numpy modules of split_joints without its __init__ (which needs bpy). Exit 1 on any error."""
import math
import os
import sys
import types
import importlib

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
pak = types.ModuleType("split_joints")
pak.__path__ = [os.path.join(HIER, "..", "split_joints")]
sys.modules["split_joints"] = pak
printers = importlib.import_module("split_joints.printers")
plan = importlib.import_module("split_joints.plan")
doorsnede = importlib.import_module("split_joints.doorsnede")
verbinders = importlib.import_module("split_joints.verbinders")
passing = importlib.import_module("split_joints.passing")
kleuren = importlib.import_module("split_joints.kleuren")
plat = importlib.import_module("split_joints.plat")
lijn = importlib.import_module("split_joints.lijn")
rood = importlib.import_module("split_joints.rood")
volgorde = importlib.import_module("split_joints.volgorde")
bedden = importlib.import_module("split_joints.bedden")

fouten = []


def stap(naam, ok, extra=""):
    print(f"[sj-logica] {'OK ' if ok else 'FOUT'} {naam} {extra}", flush=True)
    if not ok:
        fouten.append(naam)


def doos(mn, mx):
    x0, y0, z0 = mn
    x1, y1, z1 = mx
    v = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], dtype=float)
    q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    f = [(a, b, c) for a, b, c, d in q] + [(a, c, d) for a, b, c, d in q]
    return v, np.array(f)


def ring(r_buiten, r_binnen, hoogte, n=96):
    """Tube (closed): outer wall, inner wall, top and bottom rings."""
    hoek = np.linspace(0, 2 * math.pi, n, endpoint=False)
    v = []
    for r in (r_buiten, r_binnen):
        for z in (0.0, hoogte):
            v += [(r * math.cos(a), r * math.sin(a), z) for a in hoek]
    v = np.array(v)
    ob, ot, ib, it = 0, n, 2 * n, 3 * n
    f = []
    for i in range(n):
        j = (i + 1) % n
        f += [(ob + i, ob + j, ot + j), (ob + i, ot + j, ot + i)]
        f += [(ib + i, it + j, ib + j), (ib + i, it + i, it + j)]
        f += [(ot + i, ot + j, it + j), (ot + i, it + j, it + i)]
        f += [(ob + i, ib + j, ob + j), (ob + i, ib + i, ib + j)]
    return v, np.array(f)


# 1. printers
stap("A1 mini 180 mm", printers.maat("A1MINI") == (180.0, 180.0, 180.0))
stap("eigen maat", printers.maat("CUSTOM", (100, 120, 130)) == (100.0, 120.0, 130.0))
stap("past gedraaid", printers.past((250, 100, 50), (100, 256, 256)))
stap("past niet", not printers.past((300, 10, 10), (256, 256, 256)))
stap("marge", printers.bruikbaar((180, 180, 180), 3) == (174.0, 174.0, 177.0))

# 2. plan on bare meshes (only their own vertices: keuring A8, a box of 8 vertices gave 2 pieces)
BED = (174, 174, 177)
v, f = doos((0, 0, 0), (500, 150, 120))
p = plan.maak(v, BED, f)
stap("plan kale doos 500 x 150 x 120: 3 stukken", p is not None and p.get("stukken") == 3, str(p and (p.get("n"), p.get("stukken"))))
stap("plan doos snedes langs X", p is not None and all(a == 0 for a, _ in p.get("snedes", [(1, 0)])), str(p and p.get("snedes")))
stap("plan elke cel past", p is not None and "cel" in p and printers.past(p["cel"], BED), str(p and p.get("cel")))
vp, fp = doos((0, 0, 0), (600, 600, 30))
p = plan.maak(vp, BED, fp)
stap("plan kale plaat 600 x 600 x 30: 16 stukken", p is not None and p.get("stukken") == 16, str(p and (p.get("n"), p.get("stukken"))))
vk, fk = doos((0, 0, 0), (500, 500, 500))
p = plan.maak(vk, BED, fk)
stap("plan volle kubus 500: 27 stukken (ook de cel middenin zonder huid)", p is not None and p.get("stukken") == 27,
     str(p and (p.get("n"), p.get("stukken"))))
p = plan.maak(v * 0.3, BED, f)
stap("plan klein: 1 stuk", p is not None and p.get("stukken") == 1 and not p.get("snedes"))
# L-shape of two boxes: the empty corner cell does not count
va, fa = doos((0, 0, 0), (340, 60, 60))
vb, fb = doos((0, 60, 0), (60, 340, 60))
p = plan.maak(np.concatenate([va, vb]), BED, np.concatenate([fa, fb + len(va)]))
stap("plan L-vorm 3 stukken (lege cel telt niet)", p is not None and p.get("stukken") == 3, str(p and (p.get("n"), p.get("stukken"))))
# a model in mm read as meters (x1000): a clear refusal, fast, never thousands of cuts
import time  # noqa: E402
t0 = time.time()
p = plan.maak(v * 1000.0, BED, f)
duur = time.time() - t0
stap("plan 1000 keer te groot: weigert met te_veel", p is not None and p.get("fout") == "te_veel" and p["minimaal"] > plan.MAX_CELLEN,
     str(p and {k: p.get(k) for k in ("fout", "minimaal")}))
stap("plan 1000 keer te groot: binnen 2 s", duur < 2.0, f"{duur:.2f} s")
# #385: the default cube (2 m) on an A1 names its size and the way out, in plain numbers
m, regels = plan.te_veel_tekst("Cube", (2000.0, 2000.0, 2000.0), (246.0, 246.0, 251.0), 729)
stap("te veel: melding noemt maat, keer en uitweg (#385)", m.startswith("Cube is 2,000 x 2,000 x 2,000 mm, about 8 times")
     and "Scale it down (S)" in m and "bigger printer" in m and "e+" not in m, m)
stap("te veel: vier korte paneelregels (#385)", len(regels) == 4 and regels[0] == "Too big: 2,000 x 2,000 x 2,000 mm"
     and all(len(r) <= 34 for r in regels), str(regels))
# #386: sizes in plain numbers, never 3.985e+05
stap("maat in gewone getallen (#386)", plan.maat_tekst(398500.0) == "398,500 mm (about 400 m)"
     and plan.maat_tekst(120.0) == "120 mm" and plan.maat_tekst(0.3985) == "0.4 mm"
     and plan.maat_tekst(0.00004) == "0.00004 mm" and "e" not in plan.maat_tekst(4e9),
     f"{plan.maat_tekst(398500.0)} | {plan.maat_tekst(0.00004)} | {plan.maat_tekst(4e9)}")
stap("maat net onder 10 mm leest niet als 10 mm (keuring #409 K2)", plan.maat_tekst(9.96) == "9.96 mm"
     and plan.maat_tekst(5.0) == "5 mm", plan.maat_tekst(9.96))
m = plan.eenheid_tekst("aap_mm", 398500.0, 1.0, 0.001)
stap("eenheid fout: oorzaak en knop zoals in het paneel (#386)", m.startswith("aap_mm is 398,500 mm (about 400 m)")
     and "1,000 times too big: a mm model in a meter scene" in m and "press Convert to mm" in m, m)
m = plan.eenheid_tekst("klein", 0.45, 0.001, 1.0)
stap("eenheid fout: te klein (#386)", "1,000 times too small: a meter model in a mm scene" in m, m)
stap("eenheid fout: geen eenheid past (#386)", "Scale it yourself (S)" in plan.eenheid_tekst("x", 4e9, 1.0, None))
stap("aantal cellen zonder ze te maken", plan.aantal_cellen((0, 0, 0), (10, 10, 10), [(0, 3.0), (0, 6.0), (2, 5.0), (1, 20.0)]) == 6)

# 3. cross-section of a box at x = 100: a 150 x 120 rectangle
segs = doorsnede.snijlijnen(v, f, 0, 100.0)
stap("doorsnede doos heeft lijnen", len(segs) >= 4, str(len(segs)))
us, vs, binnen = doorsnede.raster(segs, (-10, -10, 160, 130), 1.0)
opp = binnen.sum() * (us[1] - us[0]) * (vs[1] - vs[0])
stap("oppervlak doos 150 x 120", abs(opp - 18000) < 400, f"{opp:.0f}")
kl = doorsnede.klaring(us, vs, binnen)
stap("klaring midden ~60 mm", 58 <= kl.max() <= 61, f"{kl.max():.2f}")
lab, n = doorsnede.eilanden(binnen)
stap("een eiland", n == 1)

# 4. tube cut through the middle (plane x = 0): two islands of 8 x 100 mm
v2, f2 = ring(50, 42, 100)
segs = doorsnede.snijlijnen(v2, f2, 0, 0.0137)
us, vs, binnen = doorsnede.raster(segs, (-60, -10, 60, 110), 0.5)
lab, n = doorsnede.eilanden(binnen)
stap("buis: twee eilanden", n == 2, str(n))
kl = doorsnede.klaring(us, vs, binnen)
stap("buis: klaring ~4 mm", 3.4 <= kl.max() <= 4.3, f"{kl.max():.2f}")

opties = {"pen_d": 5.0, "speling": 0.2, "wand": 1.2, "auto": True, "min_d": 3.0}
res = verbinders.plan_vlak(us, vs, binnen, kl, lab, n, opties, lambda u, v_, r: True, "1-2")
stap("buis: per eiland een uitslag", len(res) == 2)
for r in res:
    pen = r["pennen"]
    ok = bool(pen) and pen[0][2] <= 5.0
    stap(f"buis eiland {r['eiland']}: pen kleiner gekozen", ok and pen[0][2] < 5.0, str(pen))
    for (u, w, d) in pen:
        rr = abs(u)  # plane x = 0: u is y, the wall runs from |y| 42 to 50
        stap("buis pen binnen de wand met marge", 42 + d / 2 + 0.2 + 1.2 - 0.6 <= rr <= 50 - d / 2 - 0.2 - 1.2 + 0.6,
             f"r={rr:.2f} d={d}")

# 5. thin tube: no pin, a clear message
v3, f3 = ring(50, 47, 100)
segs = doorsnede.snijlijnen(v3, f3, 0, 0.0137)
us, vs, binnen = doorsnede.raster(segs, (-60, -10, 60, 110), 0.5)
lab, n = doorsnede.eilanden(binnen)
kl = doorsnede.klaring(us, vs, binnen)
res = verbinders.plan_vlak(us, vs, binnen, kl, lab, n, opties, lambda u, v_, r: True, "1-2")
stap("dunne buis: geen pen en een melding", all(not r["pennen"] and r["melding"] for r in res), res[0]["melding"])

# 5b. tube with a 6 mm wall: the number follows the wall (no room for straight text)
v4, f4 = ring(50, 44, 100)
segs = doorsnede.snijlijnen(v4, f4, 0, 0.0137)
us, vs, binnen = doorsnede.raster(segs, (-60, -10, 60, 110), 0.5)
lab, n = doorsnede.eilanden(binnen)
kl = doorsnede.klaring(us, vs, binnen)
res = verbinders.plan_vlak(us, vs, binnen, kl, lab, n, opties, lambda u, v_, r: True, "12-13")
for r in res:
    lb = r["label"]
    stap(f"buis 6 mm eiland {r['eiland']}: nummer langs de wand", lb is not None and lb[3] is not None and lb[2] >= 3.0,
         str(lb))
    if lb and lb[3]:
        stap("buis 6 mm: tekst loopt langs de wand (v-richting)", abs(lb[3][1]) > 0.95, str(lb[3]))

# 6. big face: several pins, spread, label away from the holes
segs = doorsnede.snijlijnen(v, f, 0, 100.0)
us, vs, binnen = doorsnede.raster(segs, (-10, -10, 160, 130), 1.0)
kl = doorsnede.klaring(us, vs, binnen)
lab, n = doorsnede.eilanden(binnen)
res = verbinders.plan_vlak(us, vs, binnen, kl, lab, n, opties, lambda u, v_, r: True, "2-3")[0]
pen = res["pennen"]
stap("groot vlak: 2 tot 4 pennen van 5 mm", 2 <= len(pen) <= 4 and all(d == 5.0 for _, _, d in pen), str(pen))
afst = min(math.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(pen) for b in pen[i + 1:])
stap("pennen ver uit elkaar", afst >= 2 * (2.7 + 1.2), f"{afst:.1f}")
rand = min(min(u, 150 - u, w, 120 - w) for u, w, _ in pen)
stap("pennen niet te dicht bij de rand", rand >= 2.7 + 1.2 + 3.0 - 1.0, f"{rand:.1f}")
lb = res["label"]
stap("label gekozen", lb is not None, str(lb))
if lb:
    vrij = min(math.hypot(lb[0] - u, lb[1] - w) for u, w, _ in pen)
    stap("label niet op een gat", vrij >= 2.7 + lb[2] / 2, f"{vrij:.1f}")

# 7. 3D check that refuses everything: no pins, message
res = verbinders.plan_vlak(us, vs, binnen, kl, lab, n, opties, lambda u, v_, r: False, "2-3")[0]
stap("3D-toets weigert: geen pen, wel melding", not res["pennen"] and res["melding"])
# wide face refused in 3D: the message must not show a width that looks big enough (Regisseur 24 nov)
stap("3D-toets weigert: melding noemt de echte reden", res["melding"].startswith("no safe spot for a pin")
     and "mm across" not in res["melding"] and res["melding"].endswith("Glue this joint"), res["melding"])
smal = verbinders.melding_geen_pen(np.array([0.5, 1.0]), 3.0, opties)
stap("smal vlak: melding noemt de breedte", smal.startswith("too small for a pin: the face is 2.0 mm across"), smal)

# 7b. magnets (issue #117): fixed size, clearance on the diameter, 1.2 mm wall at least, own message
mo = verbinders.magneet_opties("6x2", 0.2, 0.8)
stap("magneet 6x2: maat, halve speling per kant, diepte 2.3, wand minstens 1.2",
     mo["pen_d"] == 6.0 and abs(mo["speling"] - 0.1) < 1e-9 and abs(mo["diepte"] - 2.3) < 1e-9 and mo["wand"] == 1.2
     and not mo["auto"], str(mo))
stap("magneet: alle maten uit de lijst", [k for k, _d, _t in verbinders.MAGNETEN] == ["5x2", "6x2", "6x3", "8x3", "10x3"])
res = verbinders.plan_vlak(us, vs, binnen, kl, lab, n, mo, lambda u, v_, r: True, "2-3")[0]
stap("magneet groot vlak: 2 tot 4 gaten van 6 mm", 2 <= len(res["pennen"]) <= 4
     and all(d == 6.0 for _, _, d in res["pennen"]), str(res["pennen"]))
mo10 = verbinders.magneet_opties("10x3", 0.2, 1.2)
smal = verbinders.melding_geen_pen(np.array([5.0, 6.0]), 10.0, mo10)
stap("magneet smal vlak: melding met breedte en wand", smal.startswith("too small for a magnet: the face is 12.0 mm across")
     and "12.6 mm with 1.2 mm wall" in smal, smal)
res = verbinders.plan_vlak(us, vs, binnen, kl, lab, n, mo10, lambda u, v_, r: False, "2-3")[0]
stap("magneet 3D-toets weigert: geen gat, melding over de wand", not res["pennen"]
     and res["melding"].startswith("no safe spot for a magnet"), res["melding"])

# 7c. D-pin (#695): a face with room for one pin gets a D-pin, two or more pins stay round, magnets stay round
v_arm, f_arm = doos((0, 0, 0), (100, 12, 12))
segs = doorsnede.snijlijnen(v_arm, f_arm, 0, 50.0)
us, vs, binnen = doorsnede.raster(segs, (-2, -2, 14, 14), 0.25)
kl_a = doorsnede.klaring(us, vs, binnen)
lab_a, n_a = doorsnede.eilanden(binnen)
res = verbinders.plan_vlak(us, vs, binnen, kl_a, lab_a, n_a, opties, lambda u, v_, r: True, "1-2")[0]
stap("arm 12 x 12 (144 mm2, onder 900): 1 pen van 5 mm, een D-pen", len(res["pennen"]) == 1 and res["pennen"][0][2] == 5.0
     and res["d_pen"] is True, f"{res['pennen']} d_pen {res['d_pen']}")
res = verbinders.plan_vlak(us, vs, binnen, kl_a, lab_a, n_a, dict(mo, wand=0.8), lambda u, v_, r: True, "1-2")[0]
stap("arm met magneet: geen D", res["d_pen"] is False, str(res["pennen"]))
segs = doorsnede.snijlijnen(v, f, 0, 100.0)
us, vs, binnen = doorsnede.raster(segs, (-10, -10, 160, 130), 1.0)
kl_g = doorsnede.klaring(us, vs, binnen)
lab_g, n_g = doorsnede.eilanden(binnen)
res = verbinders.plan_vlak(us, vs, binnen, kl_g, lab_g, n_g, opties, lambda u, v_, r: True, "2-3")[0]
stap("groot vlak: pennen blijven rond", len(res["pennen"]) >= 2 and res["d_pen"] is False, str(len(res["pennen"])))
res = verbinders.plan_vlak(us, vs, binnen, kl_g, lab_g, n_g, opties, lambda u, v_, r: False, "2-3")[0]
stap("geen pen: ook geen D", res["d_pen"] is False)
omtrek = verbinders.d_profiel(2.5, verbinders.d_vlak_pen(5.0), 24)
stap("D-omtrek: punten op de cirkel, vlakke kant op 1,75", all(abs(math.hypot(x, y) - 2.5) < 1e-9 for x, y in omtrek)
     and abs(omtrek[0][0] - 1.75) < 1e-9 and abs(omtrek[-1][0] - 1.75) < 1e-9 and max(x for x, _y in omtrek) <= 1.75 + 1e-9
     and abs(omtrek[12][0] + 2.5) < 1e-9, f"{omtrek[0]} {omtrek[12]}")
stap("D-gat: zelfde speling op de vlakke kant", abs(verbinders.d_vlak_gat(5.0, 0.2) - verbinders.d_vlak_pen(5.0) - 0.2) < 1e-9)
stap("D-pen past maar op een manier: ronde kant breder dan de vlakke kant van het gat bij elke speling tot 0,5",
     all(2.5 > verbinders.d_vlak_gat(5.0, s_) + 0.2 for s_ in (0.0, 0.1, 0.2, 0.3, 0.5)) and
     all(d_ / 2 > verbinders.d_vlak_gat(d_, 0.3) for d_ in (3.0, 4.0, 5.0, 6.0, 8.0)))
stap("passing: D_VLAK gelijk in passing en verbinders", passing.D_VLAK == verbinders.D_VLAK)

# 8. fit test: clearances, saved values per printer and material, block layout
stap("passing: 0,20 geeft 0,15 tot 0,30", passing.spelingen(0.2) == [0.15, 0.2, 0.25, 0.3], str(passing.spelingen(0.2)))
stap("passing: nooit onder 0", passing.spelingen(0.02) == [0.0, 0.05, 0.1, 0.15], str(passing.spelingen(0.02)))
stap("passing: nooit boven 1,0", passing.spelingen(1.0) == [0.85, 0.9, 0.95, 1.0], str(passing.spelingen(1.0)))
stap("passing: startspeling per materiaal (#227)", [passing.startspeling(k) for k in ("PLA", "PETG", "ABS", "TPU", "RESIN", "OTHER")]
     == [0.2, 0.25, 0.25, 0.3, 0.1, 0.2] and passing.startspeling("ONBEKEND") == 0.2)
stap("passing: elk materiaal heeft een startspeling", all(k in passing.STARTSPELING for k, _n, _o in passing.MATERIALEN))
stap("passing: hars test 0,05 tot 0,20 (SnapSplit 0,10 en Hubs 0,15 erin)", passing.spelingen(passing.startspeling("RESIN"))
     == [0.05, 0.1, 0.15, 0.2], str(passing.spelingen(0.1)))
stap("passing: TPU test 0,25 tot 0,40 (SnapSplit 0,35 erin)", passing.spelingen(passing.startspeling("TPU"))
     == [0.25, 0.3, 0.35, 0.4], str(passing.spelingen(0.3)))
stap("passing: PETG test 0,20 tot 0,35 (SnapSplit 0,30 erin)", passing.spelingen(passing.startspeling("PETG"))
     == [0.2, 0.25, 0.3, 0.35], str(passing.spelingen(0.25)))
stap("passing: tekst met punt", passing.tekst(0.2) == "0.20" and passing.tekst(0.0) == "0.00")
j = passing.bewaar("", "A1MINI", "PLA", 0.25)
j = passing.bewaar(j, "A1MINI", "PETG", 0.3)
stap("passing: los bewaard per materiaal", passing.opgeslagen(j, "A1MINI", "PLA") == 0.25 and
     passing.opgeslagen(j, "A1MINI", "PETG") == 0.3 and passing.opgeslagen(j, "MK4", "PLA") is None, j)
stap("passing: kapotte tekst geeft niets", passing.lees("{kapot") == {} and passing.lees('[1]') == {} and
     passing.lees('{"a": "x", "b": 5}') == {})
m = passing.maten(5.0, 12.0, 1.2, 0.2, 0.3)
xs = [g["p"][0] for g in m["gaten"]]
tussen = min(b - a for a, b in zip(xs, xs[1:])) - 2 * (2.5 + 0.3)
stap("passing: wand tussen de gaten minstens 2 mm", tussen >= 2.0, f"{tussen:.2f}")
rand = min(xs[0] - m["mn"][0], m["mx"][0] - xs[-1], m["mx"][1]) - (2.5 + 0.3)
stap("passing: wand naar de rand minstens 2 mm", rand >= 2.0, f"{rand:.2f}")
vloer = m["mx"][2] - m["gaten"][0]["diepte"]
stap("passing: gat half de pen plus 0,3 en vloer eronder", abs(m["gaten"][0]["diepte"] - 6.3) < 1e-9 and vloer >= 2.0)
voor = min(nr["p"][1] - nr["h"] / 2 for nr in m["nummers"]) - m["mn"][1]
breed = (4 * 4 - 1) * passing.LETTER_MM / 5.0
gat_nr = min(b["p"][0] - a["p"][0] for a, b in zip(m["nummers"], m["nummers"][1:])) - breed
stap("passing: ruimte tussen twee nummers minstens 4 mm", gat_nr >= 4.0, f"{gat_nr:.2f}")
stap("passing: nummer binnen het blok en niet op het gat", voor >= 1.0 and
     all(g["p"][1] - (nr["p"][1] + nr["h"] / 2) >= g["r_gat"] + 1.0 for g, nr in zip(m["gaten"], m["nummers"])), f"{voor:.2f}")

# 9. color per piece: neighbors never share a color, colors spread, brand colors first
def rooster(n):
    return [(i, j, k) for k in range(n[2]) for j in range(n[1]) for i in range(n[0])]


for n in ((1, 1, 1), (3, 1, 1), (4, 4, 1), (3, 3, 3), (5, 4, 6)):
    cel = rooster(n)
    k = kleuren.verdeel(cel)
    botsing = [(a, b) for a in range(len(cel)) for b in range(a) if kleuren.buren(cel[a], cel[b]) and k[a] == k[b]]
    stap(f"kleur {n}: buren nooit gelijk", not botsing, f"{botsing[:3]}")
    stap(f"kleur {n}: zoveel kleuren als kan", len(set(k)) == min(len(cel), len(kleuren.PALET)), f"{len(set(k))}")
# gaps: empty cells drop out, the order stays the piece order
cel = [(0, 0, 0), (2, 0, 0), (1, 1, 0), (1, 0, 0)]
k = kleuren.verdeel(cel)
stap("kleur met lege cellen: buren verschillen", k[3] not in (k[0], k[1]) and k[2] != k[3], str(k))
stap("kleur: eerste drie stukken in de merkkleuren", kleuren.verdeel(rooster((3, 1, 1))) == [0, 1, 2])
stap("kleur: buren alleen via een vlak", kleuren.buren((0, 0, 0), (1, 0, 0)) and not kleuren.buren((0, 0, 0), (1, 1, 0))
     and not kleuren.buren((0, 0, 0), (0, 0, 0)))
lin = kleuren.lineair("FFFFFF")
stap("kleur: sRGB naar lineair", lin == (1.0, 1.0, 1.0, 1.0) and abs(kleuren.lineair("808080")[0] - 0.2159) < 1e-3)
afstand = min(sum((a - b) ** 2 for a, b in zip(kleuren.lineair(p)[:3], kleuren.lineair(kleuren.GOUD)[:3])) ** 0.5
              for p in kleuren.PALET)
stap("kleur: geen stuk lijkt op het goud van de pennen", afstand > 0.25, f"{afstand:.2f}")


def lab(hex_):
    r, g, b = kleuren.lineair(hex_)[:3]
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    t = [v ** (1 / 3) if v > 0.008856 else 7.787 * v + 16 / 116 for v in (x, y, z)]
    return (116 * t[1] - 16, 500 * (t[0] - t[1]), 200 * (t[1] - t[2]))


alle = list(kleuren.PALET) + [kleuren.GOUD]
dlab = min(math.dist(lab(a), lab(b)) for i, a in enumerate(alle) for b in alle[i + 1:])
stap("kleur: elk paar kleuren (ook het goud) minstens 25 uit elkaar in Lab", dlab >= 25.0, f"{dlab:.1f}")

# 10. Lay parts flat (1.0.0): the largest flat plane goes down, only if it is a real bottom and fits the bed
def doos_vlakken(x, y, z, gat=False):
    """Faces of a box 0..x, 0..y, 0..z as (normals, points, areas); gat: the +x face has a hole of 25%."""
    nrm, pts, opp = [], [], []
    for as_, maat_ in ((0, x), (1, y), (2, z)):
        rest = [m for i, m in enumerate((x, y, z)) if i != as_]
        for kant in (0.0, 1.0):
            n = [0.0, 0.0, 0.0]
            n[as_] = 1.0 if kant else -1.0
            p = [x / 2, y / 2, z / 2]
            p[as_] = maat_ * kant
            a = rest[0] * rest[1] * (0.75 if gat and as_ == 0 and kant else 1.0)
            nrm.append(n), pts.append(p), opp.append(a)
    return np.array(nrm), np.array(pts), np.array(opp)


def doos_hoeken(x, y, z):
    return np.array([(a, b, c) for a in (0, x) for b in (0, y) for c in (0, z)], dtype=float)


nrm, pts, opp = doos_vlakken(40.0, 100.0, 60.0)
n, a, d = plat.grootste_vlak(nrm, pts, opp)
stap("plat: grootste vlak van een doos 40 x 100 x 60 is 100 x 60", abs(a - 6000.0) < 1e-6 and abs(abs(n[0]) - 1) < 1e-9,
     f"{a:.0f} {n}")
# a cut face with pin holes, split in many small triangles, still counts as one plane
rng = np.random.default_rng(1)
stukjes = rng.uniform(10.0, 50.0, 400)  # together far more than the 6000 of the box
nrm2 = np.vstack([nrm, np.tile([1.0, 0.0, 0.0], (400, 1)) + rng.normal(0, 1e-5, (400, 3))])
pts2 = np.vstack([pts, np.column_stack([np.full(400, 200.0), rng.uniform(0, 50, 400), rng.uniform(0, 50, 400)])])
opp2 = np.concatenate([opp, stukjes])
n2, a2, d2 = plat.grootste_vlak(nrm2, pts2, opp2)
stap("plat: veel kleine driehoeken in één vlak tellen samen", abs(a2 - stukjes.sum()) < 1e-6 and abs(d2 - 200.0) < 0.02,
     f"{a2:.1f} van {stukjes.sum():.1f}")
for nv in ([0, 0, 1], [0, 0, -1], [1, 0, 0], [0.6, 0, 0.8], [0.3, -0.4, -0.866]):
    nv = np.array(nv, dtype=float) / np.linalg.norm(nv)
    r = plat.draai_naar_beneden(nv)
    stap(f"plat: draaiing zet {np.round(nv, 2).tolist()} naar beneden", np.allclose(r @ nv, [0, 0, -1], atol=1e-9)
         and np.allclose(r @ r.T, np.eye(3), atol=1e-9) and abs(np.linalg.det(r) - 1) < 1e-9)
# box on an A1 mini (176 x 176 x 178): the 100 x 60 face down, height 40
r, a, rang, _snij = plat.kies_stand(nrm, pts, opp, doos_hoeken(40.0, 100.0, 60.0), (176.0, 176.0, 178.0), alleen_snijvlak=False)
w = doos_hoeken(40.0, 100.0, 60.0) @ r.T
stap("plat: doos ligt op zijn grootste kant", r is not None and rang == 0 and abs(np.ptp(w[:, 2]) - 40.0) < 1e-6,
     f"hoogte {np.ptp(w[:, 2]):.1f}")
# long thin piece on a low bed: the big face down would be fine, but a bed of 120 high and 90 wide
# does not take the 170 x 100 face lying down; the next plane that fits wins
nrm3, pts3, opp3 = doos_vlakken(170.0, 100.0, 30.0)
r3, a3, rang3, _snij = plat.kies_stand(nrm3, pts3, opp3, doos_hoeken(170.0, 100.0, 30.0), (120.0, 120.0, 180.0), alleen_snijvlak=False)
w3 = doos_hoeken(170.0, 100.0, 30.0) @ r3.T if r3 is not None else None
stap("plat: past het grootste vlak niet op het bed, dan het volgende dat past", r3 is not None and rang3 > 0
     and np.ptp(w3[:, 0]) <= 120.0 + 1e-6 and np.ptp(w3[:, 1]) <= 120.0 + 1e-6 and np.ptp(w3[:, 2]) <= 180.0 + 1e-6,
     f"rang {rang3}")
# turned around z to fit: a 140 x 10 strip on a 110 x 110 bed fits only diagonally (at 45 degrees 106 x 106)
nrm4, pts4, opp4 = doos_vlakken(140.0, 10.0, 5.0)
r4, a4, rang4, _snij = plat.kies_stand(nrm4, pts4, opp4, doos_hoeken(140.0, 10.0, 5.0), (110.0, 110.0, 50.0), alleen_snijvlak=False)
w4 = doos_hoeken(140.0, 10.0, 5.0) @ r4.T if r4 is not None else None
stap("plat: draait om z als het recht niet past", r4 is not None and rang4 == 0 and np.ptp(w4[:, 0]) <= 110.0 + 1e-6
     and np.ptp(w4[:, 1]) <= 110.0 + 1e-6)
# L-shape: the largest plane is a step in the middle, the rest sticks out past it: not a bottom
nrm5 = np.array([[0, 0, 1.0], [0, 0, -1.0], [0, 0, 1.0]])
pts5 = np.array([[50, 50, 10.0], [10, 50, 0.0], [10, 50, 40.0]])
opp5 = np.array([8000.0, 2000.0, 2000.0])
hoeken5 = np.array([[0, 0, 0], [100, 0, 0], [0, 100, 0], [100, 100, 0], [0, 0, 40], [20, 100, 40], [100, 100, 10.0]])
r5, a5, rang5, _snij = plat.kies_stand(nrm5, pts5, opp5, hoeken5, (176.0, 176.0, 178.0), alleen_snijvlak=False)
stap("plat: een vlak waar iets van het stuk voorbij steekt ligt niet onder", r5 is not None and abs(a5 - 2000.0) < 1e-6
     and np.allclose(r5 @ [0, 0, -1.0], [0, 0, -1.0]), f"vlak {a5:.0f}")
# cut faces first: a faceted side (8000 mm2) is larger than the cut face (2000 mm2) with a pin hole in it
nrm6 = np.array([[1.0, 0, 0], [0, 0, -1.0], [0, 0, 1.0]])
pts6 = np.array([[100, 50, 20.0], [50, 50, 0.0], [50, 50, 40.0]])
opp6 = np.array([8000.0, 2000.0, 2000.0])
hoeken6 = doos_hoeken(100.0, 100.0, 40.0)
r6, a6, _, snij6 = plat.kies_stand(nrm6, pts6, opp6, hoeken6, (176.0, 176.0, 178.0), snij=[((30.0, 40.0, 0.05), (0.0, 0.0, 1.0))])
stap("plat: een snijvlak (met pengat) gaat voor een groter plat vlak van het model", r6 is not None and abs(a6 - 2000.0) < 1e-6
     and snij6 and np.allclose(r6 @ [0, 0, -1.0], [0, 0, -1.0]), f"vlak {a6:.0f}")
r7, a7, _, snij7 = plat.kies_stand(nrm6, pts6, opp6, hoeken6, (176.0, 176.0, 178.0), snij=[((30.0, 40.0, 3.0), (0.0, 0.0, 1.0))])
stap("plat: een pengat buiten het vlak maakt het geen snijvlak: eigen stand (M1 Daan)", r7 is None and not snij7, f"vlak {a7:.0f}")
r7b, a7b, _, snij7b = plat.kies_stand(nrm6, pts6, opp6, hoeken6, (176.0, 176.0, 178.0), snij=[((30.0, 40.0, 3.0), (0.0, 0.0, 1.0))],
                                      alleen_snijvlak=False)
stap("plat: zonder alleen_snijvlak wint dan het grotere vlak", abs(a7b - 8000.0) < 1e-6 and not snij7b, f"vlak {a7b:.0f}")
# M1 Daan: a thin curved shell (vase piece) has flat outer facets but its ring faces hold no pin or number;
# it must keep its own way up, not lie on a facet with the curve hanging over
hoek_ = np.radians(np.arange(0, 91, 15))
nrm8 = np.column_stack([np.cos(hoek_[:-1] + np.radians(7.5)), np.sin(hoek_[:-1] + np.radians(7.5)), np.zeros(6)])
pts8 = 60.0 * nrm8 + [0.0, 0.0, 40.0]
pts8[:, 2] = 40.0
nrm8 = np.vstack([nrm8, [[0, 0, -1.0], [0, 0, 1.0]]])
pts8 = np.vstack([pts8, [[40, 40, 0.0], [40, 40, 80.0]]])
opp8 = np.concatenate([np.full(6, 1250.0), [300.0, 300.0]])
hoeken8 = np.vstack([np.column_stack([r_ * np.cos(hoek_), r_ * np.sin(hoek_), np.full(7, z_)]) for r_ in (58.0, 62.0) for z_ in (0.0, 80.0)])
r8 = plat.kies_stand(nrm8, pts8, opp8, hoeken8, (176.0, 176.0, 178.0))
stap("plat: dunne schaal zonder herkend snijvlak houdt zijn eigen stand (vaas stuk 9 tot 16)", r8[0] is None and r8[2] == -1)
r8b = plat.kies_stand(nrm8, pts8, opp8, hoeken8, (176.0, 176.0, 178.0), snij=[((40.0, 40.0, 80.0), (0.0, 0.0, 1.0))])
stap("plat: dezelfde schaal met een pengat in de bovenring ligt op die ring", r8b[0] is not None and r8b[3]
     and np.allclose(r8b[0] @ [0, 0, 1.0], [0, 0, -1.0], atol=1e-9), f"vlak {r8b[1]:.0f}")
# K1 Daan: a piece scaled 3x after the split gives normals of length 1/3; they still count
n9, a9, _ = plat.grootste_vlak(nrm / 3.0, pts, opp)
stap("plat: korte normalen (geschaald stuk) tellen nog mee", n9 is not None and abs(a9 - 6000.0) < 1e-6, f"{a9:.0f}")
stap("plat: geen enkel plat vlak: stuk houdt zijn eigen stand", plat.kies_stand(np.zeros((0, 3)), np.zeros((0, 3)),
     np.zeros(0), hoeken5, (176.0, 176.0, 178.0))[0] is None)

# 11. Draw cut (issue #208): a line drawn over the arm of a torso, front view (looking along +Y)
torso_v, _ = doos((-20, -20, 0), (20, 20, 40))
arm_v, _ = doos((15, -8, 22), (80, 8, 38))
romp = np.vstack([torso_v, arm_v, [[x, y, z] for x in np.linspace(-20, 80, 21) for y in (-8, 8) for z in (22, 38)]])
for naam, p1, p2 in (("van onder naar boven", (50, -30, 15), (50, -30, 45)), ("van boven naar onder", (50, -30, 45), (50, -30, 15))):
    R, o, a, b = lijn.vlak_uit_lijn(p1, p2, (0, 1, 0), romp, marge=1.0)
    stap(f"tekenen {naam}: pijl naar het armeinde (+X)", np.allclose(R[:, 2], [1, 0, 0], atol=1e-9), f"{np.round(R[:, 2], 3)}")
    stap(f"tekenen {naam}: rechtshandig", abs(np.linalg.det(R) - 1.0) < 1e-9)
    stap(f"tekenen {naam}: vlak door de lijn op x = 50", abs(o[0] - 50.0) < 1e-9 and abs(o[2] - 30.0) < 1e-9, f"{np.round(o, 3)}")
    stap(f"tekenen {naam}: breed als de lijn plus 1 mm, diep als het stuk plus 1 mm", abs(a - 16.0) < 1e-9 and abs(b - 21.0) < 1e-9 and abs(o[1]) < 1e-9, f"a {a} b {b}")
# a line over the whole height of the torso: both sides lie fully inside the rectangle
R, o, a, b = lijn.vlak_uit_lijn((10, -30, 0), (10, -30, 50), (0, 1, 0), romp)
stap("tekenen: lijn over de hele hoogte: beide kanten binnen, de kant die minder ver doorloopt (-X, 30 tegen 70 mm)", R[:, 2][0] < -0.99, f"{np.round(R[:, 2], 3)}")
# slanted view: the plane still holds the view direction and the line
k = np.array([0.3, 1.0, -0.2])
R, o, a, b = lijn.vlak_uit_lijn((50, -30, 15), (50, -30, 45), k, romp)
stap("tekenen: schuine blik ligt in het vlak", abs(R[:, 2] @ (k / np.linalg.norm(k))) < 1e-9 and abs(R[:, 2] @ [0, 0, 1.0]) < 1e-9)
stap("tekenen: te korte lijn of lijn langs de blik geweigerd", lijn.vlak_uit_lijn((0, 0, 0), (0, 5, 0), (0, 1, 0), romp) is None
     and lijn.vlak_uit_lijn((0, 0, 0), (0, 0, 0), (0, 1, 0), romp) is None)
# keuring #212 M1: the part that comes off is lit before Cut piece; K1: Flip side turns it to the other part
R, o, a, b = lijn.vlak_uit_lijn((50, -30, 15), (50, -30, 45), (0, 1, 0), romp, marge=1.0)
proef = np.array([[60, 0, 30], [70, 0, 30], [65, 0, 35],  # arm end: comes off
                  [0, 0, 30], [10, 0, 30], [5, 0, 35],  # torso: stays
                  [60, 0, 60], [70, 0, 60], [65, 0, 65]])  # past the arm, outside the rectangle: stays
tri3 = np.array([[0, 1, 2], [3, 4, 5], [6, 7, 8]])
m = lijn.deel_eraf(proef, tri3, R, o, a, b)
stap("tekenen: alleen het armeinde licht op", m.tolist() == [True, False, False], f"{m.tolist()}")
R2 = lijn.omdraaien(R)
m2 = lijn.deel_eraf(proef, tri3, R2, o, a, b)
stap("tekenen: Flip side zet de pijl om en blijft rechtshandig", np.allclose(R2[:, 2], -R[:, 2]) and abs(np.linalg.det(R2) - 1.0) < 1e-9)
stap("tekenen: na Flip side licht de romp op, niet het armeinde", m2.tolist() == [False, True, False], f"{m2.tolist()}")
stap("tekenen: twee keer Flip side is terug bij af", np.allclose(lijn.omdraaien(R2), R))
stap("tekenen: leeg stuk geeft niets", lijn.deel_eraf(proef, np.zeros((0, 3)), R, o, a, b).shape == (0,))
# a triangle across the cut line is clipped at the plane: the light stops on the line (x = 50)
schuin = np.array([[40, 0, 30], [60, 0, 28], [60, 0, 32]])
h = lijn.eraf_hoeken(schuin, np.array([[0, 1, 2]]), R, o, a, b)
stap("tekenen: driehoek over de snede wordt op het vlak afgeknipt", len(h) >= 1 and h[:, :, 0].min() > 49.999 and h[:, :, 0].max() < 60.001,
     f"{len(h)} stukjes, x {h[:, :, 0].min():.3f} tot {h[:, :, 0].max():.3f}")
opp = sum(0.5 * np.linalg.norm(np.cross(t[1] - t[0], t[2] - t[0])) for t in h)
stap("tekenen: afgeknipt deel heeft driekwart van de oppervlakte (punt links valt weg)", abs(opp - 30.0) < 1e-6, f"{opp:.3f} mm2 (heel 40)")
h3 = lijn.eraf_hoeken(proef, tri3, R, o, a, b)
stap("tekenen: hele driehoeken blijven heel", len(h3) == 1 and np.allclose(h3[0], proef[:3]))
# issue #422: two legs one behind the other in the view; a line over the near leg leaves the far leg alone
blok_v, blok_f = doos((0, 0, 0), (60, 60, 10))
voor_v, voor_f = doos((25, 5, 10), (35, 15, 50))
achter_v, achter_f = doos((25, 45, 10), (35, 55, 50))
poten = np.vstack([blok_v, voor_v, achter_v])
poten_f = np.vstack([blok_f, voor_f + 8, achter_f + 16])
R, o, a, b = lijn.vlak_uit_lijn((15, -30, 30), (45, -30, 30), (0, 1, 0), poten, marge=1.0, tri=poten_f)
stap("band #422: pijl naar het pooteinde (+Z)", np.allclose(R[:, 2], [0, 0, 1], atol=1e-9), f"{np.round(R[:, 2], 3)}")
stap("band #422: diepte is het voorste pootje tot halverwege de lege ruimte (y 4 tot 30)",
     abs((o[1] - b) - 4.0) < 1e-9 and abs((o[1] + b) - 30.0) < 1e-9, f"y {o[1] - b:.2f} tot {o[1] + b:.2f}")
m = lijn.deel_eraf(poten, poten_f, R, o, a, b)
mid = poten[poten_f].mean(axis=1)
stap("band #422: alleen het voorste pootje licht op", m.any() and (mid[m, 1] < 16).all() and (mid[m, 2] > 30).all(),
     f"{int(m.sum())} driehoeken, y tot {mid[m, 1].max() if m.any() else 0:.1f}")
R0, o0, a0, b0 = lijn.vlak_uit_lijn((15, -30, 30), (45, -30, 30), (0, 1, 0), poten, marge=1.0)
stap("band #422: zonder driehoeken de oude diepte (hele stuk)", abs(b0 - 31.0) < 1e-9, f"b {b0}")
# a line over one body (torso with arm): with triangles the arrow and the cut stay as they were
arm_f = doos((15, -8, 22), (80, 8, 38))[1]
romp_t = np.vstack([torso_v, arm_v])
romp_f = np.vstack([doos((-20, -20, 0), (20, 20, 40))[1], arm_f + 8])
R, o, a, b = lijn.vlak_uit_lijn((50, -30, 15), (50, -30, 45), (0, 1, 0), romp_t, marge=1.0, tri=romp_f)
stap("band #422: lijn over de arm: pijl naar het armeinde, vlak op x = 50, diepte de arm plus 1 mm",
     np.allclose(R[:, 2], [1, 0, 0], atol=1e-9) and abs(o[0] - 50.0) < 1e-9 and abs(b - 9.0) < 1e-9 and abs(o[1]) < 1e-9,
     f"pijl {np.round(R[:, 2], 3)} o {np.round(o, 3)} b {b}")
m = lijn.deel_eraf(proef, tri3, R, o, a, b)
stap("band #422: lijn over de arm: alleen het armeinde licht op", m.tolist() == [True, False, False], f"{m.tolist()}")
# Daan #473 moet 1: a large slanted triangle beside the line (box crosses the plane inside the width, the real cut
# line runs from x 5 to 65) lies nearer to the viewer; it must not count, the band is the real body behind it
groot = np.array([[-60.0, 0.0, 10.0], [60.0, 0.0, 10.0], [70.0, 0.0, -10.0]])
echt = np.array([[-1.0, 20.0, -5.0], [1.0, 22.0, 5.0], [0.0, 24.0, 5.0]])
lok_d = np.vstack([groot, echt])
tri_d = np.array([[0, 1, 2], [3, 4, 5]])
door_d, voor_d = lijn.snijlijn_binnen(lok_d[tri_d], 3.0)
stap("band #473: grote schuine driehoek naast de lijn snijdt niet binnen de breedte", door_d.tolist() == [False, True],
     f"{door_d.tolist()} voor {np.round(voor_d, 2).tolist()}")
r_d = lijn.band(lok_d, tri_d, 3.0, 1, 1.0)
stap("band #473: band is het echte lichaam erachter (y 10 tot 25: halverwege de lege ruimte tot 24 plus 1 mm), niet de grote driehoek",
     r_d is not None and abs(r_d[0] - 10.0) < 1e-9 and abs(r_d[1] - 25.0) < 1e-9, f"{r_d}")
door_e, _ = lijn.snijlijn_binnen((groot + [-60.0, 0.0, 0.0])[None], 3.0)
stap("band #473: dezelfde driehoek verschoven over de lijn telt wel", door_e.tolist() == [True], f"{door_e.tolist()}")

# #456: no engraved label reads as another label upside down (6 turned is 9 in the pixel font)
def cellen_gedraaid(tekst):
    c = verbinders.label_cellen(tekst)
    w = 4 * len(tekst) - 1
    return frozenset((w - 1 - x, 4 - y) for x, y in c)


alle = {}
for p_ in range(1, 61):
    for q_ in range(1, 61):
        if p_ != q_:
            alle[(p_, q_)] = verbinders.label_tekst(p_, q_)
per_cellen = {}
for k, tk in alle.items():
    per_cellen.setdefault((len(tk), frozenset(verbinders.label_cellen(tk))), []).append(k)
verwar = []
for k, tk in alle.items():
    for ander in per_cellen.get((len(tk), cellen_gedraaid(tk)), []):
        if ander != k:
            verwar.append((tk, alle[ander]))
stap("labels #456: geen label 1 tot 60 leest ondersteboven als een ander label (via het font gedraaid)",
     not verwar, f"{len(alle)} labels, {sum(tk.endswith('.') for tk in alle.values())} met punt, fout: {verwar[:5]}")
oud = [f"{p_}-{q_}" for p_, q_ in alle]
oud_cellen = {(len(tk), frozenset(verbinders.label_cellen(tk))) for tk in oud}
oud_fout = sum(1 for tk in oud if (len(tk), cellen_gedraaid(tk)) in oud_cellen and verbinders.ondersteboven(tk) != tk)
stap("labels #456: zonder punt waren er wel verwarringen (de toets ziet het probleem)", oud_fout > 0, f"{oud_fout} labels")
stap("labels #456: 6-8 krijgt een punt, 1-2 en 8-20 niet; beide kanten van een snede even breed",
     alle[(6, 8)] == "6-8." and alle[(8, 6)] == "8-6." and alle[(1, 2)] == "1-2" and alle[(8, 20)] == "8-20",
     f"{alle[(6, 8)]} {alle[(8, 6)]} {alle[(1, 2)]} {alle[(8, 20)]}")
stap("labels #456: de breedte telt de punt mee", verbinders.label_maat("6-8.", 5.0)[0] > verbinders.label_maat("6-8", 5.0)[0])

# #440: warning at Export for red pieces only (orange and green say nothing)
g = {"sj_stuk": 1, "sj_status": "groen", "sj_past": True, "sj_gesloten": True, "sj_wand_mm": 2.0}
o_ = {"sj_stuk": 2, "sj_status": "oranje", "sj_past": True, "sj_gesloten": True, "sj_wand_mm": 1.0}
r3 = {"sj_stuk": 3, "sj_status": "rood", "sj_past": True, "sj_gesloten": False, "sj_wand_mm": 2.0}
r7 = {"sj_stuk": 7, "sj_status": "rood", "sj_past": True, "sj_gesloten": False, "sj_wand_mm": -1.0}
r5 = {"sj_stuk": 5, "sj_status": "rood", "sj_past": False, "sj_gesloten": True, "sj_wand_mm": 0.5}
pen = {"sj_pennen": 4}
stap("rood: groen en oranje geven geen waarschuwing", rood.tekst([g, o_, pen]) == "")
t = rood.tekst([r7, g, r3, o_])
stap("rood: twee stukken met dezelfde reden", t == "Pieces 3 and 7 need attention: not watertight. Fix them or print at your own risk", t)
t = rood.tekst([r5])
stap("rood: een stuk met twee redenen", t == "Piece 5 needs attention: too big and wall 0.5 mm at a hole. Fix it or print at your own risk", t)
t = rood.tekst([r3, r5, r7])
stap("rood: verschillende redenen per nummer", t == "Pieces 3, 5 and 7 need attention: 3 not watertight, "
     "5 too big and wall 0.5 mm at a hole, 7 not watertight. Fix them or print at your own risk", t)

# #511: numbers as build order. A hook (C seen from the front): column up, row across the top, a part hanging
# down at the right. Old order (z, y, x) gave piece 3 to the hanging part, which only touches piece 6.
def prisma(omtrek, rechthoeken, y0, y1):
    """Closed mesh: outline (x, z) extruded along y; caps from rectangles (x0, z0, x1, z1) that tile the outline."""
    pts, tri = [], []
    def p(x, y, z):
        pts.append((x, y, z))
        return len(pts) - 1
    n = len(omtrek)
    for i in range(n):
        (xa, za), (xb, zb) = omtrek[i], omtrek[(i + 1) % n]
        a, b, c, d = p(xa, y0, za), p(xb, y0, zb), p(xb, y1, zb), p(xa, y1, za)
        tri += [(a, b, c), (a, c, d)]
    for x0, z0, x1, z1 in rechthoeken:
        for y in (y0, y1):
            a, b, c, d = p(x0, y, z0), p(x1, y, z0), p(x1, y, z1), p(x0, y, z1)
            tri += [(a, b, c), (a, c, d)]
    return np.array(pts, dtype=float), np.array(tri)


haak_omtrek = [(10, 10), (90, 10), (90, 210), (210, 210), (210, 110), (290, 110), (290, 290), (10, 290)]
haak_pt, haak_tri = prisma(haak_omtrek, [(10, 10, 90, 290), (90, 210, 210, 290), (210, 110, 290, 290)], 10, 90)
haak_grenzen = [[0, 100, 200, 300], [0, 100], [0, 100, 200, 300]]
haak_cellen = {}
for ijk in [(0, 0, 0), (0, 0, 1), (0, 0, 2), (1, 0, 2), (2, 0, 2), (2, 0, 1)]:
    haak_cellen[ijk] = (tuple(haak_grenzen[a][ijk[a]] for a in range(3)), tuple(haak_grenzen[a][ijk[a] + 1] for a in range(3)))
haak_paren = volgorde.buren(haak_pt, haak_tri, haak_cellen, haak_grenzen)
verwacht_paren = {((0, 0, 0), (0, 0, 1)), ((0, 0, 1), (0, 0, 2)), ((0, 0, 2), (1, 0, 2)), ((1, 0, 2), (2, 0, 2)), ((2, 0, 1), (2, 0, 2))}
stap("bouwvolgorde #511: haak heeft precies 5 snijvlakken, (0,0,1) en (2,0,1) raken elkaar niet", haak_paren == verwacht_paren,
     f"{sorted(haak_paren)}")


def elk_past(rij, paren):
    """Every piece from number 2 on shares a cut face with a lower number."""
    nr = {c: i for i, c in enumerate(rij)}
    goed = [any((nr[c] > nr[b]) for p, q in paren for b in ((q,) if p == c else (p,) if q == c else ())) for c in rij[1:]]
    return all(goed), [i + 2 for i, g in enumerate(goed) if not g]


oud = sorted(haak_cellen, key=lambda t: (t[2], t[1], t[0]))
oud_ok, oud_los = elk_past(oud, haak_paren)
stap("bouwvolgorde #511: de oude volgorde had een los nummer (de toets ziet het probleem)", not oud_ok, f"los {oud_los}")
nieuw = volgorde.bouwvolgorde(haak_cellen, haak_paren)
nieuw_ok, nieuw_los = elk_past(nieuw, haak_paren)
stap("bouwvolgorde #511: haak, elk deel vanaf 2 past op een lager nummer", nieuw_ok and len(nieuw) == 6, f"{nieuw} los {nieuw_los}")
stap("bouwvolgorde #511: begint bij het onderste deel, het hangende deel als laatste", nieuw[0] == (0, 0, 0) and nieuw[-1] == (2, 0, 1), f"{nieuw}")

# a block of 3 x 2 x 2 cells, all touching: same rule, and the start stays the lowest (z, y, x)
blok = {(i, j, k): None for i in range(3) for j in range(2) for k in range(2)}
blok_paren = {(p, tuple(p[b] + (1 if b == a else 0) for b in range(3))) for p in blok for a in range(3)
              if tuple(p[b] + (1 if b == a else 0) for b in range(3)) in blok}
blok_rij = volgorde.bouwvolgorde(blok, blok_paren)
stap("bouwvolgorde #511: blok 3x2x2, elk deel vanaf 2 past op een lager nummer, start (0,0,0)",
     elk_past(blok_rij, blok_paren)[0] and blok_rij[0] == (0, 0, 0) and len(blok_rij) == 12, f"{blok_rij}")

# a loose piece (no cut face with the rest) only comes after everything that hangs together
los = dict(haak_cellen)
los[(1, 0, 0)] = None
los_rij = volgorde.bouwvolgorde(los, haak_paren)
stap("bouwvolgorde #511: een los deel komt pas na de rest", los_rij[-1] == (1, 0, 0) and los_rij[:-1] == nieuw, f"{los_rij}")

# #729: parts on beds (MaxRects, lat Print Prep). Random parts: every part inside its bed, 4 mm apart, a part that
# fits no empty bed gets a bed of its own and is named, never left out.
import random  # noqa: E402
random.seed(729)
bed_fout = []
for _t in range(200):
    bxy = (random.uniform(150, 350), random.uniform(150, 350))
    m = [(random.uniform(5, bxy[0] * 0.9), random.uniform(5, bxy[1] * 0.9)) for _ in range(random.randint(1, 15))]
    m.append((max(bxy) + 10, 20))
    pl, nb, tg = bedden.pak(m, bxy)
    rh = []
    for i, (k, x, y, g) in enumerate(pl):
        w, d = (m[i][1], m[i][0]) if g else m[i]
        if i not in tg and not (x >= -1e-9 and y >= -1e-9 and x + w <= bxy[0] + 1e-6 and y + d <= bxy[1] + 1e-6):
            bed_fout.append(("buiten", _t, i))
        rh.append((k, x, y, w, d))
    for i in range(len(rh)):
        for j in range(i):
            a, c = rh[i], rh[j]
            if a[0] == c[0] and not (a[1] + a[3] + 4 - 1e-6 <= c[1] or c[1] + c[3] + 4 - 1e-6 <= a[1]
                                     or a[2] + a[4] + 4 - 1e-6 <= c[2] or c[2] + c[4] + 4 - 1e-6 <= a[2]):
                bed_fout.append(("overlap", _t, i, j))
    if tg != [len(m) - 1] or len(rh) != len(m) or nb != len({r[0] for r in rh}):
        bed_fout.append(("telling", _t, tg, nb))
stap("bedden #729: 200 willekeurige sets, elk stuk binnen zijn bed, 4 mm uit elkaar, te groot apart en genoemd",
     not bed_fout, str(bed_fout[:3]))
pl, nb, tg = bedden.pak([(150, 80)] * 2, (170, 170))
stap("bedden #729: twee stukken 150 x 80 op een A1 mini (170): één bed", nb == 1 and not tg, f"{nb} {pl}")
pl, nb, tg = bedden.pak([(150, 80)] * 3, (170, 170))
stap("bedden #729: drie stukken 150 x 80 op 170: twee bedden", nb == 2 and not tg, f"{nb} {pl}")

# 8. Japanese panel (#901, keuring #910): every Japanese line takes the same values as its English key,
# at the same place and with the same format, so no message crashes or swaps two numbers in Japanese.
import string
vertaal = importlib.import_module("split_joints.vertaal")


def velden(tekst):
    auto, uit = 0, []
    for _l, naam, spec, _c in string.Formatter().parse(tekst):
        if naam is None:
            continue
        if naam == "":
            naam, auto = auto, auto + 1
        uit.append((int(naam), spec))
    return sorted(uit)


slecht = []
for en, ja in vertaal.JA.items():
    try:
        ve = velden(en)
        ja.format(*[1.5] * len(ve))
        if ve != velden(ja):
            slecht.append(en)
    except (ValueError, IndexError, KeyError) as e:
        slecht.append(f"{en}: {e}")
stap(f"Japans #910: alle {len(vertaal.JA)} teksten met dezelfde velden als het Engels", not slecht, str(slecht[:3]))
ja_mag = vertaal.JA["too small for a magnet: the face is {:.1f} mm across, a {} needs {:.1f} mm with {:.1f} mm wall. Glue this joint or pick a smaller magnet"].format(12.0, "10x3", 12.6, 1.2)
stap("Japans #910: magneet te klein, breedte 12.0, nodig 12.6, wand 1.2 op de goede plek",
     "面の幅は 12.0 mm" in ja_mag and "壁 1.2 mm 込みで 12.6 mm" in ja_mag, ja_mag)
ja_een = vertaal.JA[": a {} model in a {} scene"].format("mm", "m")
stap("Japans #910: eenheid, mm-model in een m-scène", ja_een == "（m のシーンに mm のモデル）", ja_een)
# 1.1.20: the inner-boss texts are Japanese too, and the tail that is_info() looks for is only in the boss line
NAAF_EN = ["Thin walls: add inner bosses", " ({} in inner bosses)", "{} pins ({} in inner bosses), {:.2f} mm clearance",
           "{}: thin wall: {} pins in inner bosses",
           "Inner bosses left out: the model with bosses was not watertight ({} bad edges)"]
stap("Japans 1.1.20: binnenblok-teksten vertaald", all(k in vertaal.JA for k in NAAF_EN),
     str([k for k in NAAF_EN if k not in vertaal.JA]))
# 1.1.26: every reason and line of Follow the shape is Japanese too (naad.py needs Blender: read its texts from the file)
import re
naad_py = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "split_joints", "naad.py")).read()
REDENEN = re.findall(r'^(?:GEEN_LUS|OVERHANG|NIET_LOS|BROKKEN) = "(.+)"$', naad_py, re.M)
NAAD_EN = REDENEN + ["Follow the shape", "Reach (mm)", "Show seam", "Seam shown: Cut piece uses it",
                     " (with {:.0f} mm reach: more did not work here)"]
stap("Japans 1.1.26: teksten van Follow the shape vertaald", len(REDENEN) == 4 and all(k in vertaal.JA for k in NAAD_EN),
     str([k for k in NAAD_EN if k not in vertaal.JA]))
staart = vertaal.JA["{}: thin wall: {} pins in inner bosses"].split("{}")[-1]
ander = [en for en, ja in vertaal.JA.items() if staart in ja and en != "{}: thin wall: {} pins in inner bosses"]
stap("Japans 1.1.20: staart van de blokjesregel komt in geen andere regel voor", len(staart) > 4 and not ander,
     repr(staart) + str(ander[:2]))

# #1094: settings file of the free web tool (dortus.com/tools/split/)
web = importlib.import_module("split_joints.web_instellingen")
WEBMAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")
w = web.lees(web.uit_bestand(os.path.join(WEBMAP, "knipper_zwaard_A1.zip")))
stap("web #1094: zip van de knipper gelezen", w.get("printer") == "A1" and w.get("speling") == 0.2 and w.get("maat") == 1030
     and w.get("delen") == 5 and w.get("marge") == 2 and w.get("pen") == 5, str(w))
w = web.lees('{"format": "click_cuts_settings", "printer": "NIEUW", "bed_mm": [300, 250, 200], "clearance_mm": 5}')
stap("web #1094: onbekende printer wordt Custom, speling buiten 0 tot 1 valt weg",
     w.get("printer") == "CUSTOM" and w.get("bed") == (300.0, 250.0, 200.0) and "speling" not in w, str(w))
for tekst in ('{"hello": 1}', "geen json", '{"format": "click_cuts_settings"}', "[1, 2]"):
    try:
        web.lees(tekst)
        stap(f"web #1094: weigert {tekst}", False)
    except ValueError:
        stap(f"web #1094: weigert {tekst}", True)
stap("web #1094: bestandsnaam van de bezoeker staat niet in het json-bestand",
     "example-sword" not in web.uit_bestand(os.path.join(WEBMAP, "knipper_zwaard_A1.zip")))

# #1114: README.txt next to the exported parts
lm = importlib.import_module("split_joints.leesmij")
g = {"model": "Sword", "printer": "Bambu Lab A1", "bed": (256.0, 256.0, 256.0), "materiaal": "PLA", "speling": 0.2,
     "delen": [(1, "piece_01.stl", (210.0, 60.0, 30.0), [2]), (2, "piece_02.stl", (240.0, 50.0, 8.5), [1])],
     "stappen": [[[1], [2]]], "pennen": [(2, 5.0, 12.0, False, "pins_5mm_x2.stl")], "magneten": {}, "labels": True, "samen": ""}
tx = lm.tekst(g)
stap("readme #1114: delen in volgorde met bestand, maat en buur", "Part 1   piece_01.stl  210 x 60 x 30 mm  joins 2" in tx
     and "Part 2   piece_02.stl  240 x 50 x 8.5 mm  joins 1" in tx, tx)
stap("readme #1114: printer, speling, pennen, lijmvolgorde en link met utm_source=readme",
     "Bambu Lab A1 (256 x 256 x 256 mm)" in tx and "0.20 mm on every side of each pin, set for PLA" in tx
     and "2 pins of 5 mm, 12 mm long: pins_5mm_x2.stl" in tx and "  1. part 1 + part 2" in tx
     and "utm_source=readme" in tx, tx)
stap("readme #1114: geen AI, geen belofte dat het klikt of geprint is",
     not any(w in tx.lower() for w in (" ai ", "print tested", "we printed", "clicks")), tx)
g.update(stappen=[], pennen=[], magneten={"6x2": 8}, samen="Sword_parts.3mf",
         delen=[(1, "", (10.0, 10.0, 10.0), []), (2, "", (10.0, 10.0, 10.0), [])], link=lm.LINK_SUPERHIVE)
tx = lm.tekst(g)
stap("readme #1114: magneten, één 3MF, Superhive-link", "8 holes for disc magnets of 6x2 mm (magnets not included)" in tx
     and "one file: Sword_parts.3mf" in tx and "magnet hole" in tx and "superhivemarket.com" in tx
     and "  Part 1   10 x 10 x 10 mm" in tx, tx)
stap("readme keuring #1116 K1: na een eigen snede (geen buren) geen zin over lijmvolgorde", "in these steps" not in tx, tx)
import tempfile
with tempfile.TemporaryDirectory() as tmp:
    eigen = os.path.join(tmp, lm.NAAM)
    open(eigen, "w").write("My own notes\n")
    oud = lm._van_ons(eigen)
    open(eigen, "w").write("Parts of Sword, split to fit your printer\n")
    stap("readme keuring #1116 K2: eigen README.txt van de klant blijft staan, die van ons mag over",
         oud is False and lm._van_ons(eigen) is True and lm._van_ons(os.path.join(tmp, "nee.txt")) is True,
         f"{oud} {lm.NAAM_ANDERS}")

# Clean cuts (schoon.py): the voxel model, the room on the bed and the shift, without Blender
schoon = importlib.import_module("split_joints.schoon")


def samen(*delen):
    """Meshes side by side in one (points, triangles)."""
    ps, fs, n = [], [], 0
    for p_, f_ in delen:
        ps.append(np.asarray(p_, dtype=float))
        fs.append(np.asarray(f_) + n)
        n += len(p_)
    return np.concatenate(ps), np.concatenate(fs)


pk, fk = doos((0, 0, 0), (100, 60, 40))
vx, _lo, hh = schoon.voxels(pk, fk)
stap("schoon: voxels van een doos geven het volume", abs(vx.sum() * hh ** 3 / 240000.0 - 1.0) < 0.05, str(vx.sum() * hh ** 3))
vx, _lo, hh = schoon.voxels(*samen(doos((0, 0, 0), (60, 60, 40)), doos((40, 0, 0), (100, 60, 40))))
stap("schoon: dozen die door elkaar steken tellen als vol", abs(vx.sum() * hh ** 3 / 240000.0 - 1.0) < 0.05, str(vx.sum() * hh ** 3))
halter = samen(doos((0, 0, 0), (160, 100, 100)), doos((150, 40, 40), (180, 60, 60)), doos((170, 0, 0), (250, 100, 100)))
m = schoon.Model(*halter)
stap("schoon: snede door de stang geeft 2 brokken", m.brokken([[165.0], [], []])[0] == 2, str(m.brokken([[165.0], [], []])))
tafel = samen(doos((0, 0, 100), (160, 160, 130)), *(doos((x, y, 0), (x + 30, y + 30, 110)) for x in (0, 130) for y in (0, 130)))
m = schoon.Model(*tafel)
stap("schoon: snede door 4 poten geeft 5 brokken en 4 eilanden", m.brokken([[], [], [50.0]])[0] == 5
     and m.eiland[2][m.laag(2, 50.0)] == 4, f"{m.brokken([[], [], [50.0]])} {m.eiland[2][m.laag(2, 50.0)]}")
bed_mini = (176.0, 176.0, 178.0)
gelijk, beter = plan.maak(halter[0], bed_mini, halter[1]), plan.maak(halter[0], bed_mini, halter[1], True)
stap("schoon: zonder de optie blijft de snede in het midden", gelijk["snedes"] == [(0, 125.0)], str(gelijk["snedes"]))
stap("schoon: met de optie door de dunne stang, en elk deel past", 160 < beter["snedes"][0][1] < 170
     and all(printers.past([b - a for a, b in zip(mn, mx)], bed_mini)
             for _i, mn, mx in plan.cellen(beter["lo"], beter["hi"], beter["snedes"])[0]), str(beter["snedes"]))
lang = plan.maak(*[doos((0, 0, 0), (500, 60, 60))[0], bed_mini, doos((0, 0, 0), (500, 60, 60))[1]], True)
stap("schoon: een rechte balk houdt gelijke stukken (niets te winnen)",
     [round(p, 3) for _a, p in lang["snedes"]] == [166.667, 333.333], str(lang["snedes"]))
buis = ring(60.0, 58.0, 300.0)
stap("schoon: een wand van 2 mm is te dun om te beoordelen, dus niet schuiven", schoon.fijnheid(*buis) is None
     and schoon.verschuif(*buis, plan.maak(buis[0], bed_mini, buis[1]), bed_mini) is None)
stap("schoon: ruimte kiest eerst de stand van het model zelf", schoon.ruimte((100.0, 100.0, 100.0), (2, 1, 1), (180.0, 200.0, 250.0))
     == (200.0, 180.0, 250.0), str(schoon.ruimte((100.0, 100.0, 100.0), (2, 1, 1), (180.0, 200.0, 250.0))))

# Out of the head (hoofd.py, 29 dec 2026): a cut through a face is what a buyer sees first
hoofd = importlib.import_module("split_joints.hoofd")
pop = samen(doos((110, 0, 0), (190, 60, 200)), doos((135, 15, 190), (165, 45, 215)), doos((120, 0, 210), (180, 60, 270)),
            doos((0, 20, 160), (115, 40, 180)), doos((185, 20, 160), (300, 40, 180)))
h = hoofd.zoek(*pop)
stap("hoofd: gevonden boven de nek", h is not None and abs(h[0][0] - 120) < 8 and abs(h[1][0] - 180) < 8 and 195 < h[0][2] < 222,
     str(h))
for naam_, vorm in (("doos", doos((0, 0, 0), (100, 60, 300))), ("buis", ring(60.0, 40.0, 300.0)), ("halter", halter), ("tafel", tafel)):
    stap(f"hoofd: een {naam_} heeft er geen", hoofd.zoek(*vorm) is None, str(hoofd.zoek(*vorm)))
stap("hoofd: ernaast en door de nek mag, een plak van de zijkant of de bovenkant niet", hoofd.raakt(h, 0, 150.0)
     and hoofd.raakt(h, 0, 178.0) and hoofd.raakt(h, 2, 265.0) and not hoofd.raakt(h, 0, 115.0)
     and not hoofd.raakt(h, 2, 205.0) and not hoofd.raakt(None, 0, 150.0))
stap("hoofd: een dunne schil heeft er geen", hoofd.zoek(*ring(100.0, 98.0, 300.0)) is None)
bed_x = (176.0, 176.0, 290.0)
recht, om = plan.maak(pop[0], bed_x, pop[1]), plan.maak(pop[0], bed_x, pop[1], om_hoofd=True)
stap("hoofd: gelijke sneden gaan erdoor, met de regel ernaast, en elk deel past",
     any(hoofd.raakt(h, a, c) for a, c in recht["snedes"]) and not any(hoofd.raakt(h, a, c) for a, c in om["snedes"])
     and all(printers.past([b - a for a, b in zip(mn, mx)], bed_x)
             for _i, mn, mx in plan.cellen(om["lo"], om["hi"], om["snedes"])[0]), f"{recht['snedes']} {om['snedes']}")
krap = (151.0, 151.0, 290.0)  # half the width of the figure: one cut can only go through the middle
om = plan.maak(pop[0], krap, pop[1], om_hoofd=True)
stap("hoofd: past er geen snede naast, dan een snede meer", not any(hoofd.raakt(h, a, c) for a, c in om["snedes"])
     and len(om["snedes"]) > 1, str(om["snedes"]))


class Lijmt:
    """Stands in for verbindt.Verbindt: only a cut through the middle holds pins, every other one leaves five joints to glue."""
    geteld = 0

    def vlak(self, grenzen, as_, t):
        return self.vlakken(grenzen, as_, t, 4, 1) if as_ != 0 or abs(grenzen[0][t - 1] - 150.0) <= 1.0 else \
            self.vlakken(grenzen, as_, t, 0, 5)

    def vlakken(self, grenzen, as_, t, n, aantal=1):
        """The same faces as verbindt.Verbindt.vlak gives: area, connectors, cells and places (as high as the arms)."""
        plek = [150.0, 30.0, 170.0]
        plek[as_] = grenzen[as_][t - 1]
        return [(400.0, n, None, [tuple(plek)] * n)] * aantal

    def prijs_vlak(self, vlakken):
        return float(sum(1 for _opp, n, *_ in vlakken if n == 0))

    def aantal(self, grenzen):
        alle = [x for a in range(3) for t in range(1, len(grenzen[a]) + 1) for x in self.vlak(grenzen, a, t)]
        return sum(x[1] for x in alle), sum(1 for x in alle if x[1] == 0)


for bed_ in (bed_x, krap):
    om = plan.maak(pop[0], bed_, pop[1], om_hoofd=True, teller=Lijmt())
    stap("hoofd: ernaast geeft veel lijmnaden, dan blijft de snede staan", om["snedes"] == [(0, 150.0)], str(om["snedes"]))


class Arm(Lijmt):
    """A cut through an arm holds no pin; a cut at the waist only does below 100 mm."""
    def vlak(self, grenzen, as_, t):
        if as_ == 0:
            return self.vlakken(grenzen, as_, t, 4 if abs(grenzen[0][t - 1] - 150.0) < 40.0 else 0)
        return self.vlakken(grenzen, as_, t, 4 if grenzen[2][t - 1] < 100.0 else 0)


class Nooit(Arm):
    """No pin anywhere but through the middle, and every joint to glue is free: the hard rule and W_GEEN keep the cut there."""
    def vlak(self, grenzen, as_, t):
        # the place is always there, so no part counts as loose: that rule must not do the work of this one
        n = 4 if as_ == 0 and abs(grenzen[0][t - 1] - 150.0) < 25.0 else 0
        return [(opp, n, cel, plek) for opp, _n, cel, plek in self.vlakken(grenzen, as_, t, 1)]

    def prijs_vlak(self, vlakken):
        return -3.0


laag = (176.0, 176.0, 200.0)
om = plan.maak(pop[0], laag, pop[1], om_hoofd=True, teller=Arm())
stap("hoofd: naast het hoofd past geen pen, dan schuift de andere snede naar een plek met pennen",
     not any(hoofd.raakt(h, a, c) for a, c in om["snedes"]) and any(a == 2 and c < 100.0 for a, c in om["snedes"]), str(om["snedes"]))
ruim = (230.0, 230.0, 290.0)  # room for one cut beside the head: one cut without a pin is allowed, a model without any is not
om = plan.maak(pop[0], ruim, pop[1], om_hoofd=True, teller=Nooit())
stap("hoofd: nooit van pennen naar helemaal geen pennen", Nooit().aantal([[c for a, c in om["snedes"] if a == x] for x in range(3)])[0] > 0,
     str(om["snedes"]))


class Taille(Nooit):
    """Pins at the waist always, beside the head never, and glue is free: only the rule for cuts without a pin counts."""
    def vlak(self, grenzen, as_, t):
        return self.vlakken(grenzen, as_, t, 4 if as_ == 2 or abs(grenzen[0][t - 1] - 150.0) < 25.0 else 0)


om = plan.maak(pop[0], (151.0, 151.0, 200.0), pop[1], om_hoofd=True, teller=Taille())
stap("hoofd: twee sneden zonder pen erbij is te veel, dan blijft de snede staan", any(a == 0 and c == 150.0 for a, c in om["snedes"]),
     str(om["snedes"]))
kapot = []
om = plan.maak(pop[0], ruim, pop[1], om_hoofd=True, proef=lambda g: kapot.append(g) or len(kapot), slechter=lambda a, b: a == 2)
stap("hoofd: valt de proefsnede tegen, dan het volgende plan", len(kapot) == 3 and [c for a, c in om["snedes"] if a == 0] == kapot[2][0]
     and kapot[1][0] != kapot[2][0], str(kapot))
om = plan.maak(pop[0], ruim, pop[1], om_hoofd=True, proef=lambda g: g, slechter=lambda a, b: True)
stap("hoofd: vallen alle proefsneden tegen, dan het oude plan", om["snedes"] == [(0, 150.0)], str(om["snedes"]))
m = schoon.Model(*pop)
stap("hoofd: een stuk zonder pen wordt geteld", (m.zonder([[100.0, 200.0], [], []], [(0, (100.0, 30.0, 170.0))], False),
     m.zonder([[100.0, 200.0], [], []], [(0, (100.0, 30.0, 170.0)), (0, (200.0, 30.0, 170.0))], False)) == (1, 0),
     str(m.zonder([[100.0, 200.0], [], []], [(0, (100.0, 30.0, 170.0))], False)))
klein = plan.maak(pop[0], (40.0, 40.0, 40.0), pop[1], om_hoofd=True)
stap("hoofd: groter dan het bed, dan toch een plan", bool(klein) and klein.get("stukken", 0) > 8 and klein.get("fout") is None, str(klein)[:80])


def klaring_punten(us, vs, binnen):
    """The distances of 1.1.21 as they were first written: every inside point against every outside grid point."""
    hu, hv = us[1] - us[0], vs[1] - vs[0]
    pad = np.pad(binnen, 1)
    ri, rj = np.nonzero(~pad)
    ru, rv = us[0] + (rj - 1) * hu, vs[0] + (ri - 1) * hv
    uit = np.zeros(binnen.shape)
    for i, j in zip(*np.nonzero(binnen)):
        du, dv = us[j] - ru, vs[i] - rv
        uit[i, j] = max(np.sqrt((du * du + dv * dv).min()) - 0.5 * max(hu, hv), 0.0)
    return uit


dobbel, anders = np.random.default_rng(1126), 0
for k in range(60):
    us, vs = (dobbel.uniform(-300, 300) + np.arange(dobbel.integers(2, 30)) * dobbel.uniform(0.3, 1.5) for _ in range(2))
    binnen = dobbel.random((len(vs), len(us))) < (0.97 if k % 2 else 0.6)
    anders += not np.array_equal(doorsnede.klaring_1121(us, vs, binnen), klaring_punten(us, vs, binnen))
stap("klaring_1121: tot op het laatste cijfer als in 1.1.21", anders == 0, f"{anders} van 60 anders")

# 31 dec 2026: glue steps. Every step is checked on its own: all joints between the two halves lie on one axis and point the
# same way, and at the end everything that touches is one
def stappen_goed(delen, randen, stappen):
    los = {frozenset([k]) for k in delen}
    for a, b in stappen:
        a, b = frozenset(a), frozenset(b)
        if a not in los or b not in los:
            return "helft bestaat niet"
        kant = {(x, p in a) for p, q, x in randen if (p in a and q in b) or (p in b and q in a)}
        if len(kant) != 1:
            return f"{sorted(a)} op {sorted(b)}: {kant}"
        los = los - {a, b} | {a | b}
    return "nog los" if any(not any(p in g and q in g for g in los) for p, q, _x in randen) else ""


vier = [(1, 2, 0), (1, 3, 2), (2, 4, 2), (3, 4, 0)]
stap("lijmstappen: 2 x 2 op nummer kan niet", stappen_goed(range(1, 5), vier, [([1], [2]), ([1, 2], [3]), ([1, 2, 3], [4])]) != "")
st = volgorde.lijmstappen(range(1, 5), vier)
stap("lijmstappen: 2 x 2 in drie stappen", len(st) == 3 and not stappen_goed(range(1, 5), vier, st), str(st))
stap("lijmstappen: een ring die elkaar vasthoudt geeft geen volgorde", volgorde.lijmstappen([1, 2, 3], [(1, 2, 0), (2, 3, 0), (3, 1, 0)]) is None)
dak = [(1, 2, 2), (2, 3, 2), (1, 4, 2)]  # foot, column, roof on the column, post on the foot that ends right under the roof
st = volgorde.lijmstappen(range(1, 5), dak, [(4, 3, 2)])
stap("lijmstappen: de paal gaat erin voor het dak erop gaat", ([1, 2, 4], [3]) in [(sorted(a), sorted(b)) for a, b in st], str(st))
stap("lijmstappen: een deel dat aan twee kanten klem zit geeft geen volgorde",
     volgorde.lijmstappen([1, 2, 3], [(1, 2, 2), (2, 3, 2)], [(3, 1, 2)]) is None)
st = volgorde.lijmstappen(range(1, 5), vier)
na = volgorde.na_vrije_snede(st, 3, 5)
stap("lijmstappen: na een eigen snede eerst die twee delen", na[0] == ([3], [5]) and all((3 in h) == (5 in h) for s_ in na[1:] for h in s_), str(na))
toeval, mis = random.Random(3112), []
for k in range(300):
    maat3 = [toeval.randint(1, 4) for _ in range(3)]
    cel = [c for c in ((x, y, z) for x in range(maat3[0]) for y in range(maat3[1]) for z in range(maat3[2])) if toeval.random() < 0.8]
    nr = {c: i + 1 for i, c in enumerate(toeval.sample(cel, len(cel)))}
    rnd = [(nr[c], nr[d], a) for c in cel for a in range(3) for d in [tuple(v + (i == a) for i, v in enumerate(c))] if d in nr]
    st = volgorde.lijmstappen(nr.values(), rnd)
    fout_ = "geen volgorde" if st is None else stappen_goed(nr.values(), rnd, st)
    if fout_:
        mis.append((k, fout_))
stap("lijmstappen: 300 willekeurige verdelingen, elke stap een rechte beweging", not mis, str(mis[:3]))

vt = sys.modules.get("split_joints.vertaal") or importlib.import_module("split_joints.vertaal")
for sjabloon, w, goed in (("{} pins, {:.2f} mm clearance", (1, 0.2), "1 pin, 0.20 mm clearance"),
                          ("{} pins, {:.2f} mm clearance", (12, 1.0), "12 pins, 1.00 mm clearance"),
                          ("{} pins ({} in inner bosses), {:.2f} mm clearance", (1, 1, 0.2), "1 pin (1 in an inner boss), 0.20 mm clearance"),
                          ("{}: thin wall: {} pins in inner bosses", ("Cut 1-2", 1), "Cut 1-2: thin wall: 1 pin in an inner boss"),
                          ("{} pieces, {} cuts. Move a cut with G if you like.", (2, 1), "2 pieces, 1 cut. Move a cut with G if you like."),
                          ("{} pieces, holes for {} magnets of {} mm", (2, 1, "6x2"), "2 pieces, holes for 1 magnet of 6x2 mm"),
                          ("{} D-pins of {:g} mm, {:g} mm long (flat side, one way)", (1, 5.0, 12.0), "1 D-pin of 5 mm, 12 mm long (flat side, one way)"),
                          ("{} {} files in {}", (1, "STL", "x"), "1 STL file in x"), ("{} cells, {} fit the bed", (2, 1), "2 cells, 1 fits the bed"),
                          ("{} parts, {} need attention", (3, 1), "3 parts, 1 needs attention"), ("{} notes in the panel", (1,), "1 note in the panel"),
                          ("Cut {}-{} is curved: these parts can't lie flat", (1, 2), "Cut 1-2 is curved: these parts can't lie flat"),
                          (" Only {} is planned: {} other selected objects are not part of it", ("A", 1), " Only A is planned: 1 other selected object is not part of it")):
    stap(f"enkelvoud: {goed[:40]}", vt.t(sjabloon, *w) == goed, vt.t(sjabloon, *w))

print(f"[sj-logica] KLAAR {len(fouten)} FOUT {fouten}")
sys.exit(1 if fouten else 0)
