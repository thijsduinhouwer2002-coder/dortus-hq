# PRO-WINKEL-1812: hoofdbeeld, miniatuur en slicerbeeld voor Click Joints Pro met avatar D.
# Alleen bestaande beelden uit ontwerp/pro-avatar-kit-d/beelden/, PIL, geen nieuwe render, geen AI.
# Gebruik: python maak.py   (vanuit de repo-wortel of vanuit deze map)
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HIER = os.path.dirname(os.path.abspath(__file__))
WORTEL = os.path.abspath(os.path.join(HIER, '..', '..', '..', '..'))
BEELD = os.path.join(WORTEL, 'ontwerp', 'pro-avatar-kit-d', 'beelden')
FIG = os.path.join(BEELD, 'proef', 'kit-d-figuur-r4.png')
SLICER = os.path.join(BEELD, 'kit-d-slicer.png')
OVERZICHT = os.path.join(BEELD, 'kit-d-1920x1080.jpg')
F = 'C:/Windows/Fonts/'
GOUD = (255, 205, 96)
WIT = (250, 246, 255)
GRIJS = (205, 192, 222)


def font(n, s):
    return ImageFont.truetype(F + n, s)


def achtergrond(w, h):
    bg = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(bg)
    a, b = (62, 40, 88), (30, 19, 48)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    return bg


def figuur():
    im = Image.open(FIG).convert('RGBA')
    return im.crop(im.getbbox())


