"""Pro demo: een binnengekomen model in één commando omzetten in beelden, een notitie en een antwoordconcept.

    python3 commercie/pro-demo/maak.py <modelbestand of downloadlink> [--naam Voornaam] [--hoogte 300]
    python3 commercie/pro-demo/maak.py --wis <werkmap>        # na het antwoord: model en uitkomst weg

Modelbestand: .fbx, .glb, .gltf, .vrm, .blend of .obj, of een .zip met zo'n bestand (de grootste wordt gekozen).
Klantmodellen komen NOOIT in deze openbare repo: de werkmap staat altijd buiten de repo, standaard
C:/Users/thijs/Projects/dortus-uitgaven/pro-demo/<datum-tijd>-<naam>/ (andere plek: --werkmap of CJ_DEMO_MAP).
Een werkmap binnen de repo weigert dit script; in de hoofdmap komt een .gitignore met "*".

Draait Blender 5.3 (CJ_BLENDER of --blender) met eigen, lege gebruikersmappen in de werkmap, zodat de add-ons van
Thijs niet meedoen, en de nieuwste Pro-zip uit dortus-uitgaven/click-joints-pro-*/ (of --zip).
Eén Blender tegelijk (16 GB): draait er al een, dan wacht dit script tot hij klaar is (hooguit --wacht minuten).

Uitkomst in de werkmap: 01-your-model.png, 02-joints-front.png, 03-joints-side.png (Workbench, label "Render"),
notitie.txt (Nederlands: geplaatst, overgeslagen en waarom, schaal), antwoord-concept.txt (Engels, uit
antwoord-sjabloon.md), demo.blend, blender.log, uitslag.json.
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, "..", ".."))
UITGAVEN = os.path.abspath(os.path.join(REPO, "..", "dortus-uitgaven"))
STANDAARD_MAP = os.environ.get("CJ_DEMO_MAP", os.path.join(UITGAVEN, "pro-demo"))
BLENDER = os.environ.get("CJ_BLENDER", r"C:\Users\thijs\tools\blender\blender-5.3.0-windows-x64\blender.exe")
SOORTEN = (".vrm", ".fbx", ".glb", ".gltf", ".blend", ".obj")
PRO_LINK = "https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=pro-demo&utm_medium=mail"


def zeg(t):
    print(f"[maak] {t}", flush=True)


def binnen_repo(pad):
    pad = os.path.normcase(os.path.abspath(pad))
    return pad == os.path.normcase(REPO) or pad.startswith(os.path.normcase(REPO) + os.sep)


def nieuwste_zip():
    zips = [z for z in glob.glob(os.path.join(UITGAVEN, "click-joints-pro-*", "click_joints_pro-*.zip"))
            if "blendkit" not in z]
    if not zips:
        raise SystemExit("Geen Pro-zip gevonden in dortus-uitgaven/click-joints-pro-*/; geef --zip")

    def versie(z):
        m = re.search(r"click_joints_pro-(\d+)\.(\d+)\.(\d+)\.zip$", z)
        return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)
    return max(zips, key=versie)


def blender_draait():
    try:
        uit = subprocess.run(["tasklist", "/FI", "IMAGENAME eq blender.exe", "/NH"], capture_output=True, text=True).stdout
        return "blender.exe" in uit.lower()
    except FileNotFoundError:
        uit = subprocess.run(["ps", "-A"], capture_output=True, text=True).stdout
        return "blender" in uit.lower()


def wacht_op_blender(minuten):
    eind = time.time() + minuten * 60
    if blender_draait():
        zeg(f"er draait al een Blender; ik wacht (hooguit {minuten} min, één Blender tegelijk)")
    while blender_draait():
        if time.time() > eind:
            raise SystemExit("Er draait nog steeds een Blender. Probeer het later, of --wacht 0 om toch te starten.")
        time.sleep(20)


def haal_binnen(bron, inmap):
    """Kopieer of download het model naar inmap; pak een .zip uit. Geeft het pad van het model."""
    os.makedirs(inmap, exist_ok=True)
    if re.match(r"https?://", bron):
        url = bron.replace("dl=0", "dl=1")  # Dropbox: directe download
        naam = os.path.basename(url.split("?")[0]) or "download"
        doel = os.path.join(inmap, naam)
        zeg(f"downloaden naar {doel}")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=300) as r, open(doel, "wb") as f:
            shutil.copyfileobj(r, f)
        with open(doel, "rb") as f:
            kop = f.read(512).lower()
        if b"<html" in kop or b"<!doctype" in kop:
            raise SystemExit("De link gaf een webpagina, geen bestand (Google Drive of WeTransfer?). Download hem in "
                             "de browser en geef het bestand.")
    else:
        if not os.path.isfile(bron):
            raise SystemExit(f"Bestand niet gevonden: {bron}")
        doel = os.path.join(inmap, os.path.basename(bron))
        shutil.copyfile(bron, doel)
    if zipfile.is_zipfile(doel) and not doel.lower().endswith(".blend"):
        uitpak = os.path.join(inmap, "uitgepakt")
        with zipfile.ZipFile(doel) as z:
            z.extractall(uitpak)
        modellen = [p for p in glob.glob(os.path.join(uitpak, "**", "*"), recursive=True)
                    if os.path.splitext(p)[1].lower() in SOORTEN]
        if not modellen:
            raise SystemExit(f"Geen {', '.join(SOORTEN)} in de zip")
        doel = max(modellen, key=lambda p: (SOORTEN.index(os.path.splitext(p)[1].lower()) * -1, os.path.getsize(p)))
        zeg(f"uit de zip gekozen: {os.path.relpath(doel, uitpak)}")
    if os.path.splitext(doel)[1].lower() not in SOORTEN:
        raise SystemExit(f"Onbekende bestandssoort: {doel} (verwacht {', '.join(SOORTEN)})")
    return doel


def pro_meldingen(logtekst):
    """De meldingen van Blender (Info/Warning/Error) tussen PRO BEGIN en PRO EIND: het eindbericht van Pro."""
    m = re.search(r"PRO BEGIN(.*?)PRO EIND", logtekst, re.S)
    if not m:
        return []
    return [r.strip() for r in m.group(1).splitlines() if re.match(r"\s*(Info|Warning|Error):", r)]


def notitie(u, meldingen, werk):
    r = []
    r.append(f"Pro demo, {dt.datetime.now():%Y-%m-%d %H:%M} (tijd van deze pc)")
    r.append(f"Model: {u.get('model')}  |  import: {u.get('import')}")
    r.append(f"Blender {u.get('blender')}, {u.get('pro_zip')}")
    r.append(f"Lijf: {u.get('lijf')}  |  rig: {u.get('rig')} ({u.get('botten', 0)} botten)  |  meshes: "
             f"{', '.join(u.get('meshes', []))}")
    r.append("")
    r.append("SCHAAL")
    r.append(f"  Binnengekomen: {u.get('hoogte_binnen_mm')} mm hoog ({u.get('eenheid')})")
    r.append(f"  Geschaald met factor {u.get('schaalfactor')} tot {u.get('hoogte_mm')} mm (doel {u.get('doel_mm')} mm),"
             " zoals de gids: armature schalen, niets toepassen")
    r.append(f"  Bron watertight: {'ja' if u.get('watertight_bron') else 'nee, Make watertight gebruikt'}")
    r.append("")
    gp = u.get("geplaatst", [])
    r.append(f"GEPLAATST ({len(gp)})")
    for x in gp or [{"regel": "geen"}]:
        r.append(f"  {x['regel']}")
    ov = u.get("overgeslagen", [])
    r.append("")
    r.append(f"OVERGESLAGEN ({len(ov)}), met de reden van Pro zelf")
    for x in ov or [{"naam": "niets", "waarom": ""}]:
        r.append(f"  {x['naam']}: {x['waarom']}")
    r.append("")
    r.append("EINDBERICHT VAN PRO (statusbalk)")
    for m in meldingen or ["(geen gevonden in het log)"]:
        r.append(f"  {m}")
    r.append("")
    r.append(f"Figure from rig duurde {u.get('pro_seconden')} s, alles samen {u.get('seconden_totaal')} s.")
    r.append(f"Delen: {len(u.get('delen', []))}  |  oranje vlakken bij de gewrichten: {u.get('oranje_vlakken')}")
    for m in u.get("meldingen", []):
        r.append(f"LET OP: {m}")
    r.append("")
    r.append("ZELF KIJKEN voor je antwoordt: losse stukken in een deel, een lid dat wegviel, haar of kleding die raar"
             " gesneden is. Wat je ziet komt in de eigen noot van antwoord-concept.txt.")
    with open(os.path.join(werk, "notitie.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(r) + "\n")


def antwoord(u, naam, werk, meldingen=()):
    sjabloon = open(os.path.join(HIER, "antwoord-sjabloon.md"), encoding="utf-8").read()
    tekst = sjabloon.split("<!-- MAIL -->", 1)[1].strip()
    gp, ov = u.get("geplaatst", []), u.get("overgeslagen", [])
    if gp:
        placed = "\n".join(f"- {x['naam']}: {x['soort'].lower()}, {bereik_engels(x)}" for x in gp)
    else:
        placed = "- No joints. Pro could not place a joint on this model by itself (reasons below)."
    if ov:
        skipped = "\n".join(f"- {x['naam']}: \"{x['waarom']}\"" + lijm_uitleg(x) if x["waarom"] else f"- {x['naam']}"
                            for x in ov)
    elif not gp and meldingen:  # niets geprobeerd, bv. geen rig: dan het eindbericht van Pro zelf
        skipped = "\n".join("- \"" + re.sub(r"^(Info|Warning|Error):\s*", "", m) + "\"" for m in meldingen)
    else:
        skipped = "- Nothing was skipped."
    vervang = {"{NAAM}": naam or "there", "{VERANDERD}": "\n".join(veranderd(u, meldingen)), "{HOOGTE_MM}": f"{u.get('hoogte_mm', 0):.0f}",
               "{N}": str(len(gp)), "{GEPLAATST}": placed, "{OVERGESLAGEN}": skipped, "{PRO_LINK}": PRO_LINK,
               "{BLENDER}": ".".join(str(u.get("blender", "")).split(".")[:2])}
    for k, v in vervang.items():
        tekst = tekst.replace(k, v)
    with open(os.path.join(werk, "antwoord-concept.txt"), "w", encoding="utf-8") as f:
        f.write(tekst + "\n")


def lijm_uitleg(x):
    """Keuring K2: een gelijmde heup is wel een eigen deel, maar beweegt niet (heup_lijm.py)."""
    if "glued seam" in x.get("waarom", ""):
        return " (that part is its own piece with a flat seam you glue, so this joint does not move)"
    return ""


def veranderd(u, meldingen):
    """Keuring M1: wat Make watertight wegliet of veranderde, in gewone woorden, uit het eindbericht van Pro."""
    tekst = " ".join(meldingen)
    vox = u.get("voxel_mm")
    r = []
    haar = re.search(r"(\d+) loose bits? thinner than the voxel left out", tekst)
    if u.get("watertight_bron") is False or vox:
        r.append("- Make watertight rebuilds your model as one closed shell" +
                 (f", with detail down to about {vox:.1f} mm" if vox else "") +
                 ". So fine details such as the " + ("face, eyes and hair tips" if haar else "face and eyes") +
                 " look rougher than in your original.")
    m = re.search(r"(\d+) loose bits? thinner than the voxel left out", tekst)
    if m:
        r.append(f"- {m.group(1)} very thin loose bits were left out, for example thin hair strands.")
    m = re.search(r"Thin clothing kept: (\d+) thin pieces? \(skirt, cape or frill\) got ([\d.]+) mm", tekst)
    if m:
        r.append(f"- {m.group(1)} thin pieces of clothing (skirt, cape or frill) were made {float(m.group(2)):.2f} mm "
                 "thick so they stay in the figure.")
    m = re.search(r"(\d+) thin pieces? of clothing \(skirt, cape or frill\) left out", tekst)
    if m:
        r.append(f"- {m.group(1)} thin pieces of clothing (skirt, cape or frill) were left out.")
    m = re.search(r"Skipped (\d+) duplicate mesh", tekst)
    if m:
        r.append(f"- {m.group(1)} duplicate meshes (the same shape in the same place) were left out.")
    return r or ["- Nothing was left out."]


def bereik_engels(x):
    b = x.get("bereik", "")
    if b.startswith("0–"):
        return f"bends 0 to {b[2:]}"
    if b.startswith("±0"):
        return "placed, but blocked (does not bend)"
    if b.startswith("±"):
        return f"bends about {b[1:]} each way"
    return b


def wis(werk):
    """Werkmap weg, en de opgeslagen bijlage (bron.txt) als die in Downloads of een tijdelijke map staat (keuring M4:
    "we delete it after this mail" moet waar zijn). Elders: het script noemt het pad, wis het dan zelf."""
    werk = os.path.abspath(werk)
    basis = os.path.abspath(STANDAARD_MAP)
    if not werk.startswith(basis + os.sep):
        raise SystemExit(f"Wis alleen mappen onder {basis}")
    bron_txt = os.path.join(werk, "bron.txt")
    bron = open(bron_txt, encoding="utf-8").read().strip() if os.path.exists(bron_txt) else ""
    shutil.rmtree(werk)
    zeg(f"gewist: {werk}")
    if not bron or re.match(r"https?://", bron) or not os.path.exists(bron):
        return
    plek = os.path.normcase(os.path.abspath(bron))
    veilig = [os.path.normcase(os.path.join(os.path.expanduser("~"), "Downloads")),
              os.path.normcase(os.path.abspath(os.environ.get("TEMP", os.path.join(os.path.expanduser("~"), "AppData",
                                                                                      "Local", "Temp"))))]
    if any(plek.startswith(v + os.sep) for v in veilig) and not binnen_repo(plek):
        os.remove(bron)
        zeg(f"bijlage gewist: {bron}")
    else:
        zeg(f"LET OP: wis de bijlage zelf: {bron}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # graden- en puntjestekens in de Windows-console
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("model", nargs="?")
    p.add_argument("--naam", default="", help="voornaam van de klant (alleen voor de aanhef en de mapnaam)")
    p.add_argument("--hoogte", type=float, default=300.0, help="hoogte van de figuur in mm (gids: 300)")
    p.add_argument("--werkmap", default=None)
    p.add_argument("--zip", default=None, help="Pro-zip (standaard de nieuwste in dortus-uitgaven)")
    p.add_argument("--blender", default=BLENDER)
    p.add_argument("--wacht", type=float, default=30, help="minuten wachten op een andere Blender")
    p.add_argument("--wis", default=None, help="werkmap na het antwoord wissen")
    a = p.parse_args()
    if a.wis:
        wis(a.wis)
        return
    if not a.model:
        p.error("geef een modelbestand of downloadlink")
    os.makedirs(STANDAARD_MAP, exist_ok=True)
    gi = os.path.join(STANDAARD_MAP, ".gitignore")
    if not os.path.exists(gi):
        with open(gi, "w") as f:
            f.write("# klantmodellen: nooit in git\n*\n")
    stam = re.sub(r"[^A-Za-z0-9_-]+", "-", a.naam or os.path.splitext(os.path.basename(a.model.split("?")[0]))[0])[:40]
    werk = os.path.abspath(a.werkmap or os.path.join(STANDAARD_MAP, f"{dt.datetime.now():%Y-%m-%d-%H%M}-{stam}"))
    if binnen_repo(werk):
        raise SystemExit(f"Werkmap {werk} ligt in de openbare repo: klantmodellen nooit in de repo. Kies een map erbuiten.")
    os.makedirs(werk, exist_ok=True)
    zip_pad = os.path.abspath(a.zip or nieuwste_zip())
    if not os.path.isfile(a.blender):
        raise SystemExit(f"Blender niet gevonden: {a.blender} (zet CJ_BLENDER of --blender)")
    model = haal_binnen(a.model, os.path.join(werk, "in"))
    with open(os.path.join(werk, "bron.txt"), "w", encoding="utf-8") as f:  # voor --wis
        f.write(a.model if re.match(r"https?://", a.model) else os.path.abspath(a.model))
    zeg(f"werkmap {werk}")
    zeg(f"model {model}, Pro {os.path.basename(zip_pad)}, hoogte {a.hoogte:.0f} mm")
    if a.wacht > 0:
        wacht_op_blender(a.wacht)
    env = dict(os.environ)
    eigen = os.path.join(werk, "blender-gebruiker")  # eigen lege map: alleen Pro, niet de add-ons van Thijs
    env.update(BLENDER_USER_RESOURCES=eigen, BLENDER_USER_CONFIG=os.path.join(eigen, "config"),
               BLENDER_USER_EXTENSIONS=os.path.join(eigen, "extensions"), BLENDER_USER_SCRIPTS=os.path.join(eigen, "scripts"))
    t = time.time()
    cmd = [a.blender, "-b", "--factory-startup", "--python", os.path.join(HIER, "demo_blender.py"), "--",
           model, zip_pad, werk, str(a.hoogte)]
    zeg("Blender draait (een groot model kan 10 minuten of meer duren)")
    with open(os.path.join(werk, "blender.log"), "w", encoding="utf-8", errors="replace") as logf:
        r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, text=True,
                           encoding="utf-8", errors="replace")
        logf.write(r.stdout)
    zeg(f"Blender klaar in {time.time() - t:.0f} s (code {r.returncode})")
    shutil.rmtree(eigen, ignore_errors=True)
    upad = os.path.join(werk, "uitslag.json")
    if not os.path.exists(upad):
        print("\n".join(r.stdout.splitlines()[-30:]))
        raise SystemExit(f"Geen uitslag: zie {os.path.join(werk, 'blender.log')}")
    u = json.load(open(upad, encoding="utf-8"))
    meldingen = pro_meldingen(r.stdout)
    notitie(u, meldingen, werk)
    antwoord(u, a.naam, werk, meldingen)
    print(open(os.path.join(werk, "notitie.txt"), encoding="utf-8").read())
    zeg("bijlagen: " + ", ".join(os.path.join(werk, b) for b in u.get("beelden", [])))
    zeg(f"antwoord: {os.path.join(werk, 'antwoord-concept.txt')}")
    zeg(f"na het versturen: python3 {os.path.relpath(__file__, REPO)} --wis \"{werk}\"")


if __name__ == "__main__":
    main()
