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


def pro_delen():
    """Detail van de echte gekleurde Pro-render, met de nek- en schouderkogels."""
    im = foto('marketing/wachtrij/2026-12-11-figuren-v2.jpg').crop((639, 80, 922, 341))
    # Contouren op drievoudige schaal. De oorspronkelijke tussenruimtes
    # en de schaduwen aan de binnenkant van beide mouwen blijven staan.
    delen = [
        [(315,143),(322,94),(336,70),(357,50),(382,39),(417,31),
         (450,32),(468,40),(491,60),(508,84),(518,124),(524,169),
         (522,212),(505,241),(510,211),(492,245),(493,218),(481,227),
         (458,245),(455,258),(473,285),(459,301),(401,308),(382,292),
         (396,260),(390,251),(367,239),(371,250),(350,229),(352,253),
         (340,245),(322,210)],
        [(0,428),(5,416),(28,415),(10,399),(14,389),(36,397),
         (57,395),(85,399),(95,372),(177,402),(228,413),(242,436),
         (239,460),(224,510),(195,528),(181,513),(146,487),(82,482),
         (79,449),(22,431)],
        [(641,403),(670,414),(777,431),(776,454),(816,474),(839,478),
         (837,492),(815,489),(834,505),(830,517),(803,509),(764,503),
         (742,531),(707,514),(673,510),(644,517),(624,526),(606,496),
         (606,476),(624,426)],
        [(285,783),(290,733),(311,699),(319,617),(304,548),(309,518),
         (288,518),(279,524),(264,525),(252,518),(247,506),(249,494),
         (259,483),(275,481),(289,490),(323,491),(321,456),(342,445),
         (362,440),(365,431),(393,419),(410,423),(410,414),(403,411),
         (402,399),(413,388),(424,387),(437,399),(436,412),(429,416),
         (430,425),(450,420),(478,431),(483,441),(514,454),(514,473),
         (523,491),(549,491),(560,484),(576,483),(589,494),(592,511),
         (580,525),(565,528),(549,519),(536,518),(538,556),(518,636),
         (531,675),(529,700),(553,737),(550,767),(556,783)],
    ]
    alpha = Image.new('L', (im.width*3, im.height*3))
    for poly in delen:
        ImageDraw.Draw(alpha).polygon(poly, 255)
    im.putalpha(alpha.filter(ImageFilter.GaussianBlur(1.4)).resize(im.size, L))
    return im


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
        zet(bg, pro_delen(), 300, 443, 567)
    elif slug == 'click-joints-free':
        zet(bg, kogel(), 364, 425, 633, -12)
    elif slug == 'click-bind':
        zet(bg, arm(), 230, 475, 550)
    elif slug == 'pose-and-print-bundle':
        # Twee echte uitkomsten naast elkaar, gescheiden door een schuine lijn.
        laag=bg.copy()
        zet(laag, pro_delen(), 155, 411, 470)
        zet(bg, arm(), 350, 459, 476)
        m=Image.new('L',bg.size)
        ImageDraw.Draw(m).polygon([(0,0),(392*S,0),(257*S,600*S),(0,600*S)],255)
        bg.paste(laag,mask=m)
        ImageDraw.Draw(bg).line([(345*S,209*S),(257*S,600*S)],fill=INK,width=8*S)
    elif slug == 'free-vroid-figure':
        im=foto('marketing/wachtrij/2026-12-12-huidig-booth-kit-1.jpg').crop((699,215,1024,905))
        im=contour(im,[(24,194),(51,178),(52,167),(111,147),(133,153),(150,141),
            (144,135),(132,139),(117,134),(106,115),(98,84),(99,56),(106,41),
            (122,28),(143,22),(166,24),(185,39),(195,60),(203,102),(202,127),
            (197,101),(191,126),(201,150),(217,147),(257,159),(265,166),(285,173),
            (284,204),(250,203),(245,210),(224,199),(215,248),(216,277),(228,325),
            (219,330),(221,362),(195,458),(118,410),(106,375),(110,326),(103,321),
            (119,277),(119,263),(124,251),(118,202),(109,202),(56,218),(29,212)],1)
        zet(bg,im.crop((0,0,325,342)),306,408,471)
    elif slug == 'no-blender-kit':
        im=foto('marketing/wachtrij/2026-12-11-figuren-v2.jpg').crop((475,58,1080,430))
        r,g,b=np.asarray(im).astype(float).transpose(2,0,1)[:3]
        im=masker(im, (b-r<16)|(r>105)|(g>72)|(r-g<7))
        alpha=im.getchannel('A')
        # Verwijder kleine losse compressieresten buiten het silhouet.
        steun=alpha.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(13))
        im.putalpha(Image.fromarray(np.minimum(np.asarray(alpha),np.asarray(steun))))
        im=im.crop((0,0,605,357))
        zet(bg,im,301,397,580)
    elif slug == 'click-cuts':
        im=foto('ontwerp/cuts-droom/beelden/held-1920x1080.jpg').crop((1338,25,1753,877))
        im=contour(im,[(17,55),(36,36),(60,18),(61,48),(66,48),(66,18),(78,14),(101,14),
            (118,19),(118,51),(125,51),(125,18),(149,29),(181,55),(160,281),
            (154,312),(143,343),(125,380),(118,362),(116,382),(99,404),(91,405),
            (71,385),(69,359),(63,359),(63,379),(46,341),(32,282)],415/200)
        im=ImageEnhance.Brightness(im).enhance(1.32)
        zet(bg,im,300,400,210,-32)
    elif slug == 'split-pro':
        im=foto('producten/blender-splitser/winkel/split-pro-beeld/bron/full3_c.png')
        zet(bg,ImageEnhance.Brightness(im).enhance(1.22),305,397,140,-22)
    elif slug == 'cosplay-sword':
        im=foto('producten/blender-splitser/voorbeeld-zwaard/beelden/zwaard-bed-1600x1200.jpg')
        im=im.crop((89,374,1373,790))
        a=np.asarray(im.convert('RGB')).astype(float)
        im=masker(im,np.ptp(a,axis=2)>19)
        zet(bg,ImageEnhance.Brightness(im).enhance(1.65),300,395,566,24)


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
    ('pose-and-print-bundle','Pro + Bind','Bundle','#ffd36b'),
    ('free-vroid-figure','VRoid Figure','Free','#fc98bd'),
    ('no-blender-kit','No Blender Kit','','#b9a2ff'),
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

    if all((OUT/f'{slug}-{px}.png').exists() for slug,*_ in REEKS for px in (120, 600)):
        for px in (120, 400):
            blad=Image.new('RGB',(3*px+4*12,)*2,'#edeef3')
            for i,(slug,*_) in enumerate(REEKS):
                im=Image.open(OUT/f'{slug}-{600 if px==400 else px}.png')
                blad.paste(im.resize((px,px),L),(12+(i%3)*(px+12),12+(i//3)*(px+12)))
            blad.save(OUT/f'overzicht-{px}.jpg',quality=95,subsampling=0)
