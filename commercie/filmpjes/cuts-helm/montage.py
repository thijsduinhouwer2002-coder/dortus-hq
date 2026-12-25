"""Montage helmfilm Click Cuts. python3 montage.py <werkmap> <uit.mp4> [proef: seconden,seconden,...]
Werkmap: f/ (3D-shots), ui/ (echte schermbeelden), stem/ (wav per regel). Muis is getekend op de plek van de echte klik."""
import json, os, subprocess, sys
from functools import lru_cache
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
W, UIT = sys.argv[1:3]; PROEF = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
FPS, B, H = 24, 1920, 1080
HIER = os.path.dirname(os.path.abspath(__file__))
TEKST = json.load(open(f"{HIER}/stem.json")); DUUR = json.load(open(f"{W}/stem/duur.json"))
NA = {"haak": .5, "bed": .45, "tab": .4, "printer": .5, "klik": .9, "klaar": .6, "blokje": .5, "lijm": .5, "groter": .9, "vier": .5, "proef": .7, "export": .8, "eind": 2.6}
VOOR = .25
DEEL, t0 = [], 0.
for n, z in TEKST:
    d = round((DUUR[n] + VOOR + NA[n]) * FPS) / FPS; DEEL.append((n, t0, d, z)); t0 += d
TOT = t0
F = "/usr/share/fonts/opentype/inter/"
@lru_cache(None)
def font(g, dik="Bold"): return ImageFont.truetype(f"{F}Inter-{dik}.otf", g)
def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def ln(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))
@lru_cache(6)
def beeld(p): return Image.open(p).convert("RGB")
def shot(s, f):
    p = f"{W}/f/{s}_{max(0, int(f)):04d}.jpg"
    while not os.path.exists(p) and f > 0: f -= 1; p = f"{W}/f/{s}_{max(0, int(f)):04d}.jpg"
    return beeld(p)
def ui(n): return beeld(f"{W}/ui/{n}.png")
VOL = (0, 0, 1920, 1080)
def snij(im, r):
    k = im.width / B; return im.resize((B, H), Image.BICUBIC, box=tuple(v * k for v in r))
def rondom(cx, cy, b): h = b * H / B; x = min(max(cx - b / 2, 0), B - b); y = min(max(cy - h / 2, 0), H - h); return (x, y, x + b, y + h)
def zacht(z, t, van=1., tot=1.05, cx=960, cy=540): return rondom(cx, cy, B / (van + (tot - van) * t))
def pil(im, xy, t, g=46, a=1., kl=(255, 255, 255), vlak=(10, 16, 30), dik="Bold", anker="la"):
    if a <= 0: return
    f = font(g, dik); laag = Image.new("RGBA", im.size); d = ImageDraw.Draw(laag); bb = d.textbbox(xy, t, font=f, anchor=anker); p = round(g * .42)
    d.rounded_rectangle((bb[0] - p, bb[1] - p * .75, bb[2] + p, bb[3] + p * .75), round(g * .35), fill=vlak + (round(225 * a),))
    d.text(xy, t, font=f, fill=kl + (round(255 * a),), anchor=anker); im.paste(Image.alpha_composite(im.convert("RGBA"), laag).convert("RGB"))
def render_label(im): pil(im, (44, H - 40), "Render in Blender, not a photo of a print", 22, .75, (205, 212, 226), dik="Medium", anker="ls")
def muis(im, r, x, y, klik=9.):
    s = B / (r[2] - r[0]); X, Y = (x - r[0]) * s, (y - r[1]) * s; k = 1.9; laag = Image.new("RGBA", im.size); d = ImageDraw.Draw(laag)
    if 0 <= klik < .5: q = 14 + 70 * klik / .5; d.ellipse((X - q, Y - q, X + q, Y + q), outline=(255, 199, 71, round(255 * (1 - klik / .5))), width=7)
    p = [(0, 0), (0, 17), (4, 13.4), (6.6, 19.2), (9.2, 18), (6.7, 12.4), (12, 12.2)]
    d.polygon([(X + a * k, Y + b * k) for a, b in p], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=3); im.paste(laag, (0, 0), laag)
KLIKS = []   # (tijd in de film) voor het klikgeluid
def ga(t, punten):   # punten: (tijd, x, y): muis glijdt en staat stil tussen de tijden
    if t <= punten[0][0]: return punten[0][1:]
    for (a, *p), (b, *q) in zip(punten, punten[1:]):
        if t < b: return ln(p, q, ease((t - a) / (b - a)))
    return punten[-1][1:]
