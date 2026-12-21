"""Nieuwe kop "Pro: joints from your rig" (A1) in de acht gratis-vs-pro-bestanden van dortus.com/click-joints/media/.
Zelfde letter, maat en kleur als de oude kop "Pro: the whole figure"; verder verandert er niets aan beeld, geluid of tijden.
Afgeleid van n5-proef/beelden/maak.py deel 3, maar met een bandje over het beeld heen, zodat de frametijden van de GIF gelijk blijven.

    python -I kop_media.py <map met originelen> <uitmap> [.mp4]      (ffmpeg nodig, hooguit 2 draden, één tegelijk)
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont, JpegImagePlugin

BRON, UIT = sys.argv[1:3]
os.makedirs(UIT, exist_ok=True)
LETTER, OUD, NIEUW = "C:/Windows/Fonts/segoeuib.ttf", "Pro: the whole figure", "Pro: joints from your rig"
# naam: (bandje x0, y0, x1, y1), (inkt oude kop x0, x1, bovenkant), kleur, achtergrond; alles gemeten op de originelen
LIG = ((980, 18, 1916, 114), (1128, 1754, 34))
STA = ((20, 806, 1060, 897), (208, 874, 820))
# mp4: het bandje 2 waarden lichter dan gemeten (18, 21, 28); de omzetting naar yuv maakt het weer 2 donkerder
ALLEEN = sys.argv[3] if len(sys.argv) > 3 else ""  # bv. .mp4
PLEK = {
    "gratis-vs-pro.jpg": (*LIG, (161, 231, 195), None),
    "gratis-vs-pro-2x1.jpg": ((980, 14, 1916, 108), (1137, 1744, 30), (160, 231, 195), None),
    "gratis-vs-pro-staand.jpg": (*STA, (161, 231, 196), None),
    "gratis-vs-pro.gif": ((485, 8, 959, 57), (564, 877, 17), (169, 220, 187), (18, 20, 27)),
    "gratis-vs-pro-staand.gif": ((8, 402, 532, 448), (104, 436, 410), (169, 221, 188), (19, 20, 27)),
    "gratis-vs-pro.mp4": (*LIG, (159, 230, 195), (20, 23, 30)),
    "gratis-vs-pro-staand.mp4": (*STA, (160, 229, 195), (20, 23, 30)),
    "gratis-vs-pro-staand-geluid.mp4": (*STA, (160, 229, 195), (20, 23, 30)),
}
meet = ImageDraw.Draw(Image.new("RGB", (8, 8)))


def letter(breed):
    b = lambda n: (lambda q: q[2] - q[0])(meet.textbbox((0, 0), OUD, font=ImageFont.truetype(LETTER, n)))  # noqa: E731
    g = min(range(20, 100), key=lambda n: abs(b(n) - breed))
    return g, ImageFont.truetype(LETTER, g)


for naam, (band, (x0, x1, y), kleur, bg) in PLEK.items():
    if not naam.endswith(ALLEEN):
        continue
    pad, doel = os.path.join(BRON, naam), os.path.join(UIT, naam)
    g, f = letter(x1 - x0 + 1)
    l, t, r, _ = meet.textbbox((0, 0), NIEUW, font=f)
    plek = ((x0 + x1) / 2 - (r - l) / 2 - l, y - t)
    if naam.endswith(".jpg"):
        bron = Image.open(pad); im = bron.convert("RGB"); d = ImageDraw.Draw(im)
        d.rectangle((band[0], band[1], band[2] - 1, band[3] - 1), fill=im.getpixel((band[0] + 4, band[1] + 4)))
        d.text(plek, NIEUW, font=f, fill=kleur)
        im.save(doel, qtables=bron.quantization, subsampling=JpegImagePlugin.get_sampling(bron), progressive=bool(bron.info.get("progressive")))
    else:
        strook = Image.new("RGB", (band[2] - band[0], band[3] - band[1]), bg)
        ImageDraw.Draw(strook).text((plek[0] - band[0], plek[1] - band[1]), NIEUW, font=f, fill=kleur)
        png = doel + ".band.png"; strook.save(png)
        leg = f"[0:v][1:v]overlay={band[0]}:{band[1]}:format=auto"
        ff = ["ffmpeg", "-v", "error", "-y", "-threads", "2", "-i", pad, "-i", png, "-filter_complex_threads", "1"]
        if naam.endswith(".gif"):
            ff += ["-filter_complex", leg + ",split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle",
                   "-fps_mode", "passthrough", "-loop", "0", doel]
        else:
            ff += ["-filter_complex", leg + ",format=yuv420p[v]", "-map", "[v]", "-map", "0:a?", "-c:a", "copy", "-c:v", "libx264", "-preset", "medium",
                   "-crf", "18", "-threads", "2", "-movflags", "+faststart", doel]
        subprocess.run(ff, check=True); os.remove(png)
    print(naam, "letter", g, os.path.getsize(pad), "->", os.path.getsize(doel), flush=True)
