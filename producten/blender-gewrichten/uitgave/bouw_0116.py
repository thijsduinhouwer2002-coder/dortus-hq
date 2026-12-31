"""Bouwt de gratis Click Joints 0.1.16: de gratis bestanden van main plus de hulp "First steps" uit 0.1.15.

  python3 uitgave/bouw_0116.py [map]     standaard uitgave/, elke keer dezelfde bytes

Twee zips: click_joints-0.1.16.zip (Blender Extensions, BlendKit, Superhive Lite) en click_joints_direct-0.1.16.zip
(met Pro-knoppen: dortus.com, Gumroad, itch, BOOTH; NOOIT naar Blender Extensions).

0.1.15 kwam niet uit main maar uit de 0.1.14-zip met andere paneel.py, gewricht.py en manifest. Main houdt met opzet de
oude paneel.py, anders komt de hulp in Pro. Daarom hier: paneel.py van main en van 0.1.15 samengevoegd (0.1.14 is de
gedeelde voorouder). gewricht.py komt van main: die kan het klikken op verschoven delen uit 0.1.15 ook (in_echt).
De zips in deze map zijn gemaakt en gekeurd op commit 657c009. Die gaan live, niet opnieuw bouwen: main is sindsdien
veranderd (de naam _watertight en het vlak achter het getal, 31 dec), dus een nieuwe bouw geeft andere bytes.
Stopt bij een conflict of als een van de twee oude zips anders is dan bij het maken."""
import hashlib
import os
import subprocess
import sys
import tempfile
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
BRON = os.path.join(os.path.dirname(HIER), "click_joints")
OUD = {"0.1.14": None, "0.1.15": "daca3e723f8ff5503b5ea000db3484d0cd48efd5a2dfbd0fe10a13b658600dbf"}
SITE = ('website = "https://dortus.com/click-joints/"', 'website = "https://dortus.com/click-joints/free/"')


def lees(pad):
    with open(pad, "rb") as f:
        return f.read().replace(b"\r\n", b"\n")


def uit_zip(versie, naam):
    pad = os.path.join(HIER, f"click_joints-{versie}.zip")
    with open(pad, "rb") as f:
        som = hashlib.sha256(f.read()).hexdigest()
    if OUD[versie] and som != OUD[versie]:
        sys.exit(f"FOUT: {pad} is veranderd")
    with zipfile.ZipFile(pad) as z:
        return z.read(naam)


def samen(naam):
    with tempfile.TemporaryDirectory() as d:
        paden = []
        for i, b in enumerate((lees(os.path.join(BRON, naam)), uit_zip("0.1.14", naam), uit_zip("0.1.15", naam))):
            paden.append(os.path.join(d, str(i)))
            with open(paden[-1], "wb") as f:
                f.write(b)
        r = subprocess.run(["git", "merge-file", "-p", *paden], capture_output=True)
        if r.returncode:
            sys.exit(f"FOUT: conflict in {naam}")
        return r.stdout


def manifest():
    t = lees(os.path.join(BRON, "blender_manifest.toml")).decode()
    for oud, nieuw in (('version = "0.1.14"', 'version = "0.1.16"'), SITE):
        if t.count(oud) != 1:
            sys.exit(f"FOUT: {oud} niet precies een keer in het manifest")
        t = t.replace(oud, nieuw)
    return t.encode()


def schrijf(uit, inhoud):
    with zipfile.ZipFile(uit, "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(inhoud):
            info = zipfile.ZipInfo(n, (2026, 12, 31, 0, 0, 0))
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            z.writestr(info, inhoud[n])
    with open(uit, "rb") as f:
        print(hashlib.sha256(f.read()).hexdigest(), len(inhoud), os.path.basename(uit))


def main():
    uit = sys.argv[1] if len(sys.argv) > 1 else HIER
    inhoud = {n: lees(os.path.join(BRON, n)) for n in os.listdir(BRON) if n.endswith(".py")}
    inhoud["paneel.py"] = samen("paneel.py")
    inhoud["blender_manifest.toml"] = manifest()
    schrijf(os.path.join(uit, "click_joints-0.1.16.zip"), inhoud)
    direct = os.path.join(os.path.dirname(HIER), "e2e", "direct")
    inhoud["direct.py"] = lees(os.path.join(direct, "direct.py"))
    inhoud["__init__.py"] += lees(os.path.join(direct, "init_direct.py"))
    schrijf(os.path.join(uit, "click_joints_direct-0.1.16.zip"), inhoud)


main()
