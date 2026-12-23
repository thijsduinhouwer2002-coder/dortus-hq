"""M22: ja of nee uit de json's van schoen_vloer.py. Gewone Python, geen Blender.

  python oordeel.py <uitmap>            exitcode 0 = JA, 1 = NEE, 2 = proef niet compleet
Twee vragen los van elkaar:
  1. VERMOEDEN: komt de scheur door gewicht op een vloerbot?
  2. WIJZIGING: mag de schakelaar aan? Alleen als niets op geen enkel figuur slechter wordt.
Alle grenzen staan hieronder; ze liggen vast voor de eerste run.
"""
import glob
import json
import os
import sys

VROID = ("D", "E", "F")
ANDER = 2                 # minstens zoveel figuren met een ander skelet
# 1. vermoeden (alleen VRoid, knieposes, set schoen)
GEWICHT_VOOR = 0.05       # gemiddeld vloergewicht op de schoen dat er voor de wijziging minstens moet zijn
DALING = 0.80             # de schoenrek (max) moet minstens zoveel dalen als dat gewicht weg is; onder 0,50: weerlegd
# 2a. schoen heel (VRoid, alle poses)
SCHOEN_REK = 10.0         # % van rust, schoen, naad en enkel, of het maximum met de eigen gewichten als dat hoger ligt
SCHOEN_AFW = 5.0          # % modelhoogte (grens van M15)
# 2b. niets slechter (alle figuren): na mag hooguit zoveel boven max(voor, voor2, eigen) liggen
SPELING = {"rek_max": 5.0, "rek_p99": 1.0, "rek_h": 0.1, "afw_max": 0.5, "afw_p95": 0.1}
POSE_REK = 0.001          # posecontrole van het product, deel van de hoogte
GELIJK = 1e-4             # zelfde lijst overgeslagen botten: gewichten gelijk, op de ruis van voor2 na


def vermoeden(m):
    """(uitslag, cijfers) voor een VRoid-figuur."""
    g = m["gewicht_vloer"]
    voor = na = 0.0
    for pose, p in m["poses"].items():
        if pose.startswith("knie_"):
            s = p["sets"].get("schoen_" + pose[-1], {})
            voor = max(voor, s.get("voor", {}).get("rek_max", 0.0))
            na = max(na, s.get("na", {}).get("rek_max", 0.0))
    daling = 1 - na / voor if voor > 0 else 0.0
    tekst = (f"vloergewicht schoen gem {g['voor']['schoen_gem']:.3f} naar {g['na']['schoen_gem']:.3f}, "
             f"schoenrek {voor:.0f}% naar {na:.0f}% ({daling * 100:.0f}% minder)")
    if g["na"]["alles_max"] > 1e-3 or voor < SCHOEN_REK:
        return "ONBESLIST", tekst
    if g["voor"]["schoen_gem"] < GEWICHT_VOOR or daling < 0.5:
        return "WEERLEGD", tekst
    return ("BEWEZEN" if daling >= DALING else "DEELS"), tekst


