"""Maakt een los html-bestand: python3 build.py uit.html [nl]. Met nl erachter begint het spel in het Nederlands (de oude proeven lezen Nederlandse tekst)."""
import base64, pathlib, sys
hier = pathlib.Path(__file__).parent
code = "\n".join(p.read_text(encoding="utf-8") for p in sorted((hier / "src").glob("*.js")))
# Jersey 10 en 15, vrij te gebruiken (lettertype/OFL.txt)
letters = "".join("@font-face{font-family:J%d;src:url(data:font/woff2;base64,%s)}" % (n, base64.b64encode((hier / f"lettertype/Jersey{n}-Regular.woff2").read_bytes()).decode()) for n in (10, 15))
html = (hier / "src/index.html").read_text(encoding="utf-8").replace("/*LETTERS*/", letters).replace("/*CODE*/", code)
for a in [a for a in sys.argv if a.startswith("intro")]: html = html.replace("D.SCENES = {};", f"D.ALLEENINTRO = 1; D.INTROVAN = {a[6:] or 0}; D.SCENES = {{}};", 1); sys.argv.remove(a)   # alleen de intro, daarna weer het beginscherm. intro=5: begin bij scene 5 (tellen vanaf 0)
if "dag2" in sys.argv: html = html.replace("D.SCENES = {};", "D.PROEFDAG2 = 1; D.SCENES = {};", 1); sys.argv.remove("dag2")   # proefversie met een knop "Start at day 2" op het beginscherm
if "dag3" in sys.argv: html = html.replace("D.SCENES = {};", "D.PROEFDAG3 = 1; D.SCENES = {};", 1); sys.argv.remove("dag3")   # hetzelfde voor dag 3
for d in ["12", "11", "10", *"456789"]:
    if f"dag{d}" in sys.argv: html = html.replace("D.SCENES = {};", f"D.PROEFDAG{d} = 1; D.SCENES = {{}};", 1); sys.argv.remove(f"dag{d}")   # en voor de dagen erna
if "hoed" in sys.argv: html = html.replace("D.SCENES = {};", "D.PROEFHOED = 1; D.SCENES = {};", 1); sys.argv.remove("hoed")   # proef: de pet van Otis op dag 1 (60-proefhoed.js)
if len(sys.argv) > 2: html = html.replace("|| bewaard || 'en'", f"|| bewaard || '{sys.argv[2]}'")
pathlib.Path(sys.argv[1]).write_text(html, encoding="utf-8")
print("klaar", len(html))
