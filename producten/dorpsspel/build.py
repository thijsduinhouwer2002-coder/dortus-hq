"""Maakt een los html-bestand: python3 build.py uit.html [nl]. Met nl erachter begint het spel in het Nederlands (de oude proeven lezen Nederlandse tekst)."""
import base64, pathlib, re, subprocess, sys
hier = pathlib.Path(__file__).parent
proef, hoed, vrijer, opendag = "proef" in sys.argv, "hoed" in sys.argv, "vrijer" in sys.argv, "open" in sys.argv; sys.argv = [a for a in sys.argv if a not in ("proef", "hoed", "vrijer", "open")]
delen = {p.name: p for p in (hier / "src").glob("*.js")}
if proef:   # de gratis proef: alleen dag 1 en 2, in het Engels. De latere dagen zitten niet in het bestand. Met hoed erbij: versie B, met de pet op dag 1
    for naam in (hier / "proef/WEGLATEN.txt").read_text().split(): del delen[naam]
    delen.update({p.name: p for p in (hier / "proef").glob("*.js") if hoed or p.name != "66-pet.js"})
    if vrijer: delen.update({p.name: p for p in (hier / "proef/vrijer").glob("*.js")})   # versie C: de vrijere dag 1, met de pet waar je zelf voor gaat zitten
    if opendag: delen.update({p.name: p for p in (hier / "proef/open").glob("*.js")})   # versie D (altijd samen met vrijer): dag 1 helemaal vrij, met het boekje per persoon
code = "\n".join(delen[n].read_text(encoding="utf-8") for n in sorted(delen))
if proef:
    def ruil(oud, nieuw):
        global code
        assert code.count(oud) == 1, f"{oud} staat er {code.count(oud)} keer"
        code = code.replace(oud, nieuw)
    ruil("new URLSearchParams(location.search).get('taal') || bewaard || 'en'", "'en'"); ruil("SLEUTEL = 'gloop-bewaring2', HERLAAD = 'gloop-herlaad'", f"SLEUTEL = 'slime-proef-{'d' if opendag else 'c' if vrijer else 'b' if hoed else 'a'}', HERLAAD = 'slime-herlaad'")
    code = re.sub(r"(D\.VOORAF = \{\n    w1: [^\n]*?),?\n.*?\n  const dicht", r"\1 };\n  const dicht", code, count=1, flags=re.S)
    code = "window.PROEFVERSIE = '%s';\n" % ("D" if opendag else "C" if vrijer else "B" if hoed else "A") + code.replace("const D = window.D = {};", "const D = window.D = { PROEFVERSIE: window.PROEFVERSIE };", 1)
    code = subprocess.run(["npx", "--yes", "esbuild@0.28.2", "--minify-whitespace", "--charset=utf8", "--loader=js"], input=code, capture_output=True, text=True, check=True).stdout   # zonder de uitleg van de makers erin
# Jersey 10 en 15, vrij te gebruiken (lettertype/OFL.txt)
letters = "".join("@font-face{font-family:J%d;src:url(data:font/woff2;base64,%s)}" % (n, base64.b64encode((hier / f"lettertype/Jersey{n}-Regular.woff2").read_bytes()).decode()) for n in (10, 15))
html = (hier / "src/index.html").read_text(encoding="utf-8").replace('lang="nl"', 'lang="en"' if proef else 'lang="nl"').replace("/*LETTERS*/", letters).replace("/*CODE*/", code)
for a in [a for a in sys.argv if a.startswith("intro")]: html = html.replace("D.SCENES = {};", f"D.ALLEENINTRO = 1; D.INTROVAN = {a[6:] or 0}; D.SCENES = {{}};", 1); sys.argv.remove(a)   # alleen de intro, daarna weer het beginscherm. intro=5: begin bij scene 5 (tellen vanaf 0)
if "dag2" in sys.argv: html = html.replace("D.SCENES = {};", "D.PROEFDAG2 = 1; D.SCENES = {};", 1); sys.argv.remove("dag2")   # proefversie met een knop "Start at day 2" op het beginscherm
if "dag3" in sys.argv: html = html.replace("D.SCENES = {};", "D.PROEFDAG3 = 1; D.SCENES = {};", 1); sys.argv.remove("dag3")   # hetzelfde voor dag 3
for d in ["19", "18", "17", "16", "15", "14", "13", "12", "11", "10", *"456789"]:
    if f"dag{d}" in sys.argv: html = html.replace("D.SCENES = {};", f"D.PROEFDAG{d} = 1; D.SCENES = {{}};", 1); sys.argv.remove(f"dag{d}")   # en voor de dagen erna
for a in [a for a in sys.argv if a.startswith("tot")]: html = html.replace("D.SCENES = {};", f"D.TOT = {int(a[3:])}; D.SCENES = {{}};", 1); sys.argv.remove(a)   # tot18: na die dag stopt het spel met de slotkaart, ook als de volgende dag half af al in de code zit
if len(sys.argv) > 2: html = html.replace("|| bewaard || 'en'", f"|| bewaard || '{sys.argv[2]}'")
pathlib.Path(sys.argv[1]).write_text(html, encoding="utf-8")
print("klaar", len(html))
