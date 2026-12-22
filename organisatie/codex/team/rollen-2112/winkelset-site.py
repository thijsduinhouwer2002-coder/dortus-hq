"""Zet de nieuwe winkelbeelden in een losse sitemap voor dortus.com (V5, 22 dec 2026, 15:35). Zet niets live, commit niet.
Eén patch: winkelset-site-g.patch. Deelbeeld en makersbeelden zijn 1e (hond, VRoid G, robot), het grote VRoid-beeld is 3 (VRoid G).
De losse robotpatch is vervallen (hoofdchat, 22 dec 15:22: 1e is overal het hoofdbeeld).
python winkelset-site.py klaar <sitemap> <map met beelden> [nog een map]   zoekt elk beeld in de mappen, in die volgorde
python winkelset-site.py controle <sitemap>                               uitgang 0 = mag naar de keurder
python winkelset-site.py kassa <sitemap>                                  alleen de koopknoppen: wanted=true, voorgekozen versie, belasting genoemd
python winkelset-site.py live <sitemap> [commit]                          na het pushen: is elk gewijzigd bestand op dortus.com precies dat van de commit?
"klaar" past de patch toe, zet de beelden erin en controleert. De sitemap maak je met: git worktree add --detach <map> origin/main"""
import io, os, re, subprocess, sys, zipfile
from PIL import Image
C = "click-joints/creators/"
# doel op de site: (bestand uit de reeks, breed, hoog). Namen volgen opmaak.py: <beeld>-<taal>-<formaat>.jpg
A = {"click-joints/og-droom-1200.jpg": ("1e-en-1200x630.jpg", 1200, 630),
     C + "click-joints-en-9x16.jpg": ("1e-en-1080x1920.jpg", 1080, 1920), C + "click-joints-en-1x1.jpg": ("1e-en-1200x1200.jpg", 1200, 1200),
     C + "click-joints-en-16x9.jpg": ("1e-en-1920x1080.jpg", 1920, 1080), C + "click-joints-ja-9x16.jpg": ("1e-ja-1080x1920.jpg", 1080, 1920),
     C + "click-joints-ja-1x1.jpg": ("1e-ja-1200x1200.jpg", 1200, 1200), C + "click-joints-ja-16x9.jpg": ("1e-ja-1920x1080.jpg", 1920, 1080)}
A["click-joints/media/results/vroid-pose.jpg"] = ("3-en-800x1000.jpg", 800, 1000)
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


BELASTING = r"Prices exclude tax|Price excl\. tax|price excl\. tax|税抜|세금 별도|价格不含税|價格未含稅|hors taxes|sin impuestos|sem impostos|di luar pajak|zzgl\. MwSt"
GEEN_KNOP = {"click-joints/creators/index.html": "teksten voor affiliates", "click-joints/prints/index.html": "alleen de waarde van een prijs", "ja/click-joints/vroid/index.html": "koopknop is BOOTH in yen"}


def kassa(site):
    """Elke koopknop: geen wanted=true, versie voorgekozen. Elke pagina met de prijs van Pro of de bundel en een link naar Gumroad: belasting genoemd."""
    fout = []
    for n in git(site, "ls-files", "*.html", "*.js").split("\n"):
        if not n: continue
        t = open(os.path.join(site, n), encoding="utf8", errors="replace").read()
        if "wanted=true" in t: fout.append(f"{n}: wanted=true, die opent de kassa meteen")
        for u in re.findall(r"""https://duinhouwer8\.gumroad\.com/l/click-joints-pro(?![\w-])[^"'\s<>]*""", t):
            if "option=" not in u: fout.append(f"{n}: link naar Pro zonder voorgekozen versie: {u[:110]}")
        zicht = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", t, flags=re.S)
        if n.endswith(".html") and re.search(r"gumroad\.com/l/(click-joints-pro|pose-and-print)", t) and re.search(r"\$ ?(19|49|27)(?!\d)|(19|49|27) ?(\$|달러|美元)", zicht) and not re.search(BELASTING, zicht) and n not in GEEN_KNOP: fout.append(f"{n}: noemt een prijs, maar niet de belasting")
    return fout


