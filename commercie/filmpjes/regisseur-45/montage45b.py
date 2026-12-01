#!/usr/bin/env python3
"""r2 na Daan #759 (moet 1): het scrollen door het paneel is weggeknipt (harde knip van kort na de klik op More settings
naar de opname vanaf film.json delen "wiel_klaar"), en dat stuk tot kort na de klik op Assemble clip is ingezoomd op de
knop (zoom op de opname inclusief muis, tekstband erover op gewone grootte). Tijden van de zinnen volgen de knip.
regisseur-45 (#747, Short Click Cuts "Assemble clip"): kopie van regisseur-39/montage39.py, eindbeeld zonder prijs\nmet de link dortus.com/click-cuts. Daarvoor: kopie van
regisseur-35/montage35.py. Anders: geen los eerste beeld vooraf (beeld 1 is de echte opname met de hook), een regel
die met "!" begint is rood (de maat), geen eindtekst over de opname heen maar 2,0 s eindbeeld erachter
("Click Cuts / for Blender / $19 / Link in related video", Iris #557), 0,2 s overvloei.
    python3 montage39.py <opnamemap> <muziek.mp3> <muziek_begin_s> <uit.mp4> poppins
    python3 montage39.py --eerste <opnamemap> <uit.jpg> poppins"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 48000
FONTMAP = Path(__file__).resolve().parent.parent / "regisseur-31" / "fonts"
FONTS = {   # alle drie SIL Open Font License 1.1, uit github.com/google/fonts (ofl/...)
    "tiktok": (FONTMAP / "TikTokSans.ttf", b"ExtraBold"),
    "montserrat": (FONTMAP / "Montserrat.ttf", b"ExtraBold"),
    "poppins": (FONTMAP / "Poppins-ExtraBold.ttf", None),
}
BOVEN_Y = 1690
VOORAF = 0
EIND_SEC, OVER_SEC = 2.0, 0.2
PRIJS = ""
LINK = "dortus.com/click-cuts"
# (vanaf deel, regels): elke zin staat tot de volgende begint; tijden komen uit film.json "delen"
ZINNEN = [   # (deel[+/-s], regels[, y midden]); tijden uit film.json "delen"
    ("start", ["Model too big for your printer?", "!520 mm tall. Bed: 256 mm"]),
    ("knop", ["One click:", "Split to fit"]),
    ("klaar+1.4", ["12 numbered parts,", "all fit the bed"]),
    ("meer", ["Then one more click:", "Assemble clip"]),
    ("speel", ["Every part flies in", "in glue order"]),
    ("speel+4.5", ["Ctrl+F12: a 9:16 video", "of your build"]),
]
BOVEN = [r for z in ZINNEN for r in z[1]]
SLOT = ["Click Cuts,", "add-on for Blender"]
SLOT_SEC = 0.0
SLOT_Y = 1500


def font(naam, grootte):
    pad, stijl = FONTS[naam]
    f = ImageFont.truetype(str(pad), grootte)
    if stijl:
        try:
            f.set_variation_by_name(stijl)
        except Exception:  # noqa: BLE001
            f.set_variation_by_axes([800])
    return f


def tekst_png(naam, regels, grootte, y_mid):
    f = font(naam, grootte)
    rood = [r.startswith("!") for r in regels]
    regels = [r.lstrip("!") for r in regels]
    while max(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(r, font=f) for r in regels) > 980 - 14:
        grootte -= 2
        f = font(naam, grootte)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lh = int(grootte * 1.15)
    y = y_mid - lh * len(regels) / 2
    for r, rd in zip(regels, rood):
        f_ = font(naam, int(grootte * 0.78)) if rd else f
        x = (W - d.textlength(r, font=f_)) / 2
        d.text((x, y + 6), r, font=f_, fill=(0, 0, 0, 150), stroke_width=7, stroke_fill=(0, 0, 0, 150))
        d.text((x, y), r, font=f_, fill=(255, 70, 70) if rd else (255, 255, 255), stroke_width=7, stroke_fill=(12, 12, 12))
        y += lh
    return im


def hook_laag(naam, regels=None, y=BOVEN_Y):
    regels = regels or BOVEN[:1]
    tekst = tekst_png(naam, regels, 100 if len(regels) > 1 else 104, y)
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle((24, y - 150, W - 24, y + 150), radius=34, fill=(10, 10, 12, 200))
    return Image.alpha_composite(band, tekst)


def slot_laag(naam):
    tekst = tekst_png(naam, SLOT, 92, SLOT_Y)
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle((36, 1378, W - 36, 1630), radius=34, fill=(10, 10, 12, 215))
    return Image.alpha_composite(band, tekst)


def eindbeeld(naam, achter):
    """Eindbeeld 2 s: vervaagd laatste beeld van de eigen opname, naam, prijs, gele knop met pijl naar linksonder
    (waar YouTube de gerelateerde video toont), buiten de knoppenkolom rechts (zoals regisseur-36/kaart.py, Daan #518)."""
    import math
    from PIL import ImageFilter
    bg = achter.filter(ImageFilter.GaussianBlur(22))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (14, 16, 20)), 0.62)
    d = ImageDraw.Draw(bg)

    def mid(t, f, y, fill):
        w_ = d.textlength(t, font=f)
        d.text(((W - w_) / 2, y), t, font=f, fill=fill)
    f1 = font(naam, 178)
    mid("Click Cuts", f1, 470, (255, 255, 255))
    mid("add-on for Blender", font(naam, 76), 470 + 178 + 20, (205, 212, 222))
    f3 = font(naam, 70)
    t = LINK
    tw = d.textlength(t, font=f3)
    px, py = (W - tw) / 2, 960
    d.rounded_rectangle([px - 44, py - 24, px + tw + 44, py + 100], radius=40, fill=(255, 196, 40))
    d.text((px, py), t, font=f3, fill=(20, 20, 24))
    return bg


