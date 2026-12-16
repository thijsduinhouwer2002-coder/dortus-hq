#!/usr/bin/env python3
"""Zoekplek: waar staan wij in de zoekresultaten van elke winkel, op de woorden waarop kopers zoeken.

Gebruik:
  python3 meters/zoekplek.py            # meet, schrijft meters/zoekplek.md en voegt regels toe aan meters/zoekplek.csv
  python3 meters/zoekplek.py --droog    # meet en print, schrijft niets
  python3 meters/zoekplek.py --winkel itch.io   # alleen die winkel (om te testen)
  python3 meters/zoekplek.py --paginas  # leest onze eigen winkelpagina's (PAGINAS) en schrijft de tekst naar
                                        # meters/winkeltekst/<naam>.txt, zodat "oud" in een plaatsrij GEZIEN is,
                                        # ook voor de cloud-kapitein die zelf geen winkel kan bereiken

Alleen curl en openbare zoekpagina's of zoek-API's, zonder inloggen en zonder sleutel. Beleefd: één verzoek
tegelijk en PAUZE seconden tussen verzoeken. Kan een winkel niet zonder inloggen of laat hij curl niet toe,
dan staat er "onbekend" met de reden, en de rest gaat door.
Termen komen uit commercie/vindbaar/2026-12-08-*.md (onderzoek 8 dec). Hier aanpassen: TERMEN.
"""
import base64
import csv
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

HIER = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HIER, "zoekplek.md")
CSV = os.path.join(HIER, "zoekplek.csv")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
PAUZE = 3

# ------------------------------------------------------------------ onze pagina's (hoe herkennen we onszelf)

def wie(url_of_id):
    """Geeft de naam van ons product als dit resultaat van ons is, anders None."""
    u = str(url_of_id).lower()
    regels = [
        ("click-joints-pro", "Click Joints Pro"), ("click-joints-free", "Click Joints (gratis)"),
        ("click-joints", "Click Joints (gratis)"), ("click-cuts-lite", "Click Cuts Lite (gratis)"),
        ("click-cuts", "Click Cuts"), ("split-pro", "Split Pro"), ("free-vroid-figure", "VRoid-printkit (gratis)"),
        ("9296907", "Click Joints Pro"), ("9304014", "Click Cuts"), ("9296940", "Click Joints (gratis)"),
        ("9318023", "VRoid-voorbeeldfiguur (gratis)"), ("9410457", "Click Bind"),
    ]
    ons = ("thijs-dortus.itch.io", "duinhouwer8.gumroad.com", "superhivemarket.com/products/", "booth:",
           "extensions.blender.org", "printables:", "dortus.com")
    if not any(o in u for o in ons):
        return None
    m = re.search(r"superhivemarket\.com/products/([^/?#]+)", u) or re.search(r"extensions\.blender\.org/add-ons/([^/?#]+)", u)
    if m and m.group(1) not in SUPERHIVE_ONS | BLENDER_ONS:
        return None
    m = re.match(r"booth:(\d+)", u)
    if m and m.group(1) not in BOOTH_ONS:
        return None
    if "dortus.com" in u and "gumroad" not in u and "booth" not in u:
        if "/tools/split" in u or "/split-pro" in u:
            return "Split Pro (dortus.com)"
        return "dortus.com " + (urllib.parse.urlparse(u if "://" in u else "https://" + u).path or "/")
    if u.startswith("printables:"):
        return "Printables-model " + u.split(":", 1)[1]
    for sleutel, naam in regels:
        if sleutel in u:
            return naam
    return None


PRINTABLES_GEBRUIKER = "5743372"     # openbaar profielnummer Dortus
SUPERHIVE_ONS = {"click-joints-pro", "click-cuts"}
BOOTH_ONS = {"9296907", "9304014", "9296940", "9318023", "9410457"}
BLENDER_ONS = {"click-joints", "click-cuts-lite"}

