"""Tijdelijk: maakt de gratis en Pro-zip van een tak, zoals maak_zip.sh, maar zonder bash en zip (Windows)."""
import os
import re
import shutil
import sys

tak, naam = sys.argv[1:]
p = os.path.join(tak, "producten", "blender-gewrichten")
for soort in ("gratis", "pro"):
    w = f"w_{naam}_{soort}"
    shutil.copytree(os.path.join(p, "click_joints"), w)
    if soort == "gratis":
        shutil.rmtree(os.path.join(w, "betaald"))
    else:
        shutil.copytree(os.path.join(p, "kern"), os.path.join(w, "kern"), ignore=shutil.ignore_patterns("tests"))
        with open(os.path.join(w, "__init__.py"), "a", encoding="utf-8", newline="\n") as f:
            f.write(open(os.path.join(p, "e2e", "betaald", "init_betaald.py"), encoding="utf-8").read())
        m = os.path.join(w, "blender_manifest.toml")
        t = open(m, encoding="utf-8").read()
        t = re.sub(r"(?m)^version = .*", 'version = "1.2.30"', t)
        open(m, "w", encoding="utf-8", newline="\n").write(t)
    shutil.make_archive(f"{naam}-{soort}", "zip", w)
