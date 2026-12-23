"""Montage van de lange film "Bone Heat Weighting". Gewone Python met Pillow en numpy, geen Blender. Knippen en teksten: lang_bind_knippen.json.
  python lang_bind_montage.py plan [ridder]               zonder opname: duur, leestijd, regelbreedte, hoofdstukken
  python lang_bind_montage.py controle <map>              past elke knip, kloppen de metingen, zijn er noodgrepen? Map bevat los/ naden/ kopie/ bind/
  python lang_bind_montage.py blad <map> <uit.jpg>        een beeld per knip, zoals het in de film komt (geen ffmpeg)
  python lang_bind_montage.py mini <map> <uit.png>        miniatuurvoorstel 1280x720
  python lang_bind_montage.py tekst <map> <uit zonder extensie>   .srt en -youtube.txt (titel, beschrijving, hoofdstukken)
  python lang_bind_montage.py film <map> <uit.mp4>        de film; zet ook .srt en -youtube.txt neer. MUZIEK=<bestand> legt muziek eronder
NOOD_OK=1 laat noodgrepen door, maar pas nadat iemand die beelden heeft bekeken. PROEF=1 staat losse, ontbrekende runs toe in controle en blad.
Kleur: schermafdrukken blijven sRGB, de film krijgt bt709 met de juiste vlaggen; er zit geen kleurfilter op."""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(os.environ.get("KNIPPEN") or os.path.join(HIER, "lang_bind_knippen.json"), encoding="utf-8"))
FPS, (B, H) = K["fps"], K["venster"]
RUNS, EXTRA = ("los", "naden", "kopie", "bind"), "ridder"       # ridder mag ontbreken: dan vallen zijn blokken weg
VET, NORMAAL = "C:/Windows/Fonts/seguibl.ttf", "C:/Windows/Fonts/seguisb.ttf"
MAAT, ONDER, MAXB = 46, 1030, 1560                  # letter, onderkant tekstvlak, breedste regel
TEMPO, INZOOM = 2.0, 0.5                            # hoogste versnelling; seconden om in te zoomen
ACCENT = (73, 237, 207)


def stop(t):
    sys.exit("[langbind] FOUT " + t)


# ---------- opnames en teksten

def laad(root):
    uit = {}
    for r in RUNS:
        pad = os.path.join(root, r, "opname.json")
        if not os.path.exists(pad):
            if os.environ.get("PROEF") == "1":
                print(f"[langbind] run {r} ontbreekt nog")
                continue
            stop(f"{pad} ontbreekt")
        uit[r] = json.load(open(pad, encoding="utf-8"))
        uit[r]["map"] = os.path.join(root, r)
    pad = os.path.join(root, EXTRA, "opname.json")
    if os.path.exists(pad) and os.environ.get("RIDDER") != "0":
        d = json.load(open(pad, encoding="utf-8"))
        if d.get("klaar"):
            uit[EXTRA] = dict(d, map=os.path.join(root, EXTRA))
        else:
            print("[langbind] LET OP run ridder is mislukt en blijft uit de film")
    zonder_extra(EXTRA in uit)
    return uit


def zonder_extra(aanwezig):
    """Blokken met "alleen" horen bij de film met of juist zonder de extra run. duur in de json is de film zonder die run."""
    def lengte():
        return sum(k["sec"] for b in K["blokken"] for k in b["knippen"])
    alles, zonder = K["blokken"], [b for b in K["blokken"] if b.get("alleen") != EXTRA]
    K["blokken"] = zonder
    basis = lengte()
    if aanwezig:
        K["blokken"] = [b for b in alles if b.get("alleen") != "geen " + EXTRA]
        K["duur"] = round(K["duur"] + lengte() - basis, 2)
    K["beschrijving"] = [r if isinstance(r, str) else r["met"] if aanwezig else r["zonder"] for r in K["beschrijving"]]


