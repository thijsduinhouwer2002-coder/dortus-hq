#!/usr/bin/env python3
"""regisseur-43 (issue #628, Short Pro "van rig naar printbaar figuur in één knop") zonder stem: kopie van
regisseur-38/montage38.py, met een tweede uitsnede (de lijst STL-bestanden in de bestandskiezer, film.json kiezer_inzet). Eén kaart per stap BOVENIN op een band, op de tijden van stil38.py (tijden.json, zelfde
klok als de opname). Vooraan optioneel 0,5 s eerste beeld ("-" = geen). Achteraan 2,5 s het eindbeeld van de
Beeldmaker (#513, Daan ja 8 #514): naam groot en LINK IN RELATED VIDEO. Muziek Deep Urban (Mixkit 623).
    python3 montage43.py <opnamemap> <muziek.mp3> <muziek_begin_s> <uit.mp4> poppins <eerste_beeld.jpg|-> <tijden.json> <eindbeeld.jpg>"""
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
BOVEN_Y = 330        # bovenin: boven het hoofd van de figuur, de knoppen onderin blijven vrij
VOORAF = 15          # 0,5 s eerste beeld van de Beeldmaker (0 zonder)
# (vanaf stap uit tijden.json [+/-s], regels): elke kaart staat tot de volgende begint. Waar: zie LEESMIJ.md
ZINNEN = [
    ("1", ["Rigged a character", "in Blender?"]),
    ("2", ["Pro reads the", "bone names of your rig"]),
    ("3", ["Click it, then", "Figure from rig"], 1420),   # bovenin zat de band over de knop Figure from rig
    ("4", ["9 joints in one click:", "balls and hinges"]),
    ("5", ["Zoom in", "on the hip"]),
    ("@uiteen", ["Exploded view:", "ball and socket"]),        # op de echte klik (film.json delen)
    ("6", ["Then one click", "on Export STL"]),               # stap 6: tijdens het scrollen naar de knop
    ("@kiezer", ["One STL file", "per part"], 1500),         # bovenin staat de lijst van de bestandskiezer
    ("@kiezer_dicht", ["Print the Fit test first:", "every printer is different"]),
]
BOVEN = [r for z in ZINNEN for r in z[1]]
SLOT = ["Click Joints Pro,", "add-on for Blender"]
SLOT_SEC = 0.0   # geen tekstslot: het eindbeeld van de Beeldmaker komt erachter
EIND_SEC = 2.5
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
    while max(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(r, font=f) for r in regels) > 980 - 14:
        grootte -= 2
        f = font(naam, grootte)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lh = int(grootte * 1.15)
    y = y_mid - lh * len(regels) / 2
    for r in regels:
        x = (W - d.textlength(r, font=f)) / 2
        d.text((x, y + 6), r, font=f, fill=(0, 0, 0, 150), stroke_width=7, stroke_fill=(0, 0, 0, 150))
        d.text((x, y), r, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(12, 12, 12))
        y += lh
    return im


def hook_laag(naam, regels=None, y=BOVEN_Y):
    regels = regels or ZINNEN[0][1]
    tekst = tekst_png(naam, regels, 100 if len(regels) > 1 else 104, y)
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle((24, y - 150, W - 24, y + 150), radius=34, fill=(10, 10, 12, 200))
    return Image.alpha_composite(band, tekst)


def slot_laag(naam):
    tekst = tekst_png(naam, SLOT, 92, SLOT_Y)
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle((36, 1378, W - 36, 1630), radius=34, fill=(10, 10, 12, 215))
    return Image.alpha_composite(band, tekst)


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


INZET = {"van": -1, "tot": -1, "vak": None}   # ronde 2 (Daan #563 C2): de lijst met gewrichten 1 s groot uitgesneden
INZET_Y = 1010
INZET2 = {"van": -1, "tot": -1, "vak": None}   # de lijst STL-bestanden in de bestandskiezer, ±1,3 keer groot


def inzet(im, i, pl, m, Z=None, rechts=50):
    Z = Z or INZET
    """Uitsnede van de echte zijbalk (het vak uit film.json lijst_inzet, met de muis erin) ±1,9 keer groot in het midden."""
    x, y, b, h = Z["vak"]
    b -= rechts   # rechts zit alleen de lege schuifbalk
    uit = im.crop((x, y, x + b, y + h))
    if m is not None and x <= m[0] < x + b and y <= m[1] < y + h:
        uit.paste(pl, (m[0] - 2 - x, m[1] - 2 - y), pl)
    f = min(1.9, 1000 / b, 820 / h)
    uit = uit.resize((int(b * f), int(h * f)), Image.LANCZOS)
    a = min(1.0, (i - Z["van"] + 1) / 4.0, (Z["tot"] - i) / 4.0)
    ox, oy = (W - uit.width) // 2, INZET_Y - uit.height // 2
    rand = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(rand).rounded_rectangle((ox - 10, oy - 10, ox + uit.width + 10, oy + uit.height + 10), radius=18,
                                           fill=(255, 255, 255, int(235 * a)))
    im.paste(rand, (0, 0), rand)
    masker = Image.new("L", uit.size, int(255 * a))
    im.paste(uit, (ox, oy), masker)