def pijl():
    """Gewone witte muispijl met zwarte rand (zoals de standaardpijl van X en Blender), punt op (2, 2)."""
    s = 1.45 * 1.25
    pts = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
    pts = [(2 + x * s, 2 + y * s) for x, y in pts]
    im = Image.new("RGBA", (44, 44), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon(pts, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2)
    return im


KRUIS = [-1, -1]   # beelden waarin Draw cut loopt (film.json "kruis"): dan toont Blender een kruis als wijzer


def kruis():
    """Kruiswijzer zoals Blender bij Draw cut (cursor_modal_set CROSSHAIR): wit met zwarte rand, midden op (22, 22)."""
    im = Image.new("RGBA", (45, 45), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for w_, kl in ((5, (0, 0, 0, 255)), (2, (255, 255, 255, 255))):
        d.line((22, 2, 22, 17), fill=kl, width=w_)
        d.line((22, 27, 22, 42), fill=kl, width=w_)
        d.line((2, 22, 17, 22), fill=kl, width=w_)
        d.line((27, 22, 42, 22), fill=kl, width=w_)
    return im


KR = None


def beelden(pad, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(pad), "-frames:v", str(n), "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    k, laatste = W * H * 3, None
    for _ in range(n):
        b = p.stdout.read(k)
        if len(b) < k:
            b = laatste
        laatste = b
        yield b
    p.stdout.close()
    p.wait()


def muis_lees(opn):
    muis = {}
    for regel in (opn / "muis.txt").read_text().split("\n"):
        d = regel.split()
        if len(d) == 3:
            muis[int(round(float(d[0]) * FPS))] = (int(d[1]), int(d[2]))
    return muis


def beeld(b, i, n, muis, laatst, boven, slot, pl):
    """boven: lijst (van_beeld, tot_beeld, laag)."""
    im = Image.frombytes("RGB", (W, H), b)
    m = muis.get(i, laatst)
    if m is not None:
        if KRUIS[0] <= i < KRUIS[1]:
            im.paste(KR, (m[0] - 22, m[1] - 22), KR)
        else:
            im.paste(pl, (m[0] - 2, m[1] - 2), pl)
    slot_van = n - int(SLOT_SEC * FPS)
    for van, tot, laag in boven:
        if van <= i < min(tot, slot_van):
            a = 1.0 if van == 0 else min(1.0, (i - van + 1) / 3.0)   # de hook staat vanaf beeld 1 vol
            if a < 1.0:
                laag = laag.copy()
                laag.putalpha(laag.getchannel("A").point(lambda v: int(v * a)))
            im.paste(laag, (0, 0), laag)
    slot_van = n - int(SLOT_SEC * FPS)
    if i >= slot_van:
        a = min(1.0, (i - slot_van) / 8.0)
        laag = slot.copy()
        laag.putalpha(laag.getchannel("A").point(lambda v: int(v * a)))
        im.paste(laag, (0, 0), laag)
    return im, m


KNIP_NA = 0.40     # s na de klik op More settings blijft in beeld
ZOOM = 1.9
ZOOM_IN, ZOOM_UIT = 0.25, 0.30
NA_KLIK = 0.45     # s na de klik op Assemble clip blijft ingezoomd


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def zoom_beeld(im, z, cx, cy):
    if z <= 1.001:
        return im
    cw, ch = W / z, H / z
    l = min(max(cx - cw * 0.55, 0), W - cw)
    t = min(max(cy - ch * 0.42, 0), H - ch)
    return im.resize((W, H), Image.LANCZOS, box=(l, t, l + cw, t + ch))


def ring():
    im = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse((6, 6, 114, 114), outline=(255, 196, 40, 255), width=9)
    return im


def main():
    global KR
    KR = kruis()
    if sys.argv[1] == "--eerste":
        opn, uit, naam = Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
        b = next(beelden(opn / "scherm-ruw.ts", 1))
        im, _ = beeld(b, 0, 9999, muis_lees(opn), None, [(0, 9999, hook_laag(naam, ZINNEN[0][1]))],
                      slot_laag(naam), pijl())
        im.save(uit, quality=92)
        return
    opn, muziek, begin, uit, naam = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3]), Path(sys.argv[4]), \
        sys.argv[5]
    film = json.loads((opn / "film.json").read_text())
    d = film["delen"]
    n_ruw = int(round(d["eind"] * FPS))
    klik_meer = [k for k in film["kliks"] if k < d["meer"]][-1]
    a_eind = int(round((klik_meer + KNIP_NA) * FPS))          # eerste ruwe beeld dat weg valt
    b_begin = int(round(d["wiel_klaar"] * FPS))                # eerste ruwe beeld na de knip
    weg = b_begin - a_eind
    z_eind = int(round((d["clipknop"] + NA_KLIK) * FPS))       # ruw: hier is de zoom weer uit
    cx, cy = film["metingen"]["ocr_clip"]
    def uit_t(t):   # ruwe tijd -> filmtijd
        return t if t * FPS < a_eind else t - weg / FPS
    def tijd_van(k):
        for teken in "+-":
            if teken in k[1:]:
                naam_, _, s_ = k.rpartition(teken)
                if naam_ in d:
                    return d[naam_] + (float(s_) if teken == "+" else -float(s_))
        return d[k]
    ruw = list(range(a_eind)) + list(range(b_begin, n_ruw))
    n = len(ruw)
    n_eind = int(round(EIND_SEC * FPS))
    totaal = (n + n_eind) / FPS
    muis = muis_lees(opn)
    slot, pl, rg = slot_laag(naam), pijl(), ring()
    van = [int(round(uit_t(tijd_van(z[0])) * FPS)) for z in ZINNEN]
    boven = [(van[j], van[j + 1] if j + 1 < len(van) else n,
              hook_laag(naam, ZINNEN[j][1], ZINNEN[j][2] if len(ZINNEN[j]) > 2 else BOVEN_Y)) for j in range(len(ZINNEN))]
    tijden = [[ZINNEN[j][1], round(van[j] / FPS, 2)] for j in range(len(ZINNEN))]
    klik_clip = int(round(d["clipknop"] * FPS))
    tmp = uit.with_suffix(".beeld.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
    alle = beelden(opn / "scherm-ruw.ts", n_ruw)
    ruwe = {}
    laatst, im, b = None, None, None
    for r_i, bb in enumerate(alle):
        if r_i not in ruw:
            m = muis.get(r_i)
            laatst = m if m is not None else laatst
            continue
        i = ruw.index(r_i)
        b = bb
        # muis op de echte plek, dan zoom (de muis zoomt mee), dan de tekstband op gewone grootte
        frame = Image.frombytes("RGB", (W, H), b)
        m = muis.get(r_i, laatst)
        if m is not None:
            frame.paste(pl, (m[0] - 2, m[1] - 2), pl)
            if 0 <= r_i - klik_clip < 8:
                frame.paste(rg, (m[0] - 60, m[1] - 60), rg)
        laatst = m
        if b_begin <= r_i < z_eind + int(ZOOM_UIT * FPS):
            if r_i < z_eind:
                z = 1 + (ZOOM - 1) * ease((r_i - b_begin + 1) / (ZOOM_IN * FPS))
            else:
                z = 1 + (ZOOM - 1) * (1 - ease((r_i - z_eind + 1) / (ZOOM_UIT * FPS)))
            frame = zoom_beeld(frame, z, cx, cy)
        for v, t, laag in boven:
            if v <= i < t:
                a = 1.0 if v == 0 else min(1.0, (i - v + 1) / 3.0)
                if a < 1.0:
                    laag = laag.copy()
                    laag.putalpha(laag.getchannel("A").point(lambda q: int(q * a)))
                frame.paste(laag, (0, 0), laag)
        im = frame
        enc.stdin.write(im.tobytes())
    kaart = eindbeeld(naam, Image.frombytes("RGB", (W, H), b))
    kaart.save(uit.with_suffix(".eind.jpg"), quality=92)
    n_over = int(round(OVER_SEC * FPS))
    for j in range(n_eind):
        if j < n_over:
            enc.stdin.write(Image.blend(im, kaart, (j + 1) / (n_over + 1)).tobytes())
        else:
            enc.stdin.write(kaart.tobytes())
    enc.stdin.close()
    enc.wait()

    dec = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{begin:.3f}", "-i", str(muziek), "-t", f"{totaal + 0.2:.2f}",
                          "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    mu = np.frombuffer(dec, np.float32).reshape(-1, 2).copy()
    ns = int(totaal * SR)
    mix = np.zeros((ns, 2), np.float32)
    mix[:min(ns, len(mu))] = mu[:ns]
    fi, fo = int(0.02 * SR), int(0.8 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)[:, None]
    mix[ns - fo:] *= np.linspace(1, 0, fo)[:, None]
    wav = uit.with_suffix(".wav")
    with wave.open(str(wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((np.clip(mix, -0.98, 0.98) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(wav), "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-af", "loudnorm=I=-12:TP=-1.2:LRA=7", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", str(uit)], check=True)
    tmp.unlink()
    wav.unlink()
    print(json.dumps({"duur": round(totaal, 2), "knip": [round(a_eind / FPS, 3), round(b_begin / FPS, 3),
                      round(weg / FPS, 3)], "zoom_tot_ruw": round(z_eind / FPS, 3), "zinnen": tijden}))


if __name__ == "__main__":
    main()
