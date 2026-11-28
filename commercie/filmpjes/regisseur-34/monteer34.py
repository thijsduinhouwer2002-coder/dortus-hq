#!/usr/bin/env python3
"""Montage Short Pro "STL zonder rig" (regisseur-34, Regisseur 28 nov 2026): staand 1080x1920.

Zelfde montage als regisseur-32/monteer_lang.py (stem op t=0 onder de echte opname, echte muispijl uit muis.txt,
grote Poppins-ondertitels op de gemeten zinnen, zacht tikje per echte klik, geen muziek of ondergrond), met:
- staand formaat, ondertitels breder en groter, onderin boven de rand;
- de hook "Got an STL with no rig?" groot bovenin vanaf beeld 1 tot het eind van zin 2 (zin 1 krijgt dan geen
  aparte ondertitel, die zou hetzelfde zeggen).
    python3 monteer34.py <opnamemap> <stemmap> <uit.mp4>
    python3 monteer34.py --controle <uit.mp4> <stemmap>
    python3 monteer34.py --beeld <opnamemap> <stemmap> <sec> <uit.jpg>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent / "regisseur-32"))
import monteer_lang as m  # noqa: E402

m.W, m.H = 1080, 1920
m.GROOT, m.BREED_MAX, m.ONDER_Y = 64, 940, 1690
HOOK = "Got an STL with no rig?"
HOOK_GROOT, HOOK_Y = 84, 190


def hook_png():
    f = m.font(HOOK_GROOT)
    rs = m.regels(HOOK, f, 980)
    im = Image.new("RGBA", (m.W, m.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lh = int(HOOK_GROOT * 1.18)
    breed = max(d.textlength(r, font=f) for r in rs)
    d.rounded_rectangle([(m.W - breed) / 2 - 34, HOOK_Y - 20, (m.W + breed) / 2 + 34, HOOK_Y + lh * len(rs) + 14],
                        radius=24, fill=(12, 12, 14, 215))
    y = HOOK_Y
    for r in rs:
        d.text(((m.W - d.textlength(r, font=f)) / 2, y), r, font=f, fill=(255, 255, 255), stroke_width=4,
               stroke_fill=(0, 0, 0))
        y += lh
    return im


class Lagen34(m.Lagen):
    def __init__(self, tijden):
        z = tijden["zinnen"]
        self.hook_tot = z[1]["eind"] + 0.25 if len(z) > 1 else 3.0
        rest = dict(tijden, zinnen=z[1:])
        super().__init__(rest)
        self.hook = hook_png()

    def op(self, t):
        uit = super().op(t)
        if t < self.hook_tot:
            uit.insert(0, self.hook)
        return uit


m.Lagen = Lagen34

if __name__ == "__main__":
    {"--controle": m.controle, "--beeld": m.een_beeld}.get(sys.argv[1], m.main)()
