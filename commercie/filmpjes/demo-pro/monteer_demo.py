"""demo-pro (14 dec 2026): montage van de echte schermopname (demo.py) tot drie stukken:
  demo-pro-16x9.mp4   1920x1080, 30 bps, zelfde pixels als de opname (geen schaling), muispijl en titelkaarten
  demo-pro-9x16.mp4   1080x1920, een uitsnede van 1080x1080 op ware grootte (paneel en figuur), titel erboven
  demo-pro-still.jpg  1600x900 uit het beste beeld (na Figure from rig)
    python3 monteer_demo.py <opnamemap> <uitmap>
De opname is beeld voor beeld (1/30 s per beeld); het rekenwerk van Figure from rig zit er dus niet in. Dat zeggen we
eerlijk in beeld ("processing time cut")."""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = Path(__file__).resolve().parent
FONT = HIER.parent / "regisseur-31" / "fonts" / "Poppins-ExtraBold.ttf"   # OFL 1.1, won de blinde test lettertype
FPS, W, H = 30, 1920, 1080
KICKER = "CLICK JOINTS PRO"
VW, VH, VY = 1080, 1920, 520   # staand: vierkant van 1080 op y 520, titel erboven (onder de bovenbalk van TikTok)


def font(k):
    return ImageFont.truetype(str(FONT), k)


def pijl():
    """Witte muispijl met zwarte rand, punt op (2, 2), iets groter dan de X-pijl (interface staat op 1,4)."""
    s = 1.45 * 1.25 * 1.3
    pts = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
    pts = [(2 + x * s, 2 + y * s) for x, y in pts]
    im = Image.new("RGBA", (56, 56), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon(pts, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2)
    return im


def muis_lees(opn):
    muis = {}
    for regel in (opn / "muis.txt").read_text().split("\n"):
        d = regel.split()
        if len(d) == 3:
            muis[int(round(float(d[0]) * FPS))] = (int(d[1]), int(d[2]))
    return muis


def plan(film):
    """Titelkaarten (begin, eind, titel, kleine regel) uit de gemeten delen van de opname."""
    d = film["delen"]
    eind = d.get("eind", max(d.values()))
    fig = d.get("knop Figure from rig", d.get("figuur klaar", 3.0))
    exp = min([v for k, v in d.items() if k.startswith("exploded ")] or [fig + 3.6]) - 0.3   # deel komt 0,3 s na de klik
    knie = d.get("onderbeen", d.get("bend begin", exp + 6.0)) - 1.0
    export = d.get("knop Export STL", d.get("export", knie + 5.0)) - 0.4
    kaarten = [
        (0.0, fig - 0.15, "VRoid avatar in", None),
        (fig - 0.15, exp - 0.5, "One click: Figure from rig", (fig, fig + 2.6, "processing time cut")),
        (exp - 0.5, knie, "Exploded view", None),
        (knie, export, "Knee stops at the hinge", None),
        (export, eind + 1.0, "Export STL, one file per part", None),
    ]
    return kaarten, eind


def regels(tekst, f, breed):
    woorden, uit, nu = tekst.split(), [], ""
    for w_ in woorden:
        t = (nu + " " + w_).strip()
        if f.getlength(t) <= breed or not nu:
            nu = t
        else:
            uit.append(nu)
            nu = w_
    return uit + [nu]


def titel_laag(maat, titel, klein, staand):
    """Doorzichtige laag met KICKER en titel (en een kleine regel), schaduw eronder voor leesbaarheid op het raster."""
    b, h = maat
    im = Image.new("RGBA", (b, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if staand:
        fk, ft, fs = font(40), font(74), font(34)
        rs = regels(titel, ft, b - 120)
        y = 170
        x = 60
    else:
        fk, ft, fs = font(36), font(88), font(32)
        rs = [titel]
        x, y = 96, 1080 - 96 - 112 - 58 - (46 if klein else 0)
    d.text((x + 2, y), KICKER, font=fk, fill=(255, 201, 74, 255))
    y += 58 if staand else 52
    for r in rs:
        d.text((x, y), r, font=ft, fill=(255, 255, 255, 255))
        y += 92 if staand else 104
    if klein:
        d.text((x + 2, y + 8), klein, font=fs, fill=(220, 220, 220, 255))
    schaduw = Image.new("RGBA", (b, h), (0, 0, 0, 0))
    schaduw.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.3))))
    zwart = Image.new("RGBA", (b, h), (0, 0, 0, 255))
    zwart.putalpha(schaduw.getchannel("A"))
    return Image.alpha_composite(zwart, im)


