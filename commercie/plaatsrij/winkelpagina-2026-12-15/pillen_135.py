"""Gumroad Pro cover (bewijs-r6): de pillen "Elbow: stops at 140°" en "Knee: bends 0° to 120°" vervangen.

Waarom (15 dec): de PNG-cover van Figure from rig (Pro 1.2.16, VRoid) zegt ellebogen en knieen 0-135 (preset, rig
zonder grenzen); dit beeld zei 140 (MakeHuman-rig met eigen grenzen, Pro 1.2.12). In Pro 1.2.29 is het preset voor
Elbow en Knee 135 (betaald/figuur.py PRESETS); heeft de rig een grens, dan neemt Figure from rig die (rig.py, kern
botten.eindstop). Nieuwe pillen: de knie-stop van 120 komt uit deze rig, zonder grens 0 tot 135. Geen 140 meer.

Gebruik: python pillen_135.py <bewijs-r6-1920x1080.jpg> <bewijs-r6-2400x1200.jpg> <Inter.ttf> <uitmap>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

GOUD, PRUIM = (255, 205, 96), (46, 31, 58)
REGELS = ("Knee stop 120°: taken from this rig", "No limit in your rig? 0° to 135°")


def tekst(pad, maat):
    f = ImageFont.truetype(pad, maat)
    f.set_variation_by_name("SemiBold")
    return f


def pil(d, x, y, s, f):  # zelfde maten als opmaak.py
    bx = d.textbbox((0, 0), s, font=f)
    w, h = bx[2] - bx[0], bx[3] - bx[1]
    px, py = int(f.size * 0.55), int(f.size * 0.38)
    d.rounded_rectangle([x, y, x + w + 2 * px, y + h + 2 * py], radius=(h + 2 * py) // 2, fill=GOUD)
    d.text((x + px - bx[0], y + py - bx[1]), s, font=f, fill=PRUIM)
    return x + w + 2 * px


def wis(im, x0, x1, y0, y1):
    """Rechthoek vullen met per kolom een verloop tussen de rij erboven en de rij eronder (achtergrond is glad)."""
    px = im.load()
    for x in range(x0, x1):
        a, b = px[x, y0 - 1], px[x, y1]
        for y in range(y0, y1):
            t = (y - y0 + 1) / (y1 - y0 + 1)
            px[x, y] = tuple(round(a[i] * (1 - t) + b[i] * t) for i in range(3))


def maak(bron, uit, k, font):
    im = Image.open(bron).convert("RGB")
    q = lambda v: round(v * k)  # noqa: E731
    wis(im, q(80), q(700), q(672), q(806))
    d = ImageDraw.Draw(im)
    f = tekst(font, q(26))
    y = q(680)
    breed = [pil(d, q(90), y, REGELS[0], f), pil(d, q(90), y + q(66), REGELS[1], f)]
    im.save(uit, quality=92)
    print(uit, im.size, "pil tot x", breed)


if __name__ == "__main__":
    a169, a21, font, map_ = sys.argv[1:5]
    maak(a169, os.path.join(map_, "pro-bewijs-r7-1920x1080.jpg"), 1.0, font)
    maak(a21, os.path.join(map_, "pro-bewijs-r7-2400x1200.jpg"), 1200 / 1080, font)
