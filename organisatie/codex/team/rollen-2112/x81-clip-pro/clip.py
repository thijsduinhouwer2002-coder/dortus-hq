"""Korte lus "Stuck in a T-pose. One click. Made to pose." in drie maten, zonder geluid (vorm van x79-clip/clip.py).
  python3 clip.py <invoer> <uitmap> [--maten breed,vierkant,staand] [--proef]
<invoer>: opname/{scherm-ruw.ts,muis.txt,film.json} van opname.py en beelden/{beeld-000..074.jpg,beelden.json} van beelden.py.
1 render: stijf op een bureau. 2 echte Blender-opname: klik op Figure from rig, daarna de uitkomst; het paneel ernaast is hetzelfde beeld, vergroot.
3 render: de delen gaan in een nieuwe houding in elkaar. Het eind vloeit over in het begin. --proef: kleine proefrenders mogen.
Lettertype: INTER=<map met Inter-Bold.otf en Inter-Medium.otf>, of LETTER=<een ttf>."""
import glob, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
IN, UIT = sys.argv[1:3]; os.makedirs(UIT, exist_ok=True); FPS = 30; PROEF = "--proef" in sys.argv; NAAM = "made-to-pose"
ZINNEN = ["Stuck in a T-pose.", "One click.", "Made to pose."]
KLEIN = {"stijf": "3D render · STL files, no color", "knip": "Waiting time cut", "eind": "3D render · STL files, no color"}   # knip krijgt in main() de echte wachttijd
TIJD = dict(stijf=48, druk=32, daarna=28, beweeg=70, eind=62)              # beelden per stuk, samen 8,0 s
BEGIN = 5                                                                 # de render begint als de delen al bewegen: in Blender liggen ze dan ook al los
KLIK_NA = 21                                                              # de klik valt op dit beeld van `druk`
LUS, OVER = 14, 5                                                         # overvloeien: eind naar begin, en van opname naar render
# vp = plek van het figuur, pn = plek van het paneel, tekst = (midden, boven, grootte) bij render en bij opname, voet = plek van het kleine label (bij render)
MATEN = {
    "breed":    dict(maat=(1920, 1080), vp=(0, 0, 1060, 1080), pn=(1064, 0, 856, 1080), tekst=(960, 34, 92), tekst2=(530, 40, 92), klein=48, voet=1032),
    "vierkant": dict(maat=(1080, 1080), vp=(0, 0, 1080, 636), pn=(0, 640, 1080, 440), tekst=(540, 34, 88), tekst2=(540, 26, 76), klein=30, voet=1016),
    "staand":   dict(maat=(1080, 1920), vp=(0, 0, 1080, 1076), pn=(0, 1080, 1080, 840), tekst=(540, 200, 100), tekst2=(540, 150, 100), klein=36, voet=1470, lucht=1.5),
}


def stop(zin): sys.exit("FOUT: " + zin)


def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "1", *map(str, a)], check=True)


def letter(dik, g):
    m = os.environ.get("INTER", "/usr/share/fonts/opentype/inter/")
    return ImageFont.truetype(os.environ.get("LETTER") or os.path.join(m, f"Inter-{dik}.otf"), g)


def zacht(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)


def snij(im, x, y, w, maat):
    """Uitsnede met breedte w in de verhouding van maat, vergroot naar maat. Buiten beeld is een fout, geen zwarte rand."""
    h = w * maat[1] / maat[0]
    if x < -1 or y < -1 or x + w > im.width + 1 or y + h > im.height + 1: stop(f"uitsnede buiten beeld: {x:.0f} {y:.0f} {w:.0f} {h:.0f} in {im.size}")
    return im.resize(maat, Image.LANCZOS, (max(0, x), max(0, y), min(im.width, x + w), min(im.height, y + h)))


def pijl(k=2.36):
    """Witte muispijl op de plek van de echte muis: het scherm in de cloud tekent hem niet (zoals monteer_demo.py)."""
    pt = [(4 + x * k * 4, 4 + y * k * 4) for x, y in ((0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12))]; im = Image.new("RGBA", (224, 224))
    ImageDraw.Draw(im).polygon(pt, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=8); return im.resize((56, 56), Image.LANCZOS)


