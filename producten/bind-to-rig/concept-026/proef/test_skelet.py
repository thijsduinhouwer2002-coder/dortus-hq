"""E47: buigen de houdingen het echte gewricht? Zonder Blender, met nagemaakte skeletten waarvan de plek van elleboog, knie en pols vastligt.
  python -B -X utf8 test_skelet.py [ook figuren]
Soorten: gewone namen, Mixamo, VRM, genummerd met een bot per ledemaat, Rigify (2 en 5 stukken, met ORG-stuurbotten), CloudRig-achtig (namen
nagedaan, GOK), stukken met "twist" in de naam. Met "ook figuren": op elk figuur van de HP moet precies hetzelfde uitkomen als in 0.2.5, en
het echte Rigify-mensskelet uit de map van Blender 5.3 moet kloppen. Laatste regel: SKELET GOED of FOUT."""
import glob
import os
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
BTR = os.path.abspath(os.path.join(HIER, "..", ".."))
sys.path.insert(0, os.path.join(BTR, "concept-030", "proef"))
import nepblender as nb  # noqa: E402
sys.path.insert(0, os.path.abspath(os.path.join(HIER, "..")))
from click_bind import drie, posecontrole as pc, skelet  # noqa: E402

assert "concept-026" in os.path.abspath(drie.__file__)
fout = []


def proef(naam, goed, extra=""):
    print("GOED" if goed else "FOUT", naam, extra, flush=True)
    if not goed:
        fout.append(naam)


# kop van elk gewricht; armen recht (T-houding), benen bijna recht
ARM = {"schouder": (.02, 0, 1.5), "boven": (.18, 0, 1.5), "onder": (.46, 0, 1.5), "hand": (.72, 0, 1.5), "eind": (.8, 0, 1.5)}
BEEN = {"boven": (.1, 0, .95), "onder": (.1, 0, .52), "hand": (.1, 0, .1), "eind": (.1, -.12, .03), "teen": (.1, -.2, .03)}
STAM = [("heup", (0, 0, 1), (0, 0, 1.15)), ("rug", (0, 0, 1.15), (0, 0, 1.45)), ("hoofd", (0, 0, 1.55), (0, 0, 1.8))]


def bouw(namen, stukken=1, stuur=False, nummer=None, vinger="Vinger{i}.{s}"):
    """namen: functie (soort, kant) -> naam. stuur: elk vervormbot hangt aan een ORG-bot zonder Deform, armen en benen vormen een rij zoals bij Rigify."""
    B = []  # naam, ouder, kop, staart, deform
    nr = {}

    def zet(n, ouder, k, s, deform=True):
        nr[n] = len(B)
        B.append((n, nr[ouder] if ouder else -1, k, s, deform))
        return n
    vorig = zet("root", None, (0, 0, 0), (0, .3, 0), False) if stuur else None
    org, top = {}, {}
    for i, (soort, k, s) in enumerate(STAM):
        n = namen(soort, "")
        if stuur:
            vorig = zet("ORG-" + soort, vorig, k, s, False)
            org[soort] = vorig
            zet(n, vorig, k, s)
        else:
            vorig = zet(n, vorig, k, s)
        top[soort] = n
    for kant, x in (("L", 1), ("R", -1)):
        spiegel = lambda p: (p[0] * x, p[1], p[2])  # noqa: E731
        for lid_, bron, aan in (("arm", ARM, "rug"), ("been", BEEN, "heup")):
            rij = [("schouder", "boven")] if "schouder" in bron else []
            rij += [("boven", "onder"), ("onder", "hand"), ("hand", "eind")] + ([("eind", "teen")] if "teen" in bron else [])
            o_org, o_def = org.get(aan), top[aan]
            for a, b in rij:
                n, delen = namen(lid_ + "_" + a, kant), stukken if a in ("boven", "onder") else 1
                k, s = np.array(spiegel(bron[a])), np.array(spiegel(bron[b]))
                if stuur:
                    o_org = zet(f"ORG-{lid_}_{a}.{kant}", o_org, tuple(k), tuple(s), False)
                    if a in ("schouder", "boven"):
                        o_def = B[nr[o_org]][1] and [q for q in nr if nr[q] == B[nr[o_org]][1]][0]  # begin van een rij: aan het ORG-bot erboven
                    if a == "schouder":
                        zet(n, o_org, tuple(k), tuple(s))
                        continue
                for i in range(delen):
                    m = n if delen == 1 else (nummer or (lambda q, i: q + (f".{i:03d}" if i else "")))(n, i)
                    o_def = zet(m, o_def, tuple(k + (s - k) * i / delen), tuple(k + (s - k) * (i + 1) / delen))
                if a == "hand" and lid_ == "arm":
                    for i in range(3):
                        p, q = s + [0, .02 * (i - 1), 0], s + [.04 * x, .02 * (i - 1), 0]
                        v = zet(vinger.format(i=i, s=kant), o_org if stuur else o_def, tuple(p), tuple(q))
                        zet(vinger.format(i=i, s=kant) + "b", v, tuple(q), tuple(q + [.03 * x, 0, 0]))
    a = nb.rig([b[0] for b in B], [b[1] for b in B], np.array([b[2] for b in B], float), np.array([b[3] for b in B], float))
    for x, b in zip(a.data.bones, B):
        x.use_deform = b[4]
    return a


