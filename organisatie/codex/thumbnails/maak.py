"""Gumroad-serie. Vereist Python 3, Pillow, NumPy en een git-checkout."""
from pathlib import Path
from io import BytesIO
from functools import lru_cache
import math
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor, ImageEnhance

OUT = Path(__file__).resolve().parent
S = 2
L = Image.Resampling.LANCZOS
INK = '#0c1020'
WHITE = '#fcfcff'


@lru_cache(None)
def bron(pad):
    return subprocess.check_output(['git', 'show', 'HEAD:' + pad], cwd=OUT)


def foto(pad):
    return Image.open(BytesIO(bron(pad))).convert('RGBA')


@lru_cache(None)
def letter(grootte):
    data = bron('commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf')
    return ImageFont.truetype(BytesIO(data), grootte*S)


def kleur(k):
    return np.array(ImageColor.getrgb(k), dtype='float32')


def rechthoek(x, y, w, h):
    return tuple(round(t*S) for t in (x, y, x+w, y+h))


def masker(im, m, radius=0.9):
    alpha = Image.fromarray(np.uint8(m)*255).filter(ImageFilter.GaussianBlur(radius))
    im.putalpha(alpha)
    return im


def contour(im, punten, schaal):
    a = Image.new('L', im.size)
    ImageDraw.Draw(a).polygon([(round(x*schaal),round(y*schaal)) for x,y in punten], 255)
    im.putalpha(a.filter(ImageFilter.GaussianBlur(1)))
    return im


def zet(bg, im, x, y, breedte, hoek=0):
    w = round(breedte*S)
    im = im.resize((w, round(w*im.height/im.width)), L)
    if hoek:
        im = im.rotate(hoek, Image.Resampling.BICUBIC, expand=True)
    loc = (round(x*S-im.width/2), round(y*S-im.height/2))
    schaduw = Image.new('L', bg.size)
    schaduw.paste(im.getchannel('A'), (loc[0]+7, loc[1]+24))
    bg.paste('#060818', (0, 0, *bg.size), schaduw.filter(ImageFilter.GaussianBlur(20)).point(lambda p:p*.56))
    bg.alpha_composite(im, loc)


def kop():
    im = foto('commercie/plaatsrij/eerlijk-hoofd/eerlijk-hoofd-en-1200x1200.jpg').crop((0,0,1200,796))
    a = np.asarray(im.convert('RGB')).astype(float)
    return masker(im, (a[:,:,0]>66) & (a[:,:,0]+6>=a[:,:,2]))


def kogel():
    im = foto('commercie/plaatsrij/beelden/zenn/zenn-delen.png')
    r,g,b = np.asarray(im).astype(float).transpose(2,0,1)[:3]
    return masker(im, (g-r>7)|(r>68)).crop((105,108,1200,790))


def arm():
    im = foto('producten/bind-to-rig/winkel/superhive/g2-arm-omhoog.jpg').crop((1600,230,2400,1100))
    return contour(im,[(51,161),(54,158),(88,157),(120,153),(132,155),(148,154),
        (148,148),(168,149),(188,146),(192,140),(184,140),(180,128),(180,105),
        (185,92),(193,85),(201,82),(212,83),(221,88),(228,99),(230,110),
        (229,134),(220,135),(219,146),(228,149),(234,130),(241,126),(244,127),
        (250,116),(251,104),(257,87),(263,68),(263,58),(267,40),(269,38),
        (269,56),(270,56),(270,70),(266,76),(263,107),(261,117),(254,133),
        (258,140),(248,157),(245,169),(238,180),(230,203),(231,213),
        (239,233),(236,240),(249,278),(160,278),(173,240),(169,236),(179,215),
        (179,200),(175,175),(164,173),(150,175),(149,166),(118,167),(88,164),
        (83,166),(76,165),(70,162)],2).crop((94,70,550,550))


def beeld(bg, slug):
    if slug == 'click-joints-pro':
        zet(bg, kop(), 300, 393, 671)
    elif slug == 'click-joints-free':
        zet(bg, kogel(), 364, 425, 633, -12)
    elif slug == 'click-bind':
        zet(bg, arm(), 230, 475, 550)


def tegel(slug, naam, label, tint):
    y,x = np.ogrid[:600*S,:600*S]
    x,y = x/S,y/S
    c = kleur(tint)
    r = np.hypot(x-300,y-480)
    basis = kleur(INK) + np.clip(1-r/450,0,1)[:,:,None]*c*.15
    verloop = np.clip((x*.55+y-320)/600,0,1)
    vlak = c[None,None,:]*(1-.47*verloop[:,:,None])+kleur('#151631')*verloop[:,:,None]*.6
    bg = Image.fromarray(np.uint8(np.clip(np.where((r<253)[:,:,None],vlak,basis),0,255))).convert('RGBA')
    d = ImageDraw.Draw(bg)
    rand = tuple(np.uint8(c*.48+kleur(INK)*.52))
    d.ellipse(rechthoek(30,210,540,540),outline=rand,width=2)
    for i in range(0,360,5):
        a = math.radians(i)
        d.line([(round((300+v*math.cos(a))*S),round((480+v*math.sin(a))*S)) for v in (270,280 if i%30==0 else 274)],fill=rand,width=3)
    beeld(bg,slug)
    for j in range(3):
        x0=33+14*j
        d.polygon([(x*S,y*S) for x,y in [(x0,58),(x0+9,33),(x0+19,33),(x0+10,58)]],fill=tint)
    d.text((89*S,46*S),'DORTUS',font=letter(29),anchor='lm',fill=WHITE)
    d.text((564*S,46*S),'Render',font=letter(26),anchor='rm',fill='#c5ccdf')
    extra=letter(39).getlength(label)/S+47 if label else 0
    size=next(v for v in range(96,30,-1) if letter(v).getlength(naam)/S+extra<=543)
    breed=letter(size).getlength(naam)/S
    links=(600-breed-extra)/2
    d.text((round(links*S),132*S),naam,font=letter(size),fill=WHITE,anchor='lm')
    if label:
        x0=links+breed+14
        d.rounded_rectangle(rechthoek(x0,101,extra-14,62),radius=14*S,fill=tint)
        d.text((round((x0+(extra-14)/2)*S),132*S),label,font=letter(39),fill=INK,anchor='mm')
    im=bg.convert('RGB').resize((600,600),L)
    for px in (600,120):
        pad=OUT/f'{slug}-{px}.png'
        im.resize((px,px),L).save(pad,optimize=True)
        assert pad.stat().st_size<1000000
    return im


REEKS = [
    ('click-joints-pro','Click Joints','Pro','#ff9855'),
    ('click-joints-free','Click Joints','Free','#61ebc5'),
    ('click-bind','Click Bind','','#88acff'),
]

if __name__ == '__main__':
    for kaart in REEKS:
        if len(sys.argv)==1 or kaart[0] in sys.argv[1:]:
            tegel(*kaart)
