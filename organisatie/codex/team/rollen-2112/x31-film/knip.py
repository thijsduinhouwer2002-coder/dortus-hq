"""Knipt een opname in shots, een mp4 per merk: python3 knip.py <opnamemap> <uitmap>. Ook een plaatje uit het midden, om na te kijken.
Stopt een opname halverwege, dan blijven de merken die wel af zijn bruikbaar."""
import json, os, subprocess, sys
W, U = sys.argv[1:3]; os.makedirs(U, exist_ok=True); f = json.load(open(f"{W}/film.json")); FPS, n = f["fps"], f["beelden"]
m = sorted(((round(t * FPS), k) for k, t in f["merken"].items())); klaar = []
for (a, k), (b, _) in zip(m, m[1:] + [(n, None)]):
    b = min(b, n)
    if k == "einde" or b - a < 3: continue
    if f.get("fout") and b >= n and (a, k) == m[-1]: print("onaf, overgeslagen:", k); continue
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-r", str(FPS), "-start_number", str(a), "-i", f"{W}/beelden/%06d.jpg", "-frames:v", str(b - a),
                    "-c:v", "libx264", "-preset", "fast", "-crf", "12", "-pix_fmt", "yuv444p", f"{U}/{k}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/beelden/{(a + b) // 2:06d}.jpg", "-vf", "scale=960:-1", "-q:v", "4", f"{U}/{k}.jpg"], check=True)
    klaar.append(f"{k} {(b - a) / FPS:.1f} s")
print("shots:", ", ".join(klaar)); print("vangnet:", json.dumps(f["vangnet"], ensure_ascii=False)); print("metingen:", f["metingen"], "fout:", f.get("fout"))
json.dump({k: f[k] for k in ("merken", "vangnet", "metingen", "fout", "kliks", "toetsen", "duur", "echte_sec") if k in f}, open(f"{U}/film.json", "w"), indent=1)