class Clip:
    def __init__(s, naam, B, J, K):
        s.m = MATEN[naam]; s.naam, s.B, s.M, s.K = naam, B, J["metingen"], K; s.W, s.H = s.m["maat"]; s.kas = {}; t = 0; s.t0 = {}
        for k, n in TIJD.items(): s.t0[k] = t; t += n
        s.N = t; r = np.linspace(1, 0, round(s.H * .26)) ** 1.3 * .55; a = np.zeros((s.H, 1), np.float32); a[:len(r), 0] = r; s.schaduw = a[..., None]
        # uitsnede uit de vierkante render: zo groot als de maat toelaat; armen en delen moeten er in elk beeld in passen
        x0, x1, y0, y1 = (f(k[i] for k in K["kader"]) for i, f in enumerate((min, max, min, max))); s.zij = s.K["maat"]
        s.rb = 1 if s.W > s.H else 9 / 16; s.rh = s.rb * s.H / s.W                  # breedte en hoogte als deel van het vierkant
        if x0 < .5 - s.rb * .49 or x1 > .5 + s.rb * .49: stop(f"{naam}: het figuur ({x0:.2f} tot {x1:.2f}) past niet in de breedte {s.rb:.2f}; zet het figuur in beelden.py kleiner")
        s.ry = min(1 - s.rh, max(0, 1 - y0 + .06 - s.rh)) if s.rh < 1 else 0   # voeten vlak boven de onderrand, ruimte voor de zin boven het hoofd
        vrij = (1 - y1 - s.ry) / s.rh * s.H; nodig = s.m["tekst"][1] + s.m["tekst"][2] * .85; print(f"{naam}: boven het hoogste punt {vrij:.0f} beeldpunten vrij, de zin gaat tot {nodig:.0f}" + ("" if vrij > nodig else "  LET OP: de zin raakt het figuur"))
        # uitsnede uit de opname: het hele figuur met ruimte voor de zin, binnen het 3D-venster
        X0, X1, Y0, Y1 = s.M["figuur_px"]; wx, wy, wb, wh = s.M["weergave"]; vw, vh = s.m["vp"][2:]; w = max((X1 - X0) * 1.08, (Y1 - Y0) * s.m.get("lucht", 1.30) * vw / vh); w = min(w, wb, wh * vw / vh); h = w * vh / vw
        s.vc = (min(wx + wb - w, max(wx, (X0 + X1 - w) / 2)), min(wy + wh - h, max(wy, Y1 + h * .08 - h)), w)
        top = (Y0 - s.vc[1]) * vw / w; nodig = s.m["tekst2"][1] + s.m["tekst2"][2] * .85; print(f"{naam}: in de opname begint het hoofd op {top:.0f}, de zin gaat tot {nodig:.0f}")
        if top < nodig: stop(f"{naam}: de zin valt over het hoofd in de opname")
        ux, uy, ub, uh = s.M["ui"]; pw, ph = s.m["pn"][2:]; h = ub * ph / pw; s.pc = (ux, min(uy + uh - h, max(uy, s.M["knop"][1] - h * .42)), ub)

    def open(s, pad):
        if pad not in s.kas:
            if len(s.kas) > 3: s.kas.pop(next(iter(s.kas)))
            s.kas[pad] = Image.open(pad).convert("RGB")
        return s.kas[pad]

    def render(s, n, zoom=1.):
        z = s.zij; w, h = s.rb * z / zoom, s.rh * z / zoom; im = snij(s.open(f"{IN}/beelden/beeld-{n:03d}.jpg"), z / 2 - w / 2, s.ry * z + (s.rh * z - h) * .72, w, (s.W, s.H))
        return np.asarray(im, np.float32) * (1 - s.schaduw)

    def opname(s, n, ring):
        pad, (mx, my) = s.B[n]; im = s.open(pad).copy(); im.paste(PIJL, (mx - 1, my - 1), PIJL); doek = Image.new("RGB", (s.W, s.H), (18, 18, 18))
        x, y, w, h = s.m["vp"]; doek.paste(snij(im, *s.vc, (w, h)), (x, y)); x, y, w, h = s.m["pn"]; cx, cy, cw = s.pc; k = w / cw; p = snij(im, cx, cy, cw, (w, h))
        if 0 <= ring < 1:                                                  # kring op het moment van de klik
            kx, ky = s.M["knop"]; laag = Image.new("RGBA", (w, h)); r = 30 + 110 * zacht(ring); u, v = (kx - cx) * k, (ky - cy) * k; ImageDraw.Draw(laag).ellipse((u - r, v - r, u + r, v + r), outline=(255, 255, 255, round(230 * (1 - ring))), width=7); p.paste(laag, (0, 0), laag)
        doek.paste(p, (x, y)); return np.asarray(doek, np.float32)

    def stuk(s, k, i):
        """Beeld i van stuk k; i mag voor of na het stuk vallen (overvloeien)."""
        if k == "stijf": return s.render(0, 1 + .04 * (i + LUS) / (TIJD[k] + LUS + OVER))
        if k == "beweeg": return s.render(min(74, max(0, BEGIN + i)))
        if k == "eind": return s.render(74, 1 + .05 * zacht(i / TIJD[k] / 2) * 2)
        n = min(TIJD["druk"] + TIJD["daarna"] - 1, max(0, i + (TIJD["druk"] if k == "daarna" else 0))); return s.opname(n, (n - KLIK_NA) / 11)

    def laag(s, tekst, alfa, klein, alfa2, op):
        x, y, g = s.m["tekst2" if op else "tekst"]; ruimte = (s.m["vp"][2] if op else s.W) * .9; f = letter("Bold", g)
        while max(f.getlength(z) for z in ZINNEN) > ruimte: g -= 1; f = letter("Bold", g)
        laag = Image.new("RGBA", (s.W, s.H)); d = ImageDraw.Draw(laag); lijn = y + g * .8
        if tekst and alfa > 0:
            d.text((x, lijn + 3), tekst, font=f, fill=(0, 0, 0, round(150 * alfa)), anchor="ms", stroke_width=3, stroke_fill=(0, 0, 0, round(60 * alfa))); d.text((x, lijn), tekst, font=f, fill=(255, 255, 255, round(255 * alfa)), anchor="ms")
        if klein and alfa2 > 0:
            f2 = letter("Medium", s.m["klein"]); w = f2.getlength(klein); hk = s.m["klein"] * 1.6; ky = (s.m["vp"][3] - hk - 14) if op else s.m["voet"] - hk / 2; x0 = x - w / 2 - 18
            d.rounded_rectangle((x0, ky, x0 + w + 36, ky + hk), hk / 2, fill=(12, 16, 22, round(205 * alfa2))); d.text((x0 + 18, ky + hk / 2), klein, font=f2, fill=(255, 255, 255, round(255 * alfa2)), anchor="lm")
        return laag

    def beeld(s, i):
        t = s.t0; rij = list(TIJD); k = [q for q in rij if t[q] <= i][-1]; a = s.stuk(k, i - t[k])
        if i - t[k] < OVER and k in ("druk", "beweeg"): v = rij[rij.index(k) - 1]; q = (i - t[k] + 1) / (OVER + 1); a = a * q + s.stuk(v, i - t[v]) * (1 - q)
        rest = s.N - i
        if rest <= LUS: q = zacht(1 - rest / (LUS + 1)); a = a * (1 - q) + s.stuk("stijf", -rest) * q
        im = Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8)); klik = t["druk"] + KLIK_NA
        fade = lambda van, tot, n=4: min(1, max(0, min((i - van + 1) / n if van > 0 else 1, (tot - i) / n)))
        for z, kl, van, tot, op in ((ZINNEN[0], KLEIN["stijf"], 0, t["druk"], 0), (ZINNEN[1], None, t["druk"], t["beweeg"], 1), (None, KLEIN["knip"], klik + 2, t["beweeg"], 1), (ZINNEN[2], KLEIN["eind"], t["beweeg"], s.N - 7, 0), (ZINNEN[0], KLEIN["stijf"], s.N - 6, s.N + 99, 0)):
            if van <= i < tot: q = fade(van, tot); im.paste(l := s.laag(z, q, kl, q, op), (0, 0), l)
        return im


