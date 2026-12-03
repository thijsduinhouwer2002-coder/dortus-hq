#!/usr/bin/env python3
"""regisseur-55 (3 dec, Short gratis Click Joints: pen in de taille van de tekenpop, Exploded view, bovenlijf echt 90° gedraaid met R Z, zonder stem): kopie van montage54.py; eerste stuk is het eindbeeld van dezelfde opname (antwoord in beeld bij de hookvraag, Daan kan #787).
Oud: regisseur-54 (3 dec, Short gratis Click Joints: knie van de tekenpop voorbij de grens gebogen, botsing rood, terug binnen het bereik, zonder stem): kopie van montage53.py met nieuwe zinnen, zonder loepen.
Oud: regisseur-53 (2 dec, Short gratis Click Joints: knie van de tekenpop, dan echte klik 3MF en Export 3MF, zonder stem): kopie van montage52.py met nieuwe zinnen en loepen op de knop STL/3MF en de echte melding.
Oud: regisseur-52 (2 dec, Short gratis Click Joints: STL in meters, Convert to mm, elleboog groen, zonder stem): kopie van montage51.py met een loep op de echte waarschuwing en de echte melding (Daan kan #776) en een bijna dichte tekstband.
Oud: regisseur-51 (2 dec, Short gratis Click Joints: schouder rood, elleboog groen, houten tekenpop, zonder stem): kopie van montage50.py met nieuwe zinnen en een knip tussen schouder en elleboog.\nOud: regisseur-50 (2 dec, Short gratis Click Joints over de knie van de houten tekenpop, zonder stem): kopie van montage49.py met nieuwe zinnen.
Oud: regisseur-49 (2 dec, Short gratis Click Joints over de heup, zonder stem): kopie van montage48.py met nieuwe zinnen.
Oud: regisseur-48 (2 dec, Short gratis Click Joints over de elleboog, zonder stem): kopie van montage47.py; hook 2,7 s, "Click Install" vanaf de beweging naar de knop (Daan kan #766). Oud: regisseur-47 (2 dec, Short gratis Click Joints over de speling, zonder stem): kopie van montage46.py met nieuwe zinnen
(Clearance, gemeten speling, been ±19° gezet en van opzij). Oud: regisseur-46 (2 dec, Short gratis Click Joints, zonder stem): montage van stl46.py, kopie van montage41.py met\nDaans C1 en C3 (#606): eerste 1,0 s stilstand eraf (C1), rood ±1,7 s in beeld, dan terug in het groen, draaien, echte klik op Export STL.\nOud (regisseur-41):
Kopie van regisseur-40/montage40.py met Daans K1 en K2 uit #591: het stuk Get Extensions is ±6,6 s in plaats van 10 s
(klik op Get Extensions, zoeken, Install op de rij, alles in één beeld) en de band staat daar midden in het lege deel
van het venster (y 1450) zodat hij de lijst en de knop Install niet bedekt. Inzoomen kan niet: de rij met Install loopt
over de hele breedte van 1080 px.
De opname loopt in één Blender-sessie: eerst A (de echte installatie: Edit > Preferences > Get Extensions, zoeken,
Install), dan B (een knie met kogel op de robot). In de film staat B eerst (de hook), dan A (de weg om het te krijgen),
dan 2,5 s eindbeeld "Free in Blender / Get Extensions > Click Joints" zonder prijs en zonder link.
Tekst, muispijl en muziek zoals regisseur-39 (functies uit montage39.py).
    python3 montage40.py <opnamemap> <muziek.mp3> <muziek_begin_s> <uit.mp4> poppins
    python3 montage40.py --eerste <opnamemap> <uit.jpg> poppins"""
