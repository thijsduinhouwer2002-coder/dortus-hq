"""Vervangers nep-rok voor dortus.com/click-joints/creators/ (hoofdchat 12 dec): stills in plaats van de vier clips,
plus de drie kit-stills. Zelfde namen en maten als live; de clips gaan weg (Thijs: geen video's tot het goed kan).

    python opmaak_creators.py <winkelmap van opmaak_winkels.py> <bgC.png 1200x1200> <bgD.png 1080x1920> <uitmap>

Maakt: click-joints-en-16x9.jpg, click-joints-ja-16x9.jpg, click-joints-ja-1x1.jpg (= de winkelbeelden),
poster-en-9x16.jpg en poster-ja-9x16.jpg (540x960), poster-en-1x1.jpg en poster-ja-1x1.jpg (540x540),
en de volle maten voor de kit: click-joints-en-9x16.jpg, click-joints-ja-9x16.jpg (1080x1920), click-joints-en-1x1.jpg (1200x1200).
"""
import os
import shutil
import sys

from PIL import Image, ImageDraw, ImageFont  # noqa: F401 (ImageFont voor de geërfde F)

HIER = os.path.dirname(os.path.abspath(__file__))
W, C, D, U = sys.argv[1:5]
os.makedirs(U, exist_ok=True)
_src = open(os.path.join(HIER, "opmaak_winkels.py"), encoding="utf-8").read()
exec(_src[_src.index("GEEL = "):_src.index("a = Image.open(A)")])  # noqa: S102  zelfde letters, kleuren en hulpjes

for oud, nieuw in (("2026-12-12-eerste-16x9-en-1920x1080.jpg", "click-joints-en-16x9.jpg"),
                   ("2026-12-12-eerste-16x9-ja-1920x1080.jpg", "click-joints-ja-16x9.jpg"),
                   ("2026-12-12-eerste-vierkant-ja-1200x1200.jpg", "click-joints-ja-1x1.jpg")):
    shutil.copy(os.path.join(W, oud), os.path.join(U, nieuw)); print(nieuw)


def bewaar_u(im, naam, maat=None):
    im = im.convert("RGB")
    if maat: im = im.resize(maat, Image.LANCZOS)
    im.save(os.path.join(U, naam), quality=92); print(naam, im.size)


d = Image.open(D).convert("RGBA"); c = Image.open(C).convert("RGBA")
assert d.size == (1080, 1920) and c.size == (1200, 1200)
for taal in ("en", "ja"):
    im = d.copy()
    lg = Image.new("RGBA", im.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(lg)
    for y in range(760): d2.line((0, y, im.width, y), fill=(10, 8, 6, int(120 * (1 - y / 760))))
    im.alpha_composite(lg); dr = ImageDraw.Draw(im)
    if taal == "en":
        y = tekst(dr, 540, 150, "Your avatar.", F(SBF, 112), WIT, 11) + 22
        y = tekst(dr, 540, y, "In your hand.", F(SBF, 112), GEEL, 11) + 60
        y = pil(dr, 540, y, "Click Joints Pro", F(SBF, 72)) + 36
        tekst(dr, 540, y, "No Blender experience needed", F(SBF, 44), WIT, 6)
        label(im, "Render", F(SBF, 40), 60, 1800)
    else:
        y = tekst(dr, 540, 150, "あなたのアバターを、", F(JF, 90), WIT, 10) + 24
        y = tekst(dr, 540, y, "その手に。", F(JF, 132), GEEL, 12) + 60
        y = pil(dr, 540, y, "Click Joints Pro", F(SBF, 72)) + 36
        tekst(dr, 540, y, "Blender未経験でもOK", F(JF, 48), WIT, 6)
        label(im, "レンダー", F(JF, 40), 60, 1800)
    bewaar_u(im, f"click-joints-{taal}-9x16.jpg")
    bewaar_u(im, f"poster-{taal}-9x16.jpg", (540, 960))
    # vierkant
    im = c.copy(); schaduw(im, 640, sterk=110); dr = ImageDraw.Draw(im)
    if taal == "en":
        y = tekst(dr, 330, 330, "Your avatar.", F(SBF, 92), WIT, 9) + 20
        y = tekst(dr, 330, y, "In your hand.", F(SBF, 92), GEEL, 9) + 60
        y = pil(dr, 330, y, "Click Joints Pro", F(SBF, 58)) + 30
        tekst(dr, 330, y, "No Blender experience needed", F(SBF, 32), WIT, 5)
        label(im, "Render", F(SBF, 36), 36, 1110)
        bewaar_u(im, "click-joints-en-1x1.jpg")
        bewaar_u(im, "poster-en-1x1.jpg", (540, 540))
    else:
        bewaar_u(Image.open(os.path.join(U, "click-joints-ja-1x1.jpg")), "poster-ja-1x1.jpg", (540, 540))