def gif(bron, uit, breed):
    """Lus voor winkels, onder 5 MB (5.000.000 bytes): eerst mooi, dan steeds kleiner."""
    for b, fps, kl in ((breed, 15, 160), (breed, 12, 128), (round(breed * .85), 12, 128), (round(breed * .75), 10, 96), (round(breed * .6), 10, 64)):
        ff("-i", bron, "-vf", f"fps={fps},scale={b // 2 * 2}:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors={kl}:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle", "-loop", "0", uit)
        if os.path.getsize(uit) < 5_000_000: print(f"  {os.path.basename(uit)}: {b} breed, {fps} per s, {os.path.getsize(uit) / 1e6:.1f} MB"); return
    stop("gif blijft boven 5 MB")


def opnamebeelden(J, W):
    """Precies de beelden die nodig zijn: `druk` zo gekozen dat de klik op KLIK_NA valt, dan `daarna` vanaf de uitkomst. Wat ertussen zit is wachttijd."""
    d = J["delen"]; klik, klaar = round(d["klik"] * FPS), round(d["klaar"] * FPS); muis = {}
    for r in open(f"{IN}/opname/muis.txt").read().split("\n"):
        q = r.split()
        if len(q) == 3: muis[round(float(q[0]) * FPS)] = (int(q[1]), int(q[2]))
    voor = [min(klaar - 1, max(0, klik - KLIK_NA + i)) for i in range(TIJD["druk"])]; na = [klaar + 1 + i for i in range(TIJD["daarna"])]; nodig = sorted(set(voor + na))
    ff("-i", f"{IN}/opname/scherm-ruw.ts", "-vf", f"select='between(n,{nodig[0]},{nodig[-1]})'", "-fps_mode", "passthrough", f"{W}/o-%05d.png"); L = sorted(glob.glob(f"{W}/o-*.png"))
    if not L or Image.open(L[0]).size != (1920, 1080): stop("opname zonder beelden van 1920x1080")
    laatste = nodig[0] + len(L) - 1
    if laatste < klaar + 10: stop("de opname stopt te vroeg na de klik")
    print(f"klik op beeld {klik}, uitkomst op {klaar}, figuur gerekend in {J['metingen'].get('figuur_s')} s"); return [(L[min(n, laatste) - nodig[0]], muis.get(min(n, laatste)) or stop(f"muis ontbreekt op beeld {n}")) for n in voor + na]


