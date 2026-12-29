"""Tegel voor het Maker Pack in de huisstijl van organisatie/codex/thumbnails."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parents[1] / 'organisatie/codex/thumbnails'))
import maak
S = maak.S


def beeld(bg, slug):
    laag = bg.copy()
    maak.zet(laag, maak.bronbeeld('kit_bundel'), 160, 438, 600)
    im = ImageEnhance.Brightness(maak.bronbeeld('schild')).enhance(1.25)
    maak.zet(bg, im, 452, 420, 158, -24)
    m = Image.new('L', bg.size)
    ImageDraw.Draw(m).polygon([(0, 0), (385*S, 0), (285*S, 600*S), (0, 600*S)], 255)
    bg.paste(laag, mask=m)
    ImageDraw.Draw(bg).line([(345*S, 240*S), (285*S, 600*S)], fill=maak.INK, width=8*S)
    ImageDraw.Draw(bg).text((300*S, 196*S), '2 Blender add-ons + your first model prepared',
                            font=maak.letter(21), anchor='mm', fill='#ffd36b')


maak.beeld = beeld
maak.OUT_ORIG, maak.OUT = maak.OUT, HIER
_bron = maak.bronbeeld


def bronbeeld(naam):
    im = Image.open(maak.OUT_ORIG / 'bron' / (naam + '.webp')).convert('RGBA')
    return im.crop(im.getbbox())


maak.bronbeeld = bronbeeld
maak.tegel('maker-pack', 'Maker Pack', '', '#ffd36b')
