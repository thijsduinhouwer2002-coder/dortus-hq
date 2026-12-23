"""Montage van lange film A (eigen actiefiguur). Gewone Python met Pillow en numpy, geen Blender. Knippen en teksten: lang_figuur_knippen.json.
Het tekenen, de film en de .srt komen uit lang_bind_montage.py; hier staat alleen wat bij deze film anders is.
  python lang_figuur_montage.py plan                           zonder opname: duur, leestijd, regelbreedte, hoofdstukken
  python lang_figuur_montage.py controle <map>                 past elke knip, kloppen de metingen, zijn er noodgrepen?
  python lang_figuur_montage.py blad <map> <uit.jpg> [run]     een beeld per knip, zoals het in de film komt (met run: alleen die run)
  python lang_figuur_montage.py mini <map> <uit.png>           miniatuurvoorstel 1280x720
  python lang_figuur_montage.py tekst <map> <uit zonder .ext>  .srt en -youtube.txt (titel, beschrijving, hoofdstukken, vaste reactie)
  python lang_figuur_montage.py film <map> <uit.mp4>           de film. MUZIEK=<bestand> legt muziek eronder
Twee bronnen zijn geen nieuwe opname: `render` (4-clip, 4b-clip en 1.png, met het label "3D render") en `rig` (renders/6-ruw-vol, de echte klik op
Figure from rig van 22 dec). BRON=<winkelset-2212> wijst een andere map aan. NOOD_OK=1 en PROEF=1 werken als in lang_bind_montage.py."""
import glob
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
os.environ["KNIPPEN"] = os.path.join(HIER, "lang_figuur_knippen.json")
sys.path.insert(0, HIER)
import lang_bind_montage as M                       # noqa: E402
from PIL import Image, ImageDraw, ImageFont         # noqa: E402

for _n in ("laad", "controle", "teken", "Bron", "stroom", "teksten", "mini", "blad", "film", "plan", "bereik", "rij", "zonder_extra", "RUNS", "EXTRA"):
    assert hasattr(M, _n), f"lang_bind_montage.py is veranderd: {_n} ontbreekt"
K, B, H, FPS = M.K, M.B, M.H, M.FPS
M.RUNS, M.EXTRA = ("start", "bal", "proin", "buig", "los"), "geen-extra-run"
BRON = os.environ.get("BRON") or os.path.join(HIER, "..", "..", "..", "dortus-uitgaven", "winkelset-2212")
RENDERS = os.path.join(BRON, "renders")


# ---------- de twee bronnen die er al zijn

def render_bron():
    """De renders als een gewone run. De muispijl staat ver buiten beeld en telt mee, zodat ook een stil beeld per filmbeeld opnieuw getekend wordt."""
    rijen, delen = [], {}
    for deel, patroon, keer in (("zwaai", "4-clip/*.png", 1), ("delen", "1.png", 24 * 12), ("zwaai2", "4b-clip/*.png", 1)):
        f = sorted(glob.glob(os.path.join(RENDERS, patroon)))
        if not f:
            M.stop(f"render {patroon} ontbreekt in {RENDERS}")
        delen[deel] = len(rijen)
        for p in f * keer:
            rijen.append({"png": os.path.relpath(p, RENDERS), "muis": [-9000 - len(rijen), -9000]})
    return {"fps": 24, "venster": [B, H], "beelden": rijen, "delen": delen, "vakken": {}, "meting": {}, "nood": [], "klaar": True,
            "map": RENDERS, "statusbalk": 0, "render": True}


def rig_bron():
    pad = os.path.join(RENDERS, "6-ruw-vol")
    d = json.load(open(os.path.join(pad, "opname.json"), encoding="utf-8"))
    d.update(map=pad, meting={"delen": len(d["onderdelen"]), "overgeslagen": d["overgeslagen"], "pro": d["pro"],
                              "tien_minuten": 9 * 60 <= d["rekentijd_s"] <= 11 * 60}, statusbalk=0, nood=[])
    x, y = d["knop"]
    d["vakken"] = {n: {"knop": [x - 270, max(0, y - 110), 540, 260]} for n in d["delen"]}
    return d


