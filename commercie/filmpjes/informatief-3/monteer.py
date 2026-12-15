#!/usr/bin/env python3
"""Montage informatief-2 tot -5 (kopie van informatief-1b). python monteer.py <tijdlijn.json> <beeldenmap> <stem.wav> <uit.mp4> [contactblad.jpg]
Beelden: schermafdrukken van het echte Blender-venster (opname.py), midden 9:16 uitgesneden en naar 1080x1920.
Erop, zoals het voorbeeld (../voorbeeld-blendervitals/LEESMIJ.md): grote witte toetsknoppen bovenin op het moment
van gebruik, één woord tegelijk in het midden (wit met zwarte rand) precies op de stem. Geluid: alleen de stem."""
import glob, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HIER, "..", "regisseur-31", "fonts", "Poppins-ExtraBold.ttf")
W, H, FPS = 1080, 1920, 30
TL = json.load(open(sys.argv[1], encoding="utf8"))
BEELD, STEM, UIT = sys.argv[2], sys.argv[3], sys.argv[4]
BLAD = sys.argv[5] if len(sys.argv) > 5 else None
F_WOORD = ImageFont.truetype(FONT, 96)
F_TOETS = ImageFont.truetype(FONT, 60)
F_TOETS_K = ImageFont.truetype(FONT, 46)

# getal en eenheid als één woordkaart ("5 MM"): whisper geeft ze vaak dezelfde tijd, dan viel het getal weg (keuring 15 dec)
EENHEID = ("mm", "mm,", "mm.", "mm:", "degrees", "degrees,", "degrees.")
_ws = []
for _w in TL["woorden"]:
    if _ws and _w["w"].lower() in EENHEID and _w["zin"] == _ws[-1]["zin"] and _ws[-1]["w"][:1].isdigit():
        _ws[-1] = dict(_ws[-1], w=_ws[-1]["w"].rstrip(".,:") + " " + _w["w"])
        continue
    _ws.append(dict(_w))
WOORDEN = _ws

# toetsrijen: (van, tot, rij, toetsen)
script = json.load(open(os.path.join(HIER, "script.json"), encoding="utf8"))
RIJEN = []
for i, z in enumerate(TL["zinnen"]):
    ws = [w for w in TL["woorden"] if w["zin"] == i]
    for rij, (k, toetsen) in enumerate(script["zinnen"][i]["toetsen"]):
        RIJEN.append((ws[k]["t"] - 0.05, z["tot"], rij, toetsen))


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def toets(lbl, s):
    """Witte toetsknop (of muis) als RGBA, schaal s."""
    if lbl == "muis":
        b, h = 120, 180
        im = Image.new("RGBA", (b + 20, h + 26), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((10, 18, b + 10, h + 18), 58, fill=(0, 0, 0, 90))
        d.rounded_rectangle((10, 8, b + 10, h + 8), 58, fill=(242, 242, 242, 255), outline=(200, 200, 200, 255), width=3)
        d.pieslice((10, 8, b + 10, 8 + 2 * 58), 180, 270, fill=(120, 170, 235, 255))   # linkerknop ingedrukt
        d.rectangle((10, 8 + 58, 10 + b // 2, 8 + 75), fill=(120, 170, 235, 255))
        d.line((10 + b // 2, 8, 10 + b // 2, 8 + 75), fill=(170, 170, 170, 255), width=4)
        d.line((10, 8 + 75, b + 10, 8 + 75), fill=(170, 170, 170, 255), width=4)
        d.rounded_rectangle((10 + b // 2 - 9, 26, 10 + b // 2 + 9, 62), 9, fill=(150, 150, 150, 255))
    else:
        b = 150 if len(lbl) == 1 else 250
        h = 140
        im = Image.new("RGBA", (b + 20, h + 26), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((10, 18, b + 10, h + 18), 22, fill=(0, 0, 0, 110))
        d.rounded_rectangle((10, 10, b + 10, h + 10), 22, fill=(188, 188, 188, 255))
        d.rounded_rectangle((10, 4, b + 10, h + 2), 22, fill=(246, 246, 246, 255), outline=(210, 210, 210, 255), width=2)
        f = F_TOETS if len(lbl) == 1 else F_TOETS_K
        d.text((10 + b / 2, 4 + h / 2 - 2), lbl, font=f, fill=(70, 70, 70, 255), anchor="mm")
    if s < 0.999:
        im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    return im


def plak_midden(dst, im, cx, cy):
    dst.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def beeld(n, bron):
    t = n / FPS
    src = Image.open(bron).convert("RGB")
    bw = round(src.height * 9 / 16)
    x0 = (src.width - bw) // 2
    im = src.crop((x0, 0, x0 + bw, src.height)).resize((W, H), Image.LANCZOS).convert("RGBA")
    for van, tot, rij, toetsen in RIJEN:
        if van <= t < tot:
            s = 0.75 + 0.25 * ease((t - van) / 0.12)
            kn = [toets(k, s) for k in toetsen]
            gap = 24
            tw = sum(k.width for k in kn) + gap * (len(kn) - 1)
            x = W / 2 - tw / 2
            cy = 330 + rij * 190
            for k in kn:
                plak_midden(im, k, x + k.width / 2, cy); x += k.width + gap
    ws = [w for w in WOORDEN if w["t"] <= t]
    if ws and t < TL["duur"] - 0.05:
        wd = ws[-1]["w"].rstrip(".,:").upper()
        d = ImageDraw.Draw(im)
        d.text((W / 2, 1160), wd, font=F_WOORD, fill=(255, 255, 255, 255), anchor="mm", stroke_width=9, stroke_fill=(0, 0, 0, 255))
    return im.convert("RGB")


def main():
    fs = sorted(glob.glob(os.path.join(BEELD, "b*.png")))
    tmp = UIT + ".frames"
    os.makedirs(tmp, exist_ok=True)
    for n, f in enumerate(fs):
        beeld(n, f).save(os.path.join(tmp, "f%04d.jpg" % n), quality=93)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%04d.jpg"),
                    "-i", STEM, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", UIT], check=True)
    if BLAD:   # contactblad: één beeld per seconde, twee rijen zoals elke-seconde.jpg
        ps = [Image.open(os.path.join(tmp, "f%04d.jpg" % min(len(fs) - 1, s * FPS))) for s in range(int(len(fs) / FPS) + 1)]
        k = (len(ps) + 1) // 2; tw, th = 200, 356
        c = Image.new("RGB", (tw * k, th * 2), (0, 0, 0))
        for i, p in enumerate(ps):
            c.paste(p.resize((tw, th), Image.LANCZOS), ((i % k) * tw, (i // k) * th))
        c.save(BLAD, quality=88)
    for f in glob.glob(os.path.join(tmp, "*.jpg")):
        os.remove(f)
    os.rmdir(tmp)


main()