import json
import math
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "regisseur-39"))
import montage39 as M  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 48000
EIND_SEC, OVER_SEC = 2.5, 0.2
# stukken uit de opname, in filmvolgorde: (van deel, tot deel)
STUKKEN = [("eind-1.2", "eind"), ("B_zoom-0.1", "B_kijk+1.4"), ("knop Get Extensions-0.4", "A_klaar+1.2")]
ZOOM_STUK = 2             # in dit stuk staat de band hoger (K2)
BAND_Y_ZOOM = 1450
# (deel[+/-s], regels): elke zin staat tot de volgende begint (binnen zijn stuk)
ZINNEN = [
    ("eind-1.2", ["Want the waist", "to turn?"]),
    ("B_pin-0.5", ["Pick Pin:", "it turns on one axis"]),
    ("knop Place joint-0.35", ["One click:", "Place joint"]),
    ("B_uitslag+0.3", ["{fit}:", "wall {wand} mm"]),
    ("B_pen_zoom+0.2", ["Exploded view:", "there is the pin"]),
    ("B_uitvink-0.2", ["Exploded view off:", "back in place"]),
    ("B_kies-0.3", ["Now turn", "the upper body"]),
    ("B_draai_klaar+0.1", ["It turns", "around the pin"]),
    ("knop Get Extensions-0.4", ["Free in Blender:", "Get Extensions"]),
    ("A_zoek", ["Search", "\"Click Joints\""]),
    ("A_naar_install", ["Click Install"]),
]
LOEPEN = []
BRON = {"WIG": [150, 1090, 570, 1270]}
BAND_ALFA = 255   # r52: band dicht, zodat er geen Blender-melding door schemert (Daan kan #776)


def band(naam, regels, y=None):
    y = M.BOVEN_Y if y is None else y
    tekst = M.tekst_png(naam, regels, 100 if len(regels) > 1 else 104, y)
    b_ = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(b_).rounded_rectangle((24, y - 150, W - 24, y + 150), radius=34, fill=(10, 10, 12, BAND_ALFA))
    return Image.alpha_composite(b_, tekst)


def loep(im, bron, my, breed):
    """Uitvergroting van een echt stuk van hetzelfde beeld (niets nagetekend), met gele rand; vóór de muispijl, zodat die de tekst niet bedekt."""
    x0, y0, x1, y1 = bron
    st = im.crop((x0, y0, x1, y1))
    hoog = int(round((y1 - y0) * breed / (x1 - x0)))
    st = st.resize((breed, hoog), Image.LANCZOS)
    px, py = (W - breed) // 2, my - hoog // 2
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([px - 10, py - 10, px + breed + 10, py + hoog + 10], radius=18, fill=(255, 196, 40))
    im.paste(st, (px, py))


def tijd_van(d, k):
    for teken in "+-":
        if teken in k[1:]:
            naam_, _, s_ = k.rpartition(teken)
            if naam_ in d:
                return d[naam_] + (float(s_) if teken == "+" else -float(s_))
    return d[k]


def eindbeeld(naam, achter):
    """Eindbeeld: vervaagd laatste beeld, naam, FREE, de echte weg in Blender. Niets in de knoppenkolom rechts."""
    bg = achter.filter(ImageFilter.GaussianBlur(22))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (14, 16, 20)), 0.62)
    d = ImageDraw.Draw(bg)

    def mid(t, f, y, fill):
        w_ = d.textlength(t, font=f)
        d.text(((W - w_) / 2, y), t, font=f, fill=fill)
    mid("Click Joints", M.font(naam, 150), 430, (255, 255, 255))
    mid("FREE in Blender", M.font(naam, 104), 640, (255, 196, 40))
    f3 = M.font(naam, 60)
    regels = ["Get Extensions", "> Click Joints"]
    bw = max(d.textlength(r, font=f3) for r in regels)
    px, py = (W - bw) / 2, 900
    d.rounded_rectangle([px - 50, py - 30, px + bw + 50, py + 2 * 78 + 10], radius=36, fill=(255, 196, 40))
    for j, r in enumerate(regels):
        d.text(((W - d.textlength(r, font=f3)) / 2, py + j * 78), r, font=f3, fill=(20, 20, 24))
    mid("Edit > Preferences > Get Extensions", M.font(naam, 44), 1150, (205, 212, 222))
    return bg


def stuk_beelden(pad, a, b):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(pad), "-vf", f"select='between(n\\,{a}\\,{b - 1})'",
                          "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    k, laatste = W * H * 3, None
    for _ in range(b - a):
        bb = p.stdout.read(k)
        if len(bb) < k:
            bb = laatste
        laatste = bb
        yield bb
    p.stdout.close()
    p.wait()


