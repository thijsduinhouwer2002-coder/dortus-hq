"""Uitgave gratis Click Joints 0.1.15: alle vervangingen 0.1.14 naar 0.1.15, los van buurregels. Schrijft alleen in MAP, pusht niets.
  python d47-wissel.py hq MAP      workflow, CHANGELOG en zip (worktree van dortus-hq)
  python d47-wissel.py site1 MAP   dortus.com: zip, versies, hulppagina, perskit, sitemap (mag voor Extensions live is)
  python d47-wissel.py site2 MAP   dortus.com: sleeplink (PAS als Extensions 0.1.15 toont)
  python d47-wissel.py nood MAP    noodzips 0.1.16: de inhoud van 0.1.14 met een hoger nummer (als 0.1.15 kapot blijkt)
  python d47-wissel.py readme MAP  openbare repo click-joints: code, CHANGELOG en README (ook pas daarna)
  python d47-wissel.py kijk run | site | sleeplink | winkels   alleen kijken (met curl); einde 0 = alles goed
Klopt een telling niet, dan stopt het voor er iets geschreven is. Twee keer draaien kan niet per ongeluk. Datum = vandaag."""
import datetime
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
HQ = os.path.abspath(os.path.join(HIER, "..", "..", "..", ".."))
# D47_ZIPS, D47_CONCEPT, D47_UIT en D47_REF zijn alleen voor een droge proef
CONCEPT = os.environ.get("D47_CONCEPT", os.path.join(HQ, "producten/blender-gewrichten/concept-0115-c"))
UITGAVE = os.environ.get("D47_UIT", os.path.join(HQ, "../dortus-uitgaven/click-joints-0.1.15"))
with open(os.environ.get("D47_ZIPS", os.path.join(HIER, "d47-zips.json")), encoding="utf-8") as f:
    VAST = json.load(f)
# Hulpzinnen over oude versies: die blijven na 0.1.15 waar en horen te blijven staan (D89, live sinds 24 dec)
BLIJFT = re.compile("In version 0\\.1\\.14 or older|0\\.1\\.14以前|0\\.1\\.14 이하|0\\.1\\.14 及更早版本")
OUD = "00280f6862d0847597abbfc20efaa12147f676ff31bea774411d66e1716f6f6c"
NIEUW, DIRECT = VAST["gratis"], VAST["direct"]
SLEEP = (f"sha256:{OUD}/add-on-click-joints-v0.1.14.zip", f"sha256:{NIEUW}/add-on-click-joints-v0.1.15.zip")
D = datetime.date.today()
MAAND = "January February March April May June July August September October November December".split()[D.month - 1]
if len(sys.argv) != 3:
    sys.exit(__doc__)
wat, MAP = sys.argv[1], sys.argv[2]
klaar = {}


def lees(pad):
    with open(pad, "rb") as f:
        return f.read()


def tekst(naam):
    if naam not in klaar:
        klaar[naam] = lees(os.path.join(MAP, naam)).decode("utf-8")
        if "\r" in klaar[naam]:
            sys.exit(f"FOUT: {naam} heeft Windows-regeleinden; gebruik een map met core.autocrlf false")
    return klaar[naam]


def wissel(naam, oud, nieuw, aantal=1):
    t = tekst(naam)
    if t.count(oud) != aantal:
        sys.exit(f"FOUT: {naam}: {t.count(oud)} keer gevonden, verwacht {aantal}: {oud[:80]}")
    klaar[naam] = t.replace(oud, nieuw)


def zip_(pad, som):
    b = lees(pad)
    if hashlib.sha256(b).hexdigest() != som:
        sys.exit("FOUT: verkeerde zip: " + pad)
    return b


def changelog(naam, voor):
    """Zet 0.1.15 vlak voor de sectie `voor`; een andere, nieuwere sectie erboven blijft staan."""
    t = tekst(naam)
    if "## 0.1.15 " in t:
        sys.exit("FOUT: 0.1.15 staat al in " + naam)
    deel = lees(os.path.join(CONCEPT, "CHANGELOG-0.1.15.md")).decode("utf-8").replace("\r\n", "\n").strip()
    wissel(naam, voor, deel.replace("(unreleased)", f"({D.day} {MAAND[:3]} {D.year})") + "\n\n" + voor)


