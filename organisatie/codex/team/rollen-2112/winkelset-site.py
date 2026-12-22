"""Zet de nieuwe winkelbeelden in een losse sitemap voor dortus.com (V5, 22 dec 2026, 14:45). Zet niets live, commit niet.
De patch heeft twee delen, die los van elkaar kunnen:
  robot  winkelset-site-robot.patch: deelbeeld, taalpagina's en makerspakket. Kan vandaag.
  g      winkelset-site-g.patch: het grote VRoid-beeld met bijschriften. Pas als het verslag van G er is; anders weglaten.
python winkelset-site.py klaar <sitemap> <map met beelden> --deel robot
python winkelset-site.py klaar <sitemap> <map met beelden> --deel g --n 8      8 = gewrichten die Pro bij G plaatste, uit het verslag
python winkelset-site.py controle <sitemap> --deel robot|g                     uitgang 0 = mag naar de keurder
"klaar" past de patch toe, zet de beelden erin en controleert. De sitemap maak je met: git worktree add --detach <map> origin/main"""
import io, os, re, subprocess, sys, zipfile
from PIL import Image
C = "click-joints/creators/"
# doel op de site: (bestand uit de reeks, breed, hoog). Namen volgen opmaak.py: <beeld>-<taal>-<formaat>.jpg
A = {"click-joints/og-droom-1200.jpg": ("1-en-1200x630.jpg", 1200, 630),
     C + "click-joints-en-9x16.jpg": ("1-en-1080x1920.jpg", 1080, 1920), C + "click-joints-en-1x1.jpg": ("1-en-1200x1200.jpg", 1200, 1200),
     C + "click-joints-en-16x9.jpg": ("1-en-1920x1080.jpg", 1920, 1080), C + "click-joints-ja-9x16.jpg": ("1-ja-1080x1920.jpg", 1080, 1920),
     C + "click-joints-ja-1x1.jpg": ("1-ja-1200x1200.jpg", 1200, 1200), C + "click-joints-ja-16x9.jpg": ("1-ja-1920x1080.jpg", 1920, 1080)}
G = {"click-joints/media/results/vroid-pose.jpg": ("3-en-800x1000.jpg", 800, 1000)}
HIER = os.path.dirname(os.path.abspath(__file__))
def git(site, *a): return subprocess.run(["git", "-C", site, *a], capture_output=True).stdout.decode("utf8", "replace")


ZIP, PAG = C + "click-joints-creator-images.zip", C + "index.html"


def schrijf(site, doel, im):
    b = io.BytesIO(); im.save(b, "JPEG", quality=88, optimize=True, progressive=True)
    open(os.path.join(site, doel), "wb").write(b.getvalue()); return len(b.getvalue())


def zip_en_maat(site):
    namen = sorted(d for d in A if d.startswith(C))
    with zipfile.ZipFile(os.path.join(site, ZIP), "w", zipfile.ZIP_DEFLATED) as z:
        for d in namen: z.write(os.path.join(site, d), os.path.basename(d))
    mb = f"{os.path.getsize(os.path.join(site, ZIP)) / 1e6:.1f}"
    p = os.path.join(site, PAG); t = open(p, "rb").read()
    t2, n = re.subn(rb"Download all six \(ZIP, [\d.]+ MB\)", f"Download all six (ZIP, {mb} MB)".encode(), t)
    if n != 1: sys.exit("FOUT: regel met de zipgrootte niet gevonden")
    open(p, "wb").write(t2); print("zip", mb, "MB")