# ------------------------------------------------------------------ termen per winkel: (term, product)
CJ, CC, SP = "Click Joints (Pro)", "Click Cuts", "Split Pro"
TERMEN = {
    "itch.io": [("blender joints", CJ), ("ball joint blender", CJ), ("articulated figure", CJ),
                ("action figure joints", CJ), ("blender addon 3d print", CJ),
                ("split model 3d print", CC), ("split stl", CC), ("stl splitter", SP), ("blender split mesh", CC),
                ("3d print too big", SP)],
    "Gumroad Discover": [("ball joint blender", CJ), ("articulated figure", CJ), ("action figure joints", CJ),
                         ("vroid figure", CJ), ("blender joints", CJ),
                         ("split stl", CC), ("stl splitter", SP), ("split model 3d print", CC), ("blender split", CC),
                         ("3d print splitter", SP)],
    "Superhive": [("ball joint", CJ), ("joints", CJ), ("action figure", CJ), ("articulated", CJ), ("3d print", CJ),
                  ("split", CC), ("split mesh", CC), ("3d printing", CC), ("cut", CC), ("stl", CC)],
    "Blender Extensions": [("ball joint", CJ), ("joints", CJ), ("3d print", CJ), ("figure", CJ), ("rig", CJ),
                           ("split", CC), ("cut", CC), ("3d printing", CC), ("connector", CC), ("dowel", CC)],
    "BOOTH": [("関節 blender", CJ), ("可動フィギュア", CJ), ("VRoid フィギュア", CJ), ("blender アドオン 3Dプリント", CJ),
              ("ボールジョイント", CJ), ("分割 3Dプリント", CC), ("blender 分割", CC), ("Blender addon", CJ),
              ("3Dプリント", CC), ("VRoid 3Dプリント", CJ), ("自動ウェイト", "Click Bind")],
    "Printables": [("dummy 13 grip", CJ), ("dummy 13 joints", CJ), ("ball joint tolerance", CJ),
                   ("poseable figure", CJ), ("vroid", CJ), ("blender addon", CJ),
                   ("split model", CC), ("clearance test", CC), ("magnet tolerance", CC), ("split sword", CC)],
    "Thingiverse": [("ball joint", CJ), ("dummy 13", CJ), ("split model", CC), ("articulated figure", CJ),
                    ("clearance test", CC)],
    "Cults3D": [("ball joint", CJ), ("dummy 13 joints", CJ), ("split model", CC), ("articulated figure", CJ),
                ("blender addon", CJ)],
    "dortus.com (DuckDuckGo)": [("split stl online", SP), ("stl splitter", SP), ("split stl for 3d printing", SP),
                                ("cut stl into parts free", SP), ("model too big for 3d printer", SP),
                                ("blender ball joint addon", CJ), ("3d print ball joint generator", CJ),
                                ("vroid to 3d print", CJ), ("blender split model for 3d printing", CC),
                                ("stl bed fit check", SP)],
    "dortus.com (Bing)": [("split stl online", SP), ("stl splitter", SP), ("blender ball joint addon", CJ),
                          ("vroid to 3d print", CJ), ("model too big for 3d printer", SP)],
}

# ------------------------------------------------------------------ hulp

NU = dt.datetime.now(dt.timezone.utc)


def nl(t):
    try:
        from zoneinfo import ZoneInfo
        return t.astimezone(ZoneInfo("Europe/Amsterdam"))
    except Exception:  # noqa: BLE001  geen tzdata op Windows; december is UTC+1
        return t + dt.timedelta(hours=1)


_laatste = [0.0]


def curl(url, koppen=(), data=None):
    """(tekst, http-code). Wacht eerst tot PAUZE seconden na het vorige verzoek voorbij zijn."""
    wacht = PAUZE - (time.time() - _laatste[0])
    if wacht > 0:
        time.sleep(wacht)
    code = "?"
    for p in range(2):
        cmd = ["curl", "-sL", "--compressed", "--max-time", "40", "-A", UA, "-H", "Accept-Language: en-US,en;q=0.8",
               "-w", "\n%{http_code}"]
        for k in koppen:
            cmd += ["-H", k]
        if data is not None:
            cmd += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
        cmd.append(url)
        r = subprocess.run(cmd, input=data, capture_output=True, text=True, encoding="utf-8", errors="replace")
        _laatste[0] = time.time()
        body, _, code = r.stdout.rpartition("\n")
        if code == "200":
            return body, code
        if code in ("401", "403", "404"):
            break
        time.sleep(5 * (p + 1))
    return None, code


def uniek(lijst):
    gezien, uit = set(), []
    for x in lijst:
        if x[0] not in gezien:
            gezien.add(x[0])
            uit.append(x)
    return uit


class Onbekend(Exception):
    pass