PAN = (820, 60, 1920, 678.75)
def scherm(t, standen, muispad, kliks, kaders):
    """standen: (vanaf tijd, plaatje); kliks: tijden; kaders: (tijd, uitsnede)"""
    n = [p for a, p in standen if t >= a][-1]; im = ui(n) if isinstance(n, str) else n(t)
    r = ga(t, [(a, *k) for a, k in kaders]); uit = snij(im, r)
    if muispad: muis(uit, r, *ga(t, muispad), min([t - k for k in kliks if t >= k] or [9.]))
    return uit
KL = {"tab": [3.9], "printer": [1.05, 3.0], "klik": [.95, 2.75], "groter": [.8, 1.75, 3.15], "proef": [2.9], "export": [1.25]}
def lijnen(im, s, f, r, a, tekst):
    P = json.load(open(f"{W}/f/{s}_doos.json")); P = P[min(int(f), len(P) - 1)]; sc = B / (r[2] - r[0])
    q = [((x * B - r[0]) * sc, ((1 - y) * H - r[1]) * sc) for x, y in P]
    laag = Image.new("RGBA", im.size); d = ImageDraw.Draw(laag)
    for i in range(8):
        for bit in (1, 2, 4):
            if not i & bit:
                u, v = q[i], q[i | bit]; d.line((*u, *ln(u, v, a)), fill=(255, 199, 71, 235), width=6)
    im.paste(laag, (0, 0), laag)
    if a > .95:
        m = min(q, key=lambda p: p[0]); pil(im, (m[0] - 40, m[1] - 60), tekst, 44, 1., (255, 199, 71), anker="rm")
def maak(n, t, d):
    u = t / d
    if n == "haak":
        im = snij(shot("haak", 0 if t < 4.6 else min(155, 36 + (t - 4.6) * FPS)), zacht(0, u)); pil(im, (110, 130), "36 cm tall", 64, ease((t - .7) / .4) * (1 - ease((t - 5) / .4)))
        pil(im, (110, 130), "12 parts that fit", 64, ease((t - 7.4) / .4), (255, 199, 71)); render_label(im); return im
    if n == "bed":
        r = zacht(0, u); im = snij(shot("bed", 0), r); lijnen(im, "bed", 0, r, ease((t - .4) / 1.4), "18 cm"); pil(im, (110, 130), "Bambu Lab A1 mini", 54, ease((t - 1.6) / .4)); render_label(im); return im
    if n == "tab":
        return scherm(t, [(0, "01"), (3.0, "02"), (3.9, "03")], [(0, 1250, 760), (3.05, 1250, 760), (3.75, 1902, 405)], KL[n], [(0, VOL), (3.2, VOL), (4.9, PAN)])
    if n == "printer":
        return scherm(t, [(0, "03"), (1.05, "04"), (2.7, "05"), (3.0, "06")], [(0, 1880, 405), (.85, 1720, 216), (1.7, 1720, 216), (2.6, 1660, 248)], KL[n], [(0, PAN)])
    if n == "klik":
        return scherm(t, [(0, "06"), (.95, "07")], [(0, 1660, 248), (.8, 930, 560), (1.5, 930, 560), (2.45, 1700, 338)], KL[n], [(0, PAN), (.7, VOL), (1.6, VOL), (2.5, rondom(1330, 420, 1500))])
    if n == "klaar":
        im = scherm(t, [(0, "08"), (1.0, lambda q: ui(f"o12_{min(59, int((q - 1.) / 5. * 60)):03d}"))], None, [], [(0, rondom(1330, 420, 1500)), (1.2, rondom(1330, 420, 1500)), (2.6, VOL)])
        pil(im, (110, 960), "Waiting time cut: a few seconds", 26, 1 - ease((t - 2.4) / .4), dik="Medium"); return im
    if n == "blokje":
        if t > 14.6: im = snij(shot("buiten", 0), zacht(0, (t - 14.6) / 4)); pil(im, (110, 130), "Outside: just the seam", 50, ease((t - 14.8) / .4)); render_label(im); return im
        f = t if t < 5.4 else max(5.4, t - 2.7); im = snij(shot("blokje", f * FPS), VOL)
        pil(im, (110, 520), "Inside of the helmet", 50, ease((t - .3) / .4) * (1 - ease((t - 2.8) / .4))); pil(im, (110, 520), "Wall: 4 mm", 50, ease((t - 3.2) / .4) * (1 - ease((t - 6.6) / .4)))
        pil(im, (110, 520), "Blocks with pin holes", 50, ease((t - 7.) / .4) * (1 - ease((t - 11) / .4)), (255, 199, 71)); render_label(im); return im
    if n == "lijm":
        r = ln(VOL, (1120, 560, 1920, 1010), ease((t - .5) / 1.4)); r = ln(r, (1300, 670, 1920, 1018.75), ease((t - 1.9) / (d - 1.9))); im = snij(ui("14"), r); a = ease((t - 2.9) / .4); s = B / (r[2] - r[0])
        if a > 0:
            laag = Image.new("RGBA", im.size); ImageDraw.Draw(laag).rounded_rectangle(((1532 - r[0]) * s, (908 - r[1]) * s, (1866 - r[0]) * s, (972 - r[1]) * s), 14, outline=(255, 199, 71, round(255 * a)), width=7); im.paste(laag, (0, 0), laag)
        return im
    if n == "groter":
        return scherm(t, [(0, "17"), (.8, "18"), (1.75, "19")], [(0, 1760, 420), (.65, 1720, 216), (.9, 1720, 216), (1.5, 1660, 279), (2.0, 1660, 279), (2.9, 1700, 338)], KL[n], [(0, PAN)])
    if n == "vier":
        f = min(95, 14 + t * FPS); r = zacht(0, u, 1, 1.03); im = snij(shot("vier", f), r); pil(im, (110, 130), "Bambu Lab A1: 4 parts", 58, ease((t - 1.) / .4), (255, 199, 71)); render_label(im); return im
    if n == "proef":
        return scherm(t, [(0, "23"), (2.9, "24")], [(0, 1500, 620), (1.2, 1500, 620), (2.5, 1700, 402)], KL[n], [(0, (820, 90, 1920, 708.75)), (2.88, (820, 90, 1920, 708.75)), (2.9, (675, 1, 1890, 684.4))])
    if n == "export":
        im = scherm(t, [(0, "20"), (1.25, "21")], [(0, 1400, 700), (1.05, 1720, 507)], KL[n], [(0, PAN), (2.1, PAN), (3.1, VOL)])
        for i, x in enumerate(["piece_01.stl", "piece_02.stl", "piece_03.stl", "piece_04.stl", "pins_3mm_x4.stl", "pins_5mm_x4.stl"]):
            pil(im, (150, 300 + 86 * i), x, 40, ease((t - 3.0 - .22 * i) / .3), dik="SemiBold")
        return im
    im = snij(shot("eind", min(107, t * FPS * .9)), zacht(0, u)); a = ease((t - 4.6) / .5)
    pil(im, (110, 330), "Click Cuts", 96, a, (255, 199, 71)); pil(im, (110, 480), "Add-on for Blender", 40, a); pil(im, (110, 565), "4.5 and newer", 40, a); pil(im, (110, 650), "Link in the description", 40, a); render_label(im); return im
