"""IJkt keur_reeks.py: een familie moet familie heten, een mengelmoes niet, en vreemde beelden in een familie moeten eruit springen.
  python -B -I toets_reeks.py MAP_FAMILIE MAP_MENGELMOES [MAP_EXTRA ...]"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from keur_reeks import keur_groep, lees_map  # noqa: E402


def main():
    A, B = lees_map(sys.argv[1])[0], lees_map(sys.argv[2])[0]; rng = np.random.default_rng(1); mis = 0
    def zeg(ok, t): nonlocal mis; mis += not ok; print("OK  " if ok else "MIS ", t)
    ca, cb = keur_groep(A)[0], keur_groep(B)[0]
    zeg(ca["familie"], f"familie ({len(A)} beelden): tint {ca['tint']:.0%}, licht {ca['licht']:.0%}, tekst {ca['tekst'] or 0:.0%}"); zeg(not cb["familie"], f"mengelmoes ({len(B)} beelden): tint {cb['tint']:.0%}, licht {cb['licht']:.0%}, tekst {cb['tekst'] or 0:.0%}")
    # Hangt het af van het aantal? Evenveel beelden uit de familie trekken als de mengelmoes er heeft.
    n = min(len(A), len(B)); trek = [keur_groep({k: A[k] for k in rng.choice(list(A), n, replace=False)})[0] for _ in range(400)]
    zeg(np.mean([t["tint"] > cb["tint"] for t in trek]) >= .95, f"tint: {np.mean([t['tint'] > cb['tint'] for t in trek]):.0%} van 400 trekkingen van {n} is eenvormiger dan de mengelmoes")
    print(f"     hele uitslag bij {n} beelden: {np.mean([t['familie'] for t in trek]):.0%} van de trekkingen heet familie")
    # Eén vreemd beeld tussen de familie: wordt het aangewezen?
    for k, v in B.items():
        w = keur_groep({**A, "VREEMD": v})[1]["VREEMD"]; print("     " + ("aangewezen " if w else "NIET GEZIEN"), k, "|", "; ".join(w)[:150])
    for m in sys.argv[3:]:
        c, w = keur_groep(lees_map(m)[0]); print(f"     extra {os.path.basename(m)}: {'familie' if c['familie'] else 'mengelmoes'}, tint {c['tint']:.0%}, licht {c['licht']:.0%}, tekst {c['tekst'] if c['tekst'] is None else format(c['tekst'], '.0%')}, afwijkers {[k for k, v in w.items() if v]}")
    print("KLAAR:", "alles zoals verwacht" if not mis else f"{mis} NIET zoals verwacht"); return 1 if mis else 0


if __name__ == "__main__":
    sys.exit(main())