# ------------------------------------------------------------------ per winkel: lijst [(id_of_url, titel)] in volgorde

def zoek_itch(term):
    url = "https://itch.io/search?q=" + urllib.parse.quote_plus(term)
    for poging in range(2):  # itch geeft af en toe een lege pagina (gezien 8 dec); dan één keer opnieuw
        h, code = curl(url)
        if not h:
            raise Onbekend(f"pagina niet leesbaar ({code})")
        lijst = [(u, html.unescape(t)) for u, t in re.findall(r'class="title game_link"[^>]*href="([^"]+)"[^>]*>([^<]*)<', h)]
        if lijst:
            break
        time.sleep(10)
    return url, uniek(lijst)


def zoek_gumroad(term):
    url = "https://gumroad.com/discover?query=" + urllib.parse.quote(term)
    lijst, van = [], 1
    while van <= 90:
        body, code = curl("https://gumroad.com/products/search?query=" + urllib.parse.quote(term) + f"&from={van}",
                          ("Accept: application/json",))
        try:
            d = json.loads(body) if body else None
        except ValueError:
            d = None
        if not isinstance(d, dict):
            if not lijst:
                raise Onbekend(f"Discover niet leesbaar ({code})")
            break
        prods = d.get("products") or []
        if not prods:
            break
        lijst += [(p.get("url", "").split("?")[0], p.get("name", "")) for p in prods]
        van += len(prods)
    return url, uniek(lijst)


def zoek_superhive(term):
    url = "https://superhivemarket.com/search?search%5Bq%5D=" + urllib.parse.quote_plus(term)
    lijst = []
    for pagina in (1, 2):  # 24 per pagina: top 48
        h, code = curl(url + f"&page={pagina}")
        if not h:
            if not lijst:
                raise Onbekend(f"pagina niet leesbaar ({code})")
            break
        nieuw = re.findall(r'href="/products/([^"?]+)\?search_id=', h)
        if not nieuw:
            break
        lijst += [("https://superhivemarket.com/products/" + s, s) for s in nieuw]
    return url, uniek(lijst)


def zoek_blender(term):
    url = "https://extensions.blender.org/search/?q=" + urllib.parse.quote_plus(term)
    h, code = curl(url)
    if not h:
        raise Onbekend(f"pagina niet leesbaar ({code})")
    lijst = [("https://extensions.blender.org/add-ons/" + s + "/", s) for s in re.findall(r'href="/add-ons/([^/"]+)/"', h)]
    return url, uniek(lijst)


def zoek_booth(term):
    url = "https://booth.pm/ja/items?q=" + urllib.parse.quote_plus(term)
    h, code = curl(url)
    if not h:
        raise Onbekend(f"pagina niet leesbaar ({code})")
    lijst = []
    for blok in re.findall(r'<li[^>]*data-product-id="(\d+)"(.*?)</li>', h, re.S):
        pid, rest = blok
        t = re.search(r'data-product-name="([^"]*)"', rest) or re.search(r'item-card__title[^>]*>(?:<a[^>]*>)?([^<]+)', rest)
        lijst.append(("booth:" + pid, html.unescape(t.group(1)).strip() if t else pid))
    if not lijst:
        lijst = [("booth:" + p, p) for p in re.findall(r'/items/(\d+)', h)]
    return url, uniek(lijst)


def zoek_printables(term):
    q = {"query": "query($q:String!){ searchPrints2(query:$q, limit:100, offset:0){ totalCount items{ id name "
                  "downloadCount user{ id } } } }", "variables": {"q": term}}
    url = "https://www.printables.com/search/models?q=" + urllib.parse.quote_plus(term)
    body, code = curl("https://api.printables.com/graphql/", data=json.dumps(q))
    try:
        s = json.loads(body)["data"]["searchPrints2"]
    except (TypeError, KeyError, ValueError):
        raise Onbekend(f"GraphQL niet leesbaar ({code})")
    lijst = []
    for it in s["items"]:
        ons = str((it.get("user") or {}).get("id")) == PRINTABLES_GEBRUIKER
        lijst.append(("printables:" + str(it["id"]) if ons else "https://www.printables.com/model/" + str(it["id"]),
                      f"{it.get('name', '')} ({it.get('downloadCount', '?')} dl)"))
    return url, uniek(lijst)