def fouten(m):
    """Alles waarom de wijziging op dit figuur NEE is."""
    uit = []
    b = m["bind"]
    voor, na = b["voor"], b["na"]
    if (na["lege_punten"] or 0) > (voor["lege_punten"] or 0):
        uit.append(f"lege punten {voor['lege_punten']} naar {na['lege_punten']}")
    for x in ("pose_fout", "oppervlak_fout", "delen_fout"):
        if na.get(x) and not voor.get(x):
            uit.append(f"{x}: {na[x]}")
    if na["delen"] != voor["delen"]:
        uit.append(f"losse delen {voor['delen']} naar {na['delen']}")
    if na.get("handen") != voor.get("handen"):
        uit.append(f"handen {voor.get('handen')} naar {na.get('handen')}")
    if len(na.get("pose_waarschuwingen") or []) > len(voor.get("pose_waarschuwingen") or []):
        uit.append("posecontrole waarschuwt vaker: " + "; ".join(na["pose_waarschuwingen"]))
    if na.get("pose_rek") is None or na["pose_rek"] > (voor.get("pose_rek") or 0) + POSE_REK:
        uit.append(f"posecontrole rek {voor.get('pose_rek')} naar {na.get('pose_rek')}")
    if m["gewicht_vloer"]["na"]["alles_max"] > 1e-3 and m["model"] in VROID:
        uit.append(f"nog {m['gewicht_vloer']['na']['alles_max']} gewicht op een vloerbot")
    if m["overgeslagen"]["voor"] == m["overgeslagen"]["na"]:
        ruis = b["voor2"]["gewicht_tegen_voor"]["max"]
        if na["gewicht_tegen_voor"]["max"] > ruis + GELIJK:
            uit.append(f"zelfde bottenlijst, toch andere gewichten: {na['gewicht_tegen_voor']['max']} (ruis {ruis})")
    for pose, p in m["poses"].items():
        for s, r in p["sets"].items():
            for maat, sp in SPELING.items():
                if maat not in r["na"]:
                    continue
                grens = max(r[v].get(maat, 0.0) for v in ("voor", "voor2", "eigen")) + sp
                if r["na"][maat] > grens:
                    uit.append(f"{pose} {s} {maat}: {r['voor'][maat]} naar {r['na'][maat]} (eigen {r['eigen'].get(maat)})")
            if m["model"] in VROID and s.split("_")[0] in ("schoen", "enkel", "naad"):
                if r["na"].get("rek_max", 0.0) > max(SCHOEN_REK, r["eigen"].get("rek_max", 0.0)):
                    uit.append(f"{pose} {s} nog {r['na']['rek_max']}% rek")
                if s.startswith("schoen") and r["na"].get("afw_max", 0.0) > SCHOEN_AFW:
                    uit.append(f"{pose} {s} nog {r['na']['afw_max']}% van zijn plek")
        if p["rand"]["slechter_>20pp"]:
            uit.append(f"{pose}: {p['rand']['slechter_>20pp']} randen meer dan 20 pp slechter, ergste {p['rand'].get('ergste')}")
    return uit


def oordeel(modellen):
    """modellen: {naam: json}. Geeft (code, regels)."""
    regels, code = [], 0
    mist = [n for n in VROID if n not in modellen]
    ander = [n for n in modellen if n not in VROID]
    regels.append("1. VERMOEDEN (scheur door gewicht op een vloerbot)")
    v = []
    for n in VROID:
        if n in modellen:
            u, t = vermoeden(modellen[n])
            v.append(u)
            regels.append(f"   {n}: {u}. {t}")
    if mist:
        regels.append("   => ONBESLIST, mist: " + ", ".join(mist))
    else:
        regels.append("   => " + (v[0] if len(set(v)) == 1 else "GEMENGD"))
    regels.append("2. WIJZIGING (schakelaar aan)")
    for n, m in sorted(modellen.items()):
        f = fouten(m)
        extra = sorted(set(m["overgeslagen"]["na"]) - set(m["overgeslagen"]["voor"]))
        rood = sum(p["rand"]["slechter_>5pp"] for p in m["poses"].values())
        groen = sum(p["rand"]["beter_>5pp"] for p in m["poses"].values())
        regels.append(f"   {n}: {'NEE' if f else 'JA'} | extra overgeslagen: {', '.join(extra) or 'geen'} | "
                      f"randen over alle poses {groen} beter, {rood} slechter (>5 pp)")
        regels += ["      - " + x for x in f[:12]] + ([f"      - en nog {len(f) - 12}"] if len(f) > 12 else [])
        code = 1 if f else code
    if mist or len(ander) < ANDER:
        regels.append(f"   => NIET COMPLEET: mist {', '.join(mist) or 'geen VRoid'}, {len(ander)} van minstens {ANDER} andere figuren")
        code = code or 2
    else:
        regels.append("   => " + ("NEE" if code else "JA, na eigen blik op de beelden"))
    return code, regels


if __name__ == "__main__":
    mods = {}
    for p in glob.glob(os.path.join(sys.argv[1], "*.json")):
        with open(p, encoding="utf-8") as fh:
            m = json.load(fh)
        if "gewicht_vloer" in m:
            mods[m["model"]] = m
    c, r = oordeel(mods)
    print("\n".join(r))
    sys.exit(c)