if wat == "hq":
    W, C = ".github/workflows/click-joints-uitgave.yml", "producten/blender-gewrichten/CHANGELOG.md"
    klaar["producten/blender-gewrichten/uitgave/click_joints-0.1.15.zip"] = zip_(os.path.join(CONCEPT, "click_joints-0.1.15.zip"), NIEUW)
    wissel(W, '  VERSIE: "0.1.14"\n', '  VERSIE: "0.1.15"\n')
    wissel(W, "  TAG: click-joints-v0.1.14\n", """  # 0.1.15: hulp "First steps: two knees" en tips. NIET uit main gebouwd: de 0.1.14-zip met alleen andere:
  # """ + ", ".join(VAST["anders_dan_0114"]) + """ (concept-0115-c/bouw_zip.py). Main houdt met opzet de oude paneel.py, anders komt de hulp in Pro.
  TAG: click-joints-v0.1.15
""")
    wissel(W, "uitgave/click_joints-0.1.14.zip\n", "uitgave/click_joints-0.1.15.zip\n")
    wissel(W, f"  SHA: {OUD}\n", f"  SHA: {NIEUW}\n")
    wissel(W, "      - name: Release maken of bijwerken\n", """      - name: Release maken of bijwerken
        # Alleen bij een tag. Een proefdraai maakte hier zelf de tag, zonder upload; die moest dan eerst weg (0.1.11 tot 0.1.14),
        # en daardoor bleef de release een onzichtbaar concept.
        if: startsWith(github.ref, 'refs/tags/')
""")
    changelog(C, "## 0.1.14 (15 Dec 2026)\n")
elif wat == "site1":
    klaar["click-joints/click-joints-free.zip"] = zip_(os.path.join(UITGAVE, "click_joints_direct-0.1.15.zip"), DIRECT)
    H, P, F = "click-joints/index.html", "click-joints/press/index.html", "click-joints/free/index.html"
    wissel(H, '"softwareVersion": "0.1.14"', '"softwareVersion": "0.1.15"')
    wissel(H, "Download free (zip, 0.1.14)", "Download free (zip, 0.1.15)")
    wissel(P, "Click Joints 0.1.14, GPL", "Click Joints 0.1.15, GPL")
    vandaag = f"checked on {D.day} {MAAND} {D.year}"
    if len(re.findall(r"checked on \d+ [A-Z][a-z]+ 20\d\d", tekst(P))) != 2:
        sys.exit("FOUT: perskit: twee controledatums verwacht")
    klaar[P] = re.sub(r"checked on \d+ [A-Z][a-z]+ 20\d\d", vandaag, klaar[P])
    wissel(F, "<li>Turn off <em>Exploded view</em>, so both parts are back in place.</li>",
           "<li>Click the blue <em>Exploded view</em> button below <em>Place joint</em> to turn it off. Both parts move back. From free version 0.1.15 you can leave it on.</li>")
    wissel(F, "<li>The lower leg is still active. Left-click the chest (2) to select the body instead.</li>",
           "<li>The lower leg is still the chosen part. Left-click the chest (2) to choose the body instead.</li>")
    for pad in glob.glob(os.path.join(MAP, "**", "*.html"), recursive=True):
        naam = os.path.relpath(pad, MAP).replace("\\", "/")
        if b'umami-event-versie="0.1.14"' in lees(pad):
            klaar[naam] = tekst(naam).replace('umami-event-versie="0.1.14"', 'umami-event-versie="0.1.15"')
        rest = (klaar.get(naam) or lees(pad).decode("utf-8")).replace(SLEEP[0], "")
        if "0.1.14" in BLIJFT.sub("", rest):
            sys.exit(f"FOUT: er blijft 0.1.14 staan in {naam}")
    for p in ("click-joints/", "click-joints/free/", "click-joints/press/"):
        klaar["sitemap.xml"], n = re.subn(rf"(<loc>https://dortus\.com/{p}</loc><lastmod>)[\d-]+", rf"\g<1>{D}", tekst("sitemap.xml"))
        if n != 1:
            sys.exit("FOUT: sitemap: " + p)
elif wat == "site2":
    wissel("click-joints/index.html", *SLEEP)
