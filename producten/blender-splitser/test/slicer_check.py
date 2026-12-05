# Slicer-check bij de gebruikerstest (#923): elk geëxporteerd bestand in PrusaSlicer op de commandoregel.
# Gebruik: python3 test/slicer_check.py <uitmap van gebruikerstest.py> [bed_x bed_y bed_z]
# STL per deel: --export-gcode met het bed van de printer, elk deel apart gecentreerd (geen print, alleen slicen).
# 3MF (alle delen op bedden naast elkaar): --info per bestand, en elk object moet binnen het bed passen.
import json, os, re, subprocess, sys, glob

uit = sys.argv[1]
bx, by, bz = (float(a) for a in sys.argv[2:5]) if len(sys.argv) > 4 else (256.0, 256.0, 250.0)
bed = f"0x0,{bx:g}x0,{bx:g}x{by:g},0x{by:g}"
rijen = []


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    return p.returncode, (p.stdout + p.stderr)


for stl in sorted(glob.glob(os.path.join(uit, "stl", "*.stl"))):
    g = stl[:-4] + ".gcode"
    code, tekst = run(["prusa-slicer", "--export-gcode", "--bed-shape", bed, "--max-print-height", f"{bz:g}",
                       "--center", f"{bx / 2:g},{by / 2:g}", "--support-material", "--support-material-auto",
                       "--output", g, stl])
    fout = [r for r in tekst.splitlines() if re.search(r"error|outside|exceed|empty", r, re.I)]
    code_i, info = run(["prusa-slicer", "--info", stl])
    maat = re.search(r"size_x = ([\d.]+)\s+size_y = ([\d.]+)\s+size_z = ([\d.]+)", info.replace("\n", " "))
    manifold = re.search(r"manifold = (\w+)", info)
    lagen = None
    if os.path.exists(g):
        with open(g, errors="ignore") as f:
            lagen = sum(1 for r in f if r.startswith(";LAYER_CHANGE"))
    rijen.append({"bestand": os.path.basename(stl), "code": code, "gcode": os.path.exists(g) and os.path.getsize(g) > 0,
                  "lagen": lagen, "maat": [float(x) for x in maat.groups()] if maat else None,
                  "manifold": manifold.group(1) if manifold else None, "fout": fout[:3]})
    if os.path.exists(g):
        os.remove(g)  # gcode is groot en hoort niet in de repo

for mf in sorted(glob.glob(os.path.join(uit, "3mf", "*.3mf"))):
    code, info = run(["prusa-slicer", "--info", mf])
    maten = re.findall(r"size_x = ([\d.]+)\s+size_y = ([\d.]+)\s+size_z = ([\d.]+)", info.replace("\n", " "))
    groot = [m for m in maten if float(m[0]) > bx + 0.01 or float(m[1]) > by + 0.01 or float(m[2]) > bz + 0.01]
    rijen.append({"bestand": os.path.basename(mf), "code": code, "objecten": len(maten), "te_groot": groot,
                  "manifold": re.findall(r"manifold = (\w+)", info).count("yes"),
                  "fout": [r for r in info.splitlines() if re.search(r"error", r, re.I)][:3]})

with open(os.path.join(uit, "slicer.json"), "w") as f:
    json.dump(rijen, f, indent=1)
for r in rijen:
    print(json.dumps(r))