def uitgetrokken():
    """De 10 delen van D uit elkaar, uit de bestaande overzichtsplaat (Blender-render, Exploded view).
    De achtergrond daar is een rustig verloop van links naar rechts; die schatten we per rij uit twee
    lege kolommen en halen we weg, zodat alleen de figuur overblijft."""
    import numpy as np
    im = np.asarray(Image.open(OVERZICHT).convert('RGB')).astype(np.float32)
    x0, y0, x1, y1 = 800, 395, 1320, 915
    l = im[y0:y1, x0 - 6:x0 - 2].mean(axis=1)
    r = im[y0:y1, x1 + 2:x1 + 6].mean(axis=1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    bg = l[:, None, :] * (1 - t) + r[:, None, :] * t
    stuk = im[y0:y1, x0:x1]
    verschil = np.abs(stuk - bg).max(axis=2)
    a = np.clip((verschil - 7) / 18, 0, 1)
    voor = np.clip((stuk - (1 - a[..., None]) * bg) / np.maximum(a[..., None], 1e-3), 0, 255)
    rgba = np.dstack([voor, a * 255]).astype(np.uint8)
    f = Image.fromarray(rgba, 'RGBA')
    return f.crop(f.getbbox())


def plak_figuur(bg, fig, x, y, hoogte, schaduw=True):
    f = fig.resize((round(fig.width * hoogte / fig.height), hoogte), Image.LANCZOS)
    if schaduw:
        sw = int(f.width * 1.3)
        sh = max(8, hoogte // 28)
        s = Image.new('L', bg.size, 0)
        ImageDraw.Draw(s).ellipse([x + f.width // 2 - sw // 2, y + hoogte - sh // 2,
                                   x + f.width // 2 + sw // 2, y + hoogte + sh // 2], fill=150)
        s = s.filter(ImageFilter.GaussianBlur(hoogte // 60 + 2))
        bg.paste((12, 6, 22), (0, 0), s)
    bg.paste(f, (x, y), f)
    return f.width


def tekst_mid(d, cx, y, t, f, fill):
    d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=fill)


def pil(d, x, y, t, f, S, rand=GOUD, tekst=GOUD):
    w = d.textlength(t, font=f)
    bb = f.getbbox(t)
    hh = bb[3] - bb[1]
    p = 6 * S
    d.rounded_rectangle([x, y, x + w + 2 * p, y + hh + 2 * p - S], radius=(hh + 2 * p) // 2, outline=rand, width=max(1, S))
    d.text((x + p, y + p - bb[1] - S // 2), t, font=f, fill=tekst)


def hoofdbeeld(S):
    W, H = 390 * S, 488 * S
    bg = achtergrond(W, H)
    d = ImageDraw.Draw(bg)
    fn = font('segoeuib.ttf', 17 * S)
    x = 20 * S
    d.text((x, 18 * S), 'Click Joints Pro', font=fn, fill=WIT)
    x2 = x + d.textlength('Click Joints Pro', font=fn)
    d.text((x2, 18 * S), '  ·  Blender add-on', font=font('seguisb.ttf', 17 * S), fill=GOUD)
    fk = font('segoeuib.ttf', 27 * S)
    d.text((20 * S, 50 * S), 'Turn your VRoid avatar', font=fk, fill=WIT)
    d.text((20 * S, 84 * S), 'into jointed STL parts', font=fk, fill=WIT)
    fig = uitgetrokken()
    hoogte = 336 * S
    fw = round(fig.width * hoogte / fig.height)
    plak_figuur(bg, fig, W // 2 - fw // 2, 128 * S, hoogte, schaduw=False)
    d = ImageDraw.Draw(bg)
    pil(d, 20 * S, 446 * S, 'Digital preview', font('seguisb.ttf', 13 * S), S)
    return bg


def miniatuur(S):
    W = H = 120 * S
    bg = achtergrond(W, H)
    d = ImageDraw.Draw(bg)
    f = font('segoeuib.ttf', 15 * S)
    tw = d.textlength('Click Joints Pro', font=f)
    x = (W - tw) / 2
    d.text((x, 4 * S), 'Click Joints ', font=f, fill=WIT)
    d.text((x + d.textlength('Click Joints ', font=f), 4 * S), 'Pro', font=f, fill=GOUD)
    fig = uitgetrokken()
    # bovenlijf van de uiteengetrokken D: haar, kraag, nekkogel en de losse bovenarmen naast de romp
    bov = fig.crop((100, 0, 332, 262))
    hoogte = 98 * S
    fw = round(bov.width * hoogte / bov.height)
    plak_figuur(bg, bov, (W - fw) // 2, H - hoogte, hoogte, schaduw=False)
    return bg


def slicerbeeld(S):
    W, H = 390 * S, 488 * S
    bg = achtergrond(W, H)
    d = ImageDraw.Draw(bg)
    d.text((20 * S, 18 * S), 'Click Joints Pro', font=font('segoeuib.ttf', 17 * S), fill=WIT)
    d.text((20 * S + d.textlength('Click Joints Pro', font=font('segoeuib.ttf', 17 * S)), 18 * S),
           '  ·  Blender add-on', font=font('seguisb.ttf', 17 * S), fill=GOUD)
    d.text((20 * S, 50 * S), 'See the parts in the slicer', font=font('segoeuib.ttf', 27 * S), fill=WIT)
    # bouwvlak uit de onbewerkte PrusaSlicer-opname, alleen bijgesneden en vergroot
    sl = Image.open(SLICER).convert('RGB').crop((560, 400, 1290, 930))
    bw = 366 * S
    bh = round(sl.height * bw / sl.width)
    sl = sl.resize((bw, bh), Image.LANCZOS)
    m = Image.new('L', sl.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=12 * S, fill=255)
    by = 96 * S
    bg.paste(sl, (12 * S, by), m)
    d = ImageDraw.Draw(bg)
    fs = font('segoeui.ttf', 13 * S)
    d.text((20 * S, by + bh + 10 * S), 'PrusaSlicer 2.7.2 · MK4 · PLA · 0.2 mm layers', font=fs, fill=GRIJS)
    # D als kleine referentie
    fig = figuur()
    hh = 120 * S
    fw = round(fig.width * hh / fig.height)
    fx = W - 24 * S - fw
    plak_figuur(bg, fig, fx, H - hh - 22 * S, hh)
    d = ImageDraw.Draw(bg)
    fr = font('segoeui.ttf', 13 * S)
    rx = fx - 8 * S
    for i, t in enumerate(['The same avatar,', 'posed in Blender']):
        d.text((rx - d.textlength(t, font=fr), H - 74 * S + i * 17 * S), t, font=fr, fill=GRIJS)
    pil(d, 20 * S, 446 * S, 'Digital preview', font('seguisb.ttf', 13 * S), S)
    return bg


def telefoon(beelden, uit):
    # eenvoudige telefoonkader-proef: elk beeld op 390 px breed in een kader van 430 breed
    kw, kh = 430, 900
    vel = Image.new('RGB', (kw * len(beelden) + 40 * (len(beelden) + 1), kh + 80), (235, 235, 240))
    d = ImageDraw.Draw(vel)
    for i, (naam, im) in enumerate(beelden):
        x = 40 + i * (kw + 40)
        d.rounded_rectangle([x, 40, x + kw, 40 + kh], radius=48, fill=(20, 20, 24))
        d.rounded_rectangle([x + 20, 60, x + 20 + 390, 40 + kh - 20], radius=30, fill=(255, 255, 255))
        d.text((x + 36, 90), 'Store page', font=font('segoeuib.ttf', 16), fill=(30, 30, 30))
        vel.paste(im, (x + 20, 120))
        y = 120 + im.height + 14
        d.text((x + 36, y), 'Click Joints Pro', font=font('segoeuib.ttf', 18), fill=(30, 30, 30))
        d.text((x + 36, y + 26), '$19', font=font('segoeui.ttf', 16), fill=(60, 60, 60))
        d.text((x + 36, kh + 50), naam, font=font('segoeui.ttf', 14), fill=(90, 90, 90))
    vel.save(uit)


if __name__ == '__main__':
    h2 = hoofdbeeld(2)
    h2.save(os.path.join(HIER, 'hoofdbeeld-780x976.png'))
    h1 = h2.resize((390, 488), Image.LANCZOS)
    h1.save(os.path.join(HIER, 'hoofdbeeld-390.png'))
    m4 = miniatuur(4)
    m4.save(os.path.join(HIER, 'miniatuur-480.png'))
    m1 = m4.resize((120, 120), Image.LANCZOS)
    m1.save(os.path.join(HIER, 'miniatuur-120.png'))
    s2 = slicerbeeld(2)
    s2.save(os.path.join(HIER, 'slicer-780x976.png'))
    s1 = s2.resize((390, 488), Image.LANCZOS)
    s1.save(os.path.join(HIER, 'slicer-390.png'))
    telefoon([('Main image, 390 px', h1), ('Second image, 390 px', s1)], os.path.join(HIER, 'proef-telefoon.png'))
    # miniatuur op ware grootte en 4x vergroot (naaste buur) om de pixels te beoordelen
    v = Image.new('RGB', (120 + 480 + 60, 520), (235, 235, 240))
    v.paste(m1, (20, 20))
    v.paste(m1.resize((480, 480), Image.NEAREST), (160, 20))
    v.save(os.path.join(HIER, 'proef-miniatuur.png'))
    print('klaar')


def hoofdbeeld_pose(S, label='Digital preview'):
    """Proef B (PRO-BEELDEN vervolg): zelfde kop en achtergrond, de losse D naast dezelfde D in pose."""
    W, H = 390 * S, 488 * S
    bg = achtergrond(W, H)
    d = ImageDraw.Draw(bg)
    fn = font('segoeuib.ttf', 17 * S)
    d.text((20 * S, 18 * S), 'Click Joints Pro', font=fn, fill=WIT)
    d.text((20 * S + d.textlength('Click Joints Pro', font=fn), 18 * S), '  ·  Blender add-on',
           font=font('seguisb.ttf', 17 * S), fill=GOUD)
    fk = font('segoeuib.ttf', 27 * S)
    d.text((20 * S, 50 * S), 'Turn your VRoid avatar', font=fk, fill=WIT)
    d.text((20 * S, 84 * S), 'into jointed STL parts', font=fk, fill=WIT)
    voet = 470 * S
    pose = figuur()
    ph = 340 * S
    pw = round(pose.width * ph / pose.height)
    px = W - 18 * S - pw
    plak_figuur(bg, pose, px, voet - ph, ph)
    los = uitgetrokken()
    lw = px - 14 * S - 8 * S
    lh = round(los.height * lw / los.width)
    plak_figuur(bg, los, 8 * S, voet - lh - 40 * S, lh, schaduw=False)
    d = ImageDraw.Draw(bg)
    pil(d, 20 * S, 446 * S, label, font('seguisb.ttf', 13 * S), S)
    return bg



def hoofdbeeld_gelijk(S, label='Blender software · No physical figure'):
    """Proef D (PRO-BEELDEN, fc1d9581e1): proef C, maar de geposeerde D even hoog als de losse D.
    Hoogte = dichte figuur (alfa boven 100), van kruin tot voet; beide op dezelfde voetlijn."""
    W, H = 390 * S, 488 * S
    bg = achtergrond(W, H)
    d = ImageDraw.Draw(bg)
    fn = font('segoeuib.ttf', 17 * S)
    d.text((20 * S, 18 * S), 'Click Joints Pro', font=fn, fill=WIT)
    d.text((20 * S + d.textlength('Click Joints Pro', font=fn), 18 * S), '  ·  Blender add-on',
           font=font('seguisb.ttf', 17 * S), fill=GOUD)
    fk = font('segoeuib.ttf', 27 * S)
    d.text((20 * S, 50 * S), 'Turn your VRoid avatar', font=fk, fill=WIT)
    d.text((20 * S, 84 * S), 'into jointed STL parts', font=fk, fill=WIT)
    hoog = 290 * S
    voet = 436 * S

    def dicht(f):
        return f.split()[3].point(lambda v: 255 if v > 100 else 0).getbbox()

    los = uitgetrokken()
    lb = dicht(los)
    kl = hoog / (lb[3] - lb[1])
    lh = round(los.height * kl)
    lw = round(los.width * kl)
    pose = figuur()
    pb = dicht(pose)
    kp = hoog / (pb[3] - pb[1])
    ph = round(pose.height * kp)
    pw = round(pose.width * kp)
    px = W - 18 * S - pw
    plak_figuur(bg, pose, px, voet - round(pb[3] * kp), ph)
    plak_figuur(bg, los, 8 * S, voet - round(lb[3] * kl), lh, schaduw=False)
    d = ImageDraw.Draw(bg)
    pil(d, 20 * S, 446 * S, label, font('seguisb.ttf', 13 * S), S)
    return bg, (lw, pw)


if __name__ == '__main__':
    b2 = hoofdbeeld_pose(2)
    b2.save(os.path.join(HIER, 'proef-b-pose-780x976.png'))
    b2.resize((390, 488), Image.LANCZOS).save(os.path.join(HIER, 'proef-b-pose-390.png'))
    # Proef C (PRO-BEELDEN, 1e15f26e0c): proef B met alleen een ander label
    c2 = hoofdbeeld_pose(2, 'Blender software · No physical figure')
    c2.save(os.path.join(HIER, 'proef-c-label-780x976.png'))
    c2.resize((390, 488), Image.LANCZOS).save(os.path.join(HIER, 'proef-c-label-390.png'))
    d2, maten = hoofdbeeld_gelijk(2)
    d2.save(os.path.join(HIER, 'proef-d-gelijk-780x976.png'))
    d2.resize((390, 488), Image.LANCZOS).save(os.path.join(HIER, 'proef-d-gelijk-390.png'))
    print('proef D breedtes (2x):', maten)