def controle(site, deel):
    fout, sets = [], A if deel == "robot" else G
    for d, (_, w, h) in sets.items():
        p = os.path.join(site, d); b = open(p, "rb").read(); im = Image.open(io.BytesIO(b))
        if im.size != (w, h): fout.append(f"{d}: {im.size}, moet {(w, h)}")
        if len(b) > 450_000: fout.append(f"{d}: {len(b) // 1000} kB, te zwaar")
        if not git(site, "diff", "--name-only", "HEAD", "--", d).strip(): fout.append(f"{d}: nog het oude beeld")
    df = git(site, "diff", "HEAD", "--", "*.html", "*.js", "*.css")
    if [r for r in df.splitlines() if r[:1] in "+-" and re.search(r"sale-xmas|sale-2212|XMAS30", r)]: fout.append("kerstregels geraakt")
    if re.search(r"^\+.*\[n\]", df, re.M): fout.append("[n] is nog niet ingevuld: hoeveel gewrichten kreeg G?")
    if deel == "robot": leeg = git(site, "grep", "-nE", r'og-droom-1200\.jpg"|Your avatar\. In your hand\. Click Joints Pro|rendered in Blender on a desk', "--", "*.html")
    else:  # alleen de regels bij het grote VRoid-beeld; "Sample D" bij de losse delen op /avatar/ klopt en blijft
        regels = git(site, "grep", "-n", "vroid-pose.jpg", "--", "*.html") + git(site, "grep", "-n", "Render", "--", "click-joints/merch/index.html", "click-joints/vroid/index.html")
        leeg = "\n".join(r[:300] for r in regels.splitlines() if re.search(r"cutting mat|hands on hips|hands posed|on its hips|Sample D ·", r.split("figcaption>", 1)[0] + r.split("vroid-pose.jpg", 1)[-1]))
    if leeg: fout.append("oude tekst staat er nog:\n" + leeg[:700])
    if deel == "g" and "not the one in the free kit" not in df: fout.append("avatar/vroid-figure zegt niet dat dit een ander figuur is dan de gratis kit")
    if deel == "robot" and git(site, "diff", "--name-only", "HEAD", "--", *G).strip() == "" and "?v=2212" not in df: fout.append("patch met teksten is niet toegepast")
    print("\n".join("FOUT " + f for f in fout) or f"GOED: deel {deel} is klaar voor de keurder"); return 1 if fout else 0


def main():
    if len(sys.argv) < 3 or "--deel" not in sys.argv: sys.exit(__doc__)
    waarde = lambda n: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else None
    doe, site, deel = sys.argv[1], sys.argv[2], waarde("--deel")
    if doe not in ("klaar", "controle") or deel not in ("robot", "g"): sys.exit(__doc__)
    if doe == "klaar":
        bron, sets, n = sys.argv[3], A if deel == "robot" else G, waarde("--n")
        if deel == "g" and not (n and n.isdigit() and 1 <= int(n) <= 9): sys.exit("FOUT: geef --n, het aantal gewrichten uit het verslag van G")
        beelden = {}
        for d, (f, w, h) in sets.items():
            p = os.path.join(bron, f)
            if not os.path.exists(p): sys.exit("FOUT: niets gewijzigd, beeld ontbreekt: " + f)
            beelden[d] = Image.open(p).convert("RGB")
            if beelden[d].size != (w, h): sys.exit(f"FOUT: niets gewijzigd, {f} is {beelden[d].size}, moet {(w, h)}")
        patch = f"{HIER}/winkelset-site-{deel}.patch"
        if {"robot": "og-droom-1200.jpg?v=2212", "g": "not the one in the free kit"}[deel] not in git(site, "diff", "HEAD"):  # anders staat de tekst er al in
            if subprocess.run(["git", "-C", site, "apply", patch]).returncode: sys.exit("FOUT: patch past niet, niets gewijzigd")
        for d, im in beelden.items(): print(d, schrijf(site, d, im) // 1000, "kB")
        if deel == "robot": zip_en_maat(site)
        else:
            for f in ("click-joints/merch/index.html", "ja/click-joints/merch/index.html"):
                p = os.path.join(site, f); t = open(p, "rb").read(); open(p, "wb").write(t.replace(b"[n]", n.encode()))
    sys.exit(controle(site, deel))


main()
