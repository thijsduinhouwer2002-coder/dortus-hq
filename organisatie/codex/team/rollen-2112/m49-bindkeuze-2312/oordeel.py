"""M49: ja of nee uit de json's van schoen_samen.py. python oordeel.py <uitmap>; exitcode 0 = JA, 1 = NEE, 2 = niet compleet.

De grenzen liggen vast voor de eerste run. Twee zijn ruimer dan bij M22 en gekozen NA het zien van de uitslag van M22:
KRUIS (kleine rek in de huid mag, een nieuwe scheur niet) en REST_P99. De rest is gelijk of strenger.
"""
import glob
import json
import os
import sys

OPEN = ("D", "E", "F", "avatar_g")            # hier moet de poort open en de schoen heel
DICHT = ("Knight", "Xbot", "Michelle", "Fox")  # hier mag niets veranderen: poort dicht
HEEL, PLEK = 10.0, 5.0   # M22: rek in schoen, naad en enkel (of het maximum van de maker); schoen van zijn plek in % hoogte
SPELING = {"rek_max": 5.0, "rek_p99": 1.0, "rek_h": 0.1, "afw_max": 0.5, "afw_p95": 0.1}  # M22, boven max(voor, eigen)
REST_P99 = 5.0           # ruimer dan M22 (1,0), alleen set rest: het kruis in diepe hurk
KRUIS = 0.10             # randen in huid of been meer dan 20 punten slechter: hooguit 1 op de 10 die zoveel beter worden
ROK = 0.05               # de rok staat in elke pose (behalve heup) waar hij in 0.2.3 stond, % hoogte
DOOR = 5.0               # beenpunten die door de rok steken: hooguit zoveel procentpunt meer dan 0.2.3
POSE_REK = 0.001


def fouten(m):
    uit, s = [], m["samen"]
    if m["model"] in DICHT:
        return [f"poort open: {s}"] if s["poort"] else []
    if not s["poort"]:
        return [f"poort dicht: {s}"] if m["model"] in OPEN else []
    b = m["bind"]
    if b["nieuw"]["lege_punten"] or b["nieuw"]["som_fout"] > 1e-3 or b["nieuw"]["botten_per_punt"] > 4:
        uit.append(f"gewichten niet netjes: {b['nieuw']}")
    if m["vloer_max_nieuw"] > 1e-3:
        uit.append(f"nog {m['vloer_max_nieuw']} op een vloerbot")
    if b["nieuw"]["pose_rek"] > b["voor"]["pose_rek"] + POSE_REK or \
            len(b["nieuw"]["pose_waarschuwingen"]) > len(b["voor"]["pose_waarschuwingen"]):
        uit.append(f"posecontrole {b['voor']['pose_rek']} naar {b['nieuw']['pose_rek']}")
    for pose, p in m["poses"].items():
        for n, r in p["sets"].items():
            for maat, sp in SPELING.items():
                if maat in r["nieuw"]:
                    sp = REST_P99 if n == "rest" and maat == "rek_p99" else sp
                    if r["nieuw"][maat] > max(r["voor"][maat], r["eigen"][maat]) + sp:
                        uit.append(f"{pose} {n} {maat}: {r['voor'][maat]} naar {r['nieuw'][maat]} (eigen {r['eigen'][maat]})")
            if n.split("_")[0] in ("schoen", "naad", "enkel") or pose == "heup":
                if r["nieuw"].get("rek_max", 0) > max(HEEL, r["eigen"].get("rek_max", 0)):
                    uit.append(f"{pose} {n} nog {r['nieuw']['rek_max']}% rek")
            if n.startswith("schoen") and r["nieuw"].get("afw_max", 0) > PLEK:
                uit.append(f"{pose} {n} nog {r['nieuw']['afw_max']}% van zijn plek")
        x = p["nieuw"]
        if x["nieuwe_scheur"]:
            uit.append(f"{pose}: {x['nieuwe_scheur']} nieuwe scheuren (meer dan 100% rek), ergste {x.get('ergste')}")
        if x["slechter"] > KRUIS * x["beter"]:
            uit.append(f"{pose}: {x['slechter']} randen slechter tegen {x['beter']} beter, ergste {x.get('ergste')}")
        if pose != "heup" and (x["slechter_rok"] or p["rok_verschoven"] > ROK):
            uit.append(f"{pose}: rok veranderd, {x['slechter_rok']} randen slechter, {p['rok_verschoven']}% verschoven")
        d = p.get("door_de_rok")
        if d and d["nieuw"] > d["voor"] + DOOR:
            uit.append(f"{pose}: been door de rok {d['voor']}% naar {d['nieuw']}% van {d['bedekt_eigen']} bedekte punten")
    return uit


def oordeel(mods):
    regels, code = [], 0
    for n, m in sorted(mods.items()):
        f = fouten(m)
        code = 1 if f else code
        regels.append(f"{n}: {'NEE' if f else 'JA'} | {m['samen']}")
        if m["samen"]["poort"] and m["poses"]:
            top = lambda v: max(r[v].get("rek_max", 0) for p in m["poses"].values()  # noqa: E731
                                for s, r in p["sets"].items() if s.startswith("schoen"))
            tel = lambda v, x: sum(p[v][x] for p in m["poses"].values())  # noqa: E731
            hp = max((r["voor"].get("rek_max", 0) for r in m["poses"].get("heup", {"sets": {}})["sets"].values()), default=0)
            regels.append(f"   schoenrek {top('voor'):.0f}% nu, {top('na'):.0f}% M22, {top('nieuw'):.0f}% nieuw | huid en been "
                          f"slechter M22 {tel('na', 'slechter')}, nieuw {tel('nieuw', 'slechter')}, beter {tel('nieuw', 'beter')}"
                          f" | heup omhoog: 0.2.3 rekt {hp:.0f}%")
        regels += ["   - " + x for x in f[:14]] + ([f"   - en nog {len(f) - 14}"] if len(f) > 14 else [])
    mist = [n for n in OPEN + DICHT if n not in mods]
    if mist:
        code = code or 2
        regels.append("mist: " + ", ".join(mist))
    regels.append("=> " + ("JA, na eigen blik op de beelden" if code == 0 else "NEE" if code == 1 else "NIET COMPLEET"))
    return code, regels


if __name__ == "__main__":
    mods = {}
    for p in glob.glob(os.path.join(sys.argv[1], "*.json")):
        with open(p, encoding="utf-8") as fh:
            m = json.load(fh)
        mods[m["model"]] = m
    c, r = oordeel(mods)
    print("\n".join(r))
    sys.exit(c)