def plan(film):
    d = film["delen"]
    m = film["metingen"]
    vul = {"na": f"{m.get('maat_na_mm', 0):.0f}", "wand": f"{m.get('cj_wand_mm') or 0:.2f}", "fit": {"groen": "Good fit", "oranje": "Tight fit"}.get(m.get("cj_passing"), "?"),
           "buig": f"±{m.get('bends', '?')}°",
           "gemeten": (f"gap {m['speling_gemeten']:.2f} mm, measured" if m.get("speling_gemeten") is not None
                       else f"gap {m.get('speling', 0):.2f} mm")}
    stukken = [(int(round(tijd_van(d, a) * FPS)), int(round(tijd_van(d, b) * FPS))) for a, b in STUKKEN]
    # filmbeeld van elk opnamebeeld
    def film_i(n_opn):
        t = 0
        for a, b in stukken:
            if a <= n_opn < b:
                return t + n_opn - a
            t += b - a
        raise ValueError(n_opn)
    van = [film_i(int(round(tijd_van(d, z[0]) * FPS))) for z in ZINNEN]
    n = sum(b - a for a, b in stukken)
    zinnen = [[r.format(**vul) for r in z[1]] for z in ZINNEN]
    return stukken, van, n, zinnen


def main():
    naam = sys.argv[-1]
    pl = M.pijl()
    if sys.argv[1] == "--eerste":
        opn, uit = Path(sys.argv[2]), Path(sys.argv[3])
        film = json.loads((opn / "film.json").read_text())
        stukken, van, n, zinnen = plan(film)
        a = stukken[0][0]
        b = next(stuk_beelden(opn / "scherm-ruw.ts", a, a + 1))
        im = Image.frombytes("RGB", (W, H), b)
        mu = M.muis_lees(opn).get(a)
        if mu:
            im.paste(pl, (mu[0] - 2, mu[1] - 2), pl)
        laag = band(naam, zinnen[0])
        im.paste(laag, (0, 0), laag)
        im.save(uit, quality=92)
        return
    opn, muziek, begin, uit = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3]), Path(sys.argv[4])
    film = json.loads((opn / "film.json").read_text())
    stukken, van, n, zinnen = plan(film)
    zoom_van = sum(b - a for a, b in stukken[:ZOOM_STUK])
    lagen = [(van[j], van[j + 1] if j + 1 < len(van) else n,
              band(naam, zinnen[j], y=BAND_Y_ZOOM) if van[j] >= zoom_van else band(naam, zinnen[j]))
             for j in range(len(zinnen))]
    d_ = film["delen"]

    def film_t(k):
        n_opn = int(round(tijd_van(d_, k) * FPS))
        t = 0
        for a, b in stukken:
            if a <= n_opn < b:
                return t + n_opn - a
            t += b - a
        raise ValueError(k)
    loepen = [(film_t(v), film_t(t), bron, my, br) for v, t, bron, my, br in LOEPEN]
    muis = M.muis_lees(opn)
    n_eind = int(round(EIND_SEC * FPS))
    totaal = (n + n_eind) / FPS
    tmp = uit.with_suffix(".beeld.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
    i, im, laatst = 0, None, None
    for si, (a, b) in enumerate(stukken):
        laatst = None
        for k, bb in enumerate(stuk_beelden(opn / "scherm-ruw.ts", a, b)):
            im = Image.frombytes("RGB", (W, H), bb)
            for lv, lt, bron, my, breed in loepen:
                if lv <= i < lt:
                    loep(im, BRON[bron], my, breed)
            mu = muis.get(a + k, laatst)
            if mu is not None:
                im.paste(pl, (mu[0] - 2, mu[1] - 2), pl)
                laatst = mu
            for v, t, laag in lagen:
                if v <= i < t:
                    al = 1.0 if v == 0 else min(1.0, (i - v + 1) / 3.0)
                    if al < 1.0:
                        laag = laag.copy()
                        laag.putalpha(laag.getchannel("A").point(lambda x, al=al: int(x * al)))
                    im.paste(laag, (0, 0), laag)
            enc.stdin.write(im.tobytes())
            i += 1
    kaart = eindbeeld(naam, im)
    kaart.save(uit.with_suffix(".eind.jpg"), quality=92)
    n_over = int(round(OVER_SEC * FPS))
    for j in range(n_eind):
        enc.stdin.write((Image.blend(im, kaart, (j + 1) / (n_over + 1)) if j < n_over else kaart).tobytes())
    enc.stdin.close()
    enc.wait()
    dec = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{begin:.3f}", "-i", str(muziek), "-t", f"{totaal + 0.2:.2f}",
                          "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    mu_ = np.frombuffer(dec, np.float32).reshape(-1, 2).copy()
    ns = int(totaal * SR)
    mix = np.zeros((ns, 2), np.float32)
    mix[:min(ns, len(mu_))] = mu_[:ns]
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
    print(json.dumps({"duur": round(totaal, 2), "stukken": stukken,
                      "zinnen": [[z, round(v / FPS, 2)] for z, v in zip(zinnen, van)]}))


if __name__ == "__main__":
    main()
