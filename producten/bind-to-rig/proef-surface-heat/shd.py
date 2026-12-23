"""E3: Surface Heat aanroepen zoals de add-on dat doet, plus het vergelijken. Alleen numpy, geen Blender, dus los te testen.

De invoer en de standaardwaarden zijn overgenomen uit de broncode van de maker (addon/surface_heat_diffuse_skinning/__init__.py
3.4.2 en src/main.cpp op GitHub, gelezen 23 dec 2026). De regels voor het oordeel komen uit M27 (maat.py) en liggen vast.
"""
import os
import shutil
import subprocess
import time

import numpy as np

# resolutie, rondes, stralen, botten per punt, afname, randen (3 = Sharp), Solidify herkennen: de standaard van het paneel
STANDAARD = ("128", "5", "64", "8", "0.2", "3", "n")
KEREN = 3      # het programma kiest zijn toeval op de klok, dus drie keer draaien; de middelste telt
TIJD = 900     # seconden, even lang als Click Bind kreeg


class Kapot(SystemExit):
    """Fout in onze opstelling (programma start niet, onbekende botnaam). Stopt alles: dit mag nooit als winst voor ons tellen."""


def schrijf(map_, P, vlakken, botten):
    """P: punten in de wereld, vlakken: lijst met puntnummers, botten: [(naam, kop, staart)] in de wereld, alleen vervormende."""
    with open(os.path.join(map_, "untitled-mesh.txt"), "w", encoding="utf-8") as f:
        f.write("# surface heat diffuse mesh export.\n")
        f.writelines("v,{},{},{}\n".format(*p) for p in np.asarray(P).tolist())
        f.writelines("f," + ",".join(map(str, v)) + "\n" for v in vlakken)
    with open(os.path.join(map_, "untitled-bone.txt"), "w", encoding="utf-8") as f:
        f.write("# surface heat diffuse bone export.\n")
        for naam, k, s in botten:
            f.write("b,{},{},{},{},{},{},{}\n".format(naam.replace(",", "\\;"), *(float(x) for x in (*k, *s))))


def lees(pad, kolom, n):
    W, namen = np.zeros((n, len(kolom)), dtype=np.float32), []
    with open(pad, encoding="utf-8") as f:
        for regel in f:
            d = regel.strip("\r\n").split(",")
            if d[0] == "b":
                naam = d[1].replace("\\;", ",")
                if naam not in kolom:
                    raise Kapot(f"Surface Heat geeft een onbekend bot terug: {naam!r}")
                namen.append(naam)
            elif d[0] == "w":
                W[int(d[1]), kolom[namen[int(d[2])]]] = float(d[3])
    return W


def bind(programma, werkmap, P, vlakken, botten, kolom):
    """programma: lijst, begin van de opdracht. Geeft (W, seconden). Alleen een echte mislukking van Surface Heat is een Exception."""
    shutil.rmtree(werkmap, ignore_errors=True)
    os.makedirs(werkmap)
    t = time.perf_counter()
    schrijf(werkmap, P, vlakken, botten)
    try:
        r = subprocess.run([*programma, "untitled-mesh.txt", "untitled-bone.txt", "untitled-weight.txt", *STANDAARD], cwd=werkmap,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=TIJD)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"Surface Heat niet klaar na {TIJD} s") from None
    except OSError as x:  # niet gevonden, of tegengehouden door de virusscanner
        raise Kapot(f"Surface Heat start niet: {x}") from None
    uit = os.path.join(werkmap, "untitled-weight.txt")
    if r.returncode or not os.path.exists(uit):
        raise RuntimeError(f"Surface Heat stopte met code {r.returncode}: {r.stdout[-200:]!r}")
    W = lees(uit, kolom, len(P))
    sec = time.perf_counter() - t
    shutil.rmtree(werkmap, ignore_errors=True)
    time.sleep(1.1)  # ander toeval voor de volgende keer: het programma zaait op hele seconden
    return W, sec


# ------------------------------------------------------------------ oordeel (maat = maat.py van M27)
def middelste(maat, runs):
    """De middelste van drie, slechtste achteraan. Vooraf vastgelegd."""
    return sorted(runs, key=lambda r: (maat.mislukt(r), r.get("fout_pct", 1e9), r.get("rek_extra_pct", 1e9)))[len(runs) // 2]


def streng(maat, a, b):
    """a = Click Bind, b = gratis. Zoals een klant kijkt: is er precies een bruikbaar, dan wint die. Anders de regel van M27,
    waarbij Click Bind nooit wint met iets dat zelf niet bruikbaar is."""
    ba, bb = maat.bruikbaar(a), maat.bruikbaar(b)
    if ba != bb:
        return 1 if ba else -1
    v = maat.vergelijk(a, b)
    return v if ba else min(v, 0)


def zelfde_figuur(oud, nieuw):
    """Geeft een reden als de nieuwe meting niet op hetzelfde figuur en dezelfde maatstaf slaat als de oude."""
    for k in ("punten", "meshes", "botten", "hoogte", "naden", "beweegt_deel", "maker"):
        if oud.get(k) != nieuw.get(k):
            return f"{k}: toen {oud.get(k)}, nu {nieuw.get(k)}"
    a, b = oud["routes"]["automatisch"], nieuw["routes"]["automatisch"]
    for k in ("leeg", "fout_pct", "rek_extra_pct"):
        if abs(a.get(k, -1) - b.get(k, -1)) > 0.1:
            return f"Automatic Weights geeft iets anders dan toen, {k}: {a.get(k)} en {b.get(k)}"
    return None
