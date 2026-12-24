"""Draait e30-proef.py (zeven routes van een beginner) op 0.1.15-c en op dit concept, naast elkaar. e30-proef.py zelf blijft zoals hij is.
Vanuit de repomap, met geen andere Blender open:
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_e30.py --alleen a     eerst dit, het voorbeeldfiguur in 5.3
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_e30.py                alle zeven routes in 5.3
  python -X utf8 producten/blender-gewrichten/concept-0116-gratis/proef_e30.py --blender 4.2  hetzelfde in 4.2
  ... droog (zonder Blender)  ... tabel (uitslag van wat er ligt)  ... --opnieuw
Uitvoer: dortus-uitgaven/e44-0116. Het concept heet in de tabel naar zijn zip, dus een nieuwe zip draait vanzelf opnieuw."""
import hashlib
import importlib.util
import os
import shutil
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, "..", "..", ".."))
ZIP = os.path.join(HIER, "click_joints-0.1.16.zip")

spec = importlib.util.spec_from_file_location("e30_proef", os.path.join(REPO, "organisatie", "codex", "team", "rollen-2112", "e30-proef.py"))
e30 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e30)
with open(ZIP, "rb") as f:
    NAAM = "16-" + hashlib.sha256(f.read()).hexdigest()[:4]
e30.VERSIES += (NAAM,)
e30.UIT = os.environ.get("E44_UIT") or os.path.join(e30.UITG, "e44-0116")
oud_bouw = e30.bouw


def bouw(versie):
    if versie != NAAM:
        return oud_bouw(versie)
    kaart = os.path.join(e30.UIT, "bron-" + NAAM)
    shutil.rmtree(kaart, ignore_errors=True)
    with zipfile.ZipFile(ZIP) as z:
        z.extractall(os.path.join(kaart, "click_joints"))
    return kaart


if __name__ == "__main__":
    e30.bouw = bouw
    if "--versie" not in sys.argv:
        sys.argv += ["--versie", "c," + NAAM]
    sys.exit(e30.buiten())