def main():
    J = json.load(open(f"{IN}/opname/film.json")); K = json.load(open(f"{IN}/beelden/beelden.json")); M = J["metingen"]
    if J["vangnet"]: stop(f"de opname had hulp nodig, dus geen echte klik: {J['vangnet']}")
    if len(M.get("gewrichten", [])) < 8 or not M.get("knop") or not M.get("figuur_px"): stop("geen compleet figuur in de opname")
    mist = [n for n in range(75) if not os.path.isfile(f"{IN}/beelden/beeld-{n:03d}.jpg")]
    if mist: stop(f"renders ontbreken: {mist}")
    if K["maat"] < 1400 and not PROEF: stop("dit zijn kleine proefrenders")
    print("gewrichten in de opname:", *M["gewrichten"], sep="\n  ")
    wacht = float(M.get("figuur_s") or 0)
    if wacht >= 90: KLEIN["knip"] = f"{round(wacht / 60)} minutes of waiting cut"
    kies = sys.argv[sys.argv.index("--maten") + 1].split(",") if "--maten" in sys.argv else list(MATEN)
    with tempfile.TemporaryDirectory() as W:
        B = opnamebeelden(J, W); bladen, fouten = [], []
        for naam in kies:
            c = Clip(naam, B, J, K); mp4 = f"{UIT}/{NAAM}-{naam}.mp4"
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{c.W}x{c.H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                                  "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", os.environ.get("KERNEN", "1"), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", "-an", mp4], stdin=subprocess.PIPE)
            t = c.t0; klein = {}; toon = [0, 36, t["druk"] + 12, t["druk"] + KLIK_NA + 4, t["daarna"] + 14, t["beweeg"] + 8, t["beweeg"] + 36, t["beweeg"] + 56, t["eind"] + 30, c.N - 1]
            for i in range(c.N):
                im = c.beeld(i); p.stdin.write(im.tobytes())
                if i in (0, c.N - 1): klein[i] = np.asarray(im.resize((c.W // 8, c.H // 8)), np.float32)
                if i in toon: bladen.append((naam, i, im.resize((round(c.W * 360 / c.H), 360), Image.LANCZOS)))
                if i == t["eind"] + 30: im.save(f"{UIT}/{NAAM}-{naam}-stilstaand.jpg", quality=93)
            p.stdin.close()
            if p.wait(): stop("ffmpeg")
            sprong = np.abs(klein[c.N - 1] - klein[0]).mean(); print(f"{naam}: {c.W}x{c.H}, {c.N / FPS:.1f} s, {os.path.getsize(mp4) / 1e6:.1f} MB, verschil laatste en eerste beeld {sprong:.2f}")
            if sprong > 3: fouten.append(f"{naam}: de lus springt ({sprong:.1f})")
            if not 7 <= c.N / FPS <= 9: fouten.append("lengte niet tussen 7 en 9 s")
        if "breed" in kies: gif(f"{UIT}/{NAAM}-breed.mp4", f"{UIT}/{NAAM}-breed.gif", 960)
        if "vierkant" in kies: gif(f"{UIT}/{NAAM}-vierkant.mp4", f"{UIT}/{NAAM}-vierkant.gif", 600)
        y, rijen = 10, []                                                  # contactblad: elke maat eigen rijen van vijf beelden
        for naam in kies:
            r = [b for b in bladen if b[0] == naam]
            for a in range(0, len(r), 5): rijen.append((y, r[a:a + 5])); y += 392
        blad = Image.new("RGB", (max(sum(b[2].width + 10 for b in r) for _, r in rijen) + 10, y), (245, 245, 245)); d = ImageDraw.Draw(blad); f = letter("Medium", 18)
        for y, r in rijen:
            x = 10
            for naam, i, im in r: blad.paste(im, (x, y)); d.text((x, y + 363), f"{naam} {i / FPS:.1f} s", font=f, fill=(20, 20, 20)); x += im.width + 10
        blad.save(f"{UIT}/contactblad.jpg", quality=88)
        if fouten: stop("; ".join(fouten))


PIJL = pijl()
if __name__ == "__main__": main()
