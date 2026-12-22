"""Wissel van Gumroad Pro controleren (V5, 22 dec 2026, 15:40). Leest alleen, wijzigt niets.
Set volgens N4 (16:14): galerij 1e, 2, 4 (stil of GIF), 6 (stil), 7 en eventueel 3; in de tekst 2, 6, 5, 8.
python winkelset-controle-gumroad.py vooraf <map>   vóór de wissel: zijn alle beelden en teksten er en kloppen ze?
python winkelset-controle-gumroad.py tel            hoeveel covers staan openbaar, oud of nieuw
python winkelset-controle-gumroad.py live <map>     na de wissel: is de openbare pagina wat wij wilden? Beelden op maat en pixels, GIF's ook op duur
<map> is de bevroren map gumroad-def van bevries.py. Dan leest dit script de set en de tekst daaruit (lijst.json), dus opties zijn niet nodig.
Bij een gewone map: --zonder-3 (vijf covers), --vier gif (de herstelde GIF van 4 in plaats van het stilbeeld), zelfde namen als in bevries.py. Altijd: --na-actie (vanaf 27 dec, de
kortingsregel moet weg zijn). Uitgang 0 = goed."""
import hashlib, html, io, json, os, re, subprocess, sys
from PIL import Image, ImageChops, ImageStat
URL = "https://duinhouwer8.gumroad.com/l/click-joints-pro"
WINKELSET = os.path.abspath(__file__).replace("\\", "/").rsplit("/organisatie/", 1)[0] + "/ontwerp/winkelset"
NA = "--na-actie" in sys.argv
TEKST = "gumroad-klaar-met-vroid.html"
KLAAR = next((p for p in (f"{a}/{TEKST}" for a in sys.argv[2:]) if os.path.exists(p)), f"{WINKELSET}/teksten/{TEKST}")
VIER, DRIE = ("4-en-1920x1080.jpg", "4-1280x720.gif"), "3-en-1920x1080.jpg"
COVERS = ["1e-en-1920x1080.jpg", "2-1280x720.gif", VIER["--vier gif" in " ".join(sys.argv)], "6-en-1920x1080.jpg", "7-en-1920x1080.jpg"] + ([] if "--zonder-3" in sys.argv else [DRIE])
MAG = [["1e-en-1920x1080.jpg", "2-1280x720.gif", v, "6-en-1920x1080.jpg", "7-en-1920x1080.jpg", *d] for v in VIER for d in ([], [DRIE])]
IN_TEKST = ["2-1280x720.gif", "6-1280x720.gif", "5-1280x720.gif", "8-en-1920x1080.jpg"]
TEGEL = "tegel-pro-en-1200x1200.jpg"
OUD = {"xz5jtywf7tmv84q6r1xezr2ng3e8": "oud 1", "rq5d1z236rnha1cqjy97lg0y3wm9": "oud 2", "50p34o0capoiunfw6rmqk95t9lax": "oud 3", "9iyh5z8rmki196n6sc68plmnl1bk": "oud 4 BUREAU",
       "trwcjc5398tfv5qsf8bvur927vxf": "oud 5", "54cyfyks8dgnadpd37n8s7we64ld": "oud 6", "mxw5bp1ntmk6pwkggokv7w832ugs": "oud 7", "vpho9mknzclkjvrzreyru2933k6u": "oude tegel",
       "1ribjqst2unjlagnudc44h9e8vfn": "oud schermbeeld", "nji3027z48g4u1ct6wkvvbrvf6q8": "oud schermbeeld"}
NIET = ["CONCEPT", "BEELD", "HIER ", "ACTIE", "PLACEHOLDER", "On your desk. In your hand", "macOS",
        "Sped up.", "wooden doll"]  # de laatste twee keurde V1 af om 14:30
GRENS, GRENS_VAK = 2, 12  # pixelverschil van 255: gemiddeld en in het slechtste vakje
fout = []


def bevroren(map_):
    """Staat er een lijst.json van bevries.py in de map, dan telt die set. Zo kunnen de opties van de twee scripts nooit verschillen."""
    global COVERS
    p = f"{map_}/lijst.json"
    if not os.path.exists(p): return print("geen lijst.json, dus geen bevroren map. Set uit de opties:", ", ".join(COVERS))
    d = json.load(open(p, encoding="utf8")); COVERS = [x["bestand"] for x in d["delen"] if x["plek"].startswith("galerij")]
    print(f"bevroren set, gekeurd: {d['gekeurd']}. Galerij:", ", ".join(COVERS))
    if COVERS not in MAG: fout.append("deze galerij is niet wat N4 goedkeurde: 1e, 2, 4, 6, 7 en eventueel 3")
    for x in d["delen"]:
        q = f"{map_}/{x['bestand']}"
        if not os.path.exists(q) or sha(open(q, "rb").read()) != x["sha256"]: fout.append(f"{x['bestand']}: veranderd of weg sinds het bevriezen")


