"""Bevriest de gekeurde set voor Gumroad Pro, zodat precies dat op de pagina komt wat gekeurd is.

  python bevries.py maak --gekeurd "N4 15:20, blinde test 15:10"    kopieert beelden en tekst naar dortus-uitgaven/winkelset-2212/gumroad-def
  python bevries.py controleer                                      is er na de keuring iets veranderd?
Bij maken: --hoofd 1d|1c   --vroid (beeld 3 en de tekst met VRoid)   --zes stil (stilbeeld van 6 in plaats van de GIF)
           --winkel MAP (andere bronmap)   --def MAP (andere doelmap)   --vervang (oude gumroad-def krijgt een andere naam, er gaat niets weg)
Weigert, en schrijft dan niets, als er iets ontbreekt, een maat niet klopt, een GIF stilstaat of te groot is, of een beeld ouder is dan zijn render.
Volgorde: organisatie/codex/team/rollen-2112/winkelset-plaatsplan.md, deel 1. Bestandsnamen blijven gelijk, dus winkelset-controle-gumroad.py werkt ook op deze map.
Uitgang 0 = goed, 1 = geweigerd of veranderd."""
import argparse, hashlib, json, os, re, shutil, sys, time
from pathlib import Path
from PIL import Image

HIER = Path(__file__).resolve().parent; SET = HIER.parents[2] / "dortus-uitgaven" / "winkelset-2212"
REEKS, LIJST = HIER / "reeks.json", "lijst.json"


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def recept(naam):
    """Controlegetal van de regels voor dit beeld in reeks.json: verandert de kop of een label na de keuring, dan valt dat op."""
    d = json.loads(REEKS.read_text(encoding="utf-8")); b = next((x for x in d["beelden"] if x["naam"] == naam), None)
    return b and hashlib.sha256(json.dumps([d.get("standaard"), b], ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def jongste_render(naam, gif):
    """De nieuwste render die dit beeld gebruikt: (tijd, naam)."""
    d = json.loads(REEKS.read_text(encoding="utf-8")); map_ = (HIER / d["renders"]).resolve(); b = next(x for x in d["beelden"] if x["naam"] == naam); g = b.get("gif", {})
    if gif: namen = [*g.get("panelen", []), *([g["render"]] if "render" in g else []), *[n for t in g.get("drietallen", []) for n in t]]
    else: namen = [*([b["render"]] if "render" in b else []), *[p[k] for p in b.get("panelen", []) for k in ("render", "anders") if k in p]]
    nieuw = (0, "")
    for n in namen:
        paden = [map_ / f"{n}.png", *(map_ / n).glob("*.png"), *[q for kort in {n.removeprefix("lus-"), n.removeprefix("lus-").replace("-", "")} if n.startswith("lus-") for q in (map_.parent / "lus").glob(kort + "-[0-9]*.png")]]
        for p in paden:
            if p.exists(): nieuw = max(nieuw, (p.stat().st_mtime, p.relative_to(map_.parent).as_posix()))
    return nieuw


def set_(a):
    """(plek, soort, bestand) in de volgorde van het plaatsplan."""
    zes = "6-en-1920x1080.jpg" if a.zes == "stil" else "6-1280x720.gif"
    covers = [f"{a.hoofd}-en-1920x1080.jpg", "2-1280x720.gif", *(["3-en-1920x1080.jpg"] if a.vroid else []), "4-1280x720.gif", "5-1280x720.gif", zes, "7-en-1920x1080.jpg", "8-en-1920x1080.jpg"]
    return [(i, "cover", f) for i, f in enumerate(covers, 1)] + [("tekst", "beeld in de tekst", "T-en-1920x1080.jpg"), ("tegel", "tegel", "tegel-pro-en-1200x1200.jpg")]


def keur(bron, bestand):
    p = bron / bestand
    if not p.exists(): return ["ontbreekt" + (", staat in OPNIEUW" if (bron / "OPNIEUW" / bestand).exists() else "")]
    fout = []; maat = tuple(map(int, re.search(r"(\d+)x(\d+)\.", bestand).groups())); gif = bestand.endswith(".gif")
    try:
        im = Image.open(p); im.load()
    except OSError as e: return [f"niet te openen: {e}"]
    if gif:  # onze GIF mag smaller zijn dan zijn naam, zolang de verhouding klopt
        if abs(im.width / im.height - maat[0] / maat[1]) > .02 or im.width < 800: fout.append(f"maat {im.size}")
        if getattr(im, "n_frames", 1) < 10: fout.append("beweegt niet")
        if p.stat().st_size > 5_000_000: fout.append(f"{p.stat().st_size / 1e6:.1f} MB, hooguit 5")
    elif im.size != maat: fout.append(f"maat {im.size}, moet {maat}")
    t, welke = jongste_render(bestand.split("-en-")[0].rsplit("-1280x720", 1)[0], gif)
    if p.stat().st_mtime < t: fout.append(f"ouder dan render {welke} ({time.strftime('%H:%M', time.localtime(t))}): eerst opmaak.py opnieuw, dan keuren")
    return fout


def maak(a):
    bron, doel = Path(a.winkel), Path(a.map); tekst = HIER / "teksten" / f"gumroad-klaar{'-met-vroid' if a.vroid else ''}.html"; delen = set_(a); fout = []
    if not a.gekeurd or len(a.gekeurd.strip()) < 5: fout.append('zeg wie keurde en wanneer: --gekeurd "N4 15:20, blinde test 15:10"')
    for _, _, f in delen: fout += [f"{f}: {x}" for x in keur(bron, f)]
    if not tekst.exists(): fout.append(f"tekst ontbreekt: {tekst.name}")
    else:
        t = tekst.read_text(encoding="utf-8"); heb = {f for _, _, f in delen}
        for f in re.findall(r"HIER BEELD \w+: ([\w-]+\.(?:jpg|gif))", t):
            if f in heb: continue
            if f == "6-1280x720.gif" and a.zes == "stil": print("let op: de tekst noemt de GIF van 6; zet daar 6-en-1920x1080.jpg"); continue
            fout.append(f"de tekst vraagt {f}, dat zit niet in de set")
        if re.search(r"CONCEPT|PLACEHOLDER|\[BEELD", re.sub(r"<!--.*?-->", "", t, flags=re.S)): fout.append("tekst: er staat nog CONCEPT of een plekhouder in")
    if doel.exists() and not a.vervang: fout.append(f"{doel} bestaat al; kijk eerst met 'controleer', of gebruik --vervang")
    if fout: print("GEWEIGERD, niets geschreven:\n  " + "\n  ".join(fout)); return 1
    werk = doel.with_name(f"{doel.name}-bezig-{time.strftime('%H%M%S')}"); werk.mkdir(parents=True); regels = []
    for plek, soort, f in [*delen, ("tekst", "beschrijving", tekst.name)]:
        van = tekst if soort == "beschrijving" else bron / f; voor = sha(van); shutil.copy2(van, werk / f)
        if sha(werk / f) != voor or sha(van) != voor: print(f"GEWEIGERD: {f} veranderde tijdens het kopiëren. De halve map heet {werk.name}"); return 1
        beeld = None if soort == "beschrijving" else f.split("-en-")[0].rsplit("-1280x720", 1)[0]
        regels.append({"plek": plek, "soort": soort, "bestand": f, "sha256": voor, "bytes": van.stat().st_size, "bron": str(van.resolve()), "beeld": beeld, "recept": beeld and recept(beeld)})
    set_sha = hashlib.sha256("".join(r["sha256"] for r in regels).encode()).hexdigest()
    (werk / LIJST).write_text(json.dumps({"gemaakt": time.strftime("%Y-%m-%d %H:%M"), "gekeurd": a.gekeurd, "hoofd": a.hoofd, "vroid": a.vroid, "zes": a.zes, "set": set_sha, "delen": regels}, ensure_ascii=False, indent=1), encoding="utf-8")
    if doel.exists(): oud = doel.with_name(f"{doel.name}-oud-{time.strftime('%m%d-%H%M%S')}"); doel.rename(oud); print("vorige set bewaard als", oud.name)
    werk.rename(doel); print(f"BEVROREN in {doel}\ngekeurd: {a.gekeurd}")
    for r in regels: print(f"  {str(r['plek']):6} {r['bestand']:34} {r['sha256'][:12]}  {r['bytes'] / 1e6:.2f} MB")
    print("controlegetal van de set:", set_sha[:16]); return 0


def controleer(a):
    doel = Path(a.map)
    if not (doel / LIJST).exists(): print(f"FOUT: geen bevroren set in {doel}"); return 1
    d = json.loads((doel / LIJST).read_text(encoding="utf-8")); fout, let = [], []
    for r in d["delen"]:
        f, p, b = r["bestand"], doel / r["bestand"], Path(r["bron"])
        if not p.exists(): fout.append(f"{f}: weg uit de bevroren map")
        elif sha(p) != r["sha256"]: fout.append(f"{f}: VERANDERD in de bevroren map")
        if not b.exists(): let.append(f"{f}: bron bestaat niet meer")
        elif sha(b) != r["sha256"]: let.append(f"{f}: in {b.parent.name}/ staat nu een andere versie ({time.strftime('%H:%M', time.localtime(b.stat().st_mtime))}), die is niet gekeurd")
        if r["beeld"] and recept(r["beeld"]) != r["recept"]: let.append(f"{f}: kop, label of opbouw is in reeks.json gewijzigd na het bevriezen")
    if hashlib.sha256("".join(r["sha256"] for r in d["delen"]).encode()).hexdigest() != d["set"]: fout.append("lijst.json zelf is aangepast")
    fout += [f"{p.name}: hoort niet in de set" for p in doel.iterdir() if p.name != LIJST and p.name not in {r["bestand"] for r in d["delen"]}]
    print(f"set van {d['gemaakt']}, hoofdbeeld {d['hoofd']}, gekeurd: {d['gekeurd']}, controlegetal {d['set'][:16]}")
    for x in fout: print("  FOUT  ", x)
    for x in let: print("  LET OP", x)
    print("VERANDERD: niet plaatsen" if fout else "GOED: de bevroren map is precies wat gekeurd is" + (", maar er is sindsdien iets nieuwers gemaakt. Opnieuw keuren en bevriezen als dat mee moet" if let else "")); return 1 if fout or let else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("stand", choices=("maak", "controleer")); p.add_argument("--gekeurd", default=""); p.add_argument("--hoofd", choices=("1d", "1c"), default="1d"); p.add_argument("--zes", choices=("gif", "stil"), default="gif")
    p.add_argument("--vroid", action="store_true"); p.add_argument("--vervang", action="store_true"); p.add_argument("--winkel", default=str(SET / "winkel")); p.add_argument("--def", dest="map", default=str(SET / "gumroad-def"))
    a = p.parse_args(); sys.exit(maak(a) if a.stand == "maak" else controleer(a))
