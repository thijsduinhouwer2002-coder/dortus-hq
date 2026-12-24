"""Deelbeeld (og:image, 1200 x 630) van de gewrichtencheck, Engels en Japans.
  python maak_og.py UITMAP      schrijft og-en.jpg en og-ja.jpg
Bron: bron-vroid-g.png en .json, onze eigen render van VRoid-figuur G (winkelset-2212/renders/3-800x1000, geen nieuwe render).
Rondjes = de echte uitslag van de check op figuur G bij 30 cm: 8 waarschijnlijk, nek niet (haar). Zo deed Pro het ook (LEESMIJ.md van de check).
De plekken van de acht komen uit de json; de nek is met de hand gezet, want daar zit geen gewricht."""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
HIER = Path(__file__).resolve().parent
REPO = next(p for p in HIER.parents if (p / "ontwerp/winkelset/opmaak.py").exists())
sys.path.insert(0, str(REPO / "ontwerp/winkelset")); sys.dont_write_bytecode = True
import opmaak as O

W, H, NACHT, GROEN, GRIJS = 1200, 630, (20, 28, 40), (31, 138, 76), (107, 116, 132)
SCHAAL, X0, Y0 = 0.76, 592, -64  # 800 x 1000 wordt 608 x 760; het hele figuur blijft in beeld
NEK = (0.514, 0.250)
TEKST = {
    "en": dict(kop=[[("Which ", 0), ("joints", 1)], [("will your", 0)], [("VRoid get?", 0)]], maat=78, regel=80, y=222,
               sub="Free check in your browser", ja="likely", nee="probably skipped", render="3D render"),
    "ja": dict(kop=[[("あなたのVRoid、", 0)], [("どこに", 0), ("関節", 1), ("が入る？", 0)]], maat=62, regel=92, y=246,
               sub="ブラウザで無料チェック", ja="入りそう", nee="スキップされそう", render="3Dレンダー"),
}


def rond(laag, p, r, ja):
    def vol(d, ox, oy): d.ellipse((ox, oy, ox + 2 * r * O.SS, oy + 2 * r * O.SS), fill=255)
    laag._plak(p[0] - r, p[1] - r, 2 * r, 2 * r, vol, GROEN if ja else (255, 255, 255))
    laag.ring(p, r, r * .24, (255, 255, 255) if ja else GRIJS)
    if not ja:
        k = r * .36
        for s in (1, -1): laag.lijn((p[0] - k, p[1] - k * s), (p[0] + k, p[1] + k * s), r * .24, GRIJS)


def maak(taal, uit):
    t = TEKST[taal]; beeld = Image.new("RGB", (W, H), NACHT)
    r = Image.open(HIER / "bron-vroid-g.png").convert("RGB"); r = r.resize((round(r.width * SCHAAL), round(r.height * SCHAAL)), Image.LANCZOS)
    u = np.clip(np.arange(r.width) / 170, 0, 1); u = u * u * (3 - 2 * u)  # links loopt de render over in de donkere kleur
    m = Image.fromarray(np.repeat((u * 255).astype(np.uint8)[None, :], r.height, 0))
    beeld.paste(r, (X0, Y0), m)
    laag = O.Laag(W, H); punt = lambda q: (X0 + q[0] * r.width, Y0 + q[1] * r.height)
    for g in json.loads((HIER / "bron-vroid-g.json").read_text())["gewrichten"].values(): rond(laag, punt(g["kind"]), 11, True)
    rond(laag, punt(NEK), 11, False)
    x = 64
    laag.merk(x, 58, 34); laag.tekst(x + 46, 85, "Click Joints", O.Letter(str(O.LETTERS / "bricolage-grotesque-latin-wght-normal.woff2"), 800, -0.022), 31, O.WIT)
    k = O.kopletter(taal); y = t["y"]
    for regel in t["kop"]:
        px = x
        for woord, goud in regel: px += laag.tekst(px, y, woord, k, t["maat"], O.GOUD if goud else O.WIT)
        if px > 690: print("LET OP: kop loopt tot", round(px))
        y += t["regel"]
    lab = lambda s, px, py, maat, kleur: px + laag.tekst(px, py, s, O.labelletter(s), maat, kleur)
    lab(t["sub"], x, y - t["regel"] + 66, 32, O.WIT)
    rond(laag, (x + 13, 526), 13, True); e = lab(t["ja"], x + 38, 535, 26, O.WIT)
    rond(laag, (e + 47, 526), 13, False); lab(t["nee"], e + 72, 535, 26, O.WIT)
    lab(t["render"], x, 590, 19, O.STIL)
    beeld.paste(laag.b, (0, 0), laag.b); beeld.save(uit, quality=90, optimize=True, progressive=True, subsampling=0)
    print(uit, os.path.getsize(uit) // 1024, "kB")


if __name__ == "__main__":
    for taal in TEKST: maak(taal, Path(sys.argv[1]) / f"og-{taal}.jpg")
