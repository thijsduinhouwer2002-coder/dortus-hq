"""Bouwt click_joints_direct-0.1.15.zip (gratis met Pro-knoppen; voor dortus.com, Gumroad, itch en BOOTH, NOOIT voor Blender Extensions).
  python d47-bouw-direct.py [UITMAP]     standaard dortus-uitgaven/click-joints-0.1.15; elke keer dezelfde bytes
Basis: de getoetste gratis zip 0.1.15 plus e2e/direct/ uit git (origin/main). Zet de gratis zip er als kopie naast.
Stopt als de gratis zip niet de getoetste is, of als er iets anders verschilt van direct-0.1.14 dan d47-zips.json toestaat."""
import hashlib
import json
import os
import subprocess
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
HQ = os.path.abspath(os.path.join(HIER, "..", "..", "..", ".."))
# D47_ZIPS, D47_CONCEPT en D47_UIT zijn alleen voor een droge proef
with open(os.environ.get("D47_ZIPS", os.path.join(HIER, "d47-zips.json")), encoding="utf-8") as f:
    VAST = json.load(f)
GRATIS = os.path.join(os.environ.get("D47_CONCEPT", os.path.join(HQ, "producten/blender-gewrichten/concept-0115-b")), "click_joints-0.1.15.zip")
GRATIS_SHA = VAST["gratis"]
OUD = os.path.join(HQ, "../dortus-uitgaven/click-joints-0.1.14/click_joints_direct-0.1.14.zip")
OUD_SHA = "a40d40675d08ecd3f259fd70c7efdb326e0aa49b4555e7ab19edcd6a94c70091"
UIT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("D47_UIT", os.path.join(HQ, "../dortus-uitgaven/click-joints-0.1.15"))


def lees(pad):
    with open(pad, "rb") as f:
        return f.read()


def git(naam):
    return subprocess.run(["git", "-C", HQ, "show", "origin/main:producten/blender-gewrichten/e2e/direct/" + naam],
                          check=True, capture_output=True).stdout


for pad, som in ((GRATIS, GRATIS_SHA), (OUD, OUD_SHA)):
    if hashlib.sha256(lees(pad)).hexdigest() != som:
        sys.exit("FOUT: niet de verwachte zip: " + pad)
os.makedirs(UIT, exist_ok=True)
doel = os.path.join(UIT, "click_joints_direct-0.1.15.zip")
with zipfile.ZipFile(GRATIS) as a, zipfile.ZipFile(doel, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as b:
    inhoud = {n: a.read(n) for n in a.namelist()}
    inhoud["__init__.py"] += git("init_direct.py")
    inhoud["direct.py"] = git("direct.py")
    for n in sorted(inhoud):
        if b"\r" in inhoud[n]:
            sys.exit("FOUT: CRLF in " + n)
        k = zipfile.ZipInfo(n, (2026, 12, 23, 12, 0, 0))
        k.compress_type, k.create_system, k.external_attr = zipfile.ZIP_DEFLATED, 0, 0o644 << 16
        b.writestr(k, inhoud[n])
with zipfile.ZipFile(OUD) as o, zipfile.ZipFile(doel) as b:
    if b.testzip() or sorted(o.namelist()) != sorted(b.namelist()):
        sys.exit("FOUT: andere bestandenlijst dan direct-0.1.14")
    anders = sorted(n for n in b.namelist() if o.read(n) != b.read(n))
if anders != sorted(VAST["anders_dan_0114"]):
    sys.exit(f"FOUT: anders dan direct-0.1.14: {anders}")
with open(os.path.join(UIT, "click_joints-0.1.15.zip"), "wb") as f:
    f.write(lees(GRATIS))
for n in ("click_joints-0.1.15.zip", "click_joints_direct-0.1.15.zip"):
    print(hashlib.sha256(lees(os.path.join(UIT, n))).hexdigest(), n, os.path.getsize(os.path.join(UIT, n)))
if hashlib.sha256(lees(doel)).hexdigest() != VAST["direct"]:
    sys.exit("LET OP: de winkelzip heeft een andere sha dan d47-zips.json. Alleen goed na een bewuste wijziging: zet de sha daar en in keuring-d47-toets.py en toets opnieuw.")
print("GOED: beide zips gelijk aan d47-zips.json")
