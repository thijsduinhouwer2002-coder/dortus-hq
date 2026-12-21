"""r7 ("One figure. 10 printable parts.") wordt r8: alleen de alinea links verandert. Oud: "cuts your rigged character into 10 parts
with 9 joints" (leest als belofte voor elk model, claimlijst A3). Nieuw: over dit voorbeeld, met "Results vary by model."

    python r8.py <uitmap>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, "../../../../.."))
sys.path.insert(0, os.path.join(REPO, "commercie/plaatsrij/winkelpagina-2026-12-15"))
from pillen_135 import wis  # noqa: E402  zelfde manier van wissen als r7

LETTER = os.path.join(REPO, "../dortus-site/assets/fonts/inter-latin-wght-normal.woff2")
REGELS = ("Figure from rig cut this sample", "character into 10 parts with 9", "joints, each with a bend range.", "Results vary by model.")
for maat, k in (("1920x1080", 1.0), ("2400x1200", 1200 / 1080)):
    im = Image.open(os.path.join(REPO, f"commercie/plaatsrij/winkelpagina-2026-12-15/pro-bewijs-r7-{maat}.jpg")).convert("RGB")
    q = lambda v: round(v * k)  # noqa: E731
    wis(im, q(80), q(700), q(448), q(648))
    f = ImageFont.truetype(LETTER, q(33)); f.set_variation_by_axes([400])
    d = ImageDraw.Draw(im)
    for i, r in enumerate(REGELS):
        d.text((q(90), q(490 + 45 * i)), r, font=f, fill=(205, 192, 218), anchor="ls")
    doel = os.path.join(sys.argv[1], f"pro-bewijs-r8-{maat}.jpg")
    im.save(doel, quality=93, subsampling=0)
    print(doel, im.size, os.path.getsize(doel))
