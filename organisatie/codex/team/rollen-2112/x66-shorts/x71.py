"""short-1-v2 en short-4. python x71.py stem|maak <werkmap> [1 4]. Gebruikt stem.py en maak.py (ongewijzigd) met x71-shots.py."""
import os, sys, subprocess
H = os.path.dirname(os.path.abspath(__file__)); lees = lambda f: open(f"{H}/{f}", encoding="utf-8").read(); wat, W = sys.argv[1:3]
exec(lees("x71-shots.py").split("SHORTS =")[0], g := {"V": 1340})
if wat == "stem":
    kop, staart = lees("stem.py").split("o = ort", 1); sys.argv = ["stem", W]
    exec(kop.split("Z = {")[0] + "Z = GZ\no = ort" + staart, {"GZ": g["Z"]})
else:
    for n in sys.argv[3:] or ["1", "4"]:
        sys.argv = ["maak", W, "C:/Users/thijs/dortus-lokaal/films-2512/" + g["FILMS"][int(n)], n]
        exec(lees("maak.py").replace('"shots.py"', '"x71-shots.py"'), {"__file__": f"{H}/maak.py", "__name__": "x"})