def op(T):
    n, a, d, _ = [x for x in DEEL if T >= x[1] - 1e-6][-1]; return maak(n, T - a, d)
if PROEF:
    kl = [op(T).resize((960, 540)) for T in PROEF]; blad = Image.new("RGB", (1920, 540 * ((len(kl) + 1) // 2)))
    for i, k in enumerate(kl): blad.paste(k, (960 * (i % 2), 540 * (i // 2)))
    blad.save(UIT); print(round(TOT, 2), [(n, round(a, 2)) for n, a, _, _ in DEEL]); sys.exit()
SR = 48000; gel = np.zeros(round(TOT * SR) + SR, np.float32)
def erbij(x, T): i = round(T * SR); gel[i:i + len(x)] += x
tik = (np.random.default_rng(1).normal(size=1200) * np.exp(-np.arange(1200) / 130) * .12).astype(np.float32); srt = []
def st(T): ms = round(T * 1000); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
for n, a, d, z in DEEL:
    x, sr = sf.read(f"{W}/stem/{n}.wav", dtype="float32"); m = round(len(x) * SR / sr); erbij(np.interp(np.arange(m) * sr / SR, np.arange(len(x)), x).astype(np.float32), a + VOOR)
    for k in KL.get(n, []): erbij(tik, a + k)
    zin = [q.strip() + "." for q in z.replace("four point five", "4.5").rstrip(".").replace("? ", "?|").replace(". ", "|").split("|")]; zin = [q[:-1] if q.endswith("?.") else q for q in zin]; tot = sum(map(len, zin)); T = a + VOOR
    for q in zin: e = T + DUUR[n] * len(q) / tot; srt.append(f"{len(srt) + 1}\n{st(T)} --> {st(e - .05)}\n{q}\n"); T = e
gel *= .89 / np.abs(gel).max(); sf.write(f"{W}/geluid.wav", gel[:round(TOT * SR)], SR); open(UIT[:-4] + ".srt", "w").write("\n".join(srt))
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{W}/geluid.wav", "-af", "loudnorm=I=-15:TP=-1.5", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", UIT], stdin=subprocess.PIPE)
from multiprocessing import Pool
def bytes_(i): return op(i / FPS).tobytes()
with Pool(3) as pool:
    for x in pool.imap(bytes_, range(round(TOT * FPS)), chunksize=12): p.stdin.write(x)
p.stdin.close(); sys.exit(p.wait())
