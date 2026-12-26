"""Korte lus "Two characters. One click. Hands that really meet." in drie maten, zonder geluid.
  python3 clip.py <invoer> <uitmap> [--maten breed,vierkant,staand]
<invoer>: ui/T3/{druk,zoeken,raakt}.mp4 en film.json (schone opname, knip.py van X48), render/zweven.jpg, render/draai/000107.jpg.
Beeld 1: nagemaakte zwevende handen (render). Beeld 2: echte Blender-opname, links of boven de figuren, daarnaast het paneel uit dezelfde beelden vergroot.
Beeld 3: render van de houding die de add-on vond, op dezelfde plek in beeld als 1, zodat het eind in het begin overloopt.
Lettertype: INTER=<map met Inter-Bold.otf en Inter-Medium.otf>, of LETTER=<een ttf>."""
import glob, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
IN, UIT = sys.argv[1:3]; os.makedirs(UIT, exist_ok=True); FPS = 30
ZINNEN = ["Hands that almost meet.", "One click.", "Hands that really meet."]
TIJD = dict(zweef=48, druk=30, balk=36, raakt=42, eind=72)              # beelden per stuk, samen 7,6 s
LUS, OVER = 14, 5                                                         # overvloeien: eind naar begin, en tussen de stukken
# vp = plek van de figuren in beeld, pn = plek van het paneel; van/naar/pc = uitsnede (x, y, breed) uit de opname van 1920x1080
MATEN = {
    "breed":    dict(maat=(1920, 1080), vp=(0, 0, 1060, 1080), pn=(1064, 0, 856, 1080), van=(190, 166, 850), naar=(165, 215, 640), pc=(1170, 108, 376), zoom=(.29, .015, -.005), tekst=(64, 60, 88, "l"), klein=32),
    "vierkant": dict(maat=(1080, 1080), vp=(0, 0, 1080, 556), pn=(0, 560, 1080, 520), van=(190, 236, 850), naar=(130, 298, 730), pc=(1166, 288, 380), zoom=(.32, .015, -.005), tekst=(540, 46, 80, "m"), klein=30),
    "staand":   dict(maat=(1080, 1920), vp=(0, 0, 1080, 976), pn=(0, 980, 1080, 940), van=(190, 166, 850), naar=(165, 200, 640), pc=(1170, 268, 376), zoom=(.395, .025, -.008), tekst=(540, 150, 84, "m"), klein=34),
}
# de twee renders op dezelfde maat: beeldpunten per meter en de plek van de handen (beeldplan in x48-touch-film/beelden.py: hm, dz)
RENDER = {"zweven": ("render/zweven.jpg", 1080 / .42, 540 - .01 * 1080 / .42), "raak": ("render/draai/000107.jpg", 1080 / .50, 540 + .015 * 1080 / .50)}


def stop(zin): sys.exit("FOUT: " + zin)


def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "1", *map(str, a)], check=True)


def letter(dik, g):
    m = os.environ.get("INTER", "/usr/share/fonts/opentype/inter/")
    return ImageFont.truetype(os.environ.get("LETTER") or os.path.join(m, f"Inter-{dik}.otf"), g)


def beelden(naam, map_):
    """Opname naar losse beelden op 30 per seconde."""
    pad = f"{IN}/ui/T3/{naam}.mp4"
    if not os.path.isfile(pad): stop(f"{pad} ontbreekt")
    ff("-i", pad, "-vf", f"fps={FPS}", f"{map_}/{naam}-%04d.png"); L = sorted(glob.glob(f"{map_}/{naam}-*.png"))
    if not L or Image.open(L[0]).size != (1920, 1080): stop(f"{naam}: geen beelden van 1920x1080")
    return L


def balkstanden(L):
    """Alleen de beelden waarop de balk echt verandert; het stilstaan daartussen is wachttijd en gaat eruit (dat staat in beeld)."""
    uit, vorig = [], None
    for p in L:
        a = np.asarray(Image.open(p).convert("L").crop((1190, 368, 1526, 430)), np.int16)
        if vorig is None or np.abs(a - vorig).mean() > 1.2: uit.append(p); vorig = a
    return uit


