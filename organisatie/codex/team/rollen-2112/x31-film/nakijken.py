"""Laatste controle na de montage: python3 nakijken.py <beeldmap> <film.mp4> <film.json>. Regels met FOUT houden de run rood."""
import glob, json, os, re, subprocess, sys
M, F, J = sys.argv[1:4]; S = {x["id"]: x for x in json.load(open(J, encoding="utf-8"))["scenes"]}; basis = os.path.splitext(F)[0]
for q in ("joint-check.png", "kaart-bestand.png"):
    if os.path.exists(f"{M}/{q}.fout.txt"): print(f"FOUT {q}:", " ".join(open(f"{M}/{q}.fout.txt", encoding="utf-8").read().split())[:900])
    elif not os.path.exists(f"{M}/{q}"): print(f"FOUT {q} ontbreekt")
for p in sorted(glob.glob(f"{M}/ui/*/film.json")):
    f = json.load(open(p)); c = p.replace("\\", "/").split("/")[-2]
    if f.get("fout"): print(f"FOUT {c}: opname gestopt: {f['fout']}")
    for v in f["vangnet"]: print(f"LET OP {c} op {v['t']:.1f} s: {v['wat'][:220]}")
    print(f"{c}: metingen {f['metingen']}")
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", F], capture_output=True, text=True).stdout or 0)
h = [(int(a) * 60 + int(b), n.strip()) for a, b, n in re.findall(r"^(\d+):(\d\d) (.+)$", open(basis + "-hoofdstukken.txt", encoding="utf-8").read(), re.M)]
print(f"duur {int(d // 60)}:{d % 60:04.1f}"); print("\n".join(f"  {t // 60}:{t % 60:02d} {n}" for t, n in h)); wil = [x["hoofdstuk"] for x in S.values() if x.get("hoofdstuk")]; print("goed" if [n for _, n in h] == wil else "FOUT", f"{len(h)} hoofdstukken ({len(wil)} verwacht)")
srt = open(basis + ".srt", encoding="utf-8").read(); s = lambda x: sum(float(q) * w for q, w in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
r = [(s(a), s(b), " ".join(t.split())) for a, b, t in re.findall(r"(\d\d:\d\d:\d\d,\d+) --> (\d\d:\d\d:\d\d,\d+)\n(.+?)(?:\n\n|\Z)", srt, re.S)]
def begin(scene):                      # tijd van het ondertitelblok waarmee een scene begint, naar de tekst in film.json
    kop = " ".join(S[scene]["tekst"].split()[:4]); return next((a for a, _, t in r if t.startswith(kop)), None)
b, e = begin("product"), begin("slot"); b, e = (b, e) if b is not None and e is not None else (0, 0)
print("goed" if 0 < e - b <= 20 else "FOUT", f"product {e - b:.1f} s (hooguit 20)"); k = next((a for a, _, t in r if t.startswith("But skip one")), 99); print("goed" if k < 10 else "FOUT", f"kapotte jurk op {k:.1f} s (binnen 10)")
print("Zelf bekijken: contactblad.png, R1 naast een echte figuurfoto, elke LET OP hierboven, en de stem een keer beluisteren.")