elif wat == "readme":
    wissel("README.md", *SLEEP)
    wissel("README.md", "Or download the zip from the releases and use Install from Disk.",
           "Or download the zip from [dortus.com](https://dortus.com/click-joints/?utm_source=github-readme&utm_medium=install#install) and use Install from Disk.")
    zip_(os.path.join(CONCEPT, "click_joints-0.1.15.zip"), NIEUW)
    with zipfile.ZipFile(os.path.join(CONCEPT, "click_joints-0.1.15.zip")) as z:
        for n in z.namelist():
            klaar["click_joints/" + n] = z.read(n)
    # de openbare CHANGELOG stopte bij 0.1.3: neem die van dortus-hq over, zonder de uitleg voor onszelf en zonder nieuwere versies
    c = subprocess.run(["git", "-C", HQ, "show", os.environ.get("D47_REF", "origin/main") + ":producten/blender-gewrichten/CHANGELOG.md"],
                       check=True, capture_output=True).stdout.decode("utf-8")
    if "## 0.1.15 " not in c:
        sys.exit("FOUT: 0.1.15 staat nog niet in origin/main; eerst git -C $H fetch origin main")
    klaar["CHANGELOG.md"] = "# Changelog\n\nClick Joints (free) for Blender. The newest version is on top.\n\n" + c[c.index("## 0.1.15 "):]
elif wat == "kijk":
    def haal(url):
        return subprocess.run(["curl", "-sL", "-m", "60", url], check=True, capture_output=True).stdout

    REPO = "https://api.github.com/repos/thijsduinhouwer2002-coder/dortus-hq/"
    site = "https://dortus.com/click-joints/"
    if MAP == "run":
        for r in json.loads(haal(REPO + "actions/workflows/click-joints-uitgave.yml/runs?per_page=4"))["workflow_runs"]:
            print(r["head_branch"], r["head_sha"][:10], r["status"], r["conclusion"], r["created_at"])
        r = json.loads(haal(REPO + "releases/tags/click-joints-v0.1.15"))
        print("release 0.1.15:", r.get("html_url", "nog niet openbaar"))
        sys.exit(0)
    if MAP == "site":
        punten = {"zip op dortus.com is de winkelzip": hashlib.sha256(haal(site + "click-joints-free.zip")).hexdigest() == DIRECT,
                  "downloadknop zegt 0.1.15": b"Download free (zip, 0.1.15)" in haal(site),
                  "hulppagina heeft de nieuwe stap 6": b"Click the blue <em>Exploded view</em> button" in haal(site + "free/"),
                  "perskit zegt 0.1.15": b"Click Joints 0.1.15, GPL" in haal(site + "press/")}
    elif MAP == "sleeplink":
        t = haal(site)
        punten = {"sleeplink op dortus.com is 0.1.15": SLEEP[1].encode() in t and SLEEP[0].encode() not in t}
    elif MAP == "winkels":
        t = haal("https://thijs-dortus.itch.io/click-joints")
        punten = {"itch heeft de zip 0.1.15": b"click_joints_direct-0.1.15.zip" in t, "itch-tekst zegt (0.1.15)": b"latest free version (0.1.15)" in t,
                  "itch heeft 0.1.14 nog als vorige versie": b"click_joints_direct-0.1.14.zip" in t,
                  "BOOTH heeft de zip 0.1.15": b"click_joints_direct-0.1.15" in haal("https://dortus.booth.pm/items/9296940.json")}
    else:
        sys.exit(__doc__)
    for naam, ok in punten.items():
        print("GOED" if ok else "NOG NIET", naam)
    sys.exit(0 if all(punten.values()) else 1)
elif wat == "nood":
    for kort, map_ in (("", os.path.join(HQ, "producten/blender-gewrichten/uitgave")), ("_direct", os.path.join(HQ, "../dortus-uitgaven/click-joints-0.1.14"))):
        doel = os.path.join(MAP, f"click_joints{kort}-0.1.16.zip")
        with zipfile.ZipFile(os.path.join(map_, f"click_joints{kort}-0.1.14.zip")) as a, zipfile.ZipFile(doel, "w", zipfile.ZIP_DEFLATED) as b:
            for i in a.infolist():
                inhoud = a.read(i)
                if i.filename == "blender_manifest.toml":
                    inhoud = inhoud.replace(b'version = "0.1.14"', b'version = "0.1.16"', 1)
                b.writestr(i, inhoud)
        print(hashlib.sha256(lees(doel)).hexdigest(), doel)
else:
    sys.exit(__doc__)
for naam, inhoud in klaar.items():
    pad = os.path.join(MAP, naam)
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, "wb") as f:
        f.write(inhoud if isinstance(inhoud, bytes) else inhoud.encode("utf-8"))
    print("geschreven", naam)
