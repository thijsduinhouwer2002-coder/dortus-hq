"""D73: zet de proefpagina in een kopie van de live site. Schrijft alleen in MAP, commit en pusht niets.
  python d73-site.py MAP [DAG]      DAG = lastmod in de sitemap, gewoon vandaag
Twee keer draaien mag. Komt de eigen-figuurcheck van E22 erbij: zet zijn stuk html in try/eigen-figuur.html en zijn
bestanden naast de rest in try/. Het stuk komt dan onder de robot, boven "Free or Pro?". Laad de check pas na een klik."""
import datetime
import os
import re
import shutil
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
MAP = sys.argv[1]
DAG = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
URL = "https://dortus.com/click-joints/try/"
KERST_EINDE = datetime.datetime(2026, 12, 27, 5, 59, tzinfo=datetime.timezone.utc)


def lees(naam):
    with open(os.path.join(MAP, naam), encoding="utf-8", newline="") as f:
        return f.read()


def schrijf(naam, t):
    with open(os.path.join(MAP, naam), "w", encoding="utf-8", newline="") as f:
        f.write(t)


def na(naam, anker, nieuw, kenmerk):
    """Zet `nieuw` achter `anker`. Staat het er al, dan niets. Is het anker weg of dubbel, dan stoppen."""
    t = lees(naam)
    if kenmerk in t:
        return print("stond er al:", naam)
    if t.count(anker) != 1:
        sys.exit(f"GESTOPT: {naam} is veranderd, dit staat er {t.count(anker)} keer: {anker[:90]}")
    eind = "\r\n" if "\r\n" in t else "\n"
    schrijf(naam, t.replace(anker, anker + nieuw.replace("\n", eind)))
    print("aangepast:", naam)


doel = os.path.join(MAP, "click-joints", "try")
os.makedirs(doel, exist_ok=True)
for f in os.listdir(os.path.join(HIER, "try")):
    if f != "eigen-figuur.html":
        shutil.copyfile(os.path.join(HIER, "try", f), os.path.join(doel, f))
stuk = os.path.join(HIER, "try", "eigen-figuur.html")
eigen = open(stuk, encoding="utf-8").read().rstrip() + "\n" if os.path.exists(stuk) else ""
t = lees("click-joints/try/index.html")
assert t.count("    <!-- EIGEN FIGUUR -->\n") == 1, "plek voor de eigen-figuurcheck ontbreekt"
t = t.replace("    <!-- EIGEN FIGUUR -->\n", eigen)
if datetime.datetime.now(datetime.timezone.utc) >= KERST_EINDE:
    t, n = re.subn(r'\n[^\n]*(?:class="note sale-xmas"|src="/sale-2212\.js")[^\n]*', "", t)
    assert n == 2, "kerstregels niet gevonden"
schrijf("click-joints/try/index.html", t)
print("pagina gezet:", doel)

na("click-joints/index.html", "Processing time cut",
   '<br /><a style="display:inline-block;padding:10px 0;color:var(--gold);font-weight:700;font-size:16px" href="/click-joints/try/" data-umami-event="naar-proef" '
   'data-umami-event-pagina="click-joints" data-umami-event-plek="film">Try it here: bend our sample robot</a>', 'href="/click-joints/try/"')
s = lees("sitemap.xml")
vrij = re.search(r"  <url><loc>https://dortus\.com/click-joints/free/</loc>.*?</url>", s)
if not vrij:
    sys.exit("GESTOPT: /click-joints/free/ staat niet meer in de sitemap")
na("sitemap.xml", vrij.group(0), f"\n  <url><loc>{URL}</loc><lastmod>{DAG}</lastmod></url>", URL)
s = lees("sitemap.xml")
schrijf("sitemap.xml", re.sub(r"(<loc>https://dortus\.com/click-joints/</loc><lastmod>)[\d-]+", rf"\g<1>{DAG}", s))
l = lees("llms.txt")
vrij = re.search(r"- \[First steps with the free Click Joints\][^\r\n]*", l)
if not vrij:
    sys.exit("GESTOPT: de regel over de gratis versie staat niet meer in llms.txt")
na("llms.txt", vrij.group(0), f"\n- [Bend a jointed robot in your browser]({URL}): a 3D preview of the joints Click Joints Pro made in our own sample robot. "
   "No Blender needed. Other characters may get fewer joints.", URL)