_laad = M.laad


def laad(root):
    info = _laad(root)
    info["render"], info["rig"] = render_bron(), rig_bron()
    return info


_rij = M.rij


def rij(info, k):
    """De renders zijn een lus: gewone snelheid, zo vaak rond als nodig."""
    if k.get("laatste"):
        return [M.bereik(info, k)[1] - 1] * round(k["sec"] * FPS), k["sec"], 1.0
    if k["run"] != "render":
        return _rij(info, k)
    a, e = M.bereik(info, k)
    return [a + int(i / FPS * 24) % (e - a) for i in range(round(k["sec"] * FPS))], k["sec"], 1.0


_controle = M.controle


def controle(info):
    """De eisen van lang_bind_montage gelden voor de nieuwe runs. Van de oude opname weten we de kleurinstelling niet: die moet iemand bekijken."""
    los = dict(info)
    for r in ("render", "rig"):
        if r in info:
            los[r] = dict(info[r], kleur="Standard", blender="5.3.0" if r == "render" else info[r]["blender"])
    print("[langbind] LET OP run rig is de opname van 22 dec: leg een beeld naast run los en kijk of de kleuren gelijk zijn")
    versies = {"start": "0.1.14", "bal": "0.1.14", "proin": "1.2.30", "buig": "1.2.30", "los": "1.2.30"}
    for r, v in versies.items():
        if r in info and v not in (info[r].get("versies") or {}).values():
            M.stop(f"run {r}: add-on {info[r].get('versies')}, de film zegt {v}")
    return _controle(los)


# ---------- beeld

_lees = M.Bron.lees


def lees(self, run, nr):
    r = self.info[run]
    if not r.get("render"):
        return _lees(self, run, nr)
    s = (run, r["beelden"][nr]["png"])
    if s != self.sleutel:
        im = Image.open(os.path.join(r["map"], s[1])).convert("RGB")
        if abs(im.width / im.height - B / H) > 0.01:
            M.stop(f"{s[1]} is {im.size}, geen 16:9")
        self.im, self.sleutel = im if im.size == (B, H) else im.resize((B, H), Image.LANCZOS), s
    return self.im


_teken, _merk = M.teken, []


def merk():
    if not _merk:
        f = ImageFont.truetype(M.NORMAAL, 30)
        im = Image.new("RGBA", (round(f.getlength("3D render")) + 40, 52), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 10, fill=(14, 19, 27, 200))
        d.text((im.width / 2, im.height / 2), "3D render", font=f, fill=(255, 255, 255, 255), anchor="mm")
        _merk.append(im)
    return _merk[0]


_laag, _boven = M.laag, [False]


def laag(zin, toets, boven=False):
    return _laag(zin, toets, boven or _boven[0])


def teken(bron, k, nr, i, zin):
    _boven[0] = bool(k.get("boven"))                # tekst bovenin, als onderin iets staat dat je moet kunnen lezen
    if k["run"] != "render":
        return _teken(bron, k, nr, i, zin)
    im = bron.lees("render", nr)
    if k["deel"].startswith("delen"):               # stil beeld: heel zacht inrijden, anders staat het begin stil
        s = 1 + 0.07 * i / max(1, round(k["sec"] * FPS))
        b, h = B / s, H / s
        x, y = (B - b) * 0.68, (H - h) * 0.12       # het figuur staat rechts van het midden
        im = im.resize((B, H), Image.BICUBIC, box=(x, y, x + b, y + h))
    else:
        im = im.copy()
    l, plek, _ = M.laag(zin, None)
    im.paste(l, plek, l)
    m = merk()
    im.paste(m, (36, 36), m)
    return im


