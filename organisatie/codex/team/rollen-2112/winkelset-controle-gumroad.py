"""Wissel van Gumroad Pro controleren (V5, 22 dec 2026, 14:50). Leest alleen, wijzigt niets.
python winkelset-controle-gumroad.py vooraf <map met beelden>   vóór de wissel: zijn alle beelden en teksten er en kloppen ze?
python winkelset-controle-gumroad.py tel                        hoeveel covers staan openbaar, oud of nieuw
python winkelset-controle-gumroad.py live <map met beelden>     na de wissel: is de openbare pagina precies wat wij wilden?
Opties: --vroid (G is gekeurd, dus met beeld 3 en de tekst met VRoid), --zonder-6 (opname nog niet klaar),
        --na-actie (vanaf 27 dec: de kortingsregel moet weg zijn). Uitgang 0 = goed."""
import hashlib, html, json, os, re, subprocess, sys
from PIL import Image
URL = "https://duinhouwer8.gumroad.com/l/click-joints-pro"
WINKELSET = os.path.abspath(__file__).replace("\\", "/").rsplit("/organisatie/", 1)[0] + "/ontwerp/winkelset"
VROID, ZONDER6, NA = ("--vroid" in sys.argv, "--zonder-6" in sys.argv, "--na-actie" in sys.argv)
KLAAR = f"{WINKELSET}/teksten/gumroad-klaar{'-met-vroid' if VROID else ''}.html"
COVERS = ["1d-en-1920x1080.jpg", "2-1280x720.gif", "3-en-1920x1080.jpg", "4-1280x720.gif", "5-1280x720.gif", "6-1280x720.gif", "7-en-1920x1080.jpg", "8-en-1920x1080.jpg"]
COVERS = [c for c in COVERS if not (c[0] == "3" and not VROID) and not (c[0] == "6" and ZONDER6)]
TEGEL = "tegel-pro-en-1200x1200.jpg"
OUD = {"xz5jtywf7tmv84q6r1xezr2ng3e8": "oud 1", "rq5d1z236rnha1cqjy97lg0y3wm9": "oud 2", "50p34o0capoiunfw6rmqk95t9lax": "oud 3", "9iyh5z8rmki196n6sc68plmnl1bk": "oud 4 BUREAU",
       "trwcjc5398tfv5qsf8bvur927vxf": "oud 5", "54cyfyks8dgnadpd37n8s7we64ld": "oud 6", "mxw5bp1ntmk6pwkggokv7w832ugs": "oud 7", "vpho9mknzclkjvrzreyru2933k6u": "oude tegel",
       "1ribjqst2unjlagnudc44h9e8vfn": "oud schermbeeld", "nji3027z48g4u1ct6wkvvbrvf6q8": "oud schermbeeld"}
NIET = ["CONCEPT", "BEELD", "HIER ", "ACTIE", "PLACEHOLDER", "On your desk. In your hand", "macOS",
        "Sped up.", "wooden doll"]  # de laatste twee keurde V1 af om 14:30
fout = []


def curl(u, *x): return subprocess.run(["curl", "-sSL", "-m", "60", *x, u], capture_output=True).stdout
def naam(u): return u.split("?")[0].rstrip("/").split("/")[-1]
def kaal(t): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<!--.*?-->|<[^>]+>", " ", t, flags=re.S)))
def schoon(t): return re.sub(r"\s+", "", kaal(t).replace("’", "'").replace("“", '"').replace("”", '"'))
def sha(b): return hashlib.sha256(b).hexdigest()
def tekstbestand():
    t = open(KLAAR, encoding="utf8").read()
    return re.sub(r"<!-- ACTIE START.*?ACTIE EINDE -->", "", t, flags=re.S) if NA else t
def in_tekst():  # beelden die het tekstbestand vraagt, in volgorde
    return [f for f in re.findall(r"HIER BEELD \w+: ([\w-]+\.(?:jpg|gif))", tekstbestand()) if not (ZONDER6 and f[0] == "6")]


