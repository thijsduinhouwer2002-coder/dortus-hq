"""Claimscan (N3 oplossing A, TIEN-2112): pakketinhoud tegen winkel- en sitetekst.

Meldt zinnen die een functie beloven die het pakket niet heeft, in elke taal uit de woordenlijst.
Raakt geen productcode aan: leest alleen de bron (bl_label) en git-data.

  python organisatie/controle/claimscan.py --lijst            # id en url per pagina (om met curl op te halen)
  python organisatie/controle/claimscan.py --map <map>        # scan <map>/<id>.txt (opgehaalde pagina's)
  python organisatie/controle/claimscan.py --pakket           # alleen de pakketlijst tonen
  python organisatie/controle/claimscan.py --map <map> --zinnen   # ook de verboden zinnen uit claimzinnen.json (A1, A2)
  python organisatie/controle/claimscan.py --map <map> --alle --alleen-zinnen   # elke .txt in de map, alleen verboden zinnen

Exit 0: geen alarm. Exit 1: alarm. Exit 2: niet alles gelezen (pagina ontbreekt, minder dan MIN_ZINNEN zinnen,
bron niet gevonden, of een fout). Exit 3: alarm en niet alles gelezen.
Woordenlijst: organisatie/controle/claimwoorden.json (vooraf vastgelegd, zie de uitleg daarin).
"""
import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

WORTEL = Path(__file__).resolve().parents[2]
BRON = WORTEL / "producten/blender-gewrichten/click_joints"
WOORDEN = Path(__file__).with_name("claimwoorden.json")
ZINNEN = Path(__file__).with_name("claimzinnen.json")


def knoppen(zonder_betaald):
    """bl_label van alle knoppen en panelen; gratis = zonder betaald/, zoals e2e/maak_zip.sh."""
    labels = set()
    for f in BRON.rglob("*.py"):
        delen = f.relative_to(BRON).parts
        if "__pycache__" in delen or (zonder_betaald and "betaald" in delen):
            continue
        labels.update(re.findall(r'bl_label\s*=\s*"([^"]+)"', f.read_text(encoding="utf-8")))
    return labels


def git_tijd(*args):
    uit = subprocess.run(["git", "-C", str(WORTEL), "log", "-1", "--format=%ct", *args],
                         capture_output=True, text=True, encoding="utf-8").stdout.strip()
    return int(uit) if uit else None


def los_vers(los):
    """Een los bestand is vers als het niet ouder is dan de laatste commit die zijn afhankelijkheid invoerde."""
    t_bestand = git_tijd("--", los["pad"])
    dep = los["hangt_af_van"]
    t_dep = git_tijd("-S", dep["zoek"], "--", dep["pad"])
    if t_bestand is None or t_dep is None:
        return None, t_bestand, t_dep  # onbekend: telt als niet vers
    return t_bestand >= t_dep, t_bestand, t_dep


MIN_ZINNEN = 10  # minder zinnen = pagina niet echt gelezen (inlogmuur, schermpje, tekst in een attribuut)


def _teksten(o):
    """Alle tekstvelden van 40 tekens of meer uit een JSON-boom (Gumroad zet de beschrijving in data-page)."""
    if isinstance(o, dict):
        for v in o.values():
            yield from _teksten(v)
    elif isinstance(o, list):
        for v in o:
            yield from _teksten(v)
    elif isinstance(o, str) and len(o) >= 40 and not o.startswith("http"):
        yield o


