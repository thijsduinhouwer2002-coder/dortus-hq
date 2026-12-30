"""Maakt een los html-bestand: python3 build.py uit.html [nl]. Met nl erachter begint het spel in het Nederlands (de oude proeven lezen Nederlandse tekst)."""
import base64, pathlib, re, subprocess, sys
hier = pathlib.Path(__file__).parent
proef, hoed, vrijer, opendag = "proef" in sys.argv, "hoed" in sys.argv, "vrijer" in sys.argv, "open" in sys.argv; sys.argv = [a for a in sys.argv if a not in ("proef", "hoed", "vrijer", "open")]
delen = {p.name: p for p in (hier / "src").glob("*.js")}
if proef:   # de gratis proef: alleen dag 1 en 2, in het Engels. De latere dagen zitten niet in het bestand. Met hoed erbij: versie B, met de pet op dag 1
    for naam in (hier / "proef/WEGLATEN.txt").read_text().split(): del delen[naam]
    delen.update({p.name: p for p in (hier / "proef").glob("*.js") if hoed or p.name != "66-pet.js"})
    if vrijer: delen.update({p.name: p for p in (hier / "proef/vrijer").glob("*.js")})   # versie C: de vrijere dag 1, met de pet waar je zelf voor gaat zitten
    if opendag:   # versie D (altijd samen met vrijer): dag 1 tot en met 3 helemaal vrij, met het dagboek
        delen.update({n: hier / "src" / n for n in ("39-werkdagen9-en.js", "48-v3-beeld.js", "48-v3-dag.js", "39-werkdagen9c-en.js", "50-luik.js", "50-v4-beeld.js", "50-v4-dag.js", "39-werkdagen9d-en.js", "50-v5-beeld.js", "50-v5-volg.js", "50-v5-dag.js", "39-werkdagen9e-en.js", "39-nacht-03.js", "46-dag-5.js", "46-nacht-3.js", "50-v6-beeld.js", "50-v6-dag.js", "53-schoenen.js", "54-tafels.js", "39-werkdagen9f-en.js", "57-verstoppen.js", "57-grotbeeld.js", "58-v7-beeld.js", "58-v7-balk.js", "58-v7-dag.js", "39-werkdagen9g-en.js", "39-spul-dag8.js", "55-schaduwen.js", "56-kijker.js", "56-k-overdag.js", "57-wiek.js", "59-v8-beeld.js", "59-v8-dag.js", "19-spul-dag9.js", "39-werkdagen9h-en.js", "48-dag-8.js", "59-smeden.js", "59-v9-bank.js", "59-v9-beeld.js", "59-v9-dag.js", "39-nacht-05.js", "39-werkdagen9i-en.js", "49-dag-9.js", "49-nacht-5.js", "54-kraaien.js", "58-w10-prent.js", "58-w10-scherm.js", "59-dakhok.js", "59-kist.js", "59-w10-dag.js", "39-werkdagen9j-en.js", "51-dag-10.js", "59-kolen.js", "59-w11-dag.js", "39-werkdagen9k-en.js", "39-nacht-06.js", "39-spul-dag11.js", "51-dag-11.js", "51-nacht-6.js", "56-droom.js", "58-dag-11-beeld.js", "59-w12-dag.js", "39-werkdagen9l-en.js", "39-spul-dag12.js", "51-dag-12.js", "51-dag-12-beeld.js", "59-glijbaan.js", "59-w13-dag.js", "39-werkdagen9m-en.js", "39-nacht-07.js", "53-dag-13.js", "59-peddelen.js", "59-w14-0basis.js", "59-w14-dag.js", "39-werkdagen9n-en.js", "53-nacht-7.js", "53-dag-14.js", "58-mist.js", "59-ketsen.js", "59-w15-dag.js", "39-werkdagen9p-en.js", "39-nacht-08.js", "39-spul-dag15.js", "55-dag-15.js", "55-dag-16.js", "55-nacht-8.js", "59-rekken.js", "59-ploeg.js", "59-w16-dag.js", "39-werkdagen9q-en.js", "59-trapstenen.js", "59-w17-dag.js", "39-nacht-09.js", "39-werkdagen9r-en.js", "57-dag-17.js", "57-nacht-9.js", "59-dokter.js", "59-rook.js", "59-w18-dag.js", "39-werkdagen9s-en.js", "57-dag-18.js", "59-vlieger.js", "59-w19-dag.js", "39-spul-dag19.js", "39-werkdagen9t-en.js", "58-dag-19.js", "58-nacht-10.js", "59-bel.js", "59-dictee.js", "59-w20-dag.js", "39-werkdagen9u-en.js", "59-w21-dag.js", "39-werkdagen9v-en.js", "59-lichtpad.js", "59-w22-dag.js", "39-werkdagen9w-en.js", "59-n11-water.js", "59-w23-dag.js", "39-werkdagen9x-en.js", "59-w23-kaarsen.js", "59-w24-dag.js", "39-werkdagen9y-en.js", "59-w24-dragen.js", "59-w25-dag.js", "39-werkdagen9z-en.js", "59-w26-dag.js", "39-werkdagen9za-en.js", "59-w26-stembus.js", "59-w27-dag.js", "39-werkdagen9zb-en.js", "59-w27-doek.js", "59-w28-dag.js", "39-werkdagen9zc-en.js", "59-w28-laden.js", "59-w29-dag.js", "39-werkdagen9zd-en.js", "59-w29-bos.js", "59-w30-dag.js", "39-werkdagen9ze-en.js", "59-w31-0feest.js", "59-w31-dag.js")})   # dag 3 tot en met 20 zitten alleen hier in de proef
        delen.update({p.name: p for p in (hier / "proef/open").glob("*.js")})
