"""Alleen broncontrole REIS-D-2112. Draai in de repo met python3 toets_reis_paar.py.

A is de ouder van d6b13b70a, B de huidige versie met dezelfde schilwijziging.
Toets de omkeerbaarheid in een tijdelijke map. Geen checkout, Blender of geometrieproef.
Vereist lokale Git-historie en patch. Bron: gesloten.py regels 174-239.
"""
import ast
from subprocess import check_output, run
import sys

OUD = "128f62314cbe4c4d87ab57846125f5c549a53ca8"
SCHIL = "d6b13b70a0ace730e3786baa6016a0cdf19a1473"
MAP = "producten/blender-gewrichten/"
ADDON = MAP + "click_joints/"
REIS = MAP + "e2e/toetsen_reis_vroid.py"
BESTAND = ADDON + "gesloten.py"


def git(*args):
    return check_output(["git", *args])


def inhoud(ref):
    regels = git("ls-tree", "-r", ref, "--", ADDON, REIS).decode().splitlines()
    return {pad: info for info, pad in (r.split("\t", 1) for r in regels)}


def controle(oud, nieuw, referentie):
    verschil = {p for p in oud.keys() | nieuw.keys() if oud.get(p) != nieuw.get(p)}
    if REIS not in oud or verschil != {BESTAND} or nieuw != referentie:
        raise ValueError(f"Geen zuiver paar. Gewijzigde paden t.o.v. A {sorted(verschil)}")


def toets(ref):
    huidige = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip().decode()
    oud, nieuw, referentie = map(inhoud, (OUD, huidige, SCHIL))
    controle(oud, nieuw, referentie)
    for pad in (BESTAND, REIS, ADDON + "betaald/rig.py"):
        try:
            controle(oud, {**nieuw, pad: "afwijkend"}, referentie)
        except ValueError:
            continue
        raise AssertionError(pad)
    voor = git("show", OUD + ":" + BESTAND)
    na = git("show", huidige + ":" + BESTAND)
    delta = git("diff", "--no-ext-diff", "--no-textconv", "--no-color", OUD, SCHIL, "--", BESTAND)
    from tempfile import TemporaryDirectory
    from pathlib import Path
    with TemporaryDirectory() as tmp:
        Path(tmp, "verschil").write_bytes(delta)
        for bron, richting, doel in ((na, "-R", voor), (voor, "-N", na)):
            Path(tmp, "bron.py").write_bytes(bron)
            uit = run(["patch", "-s", "-F0", richting, "-o", "-", "bron.py", "verschil"],
                      cwd=tmp, capture_output=True, check=True).stdout
            if uit != doel:
                raise ValueError("Afwijking na toepassing")
            compile(uit, BESTAND, "exec")
    for bron, verwacht in ((voor, 0), (na, 1)):
        functie, = [n for n in ast.parse(bron).body
                    if isinstance(n, ast.FunctionDef) and n.name == "dichte_kopie"]
        if sum(isinstance(n, ast.Call) and ast.unparse(n.func) == "schil_erbij"
               for n in ast.walk(functie)) != verwacht:
            raise ValueError("Onverwacht aantal schilaanroepen")
    print(f"A {OUD[:9]} B {huidige[:9]}: {len(oud)-2} overige add-onbestanden en reis identiek.")
    print("Schilwijziging in beide richtingen bytegelijk. Drie afwijkingen afgewezen.")


if __name__ == "__main__":
    toets(sys.argv[1] if len(sys.argv) > 1 else "origin/main")
