import os, sys, shutil, zipfile, tempfile, re
src, uit = sys.argv[1], sys.argv[2]
w = tempfile.mkdtemp(); cj = os.path.join(w, "click_joints")
shutil.copytree(os.path.join(src, "click_joints"), cj, ignore=shutil.ignore_patterns("__pycache__"))
shutil.copytree(os.path.join(src, "kern"), os.path.join(cj, "kern"), ignore=shutil.ignore_patterns("__pycache__", "tests"))
with open(os.path.join(cj, "__init__.py"), "a", encoding="utf-8", newline="\n") as f:
    f.write(open(os.path.join(src, "e2e/betaald/init_betaald.py"), encoding="utf-8").read())
m = os.path.join(cj, "blender_manifest.toml"); t = open(m, encoding="utf-8").read()
t = re.sub(r'(?m)^name = .*', 'name = "Click Joints Pro"', t)
open(m, "w", encoding="utf-8", newline="\n").write(t)
with zipfile.ZipFile(uit, "w", zipfile.ZIP_DEFLATED) as z:
    for r, ds, fs in os.walk(cj):
        for fn in fs:
            p = os.path.join(r, fn); z.write(p, os.path.relpath(p, cj))
print(uit)