code = "\n".join(delen[n].read_text(encoding="utf-8") for n in sorted(delen))
if proef:
    def ruil(oud, nieuw):
        global code
        assert code.count(oud) == 1, f"{oud} staat er {code.count(oud)} keer"
        code = code.replace(oud, nieuw)
    ruil("new URLSearchParams(location.search).get('taal') || bewaard || 'en'", "'en'"); ruil("SLEUTEL = 'gloop-bewaring2', HERLAAD = 'gloop-herlaad'", f"SLEUTEL = 'slime-proef-{'d' if opendag else 'c' if vrijer else 'b' if hoed else 'a'}', HERLAAD = 'slime-herlaad'")
    code = re.sub(r"(D\.VOORAF = \{\n    w1: [^\n]*?),?\n.*?\n  const dicht", r"\1 };\n  const dicht", code, count=1, flags=re.S)
    code = "window.PROEFVERSIE = '%s';\n" % ("D v50" if opendag else "C" if vrijer else "B" if hoed else "A") + code.replace("const D = window.D = {};", "const D = window.D = { PROEFVERSIE: window.PROEFVERSIE };", 1)
    code = subprocess.run(["npx", "--yes", "esbuild@0.28.2", "--minify-whitespace", "--charset=utf8", "--loader=js"], input=code, capture_output=True, text=True, check=True).stdout   # zonder de uitleg van de makers erin
# Jersey 10 en 15, vrij te gebruiken (lettertype/OFL.txt)
letters = "".join("@font-face{font-family:J%d;src:url(data:font/woff2;base64,%s)}" % (n, base64.b64encode((hier / f"lettertype/Jersey{n}-Regular.woff2").read_bytes()).decode()) for n in (10, 15))
html = (hier / "src/index.html").read_text(encoding="utf-8").replace('lang="nl"', 'lang="en"' if proef else 'lang="nl"').replace("/*LETTERS*/", letters).replace("/*CODE*/", code)
def vooraf(zet):   # iets klaarzetten voor het spel begint. In de proef staan er geen spaties meer om de =
    uit, n = re.subn(r"D\.SCENES ?= ?\{\};", lambda m: zet + ";" + m.group(0), html, count=1)
    assert n == 1, "D.SCENES niet gevonden"
    return uit
for a in [a for a in sys.argv if a.startswith("intro")]: html = vooraf(f"D.ALLEENINTRO = 1; D.INTROVAN = {a[6:] or 0}"); sys.argv.remove(a)   # alleen de intro, daarna weer het beginscherm. intro=5: begin bij scene 5 (tellen vanaf 0)
if "dag2" in sys.argv: html = vooraf("D.PROEFDAG2 = 1"); sys.argv.remove("dag2")   # proefversie met een knop "Start at day 2" op het beginscherm
if "dag3" in sys.argv: html = vooraf("D.PROEFDAG3 = 1"); sys.argv.remove("dag3")   # hetzelfde voor dag 3
for d in ["31", "30", "29", "28", "27", "26", "25", "24", "23", "22", "21", "20", "19", "18", "17", "16", "15", "14", "13", "12", "11", "10", *"456789"]:
    if f"dag{d}" in sys.argv: html = vooraf(f"D.PROEFDAG{d} = 1"); sys.argv.remove(f"dag{d}")   # en voor de dagen erna
for a in [a for a in sys.argv if a.startswith("tot")]: html = vooraf(f"D.TOT = {int(a[3:])}"); sys.argv.remove(a)   # tot18: na die dag stopt het spel met de slotkaart, ook als de volgende dag half af al in de code zit
if len(sys.argv) > 2: html = html.replace("|| bewaard || 'en'", f"|| bewaard || '{sys.argv[2]}'")
pathlib.Path(sys.argv[1]).write_text(html, encoding="utf-8")
print("klaar", len(html))