def beeld(b, i, n, muis, laatst, boven, slot, pl):
    """boven: lijst (van_beeld, tot_beeld, laag)."""
    im = Image.frombytes("RGB", (W, H), b)
    m = muis.get(i, laatst)
    in_inzet = bool(INZET["vak"]) and INZET["van"] <= i < INZET["tot"]
    if in_inzet:
        inzet(im, i, pl, m)
    if INZET2["vak"] and INZET2["van"] <= i < INZET2["tot"]:   # de echte wijzer blijft ook in de kiezer zelf
        inzet(im, i, pl, None, INZET2, 0)
    if m is not None and not in_inzet:
        if KRUIS[0] <= i < KRUIS[1]:
            im.paste(KR, (m[0] - 22, m[1] - 22), KR)
        else:
            im.paste(pl, (m[0] - 2, m[1] - 2), pl)
    slot_van = n - int(SLOT_SEC * FPS)
    for van, tot, laag in boven:
        if van <= i < min(tot, slot_van):
            a = 1.0 if van == 0 else min(1.0, (i - van + 1) / 3.0)
            if a < 1.0:
                laag = laag.copy()
                laag.putalpha(laag.getchannel("A").point(lambda v: int(v * a)))
            im.paste(laag, (0, 0), laag)
    slot_van = n - int(SLOT_SEC * FPS)
    if SLOT_SEC > 0 and i >= slot_van:
        a = min(1.0, (i - slot_van) / 8.0)
        laag = slot.copy()
        laag.putalpha(laag.getchannel("A").point(lambda v: int(v * a)))
        im.paste(laag, (0, 0), laag)
    return im, m


def main():
    global KR
    KR = kruis()
    if sys.argv[1] == "--eerste":
        opn, uit, naam = Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
        # optioneel 5e argument: seconde in de opname (proef 4: de losse heup met kogels in plaats van de bestandskiezer)
        k = int(round(float(sys.argv[5]) * FPS)) if len(sys.argv) > 5 else 0
        for i, b in enumerate(beelden(opn / "scherm-ruw.ts", k + 1)):
            pass
        im, _ = beeld(b, k, 9999, muis_lees(opn), None, [(0, 9999, hook_laag(naam))],
                      slot_laag(naam), pijl())
        im.save(uit, quality=92)
        return
    opn, muziek, begin, uit, naam = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3]), Path(sys.argv[4]), \
        sys.argv[5]
    global VOORAF
    eerste = None
    if sys.argv[6] != "-":
        eerste = Image.open(sys.argv[6]).convert("RGB").resize((W, H), Image.LANCZOS)
    else:
        VOORAF = 0
    stappen = json.loads(Path(sys.argv[7]).read_text())["zinnen"]
    film = json.loads((opn / "film.json").read_text())
    if len(film.get("kruis", [])) == 2:
        KRUIS[:] = film["kruis"]
    if film.get("lijst_inzet"):
        t0, t1, vak = film["lijst_inzet"]
        INZET.update(van=int(round(t0 * FPS)), tot=int(round(t1 * FPS)), vak=vak)
    if film.get("kiezer_inzet"):
        t0, t1, vak = film["kiezer_inzet"]
        INZET2.update(van=int(round(t0 * FPS)), tot=int(round(t1 * FPS)), vak=vak)
    n = int(round(film["delen"]["eind"] * FPS))
    eind = Image.open(sys.argv[8]).convert("RGB").resize((W, H), Image.LANCZOS)
    NE = int(round(EIND_SEC * FPS))
    totaal = (n + VOORAF + NE) / FPS
    muis = muis_lees(opn)
    slot, pl = slot_laag(naam), pijl()
    d = {str(z["nr"]): z["begin"] for z in stappen}
    def tijd_van(k):
        if k.startswith("@"):
            return film["delen"][k[1:]]
        for teken in "+-":
            if teken in k[1:]:
                naam_, _, s_ = k.rpartition(teken)
                if naam_ in d:
                    return d[naam_] + (float(s_) if teken == "+" else -float(s_))
        return d[k]
    van = [int(round(tijd_van(z[0]) * FPS)) for z in ZINNEN]
    boven = [(van[j], van[j + 1] if j + 1 < len(van) else n,
              hook_laag(naam, ZINNEN[j][1], ZINNEN[j][2] if len(ZINNEN[j]) > 2 else BOVEN_Y)) for j in range(len(ZINNEN))]
    tijden = [[ZINNEN[j][1], round((van[j] + VOORAF) / FPS, 2)] for j in range(len(ZINNEN))]
    tmp = uit.with_suffix(".beeld.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
    for _ in range(VOORAF):
        enc.stdin.write(eerste.tobytes())
    laatst = None
    for i, b in enumerate(beelden(opn / "scherm-ruw.ts", n)):
        im, laatst = beeld(b, i, n, muis, laatst, boven, slot, pl)
        enc.stdin.write(im.tobytes())
    for _ in range(NE):
        enc.stdin.write(eind.tobytes())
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
    print(json.dumps({"duur": round(totaal, 2), "font": naam, "zinnen": tijden, "slot": SLOT,
                      "muis_beelden": sum(1 for i in range(n) if i in muis)}))


if __name__ == "__main__":
    main()
