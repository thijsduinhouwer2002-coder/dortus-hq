"""Interne kaart. python3 slicerkaart.py kit.zip CuraEngine definities > kaart.html
Cura 4.13 en profielen volgens toets_slicer.py. Alleen uitvoer van deze proef.
https://github.com/Ultimaker/CuraEngine/blob/4.13.0/src/gcodeExport.cpp
"""
import base64
import hashlib
import html
import io
from pathlib import Path
import sys
import tempfile
import zipfile

from PIL import Image, ImageDraw
from kitcheck import ZIP
from toets_slicer import meet


def doorsnede(pad, index):
    lijnen = []
    x = y = None
    e = 0
    laag = -1
    with pad.open() as bron:
        for regel in bron:
            if regel.startswith(";LAYER:"):
                laag = int(regel.split(":")[1])
                if laag > index:
                    break
            code = regel.partition(";")[0].split()
            if not code:
                continue
            if code[0] in ("M83", "G91"):
                raise ValueError("Relatieve beweging")
            if code[0] not in ("G0", "G1", "G92"):
                continue
            v = {s[0]: float(s[1:]) for s in code[1:] if s[0] in "XYE"}
            nx, ny, ne = v.get("X", x), v.get("Y", y), v.get("E", e)
            if laag == index and code[0] == "G1" and ne > e and (nx, ny) != (x, y):
                lijnen.append(((x, y), (nx, ny)))
            x, y, e = nx, ny, ne
    xs, ys = zip(*(punt for lijn in lijnen for punt in lijn))
    schaal = min(840 / (max(xs)-min(xs)), 480 / (max(ys)-min(ys)))
    mx, my = (max(xs)+min(xs))/2, (max(ys)+min(ys))/2
    beeld = Image.new("RGB", (900, 540), "#102d32")
    pen = ImageDraw.Draw(beeld)
    for lijn in lijnen:
        pen.line([(450+(x-mx)*schaal, 270-(y-my)*schaal) for x, y in lijn], "#92f3ce", 4)
    buf = io.BytesIO()
    beeld.resize((450, 270), Image.Resampling.LANCZOS).save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode()


def maak(zipnaam, engine, defs):
    if hashlib.sha256(zipnaam.read_bytes()).hexdigest() != ZIP:
        raise ValueError("Andere kit")
    kaarten, profiel = [], set()
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(zipnaam) as kit:
        uitvoer = Path(tmp) / "deel.gcode"
        for naam in sorted(kit.namelist()):
            if not naam.startswith("parts/Body_"):
                continue
            deel = Path(kit.extract(naam, tmp))
            n, _, meldingen, _, verwacht = meet(engine, defs, deel, uitvoer)
            if n != verwacht:
                raise ValueError(deel.name)
            label = deel.stem[5:].replace("_", " ").capitalize()
            fouten = set()
            for m in meldingen:
                if "Unrecognized data type in JSON setting" in m:
                    profiel.add(m.split()[-1])
                else:
                    fouten.add(m.removeprefix("[WARNING] "))
            waarschuwing = html.escape(" ".join(sorted(fouten)))
            i = n // 2
            foto = doorsnede(uitvoer, i)
            kaarten.append(f'<article><h2>{label}</h2><div><img alt="{label}, layer {i+1}" '
                           f'src="data:image/png;base64,{foto}">Layer {i+1} of {n}'
                           f'<strong>{waarschuwing}</strong></div></article>')
            print(deel.name, n, waarschuwing, file=sys.stderr, flush=True)
    if len(kaarten) != 10:
        raise ValueError("Onvolledige referentie")
    return PAGINA.replace("@delen", "".join(kaarten)).replace("@velden", html.escape(", ".join(sorted(profiel))))


PAGINA = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sample D · Slice preview</title>
<style>
body{background:#f5f3ea;color:#102d32;font:16px/1.5 system-ui;margin:4% auto;width:92%;max-width:1100px}
h1{font-size:clamp(30px,5vw,52px);letter-spacing:-.05em;line-height:1.1;margin:16px 0}
header{letter-spacing:.1em;font-size:13px;font-weight:bold}
section{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:18px 0}
article{background:#102d32;color:white;border-radius:14px;padding:12px;font-size:14px}
h2{font-size:16px;margin:0}img{display:block;width:100%}
strong{display:block;color:#ffcc8a}button{background:#006250;color:white;font:inherit;font-weight:bold;border:none;padding:12px;border-radius:8px}
nav{background:#ffe5ba;color:#522b0a;padding:12px 16px;border-radius:12px}
nav a{display:inline-block;color:inherit;padding:8px 10px 8px 0;font-weight:600}
article:target{outline:4px solid #b44712;outline-offset:2px}
small{overflow-wrap:anywhere}p{max-width:78ch}
.missing article:first-child{background:#8f3824}
.missing article:first-child div{display:none}
.missing article:first-child:after{content:"Missing · Body_head.stl";overflow-wrap:anywhere}
@media(max-width:850px){section{grid-template-columns:repeat(2,1fr)}}
</style>
<header>DORTUS / CLICK JOINTS PRO · INTERNAL PREVIEW</header>
<h1 aria-live="polite">10 of 10 sample parts sliced</h1>
<nav hidden aria-label="Slicer warnings"></nav>
<p>AvatarSample_D · 30 cm body. The kit lists nine joints across ten files. Each panel shows one middle layer of actual extrusion paths, scaled separately. Layer numbers start at one.</p>
<button type="button">Simulate a missing head</button>
<p id="info">Check the orange warnings before printing. A layer count alone cannot verify fit or print quality.</p>
<section>@delen</section>
<p><b>Check the full preview.</b> Inspect any overlapping faces across the layers in your own slicer. Run the fit tests before printing the figure.</p>
<small>CuraEngine 4.13.0 · Generic profile · 0.20 mm layers · No supports or adhesion · Each file sliced separately.
Unrecognized profile fields: @velden. Printer clearance unverified. No physical test.</small>
<script>
// https://www.w3.org/WAI/WCAG22/Techniques/general/G124
const nav=document.querySelector('nav');
const flagged=[...document.querySelectorAll('article')].filter(card=>card.querySelector('strong').textContent.trim());
if(flagged.length){
 nav.hidden=false;
 const summary=document.createElement('b');
 summary.textContent=flagged.length===1?'1 part has a slicer warning':flagged.length+' parts have slicer warnings';
 nav.append(summary,document.createElement('br'));
 flagged.forEach((card,i)=>{
   card.id='warning-'+i;
   card.tabIndex=-1;
   const link=document.createElement('a');
   link.href='#'+card.id;
   link.textContent=card.querySelector('h2').textContent;
   nav.append(link);
 });
}
document.querySelector('button').onclick=function(){
 const missing=document.body.classList.toggle('missing');
 document.querySelector('h1').textContent=missing?'Simulation · 9 of 10 parts shown':'10 of 10 sample parts sliced';
 this.textContent=missing?'Restore all ten parts':'Simulate a missing head';
 document.querySelector('#info').textContent=missing?'The head is hidden for this example. Check the first card. Restore Body_head.stl from the kit if it is absent in your slicer.':'Check the orange warnings before printing. A layer count alone cannot verify fit or print quality.';
};
</script></html>"""

if __name__ == "__main__":
    print(maak(*map(Path, sys.argv[1:])))
