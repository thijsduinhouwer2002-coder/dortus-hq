"""Eenmalig, 22 dec 2026: alleen README.txt vervangen in de zips van release printkit-d-30cm.
Gebruik: python3 readme_wissel.py <map met de gedownloade release> <uitmap>
Stopt bij elke afwijking: oude bestanden moeten de bekende zijn, nieuwe README moet de gekeurde zijn,
en alle andere bestanden in de zip moeten gelijk blijven."""
import hashlib, os, sys, zipfile

ZIPS = {
    "AvatarSample_D_free_poseable_figure_30cm.zip": "c0df61ade565bc3c",
    "AvatarSample_D_fit_test.zip": "c0df61ade565bc3c",
    "AvatarSample_D_print_kit_30cm.zip": "37d8deaf61bedd73",
}
LOS = "AvatarSample_D_free_README.txt"
ELLEBOOG = [(f"- {k} elbow \u00b7 Hinge \u00b7 0\u2013135\u00b0", f"- {k} elbow \u00b7 Hinge \u00b7 0 to about 130\u00b0") for k in ("Left", "Right")]
ROK = [(
    "The skirt of this avatar is made of loose panels with no thickness; those panels were left out too,\n"
    "so the skirt is shorter than on the avatar. exploded.jpg shows exactly what is in the kit.",
    "The skirt is part of the torso. Small pieces of its hem are missing around the hip joints.\n"
    "exploded.jpg shows exactly what is in the kit.")]


def h(b):
    return hashlib.sha256(b).hexdigest()


def wissel(b, regels, verwacht):
    crlf = b"\r\n" in b
    t = b.decode("utf-8").replace("\r\n", "\n")
    for oud, nieuw in regels:
        if t.count(oud) != 1:
            sys.exit(f"FOUT: {t.count(oud)} keer gevonden: {oud[:50]!r}")
        t = t.replace(oud, nieuw)
    uit = t.replace("\n", "\r\n" if crlf else "\n").encode("utf-8")
    if not h(uit).startswith(verwacht):
        sys.exit(f"FOUT: README is niet de gekeurde: {h(uit)[:16]} in plaats van {verwacht}")
    return uit


def main():
    bron, uit = sys.argv[1], sys.argv[2]
    os.makedirs(uit, exist_ok=True)
    for naam, verwacht in ZIPS.items():
        regels = ELLEBOOG + ([] if "print_kit" in naam else ROK)
        with zipfile.ZipFile(os.path.join(bron, naam)) as a, zipfile.ZipFile(os.path.join(uit, naam), "w") as b:
            for i in a.infolist():
                d = a.read(i)
                b.writestr(i, wissel(d, regels, verwacht) if i.filename == "README.txt" else d, compress_type=i.compress_type)
        with zipfile.ZipFile(os.path.join(bron, naam)) as a, zipfile.ZipFile(os.path.join(uit, naam)) as b:
            if b.testzip() or a.namelist() != b.namelist():
                sys.exit(f"FOUT: {naam} heeft andere bestanden")
            anders = [n for n in a.namelist() if h(a.read(n)) != h(b.read(n))]
            if anders != ["README.txt"]:
                sys.exit(f"FOUT: {naam} verschilt in {anders}")
        print("OK", naam)
    d = open(os.path.join(bron, LOS), "rb").read()
    open(os.path.join(uit, LOS), "wb").write(wissel(d, ELLEBOOG + ROK, "c0df61ade565bc3c"))
    print("OK", LOS)


if __name__ == "__main__":
    main()
