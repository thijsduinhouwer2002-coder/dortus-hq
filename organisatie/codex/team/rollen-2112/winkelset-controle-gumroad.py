"""Leest de openbare pagina van Gumroad Pro met curl en zegt of de wissel klopt (V5, 22 dec 2026). Wijzigt niets.
python winkelset-controle-gumroad.py tel                 alleen: hoeveel covers, in welke volgorde, oud of nieuw
python winkelset-controle-gumroad.py [map met beelden] [--aantal 8] [--na-actie]
Vergelijkt de tekst alinea voor alinea met ontwerp/winkelset/teksten/gumroad-klaar.html. Uitgang 0 = goed. --aantal 7 als beeld 6 er nog niet is. --na-actie vanaf 27 dec: de kortingsregel moet dan weg zijn."""
import hashlib, html, json, os, re, subprocess, sys
URL = "https://duinhouwer8.gumroad.com/l/click-joints-pro"
OUD = {"xz5jtywf7tmv84q6r1xezr2ng3e8": "oud 1", "rq5d1z236rnha1cqjy97lg0y3wm9": "oud 2", "50p34o0capoiunfw6rmqk95t9lax": "oud 3", "9iyh5z8rmki196n6sc68plmnl1bk": "oud 4 BUREAU",
       "trwcjc5398tfv5qsf8bvur927vxf": "oud 5", "54cyfyks8dgnadpd37n8s7we64ld": "oud 6", "mxw5bp1ntmk6pwkggokv7w832ugs": "oud 7", "vpho9mknzclkjvrzreyru2933k6u": "oude tegel",
       "1ribjqst2unjlagnudc44h9e8vfn": "oud schermbeeld", "nji3027z48g4u1ct6wkvvbrvf6q8": "oud schermbeeld"}
VOLGORDE = ["1-en-1920x1080.jpg", "2-1280x720.gif", "3-en-1920x1080.jpg", "4-1280x720.gif", "5-1280x720.gif", "6-1280x720.gif", "7-en-1920x1080.jpg", "8-en-1920x1080.jpg"]
KLAAR = os.path.abspath(__file__).replace("\\", "/").rsplit("/organisatie/", 1)[0] + "/ontwerp/winkelset/teksten/gumroad-klaar.html"  # de tekst die geplakt is
NIET = ["CONCEPT", "BEELD", "HIER ", "ACTIE", "PLACEHOLDER", "On your desk. In your hand", "data:image", "file://", "C:/", "macOS"]


def curl(u, *x): return subprocess.run(["curl", "-sSL", "-m", "60", *x, u], capture_output=True).stdout
def schoon(t): return re.sub(r"\s+", "", html.unescape(re.sub(r"<!--.*?-->|<[^>]+>", " ", t, flags=re.S)).replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"'))
def naam(u): return u.split("?")[0].rstrip("/").split("/")[-1]


j = json.loads(curl(URL + ".json")); p = j.get("product", j); covers = [c.get("original_url") or c.get("url") for c in p["covers"]]
print(len(covers), "covers:", ", ".join(OUD.get(naam(u), "nieuw " + naam(u)[-6:]) for u in covers))
if "tel" in sys.argv: sys.exit(0)
map_ = next((a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()), None)
n = int(sys.argv[sys.argv.index("--aantal") + 1]) if "--aantal" in sys.argv else 8
fout, tekst = [], p["description_html"]; kaal = re.sub(r"\s+", " ", html.unescape(re.sub(r"<!--.*?-->|<[^>]+>", " ", tekst, flags=re.S)))
if len(covers) != n: fout.append(f"{len(covers)} covers, moet {n}")
beeld = re.findall(r'<img[^>]+src="([^"]+)"', tekst)
for u in covers + beeld + [p.get("thumbnail_url") or ""]:
    if naam(u) in OUD: fout.append("staat er nog: " + OUD[naam(u)])
if map_:
    wil = [v for v in VOLGORDE if n == 8 or not v.startswith("6-")]
    for i, (u, v) in enumerate(zip(covers, wil), 1):
        a, b = curl(html.unescape(u)), open(f"{map_}/{v}", "rb").read()
        if hashlib.sha256(a).digest() != hashlib.sha256(b).digest(): fout.append(f"plek {i} is niet {v}")
for u in beeld:
    c = curl(html.unescape(u), "-o", "/dev/null" if sys.platform != "win32" else "NUL", "-w", "%{http_code}").decode()
    if c != "200": fout.append(f"beeld in de tekst geeft {c}: {u}")
print(len(beeld), "beelden in de tekst, plekken in het tekstbestand:", len(re.findall("HIER BEELD", open(KLAAR, encoding="utf8").read())))
klaar = open(KLAAR, encoding="utf8").read(); na = "--na-actie" in sys.argv
if na: klaar = re.sub(r"<!-- ACTIE START.*?ACTIE EINDE -->", "", klaar, flags=re.S)
live = schoon(tekst)
for alinea in re.findall(r"<(?:p|li|h[1-4])>(.*?)</(?:p|li|h[1-4])>", klaar, flags=re.S):
    if schoon(alinea) not in live: fout.append("alinea ontbreekt of wijkt af: " + re.sub(r"<[^>]+>", "", alinea)[:80])
for u in re.findall(r'href="([^"]+)"', klaar):
    if html.unescape(u) not in html.unescape(tekst): fout.append("link ontbreekt: " + html.unescape(u))
for z in NIET:
    if z in kaal or (z in ("data:image", "file://", "C:/") and z in tekst): fout.append("mag niet: " + z)
actie = "30% off Personal and Studio" in kaal
if actie == ("--na-actie" in sys.argv): fout.append("kortingsregel " + ("staat er nog" if actie else "ontbreekt"))
if p["price_cents"] != 1900: fout.append(f"prijs {p['price_cents']}")
pagina = html.unescape(curl(URL).decode("utf8", "replace"))
if "--na-actie" not in sys.argv and "XMAS30" not in pagina: fout.append("XMAS30 niet gezien op de pagina")
for a in ("Personal", "Studio"):
    if a not in pagina: fout.append("keuze ontbreekt: " + a)
print("\n".join("FOUT " + f for f in fout) or "GOED"); sys.exit(1 if fout else 0)
