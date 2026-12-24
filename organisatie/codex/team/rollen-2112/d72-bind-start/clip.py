"""Clip Click Bind, 11,9 s, 1280x720, 30 b/s, geen geluid, geen toegevoegde tekst: hand scheurt, een klik, hand heel.
Bron: echte schermopname Blender 5.3 met Click Bind 0.2.4 (KayKit Knight, CC0). Wordt alleen gelezen.
  python clip.py --proef        zes losse beelden plus kijkblad (geen film)
  python clip.py --beeld        persbeeld 3 (verslag in het paneel)
  python clip.py                hele clip, ffmpeg met een thread
Uitvoer: dortus-uitgaven/winkelset-2212/bind-start/ (buiten de repo)."""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

UITG = Path(__file__).resolve().parents[6] / "dortus-uitgaven" / "winkelset-2212"
BRON, UIT = UITG / "langbind" / "vol" / "ridder", UITG / "bind-start"
B, H, FPS = 1280, 720, 30
# Uitsnede (x, y, breedte) op 1920x1080; hoogte volgt uit 16:9. Zonder menubalk, zijknoppen en meldingsbalk.
FIGUUR, PANEEL, KNOP = (305, 165, 1352), (460, 100, 1450), (1020, 78, 900)
# (naam, eerste beeld, laatste beeld, keer herhalen van het laatste, uitsnede begin, uitsnede eind)
KNIPPEN = [
    ("1 T-houding", 243, 243, 7, FIGUUR, FIGUUR),
    ("2 arm omhoog, hand scheurt", 252, 297, 6, FIGUUR, FIGUUR),
    ("3 draaien, scheur te zien", 327, 411, 0, FIGUUR, FIGUUR),
    ("4 muis naar Bind to rig", 451, 480, 0, PANEEL, KNOP),
    ("5 klik", 494, 494, 8, KNOP, KNOP),
    ("6 verslag", 511, 511, 26, KNOP, KNOP),
    ("7 T-houding na Click Bind", 536, 536, 7, FIGUUR, FIGUUR),
    ("8 zelfde arm omhoog, hand heel", 545, 590, 6, FIGUUR, FIGUUR),
    ("9 zelfde draai", 620, 704, 0, FIGUUR, FIGUUR),
]

INFO = json.loads((BRON / "opname.json").read_text(encoding="utf8"))["beelden"]


def plan():
    uit = []
    for naam, a, z, extra, van, tot in KNIPPEN:
        nrs = list(range(a, z + 1)) + [z] * extra
        for i, n in enumerate(nrs):
            t = i / max(1, len(nrs) - 1); t = t * t * (3 - 2 * t)
            uit.append((naam, n, tuple(p + (q - p) * t for p, q in zip(van, tot))))
    return uit


def pijl():
    s = 4; im = Image.new("RGBA", (36 * s, 48 * s), (14, 19, 27, 0)); d = ImageDraw.Draw(im)
    p = [((x + 2) * 2 * s, (y + 2) * 2 * s) for x, y in [(0, 0), (0, 17), (4, 13.2), (6.8, 19.4), (9.6, 18.2), (6.9, 12.2), (12.4, 12.2)]]
    d.polygon(p, fill=(255, 255, 255, 255)); d.line(p + p[:2], fill=(14, 19, 27, 255), width=3 * s, joint="curve")
    return im.resize((36, 48), Image.LANCZOS)


PIJL = pijl()


def teken(naam, n, vak):
    im = Image.open(BRON / INFO[n]["png"]).convert("RGB")
    if naam[0] in "45":        # de opname heeft geen muispijl; de plek komt uit opname.json. Bij het verslag weg, anders dekt hij tekst af
        x, y = INFO[n]["muis"]; im.paste(PIJL, (round(x - 4), round(y - 4)), PIJL)
    x, y, b = vak; h = b * H / B
    assert x >= 0 and y >= 0 and x + b <= 1920 and y + h <= 1080, (naam, vak)
    return im.resize((B, H), Image.LANCZOS, box=(x, y, x + b, y + h))


def ffmpeg(doel, alleen_een=False):
    return ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B}x{H}", "-r", str(FPS), "-i", "-",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-threads", "1",
            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-movflags", "+faststart", *(["-frames:v", "1"] if alleen_een else []), str(doel)]


def main():
    p = plan(); UIT.mkdir(parents=True, exist_ok=True)
    mist = sorted({INFO[n]["png"] for _, n, _ in p if not (BRON / INFO[n]["png"]).exists()})
    if mist: sys.exit(f"beelden missen: {mist[:5]}")
    t = 0
    for k in KNIPPEN:
        c = k[2] - k[1] + 1 + k[3]; print(f"{t / FPS:5.2f} tot {(t + c) / FPS:5.2f} s  {k[0]:32} b{k[1]:04} tot b{k[2]:04}, laatste +{k[3]}"); t += c
    print(f"samen {t} beelden, {t / FPS:.2f} s"); assert 10 <= t / FPS <= 12
    if "--beeld" in sys.argv:                              # persbeeld 3: figuur en verslag, op ware grootte
        Image.open(BRON / INFO[511]["png"]).convert("RGB").crop((460, 78, 1920, 899)).save(Path(__file__).parent / "beeld-3-verslag.jpg", quality=93, subsampling=0); return
    if "--proef" in sys.argv:
        kies = [j for j, (naam, n, _) in enumerate(p) if n in (243, 297, 369, 465, 494, 511, 536, 590, 662)]
        kies = list({(p[j][1]): j for j in kies}.values())
        blad = Image.new("RGB", (640 * 3, 360 * 3))
        for i, j in enumerate(kies):
            f = teken(*p[j]); f.save(UIT / f"proef-{p[j][1]:04}.png"); blad.paste(f.resize((640, 360)), (i % 3 * 640, i // 3 * 360))
        blad.save(UIT / "proef-blad.jpg", quality=90)
        r = subprocess.run(ffmpeg(UIT / "proef-een-beeld.mp4", True), input=teken(*p[kies[1]]).tobytes()); print("ffmpeg, een beeld:", "goed" if r.returncode == 0 else "FOUT"); return
    doel = UIT / "click-bind-clip.mp4"; pr = subprocess.Popen(ffmpeg(doel), stdin=subprocess.PIPE)
    for q in p: pr.stdin.write(teken(*q).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    teken(*p[60]).save(UIT / "click-bind-clip-miniatuur.png"); print("klaar", doel, f"{doel.stat().st_size / 1e6:.1f} MB")


main()
