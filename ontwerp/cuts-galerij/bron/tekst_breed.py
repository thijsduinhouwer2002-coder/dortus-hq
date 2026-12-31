"""Tekstlaag voor breed.py (31 dec 2026): python3 tekst_breed.py <render.png> <json> <uitmap> <fontmap> <icoon.svg>

Zelfde huisstijl als tekst_bed.py, waar font(), icoon(), regels() en schaduwtekst() vandaan komen. Aantallen en maten uit <json>.
"""
import json
import os
import sys

from PIL import Image, ImageDraw

bron = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tekst_bed.py")).read().rsplit("\nmain()", 1)[0]
exec(compile(bron, "tekst_bed.py", "exec"))  # noqa: S102
NAMEN = {"carved_wooden_elephant": "Elephant", "marble_bust_01": "Bust", "jug_01": "Jug"}
m = json.load(open(META))
assert all(x["alle_passen"] and not x["deel_kwijt"] and x["pennen"] for x in m["modellen"]), m
img = Image.open(RENDER).convert("RGBA").resize((W, H), Image.LANCZOS)
verloop = Image.new("L", (W, H), 0)
dv = ImageDraw.Draw(verloop)
for x in range(900):
    dv.line([(x, 0), (x, H)], fill=int(190 * (1 - x / 900) ** 1.2))
img = Image.composite(Image.new("RGBA", (W, H), NACHT + (255,)), img, verloop)
onder = max(x["vak_delen"][3] for x in m["modellen"])
fb = font("Inter.ttf", 36, "SemiBold")
for x in m["modellen"]:
    x0, x1 = x["vak_delen"][:2]
    schaduwtekst(img, ((x0 + x1) / 2 * W, onder * H + 14), f"{NAMEN[x['model']]}: {x['stukken']} parts", fb, GOUD, schaduw=5, anchor="ma")
x, y = 110, 215
img.alpha_composite(icoon(84), (x, y))
schaduwtekst(img, (x + 104, y + 42), "Click Cuts", font("Bricolage.ttf", 64, "Bold"), CREME, anchor="lm")
y += 150
for r, kl in (("Not just", CREME), ("figures.", GOUD)):
    schaduwtekst(img, (x, y), r, font("Bricolage.ttf", 128, "ExtraBold"), kl)
    y += 146
y += 30
for r in regels("An elephant, a bust and a jug, cut to fit the printer. With holes for pins in the cuts.",
                font("Inter.ttf", 44, "Medium"), 620):
    schaduwtekst(img, (x, y), r, font("Inter.ttf", 44, "Medium"), ZACHT, schaduw=6)
    y += 62
y += 36
maat = {f"{max(d['maat_mm']):g}" for d in m["modellen"]}
assert len(maat) == 1, maat
schaduwtekst(img, (x, y), f"Each {maat.pop()} mm long or tall", font("Inter.ttf", 38, "SemiBold"), GOUD, schaduw=6)
schaduwtekst(img, (x, y + 58), f"Bambu Lab A1, {m['bed_mm']:g} mm bed. 3D render.", font("Inter.ttf", 32, "Medium"), ZACHT, schaduw=5)
img = img.convert("RGB")
img.crop((0, 75, 2400, 1275)).save(os.path.join(UIT, "breed-2400x1200.jpg"), quality=92)
img.resize((1920, 1080), Image.LANCZOS).save(os.path.join(UIT, "breed-1920x1080.jpg"), quality=92)