def kijk(naam, a, arm_=ARM, been=BEEN, vingers=True):
    botten = [b.name for b in a.data.bones if b.use_deform]
    v = skelet.beweegt_als(a)
    led = pc.ledematen(v, botten, 1.8, gedeeld=True)
    plek = lambda b: np.array(b.head_local[:])  # noqa: E731
    f = []
    led["arm"] = [(s, kt) for (s, _), kt in zip(led["arm"], skelet.voorbij_schouder([kt for _s, kt in led["arm"]], lambda b: pc._hand(b, botten), 1.8, v.matrix_world))]
    for soort, bron in (("arm", arm_), ("been", been)):
        if [s for s, _ in led[soort]] != [-1, 1]:
            f.append(f"{soort}: kanten {[s for s, _ in led[soort]]}")
        for s, kt in led[soort]:
            derde = kt[2] if len(kt) > 2 else pc._hand(kt[1], botten) if soort == "arm" else None
            for g, b in (("boven", kt[0]), ("onder", kt[1])) + ((("hand", derde),) if derde is not None else ()):
                waar = np.array(bron[g]) * [s, 1, 1]
                if np.linalg.norm(plek(b) - waar) > 1e-3:
                    f.append(f"{soort} {g}: {b.name} op {plek(b).round(2).tolist()}, hoort {waar.tolist()}")
            if soort == "arm" and derde is None:
                f.append("geen hand")
    hs = drie.houdingen(a, botten, 1.8)
    if [h[0] for h in hs] != ["arms forward", "legs apart"]:
        f.append(f"houdingen {[h[0] for h in hs]}")
    elif vingers:  # de vingers gaan met de hand mee, ook als ze aan een stuurbot hangen
        M = dict(zip(botten, pc._bot_matrices(v, botten, hs[0][1])))
        h = [kt[2] if len(kt) > 2 else pc._hand(kt[1], botten) for _s, kt in led["arm"]]
        for x in h:
            kant = np.sign(plek(x)[0])
            for b in a.data.bones:
                if b.name in M and plek(b)[0] * kant > .74 and np.abs(M[b.name] - M[x.name]).max() > 1e-6:
                    f.append(f"{b.name} blijft achter bij {x.name}")
    proef(naam, not f, "; ".join(f[:4]) or [[b.name for b in kt] for _s, kt in led["arm"][1:] + led["been"][1:]])
    return led


GEWOON = {"arm_schouder": "Shoulder", "arm_boven": "UpperArm", "arm_onder": "LowerArm", "arm_hand": "Hand", "been_boven": "Thigh", "been_onder": "Shin",
          "been_hand": "Foot", "been_eind": "Toe", "heup": "Hips", "rug": "Spine", "hoofd": "Head"}
gewoon = lambda n, k: GEWOON[n] + ("." + k if k else "")  # noqa: E731
RIG = {"arm_schouder": "shoulder", "arm_boven": "upper_arm", "arm_onder": "forearm", "arm_hand": "hand", "been_boven": "thigh", "been_onder": "shin",
       "been_hand": "foot", "been_eind": "toe", "heup": "spine", "rug": "spine.001", "hoofd": "spine.006"}
rigify = lambda n, k: "DEF-" + RIG[n] + ("." + k if k else "")  # noqa: E731
VRM = {"arm_schouder": "Shoulder", "arm_boven": "UpperArm", "arm_onder": "LowerArm", "arm_hand": "Hand", "been_boven": "UpperLeg", "been_onder": "LowerLeg",
       "been_hand": "Foot", "been_eind": "ToeBase", "heup": "Hips", "rug": "Spine", "hoofd": "Head"}