def zoek_thingiverse(term):
    url = "https://www.thingiverse.com/search?q=" + urllib.parse.quote_plus(term) + "&type=things"
    raise Onbekend("zoeken gaat alleen via api.thingiverse.com en die eist een sleutel (401 NO_TOKEN_PROVIDED); "
                   "de zoekpagina is javascript")


def zoek_cults(term):
    url = "https://cults3d.com/en/search?q=" + urllib.parse.quote_plus(term)
    h, code = curl(url)
    if not h:
        raise Onbekend(f"Cloudflare laat curl niet toe ({code})")
    lijst = [("https://cults3d.com" + u, u) for u in re.findall(r'href="(/en/3d-model/[^"]+)"', h)]
    return url, uniek(lijst)


def zoek_ddg(term):
    url = "https://html.duckduckgo.com/html/?q=" + urllib.parse.quote_plus(term)
    h, code = curl(url)
    if not h or "result__a" not in h:
        raise Onbekend(f"DuckDuckGo gaf geen uitslag ({code}); 202 = DuckDuckGo weigert curl op dit moment (bot-controle)")
    lijst = []
    for href, t in re.findall(r'class="result__a" href="([^"]+)"[^>]*>(.*?)</a>', h):
        u = urllib.parse.parse_qs(urllib.parse.urlparse(html.unescape(href)).query).get("uddg", [href])[0]
        if "duckduckgo.com/y.js" in u:  # advertentie
            continue
        lijst.append((u, re.sub("<[^>]+>", "", html.unescape(t))))
    return url, uniek(lijst)


def zoek_bing(term):
    url = "https://www.bing.com/search?q=" + urllib.parse.quote_plus(term) + "&setlang=en&cc=US&count=30"
    h, code = curl(url)
    if not h:
        raise Onbekend(f"Bing niet leesbaar ({code})")
    lijst = []
    for href, t in re.findall(r'<h2[^>]*><a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', h):
        href = html.unescape(href)
        m = re.search(r"[?&]u=a1([^&]+)", href)
        if m:
            b = m.group(1)
            try:
                href = base64.urlsafe_b64decode(b + "=" * (-len(b) % 4)).decode("utf-8", "replace")
            except Exception:  # noqa: BLE001
                pass
        lijst.append((href, re.sub("<[^>]+>", "", html.unescape(t))))
    lijst = uniek(lijst)
    woorden = [w for w in term.lower().split() if len(w) > 2]
    nodig = min(2, len(woorden))
    passend = sum(1 for u, t in lijst[:5] if sum(w in (t + u).lower() for w in woorden) >= nodig)
    if lijst and passend < 3:  # minder dan 3 van de bovenste 5 bevatten de term: uitslag is niet echt
        raise Onbekend("Bing geeft curl uitslagen die niets met de term te maken hebben (bots krijgen andere uitslagen); "
                       "bron voor Bing is Bing Webmaster Tools (Thijs)")
    return url, lijst


ZOEKERS = {"itch.io": zoek_itch, "Gumroad Discover": zoek_gumroad, "Superhive": zoek_superhive,
           "Blender Extensions": zoek_blender, "BOOTH": zoek_booth, "Printables": zoek_printables,
           "Thingiverse": zoek_thingiverse, "Cults3D": zoek_cults, "dortus.com (DuckDuckGo)": zoek_ddg,
           "dortus.com (Bing)": zoek_bing}

# ------------------------------------------------------------------ meten en schrijven


def kort(t, n=50):
    t = re.sub(r"\s+", " ", t or "").strip().replace("|", "/").replace("—", ",").replace("–", "-")
    return t if len(t) <= n else t[: n - 1] + "…"