def verdeel(L, n): return [L[min(len(L) - 1, i * len(L) // n)] for i in range(n)]


def zacht(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)


def snij(im, x, y, w, maat):
    """Uitsnede met breedte w in de verhouding van maat, vergroot naar maat. Buiten beeld is een fout, geen zwarte rand."""
    h = w * maat[1] / maat[0]
    if x < -.5 or y < -.5 or x + w > im.width + .5 or y + h > im.height + .5: stop(f"uitsnede buiten beeld: {x:.0f} {y:.0f} {w:.0f} {h:.0f}")
    x, y = max(0, x), max(0, y); return im.resize(maat, Image.LANCZOS, (x, y, min(im.width, x + w), min(im.height, y + h)))


class Clip:
    def __init__(s, naam, B, klik):
        s.m = MATEN[naam]; s.naam, s.B, s.klik = naam, B, klik; s.W, s.H = s.m["maat"]; s.kas = {}
        t = 0; s.t0 = {}
        for k, n in TIJD.items(): s.t0[k] = t; t += n
        s.N = t; r = np.linspace(1, 0, round(s.H * .30)) ** 1.4 * .70; a = np.zeros((s.H, 1), np.float32); a[:len(r), 0] = r; s.schaduw = a[..., None]

    def open(s, pad):
        if pad not in s.kas:
            if len(s.kas) > 3: s.kas.pop(next(iter(s.kas)))
            s.kas[pad] = Image.open(pad).convert("RGB")
        return s.kas[pad]

    def render(s, wie, schaal):
        """Beide renders met de handen op dezelfde plek en even groot. schaal 1 = het moment waarop de lus rond is."""
        pad, ppm, hy = RENDER[wie]; hoog, dx, dz = s.m["zoom"]; h = hoog * schaal * ppm; w = h * s.W / s.H
        im = snij(s.open(f"{IN}/{pad}"), 960 + dx * ppm - w / 2, hy - dz * ppm - h / 2, w, (s.W, s.H))
        return np.asarray(im, np.float32) * (1 - s.schaduw)

    def opname(s, pad, over=0., ring=None):
        im = s.open(pad); doek = Image.new("RGB", (s.W, s.H), (18, 18, 18)); a, b = s.m["van"], s.m["naar"]; q = zacht(over)
        x, y, w, h = s.m["vp"]; doek.paste(snij(im, *(p + (r - p) * q for p, r in zip(a, b)), (w, h)), (x, y))
        x, y, w, h = s.m["pn"]; cx, cy, cw = s.m["pc"]; k = w / cw; p = snij(im, cx, cy, cw, (w, h))
        if ring is not None and 0 <= ring < 1:                             # kring op het moment van de klik
            laag = Image.new("RGBA", (w * 2, h * 2)); mx, my = ((s.klik[0] - cx) * k * 2, (s.klik[1] - cy) * k * 2); r = (34 + 120 * zacht(ring)) * 2
            ImageDraw.Draw(laag).ellipse((mx - r, my - r, mx + r, my + r), outline=(255, 255, 255, round(230 * (1 - ring))), width=14); laag = laag.resize((w, h), Image.LANCZOS); p.paste(laag, (0, 0), laag)
        doek.paste(p, (x, y)); return np.asarray(doek, np.float32)

    def stuk(s, k, i):
        """Beeld i van stuk k; i mag voor of na het stuk vallen (overvloeien)."""
        n = TIJD[k]; L = s.B.get(k)
        if k == "zweef": return s.render("zweven", 1 - .05 * i / n)       # langzaam erin, loopt door over de lus heen
        if k == "eind": return s.render("raak", 1 + .05 * (n - i) / TIJD["zweef"])
        j = min(n - 1, max(0, i)); ring = (i + (TIJD["druk"] if k == "balk" else 0) - s.klik[2]) / 12 if k in ("druk", "balk") else None
        return s.opname(L[j], (i - 8) / 22 if k == "raakt" else 0., ring)

    def zin(s, tekst, alfa, klein, alfa2):
        x, y, g, kant = s.m["tekst"]; ruimte = (s.m["vp"][2] - 2 * x if kant == "l" else s.W * .9)
        f = letter("Bold", g)
        while f.getlength(ZINNEN[2]) > ruimte: g -= 1; f = letter("Bold", g)   # alle zinnen even groot
        laag = Image.new("RGBA", (s.W, s.H)); d = ImageDraw.Draw(laag); a = kant + "s"; lijn = y + g * .8   # op de grondlijn, dan maakt het lettertype niet uit
        if alfa > 0:
            d.text((x, lijn + 3), tekst, font=f, fill=(0, 0, 0, round(150 * alfa)), anchor=a, stroke_width=3, stroke_fill=(0, 0, 0, round(60 * alfa))); d.text((x, lijn), tekst, font=f, fill=(255, 255, 255, round(255 * alfa)), anchor=a)
        if klein and alfa2 > 0:
            f2 = letter("Medium", s.m["klein"]); w = f2.getlength(klein); ky = lijn + g * .36; x0 = x if kant == "l" else x - w / 2 - 18; hk = s.m["klein"] * 1.6
            d.rounded_rectangle((x0, ky, x0 + w + 36, ky + hk), hk / 2, fill=(12, 16, 22, round(205 * alfa2))); d.text((x0 + 18, ky + hk / 2), klein, font=f2, fill=(255, 255, 255, round(255 * alfa2)), anchor="lm")
        return laag

    def beeld(s, i):
        t = s.t0; rij = list(TIJD); k = [q for q in rij if t[q] <= i][-1]; a = s.stuk(k, i - t[k]); v = rij.index(k)
        if v and i - t[k] < OVER and k in ("druk", "eind"):                 # kort overvloeien van render naar opname en terug
            q = (i - t[k] + 1) / (OVER + 1); a = a * q + s.stuk(rij[v - 1], i - t[rij[v - 1]]) * (1 - q)
        rest = s.N - i
        if rest <= LUS: q = zacht(1 - rest / (LUS + 1)); a = a * (1 - q) + s.stuk("zweef", -rest) * q
        im = Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8))
        fade = lambda van, tot, n=5: min(1, max(0, min((i - van + 1) / n if van > 0 else 1, (tot - i) / n)))
        for z, van, tot in ((ZINNEN[0], 0, t["druk"]), (ZINNEN[1], t["druk"], t["raakt"]), (ZINNEN[2], t["raakt"], s.N - 7), (ZINNEN[0], s.N - 6, s.N + 99)):
            if van <= i < tot: im.paste(l := s.zin(z, fade(van, tot, 4), None, 0), (0, 0), l)
        for z, van, tot in (("Recreated in Blender", 0, t["druk"]), ("Waiting time cut", t["balk"], t["raakt"] + 24), ("3D render", t["eind"], s.N - 7), ("Recreated in Blender", s.N - 6, s.N + 99)):
            if van <= i < tot: im.paste(l := s.zin("", 0, z, fade(van, tot, 4)), (0, 0), l)
        return im


def gif(bron, uit, breed):
    """Lus voor winkels, onder 5 MB (5.000.000 bytes): eerst mooi, dan steeds kleiner."""
    for b, fps, kl in ((breed, 15, 160), (breed, 12, 128), (round(breed * .85), 12, 128), (round(breed * .75), 10, 96), (round(breed * .6), 10, 64)):
        ff("-i", bron, "-vf", f"fps={fps},scale={b // 2 * 2}:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors={kl}:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle", "-loop", "0", uit)
        if os.path.getsize(uit) < 5_000_000: print(f"  {os.path.basename(uit)}: {b} breed, {fps} per s, {os.path.getsize(uit) / 1e6:.1f} MB"); return
    stop("gif blijft boven 5 MB")


def main():
    for p, *_ in RENDER.values():
        if not os.path.isfile(f"{IN}/{p}"): stop(f"{IN}/{p} ontbreekt")
        if Image.open(f"{IN}/{p}").size != (1920, 1080): stop(f"{p} is geen 1920x1080 (kleine proefrender?)")
    J = json.load(open(f"{IN}/ui/T3/film.json"))
    if not str(J["metingen"].get("melding", "")).startswith("They touch"): stop("de add-on zegt niet They touch")
    kies = sys.argv[sys.argv.index("--maten") + 1].split(",") if "--maten" in sys.argv else list(MATEN)
    with tempfile.TemporaryDirectory() as W:
        B = {k: beelden(b, W) for k, b in (("druk", "druk"), ("balk", "zoeken"), ("raakt", "raakt"))}
        n = TIJD["druk"]; los = len(B["druk"]) - n; B["druk"] = B["druk"][-n:] if los >= 0 else [B["druk"][0]] * -los + B["druk"]
        st = balkstanden(B["balk"]); print(f"balk: {len(B['balk'])} beelden, {len(st)} verschillende standen")
        if len(st) < 3: stop("de balk beweegt niet in deze opname")
        B["balk"] = verdeel(st, TIJD["balk"]); B["raakt"] = (B["raakt"] + [B["raakt"][-1]] * TIJD["raakt"])[:TIJD["raakt"]]
        kl = [q for q in J.get("kliks", []) if "Make Them Touch" in str(q.get("label"))]
        if kl: klik = (kl[-1]["x"], kl[-1]["y"], min(n + 6, max(0, round((kl[-1]["t"] - J["merken"]["druk"]) * FPS) - los)))
        else: klik = (1372, 410, n - 3); print("LET OP: klik niet in film.json, vaste plek")
        print("klik", klik); bladen, fouten = [], []
        for naam in kies:
            c = Clip(naam, B, klik); mp4 = f"{UIT}/hold-hands-{naam}.mp4"
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{c.W}x{c.H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                                  "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", os.environ.get("KERNEN", "1"), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", "-an", mp4], stdin=subprocess.PIPE)
            klein = []; toon = [0, 30, c.t0["druk"] + 16, c.t0["balk"] + 3, c.t0["balk"] + 28, c.t0["raakt"] + 12, c.t0["raakt"] + 38, c.t0["eind"] + 30, c.N - 8, c.N - 1]
            g = lambda im: np.asarray(im.resize((c.W // 8, c.H // 8)), np.float32)
            for i in range(c.N):
                im = c.beeld(i); p.stdin.write(im.tobytes()); klein.append(g(im)) if i in (0, 1, c.N - 2, c.N - 1) else None
                if i in toon: bladen.append((naam, i, im.resize((round(c.W * 360 / c.H), 360), Image.LANCZOS)))
                if i == c.t0["eind"] + 40: im.save(f"{UIT}/hold-hands-{naam}-stilstaand.jpg", quality=93)
            p.stdin.close()
            if p.wait(): stop("ffmpeg")
            sprong = np.abs(klein[-1] - klein[0]).mean(); print(f"{naam}: {c.W}x{c.H}, {c.N / FPS:.1f} s, {os.path.getsize(mp4) / 1e6:.1f} MB, verschil laatste en eerste beeld {sprong:.2f}")
            if sprong > 3: fouten.append(f"{naam}: de lus springt ({sprong:.1f})")
            if not 6 <= c.N / FPS <= 9: fouten.append("lengte niet tussen 6 en 9 s")
        if "breed" in kies: gif(f"{UIT}/hold-hands-breed.mp4", f"{UIT}/hold-hands-breed.gif", 720)
        if "vierkant" in kies: gif(f"{UIT}/hold-hands-vierkant.mp4", f"{UIT}/hold-hands-vierkant.gif", 600)
        # contactblad: elke maat eigen rijen van vijf beelden; breed staat zo ongeveer even groot als op een telefoon
        y, rijen = 10, []
        for naam in kies:
            r = [b for b in bladen if b[0] == naam]
            for a in range(0, len(r), 5): rijen.append((y, r[a:a + 5])); y += 392
        blad = Image.new("RGB", (max(sum(b[2].width + 10 for b in r) for _, r in rijen) + 10, y), (245, 245, 245)); d = ImageDraw.Draw(blad); f = letter("Medium", 18)
        for y, r in rijen:
            x = 10
            for naam, i, im in r: blad.paste(im, (x, y)); d.text((x, y + 363), f"{naam} {i / FPS:.1f} s", font=f, fill=(20, 20, 20)); x += im.width + 10
        blad.save(f"{UIT}/contactblad.jpg", quality=88)
        if fouten: stop("; ".join(fouten))


if __name__ == "__main__": main()
