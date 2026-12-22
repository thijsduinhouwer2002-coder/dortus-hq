"""Zet de nieuwe winkelbeelden in de losse sitemap voor dortus.com (V5, 22 dec 2026). Zet niets live, commit niet.
python winkelset-site.py plekhouders <sitemap>            grijze vlakken met de tekst PLACEHOLDER, in de juiste maat
python winkelset-site.py vul <sitemap> <map met beelden> [--set-b]
python winkelset-site.py controle <sitemap> [--set-b]     uitgang 0 = mag naar de keurder, 1 = nog niet
De tekst (alt-teksten, og:image) zit in winkelset-site.patch: git -C <sitemap> apply winkelset-site.patch."""
import io, os, re, subprocess, sys, zipfile
from PIL import Image, ImageDraw, ImageFont
MERK = b"DORTUS-PLAATSHOUDER"
C = "click-joints/creators/"
# doel op de site: (bestand uit de reeks, breed, hoog). Namen volgen opmaak.py: <beeld>-<taal>-<formaat>.jpg
A = {"click-joints/og-droom-1200.jpg": ("1-en-1200x630.jpg", 1200, 630),
     "click-joints/media/results/vroid-pose.jpg": ("3-en-800x1000.jpg", 800, 1000),
     C + "click-joints-en-9x16.jpg": ("1-en-1080x1920.jpg", 1080, 1920), C + "click-joints-en-1x1.jpg": ("1-en-1200x1200.jpg", 1200, 1200),
     C + "click-joints-en-16x9.jpg": ("1-en-1920x1080.jpg", 1920, 1080), C + "click-joints-ja-9x16.jpg": ("1-ja-1080x1920.jpg", 1080, 1920),
     C + "click-joints-ja-1x1.jpg": ("1-ja-1200x1200.jpg", 1200, 1200), C + "click-joints-ja-16x9.jpg": ("1-ja-1920x1080.jpg", 1920, 1080)}
# set B: staan naast vroid-pose.jpg op dezelfde pagina's, dus het liefst op dezelfde dag
B = {"click-joints/media/results/vroid-front.jpg": ("d-dicht-en-800x1000.jpg", 800, 1000),
     "click-joints/media/results/vroid-exploded.jpg": ("d-open-en-800x1000.jpg", 800, 1000),
     "click-joints/media/results/vroid-joints.jpg": ("d-knie-en-800x1000.jpg", 800, 1000)}
ZIP, PAG = C + "click-joints-creator-images.zip", C + "index.html"


def schrijf(site, doel, im, plek=False):
    b = io.BytesIO(); im.save(b, "JPEG", quality=88, optimize=True, progressive=True, **({"comment": MERK} if plek else {}))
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


def controle(site, sets):
    fout = []
    for d, (_, w, h) in sets.items():
        p = os.path.join(site, d); b = open(p, "rb").read(); im = Image.open(io.BytesIO(b))
        if im.size != (w, h): fout.append(f"{d}: {im.size}, moet {(w, h)}")
        if MERK in b: fout.append(f"{d}: nog een plekhouder")
        if len(b) > 450_000: fout.append(f"{d}: {len(b) // 1000} kB, te zwaar")
        if not subprocess.run(["git", "-C", site, "diff", "--name-only", "HEAD", "--", d], capture_output=True, text=True).stdout.strip(): fout.append(f"{d}: nog het oude beeld")
    df = subprocess.run(["git", "-C", site, "diff", "HEAD", "--", "*.html", "*.js", "*.css"], capture_output=True).stdout.decode("utf8", "replace")
    if [r for r in df.splitlines() if r[:1] in "+-" and re.search(r"sale-xmas|sale-2212|XMAS30", r)]: fout.append("kerstregels geraakt")
    if "og-droom-1200.jpg?v=2212" not in df: fout.append("patch met teksten is niet toegepast")
    leeg = subprocess.run(["git", "-C", site, "grep", "-nE", r"og-droom-1200\.jpg\"|cutting mat\.|hands on hips"], capture_output=True, text=True).stdout
    if leeg: fout.append("oude tekst staat er nog:\n" + leeg[:600])
    print("\n".join("FOUT " + f for f in fout) or "GOED: klaar voor de keurder"); return 1 if fout else 0


def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    doe, site = sys.argv[1:3]; sets = dict(A, **(B if "--set-b" in sys.argv else {}))
    if doe == "plekhouders":
        for d, (n, w, h) in sets.items():
            im = Image.new("RGB", (w, h), (17, 25, 36)); t = ImageDraw.Draw(im); f = ImageFont.load_default(max(22, w // 22))
            t.multiline_text((w / 2, h / 2), f"PLACEHOLDER\n{w} x {h}\n{n}", fill=(255, 176, 32), font=f, anchor="mm", align="center"); schrijf(site, d, im, True)
        zip_en_maat(site)
    elif doe == "vul":
        bron = sys.argv[3]; mist = [n for n, _, _ in sets.values() if not os.path.exists(os.path.join(bron, n))]
        if mist: sys.exit("FOUT: niets gewijzigd, deze beelden ontbreken: " + ", ".join(mist))
        for d, (n, w, h) in sets.items():
            im = Image.open(os.path.join(bron, n)).convert("RGB")
            if im.size != (w, h): sys.exit(f"FOUT: {n} is {im.size}, moet {(w, h)}")
            print(d, schrijf(site, d, im) // 1000, "kB")
        zip_en_maat(site)
    elif doe != "controle": sys.exit(__doc__)
    if doe != "plekhouders": sys.exit(controle(site, sets))


main()