MIX = {"arm_schouder": "Shoulder", "arm_boven": "Arm", "arm_onder": "ForeArm", "arm_hand": "Hand", "been_boven": "UpLeg", "been_onder": "Leg",
       "been_hand": "Foot", "been_eind": "ToeBase", "heup": "Hips", "rug": "Spine", "hoofd": "Head"}
KANT = {"L": "Left", "R": "Right", "": ""}
kijk("gewone namen", bouw(gewoon))
kijk("Mixamo-namen", bouw(lambda n, k: "mixamorig1:" + KANT[k] + MIX[n]))
kijk("VRM-namen", bouw(lambda n, k: f"J_Bip_{k or 'C'}_" + VRM[n]))
NR = {"schouder": 0, "boven": 1, "onder": 2, "hand": 3, "eind": 4}
genummerd = lambda n, k: (n.split("_")[0] + "_joint_" + k + f"_{NR[n.split('_')[1]]}") if k else GEWOON[n]  # noqa: E731
kijk("genummerd, een bot per ledemaat en alles op een rechte lijn", bouw(genummerd))
kijk("Rigify, twee stukken", bouw(rigify, 2, True))
kijk("Rigify, vijf stukken (korter dan 6% van de hoogte)", bouw(rigify, 5, True))
kijk("Rigify, armen los van stuurbotten geexporteerd", bouw(rigify, 2, False))
nummers = lambda q, i: q.replace(".L", f"{i + 1}.L").replace(".R", f"{i + 1}.R")  # noqa: E731
kijk("CloudRig-achtig, cijfer voor de kant", bouw(lambda n, k: "DEF-" + GEWOON[n] + ("." + k if k else ""), 2, True, nummers))
kijk("CloudRig-achtig, drie stukken", bouw(lambda n, k: "DEF-" + GEWOON[n] + ("." + k if k else ""), 3, True, nummers))
kijk("stukken met twist in de naam", bouw(gewoon, 2, False, lambda q, i: q if not i else q.replace(".", "_twist.")))
kijk("VRM-namen met een tweede stuk", bouw(lambda n, k: f"J_Bip_{k or 'C'}_" + VRM[n], 2, False, lambda q, i: q + (f"_{i:02d}" if i else "")))

# een bot per ledemaat: precies de uitkomst van 0.2.5
oud = {}
exec(compile(open(os.path.join(BTR, "concept-025", "click_bind", "posecontrole.py"), encoding="utf-8").read().replace("from .", "from click_bind."), "025", "exec"), oud)


def gelijk(naam, a, H, W=None, objs=None):
    botten = [b.name for b in a.data.bones if b.use_deform]
    x, y = oud["ledematen"](a, botten, H), pc.ledematen(skelet.beweegt_als(a), botten, H, gedeeld=True)
    n = lambda led: {k: [(s, [b.name for b in kt]) for s, kt in v] for k, v in led.items()}  # noqa: E731
    goed, extra = n(x) == n(y) and skelet.beweegt_als(a) is a, "" if n(x) == n(y) else f"{n(x)} werd {n(y)}"
    if goed and W is not None:
        goed = oud["controle"](objs, W, a, botten, H) == pc.controle(objs, W, a, botten, H)
        extra = "waarschuwingen en rek ook gelijk"
    proef(f"{naam}: zelfde als 0.2.5", goed, extra)


for naam, a in (("gewone namen", bouw(gewoon)), ("Mixamo", bouw(lambda n, k: "mixamorig:" + KANT[k] + MIX[n])), ("VRM", bouw(lambda n, k: f"J_Bip_{k or 'C'}_" + VRM[n])), ("genummerd", bouw(genummerd))):
    gelijk(naam, a, 1.8)
