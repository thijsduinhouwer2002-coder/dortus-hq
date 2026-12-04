#!/usr/bin/env python3
"""Regisseur 67 (4 dec 2026, #864): Pro-Short VRoid-avatar, kopie van montage66.py met plan67.json. Regisseur 66 (4 dec 2026): Pro-Short hond KNIE, kopie van montage65.py met plan66.json. Regisseur 64 (4 dec 2026): Pro-Short tekenpop elleboog, kopie van montage63.py met plan65.json. Regisseur 63 (4 dec 2026): Pro-Short houten tekenpop, kopie van montage62.py met plan63.json. Regisseur 62 (4 dec 2026): Pro-Short enkels (More bones), kopie van montage61.py met plan62.json. Regisseur 61 (3 dec 2026): Pro-Short introweek, kopie van montage60.py met plan61.json. Regisseur 59 (3 dec 2026): Pro-Short knie van opzij tot de stop (kopie van montage58.py, plan59.json). Regisseur 56: Pro-Short elleboog met eindstop. Kopie van regisseur-44/hook_v8c.py; anders: aan het eind
het eindbeeld met prijs (eindbeeld56.jpg, EIND_SEC) in plaats van de studio-render, en render_tekst ligt over het
laatste stuk van de opname. Muziek blijft die van v8c (Mixkit, al gekeurd).
    python3 montage56.py <opnamemap> <muziek.mp3 (Mixkit 623)> <uit.mp4> <eindbeeld.jpg>

Oorspronkelijk: Hook-variant van de TikTok van 1 dec (v8c, Click Joints Pro 'van rig naar figuur'), issue #704, Regisseur 1 dec 2026.
Patroon 2 uit marketing/hooks-onderzoek.md: eindresultaat eerst, dan "this is how".
Opmerkingen van de hoofdchat (#704) verwerkt:
1. geen reclamezin maar de belofte die je ziet: het gekleurde figuur in pose draait al in beeld 0;
2. tekst wisselt per moment (resultaat, actie, knie, rood, pose) in plaats van 9 s dezelfde zin;
3. inzoomen op wat telt (het figuur, de knie), zoals makers dat in de montage doen; geen half leeg grijs beeld;
4. stem van Max: voorleestekst staat in stem.txt; tot die er is, bouwt dit de stille versie met de muziek van v8c.
De opname is echt (regisseur-30b/proces8.py onder Xvfb, echte muis, Pro van main); de zoom is alleen uitsnijden.
    python3 hook_v8c.py <opnamemap> <v8c.mp4 voor eindrender en muziek> <uit.mp4> [stem.mp3]"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
V8C_RENDER_VAN = 10.433      # in v8c begint de studio-render hier (montage8: weergave 11,133 s min 0,7 s)
V8C_RENDER_SEC = 5.5


def font(g):
    for f in (FONT, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, g)
        except OSError:
            continue
    return ImageFont.load_default()


def tekst_laag(regels, g=96, y_mid=560, geel=(), x_mid=W / 2, band=False):
    f = font(g)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lh = int(g * 1.18)
    y = y_mid - lh * len(regels) / 2
    if band:      # donkere band achter de tekst, zodat hij niet door de knoppen van het paneel loopt
        bw = max(d.textlength(r, font=f) for r in regels) + 2 * 48
        if band == "breed":      # over de hele breedte, zodat er geen half paneel naast de band doorschemert
            bw = W + 60
        d.rounded_rectangle((x_mid - bw / 2, y - 30, x_mid + bw / 2, y + lh * len(regels) + 26), radius=28,
                            fill=(14, 14, 16, 255 if band == "breed" else 245))
    for i, r in enumerate(regels):
        x = x_mid - d.textlength(r, font=f) / 2
        kleur = (255, 214, 64) if i in geel else (255, 255, 255)
        d.text((x + 4, y + 5), r, font=f, fill=(0, 0, 0, 150))
        d.text((x, y), r, font=f, fill=kleur, stroke_width=6, stroke_fill=(12, 12, 12))
        y += lh
    return im


def pijl(s=1.0):
    pts = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
    k = 1.8 * s
    pts = [(2 + x * k, 2 + y * k) for x, y in pts]
    im = Image.new("RGBA", (int(26 * k) + 6, int(26 * k) + 6), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon(pts, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2)
    return im


def lees(pad, van, n, schaal=False):
    vf = f"scale={W}:{H}:flags=lanczos" if schaal else "null"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(pad), "-ss", f"{van:.4f}", "-frames:v", str(n), "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    k = W * H * 3
    last = None
    for _ in range(n):
        b = p.stdout.read(k)
        if len(b) < k:
            b = last
        last = b
        yield b
    p.stdout.close()
    p.wait()


def rect(cx, cy, w):
    """Uitsnede 9:16 rond (cx, cy), w breed, binnen het scherm."""
    h = w * H / W
    x = min(max(cx - w / 2, 0), W - w)
    y = min(max(cy - h / 2, 0), H - h)
    return (x, y, w, h)


def meng(a, b, t):
    t = t * t * (3 - 2 * t)          # zacht in en uit, zoals een zoom in een montage-app
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))


def main():
    opn, v8c, uit = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    eindbeeld = Path(sys.argv[4])
    stem = None
    plan = json.loads((Path(__file__).parent / os.environ.get("PLAN", "plan67.json")).read_text())
    film = json.loads((opn / "film.json").read_text())
    start = float((opn / "start.txt").read_text().strip())
    d = {k: v - start for k, v in film["delen"].items()}
    muis = {}
    for regel in (opn / "muis.txt").read_text().split("\n"):
        p = regel.split()
        if len(p) == 3:
            muis[int(round((float(p[0]) - start) * FPS))] = (int(p[1]), int(p[2]))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", str(uit.with_suffix(".beeld.mp4"))], stdin=subprocess.PIPE)
    pl = pijl(float(plan.get("pijl_schaal", 1.0)))      # grotere muispijl op de telefoon (kan Daan #742)
    tijdlijn = []
    t_uit = 0.0
    for stuk in plan["stukken"]:
        van = d[stuk["van"]] + stuk.get("van_plus", 0.0)
        tot = d[stuk["tot"]] + stuk.get("tot_plus", 0.0) if "tot" in stuk else van + stuk["sec"]
        n = int(round((tot - van) * FPS))
        i0 = int(round(van * FPS))
        lagen = [(t0, t1, tekst_laag(r["regels"], r.get("g", 96), r.get("y", 560), tuple(r.get("geel", [])), r.get("x", W / 2), r.get("band", False)))
                 for r in stuk["tekst"] for t0, t1 in [(r["van"], r["tot"])]]
        zoom = stuk["zoom"]          # lijst van [t, cx, cy, w]
        laatst = None
        for i, b in enumerate(lees(opn / "scherm-ruw.ts", van, n)):
            t = i / FPS
            k = 0
            while k + 1 < len(zoom) and zoom[k + 1][0] <= t:
                k += 1
            if k + 1 < len(zoom):
                a, z = zoom[k], zoom[k + 1]
                r = meng(rect(*a[1:]), rect(*z[1:]), (t - a[0]) / max(1e-6, z[0] - a[0]))
            else:
                r = rect(*zoom[k][1:])
            im = Image.frombytes("RGB", (W, H), b)
            m = muis.get(i0 + i, laatst)
            if m is not None:
                laatst = m
            s = W / r[2]
            beeld = im.resize((W, H), Image.BICUBIC, box=(r[0], r[1], r[0] + r[2], r[1] + r[3]))
            if m is not None and t < stuk.get("muis_tot", 1e9):      # muis_tot: pijl weg na dit moment
                mx, my = (m[0] - r[0]) * s, (m[1] - r[1]) * s
                if -20 < mx < W and -20 < my < H:
                    beeld.paste(pl, (int(mx) - 2, int(my) - 2), pl)
            for mk in stuk.get("markering", []):      # korte rand om een knop op het moment van de echte klik
                if mk["van"] <= t < mk["tot"]:
                    x0, y0, x1, y1 = mk["box"]
                    dr = ImageDraw.Draw(beeld)
                    dr.rounded_rectangle(((x0 - r[0]) * s, (y0 - r[1]) * s, (x1 - r[0]) * s, (y1 - r[1]) * s),
                                         radius=int(10 * s / 2), outline=(255, 214, 64), width=8)
            for t0, t1, laag in lagen:
                if t0 <= t < t1:
                    beeld.paste(laag, (0, 0), laag)
            enc.stdin.write(beeld.tobytes())
        tijdlijn.append({"stuk": stuk["naam"], "van_opname": round(van, 3), "film_van": round(t_uit, 3),
                         "sec": round(n / FPS, 3)})
        t_uit += n / FPS
    n_r = int(round(float(plan.get("eind_sec", 2.5)) * FPS))
    eind = Image.open(eindbeeld).convert("RGB").resize((W, H), Image.LANCZOS).tobytes()
    for _ in range(n_r):
        enc.stdin.write(eind)
    tijdlijn.append({"stuk": "eindbeeld met prijs", "film_van": round(t_uit, 3), "sec": round(n_r / FPS, 3)})
    totaal = t_uit + n_r / FPS
    enc.stdin.close()
    enc.wait()
    tmp = uit.with_suffix(".beeld.mp4")
    # muziek Deep Urban (Mixkit 623, al gekeurd in regisseur-43 tot 55) vanaf 175,9 s, zacht in en uit, geen stem
    mb = float(os.environ.get("MUZIEK_BEGIN", "175.9"))
    af = f"volume=-4dB,afade=t=in:st=0:d=0.3,afade=t=out:st={totaal - 0.8:.3f}:d=0.8"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-ss", f"{mb:.3f}", "-i", str(v8c), "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", af, "-t", f"{totaal:.3f}",
           "-movflags", "+faststart", str(uit)]
    subprocess.run(cmd, check=True)
    tmp.unlink()
    print(json.dumps({"duur": round(totaal, 2), "tijdlijn": tijdlijn}, indent=1))


if __name__ == "__main__":
    main()