def controle(site):
    fout = []
    for d, (_, w, h) in A.items():
        p = os.path.join(site, d); b = open(p, "rb").read(); im = Image.open(io.BytesIO(b))
        if im.size != (w, h): fout.append(f"{d}: {im.size}, moet {(w, h)}")
        if len(b) > 450_000: fout.append(f"{d}: {len(b) // 1000} kB, te zwaar")
        if len(b) < 25_000: fout.append(f"{d}: maar {len(b) // 1000} kB, dat lijkt een proefbeeld")
        if not git(site, "diff", "--name-only", "HEAD", "--", d).strip(): fout.append(f"{d}: nog het oude beeld")
    df = git(site, "diff", "HEAD", "--", "*.html", "*.js", "*.css")
    if [r for r in df.splitlines() if r[:1] in "+-" and re.search(r"sale-xmas|sale-2212|XMAS30", r)]: fout.append("kerstregels geraakt")
    if "?v=2212" not in df: fout.append("patch met teksten is niet toegepast")
    leeg = git(site, "grep", "-nE", r'og-droom-1200\.jpg"|Your avatar\. In your hand\. Click Joints Pro|rendered in Blender on a desk|a robot as printable parts|Our sample robot as printable|the same robot|\[n\] of 9|中\[n\]', "--", "*.html")
    # alleen de regels bij het grote VRoid-beeld; "Sample D" bij de losse delen op /avatar/ klopt en blijft
    regels = git(site, "grep", "-n", "vroid-pose.jpg", "--", "*.html") + git(site, "grep", "-n", "Render", "--", "click-joints/merch/index.html", "click-joints/vroid/index.html")
    leeg += "\n".join(r[:300] for r in regels.splitlines() if re.search(r"cutting mat|hands on hips|hands posed|on its hips|Sample D ·", r.split("figcaption>", 1)[0] + r.split("vroid-pose.jpg", 1)[-1]))
    if leeg: fout.append("oude tekst staat er nog:\n" + leeg[:700])
    if open(os.path.join(site, "click-bind/index.html"), encoding="utf8").read().count("Prices exclude tax.") != 2: fout.append("click-bind/: de belastingzin hoort bij $14.99 en bij de bundel")
    for f in ("yt/index.html", "tt/index.html"):  # hier komen kijkers van filmpjes binnen
        t = open(os.path.join(site, f), encoding="utf8").read()
        for z in ("click-joints-en-16x9.jpg?v=2212", "Works in Blender 4.2 or newer. We recommend 4.5 or newer", "/click-joints/pro-rig.jpg", "Colors, eyes and clothing patterns are painted on."):
            if t.count(z) != 1: fout.append(f"{f}: ontbreekt of dubbel: {z}")
        if re.search("a joint at every shoulder|at every elbow and knee|The end stop comes from your rig|stop where your rig stops", t): fout.append(f"{f}: oude belofte staat er nog")
    alts = re.findall(r'content="([^"]*Your character, made to pose[^"]*)"|alt="([^"]*Your character, made to pose[^"]*)"', "".join(open(os.path.join(site, f), encoding="utf8").read() for f in (PAG, "yt/index.html", "tt/index.html", "click-joints/index.html", "click-joints/gids/index.html", "avatar/vroid-figure/index.html")))
    for a in alts:
        if not "".join(a).endswith("Text: Your character, made to pose. Blender add-on."): fout.append("alt van 1e mist 'Blender add-on.': " + "".join(a)[:90])
    for f in ("avatar/index.html", "avatar/vroid-figure/index.html"):
        t = open(os.path.join(site, f), encoding="utf8").read()
        for z in ("This is the figure in the free kit", "Free kit (the one in school uniform)", "Not the free kit figure: another VRoid sample, 8 joints"):
            if t.count(z) != 1: fout.append(f"{f}: bijschrift ontbreekt: {z}")
    for f, z in (("click-joints/merch/index.html", "8 of 9 joints placed, the neck skipped"), ("ja/click-joints/merch/index.html", "9か所中8か所、首はスキップ"), ("click-joints/vroid/index.html", "8 of 9 joints, the neck skipped"), ("click-joints/index.html", "it placed 8 and skipped the neck"),
                 ("ko/avatar/index.html", "9곳 중 8곳"), ("zh-hans/avatar/index.html", "放好 8 个"), ("zh-hant/avatar/index.html", "放好 8 個")):
        if z not in open(os.path.join(site, f), encoding="utf8").read(): fout.append(f"{f}: het aantal van G ontbreekt")
    fout += kassa(site)
    print("\n".join("FOUT " + f for f in fout) or "GOED: klaar voor de keurder"); return 1 if fout else 0


def live(site, commit):
    """Vergelijkt met curl elk bestand uit de commit met dortus.com, byte voor byte. GitHub Pages heeft na een push meestal een paar minuten nodig."""
    namen = [n for n in git(site, "diff", "--name-only", f"{commit}~1", commit).split("\n") if n]; fout = []
    for n in namen:
        wil = subprocess.run(["git", "-C", site, "show", f"{commit}:{n}"], capture_output=True).stdout
        u = "https://dortus.com/" + re.sub(r"(^|/)index\.html$", r"\1", n) + "?controle=" + str(os.getpid())
        if subprocess.run(["curl", "-sSL", "-m", "60", u], capture_output=True).stdout == wil: print("ok  ", n)
        else: fout.append(n); print("FOUT", n, "is live nog niet gelijk")
    print(f"GOED: {len(namen)} bestanden live gelijk aan {commit}" if namen and not fout else f"NOG NIET: {len(fout)} van {len(namen)} anders"); return 0 if namen and not fout else 1


def main():
    a = sys.argv[1:]
    if not a or len(a) not in {"klaar": (3, 4), "controle": (2,), "kassa": (2,), "live": (2, 3)}.get(a[0], ()): sys.exit(__doc__)
    site = a[1]
    if a[0] == "kassa": f = kassa(site); print("\n".join("FOUT " + x for x in f) or "GOED"); sys.exit(1 if f else 0)
    if a[0] == "live": sys.exit(live(site, a[2] if len(a) > 2 else "HEAD"))
    if a[0] == "klaar":
        beelden = {}
        for d, (f, w, h) in A.items():
            p = next((q for q in (os.path.join(m, f) for m in a[2:]) if os.path.exists(q)), None)
            if not p: sys.exit("FOUT: niets gewijzigd, beeld ontbreekt: " + f)
            beelden[d] = Image.open(p).convert("RGB")
            if beelden[d].size != (w, h): sys.exit(f"FOUT: niets gewijzigd, {f} is {beelden[d].size}, moet {(w, h)}")
        if "og-droom-1200.jpg?v=2212" not in git(site, "diff", "HEAD"):  # anders staat de tekst er al in
            if subprocess.run(["git", "-C", site, "apply", f"{HIER}/winkelset-site-g.patch"]).returncode: sys.exit("FOUT: patch past niet, niets gewijzigd")
        for d, im in beelden.items(): print(d, schrijf(site, d, im) // 1000, "kB")
        zip_en_maat(site)
    sys.exit(controle(site))


main()