def naar_tekst(ruw):
    """HTML of BOOTH-JSON naar zinnen. Links blijven zichtbaar als 'tekst (href)' zodat ankers tellen.
    Tekst in een data-page-attribuut (Gumroad, Inertia) wordt eerst als HTML aan de pagina toegevoegd."""
    m = re.search(r'data-page="([^"]*)"', ruw)
    if m:
        try:
            d = json.loads(html.unescape(m.group(1)))
            ruw += "\n" + "\n".join(f"<p>{t}</p>" for t in _teksten(d.get("props", {}).get("product", d)))
        except json.JSONDecodeError:
            pass
    if ruw.lstrip().startswith("{"):
        try:
            d = json.loads(ruw)
            ruw = "\n".join(str(d.get(k) or "") for k in ("name", "description", "factory_description"))
        except json.JSONDecodeError:
            pass
    t = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", ruw)
    t = re.sub(r'(?is)<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>', r"\2 (\1)", t)
    t = re.sub(r"(?i)<(br|/p|/li|/h\d|/td|/th|/tr|/div|/summary|/figcaption)\b[^>]*>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    zinnen = []
    for regel in t.splitlines():
        for z in re.split(r"(?<=[.!?。！？])\s+|(?<=[。！？])", regel):
            z = re.sub(r"\s+", " ", z).strip()
            if z:
                zinnen.append(z)
    return zinnen


def scan(zinnen, product, cfg, pakket, versheid, venster=0):
    """venster 0 = vooraf vastgelegde regel (alleen de zin zelf). venster N = ook de N zinnen ervoor tellen
    mee voor de Pro-context (proef, achteraf, zie n3-claimscan-2112.md)."""
    pro = [re.compile(p, re.I) for p in cfg["pro_woorden"]]
    alarmen, gezien = [], set()
    for i, zin in enumerate(zinnen):
        if zin in gezien:  # elke zin één keer per pagina
            continue
        gezien.add(zin)
        omgeving = zinnen[max(0, i - venster):i + 1]
        for naam, f in cfg["functies"].items():
            woord = any(re.search(w, zin, re.I) for w in f["woorden"])
            anker = bool(f.get("anker") and re.search(f["anker"], zin))
            if not (woord or anker):
                continue
            if any(re.search(g, zin, re.I) for g in f.get("geen_belofte", [])):
                continue
            if anker and "los_bestand" in f:
                ctx = "los"
            else:
                ctx = "pro" if (product == "pro" or any(p.search(z) for p in pro for z in omgeving)) else "gratis"
            if ctx in ("gratis", "pro") and f["knop"] in pakket[ctx]:
                continue
            if ctx != "pro" and "los_bestand" in f and versheid.get(naam):
                continue
            if ctx == "los":
                reden = f"verwijst naar los bestand {f['los_bestand']['pad']}, dat ouder is dan zijn afhankelijkheid"
            elif "los_bestand" in f and ctx == "gratis":
                reden = f"'{f['knop']}' zit niet in het gratis pakket en het losse bestand is niet vers"
            else:
                reden = f"'{f['knop']}' zit niet in het {ctx}-pakket"
            alarmen.append((naam, ctx, reden, zin[:160]))
    return alarmen


def zin_scan(zinnen, regels):
    """Verboden zinnen (claimzinnen.json): per zin, los van het pakket. Geeft (regel, 'zin', reden, zin)."""
    alarmen, gezien = [], set()
    for zin in zinnen:
        if zin in gezien:
            continue
        gezien.add(zin)
        for naam, r in regels.items():
            if any(re.search(t, zin, re.I) for t in r.get("toegestaan", [])):
                continue
            treffer = next((v for v in r["verboden"] if re.search(v, zin, re.I)), None)
            if treffer:
                alarmen.append((naam, "zin", f"verboden zin ({r['waarom'].split('.')[0]}); patroon {treffer}", zin[:160]))
    return alarmen


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", help="map met <id>.txt per pagina")
    ap.add_argument("--lijst", action="store_true")
    ap.add_argument("--pakket", action="store_true")
    ap.add_argument("--zinnen", action="store_true", help="ook de verboden zinnen uit claimzinnen.json toetsen")
    ap.add_argument("--alle", action="store_true", help="scan elk <map>/*.txt, niet alleen de pagina's uit claimwoorden.json")
    ap.add_argument("--alleen-zinnen", action="store_true", help="alleen de verboden zinnen, geen functiescan (zet --zinnen aan)")
    ap.add_argument("--venster", type=int, default=0, help="proef: zinnen ervoor die meetellen voor Pro (standaard 0)")
    a = ap.parse_args()
    cfg = json.loads(WOORDEN.read_text(encoding="utf-8"))
    if a.lijst:
        for p in cfg["paginas"]:
            print(p["id"], p["url"])
        return 0
    if not BRON.is_dir():
        print(f"FOUT: bron niet gevonden: {BRON}")
        return 2
    pakket = {"gratis": knoppen(True), "pro": knoppen(False)}
    versheid = {}
    print(f"Pakket gratis: {len(pakket['gratis'])} knoppen; Pro: {len(pakket['pro'])} knoppen")
    for naam, f in cfg["functies"].items():
        g, p = f["knop"] in pakket["gratis"], f["knop"] in pakket["pro"]
        regel = f"  {naam}: knop '{f['knop']}' gratis={g} pro={p}"
        if "los_bestand" in f:
            vers, tb, td = los_vers(f["los_bestand"])
            versheid[naam] = bool(vers)
            regel += f"; los bestand vers={vers} (bestand {tb}, afhankelijkheid {td})"
        if not g and not p:
            regel += "  LET OP: knop in geen enkel pakket gevonden"
        print(regel)
    if a.pakket or not a.map:
        return 0
    map_ = Path(a.map)
    if a.alleen_zinnen:
        a.zinnen = True
    paginas = ([{"id": f.stem, "product": "gratis"} for f in sorted(map_.glob("*.txt"))] if a.alle
               else cfg["paginas"])
    totaal, ontbreekt = 0, []
    for p in paginas:
        f = map_ / f"{p['id']}.txt"
        if not f.is_file() or f.stat().st_size == 0:
            ontbreekt.append(p["id"])
            continue
        zinnen = naar_tekst(f.read_text(encoding="utf-8", errors="replace"))
        if len(zinnen) < MIN_ZINNEN:
            print(f"\n{p['id']}: maar {len(zinnen)} zinnen, telt als niet gelezen")
            ontbreekt.append(p["id"])
            continue
        alarmen = [] if a.alleen_zinnen else scan(zinnen, p["product"], cfg, pakket, versheid, a.venster)
        if a.zinnen:
            alarmen += zin_scan(zinnen, json.loads(ZINNEN.read_text(encoding="utf-8"))["regels"])
        totaal += len(alarmen)
        print(f"\n{p['id']} ({p['product']}): {len(alarmen)} alarm" + ("" if alarmen else ", stil"))
        for naam, ctx, reden, zin in alarmen:
            print(f"  ALARM {naam} [{ctx}] {reden}\n    \"{zin}\"")
    if ontbreekt:
        print(f"\nNIET OPGEHAALD: {', '.join(ontbreekt)}")
    print(f"\nUITSLAG: {totaal} alarm op {len(paginas) - len(ontbreekt)} pagina's")
    # 0 stil, 1 alarm, 2 niet alles gelezen, 3 alarm en niet alles gelezen
    return (1 if totaal else 0) + (2 if ontbreekt else 0)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # een crash mag niet op een alarm lijken
        print(f"FOUT: {type(e).__name__}: {e}")
        sys.exit(2)