def tekst_van(t, info):
    """(zin, seconden). Een tekst met `als` volgt de meting, zodat de film nooit iets zegt wat de opname tegenspreekt."""
    if not isinstance(t, dict):
        return t[0], t[1]
    run, sleutel = t["als"]
    if info is None or run not in info:
        return max(t["keuze"].values(), key=len), t["sec"]
    w = str(info[run]["meting"].get(sleutel))
    if w not in t["keuze"]:
        stop(f"meting {run}.{sleutel} = {w}: daar is geen tekst voor (wel voor {', '.join(t['keuze'])})")
    return t["keuze"][w], t["sec"]


def tijdlijn(info=None):
    """[(van, tot, zin)] en [(tijd, hoofdstuk)] in seconden."""
    zinnen, hoofd, t = [], [], 0.0
    for b in K["blokken"]:
        if "hoofdstuk" in b:
            hoofd.append((t, b["hoofdstuk"]))
        s = t
        for x in b["teksten"]:
            zin, sec = tekst_van(x, info)
            zinnen.append((s, s + sec, zin))
            s += sec
        d = sum(k["sec"] for k in b["knippen"])
        if abs(s - t - d) > 0.01:
            stop(f"blok '{zinnen[-1][2][:40]}': teksten {s - t:.2f} s, knippen {d:.2f} s")
        t += d
    if abs(t - K["duur"]) > 0.05:
        stop(f"samen {t:.2f} s, in de json staat {K['duur']}")
    return zinnen, hoofd


def plan(info=None):
    zinnen, hoofd = tijdlijn(info)
    f, fout = ImageFont.truetype(NORMAAL, MAAT), []
    for a, e, z in zinnen:
        regels = z.split("\n")
        nodig = max(K["min_tekst_s"], len(z) / 17)
        if e - a + 0.01 < nodig:
            fout.append(f"{a:6.1f} s: {e - a:.1f} s is te kort, nodig {nodig:.1f}: {z!r}")
        if len(regels) > 2 or max(f.getlength(r) for r in regels) > MAXB:
            fout.append(f"{a:6.1f} s: past niet in twee regels: {z!r}")
    t, vet = 0.0, ImageFont.truetype(VET, 44)
    for b in K["blokken"]:
        eind, vakjes = t, []                            # per zin: van, tot, aantal tekens
        for x in b["teksten"]:
            zin, sec = tekst_van(x, info)
            vakjes.append([eind, eind + sec, len(zin)])
            eind += sec
        for k in b["knippen"]:
            toets = k.get("toets")
            if toets:                                   # wat de kijker moet doen, moet hij ook kunnen lezen
                next(v for v in reversed(vakjes) if t >= v[0] - 0.01)[2] += len(toets)
                nodig = max(K["min_toets_s"], len(toets) / 17)
                if k["sec"] + 0.01 < nodig:
                    fout.append(f"{t:6.1f} s: {k['sec']:.1f} s is te kort voor de toets, nodig {nodig:.1f}: {toets!r}")
                if vet.getlength(toets) > MAXB:
                    fout.append(f"{t:6.1f} s: toets past niet: {toets!r}")
            t += k["sec"]
        for a, e, tekens in vakjes:                     # zin en toetsen staan tegelijk in beeld, dus samen ook te lezen
            if tekens > 17 * (e - a) + 0.2:
                fout.append(f"{a:6.1f} s: zin en toetsen samen {tekens} tekens in {e - a:.1f} s, nodig {tekens / 17:.1f}")
    for (a, n), (e, _) in zip(hoofd, hoofd[1:] + [(K["duur"], "")]):
        if e - a < 10:
            fout.append(f"hoofdstuk {n} is korter dan 10 s: YouTube toont de hoofdstukken dan niet")
    if hoofd[0][0] != 0:
        fout.append("eerste hoofdstuk begint niet op 0:00")
    if fout:
        stop("plan\n  " + "\n  ".join(fout))
    print(f"[langbind] plan goed: {klok(K['duur'])}, {len(zinnen)} teksten, {sum(len(b['knippen']) for b in K['blokken'])} knippen")
    for t, n in hoofd:
        print(f"  {klok(t)} {n}")


