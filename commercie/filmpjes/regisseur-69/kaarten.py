#!/usr/bin/env python3
"""Kaarten voor de kitdienst-Short (#1021, Regisseur 7 dec 2026), staand 1080x1920, uit echte beelden van ons:
- delen.jpg en fittest.jpg: uitsneden van het kitdienst-hoofdbeeld (ontwerp/kitdienst, #1022: render in Blender van de
  echte kit van AvatarSample_D, CC0, door Click Joints Pro);
- uitelkaar.jpg: het echte plaatje "pulled apart" uit release printkit-d-30cm (AvatarSample_D_30cm_exploded.jpg);
- eind.jpg: wat je krijgt, prijs en adres, alles uit de live pagina yttrsb (curl 7 dec).
    python3 kaarten.py <exploded.jpg> <uitmap>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parents[3]
POP = str(R / "commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf")
HOOFD = R / "ontwerp/kitdienst/beelden/kitdienst-1920x1080.jpg"
W, H = 1080, 1920
BOVEN, ONDER = (34, 22, 44), (74, 46, 92)
GEEL = (255, 206, 92)


def achtergrond():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        e = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(BOVEN[i] * (1 - e) + ONDER[i] * e) for i in range(3)))
    return im


def kop(im, regels, y=150, g=78):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(POP, g)
    for i, (t, kleur) in enumerate(regels):
        w = d.textlength(t, font=f)
        d.text(((W - w) / 2, y + i * int(g * 1.2)), t, font=f, fill=kleur)


def voet(im, t, y=1830, g=28):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(POP, g)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=(200, 190, 215))


def plak(im, src, vak, y, breed=1000):
    s = src.crop(vak)
    h = int(s.height * breed / s.width)
    s = s.resize((breed, h), Image.LANCZOS)
    m = Image.new("L", s.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, s.width - 1, s.height - 1), radius=34, fill=255)
    im.paste(s, ((W - breed) // 2, y), m)
    return y + h


def main():
    expl, uit = Path(sys.argv[1]), Path(sys.argv[2])
    uit.mkdir(parents=True, exist_ok=True)
    hb = Image.open(HOOFD).convert("RGB")
    vb = "Example: free VRoid sample avatar (CC0), rendered in Blender"
    im = achtergrond()
    kop(im, [("YOU GET", GEEL), ("STL FILES", (255, 255, 255)), ("FOR EVERY PART", (255, 255, 255))])
    plak(im, hb, (1095, 245, 1870, 680), 600, breed=1040)
    voet(im, vb)
    im.save(uit / "delen.jpg", quality=93)
    im = achtergrond()
    kop(im, [("PLUS A", GEEL), ("FIT TEST", (255, 255, 255)), ("TO PRINT FIRST", (255, 255, 255))])
    plak(im, hb, (1165, 680, 1795, 835), 640, breed=1040)
    voet(im, vb)
    im.save(uit / "fittest.jpg", quality=93)
    im = achtergrond()
    kop(im, [("YOUR FIGURE", GEEL), ("PULLED APART", (255, 255, 255))])
    plak(im, Image.open(expl).convert("RGB"), (150, 60, 1450, 1560), 470, breed=960)
    voet(im, vb)
    im.save(uit / "uitelkaar.jpg", quality=93)
    im = achtergrond()
    kop(im, [("NO BLENDER?", (255, 255, 255)), ("WE MAKE THE KIT.", GEEL)], y=170, g=86)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(POP, 46)
    y = 470
    for t in ["You send your .vrm", "STL parts in millimetres", "Ball joints and hinges", "A fit test to print first",
              "Files within 5 days", "Avatars you made in VRoid Studio"]:
        w = d.textlength(t, font=f) + 70
        d.rounded_rectangle(((W - w) / 2, y, (W + w) / 2, y + 86), radius=43, fill=GEEL)
        d.text(((W - w) / 2 + 35, y + 14), t, font=f, fill=(30, 20, 40))
        y += 112
    f2 = ImageFont.truetype(POP, 120)
    t = "$29"
    d.text(((W - d.textlength(t, font=f2)) / 2, y + 30), t, font=f2, fill=(255, 255, 255))
    # keuring Daan #1201 (kan): eerlijkheidszin groter en wit
    f3 = ImageFont.truetype(POP, 50)
    t = "Files only: we don't print or ship."
    d.text(((W - d.textlength(t, font=f3)) / 2, 1660), t, font=f3, fill=(255, 255, 255))
    im.save(uit / "eind.jpg", quality=93)
    print("kaarten:", sorted(p.name for p in uit.glob("*.jpg")))


if __name__ == "__main__":
    main()
