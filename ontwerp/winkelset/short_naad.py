"""Controleert en monteert de losse renders van short.json tot clips voor N3. Gewone Python met Pillow, numpy en ffmpeg.
  python short_naad.py <map met R1, R2, R3 en R3-grijs>
Maakt in dezelfde map: R3-af/ (R3 met de laatste 12 beelden naar grijs), R1.mp4, R2.mp4, R3.mp4 en rond.mp4 (R3 en R1 twee keer achter elkaar, om de
naad te bekijken). Meet de naad: het verschil tussen het laatste beeld van R3 en het eerste van R1 mag niet groter zijn dan gewoon een beeld verder."""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
AANTAL = {"R1": 123, "R2": 96, "R3": 63, "R3-grijs": 12}; FPS = 30
W = Path(sys.argv[1]); lees = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(np.float32); pad = lambda n, i: W / n / f"{i:04d}.png"
mist = [f"{n} {i}" for n, k in AANTAL.items() for i in range(1, k + 1) if not pad(n, i).exists()]
if mist: sys.exit(f"FOUT: {len(mist)} beelden missen, o.a. {', '.join(mist[:5])}")
maten = {Image.open(pad(n, 1)).size for n in AANTAL}
if len(maten) != 1: sys.exit(f"FOUT: verschillende maten {maten}")
af = W / "R3-af"; af.mkdir(exist_ok=True); n3, ng = AANTAL["R3"], AANTAL["R3-grijs"]
for i in range(1, n3 + 1):
    j = i - (n3 - ng); im = lees(pad("R3", i))
    if j > 0: t = j / ng; t = t * t * (3 - 2 * t); im = im * (1 - t) + lees(pad("R3-grijs", j)) * t
    Image.fromarray(np.clip(im + 0.5, 0, 255).astype(np.uint8)).save(af / f"{i:04d}.png")
v = lambda a, b: float(np.abs(lees(a) - lees(b)).mean())
naad, stap = v(af / f"{n3:04d}.png", pad("R1", 1)), max(v(pad("R1", i), pad("R1", i + 1)) for i in (1, 2, 3)); knal = max(v(pad("R1", i), pad("R1", i + 1)) for i in range(41, 47))
goed = naad <= stap * 1.5
print(f"naad R3 naar R1: {naad:.2f}, gewoon beeldje verder: {stap:.2f}  ->  {'GOED' if goed else 'SPRONG, niet gebruiken'}\nklapper op 1,4 s: {knal:.1f} per beeld, {knal / max(stap, 1e-6):.0f} keer het rustige draaien")
def film(naam, lijst):
    t = W / f"{naam}.txt"; t.write_text("".join(f"file '{p.resolve().as_posix()}'\nduration {1 / FPS:.6f}\n" for p in lijst), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(t), "-vf", f"fps={FPS},scale=trunc(iw/2)*2:trunc(ih/2)*2", "-frames:v", str(len(lijst)), "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(W / f"{naam}.mp4")], check=True); t.unlink(); print(f"{naam}.mp4: {len(lijst)} beelden, {len(lijst) / FPS:.1f} s")
R1, R2, R3 = ([pad(n, i) for i in range(1, AANTAL[n] + 1)] if n != "R3" else sorted(af.glob("*.png")) for n in ("R1", "R2", "R3"))
film("R1", R1); film("R2", R2); film("R3", R3); film("rond", (R3 + R1) * 2)
sys.exit(0 if goed else 1)
