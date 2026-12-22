"""Bevriest de gekeurde set voor Gumroad Pro, zodat precies dat op de pagina komt wat gekeurd is.

  python bevries.py maak --gekeurd "N4 15:40, blinde test 15:35"    kopieert beelden en tekst naar dortus-uitgaven/winkelset-2212/gumroad-def
  python bevries.py controleer                                      is er na de keuring iets veranderd?
Set volgens N4 (22 dec, keuring 6): galerij 1e (hond, VRoid G, robot), 2, 4 en 6 als stilbeeld, 7, 3; in de tekst 2, 6 als GIF, 5, 8; plus de tegel.
Bij maken: --hoofd 1d     de versie met de tekenpop in plaats van de robot
           --hoofd live   het huidige hoofdbeeld blijft op plek 1 en de nieuwe zes komen erachter, zolang 1e de blinde test niet won
           --vier gif     beeld 4 weer als GIF, pas als N4 de nieuwe goedkeurt (gewoon: stilbeeld)
           --zonder-3     vijf covers, zolang beeld 3 (drie houdingen van G) nog niet gekeurd is
           --negeer-bron  als vroid-g.blend of kleur_vroid.py is aangeraakt zonder dat G er anders uitziet
           --tekst BESTAND   --winkel MAP (bronmap)   --def MAP (doelmap)   --vervang (oude gumroad-def krijgt een andere naam, er gaat niets weg)
Weigert, en schrijft dan niets, als er iets ontbreekt, een maat niet klopt, een GIF stilstaat of te groot is, een beeld ouder is dan zijn render,
de tekst andere beelden vraagt, of figuur G er niet in zit of haar hoofd los heeft. Uitgang 0 = goed, 1 = geweigerd of veranderd."""
import argparse, hashlib, json, os, re, shutil, sys, time
from pathlib import Path
from PIL import Image