def curl(u, *x): return subprocess.run(["curl", "-sSL", "-m", "60", *x, u], capture_output=True).stdout
def naam(u): return u.split("?")[0].rstrip("/").split("/")[-1]
def kaal(t): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<!--.*?-->|<[^>]+>", " ", t, flags=re.S)))
def schoon(t): return re.sub(r"\s+", "", kaal(t).replace("’", "'").replace("“", '"').replace("”", '"'))
def sha(b): return hashlib.sha256(b).hexdigest()
def afstand(a, b):
    """Gemiddeld verschil per kleur, en het verschil in het slechtste van 32 x 18 vakjes (0 tot 255). Dat vakje vangt een klein ander woord,
    dat in het gemiddelde wegvalt: beeld 6 met de oude pil gaf gemiddeld 1,5 maar in een vakje 44. Gumroad zelf geeft 0,9 tot 1,2 en 5 (22 dec)."""
    v = ImageChops.difference(a.convert("RGB"), b.convert("RGB"))
    return sum(ImageStat.Stat(v).mean) / 3, v.convert("L").resize((32, 18), Image.BOX).getextrema()[1]
def beeldje(im, ms):  # het beeldje dat na ms milliseconden te zien is; Gumroad voegt gelijke beeldjes samen, dus tellen op nummer kan niet
    t = 0
    for i in range(im.n_frames):
        im.seek(i); t += im.info.get("duration", 0)
        if t > ms: break
    return im.convert("RGB")
def duur(im):
    t = 0
    for i in range(im.n_frames): im.seek(i); t += im.info.get("duration", 0)
    return t