def beelden(pad):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(pad), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    k = W * H * 3
    while True:
        b = p.stdout.read(k)
        if len(b) < k:
            break
        yield Image.frombytes("RGB", (W, H), b)
    p.wait()


def schrijver(pad, b, h):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{b}x{h}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
                             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(pad)], stdin=subprocess.PIPE)


def main(opn, uit):
    opn, uit = Path(opn), Path(uit)
    uit.mkdir(parents=True, exist_ok=True)
    film = json.loads((opn / "film.json").read_text())
    kaarten, eind = plan(film)
    muis, pl = muis_lees(opn), pijl()
    ui = film["metingen"].get("ui") or [W - 520, 0, 520, H]
    x_rechts = max(0, min(W - VW, ui[0] + ui[2] - VW - 60))   # de tabstrook rechts mag eraf, de figuur niet
    venster = film["delen"].get("venster open", 1e9)
    still_t = film["delen"].get("figuur klaar", 5.0) + 2.4
    lagen_l, lagen_s = {}, {}
    liggend, staand = schrijver(uit / "demo-pro-16x9.mp4", W, H), schrijver(uit / "demo-pro-9x16.mp4", VW, VH)
    laatst, n_uit = (W // 2, H // 2), 0
    for i, im in enumerate(beelden(opn / "scherm-ruw.ts")):
        t = i / FPS
        if t > eind + 1.0:
            break
        m = muis.get(i, laatst)
        laatst = m
        im = im.convert("RGBA")
        im.alpha_composite(pl, (max(0, m[0] - 2), max(0, m[1] - 2)))
        kaart = next((k for k in kaarten if k[0] <= t < k[1]), None)
        schoon = im.copy()
        if kaart:
            klein = kaart[3][2] if kaart[3] and kaart[3][0] <= t < kaart[3][1] else None
            sleutel = (kaart[2], klein)
            if sleutel not in lagen_l:
                lagen_l[sleutel] = titel_laag((W, H), kaart[2], klein, False)
                lagen_s[sleutel] = titel_laag((VW, VH), kaart[2], klein, True)
            a = min(1.0, (t - kaart[0]) / 0.2)
            laag = lagen_l[sleutel] if a >= 1 else Image.blend(Image.new("RGBA", (W, H)), lagen_l[sleutel], a)
            im = Image.alpha_composite(im, laag)
        liggend.stdin.write(im.convert("RGB").tobytes())
        # staand: vierkant op ware grootte; bij het bestandsvenster de linkerkant (daar staan de namen)
        x0 = 0 if t >= venster else x_rechts
        doek = Image.new("RGBA", (VW, VH), (35, 35, 35, 255))
        doek.paste(schoon.crop((x0, 0, x0 + VW, H)), (0, VY))
        if kaart:
            laag = lagen_s[sleutel] if a >= 1 else Image.blend(Image.new("RGBA", (VW, VH)), lagen_s[sleutel], a)
            doek = Image.alpha_composite(doek, laag)
        staand.stdin.write(doek.convert("RGB").tobytes())
        if abs(t - still_t) < 0.5 / FPS:
            im.convert("RGB").resize((1600, 900), Image.LANCZOS).save(uit / "demo-pro-still.jpg", quality=93)
        n_uit += 1
    for p in (liggend, staand):
        p.stdin.close()
        p.wait()
    print(json.dumps({"beelden": n_uit, "sec": round(n_uit / FPS, 2), "kaarten": kaarten, "x_staand": x_rechts,
                      "still_t": still_t}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