if len(sys.argv) > 1:
    import glb_lezen  # noqa: E402
    U = os.path.abspath(os.path.join(BTR, "..", "..", "..", "dortus-uitgaven"))
    n = 0
    for pad in sorted(glob.glob(U + "/click-bind-modellen/*.glb") + glob.glob(U + "/click-bind-modellen/mix/*.glb") + glob.glob(U + "/e19-vroid-2412/vrm/*.vrm")):
        try:
            d = glb_lezen.laden(pad)
        except Exception as e:  # noqa: BLE001
            print("NIET GELEZEN", os.path.basename(pad), type(e).__name__, str(e)[:80])
            continue
        a, H = nb.rig(d["namen"], d["ouder"], d["kop"], d["staart"]), float(np.ptp(d["P"][:, 2]))
        P, T = d["P"], d["T"]
        klein = len(P) < 9000
        bt = [b.name for b in a.data.bones]
        kts = skelet.voorbij_schouder([kt for _s, kt in pc.ledematen(a, bt, H, gedeeld=True)["arm"]], lambda b: pc._hand(b, bt), H, a.matrix_world)
        if kts and any(x in " ".join(bt) for x in ("J_Bip", "mixamorig")):  # namen zeggen hier wat het echte gewricht is
            na = [b.name for b in kts[0]]
            proef(os.path.basename(pad) + ": keuzehouding buigt bovenarm en elleboog", re.search("UpperArm$|LeftArm$|RightArm$", na[0]) and re.search("LowerArm$|ForeArm$", na[1]), na)
        elif kts:
            print("    armen", [b.name for b in kts[0]])
        gelijk(os.path.basename(pad), a, H, [d["W"]] if klein else None, [nb.mesh("m", P, T)] if klein else None)
        n += 1
        del d, P, T, a
    proef("genoeg echte figuren gelezen", n >= 15, n)
    bron = "C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/5.3/scripts/addons_core/rigify/metarigs/human.py"
    m = {}
    for blok in re.split(r"bone = arm\.edit_bones\.new\(", open(bron, encoding="utf-8").read())[1:]:
        g = lambda k: np.array([float(x) for x in re.search(k + r" = ([-\d., ]+)", blok)[1].split(",")])  # noqa: E731
        o = re.search(r"bone\.parent = arm\.edit_bones\[bones\['([^']+)'\]\]", blok)
        m[re.match(r"'([^']+)'", blok)[1]] = g("bone.head"), g("bone.tail"), o and o[1]
    B, nr = [], {}

    def zet(naam, o, k, s, deform):  # opzet van de DEF-botten volgens limb_rigs.py, zoals E50 hem nadeed
        nr[naam] = len(B)
        B.append((naam, nr[o] if o else -1, k, s, deform))
        return naam
    zet("root", None, np.zeros(3), np.array([0, 1., 0]), False)
    for naam, (k, s, o) in m.items():
        zet("ORG-" + naam, "ORG-" + o if o else "root", k, s, False)
    for s in "LR":
        for keten in (("upper_arm", "forearm", "hand"), ("thigh", "shin", "foot", "toe")):
            o = "ORG-" + m[f"{keten[0]}.{s}"][2]
            for x in keten:
                k, e, _ = m[f"{x}.{s}"]
                for i in range(2 if x in ("upper_arm", "forearm", "thigh", "shin") else 1):
                    q = 2 if x in ("upper_arm", "forearm", "thigh", "shin") else 1
                    o = zet(f"DEF-{x}.{s}" + (".001" if i else ""), o, k + (e - k) * i / q, k + (e - k) * (i + 1) / q, True)
    for naam, (k, s, o) in m.items():
        if "DEF-" + naam not in nr and not naam.startswith(("face", "eye", "heel")):
            zet("DEF-" + naam, "ORG-" + naam, k, s, True)
    a = nb.rig([b[0] for b in B], [b[1] for b in B], np.stack([b[2] for b in B]), np.stack([b[3] for b in B]))
    for x, b in zip(a.data.bones, B):
        x.use_deform = b[4]
    v = skelet.beweegt_als(a)
    led = pc.ledematen(v, [b.name for b in a.data.bones if b.use_deform], 1.9, gedeeld=True)
    n = {k: [[b.name for b in kt] for _s, kt in x] for k, x in led.items()}
    proef("echt Rigify-mensskelet uit Blender 5.3", sorted(n["arm"]) == [[f"DEF-{x}.{s}" for x in ("upper_arm", "forearm", "hand")] for s in "LR"]
          and sorted(n["been"]) == [[f"DEF-{x}.{s}" for x in ("thigh", "shin", "foot")] for s in "LR"], n)
    f = {b.name for kt in led["arm"][:1] for b in kt[1][2].children_recursive}
    proef("Rigify: vingers hangen onder de hand", sum("f_" in x or "thumb" in x for x in f) == 15, len(f))
print("SKELET", "FOUT: " + "; ".join(fout) if fout else "GOED")
sys.exit(bool(fout))