def anders(b, p):
    """Leeg als het live beeld (bytes) hetzelfde is als bestand p, ook na het verkleinen van bestanden door Gumroad. Anders de reden."""
    if sha(b) == sha(open(p, "rb").read()): return ""
    try: x, y = Image.open(io.BytesIO(b)), Image.open(p); x.load()
    except Exception as e: return f"niet te lezen ({len(b)} bytes, {type(e).__name__})"
    if x.size != y.size: return f"maat {x.size}, moet {y.size}"
    momenten = [0]
    if getattr(y, "n_frames", 1) > 1:
        if getattr(x, "n_frames", 1) < 2: return "beweegt niet"
        dx, dy = duur(x), duur(y)
        if abs(dx - dy) > 50: return f"duurt {dx} ms, moet {dy}"
        momenten = [0, dy // 2]
    elif getattr(x, "n_frames", 1) > 1: return "is een GIF, moet stil zijn"
    for ms in momenten:
        gem, vak = afstand(beeldje(x, ms), beeldje(y, ms)) if len(momenten) > 1 else afstand(x, y)
        if gem > GRENS or vak > GRENS_VAK: return f"verschil gemiddeld {gem:.1f} (grens {GRENS}), slechtste vakje {vak} (grens {GRENS_VAK})" + (f", op {ms} ms" if ms else "")
    return ""
def tekstbestand():
    t = open(KLAAR, encoding="utf8").read()
    return re.sub(r"<!-- ACTIE START.*?ACTIE EINDE -->", "", t, flags=re.S) if NA else t
def in_tekst():  # beelden die het tekstbestand vraagt, in volgorde
    return re.findall(r"HIER BEELD \w+: ([\w-]+\.(?:jpg|gif))", tekstbestand())


def vooraf(map_):
    bevroren(map_)
    oud = []
    for f in dict.fromkeys(COVERS + in_tekst() + [TEGEL]):
        p = f"{map_}/{f}"
        if not os.path.exists(p): fout.append(f"beeld ontbreekt: {f}" + (" (staat in OPNIEUW)" if os.path.exists(f"{map_}/OPNIEUW/{f}") else "")); continue
        im = Image.open(p); maat = tuple(map(int, re.search(r"(\d+)x(\d+)", f).groups()))
        gif = f.endswith("gif")  # een GIF mag kleiner zijn dan zijn naam, als de verhouding klopt (zelfde regel als bevries.py)
        if im.size != maat and not (gif and im.width >= 800 and abs(im.width / im.height - maat[0] / maat[1]) < .02): fout.append(f"{f}: {im.size}, moet {maat}")
        if f.endswith("gif") and getattr(im, "n_frames", 1) < 10: fout.append(f"{f}: beweegt niet")
        if f.endswith("gif") and os.path.getsize(p) > 8_000_000: fout.append(f"{f}: {os.path.getsize(p) / 1e6:.1f} MB, hooguit 8")  # Gumroad zelf: 50 MB galerij, 10 MB tekst (V4)
        if os.path.getmtime(p) < os.path.getmtime(f"{WINKELSET}/reeks.json"): oud.append(f)
    r = {b["naam"]: b for b in json.load(open(f"{WINKELSET}/reeks.json", encoding="utf8"))["beelden"]}
    pil = lambda n: [x.get("pil") for x in r[n].get("panelen", [])]
    if oud: print("LET OP ouder dan reeks.json, of dat erg is zegt bevries.py:", ", ".join(oud))
    figuren = [x["render"] for x in r["1e"].get("panelen", [])]
    if figuren != ["paneel-hond", "paneel-vroid-d", "paneel-robot"] or not r["1e"].get("kop_onder"): fout.append(f"reeks: 1e heeft {figuren}, moet hond, VRoid G, robot met de kop eronder")
    if DRIE in COVERS and "8 joints" not in json.dumps(r["3"]): fout.append("reeks: 3 mist het onderschrift dat Pro hier 8 gewrichten plaatste en de nek oversloeg")
    if not any("lus-vroid-d" in d for d in r["2"]["gif"]["drietallen"]): fout.append("reeks: VRoid G zit niet in de lus van 2, terwijl het onderschrift haar noemt")
    if pil("7") != ["Before", "After"]: fout.append(f"reeks: 7 heeft {pil('7')}, moet Before en After")
    if sorted(map(str, pil("5"))) != ["Ball joint", "Hinge"]: fout.append(f"reeks: 5 heeft {pil('5')}, moet Hinge en Ball joint")
    if sorted(r["5"]["gif"].get("pillen", [])) != ["Ball joint", "Hinge"]: fout.append("reeks: de GIF van 5 mist de namen Hinge en Ball joint")
    k = kaal(re.sub(r"<!--.*?-->", "", tekstbestand(), flags=re.S))
    for z in NIET:
        if z in k: fout.append("tekstbestand: mag niet: " + z)
    if in_tekst() != IN_TEKST: fout.append(f"tekstbestand vraagt {', '.join(in_tekst())}; besluit is {', '.join(IN_TEKST)}")


def live(map_):
    j = json.loads(curl(URL + ".json")); p = j.get("product", j); covers = [c.get("original_url") or c.get("url") for c in p["covers"]]
    print(len(covers), "covers:", ", ".join(OUD.get(naam(u), "nieuw " + naam(u)[-6:]) for u in covers))
    if map_ is None: return
    bevroren(map_)
    mist = [f for f in COVERS + in_tekst() if not os.path.exists(f"{map_}/{f}")]
    if mist: fout.append("vergelijken kan niet, deze beelden staan niet in de map: " + ", ".join(dict.fromkeys(mist))); return
    tekst = p["description_html"]; beeld = [html.unescape(u) for u in re.findall(r'<img[^>]+src="([^"]+)"', tekst) if "ytimg" not in u]
    if len(covers) != len(COVERS): fout.append(f"{len(covers)} covers, moet {len(COVERS)}")
    for u in covers + beeld + [p.get("thumbnail_url") or ""]:
        if naam(u) in OUD: fout.append("staat er nog: " + OUD[naam(u)])
    def zelfde(lijst, wil, waar):
        for i, (u, f) in enumerate(zip(lijst, wil), 1):
            reden = anders(curl(html.unescape(u)), f"{map_}/{f}")
            if reden: fout.append(f"{waar} {i} is niet {f}: {reden}")
    zelfde(covers, COVERS, "cover"); wil = in_tekst()
    if len(beeld) != len(wil): fout.append(f"{len(beeld)} beelden in de tekst, moet {len(wil)}: {', '.join(wil)}")
    zelfde(beeld, wil, "beeld in de tekst")
    klaar, nu = tekstbestand(), schoon(tekst)
    for alinea in re.findall(r"<(?:p|li|h[1-4])>(.*?)</(?:p|li|h[1-4])>", klaar, flags=re.S):
        if schoon(alinea) not in nu: fout.append("alinea ontbreekt of wijkt af: " + re.sub(r"<[^>]+>", "", alinea)[:80])
    for u in re.findall(r'href="([^"]+)"', klaar):
        if html.unescape(u) not in html.unescape(tekst): fout.append("link ontbreekt: " + html.unescape(u))
    if "HIER VIDEO" in klaar and "Yte--ysR1ZI" not in tekst: fout.append("het YouTube-blok is weg")
    k = kaal(tekst)
    for z in NIET:
        if z in k: fout.append("mag niet: " + z)
    if "data:image" in tekst or "file://" in tekst: fout.append("beeld is niet geüpload maar meegeplakt")
    if ("30% off Personal and Studio" in k) == NA: fout.append("kortingsregel " + ("staat er nog" if NA else "ontbreekt"))
    if p["price_cents"] != 1900: fout.append(f"prijs {p['price_cents']}")
    pagina = html.unescape(curl(URL).decode("utf8", "replace"))
    if not NA and "XMAS30" not in pagina: fout.append("XMAS30 niet gezien op de pagina")
    for a in ("Personal", "Studio"):
        if a not in pagina: fout.append("keuze ontbreekt: " + a)


def main():
    a = [x for i, x in enumerate(sys.argv) if i and not x.startswith("--") and sys.argv[i - 1] != "--vier"]
    if not a or a[0] not in ("vooraf", "tel", "live") or (a[0] != "tel" and len(a) < 2): sys.exit(__doc__)
    vooraf(a[1]) if a[0] == "vooraf" else live(a[1] if a[0] == "live" else None)
    if a[0] != "tel": print("\n".join("FOUT " + f for f in fout) or "GOED")
    sys.exit(1 if fout else 0)


main()