def vooraf(map_):
    for f in dict.fromkeys(COVERS + in_tekst() + [TEGEL]):
        p = f"{map_}/{f}"
        if not os.path.exists(p): fout.append(f"beeld ontbreekt: {f}" + (" (staat in OPNIEUW)" if os.path.exists(f"{map_}/OPNIEUW/{f}") else "")); continue
        im = Image.open(p); maat = tuple(map(int, re.search(r"(\d+)x(\d+)", f).groups()))
        if im.size != maat: fout.append(f"{f}: {im.size}, moet {maat}")
        if f.endswith("gif") and getattr(im, "n_frames", 1) < 10: fout.append(f"{f}: beweegt niet")
        if f.endswith("gif") and os.path.getsize(p) > 5_000_000: fout.append(f"{f}: {os.path.getsize(p) / 1e6:.1f} MB, hooguit 5")
        if os.path.getmtime(p) < os.path.getmtime(f"{WINKELSET}/reeks.json"): fout.append(f"{f}: ouder dan reeks.json, dus misschien de vorige versie. Opnieuw opmaken of met het oog nakijken")
    r = {b["naam"]: b for b in json.load(open(f"{WINKELSET}/reeks.json", encoding="utf8"))["beelden"]}
    pil = lambda n: [x.get("pil") for x in r[n].get("panelen", [])]
    if len(r["1d"].get("panelen", [])) != 3 or not r["1d"].get("kop_onder"): fout.append("reeks: 1d is niet drie figuren met de kop eronder")
    if pil("7") != ["Before", "After"]: fout.append(f"reeks: 7 heeft {pil('7')}, moet Before en After")
    if sorted(map(str, pil("5"))) != ["Ball joint", "Hinge"]: fout.append(f"reeks: 5 heeft {pil('5')}, moet Hinge en Ball joint")
    if sorted(r["5"]["gif"].get("pillen", [])) != ["Ball joint", "Hinge"]: fout.append("reeks: de GIF van 5 mist de namen Hinge en Ball joint")
    figuren = [x["render"] for x in r["T"]["panelen"]]; tel = {3: "Three", 4: "Four"}.get(len(figuren), "?"); heeft = any("vroid" in f for f in figuren)
    if not r["T"]["kop"].startswith(tel): fout.append(f"reeks: T heeft {len(figuren)} figuren, kop zegt: {r['T']['kop']}")
    if heeft != VROID: fout.append(f"reeks: T {'toont wel' if heeft else 'mist'} de VRoid, terwijl we {'met' if VROID else 'zonder'} VRoid plaatsen")
    if heeft and "Nine joints each" in r["T"]["kop"]: fout.append("reeks: 'Nine joints each' mag niet met G. V1: Four sample figures. Up to nine joints each.")
    if not VROID and any("vroid" in c for d in r["2"]["gif"]["drietallen"] for c in d): print("LET OP zonder VRoid: beeld 2 mag geen drietal met lus-vroid gebruiken. Met het oog nakijken.")
    if not VROID: print("LET OP zonder VRoid: 1d moet robot, hond en pop tonen. Met het oog nakijken.")
    k = kaal(re.sub(r"<!--.*?-->", "", tekstbestand(), flags=re.S))
    for z in NIET:
        if z in k: fout.append("tekstbestand: mag niet: " + z)
    if "8-en-1920x1080.jpg" not in in_tekst(): fout.append("tekstbestand: plek voor beeld 8 ontbreekt")


def live(map_):
    j = json.loads(curl(URL + ".json")); p = j.get("product", j); covers = [c.get("original_url") or c.get("url") for c in p["covers"]]
    print(len(covers), "covers:", ", ".join(OUD.get(naam(u), "nieuw " + naam(u)[-6:]) for u in covers))
    if map_ is None: return
    mist = [f for f in COVERS + in_tekst() if not os.path.exists(f"{map_}/{f}")]
    if mist: fout.append("vergelijken kan niet, deze beelden staan niet in de map: " + ", ".join(dict.fromkeys(mist))); return
    tekst = p["description_html"]; beeld = [html.unescape(u) for u in re.findall(r'<img[^>]+src="([^"]+)"', tekst) if "ytimg" not in u]
    if len(covers) != len(COVERS): fout.append(f"{len(covers)} covers, moet {len(COVERS)}")
    for u in covers + beeld + [p.get("thumbnail_url") or ""]:
        if naam(u) in OUD: fout.append("staat er nog: " + OUD[naam(u)])
    def zelfde(lijst, wil, waar):
        for i, (u, f) in enumerate(zip(lijst, wil), 1):
            if sha(curl(html.unescape(u))) != sha(open(f"{map_}/{f}", "rb").read()): fout.append(f"{waar} {i} is niet precies {f}")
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
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a or a[0] not in ("vooraf", "tel", "live") or (a[0] != "tel" and len(a) < 2): sys.exit(__doc__)
    vooraf(a[1]) if a[0] == "vooraf" else live(a[1] if a[0] == "live" else None)
    if a[0] != "tel": print("\n".join("FOUT " + f for f in fout) or "GOED")
    sys.exit(1 if fout else 0)


main()
