"""Laatste controle na de montage: python3 nakijken.py <beeldmap> <film.mp4> [proef: true|false]. Regels met FOUT houden de run rood."""
import glob, json, os, re, subprocess, sys
M, F = sys.argv[1:3]; basis = os.path.splitext(F)[0]
for c in [f"T{i}" for i in range(1, 8)]:
    p = f"{M}/ui/{c}/film.json"
    if not os.path.exists(p): print(f"FOUT {c}: opname ontbreekt"); continue
    f = json.load(open(p))
    if f.get("fout"): print(f"FOUT {c}: opname gestopt: {f['fout']}")
    for v in f["vangnet"]: print(f"LET OP {c} op {v['t']:.1f} s: {v['wat'][:220]}")
    print(f"{c}: metingen {f['metingen']}")
if len(sys.argv) > 3 and sys.argv[3] != "true":        # geen proef: elk beeld moet op volle grootte zijn, ook wat uit een vorige run komt
    from PIL import Image
    klein = [os.path.basename(p) for p in sorted(glob.glob(f"{M}/render/*.jpg") + glob.glob(f"{M}/render/draai/*.jpg")) if Image.open(p).width != 1920]
    print("FOUT nog kleine proefrenders: " + ", ".join(klein[:12]) if klein else "goed renders op volle grootte")
n = len(glob.glob(f"{M}/render/draai/*.jpg")); print("goed" if n == 108 else "FOUT", f"draai {n} beelden (108 verwacht)")
if not os.path.exists(F) or not os.path.exists(basis + ".srt"): print("FOUT geen film gemaakt; zie film-log.txt"); sys.exit()
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", F], capture_output=True, text=True).stdout or 0)
h = re.findall(r"^(\d+:\d\d) (.+)$", open(basis + "-hoofdstukken.txt", encoding="utf-8").read(), re.M)
print("goed" if 100 < d < 200 else "FOUT", f"duur {int(d // 60)}:{d % 60:04.1f} (tussen 1:40 en 3:20)"); print("\n".join(f"  {t} {x}" for t, x in h)); print("goed" if len(h) == 9 else "FOUT", f"{len(h)} hoofdstukken (9 verwacht)")
srt = open(basis + ".srt", encoding="utf-8").read(); s = lambda x: sum(float(q) * w for q, w in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
r = [(s(a), " ".join(t.split())) for a, t in re.findall(r"(\d\d:\d\d:\d\d,\d+) --> .+\n(.+(?:\n.+)*)", srt)]
e = next((a for a, t in r if "hold hands" in t), 99); print("goed" if e < 2 else "FOUT", f"resultaat in stem en beeld op {e:.1f} s (binnen 5)")
print("Zelf bekijken: contactblad.png, elke LET OP hierboven, de vingers in T4 dichtbij, en de film een keer met geluid.")