HIER = Path(__file__).resolve().parent; SET = HIER.parents[2] / "dortus-uitgaven" / "winkelset-2212"
REEKS, LIJST = HIER / "reeks.json", "lijst.json"
GIF_MB = 8  # eigen grens. Gumroad zelf: galerij 50 MB, beschrijving 10 MB (broncode, 22 dec: CoverEditor.tsx en DescriptionEditor.tsx)


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def recept(naam):
    """Controlegetal van de regels voor dit beeld in reeks.json: verandert de kop of een label na de keuring, dan valt dat op."""
    d = json.loads(REEKS.read_text(encoding="utf-8")); b = next((x for x in d["beelden"] if x["naam"] == naam), None)
    return b and hashlib.sha256(json.dumps([d.get("standaard"), b], ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def jongste_render(naam, gif):
    """De nieuwste render die dit beeld gebruikt: (tijd, naam)."""
    d = json.loads(REEKS.read_text(encoding="utf-8")); map_ = (HIER / d["renders"]).resolve(); b = next(x for x in d["beelden"] if x["naam"] == naam)
    if b.get("tijdelijk") and not (map_ / f"{b['render']}.png").exists(): b = next(x for x in d["beelden"] if x["naam"] == b["tijdelijk"])
    g = b.get("gif", {})
    if gif: namen = [*g.get("panelen", []), *([g["render"]] if "render" in g else []), *([g["anders"]["render"]] if "anders" in g else []), *[n for t in g.get("drietallen", []) for n in t]]
    else: namen = [*([b["render"]] if "render" in b else []), *[p[k] for p in b.get("panelen", []) for k in ("render", "anders") if k in p]]
    nieuw = (0, "")
    for n in namen:
        paden = [map_ / f"{n}.png", *(map_ / n).glob("*.png"), *[q for kort in {n.removeprefix("lus-"), n.removeprefix("lus-").replace("-", "")} if n.startswith("lus-") for q in (map_.parent / "lus").glob(kort + "-[0-9]*.png")]]
        for p in paden:
            if p.exists(): nieuw = max(nieuw, (p.stat().st_mtime, p.relative_to(map_.parent).as_posix()))
    return nieuw


COVERS = ["2-1280x720.gif", "4-en-1920x1080.jpg", "6-en-1920x1080.jpg", "7-en-1920x1080.jpg", "3-en-1920x1080.jpg"]
IN_TEKST = ["2-1280x720.gif", "6-1280x720.gif", "5-1280x720.gif", "8-en-1920x1080.jpg"]
TEGEL, LIVE = "tegel-pro-en-1200x1200.jpg", "oud-live/gumroad/click-joints-pro_cover-1.jpg"


def set_(a):
    """(plek, bestand): eerst de galerij in volgorde, dan wat alleen in de tekst staat, dan de tegel."""
    covers = ["4-1280x720.gif" if c.startswith("4-") and a.vier == "gif" else c for c in COVERS]
    eerst = [Path(LIVE).name, "1e-en-1920x1080.jpg"] if a.hoofd == "live" else [f"{a.hoofd}-en-1920x1080.jpg"]
    return [(f"galerij {i}", f) for i, f in enumerate(eerst + [c for c in covers if not (a.zonder_3 and c.startswith("3-"))], 1)] + [("tekst", f) for f in IN_TEKST if f not in COVERS] + [("tegel", TEGEL)]


def keur_g(negeer=False, zonder3=False):
    """Figuur G hoort in het hoofdbeeld, 2 en 3, met acht gewrichten en het hoofd vast."""
    map_ = (HIER / json.loads(REEKS.read_text(encoding="utf-8"))["renders"]).resolve(); fout = []
    G3 = [] if zonder3 else ["paneel-g-zwaai", "paneel-g-zij", "paneel-g-knie"]
    for n in ("paneel-vroid-d", *G3):
        j = map_ / f"{n}.json"
        if not (map_ / f"{n}.png").exists() or not j.exists(): fout.append(f"figuur G: render {n} is er nog niet"); continue
        d = json.loads(j.read_text(encoding="utf-8"))
        if "head" in d["gewrichten"]: fout.append(f"figuur G: in {n} heeft de nek een gewricht, dus het hoofd kan los staan")
        if d.get("aantal") != 8: fout.append(f"figuur G: {n} telt {d.get('aantal')} gewrichten, het verslag zegt 8")
    bronnen = [p for p in (map_.parent / "figuren" / "vroid-g.blend", HIER / "kleur_vroid.py") if p.exists()]; laatst = max(bronnen, key=lambda p: p.stat().st_mtime, default=None)
    for n in ("paneel-vroid-d", *G3, "lus-vroid-d") if laatst and not negeer else ():   # is haar model of kleur nieuwer dan de render (ook één oud beeldje telt), dan eerst opnieuw renderen
        tijden = [p.stat().st_mtime for p in [map_ / f"{n}.png", *(map_ / n).glob("*.png")] if p.exists()]
        if tijden and min(tijden) < laatst.stat().st_mtime: fout.append(f"figuur G: render {n} is ouder dan {laatst.name} ({time.strftime('%H:%M', time.localtime(laatst.stat().st_mtime))}): eerst opnieuw renderen en opmaken")
    if len(list((map_ / "lus-vroid-d").glob("*.png"))) < 28: fout.append("figuur G: lus-vroid-d is niet compleet, dus GIF 2 kan haar niet tonen")
    return fout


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
        if p.stat().st_size > GIF_MB * 1e6: fout.append(f"{p.stat().st_size / 1e6:.1f} MB, hooguit {GIF_MB}")
    elif im.size != maat: fout.append(f"maat {im.size}, moet {maat}")
    t, welke = jongste_render(bestand.split("-en-")[0].rsplit("-1280x720", 1)[0], gif)
    if p.stat().st_mtime < t: fout.append(f"ouder dan render {welke} ({time.strftime('%H:%M', time.localtime(t))}): eerst opmaak.py opnieuw, dan keuren")
    return fout


def maak(a):
    bron, doel, tekst = Path(a.winkel), Path(a.map), Path(a.tekst); delen = set_(a); fout = []
    if len(a.gekeurd.strip()) < 5: fout.append('zeg wie keurde en wanneer: --gekeurd "N4 15:40, blinde test 15:35"')
    van = {f: SET / LIVE if f == Path(LIVE).name else bron / f for _, f in delen}
    for _, f in delen:
        if f == Path(LIVE).name: fout += [] if van[f].exists() else [f"{f}: ontbreekt"]
        else: fout += [f"{f}: {x}" for x in keur(bron, f)]
    fout += keur_g(a.negeer_bron, a.zonder_3)
    if not tekst.exists(): fout.append(f"tekst ontbreekt: {tekst.name}")
    else:
        t = tekst.read_text(encoding="utf-8"); vraagt = re.findall(r"HIER BEELD \w+: ([\w-]+\.(?:jpg|gif))", t)
        if vraagt != IN_TEKST: fout.append(f"{tekst.name} vraagt de beelden {', '.join(vraagt) or 'geen'}; het besluit is {', '.join(IN_TEKST)}")
        if re.search(r"CONCEPT|PLACEHOLDER|\[BEELD", re.sub(r"<!--.*?-->", "", t, flags=re.S)): fout.append("tekst: er staat nog CONCEPT of een plekhouder in")
    if doel.exists() and not a.vervang: fout.append(f"{doel} bestaat al; kijk eerst met 'controleer', of gebruik --vervang")
    if fout: print("GEWEIGERD, niets geschreven:\n  " + "\n  ".join(fout)); return 1
    werk = doel.with_name(f"{doel.name}-bezig-{time.strftime('%H%M%S')}"); werk.mkdir(parents=True); regels = []; van[tekst.name] = tekst
    for plek, f in [*delen, ("beschrijving", tekst.name)]:
        voor = sha(van[f]); shutil.copy2(van[f], werk / f)
        if sha(werk / f) != voor or sha(van[f]) != voor: print(f"GEWEIGERD: {f} veranderde tijdens het kopiëren. De halve map heet {werk.name}"); return 1
        beeld = None if plek == "beschrijving" or f == Path(LIVE).name else f.split("-en-")[0].rsplit("-1280x720", 1)[0]
        regels.append({"plek": plek, "bestand": f, "sha256": voor, "bytes": van[f].stat().st_size, "bron": str(van[f].resolve()), "beeld": beeld, "recept": beeld and recept(beeld)})
    set_sha = hashlib.sha256("".join(r["sha256"] for r in regels).encode()).hexdigest()
    (werk / LIJST).write_text(json.dumps({"gemaakt": time.strftime("%Y-%m-%d %H:%M"), "gekeurd": a.gekeurd, "hoofd": a.hoofd, "negeer_bron": a.negeer_bron, "zonder_3": a.zonder_3, "vier": a.vier, "set": set_sha, "in_tekst": IN_TEKST, "delen": regels}, ensure_ascii=False, indent=1), encoding="utf-8")
    if doel.exists(): oud = doel.with_name(f"{doel.name}-oud-{time.strftime('%m%d-%H%M%S')}"); doel.rename(oud); print("vorige set bewaard als", oud.name)
    werk.rename(doel); print(f"BEVROREN in {doel}\ngekeurd: {a.gekeurd}")
    for r in regels: print(f"  {r['plek']:13} {r['bestand']:34} {r['sha256'][:12]}  {r['bytes'] / 1e6:.2f} MB")
    print("in de tekst, van boven naar beneden:", ", ".join(IN_TEKST)); print("controlegetal van de set:", set_sha[:16]); return 0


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
        if r["beeld"]:
            tijd, welke = jongste_render(r["beeld"], f.endswith(".gif"))
            if p.exists() and tijd > p.stat().st_mtime: let.append(f"{f}: render {welke} is nieuwer ({time.strftime('%H:%M', time.localtime(tijd))}) dan dit beeld")
        if r["beeld"] and recept(r["beeld"]) != r["recept"]: let.append(f"{f}: kop, label of opbouw is in reeks.json gewijzigd na het bevriezen")
    if hashlib.sha256("".join(r["sha256"] for r in d["delen"]).encode()).hexdigest() != d["set"]: fout.append("lijst.json zelf is aangepast")
    let += [x for x in keur_g(d.get("negeer_bron", False), d.get("zonder_3", False)) if "ouder dan" in x]
    fout += [f"{p.name}: hoort niet in de set" for p in doel.iterdir() if p.name != LIJST and p.name not in {r["bestand"] for r in d["delen"]}]
    print(f"set van {d['gemaakt']}, hoofdbeeld {d['hoofd']}, gekeurd: {d['gekeurd']}, controlegetal {d['set'][:16]}")
    for x in fout: print("  FOUT  ", x)
    for x in let: print("  LET OP", x)
    print("VERANDERD: niet plaatsen" if fout else "GOED: de bevroren map is precies wat gekeurd is" + (", maar er is sindsdien iets nieuwers gemaakt. Opnieuw keuren en bevriezen als dat mee moet" if let else "")); return 1 if fout or let else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("stand", choices=("maak", "controleer")); p.add_argument("--gekeurd", default=""); p.add_argument("--hoofd", choices=("1e", "1d", "live"), default="1e"); p.add_argument("--tekst", default=str(HIER / "teksten" / "gumroad-klaar-met-vroid.html"))
    p.add_argument("--vervang", action="store_true"); p.add_argument("--vier", choices=("stil", "gif"), default="stil"); p.add_argument("--zonder-3", action="store_true"); p.add_argument("--negeer-bron", action="store_true"); p.add_argument("--winkel", default=str(SET / "winkel")); p.add_argument("--def", dest="map", default=str(SET / "gumroad-def"))
    a = p.parse_args(); sys.exit(maak(a) if a.stand == "maak" else controleer(a))
