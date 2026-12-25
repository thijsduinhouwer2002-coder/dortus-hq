"""Laatste controle na de montage: python3 nakijken.py <beeldmap> <film.mp4>. Regels met FOUT houden de run rood."""
import glob, json, os, re, subprocess, sys
M, F = sys.argv[1:3]; basis = os.path.splitext(F)[0]
for p in sorted(glob.glob(f"{M}/ui/*/film.json")):
    f = json.load(open(p)); c = p.replace("\\", "/").split("/")[-2]
    if f.get("fout"): print(f"FOUT {c}: opname gestopt: {f['fout']}")
    for v in f["vangnet"]: print(f"LET OP {c} op {v['t']:.1f} s: {v['wat'][:220]}")
    print(f"{c}: metingen {f['metingen']}")
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", F], capture_output=True, text=True).stdout or 0)
h = [(int(a) * 60 + int(b), n.strip()) for a, b, n in re.findall(r"^(\d+):(\d\d) (.+)$", open(basis + "-hoofdstukken.txt", encoding="utf-8").read(), re.M)]
print(f"duur {int(d // 60)}:{d % 60:04.1f}"); print("\n".join(f"  {t // 60}:{t % 60:02d} {n}" for t, n in h)); print("goed" if len(h) == 12 else "FOUT", f"{len(h)} hoofdstukken (12 verwacht)")
srt = open(basis + ".srt", encoding="utf-8").read(); s = lambda x: sum(float(q) * w for q, w in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
r = [(s(a), s(b), " ".join(t.split())) for a, b, t in re.findall(r"(\d\d:\d\d:\d\d,\d+) --> (\d\d:\d\d:\d\d,\d+)\n(.+?)(?:\n\n|\Z)", srt, re.S)]
b, e = next((a for a, _, t in r if t.startswith("This gives you a statue")), 0), next((a for a, _, t in r if t.startswith("All the steps are")), 0)
print("goed" if 0 < e - b <= 20 else "FOUT", f"product {e - b:.1f} s (hooguit 20)"); k = next((a for a, _, t in r if t.startswith("But skip one")), 99); print("goed" if k < 10 else "FOUT", f"kapotte jurk op {k:.1f} s (binnen 10)")
print("Zelf bekijken: contactblad.png, R1 naast een echte figuurfoto, elke LET OP hierboven, en de stem een keer beluisteren.")
