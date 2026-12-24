"""Bundelt de ruwe uitkomsten van 0.3 met die van de eerdere rondes en telt. Geen Blender nodig.
  python3 -B tel.py <map met uitslagen van draai_030.py>   maakt uitkomsten.json opnieuw
  python3 -B tel.py                                        telt alleen"""
import json
import os
import sys
from collections import Counter

HIER = os.path.dirname(os.path.abspath(__file__))
PROEF = os.path.dirname(HIER)
sys.path.insert(0, os.path.join(PROEF, "surface-heat-2312"))
import maat  # noqa: E402

RONDES = (("surface-heat-2312", "figuren.json"), ("examen-025-2312", "figuren3.json"), ("laatste-ronde-2412", "figuren4.json"))
NAMEN = {"automatisch": "automatic_weights", "splitsen": "losse_delen", "voxelkopie": "voxelkopie", "surface_heat": "surface_heat"}
UIT = os.path.join(HIER, "uitkomsten.json")


def lees(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def bundel(nieuw):
    rijen = []
    for ronde, lijst in RONDES:
        for f in lees(os.path.join(PROEF, ronde, lijst)):
            oud, n = (lees(p) for p in (os.path.join(PROEF, ronde, "uitslag", f["id"] + ".json"), os.path.join(nieuw, f["id"] + ".json")))
            r = {b: dict(oud["routes"][a]) for a, b in NAMEN.items()}
            r["click_bind_024"] = dict(oud["routes"].get("click_bind_024") or oud["routes"]["click_bind"])
            r["click_bind_030"] = dict(n["routes"]["click_bind"])
            for x in r.values():
                x["bruikbaar"], x["mislukt"] = maat.bruikbaar(x), maat.mislukt(x)
            rijen.append({"id": f["id"], "ronde": ronde, "soort": f.get("soort"), "maker": f.get("maker"), "licentie": f.get("licentie"), "bron": f.get("bron"),
                          **{k: n.get(k) for k in ("punten", "meshes", "botten", "hoogte", "code", "status")},
                          "automatic_weights_nu": n["routes"]["automatisch"], "methodes": r})
    with open(UIT, "w", encoding="utf-8") as g:
        json.dump(rijen, g, indent=1, ensure_ascii=False)


def kies(m, ks):
    c = [k for k in ks if not m[k]["mislukt"]]
    return min(c, key=lambda k: m[k]["rek_max_pct"]) if c else None


def main():
    if len(sys.argv) > 1:
        bundel(sys.argv[1])
    R = lees(UIT)
    M = [(x["id"], x["methodes"]) for x in R]
    alle = list(M[0][1])
    print(len(R), "figuren. Bruikbaar:", {k: sum(m[k]["bruikbaar"] for _, m in M) for k in alle})
    nieuw = "click_bind_030"
    print("\nPosecontrole van 0.3 (waarschuwt / figuren). Winst en verlies volgens maat.vergelijk")
    for b in ("surface_heat", "voxelkopie", "automatic_weights", "click_bind_024"):
        t = Counter((maat.vergelijk(m[nieuw], m[b]), bool(m[nieuw]["pose_waarschuwingen"])) for _, m in M)
        print(f"  tegen {b:18}", {n: f"{t[v, True]} van {t[v, True] + t[v, False]}" for v, n in ((1, "winst"), (0, "gelijk"), (-1, "verlies"))})
    for k in (nieuw, "click_bind_024"):
        if any("pose_waarschuwingen" not in m[k] for _, m in M):
            print("  ", k, "niet overal een posecontrole:", sum("pose_waarschuwingen" not in m[k] for _, m in M))
        t = Counter((m[k]["bruikbaar"], bool(m[k].get("pose_waarschuwingen"))) for _, m in M)
        print(f"  {k}: waarschuwt bij niet bruikbaar {t[False, True]} van {t[False, True] + t[False, False]}, bij bruikbaar {t[True, True]} van {t[True, True] + t[True, False]}")
    print("   posecontrole zelf mislukt:", [i for i, m in M if m[nieuw].get("pose_fout")])
    print("\nKeuze op de kleinste rek_max_pct (niet mislukt), achteraf op dezelfde 98")
    for ks in ((nieuw,), ("click_bind_024", "voxelkopie", "losse_delen"), (nieuw, "voxelkopie"), (nieuw, "voxelkopie", "losse_delen"),
               (nieuw, "click_bind_024", "voxelkopie", "losse_delen"), (nieuw, "voxelkopie", "surface_heat"), tuple(alle)):
        s = [(kies(m, ks), m) for _, m in M]
        v = Counter(maat.vergelijk(m[k], m[nieuw]) for k, m in s if k)
        print(f"  {' + '.join(ks)}: bruikbaar {sum(bool(k) and m[k]['bruikbaar'] for k, m in s)}, hooguit mogelijk {sum(any(m[k]['bruikbaar'] for k in ks) for _, m in M)};"
              f" tegen 0.3 beter/gelijk/slechter {v[1]}/{v[0]}/{v[-1]}")
    n = [(i, m[nieuw]) for i, m in M if not m[nieuw]["bruikbaar"]]
    print("\nNiet bruikbaar met 0.3:", len(n), "| alleen te veel foute punten", sum(x["rek_extra_pct"] <= 10 for _, x in n), "| alleen te veel rek", sum(x["fout_pct"] <= 25 for _, x in n),
          "| allebei", sum(x["rek_extra_pct"] > 10 and x["fout_pct"] > 25 for _, x in n), "| mislukt", sum(x["mislukt"] for _, x in n))
    print("Net niet (fout 25 tot 30 en rek tot 10, of rek 10 tot 12 en fout tot 25):", [(i, x["fout_pct"], x["rek_extra_pct"]) for i, x in n if x["fout_pct"] <= 30 and x["rek_extra_pct"] <= 12])
    print("Meeste foute punten:", [(i, x["fout_pct"], x["rek_extra_pct"]) for i, x in sorted(n, key=lambda y: -y[1]["fout_pct"])[:5]])
    print("Meeste rek:", [(i, x["fout_pct"], x["rek_extra_pct"]) for i, x in sorted(n, key=lambda y: -y[1]["rek_extra_pct"])[:5]])
    t = sorted(m[nieuw]["tijd_s"] for _, m in M)
    print("Tijd 0.3: midden", t[len(t) // 2], "s, langste", t[-1], "s")


main()