def klok(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def bereik(info, k):
    """Beeldnummers van deel t/m tot in die run."""
    r = info[k["run"]]
    for d in (k["deel"], k.get("tot", k["deel"])):
        if d not in r["delen"]:
            stop(f"run {k['run']} heeft geen deel {d}")
    a, e = r["delen"][k["deel"]], r["delen"][k.get("tot", k["deel"])]
    later = [v for v in r["delen"].values() if v > e]
    return a, min(later) if later else len(r["beelden"])


def rij(info, k):
    """Welk opnamebeeld hoort bij elk filmbeeld van deze knip."""
    a, e = bereik(info, k)
    n, bron = round(k["sec"] * FPS), (e - a) / info[k["run"]]["fps"]
    tempo = min(TEMPO, max(1.0, bron / k["sec"]))
    return [min(e - 1, a + int(i / FPS * tempo * info[k["run"]]["fps"])) for i in range(n)], bron, tempo


def controle(info):
    fout, let = [], []
    for r, d in info.items():
        if not d.get("klaar"):
            fout.append(f"run {r} is niet klaar")
        if d["venster"] != [B, H]:
            fout.append(f"run {r}: venster {d['venster']}")
        if d.get("kleur") != "Standard":
            fout.append(f"run {r}: kleur {d.get('kleur')}, hoort Standard te zijn")
        if not str(d.get("blender", "")).startswith("5.3"):
            fout.append(f"run {r}: Blender {d.get('blender')}, de tekst zegt 5.3")
        for n in d.get("nood", []):
            let.append(f"NOODGREEP {r} beeld {n['beeld']}: {n['wat']}")
    for run, sleutel, hoort in K["eisen"]:
        if run in info and info[run]["meting"].get(sleutel) != hoort:
            fout.append(f"meting {run}.{sleutel} = {info[run]['meting'].get(sleutel)}, de film zegt {hoort}")
    n = 0
    for b in K["blokken"]:
        for k in b["knippen"]:
            if k["run"] not in info:
                continue
            a, e = bereik(info, k)
            if e <= a:
                fout.append(f"{k['run']}.{k['deel']} heeft geen beelden")
                continue
            for w, (x, y, br, ho) in (("beeld", [*k["beeld"], k["beeld"][2] * H / B] if "beeld" in k else [0, 0, B, H]),
                                      ("kader", k.get("kader", [0, 0, 1, 1]))):
                if x < 0 or y < 0 or x + br > B or y + ho > H or (w == "beeld" and br < B / 2):
                    fout.append(f"{k['run']}.{k['deel']}: {w} valt buiten het scherm of vergroot meer dan 2x")
            q, bron, tempo = rij(info, k)
            n += 1
            if bron > TEMPO * k["sec"] + 0.1:
                let.append(f"{k['run']}.{k['deel']}: {bron:.1f} s opname in {k['sec']} s, het einde valt weg")
            if bron < 0.4 * k["sec"]:
                let.append(f"{k['run']}.{k['deel']}: {bron:.1f} s opname, staat {k['sec'] - bron:.1f} s stil")
    for t in let:
        print("[langbind] LET OP " + t)
    if fout:
        stop("controle\n  " + "\n  ".join(fout))
    print(f"[langbind] controle goed: {n} knippen passen")
    return any(t.startswith("NOODGREEP") for t in let)


# ---------- beeld

class Bron:
    def __init__(self, info):
        self.info, self.im, self.sleutel, self.melding_, self.menu_ = info, None, None, {}, {}

    def lees(self, run, nr):
        r = self.info[run]
        s = (run, r["beelden"][nr]["png"])
        if s != self.sleutel:
            self.im, self.sleutel = Image.open(os.path.join(r["map"], s[1])).convert("RGB"), s
            if self.im.size != (B, H):
                stop(f"{run}/{s[1]} is {self.im.size}")
        return self.im

    def melding(self, run, deel):
        """De waarschuwing uit de statusbalk: het stuk dat afwijkt van de kale balk (zoals in bind_opname.py)."""
        if (run, deel) not in self.melding_:
            hoog = max(8, self.info[run]["statusbalk"])
            im = self.lees(run, self.info[run]["delen"][deel])
            a = np.asarray(im.crop((0, H - hoog + 2, B, H - 2)), dtype=np.int16)
            kaal = np.median(a[:, :max(8, B // 60)].reshape(-1, 3), axis=0)
            kol = np.flatnonzero((np.abs(a - kaal).max(axis=2) > 12).sum(axis=0) > 2)
            if len(kol) < 100:
                stop(f"geen melding in de statusbalk van {run}.{deel}: kijk naar dat beeld")
            m = im.crop((max(0, int(kol[0]) - 14), H - hoog, min(B, int(kol[-1]) + 15), H))
            self.melding_[run, deel] = m.resize((1240, round(m.height * 1240 / m.width)), Image.LANCZOS)
        return self.melding_[run, deel]

    def menu(self, k):
        """Waar verscheen het menu? Verschil tussen het beeld ervoor en het eerste beeld van de scene."""
        s = (k["run"], k["deel"])
        if s not in self.menu_:
            n = self.info[k["run"]]["delen"][k["deel"]]
            voor = np.asarray(self.lees(k["run"], max(0, n - 1)), dtype=np.int16)
            na = np.asarray(self.lees(k["run"], n), dtype=np.int16)
            d = np.abs(na - voor).max(axis=2) > 14
            d[H - max(8, self.info[k["run"]]["statusbalk"]):] = False
            ys, xs = np.flatnonzero(d.sum(axis=1) > 20), np.flatnonzero(d.sum(axis=0) > 20)
            if len(xs) < 40 or len(ys) < 40:
                print(f"[langbind] LET OP geen menu gezien in {s[0]}.{s[1]}: kijk of het menu openging")
                self.menu_[s] = None
            else:
                r = [int(xs[0]), int(ys[0]), int(xs[-1] - xs[0]), int(ys[-1] - ys[0])]
                if r[2] > 0.75 * B:
                    print(f"[langbind] LET OP {s[0]}.{s[1]}: verschil is bijna het hele scherm, niet ingezoomd")
                    r = None
                self.menu_[s] = r
        return self.menu_[s]

    def vak(self, k):
        z = k.get("zoom")
        if not z:
            return None
        r = self.menu(k) if z == "menu" else self.info[k["run"]]["vakken"].get(k.get("tot", k["deel"]), {}).get(z)
        if r is None:
            if z != "menu":
                print(f"[langbind] LET OP {k['run']}.{k['deel']}: vak {z} stond niet in beeld")
            return None
        return [*r[:3], min(r[3], 500)] if z == "paneel" else r          # alleen het gevulde stuk van het zijpaneel


def uitsnede(r):
    """Vak met lucht, 16:9, hooguit 2x vergroot en binnen het scherm. Geeft (x, y, breedte)."""
    x, y, b, h = r
    br = min(B, max(B / 2.0, b * 1.25, h * 1.35 * B / H))         # onderin komt de tekst, dus hoger vak dan nodig
    ho = br * H / B
    mx, my = x + b / 2, y + h / 2 + ho * 0.10
    return max(0, min(B - br, mx - br / 2)), max(0, min(H - ho, my - ho / 2)), br


_pijlen = {}


def pijl(k=2.0, s=4):
    if "p" not in _pijlen:
        vorm = [(0, 0), (0, 17), (4, 13.2), (6.8, 19.4), (9.6, 18.2), (6.9, 12.2), (12.4, 12.2)]
        im = Image.new("RGBA", (int(18 * k * s), int(24 * k * s)), (14, 19, 27, 0))
        p = [((x + 2) * k * s, (y + 2) * k * s) for x, y in vorm]
        d = ImageDraw.Draw(im)
        d.polygon(p, fill=(255, 255, 255, 255))
        d.line(p + p[:2], fill=(14, 19, 27, 255), width=int(1.5 * k * s), joint="curve")
        _pijlen["p"] = im.resize((im.width // s, im.height // s), Image.LANCZOS)
    return _pijlen["p"], 2 * k


_lagen = {}


def laag(zin, toets, boven=False):
    """Tekst onderin op een donker vlak, de toets groot erboven. boven: bovenin, als het paneel linksonder in beeld moet blijven."""
    if (zin, toets, boven) not in _lagen:
        im = Image.new("RGBA", (B, H), (0, 0, 0, 0))
        d, f = ImageDraw.Draw(im), ImageFont.truetype(NORMAAL, MAAT)
        regels, rh = zin.split("\n"), round(MAAT * 1.28)
        b, h = max(f.getlength(r) for r in regels) + 72, rh * len(regels) + 34
        top = (130 if toets else 50) if boven else ONDER - h
        d.rounded_rectangle((B / 2 - b / 2, top, B / 2 + b / 2, top + h), 16, fill=(14, 19, 27, 224))
        for i, r in enumerate(regels):
            d.text((B / 2, top + 17 + rh * i + rh / 2), r, font=f, fill=(255, 255, 255, 255), anchor="mm")
        if toets:
            g = ImageFont.truetype(VET, 44)
            tb = g.getlength(toets) + 56
            d.rounded_rectangle((B / 2 - tb / 2, top - 92, B / 2 + tb / 2, top - 18), 12, fill=(245, 246, 248, 255), outline=(14, 19, 27, 255), width=3)
            d.text((B / 2, top - 56), toets, font=g, fill=(14, 19, 27, 255), anchor="mm")
        vak = im.getbbox()
        _lagen[zin, toets, boven] = im.crop(vak), vak[:2], top
    return _lagen[zin, toets, boven]


def teken(bron, k, nr, i, zin):
    """Een filmbeeld: opname, muispijl, inzoomen, kader om het vak, melding vergroot, tekst en toets."""
    im = bron.lees(k["run"], nr).copy()
    m, (p, hoek) = bron.info[k["run"]]["beelden"][nr]["muis"], pijl()
    im.paste(p, (round(m[0] - hoek), round(m[1] - hoek)), p)
    r = bron.vak(k) if k.get("zoom") else None
    doel = k["beeld"] if k.get("beeld") else uitsnede(r) if r else None
    x, y, s, e = 0, 0, 1.0, 1.0
    if doel:
        e = min(1.0, (i + 1) / (INZOOM * FPS)) if k.get("zoom_in", True) else 1.0
        e = e * e * (3 - 2 * e)
        x, y, b = (q * e + v * (1 - e) for q, v in zip(doel, (0, 0, B)))
        im = im.resize((B, H), Image.LANCZOS, box=(x, y, min(B, x + b), min(H, y + b * H / B)))
        s = B / b
    om = k.get("kader") or (r if r and k["zoom"] in ("hud", "eigenschappen", "paneel") else None)
    if om and e == 1.0:
        v = [(om[0] - x) * s, (om[1] - y) * s, (om[0] + om[2] - x) * s, (om[1] + om[3] - y) * s]
        v = [max(4, v[0]), max(4, v[1]), min(B - 5, v[2]), min(H - 5, v[3])]
        bm, hm = (0.9 * s * om[2], 0.9 * s * om[3]) if k.get("kader") else (40, 40)     # een eigen kader hoort er helemaal in te passen
        if v[2] - v[0] > bm and v[3] - v[1] > hm:
            ImageDraw.Draw(im).rounded_rectangle(v, 10, outline=ACCENT, width=6 if k.get("kader") else 4)
        elif k.get("kader"):
            stop(f"{k['run']}.{k['deel']}: het kader valt buiten de uitsnede")
    l, plek, top = laag(zin, k.get("toets"), k.get("zoom") == "hud" and r is not None)
    if k.get("loep"):
        g = bron.melding(k["run"], k["loep"])
        lx, ly = (B - g.width) // 2, top - g.height - 34 - (92 if k.get("toets") else 0)
        ImageDraw.Draw(im).rectangle((lx - 4, ly - 4, lx + g.width + 3, ly + g.height + 3), fill=(230, 230, 230))
        im.paste(g, (lx, ly))
    im.paste(l, plek, l)
    return im


def stroom(info):
    """Alle filmbeelden op volgorde: (knip, opnamebeeld, nummer in de knip, tekst)."""
    zinnen, _ = tijdlijn(info)
    t, z = 0, 0
    for b in K["blokken"]:
        for k in b["knippen"]:
            q = rij(info, k)[0]
            for i, nr in enumerate(q):
                while z + 1 < len(zinnen) and t / FPS >= zinnen[z + 1][0] - 1e-6:
                    z += 1
                yield k, nr, i, zinnen[z][2]
                t += 1


# ---------- uitvoer

def nieuw(pad):
    if os.path.exists(pad):
        stop(f"{pad} bestaat al, ik overschrijf niets")
    return pad


def teksten(info, stam):
    zinnen, hoofd = tijdlijn(info)

    def srt(s):
        ms = round(s * 1000)
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(nieuw(stam + ".srt"), "w", encoding="utf-8", newline="\n") as f:
        for i, (a, e, z) in enumerate(zinnen, 1):
            f.write(f"{i}\n{srt(a)} --> {srt(e - 0.04)}\n{z}\n\n")
    versie = info["bind"]["click_bind"] if info and "bind" in info else "0.2.4"
    lijst = "\n".join(f"{klok(t)} {n}" for t, n in hoofd)
    b = "\n".join(K["beschrijving"]).replace("{hoofdstukken}", lijst).replace("{click_bind}", str(versie))
    with open(nieuw(stam + "-youtube.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"TITEL\n{K['titel']}\n\nBESCHRIJVING\n{b}\n")
    print(f"[langbind] {stam}.srt en {stam}-youtube.txt")


def blad(info, uit):
    nieuw(uit)
    bron, klein = Bron(info), []
    if all(r in info for r in RUNS):
        for k, nr, i, zin in stroom(info):
            if i == round(k["sec"] * FPS) * 2 // 3:
                klein.append(teken(bron, k, nr, i, zin).resize((B // 4, H // 4), Image.LANCZOS))
    else:                                           # proef met een deel van de runs
        for b in K["blokken"]:
            zin = tekst_van(b["teksten"][0], info)[0]
            for k in b["knippen"]:
                if k["run"] in info:
                    q = rij(info, k)[0]
                    i = len(q) * 2 // 3
                    klein.append(teken(bron, k, q[i], i, zin).resize((B // 4, H // 4), Image.LANCZOS))
    vel = Image.new("RGB", (4 * (B // 4), -(-len(klein) // 4) * (H // 4)))
    for i, im in enumerate(klein):
        vel.paste(im, (i % 4 * (B // 4), i // 4 * (H // 4)))
    vel.save(uit, quality=86)
    print(f"[langbind] {uit}: {len(klein)} knippen")


def mini(info, uit):
    """Links de fout, rechts dezelfde figuur en houding na de gratis fix 1. Dus eerlijk: het is niet het beeld van Click Bind."""
    nieuw(uit)
    m, bron = K["miniatuur"], Bron(info)
    vel, f = Image.new("RGB", (1280, 720), (14, 19, 27)), ImageFont.truetype(VET, 104)
    d = ImageDraw.Draw(vel)
    for kant, (run, deel, na) in enumerate((m["links"], m["rechts"])):
        r = info[run]
        im = bron.lees(run, r["delen"][deel] + round(na * r["fps"]))
        x, y, b, h = r["vakken"][deel]["venster3d"]
        br = h * 636 / 720                          # rechterarm van het figuur staat links in beeld: daar gebeurt het
        mx = min(max(x + br / 2, x + b * 0.40), x + b - br / 2)
        deelbeeld = im.crop((round(mx - br / 2), y, round(mx + br / 2), y + h)).resize((636, 720), Image.LANCZOS)
        vel.paste(deelbeeld, (kant * 644, 0))
        kleur = (255, 92, 77) if kant == 0 else ACCENT
        d.text((kant * 644 + 318, 640), m["woorden"][kant], font=f, fill=kleur, anchor="mm", stroke_width=10, stroke_fill=(14, 19, 27))
    g = bron.melding(*m["melding"])
    g = g.resize((1180, round(g.height * 1180 / g.width)), Image.LANCZOS)
    d.rectangle((46, 26, 46 + 1188, 26 + g.height + 8), fill=(230, 230, 230))
    vel.paste(g, (50, 30))
    vel.save(uit)
    print(f"[langbind] miniatuurvoorstel {uit}")


def film(info, uit):
    stam, muziek = os.path.splitext(uit)[0], os.environ.get("MUZIEK")
    for p in (uit, stam + ".srt", stam + "-youtube.txt"):
        nieuw(p)
    bron, vorig, ruw, n, totaal = Bron(info), None, None, 0, round(K["duur"] * FPS)
    cmd = ["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B}x{H}", "-r", str(FPS), "-i", "-"]
    if muziek:
        cmd += ["-stream_loop", "-1", "-i", muziek, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "160k", "-af",
                f"volume={os.environ.get('VOLUME', '0.25')},afade=t=in:d=1.5,afade=t=out:st={K['duur'] - 3}:d=3", "-t", str(K["duur"])]
    else:
        cmd += ["-an"]
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "slow", "-crf", str(K["crf"]), "-threads", "2", "-pix_fmt",
            "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", uit]
    f = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k, nr, i, zin in stroom(info):
        zoomt = min(i + 1, math.ceil(INZOOM * FPS)) if k.get("zoom") or k.get("beeld") else 0
        r = info[k["run"]]["beelden"][nr]
        s = (id(k), r["png"], tuple(r["muis"]), zoomt, zin)
        if s != vorig:                              # stilstaand beeld hoeft maar een keer getekend te worden
            ruw, vorig = teken(bron, k, nr, i, zin).tobytes(), s
        f.stdin.write(ruw)
        n += 1
        if n % 900 == 0:
            print(f"[langbind] {n} van {totaal} beelden", flush=True)
    f.stdin.close()
    if f.wait():
        stop("ffmpeg gaf een fout")
    if abs(n - totaal) > 2:
        stop(f"{n} beelden geschreven, verwacht {totaal}")
    teksten(info, stam)
    print(f"[langbind] KLAAR {uit}: {klok(n / FPS)}, {os.path.getsize(uit) / 1e6:.1f} MB, muziek: {muziek or 'nog geen'}")


if __name__ == "__main__":
    doe = sys.argv[1] if len(sys.argv) > 1 else ""
    if doe == "plan":
        zonder_extra("ridder" in sys.argv)
        plan()
        sys.exit(0)
    if doe not in ("controle", "blad", "mini", "tekst", "film") or len(sys.argv) < (3 if doe == "controle" else 4):
        sys.exit(__doc__)
    INFO = laad(sys.argv[2])
    plan(INFO)
    if controle(INFO) and doe == "film" and os.environ.get("NOOD_OK") != "1":
        stop("er zijn noodgrepen: bekijk die beelden (lijst hierboven) en start daarna met NOOD_OK=1")
    if doe != "controle":
        {"blad": blad, "mini": mini, "tekst": teksten, "film": film}[doe](INFO, sys.argv[3])
