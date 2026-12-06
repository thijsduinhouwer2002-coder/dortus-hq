import glob, os, re, subprocess, json, sys
PS = "/home/claude/slicer/squashfs-root/AppRun"; CFG = "/home/claude/slicer/mk4.ini"; OUT = "/home/claude/slicer/out"
files = sorted(glob.glob("/home/claude/slicer/kit/AvatarSample_D_Body_*.stl")) + sorted(glob.glob("/home/claude/slicer/kit/fit/fit_test/*.stl"))
def run(c):
    p = subprocess.run(c, capture_output=True, text=True, timeout=1200); return p.returncode, p.stdout + p.stderr
rows = []
for f in files:
    n = os.path.basename(f).replace("AvatarSample_D_", "")
    _, info = run([PS, "--info", f])
    g = lambda k: (re.search(rf"{k} = ([\w.\-]+)", info) or [None, None])[1]
    gc = f"{OUT}/{n[:-4]}.gcode"
    code, log = run([PS, "--load", CFG, "--support-material", "--support-material-auto", "--center", "125,105", "--export-gcode", "-o", gc, f])
    txt = open(gc, errors="ignore").read() if os.path.exists(gc) else ""
    fg = lambda k: (re.search(rf"^; {re.escape(k)} = (.+)$", txt, re.M) or [None, None])[1]
    err = [l for l in log.splitlines() if re.search(r"error|outside|exceed|empty|warning", l, re.I)]
    rows.append(dict(deel=n, code=code, gcode=bool(txt), manifold=g("manifold"), facets=g("number_of_facets"),
        maat=[round(float(g(k)), 1) for k in ("size_x", "size_y", "size_z")],
        support=txt.count(";TYPE:Support material\n") + txt.count(";TYPE:Support material interface\n"),
        lagen=txt.count(";LAYER_CHANGE"), tijd=fg("estimated printing time (normal mode)"), gram=fg("filament used [g]"),
        mm=fg("filament used [mm]"), meldingen=err[:3]))
    print(json.dumps(rows[-1]), flush=True)
json.dump(rows, open(f"{OUT}/uitslag.json", "w"), indent=1)
