#!/usr/bin/env python3
"""VRoid-Short in de volgorde van d3 (21 dec 2026, rol V3). Alleen tekst, geen stem, stil audiospoor.
python monteer_d3.py <beeldenmap A1> <uit.mp4> <contactblad.jpg>
Bron: schone A1-beelden (dortus-lokaal/week-1218/A1/beelden, VRoid AvatarSample_D CC0, Pro 1.2.30, 300 mm).
Plan en keuring: organisatie/codex/team/rollen-2112/v3-v4-2112.md (Montageplan) en montageplan-vroid-keuring.md.
Achtergrond en letter zoals monteer_a.py van reeks A."""
import os, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "regisseur-31", "fonts", "Poppins-ExtraBold.ttf")
W, H, FPS = 1080, 1920, 30
GEEL, WIT, ZWART = (255, 214, 0, 255), (255, 255, 255, 255), (0, 0, 0, 255)
BEELD, UIT, BLAD = sys.argv[1:4]

# (eerste b-nummer, laatste b-nummer, tekst, tekst vanaf seconde in dit stuk, kleur)
STUKKEN = [
    (30, 78, "STOP CUTTING|HER JOINTS|BY HAND", 0.0, GEEL),
    (480, 546, "THEN POSE HER|THE WAY YOU LIKE", 0.0, WIT),
    (380, 464, "KNEES STOP|AT 135°|ON THIS MODEL", (420 - 380) / FPS, WIT),  # na b0454 blijft b0454 staan; inzoom houdt het in beweging, tekst 1,5 s
]
SLOT_S = 2.5
# veilige zone Shorts: onderste regel boven 1450 px, breedte binnen x 90 tot 940
Y_TEKST, GROOT = 1230, 84


def achtergrond():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H * 0.55) / (H * 0.6)) ** 2).clip(0, 1)
    binnen, buiten = np.array([46, 40, 64], np.float32), np.array([10, 12, 20], np.float32)
    rgb = binnen[None, None, :] * (1 - r[..., None]) + buiten[None, None, :] * r[..., None]
    return Image.fromarray(rgb.astype("uint8"), "RGB").convert("RGBA")


ACHTER = achtergrond()


def regels(tekst, font, maxb):
    out, r = [], ""
    for w in tekst.split():
        p = (r + " " + w).strip()
        if font.getlength(p) > maxb and r:
            out.append(r); r = w
        else:
            r = p
    return out + [r]


def tekst(im, t, kleur, y_mid, grootte, maxb=900):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, grootte)
    rs = t.split("|") if "|" in t else regels(t, f, maxb)
    stap = int(grootte * 1.15)
    y = y_mid - stap * (len(rs) - 1) / 2
    for r in rs:
        assert f.getlength(r) + 2 * max(6, grootte // 10) <= 800, (r, f.getlength(r))
        d.text((W / 2, y), r, font=f, fill=kleur, anchor="mm", stroke_width=max(6, grootte // 10), stroke_fill=ZWART)
        y += stap


def beeld(pad, zoom=1.0):
    fg = Image.open(pad).convert("RGBA")
    if zoom > 1.0:  # langzame inzoom tegen stilstand (keuring vroid-d3-film-keuring.md moet 2)
        g = fg.resize((int(W * zoom), int(H * zoom)), Image.LANCZOS)
        x0, y0 = (g.width - W) // 2, int((g.height - H) * 0.45)
        fg = g.crop((x0, y0, x0 + W, y0 + H))
    im = ACHTER.copy()
    im.alpha_composite(fg)
    return im


def main():
    tmp = UIT + ".frames"
    os.makedirs(tmp, exist_ok=True)
    n = 0
    for b0, b1, t, vanaf, kl in STUKKEN:
        for k in range(b1 - b0 + 1):
            b = min(b0 + k - (k % 2), 454 if b0 == 380 else b1)  # elke PNG staat er twee keer (opname op 15 bps)
            im = beeld(os.path.join(BEELD, "b%04d.png" % b), 1.0 + 0.10 * k / (b1 - b0))
            if k / FPS >= vanaf:
                tekst(im, t, kl, Y_TEKST, GROOT)
            im.convert("RGB").save(os.path.join(tmp, "f%04d.jpg" % n), quality=92); n += 1
    for k in range(int(SLOT_S * FPS)):
        heen = list(range(30, 79, 2))
        rij = heen + heen[::-1]  # slot over de delen (keuring: niet nog eens de zwaai), heen en terug
        im = beeld(os.path.join(BEELD, "b%04d.png" % rij[(k // 2) % len(rij)]), 1.0 + 0.08 * k / (SLOT_S * FPS))
        tekst(im, "YOUR CHARACTER|NEXT?", WIT, 880, 84)
        tekst(im, "Click Joints Pro, Blender", WIT, 1080, 62, maxb=980)
        tekst(im, "Results vary by model", WIT, 1165, 62, maxb=980)
        im.convert("RGB").save(os.path.join(tmp, "f%04d.jpg" % n), quality=92); n += 1
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%04d.jpg"),
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                    "-preset", "slow", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", UIT], check=True)
    ps = [Image.open(os.path.join(tmp, "f%04d.jpg" % min(n - 1, int(s * FPS / 2)))) for s in range(int(n / FPS * 2) + 1)]
    k, tw, th = 8, 180, 320
    c = Image.new("RGB", (tw * k, th * ((len(ps) + k - 1) // k)), (0, 0, 0))
    for i, p in enumerate(ps):
        c.paste(p.resize((tw, th), Image.LANCZOS), ((i % k) * tw, (i // k) * th))
    c.save(BLAD, quality=85)
    shutil.rmtree(tmp, ignore_errors=True)
    print(UIT, n / FPS, "s")


main()