def meten(alleen=None):
    rijen = []
    for winkel, termen in TERMEN.items():
        if alleen and winkel != alleen:
            continue
        geblokt = False  # weigert een winkel ons (sleutel, Cloudflare, 202), dan vragen we die winkel niet steeds opnieuw
        for term, product in termen:
            tijd = nl(dt.datetime.now(dt.timezone.utc)).strftime("%Y-%m-%d %H:%M")
            rij = dict(winkel=winkel, term=term, product=product, gemeten=tijd, plek="", n="", ons="", top3="", bron="")
            try:
                if geblokt:
                    raise Onbekend(f"niet gevraagd: {winkel} weigerde al bij de eerste term (zie die regel)")
                bron, lijst = ZOEKERS[winkel](term)
                rij["bron"] = bron
                if not lijst:
                    raise Onbekend("pagina gelezen maar geen uitslagen herkend (opmaak veranderd of geweigerd)")
                rij["n"] = len(lijst)
                hits = [(i, wie(u)) for i, (u, _) in enumerate(lijst, 1) if wie(u)]
                if hits:
                    rij["plek"] = hits[0][0]
                    rij["ons"] = ", ".join(f"{n} op {i}" for i, n in hits[:3])
                else:
                    rij["plek"] = f"niet in top {len(lijst)}"
                rij["top3"] = "; ".join(kort(t, 40) for _, t in lijst[:3])
            except Onbekend as e:
                if not geblokt and any(k in str(e) for k in ("sleutel", "Cloudflare", "(202)", "(403)", "(429)")):
                    geblokt = True
                rij["plek"] = "onbekend"
                rij["ons"] = str(e)
                rij["bron"] = rij["bron"] or {"Thingiverse": "https://www.thingiverse.com/search?q=",
                                              "Cults3D": "https://cults3d.com/en/search?q="}.get(winkel, "") + \
                    (urllib.parse.quote_plus(term) if winkel in ("Thingiverse", "Cults3D") else "")
            except Exception as e:  # noqa: BLE001  een kapotte bron mag de rest niet stoppen
                rij["plek"] = "onbekend"
                rij["ons"] = f"fout in script: {type(e).__name__}"
            print(f"{winkel:24} {term:38} {rij['plek']}", flush=True)
            rijen.append(rij)
    return rijen


