#!/usr/bin/env python3
"""yt-lang 11 dec 2026: kopie van regisseur-71/monteer_lang.py, zinnummers van voorproef en melding +9 (gratis deel ervoor). Oorspronkelijk: Montage lange video VRoid-avatar naar printfiguur (regisseur-71, #1075; kopie van regisseur-32/monteer_lang.py, 8 dec 2026): stem eerst, beeld volgt.

In: de opnamemap van avatar_lang.py (scherm-ruw.ts, muis.txt, film.json; opgenomen met CC_TIJDEN) en de stemmap van
tijden_lang.py (stem-lang.wav, tijden.json). De opname wachtte bij elke stap op zijn zin, dus de stem gaat er zonder
knippen onder op t=0. Erbij: de echte muispijl op de plek uit muis.txt, grote ondertitels op de gemeten zinnen, een
klein hoofdstuklabel, en een zacht tikje bij elke echte klik. Geen muziek, geen ondergrond. Onder hoofdstuk 1 een
voorproef uit dezelfde opname met label "The result, later in this video" (zie voorproef()).
Uit: <uit>.mp4 (1920x1080, 30 bps), <uit>.srt, <uit>-hoofdstukken.txt.
    python3 monteer_lang.py <opnamemap> <stemmap> <uit.mp4>
    python3 monteer_lang.py --controle <uit.mp4> <stemmap>     (whisper: begin van elke zin binnen 0,3 s)
    python3 monteer_lang.py --beeld <opnamemap> <stemmap> <sec> <uit.jpg>   (één beeld met pijl en ondertitel)"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent / "geluid"))
import geluid as g  # noqa: E402

W, H, FPS, SR = 1920, 1080, 30, 48000
FONT = HIER.parent / "regisseur-31" / "fonts" / "Poppins-ExtraBold.ttf"   # OFL 1.1, won de blinde test lettertype
GROOT, BREED_MAX, ONDER_Y = 52, 1660, 1036


def font(k):
    return ImageFont.truetype(str(FONT), k)


def regels(tekst, f, breed):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    uit, nu = [], ""
    for w in tekst.split():
        p = (nu + " " + w).strip()
        if d.textlength(p, font=f) > breed and nu:
            uit.append(nu)
            nu = w
        else:
            nu = p
    return uit + [nu] if nu else uit


def ondertitel_stukken(z):
    """Lange zin in stukken van hooguit 2 regels; tijd per stuk naar het aantal tekens.
    5 dec (#909): eerst knippen op zinsgrenzen (. ? : !), en een deel van meer dan 2 regels op de komma het dichtst bij
    het midden, zodat er geen los "on the" onderaan een ondertitel blijft hangen."""
    import re
    f = font(GROOT)

    def delen(tekst):
        rs = regels(tekst, f, BREED_MAX)
        if len(rs) <= 2:
            return [rs]
        komma = [m.end() for m in re.finditer(r",\s", tekst)]
        if not komma:
            return [rs[i:i + 2] for i in range(0, len(rs), 2)]
        k = min(komma, key=lambda i: abs(i - len(tekst) / 2))
        return delen(tekst[:k].strip()) + delen(tekst[k:].strip())

    groepen = []
    for stuk in re.split(r"(?<=[.?!:])\s+", z["tekst"].strip()):
        if stuk:
            groepen += delen(stuk)
    samen = []                       # korte stukken samen, zolang het 2 regels blijft ("Wrong side? Click Flip side.")
    for gr in groepen:
        if samen:
            rs = regels(" ".join(samen[-1] + gr), f, BREED_MAX)
            if len(rs) <= 2:
                samen[-1] = rs
                continue
        samen.append(gr)
    groepen = samen
    tekens = [sum(len(r) for r in gr) for gr in groepen]
    t, duur, uit = z["begin"], z["eind"] - z["begin"], []
    for gr, n in zip(groepen, tekens):
        d = duur * n / sum(tekens)
        uit.append({"regels": gr, "begin": t, "eind": t + d})
        t += d
    return uit


def tekst_png(rs):
    f = font(GROOT)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lh = int(GROOT * 1.22)
    breed = max(d.textlength(r, font=f) for r in rs)
    hoog = lh * len(rs)
    y0 = ONDER_Y - hoog
    d.rounded_rectangle([(W - breed) / 2 - 30, y0 - 16, (W + breed) / 2 + 30, y0 + hoog + 10], radius=18,
                        fill=(12, 12, 14, 200))
    y = y0
    for r in rs:
        x = (W - d.textlength(r, font=f)) / 2
        d.text((x, y), r, font=f, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
        y += lh
    return im


def label_png(nr, naam):
    f = ImageFont.truetype(str(FONT), 30)
    t = f"{nr}  {naam}"
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    b = d.textlength(t, font=f)
    x, y = 96, 150
    d.rounded_rectangle([x, y, x + b + 40, y + 52], radius=26, fill=(255, 201, 74, 235))
    d.text((x + 20, y + 7), t, font=f, fill=(20, 20, 20))
    return im


def pijl():
    """Gewone witte muispijl met zwarte rand (standaardpijl van X en Blender), punt op (2, 2), zoals montage_cuts."""
    s = 1.45 * 1.25
    pts = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
    pts = [(2 + x * s, 2 + y * s) for x, y in pts]
    im = Image.new("RGBA", (44, 44), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon(pts, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2)
    return im


def muis_lees(opn):
    muis = {}
    for regel in (opn / "muis.txt").read_text().split("\n"):
        d = regel.split()
        if len(d) == 3:
            muis[int(round(float(d[0]) * FPS))] = (int(d[1]), int(d[2]))
    return muis


def beelden(pad, n, van=0):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(pad), "-vf", f"select=gte(n\\,{van})", "-vsync", "0",
                          "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    k, laatste = W * H * 3, None
    for _ in range(n):
        b = p.stdout.read(k)
        if len(b) < k:
            b = laatste
        laatste = b
        yield b
    p.stdout.close()


class Lagen:
    def __init__(self, tijden):
        self.subs = [s for z in tijden["zinnen"] for s in ondertitel_stukken(z)]
        if self.subs:   # de hook-vraag staat al op beeld 1, niet pas als de stem begint (proef 8 dec: beeld 0 zonder vraag)
            self.subs[0] = dict(self.subs[0], begin=0.0)
        self.hst = [(i + 1, h["naam"], h["begin"]) for i, h in enumerate(tijden["hoofdstukken"])]
        self.cache = {}

    def op(self, t):
        uit = []
        for i, s in enumerate(self.subs):
            if s["begin"] <= t < s["eind"] + 0.12:
                if ("s", i) not in self.cache:
                    self.cache[("s", i)] = tekst_png(s["regels"])
                uit.append(self.cache[("s", i)])
                break
        for nr, naam, b in self.hst[1:]:   # hoofdstuk 1 is de vraag zelf: geen label
            if b - 0.1 <= t < b + 2.8:
                if ("h", nr) not in self.cache:
                    self.cache[("h", nr)] = label_png(nr - 1, naam)
                uit.append(self.cache[("h", nr)])
        return uit


def voorproef(tijden):
    """8 dec (#1075, Kokoro-proef): tijdens hoofdstuk 1 (zin 1 tot 4, ±35 s) stond er een leeg Blender-raster, want de
    opname begint pas bij zin 5 met importeren. Nu draait daaronder een voorproef uit dezelfde echte opname: eerst de
    hele figuur (vanaf Export, zin 38), dan de knie die buigt, stopt en rood wordt (zin 32 en 33), dan weer de figuur.
    Met een label "The result, later in this video", zodat niemand denkt dat het al klaar is.
    Geeft een lijst (bron_beeld_van, aantal) en het aantal beelden van de voorproef."""
    z = {x["nr"]: x for x in tijden["zinnen"]}
    if len(tijden["hoofdstukken"]) < 2 or not all(k in z for k in (41, 42, 47)):
        return [], 0
    lang = int(round((tijden["hoofdstukken"][1]["begin"] - 0.1) * FPS))
    knie_van = int(round((z[41]["begin"] - 0.3) * FPS))
    knie_n = int(round((z[42]["eind"] + 0.2) * FPS)) - knie_van
    fig_van = int(round(z[47]["begin"] * FPS))
    eerst = min(6 * FPS, lang)
    knie_n = min(knie_n, lang - eerst)
    rest = lang - eerst - knie_n
    stukken = [(fig_van, eerst), (knie_van, knie_n), (fig_van + eerst, rest)]
    return [s for s in stukken if s[1] > 0], lang


def voorproef_label():
    f = ImageFont.truetype(str(FONT), 30)
    t = "The result, later in this video"
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    b = d.textlength(t, font=f)
    x, y = 96, 150
    d.rounded_rectangle([x, y, x + b + 40, y + 52], radius=26, fill=(255, 255, 255, 235))
    d.text((x + 20, y + 7), t, font=f, fill=(20, 20, 20))
    return im


def melding(opn, tijden):
    """8 dec (#1075, Kokoro-proef 48088450701): na Figure from rig zegt Pro in de statusbalk waarom de nek is
    overgeslagen, maar die melding staat er maar een paar beelden en zit achter de ondertitel; zin 30 legt het pas
    20 s later uit. Nu: het laatste echte beeld met die gele melding (zin 25 tot 29) uit dezelfde opname knippen en
    tijdens zin 30 groot boven in beeld zetten, met wat het is. Geeft een RGBA-laag of None."""
    z = {x["nr"]: x for x in tijden["zinnen"]}
    if not all(k in z for k in (34, 38, 39)):
        return None
    van = int(z[34]["begin"] * FPS)
    n = int(z[38]["begin"] * FPS) - van
    y0, hb = 1036, 40
    beste = None
    for k, b in enumerate(beelden(opn / "scherm-ruw.ts", n, van=van)):
        a = np.frombuffer(b, np.uint8).reshape(H, W, 3)[y0:y0 + hb]
        geel = (a[..., 0] > 150) & (a[..., 1] > 120) & (a[..., 2] < 90)
        if geel.sum() > 15:
            beste = a.copy()
    if beste is None:
        return None
    # de doos van de melding: kolommen die lichter zijn dan de lege statusbalk
    kol = np.where(beste.max(axis=2).max(axis=0) > 70)[0]
    kol = kol[(kol > 200) & (kol < 1800)]
    if len(kol) < 50:
        return None
    xa, xb = max(0, kol.min() - 8), min(W, kol.max() + 8)
    geel = np.where(((beste[..., 0] > 150) & (beste[..., 1] > 120) & (beste[..., 2] < 90)).any(axis=1))[0]
    ya, yb = max(0, geel.min() - 5), min(hb, geel.max() + 6)   # alleen de doos, niet de tijdlijn erboven
    stuk = Image.fromarray(beste[ya:yb, xa:xb]).convert("RGBA")
    f = 1.7 if (xb - xa) * 1.7 < W - 120 else (W - 120) / (xb - xa)
    stuk = stuk.resize((int(stuk.width * f), int(stuk.height * f)), Image.LANCZOS)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fk = ImageFont.truetype(str(FONT), 28)
    kop = "Pro's message right after Figure from rig"
    x = (W - stuk.width) // 2
    y = 150
    d.rounded_rectangle([x - 18, y - 58, x + stuk.width + 18, y + stuk.height + 18], radius=18, fill=(20, 20, 20, 235))
    d.text((x, y - 50), kop, font=fk, fill=(255, 255, 255))
    im.alpha_composite(stuk, (x, y))
    return im


def melding_tijd(tijden):
    z = {x["nr"]: x for x in tijden["zinnen"]}
    return (z[39]["begin"], z[39]["eind"] + 0.3) if 39 in z else (0, 0)


def maak_beeld(b, i, muis, laatst, lagen, pl, bron=None, extra=None):
    im = Image.frombytes("RGB", (W, H), b).convert("RGBA")
    for e in (extra if isinstance(extra, list) else [extra]):
        if e is not None:
            im.alpha_composite(e)
    for laag in lagen.op(i / FPS):
        im.alpha_composite(laag)
    m = muis.get(i if bron is None else bron, laatst)
    if m:
        im.alpha_composite(pl, (max(0, min(W - 44, m[0] - 2)), max(0, min(H - 44, m[1] - 2))))
    return im.convert("RGB"), m


def srt_tijd(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    opn, stemmap, uit = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    tijden = json.loads((stemmap / "tijden.json").read_text())
    film = json.loads((opn / "film.json").read_text())
    n = int(round(tijden["lengte"] * FPS))
    muis, lagen, pl = muis_lees(opn), Lagen(tijden), pijl()
    tmp = uit.with_suffix(".beeld.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
    laatst = None
    stukken, lang = voorproef(tijden)
    label = voorproef_label()
    i = 0
    for van, aantal in stukken:
        for k, b in enumerate(beelden(opn / "scherm-ruw.ts", aantal, van=van)):
            im, laatst = maak_beeld(b, i, muis, laatst, lagen, pl, bron=van + k, extra=label)
            enc.stdin.write(im.tobytes())
            i += 1
    ml, (ma, mb) = melding(opn, tijden), melding_tijd(tijden)
    for b in beelden(opn / "scherm-ruw.ts", n - lang, van=lang):
        im, laatst = maak_beeld(b, i, muis, laatst, lagen, pl, extra=ml if ma <= i / FPS < mb else None)
        enc.stdin.write(im.tobytes())
        i += 1
    enc.stdin.close()
    enc.wait()
    # geluid: alleen de stem en een zacht tikje bij elke echte klik
    ruw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(stemmap / "stem-lang.wav"), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    sp = np.frombuffer(ruw, np.float32)
    ns = n * SR // FPS
    mix = np.zeros(ns, np.float32)
    mix[:min(ns, len(sp))] = sp[:ns]
    for kt in film["kliks"]:
        g.plak(mix, kt, g.tik() * 0.8)
    fo = int(0.6 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    st = np.stack([mix, mix], axis=1)
    wav = uit.with_suffix(".wav")
    with wave.open(str(wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((np.clip(st, -0.98, 0.98) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(wav), "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", str(uit)], check=True)
    tmp.unlink()
    wav.unlink()
    srt = []
    for k, s in enumerate(lagen.subs, 1):
        srt.append(f"{k}\n{srt_tijd(s['begin'])} --> {srt_tijd(s['eind'])}\n" + "\n".join(s["regels"]) + "\n")
    uit.with_suffix(".srt").write_text("\n".join(srt))
    hs = [f"{int(h['begin'] if i else 0) // 60}:{int(h['begin'] if i else 0) % 60:02d} {h['naam']}"
          for i, h in enumerate(tijden["hoofdstukken"])]
    Path(str(uit.with_suffix("")) + "-hoofdstukken.txt").write_text("\n".join(hs) + "\n")
    print(json.dumps({"duur": round(n / FPS, 2), "kliks": len(film["kliks"]), "vangnet": film["vangnet"],
                      "laat": film.get("laat", []), "hoofdstukken": hs, "stem": tijden["stem"].get("soort")}))


def controle():
    """Whisper hoort de klare film; per zin het eerste woord tegen het begin in tijden.json (moet binnen 0,3 s)."""
    import difflib
    import re
    from faster_whisper import WhisperModel
    mp4, stemmap = Path(sys.argv[2]), Path(sys.argv[3])
    tijden = json.loads((stemmap / "tijden.json").read_text())
    ruw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(ruw, np.float32)
    seg, _ = WhisperModel("small.en", compute_type="int8").transcribe(x, word_timestamps=True, language="en")
    ws = [(re.sub(r"[^a-z0-9]", "", w.word.lower()), w.start) for s in seg for w in s.words]
    ws = [w for w in ws if w[0]]
    script = []
    for i, z in enumerate(tijden["zinnen"]):
        for j, w in enumerate(z["tekst"].split()):
            w = re.sub(r"[^a-z0-9]", "", w.lower())
            if w:
                script.append((w, i, j))
    sm = difflib.SequenceMatcher(a=[s[0] for s in script], b=[w[0] for w in ws], autojunk=False)
    eerste, per_woord = {}, {}
    for blok in sm.get_matching_blocks():
        for k in range(blok.size):
            w, i, j = script[blok.a + k]
            per_woord[(i, j)] = ws[blok.b + k][1]
            if i not in eerste or j < eerste[i][0]:
                eerste[i] = (j, ws[blok.b + k][1])
    # whisper zegt welk woord waar ongeveer valt; het echte begin is waar de klank na een stil stuk opkomt
    # (ruwe woordtijden van whisper wijken tot ±0,5 s af, zie stem/LEESMIJ.md)
    k = 160   # 10 ms bij 16 kHz
    rms = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(3 * k) / (3 * k), mode="same")[::k])
    drempel = 0.2 * np.percentile(rms, 95)

    def opkomst(t, tot=None):
        """De opkomst in [t-0,6, t+1,0] met het langste stille stuk ervoor (de pauze tussen zinnen wint van een
        korte stilte binnen een zin). Tot 1,0 s erna: in de proef van 28 nov zette whisper "now" van zin 7 0,59 s
        te vroeg, midden in de pauze, en viel de echte opkomst net buiten het oude venster van 0,6 s."""
        # tot: begin van het volgende woord. Proef 29 nov: whisper rekte "click" van zin 23 1,05 s naar voren
        # (de klank zelf kwam pas vlak voor "cuts"), dus zoek tot dat volgende woord als dat later valt.
        eind = max(t + 1.0, min(tot, t + 2.0)) if tot else t + 1.0
        a_, b_ = max(1, int((t - 0.6) * 100)), min(len(rms) - 1, int(eind * 100))
        beste, lang = t, 0
        for j in range(a_, b_):
            if rms[j] > drempel and rms[j - 1] <= drempel:
                n = 0
                while j - 1 - n >= 0 and rms[j - 1 - n] <= drempel:
                    n += 1
                if n > lang:
                    beste, lang = j / 100, n
        return beste
    uitslag, fout, uitleg = [], 0, []
    for i, z in enumerate(tijden["zinnen"]):
        if i not in eerste or eerste[i][0] > 2:
            uitslag.append([z["nr"], None])
            continue
        volgend = per_woord.get((i, eerste[i][0] + 1))
        verschil = round(opkomst(float(eerste[i][1]), float(volgend) if volgend is not None else None) - z["begin"], 2)
        fout += int(abs(verschil) > 0.3)
        uitslag.append([z["nr"], verschil])
        if abs(verschil) > 0.3:
            # om na te gaan of het de stem is of de meting: welk woord whisper koos en wat hij rond het begin hoorde
            rond = [(w, round(float(t), 2)) for w, t in ws if z["begin"] - 2.5 <= t <= z["begin"] + 1.5]
            uitleg.append({"zin": z["nr"], "begin": z["begin"], "woord_nr": eerste[i][0],
                           "woord_t": round(float(eerste[i][1]), 2), "rond_begin": rond})
    for u in uitleg:
        print(json.dumps(u), file=sys.stderr)
    gemeten = [abs(u[1]) for u in uitslag if u[1] is not None]
    print(json.dumps({"zinnen": len(uitslag), "gemeten": len(gemeten), "buiten_0_3": fout,
                      "grootste": max(gemeten) if gemeten else None, "per_zin": uitslag}))
    sys.exit(1 if fout or len(gemeten) < len(uitslag) - 2 else 0)


def een_beeld():
    opn, stemmap, sec, uit = Path(sys.argv[2]), Path(sys.argv[3]), float(sys.argv[4]), Path(sys.argv[5])
    tijden = json.loads((stemmap / "tijden.json").read_text())
    i = int(round(sec * FPS))
    muis = muis_lees(opn)
    bron, extra, t = i, None, 0
    for van, aantal in voorproef(tijden)[0]:
        if t <= i < t + aantal:
            bron, extra = van + i - t, voorproef_label()
        t += aantal
    ma, mb = melding_tijd(tijden)
    if extra is None and ma <= sec < mb:
        extra = melding(opn, tijden)
    b = next(beelden(opn / "scherm-ruw.ts", 1, van=bron))
    im, _ = maak_beeld(b, i, muis, muis.get(bron), Lagen(tijden), pijl(), bron=bron, extra=extra)
    im.save(uit, quality=90)


if __name__ == "__main__":
    {"--controle": controle, "--beeld": een_beeld}.get(sys.argv[1], main)()
