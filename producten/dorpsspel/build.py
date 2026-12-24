"""Maakt een los html-bestand: python3 build.py uit.html"""
import pathlib, sys
src = pathlib.Path(__file__).parent / "src"
code = "\n".join(p.read_text(encoding="utf-8") for p in sorted(src.glob("*.js")))
html = (src / "index.html").read_text(encoding="utf-8").replace("/*CODE*/", code)
pathlib.Path(sys.argv[1]).write_text(html, encoding="utf-8")
print("klaar", len(html))