def blad_run(info, uit, run):
    """Alleen de knippen van een run, met de tekst die daar in de film staat."""
    M.nieuw(uit)
    bron, klein = M.Bron(info), []
    for b in K["blokken"]:
        t, grens = 0.0, [M.tekst_van(x, info) for x in b["teksten"]]
        for k in b["knippen"]:
            if k["run"] == run:
                q = M.rij(info, k)[0]
                i, som_ = len(q) * 2 // 3, 0.0
                for zin, sec in grens:
                    som_ += sec
                    if t + i / FPS < som_:
                        break
                klein.append(M.teken(bron, k, q[i], i, zin).resize((B // 3, H // 3), Image.LANCZOS))
            t += k["sec"]
    if not klein:
        M.stop(f"geen knippen van run {run}")
    vel = Image.new("RGB", (3 * (B // 3), -(-len(klein) // 3) * (H // 3)))
    for i, im in enumerate(klein):
        vel.paste(im, (i % 3 * (B // 3), i // 3 * (H // 3)))
    vel.save(uit, quality=86)
    print(f"[langfiguur] {uit}: {len(klein)} knippen van run {run}")


def mini(info, uit):
    """renders/1.png met de gekeurde woorden links in de lege helft."""
    M.nieuw(uit)
    im = Image.open(os.path.join(RENDERS, "1.png")).convert("RGB").resize((1280, 720), Image.LANCZOS)
    d, regels = ImageDraw.Draw(im), K["miniatuur"]["regels"]
    maat = 150
    while max(ImageFont.truetype(M.VET, maat).getlength(r) for r in regels) > 600:
        maat -= 4
    f = ImageFont.truetype(M.VET, maat)
    for i, r in enumerate(regels):
        d.text((48, 360 + (i - (len(regels) - 1) / 2) * maat * 1.08), r, font=f, fill=M.ACCENT if i == len(regels) - 1 else (255, 255, 255), anchor="lm",
               stroke_width=8, stroke_fill=(14, 19, 27))
    d.text((52, 676), "3D render", font=ImageFont.truetype(M.NORMAAL, 26), fill=(220, 224, 230), anchor="lm", stroke_width=3, stroke_fill=(14, 19, 27))
    im.save(uit)
    print(f"[langfiguur] miniatuurvoorstel {uit}")


_teksten = M.teksten


def teksten(info, stam):
    _teksten(info, stam)
    with open(stam + "-youtube.txt", "a", encoding="utf-8", newline="\n") as f:
        f.write(f"\nVASTE REACTIE\n{K['reactie']}\n")


M.laad, M.controle, M.rij, M.laag, M.teken, M.Bron.lees, M.mini, M.teksten = laad, controle, rij, laag, teken, lees, mini, teksten

if __name__ == "__main__":
    doe = sys.argv[1] if len(sys.argv) > 1 else ""
    if doe == "plan":
        M.zonder_extra(False)
        M.plan()
        sys.exit(0)
    if doe not in ("controle", "blad", "mini", "tekst", "film") or len(sys.argv) < (3 if doe == "controle" else 4):
        sys.exit(__doc__)
    INFO = laad(sys.argv[2])
    if doe == "blad" and len(sys.argv) > 4:         # een run bekijken: de andere hoeven dan nog niet te kloppen
        INFO = {r: d for r, d in INFO.items() if r in (sys.argv[4], "render", "rig")}
    M.plan(INFO)
    if controle(INFO) and doe == "film" and os.environ.get("NOOD_OK") != "1":
        M.stop("er zijn noodgrepen: bekijk die beelden (lijst hierboven) en start daarna met NOOD_OK=1")
    if doe == "blad" and len(sys.argv) > 4:
        blad_run(INFO, sys.argv[3], sys.argv[4])
    elif doe != "controle":
        {"blad": M.blad, "mini": mini, "tekst": teksten, "film": M.film}[doe](INFO, sys.argv[3])
