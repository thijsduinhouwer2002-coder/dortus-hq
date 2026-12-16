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


def bronbeeld(naam):
    if naam == 'split':
        im = foto('producten/blender-splitser/winkel/split-pro-beeld/bron/full3_c.png')
    else:
        im = Image.open(OUT / 'bron' / (naam + '.webp')).convert('RGBA')
    return im.crop(im.getbbox())


def zet(bg, im, x, y, breedte, hoek=0):
    w = round(breedte*S)
    h = round(w*im.height/im.width)
    if im.height < 1000 or w > im.width or h > im.height:
        raise ValueError(f'Bron te klein: {im.size} voor {(w,h)}')
    print(f'  onderwerp {im.width}x{im.height} -> {w}x{h} vóór draaiing')
    im = im.resize((w, h), L)
    im = Image.merge('RGBA', (*im.convert('RGB').filter(
        ImageFilter.UnsharpMask(radius=1, percent=35, threshold=4)).split(), im.getchannel('A')))
    if hoek:
        im = im.rotate(hoek, Image.Resampling.BICUBIC, expand=True)
    loc = (round(x*S-im.width/2), round(y*S-im.height/2))
    schaduw = Image.new('L', bg.size)
    schaduw.paste(im.getchannel('A'), (loc[0]+7, loc[1]+24))
    bg.paste('#060818', (0, 0, *bg.size), schaduw.filter(ImageFilter.GaussianBlur(20)).point(lambda p:p*.56))
    bg.alpha_composite(im, loc)


def beeld(bg, slug):
    print(slug)
    if slug == 'click-joints-pro':
        zet(bg, bronbeeld('kit_uit'), 300, 410, 644)
    elif slug == 'click-joints-free':
        zet(bg, bronbeeld('zenn-delen'), 367, 425, 633, -12)
    elif slug == 'click-bind':
        zet(bg, bronbeeld('bind'), 233, 465, 515)
    elif slug == 'pose-and-print-bundle':
        laag = bg.copy()
        zet(laag, bronbeeld('kit_bundel'), 155, 411, 644)
        zet(bg, bronbeeld('bind'), 351, 448, 460)
        m = Image.new('L',bg.size)
        ImageDraw.Draw(m).polygon([(0,0),(392*S,0),(257*S,600*S),(0,600*S)],255)
        bg.paste(laag,mask=m)
        ImageDraw.Draw(bg).line([(345*S,209*S),(257*S,600*S)],fill=INK,width=8*S)
    elif slug == 'free-vroid-figure':
        zet(bg, bronbeeld('kit_figuur'), 305, 520, 415)
    elif slug == 'click-cuts':
        im = ImageEnhance.Brightness(bronbeeld('schild')).enhance(1.25)
        zet(bg, im, 300, 400, 180, -32)
    elif slug == 'split-pro':
        im = ImageEnhance.Brightness(bronbeeld('split')).enhance(1.22)
        zet(bg, im, 305, 397, 140, -22)
    elif slug == 'cosplay-sword':
        im = ImageEnhance.Brightness(bronbeeld('sword')).enhance(1.65)
        zet(bg, im, 300, 395, 566, 24)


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
        d.line([(round((300+v*math.cos(a))*S),round((480+v*math.sin(a))*S)) for v in (270,280 if i%40==0 else 274)],fill=rand,width=3)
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
    im=bg.convert('RGB')
    for px in (1200,120):
        pad=OUT/f'{slug}-{px}.png'
        im.resize((px,px),L).save(pad,optimize=True)
        assert pad.stat().st_size<1000000
    return im


REEKS = [
    ('click-joints-pro','Click Joints','Pro','#ff9855'),
    ('click-joints-free','Click Joints','Free','#61ebc5'),
    ('click-bind','Click Bind','','#88acff'),
    ('pose-and-print-bundle','Pro + Bind','Bundle','#ffd36b'),
    ('free-vroid-figure','VRoid Figure','Free','#fc98bd'),
    ('click-cuts','Click Cuts','','#ff836e'),
    ('split-pro','Split','Pro','#69deff'),
    ('cosplay-sword','Cosplay Sword','Free','#d1ed68'),
]

if __name__ == '__main__':
    onbekend=set(sys.argv[1:])-{kaart[0] for kaart in REEKS}
    if onbekend:
        sys.exit(f'Onbekend product {onbekend}')
    for kaart in REEKS:
        if len(sys.argv)==1 or kaart[0] in sys.argv[1:]:
            tegel(*kaart)

    if all((OUT/f'{slug}-{px}.png').exists() for slug,*_ in REEKS for px in (120, 1200)):
        for px in (120, 400):
            blad=Image.new('RGB',(4*px+5*12, 2*px+3*12),'#edeef3')
            for i,(slug,*_) in enumerate(REEKS):
                im=Image.open(OUT/f'{slug}-{1200 if px==400 else px}.png')
                blad.paste(im.resize((px,px),L),(12+(i%4)*(px+12),12+(i//4)*(px+12)))
            blad.save(OUT/f'overzicht-{px}.jpg',quality=95,subsampling=0)
