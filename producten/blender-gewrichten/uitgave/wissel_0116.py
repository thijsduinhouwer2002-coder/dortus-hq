"""Uitgave gratis Click Joints 0.1.16: alle vervangingen 0.1.15 naar 0.1.16. Schrijft alleen in MAP, pusht niets.
  python3 wissel_0116.py site1 MAP   dortus.com (repo dortus): zip, versies, sitemap. Mag na de upload.
  python3 wissel_0116.py site2 MAP   dortus.com: sleeplink. PAS als Blender Extensions 0.1.16 toont.
  python3 wissel_0116.py repo MAP    openbare repo click-joints: code, CHANGELOG en sleeplink. Ook pas daarna.
  python3 wissel_0116.py pers MAP    dortus.com: perskit. PAS als Extensions en de winkels 0.1.16 tonen en de prijzen zijn
                                     nagekeken, want het krijgt vandaag als controledatum
  python3 wissel_0116.py kijk        kijkt met curl wat live is; einde 0 = alles goed
Klopt een telling niet, dan stopt het voor er iets geschreven is."""
import datetime
import glob
import hashlib
import os
import re
import subprocess
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
OUD = "daca3e723f8ff5503b5ea000db3484d0cd48efd5a2dfbd0fe10a13b658600dbf"
NIEUW = "0624c6891c2237c51623b2bc6a08c7202938ca2c226e509b741106d38e7f24c8"
DIRECT = "dad7fe098ace054a3332b19eeefb8986d7dfb629c9d683356f5d90191e4d2354"
SLEEP = (f"sha256:{OUD}/add-on-click-joints-v0.1.15.zip", f"sha256:{NIEUW}/add-on-click-joints-v0.1.16.zip")
D = datetime.date.today()
MAAND = "January February March April May June July August September October November December".split()[D.month - 1]
klaar = {}


def lees(pad):
    with open(pad, "rb") as f:
        return f.read()


def zip_(naam, som):
    b = lees(os.path.join(HIER, naam))
    if hashlib.sha256(b).hexdigest() != som:
        sys.exit("FOUT: verkeerde zip: " + naam)
    return b


def tekst(naam):
    return klaar.setdefault(naam, lees(os.path.join(MAP, naam)).decode("utf-8"))


def wissel(naam, oud, nieuw, aantal=1):
    if tekst(naam).count(oud) != aantal:
        sys.exit(f"FOUT: {naam}: {tekst(naam).count(oud)} keer gevonden, verwacht {aantal}: {oud[:80]}")
    klaar[naam] = tekst(naam).replace(oud, nieuw)


def sitemap(p):
    klaar["sitemap.xml"], n = re.subn(rf"(<loc>https://dortus\.com/{p}</loc><lastmod>)[\d-]+", rf"\g<1>{D}", tekst("sitemap.xml"))
    if n != 1:
        sys.exit("FOUT: sitemap: " + p)


def haal(url):
    return subprocess.run(["curl", "-sL", "-m", "60", "-A", "Mozilla/5.0", url], check=True, capture_output=True).stdout


wat, MAP = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""
H, P = "click-joints/index.html", "click-joints/press/index.html"
if wat == "site1":
    klaar["click-joints/click-joints-free.zip"] = zip_("click_joints_direct-0.1.16.zip", DIRECT)
    wissel(H, '"softwareVersion": "0.1.15"', '"softwareVersion": "0.1.16"')
    wissel(H, "Download free (zip, 0.1.15)", "Download free (zip, 0.1.16)")
    for pad in glob.glob(os.path.join(MAP, "**", "*.html"), recursive=True):
        naam = os.path.relpath(pad, MAP).replace("\\", "/")
        if b'umami-event-versie="0.1.15"' in lees(pad):
            klaar[naam] = tekst(naam).replace('umami-event-versie="0.1.15"', 'umami-event-versie="0.1.16"')
    sitemap("click-joints/")
elif wat == "pers":
    wissel(P, "Click Joints 0.1.15, GPL", "Click Joints 0.1.16, GPL")
    wissel(P, "Click Joints Pro 1.2.33", "Click Joints Pro 1.2.34")
    klaar[P], n = re.subn(r"checked on \d+ [A-Z][a-z]+ 20\d\d", f"checked on {D.day} {MAAND} {D.year}", tekst(P))
    if n != 2:
        sys.exit("FOUT: perskit: twee controledatums verwacht")
    sitemap("click-joints/press/")
elif wat == "site2":
    wissel(H, *SLEEP)
elif wat == "repo":
    wissel("README.md", *SLEEP)
    zip_("click_joints-0.1.16.zip", NIEUW)
    with zipfile.ZipFile(os.path.join(HIER, "click_joints-0.1.16.zip")) as z:
        for n in z.namelist():
            klaar["click_joints/" + n] = z.read(n)
    c = lees(os.path.join(HIER, "..", "CHANGELOG.md")).decode("utf-8")
    if "(not released yet)" in c:
        sys.exit("FOUT: 0.1.16 heeft nog geen datum in CHANGELOG.md")
    wissel("CHANGELOG.md", "## 0.1.15 (29 Dec 2026)", c[c.index("## 0.1.16 "):c.index("## 0.1.15 ")] + "## 0.1.15 (29 Dec 2026)")
elif wat == "kijk":
    site, ext = haal("https://dortus.com/click-joints/"), haal("https://extensions.blender.org/add-ons/click-joints/")
    punten = {"Blender Extensions 0.1.16": NIEUW.encode() in ext or b"0.1.16" in ext,
              "zip op dortus.com": hashlib.sha256(haal("https://dortus.com/click-joints/click-joints-free.zip")).hexdigest() == DIRECT,
              "downloadknop dortus.com": b"Download free (zip, 0.1.16)" in site, "sleeplink dortus.com": SLEEP[1].encode() in site,
              "README openbare repo": SLEEP[1].encode() in haal("https://raw.githubusercontent.com/thijsduinhouwer2002-coder/click-joints/main/README.md"),
              "BOOTH": b"click_joints_direct-0.1.16" in haal("https://dortus.booth.pm/items/9296940.json")}
    for naam, ok in punten.items():
        print("GOED    " if ok else "NOG NIET", naam)
    print("Zelf kijken in de browser: Gumroad, itch, BlendKit, Superhive Lite")
    sys.exit(0 if all(punten.values()) else 1)
else:
    sys.exit(__doc__)
for naam, inhoud in klaar.items():
    pad = os.path.join(MAP, naam)
    with open(pad, "wb") as f:
        f.write(inhoud if isinstance(inhoud, bytes) else inhoud.encode("utf-8"))
    print("geschreven", naam)
