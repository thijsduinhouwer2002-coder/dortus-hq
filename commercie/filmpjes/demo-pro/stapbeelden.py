"""Quick Start-beelden stap 1 tot 3 uitsnijden en een muispijl tekenen (14 dec 2026).

Gebruik: python stapbeelden.py <map met stap1-install.png, muis.txt en d26.png> <uitmap>
Bronnen: stap 1 uit release demo-pro-stappen (run 49268798965, echte Blender 5.3.0 met Pro 1.2.25); Xvfb neemt de muis
niet op, de plek staat in muis.txt ("<naam> x y") en de pijl tekenen we hier. Stap 2 en 3 mislukten in die run (N-paneel
ging niet open, tab false); stap 3 komt daarom uit de demo zelf: frame 2,6 s van demo-pro-16x9.mp4 (d26.png, gemaakt met
ffmpeg -ss 2.6 -i demo-pro-16x9.mp4 -frames:v 1 d26.png), daar staat de echte muis al in beeld. Stap 2 heeft geen beeld.
"""
import os
import sys

from PIL import Image, ImageDraw

# naam: (links, boven, rechts, onder) op het scherm van 1920x1080, en de breedte van het eindbeeld
VAKKEN = {
    "stap1-install": ("stap1-install.png", (1000, 40, 1570, 420), True),   # Get Extensions, menu met Install from Disk
    "stap3-avatar": ("d26.png", (1000, 110, 1880, 700), False),           # avatar net na import, Rig found, Figure from rig
}
BREED = 600


def pijl(d, x, y, s=1.0):
    """Gewone witte muispijl met zwarte rand, punt op (x, y)."""
    p = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
    p = [(x + a * s, y + b * s) for a, b in p]
    d.polygon(p, fill="white", outline="black", width=max(1, round(s)))


def main(bron, uit):
    muis = {}
    for regel in open(os.path.join(bron, "muis.txt")):
        delen = regel.split()
        if len(delen) == 3 and delen[0].startswith("stap"):
            muis[delen[0]] = (float(delen[1]), float(delen[2]))
    os.makedirs(uit, exist_ok=True)
    for naam, (bestand, vak, met_pijl) in VAKKEN.items():
        im = Image.open(os.path.join(bron, bestand)).convert("RGB")
        uitsnede = im.crop(vak)
        f = BREED / uitsnede.width
        uitsnede = uitsnede.resize((BREED, round(uitsnede.height * f)), Image.LANCZOS)
        if met_pijl and naam in muis:
            mx, my = muis[naam]
            pijl(ImageDraw.Draw(uitsnede), (mx - vak[0]) * f, (my - vak[1]) * f, s=max(1.2, 1.4 * f))
        uitsnede.save(os.path.join(uit, naam + ".png"), optimize=True)
        print(naam, vak, uitsnede.size, muis.get(naam))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