def schrijf(rijen, droog):
    t = nl(NU)
    r = [f"# Zoekplek, {t:%Y-%m-%d %H:%M} (NL)", "",
         "Gemaakt door `meters/zoekplek.py` (elke ochtend in de workflow Meters). Plek 1 is bovenaan; lager is beter. "
         "Alles GEZIEN: met curl op de openbare zoekpagina of zoek-API van de winkel, zonder inloggen, op het meetmoment. "
         "'niet in top N' = wij staan niet in de N uitslagen die de winkel zonder inloggen toont. "
         "'onbekend' = kan niet zonder sleutel of de site weigert curl; de reden staat erbij. Historie: `meters/zoekplek.csv`.",
         "", "| Winkel | Term | Product | Plek | Wij (welke pagina, plek) | Nr 1 tot 3 | Gemeten | Bron |",
         "|---|---|---|---|---|---|---|---|"]
    for x in rijen:
        r.append(f"| {x['winkel']} | {x['term']} | {x['product']} | {x['plek']} | {kort(x['ons'], 90)} | "
                 f"{x['top3']} | {x['gemeten']} | {x['bron']} |")
    gevonden = [x for x in rijen if isinstance(x["plek"], int)]
    r += ["", f"Samen: {len(rijen)} metingen, wij gevonden bij {len(gevonden)}, "
          f"in de top 3 bij {sum(1 for x in gevonden if x['plek'] <= 3)}, "
          f"onbekend bij {sum(1 for x in rijen if x['plek'] == 'onbekend')}.", ""]
    tekst = "\n".join(r)
    if droog:
        print(tekst)
        return
    with open(MD, "w", encoding="utf-8", newline="\n") as f:
        f.write(tekst)
    nieuw = not os.path.exists(CSV)
    with open(CSV, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if nieuw:
            w.writerow(["datum", "winkel", "term", "product", "plek", "bekeken", "wij"])
        for x in rijen:
            w.writerow([x["gemeten"], x["winkel"], x["term"], x["product"], x["plek"], x["n"], x["ons"]])
    print(f"zoekplek.md geschreven, {len(rijen)} regels erbij in zoekplek.csv")


# ------------------------------------------------------------------ onze eigen pagina's als tekst (voor "oud")
PAGINAS = {
    "itch-click-cuts": "https://thijs-dortus.itch.io/click-cuts",
    "itch-click-joints": "https://thijs-dortus.itch.io/click-joints",
    "itch-click-joints-pro": "https://thijs-dortus.itch.io/click-joints-pro",
    "itch-pin-cut": "https://thijs-dortus.itch.io/pin-cut",
    "itch-stl-splitter": "https://thijs-dortus.itch.io/stl-splitter",
    "gumroad-click-joints-pro": "https://duinhouwer8.gumroad.com/l/click-joints-pro",
    "gumroad-click-cuts": "https://duinhouwer8.gumroad.com/l/click-cuts",
    "gumroad-split-pro": "https://duinhouwer8.gumroad.com/l/split-pro",
    "superhive-click-joints-pro": "https://superhivemarket.com/products/click-joints-pro",
    "superhive-click-cuts": "https://superhivemarket.com/products/click-cuts",
    "booth-click-joints-pro": "https://booth.pm/ja/items/9296907",
    "booth-click-joints": "https://booth.pm/ja/items/9296940",
    "booth-click-cuts": "https://booth.pm/ja/items/9304014",
    "blender-click-joints": "https://extensions.blender.org/add-ons/click-joints/",
    "blender-click-cuts-lite": "https://extensions.blender.org/add-ons/click-cuts-lite/",
    "dortus-split": "https://dortus.com/tools/split/",
}
# Waar de tekst van de verkoper ophoudt en reacties of reviews van mensen beginnen: daar knippen we af,
# zodat er nooit namen of teksten van kopers in deze openbare repo komen.
STOP_WOORDEN = ("Leave a comment", "Comments", "Log in with itch.io to leave a comment", "Reviews", "Ratings",
                "Customer reviews", "レビュー", "コメント", "Write a review")


def pagina_tekst(h):
    def meta(naam):
        m = re.search(r'<meta[^>]+(?:name|property)="' + re.escape(naam) + r'"[^>]+content="([^"]*)"', h, re.I) or \
            re.search(r'<meta[^>]+content="([^"]*)"[^>]+(?:name|property)="' + re.escape(naam) + r'"', h, re.I)
        return html.unescape(m.group(1)).strip() if m else ""
    titel = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    kop = [f"titel: {html.unescape(titel.group(1)).strip() if titel else ''}",
           f"meta description: {meta('description')}", f"og:title: {meta('og:title')}",
           f"og:description: {meta('og:description')}"]
    extra = []
    # itch: tags staan als links naar /<soort>/tag-<naam> (winkeltags, geen persoonsgegevens)
    tags = list(dict.fromkeys(re.findall(r'href="https://itch\.io/[a-z-]+/tag-([a-z0-9-]+)"', h)))
    if tags:
        extra.append("tags (itch, uit de links): " + ", ".join(tags))
    # Gumroad: de pagina is een React-app; naam en beschrijving staan in de JSON van ProductPage
    gum = gumroad_tekst(h)
    if gum:
        extra.append(gum)
    # Begin bij de tekst van de verkoper: knoppen en tabs bovenaan ("Comments", "Reviews") lieten de lezer
    # eerder meteen stoppen (9 dec: itch, Gumroad, Blender en Superhive gaven alleen de kop).
    start = re.search(r'<[a-z]+[^>]*class="[^"]*formatted_description', h) or \
        re.search(r'<[a-z]+[^>]*class="(?:[^"]* )?(?:description|product-description|extension-description|'
                  r'ext-detail-description|description-content)(?: [^"]*)?"', h)
    if start:
        h = h[start.start():]
    body = re.sub(r"(?is)<(script|style|noscript|svg|head)[^>]*>.*?</\1>", " ", h)
    body = re.sub(r"(?i)<(br|/p|/div|/li|/h\d|/tr|/td)[^>]*>", "\n", body)
    body = html.unescape(re.sub(r"<[^>]+>", " ", body))
    regels = [re.sub(r"[ \t\xa0]+", " ", r).strip() for r in body.splitlines()]
    regels = [r for r in regels if r]
    uit = []
    for r in regels:
        if any(r == w or r.startswith(w + " (") for w in STOP_WOORDEN):
            uit.append(f"(hier afgeknipt bij '{r[:30]}': daarna reacties of reviews)")
            break
        uit.append(r)
    kop += extra
    tekst = ("\n".join(kop) + "\n\n" + "\n".join(uit)[:15000] + "\n").replace("\u2014", " - ")
    return veilig(tekst)


def gumroad_tekst(h):
    """Naam, prijs, tags en beschrijving uit de ProductPage-JSON van Gumroad; nooit de reviews."""
    m = re.search(r'<script[^>]*data-component-name="ProductPage"[^>]*>(.*?)</script>', h, re.S)
    if not m:
        return ""
    try:
        data = json.loads(html.unescape(m.group(1)))
    except ValueError:
        return ""
    prod = data.get("product") if isinstance(data, dict) else None
    if not isinstance(prod, dict):
        return ""
    uit = [f"gumroad naam: {prod.get('name', '')}"]
    if prod.get("price_cents") is not None:
        uit.append(f"gumroad prijs (cent): {prod.get('price_cents')}")
    for sleutel in ("summary", "custom_summary"):
        if prod.get(sleutel):
            uit.append(f"gumroad {sleutel}: {prod.get(sleutel)}")
    if prod.get("tags"):
        uit.append("gumroad tags: " + ", ".join(map(str, prod.get("tags"))))
    besch = prod.get("description_html") or prod.get("description") or ""
    if isinstance(besch, str) and besch:
        besch = re.sub(r"(?i)<(br|/p|/div|/li|/h\d)[^>]*>", "\n", besch)
        besch = html.unescape(re.sub(r"<[^>]+>", " ", besch))
        besch = "\n".join(re.sub(r"[ \t\xa0]+", " ", r).strip() for r in besch.splitlines() if r.strip())
        uit.append("gumroad beschrijving:\n" + besch[:12000])
    else:
        uit.append("gumroad: geen beschrijving gevonden; sleutels: " + ", ".join(sorted(prod.keys()))[:600])
    return "\n".join(uit)


def veilig(tekst):
    """Haalt regels weg die organisatie/controle/check.py zou weigeren (de Meters-run pusht anders niets)."""
    try:
        sys.path.insert(0, os.path.join(HIER, "..", "organisatie", "controle"))
        from check import REGELS
    except Exception:  # noqa: BLE001  zonder check.py: alleen het gedachtestreepje
        REGELS = []
    uit = []
    for r in tekst.splitlines():
        fout = next((naam for naam, patroon, _ in REGELS if patroon.search(r)), None)
        uit.append(f"(regel weggelaten: {fout})" if fout else r)
    return "\n".join(uit) + "\n"


def paginas():
    map_ = os.path.join(HIER, "winkeltekst")
    os.makedirs(map_, exist_ok=True)
    tijd = nl(dt.datetime.now(dt.timezone.utc)).strftime("%Y-%m-%d %H:%M")
    for naam, url in PAGINAS.items():
        h, code = curl(url)
        if not h:
            print(f"{naam}: niet gelezen (http {code}), oud bestand blijft staan")
            continue
        with open(os.path.join(map_, naam + ".txt"), "w", encoding="utf-8") as f:
            f.write(f"# GEZIEN met curl {tijd} NL, {url}\n# gemaakt door meters/zoekplek.py --paginas; tekst van de verkoper, reacties en reviews weggeknipt, gedachtestreepje vervangen door ' - '\n\n")
            f.write(pagina_tekst(h))
        print(f"{naam}: geschreven ({code})")


def net_dicht():
    """Geeft de winkels die geen enkele verbinding geven (curl 000, bijv. een proxy die de host weigert), of []."""
    proef = {"itch.io": "https://itch.io/", "Superhive": "https://superhivemarket.com/", "BOOTH": "https://booth.pm/",
             "Printables": "https://www.printables.com/", "Blender Extensions": "https://extensions.blender.org/"}
    dicht = []
    for naam, url in proef.items():
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "--max-time", "20", "-A", UA, "-w", "%{http_code}", url],
                           capture_output=True, text=True)
        if r.stdout.strip() in ("", "000"):
            dicht.append(naam)
    return dicht


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    dicht = net_dicht()
    if len(dicht) >= 4:  # geen netwerk naar de winkels: niets meten, niets schrijven (anders 85 nep-'onbekend' in de csv)
        print("STOP: geen verbinding met " + ", ".join(dicht) + " (curl 000; netwerkbeleid of proxy). "
              "Niets gemeten, niets geschreven. Draai op een plek met open netwerk (workflow Meters of de HP).")
        sys.exit(2)
    if "--paginas" in sys.argv:
        paginas()
        return
    alleen = sys.argv[sys.argv.index("--winkel") + 1] if "--winkel" in sys.argv else None
    schrijf(meten(alleen), "--droog" in sys.argv or bool(alleen))


if __name__ == "__main__":
    main()
