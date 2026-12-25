"""Maakt een los html-bestand: python3 build.py uit.html [nl]. Met nl erachter begint het spel in het Nederlands (de oude proeven lezen Nederlandse tekst)."""
import base64, pathlib, sys
hier = pathlib.Path(__file__).parent
code = "\n".join(p.read_text(encoding="utf-8") for p in sorted((hier / "src").glob("*.js")))
# Jersey 10 en 15, vrij te gebruiken (lettertype/OFL.txt)
letters = "".join("@font-face{font-family:J%d;src:url(data:font/woff2;base64,%s)}" % (n, base64.b64encode((hier / f"lettertype/Jersey{n}-Regular.woff2").read_bytes()).decode()) for n in (10, 15))
html = (hier / "src/index.html").read_text(encoding="utf-8").replace("/*LETTERS*/", letters).replace("/*CODE*/", code)
if "intro" in sys.argv: html = html.replace("D.SCENES = {};", "D.ALLEENINTRO = 1; D.SCENES = {};", 1); sys.argv.remove("intro")   # alleen de intro, daarna weer het beginscherm
if len(sys.argv) > 2: html = html.replace("|| bewaard || 'en'", f"|| bewaard || '{sys.argv[2]}'")
pathlib.Path(sys.argv[1]).write_text(html, encoding="utf-8")
print("klaar", len(html))
