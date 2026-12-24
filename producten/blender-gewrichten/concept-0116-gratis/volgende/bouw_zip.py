"""Bouwt de gratis Click Joints 0.1.16 (concept) op de INHOUD van de zip van 0.1.15-c, niet op main.
  python bouw_zip.py        bouwt click_joints-0.1.16.zip naast dit bestand (elke keer dezelfde bytes) en vergelijkt
  python bouw_zip.py kijk   vergelijkt alleen de zip die er al staat
In bron/ staat de hele add-on. In de zeven bestanden van CODE is de werking anders; in de andere mag alleen de uitleg (commentaar en
docstrings) anders zijn dan in 0.1.15-c. Stopt als er meer verschilt, of als 0.1.15-c zelf veranderd is.
Moet 0.1.16 op een andere 0.1.15 komen: eerst bron/ daarop nalopen (van-0115c-naar-0116.patch), dan pas OUD_SHA aanpassen."""
import ast
import difflib
import hashlib
import os
import sys
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
def omhoog(naam):
    """De dichtstbijzijnde map boven dit bestand waar `naam` in staat; zo werkt het ook vanuit de submap volgende."""
    map_ = HIER
    while not os.path.exists(os.path.join(map_, naam)):
        if os.path.dirname(map_) == map_:
            sys.exit(f"FOUT: {naam} niet gevonden boven {HIER}")
        map_ = os.path.dirname(map_)
    return map_


OUD = os.path.join(omhoog("concept-0115-c"), "concept-0115-c", "click_joints-0.1.15.zip")
OUD_SHA = "daca3e723f8ff5503b5ea000db3484d0cd48efd5a2dfbd0fe10a13b658600dbf"
NIEUW = os.path.join(HIER, "click_joints-0.1.16.zip")
PATCH = os.path.join(HIER, "van-0115c-naar-0116.patch")
CODE = ["__init__.py", "blender_manifest.toml", "gesloten.py", "gewricht.py", "paneel.py", "schaal.py", "voorbeeld.py"]


def zonder_uitleg(b):
    """De code als boom, zonder commentaar en docstrings. Alle andere tekst telt mee."""
    boom = ast.parse(b)
    for k in ast.walk(boom):
        if isinstance(k, (ast.Module, ast.ClassDef, ast.FunctionDef)) and ast.get_docstring(k) is not None:
            k.body = k.body[1:] or [ast.Pass()]
    return ast.dump(boom)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def lees(pad):
    with open(pad, "rb") as f:
        return f.read()


def bron(naam):
    return lees(os.path.join(HIER, "bron", naam)).replace(b"\r\n", b"\n")   # altijd LF, ook na een Windows-checkout


def patch(z):
    """Het verschil met 0.1.15-c als patch, op de paden van de repo."""
    uit = []
    for n in sorted(z.namelist()):
        pad = f"producten/blender-gewrichten/click_joints/{n}"
        uit += difflib.unified_diff(z.read(n).decode().splitlines(True), bron(n).decode().splitlines(True), "a/" + pad, "b/" + pad)
    return "".join(uit).encode()


def bouw():
    with zipfile.ZipFile(OUD) as a, zipfile.ZipFile(NIEUW, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as b:
        for i in a.infolist():
            nieuw = bron(i.filename) != a.read(i)
            k = zipfile.ZipInfo(i.filename, (2026, 12, 24, 12, 0, 0) if nieuw else i.date_time)
            k.compress_type, k.create_system, k.external_attr = zipfile.ZIP_DEFLATED, 0, i.external_attr
            b.writestr(k, bron(i.filename) if nieuw else a.read(i))
        with open(PATCH, "wb") as f:
            f.write(patch(a))


def vergelijk():
    with zipfile.ZipFile(OUD) as a, zipfile.ZipFile(NIEUW) as b:
        if sorted(os.listdir(os.path.join(HIER, "bron"))) != sorted(a.namelist()):
            sys.exit("FOUT: in bron/ horen precies de bestanden van 0.1.15-c")
        if b.testzip() or a.namelist() != b.namelist() or len(set(b.namelist())) != len(b.namelist()):
            sys.exit("FOUT: andere bestandenlijst of kapotte zip")
        anders = []
        for n in a.namelist():
            x, y = a.read(n), b.read(n)
            uitleg = x != y and n.endswith(".py") and zonder_uitleg(x) == zonder_uitleg(y)
            if x != y and not uitleg:
                anders.append(n)
            print(f"{'gelijk' if x == y else 'uitleg' if uitleg else 'ANDERS'}  {n:24} {len(x):6} {sha(x)[:12]}  {len(y):6} {sha(y)[:12]}")
            if b"\r" in y:
                sys.exit(f"FOUT: CRLF in {n}")
        if sorted(anders) != CODE or any(b.read(n) != bron(n) for n in b.namelist()):
            sys.exit(f"FOUT: anders zijn {anders}, verwacht {CODE}")
        if lees(PATCH).replace(b"\r\n", b"\n") != patch(a):
            sys.exit("FOUT: de patch hoort niet bij bron/")
    print(f"GOED: {len(a.namelist())} bestanden, werking alleen anders in {', '.join(CODE)}; de rest hooguit andere uitleg")
    print(f"sha256 {sha(lees(NIEUW))}  {os.path.basename(NIEUW)}  {os.path.getsize(NIEUW)} bytes")


if __name__ == "__main__":
    if sha(lees(OUD)) != OUD_SHA:
        sys.exit("FOUT: de zip van 0.1.15-c is niet meer dezelfde")
    if sys.argv[1:] != ["kijk"]:
        bouw()
    vergelijk()
