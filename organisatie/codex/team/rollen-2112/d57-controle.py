"""Hulp voor d57-plaats.sh. Leest de kopie van de site en de basiscommit; schrijft alleen sitemap.xml.
  python d57-controle.py sitemap MAP BASIS DAG [PATCH...]   nieuwe adressen uit de patches erbij, lastmod op DAG
  python d57-controle.py links MAP BASIS                    links, ankers, dubbele id's, JSON-LD, sitemap en testcijfers
Fouten die ook al op de live site staan worden genoemd, maar houden niets tegen."""
import json
import posixpath
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

wat, MAP, BASIS = sys.argv[1:4]
WEB = "https://dortus.com/"
LOC = re.compile(r"<loc>([^<]+)</loc><lastmod>([\d-]+)</lastmod>")


def git(*a, invoer=None):
    return subprocess.run(["git", "-C", MAP, "-c", "core.quotepath=false", *a], input=invoer, check=True, capture_output=True).stdout


def lees(boom):
    """Alle namen en de tekst van elke html-pagina en de sitemap; boom '' is wat er klaarstaat voor de commit."""
    namen = git(*(["ls-tree", "-r", "--name-only", "-z", boom] if boom else ["ls-files", "-z"])).decode().split("\0")[:-1]
    kies = [n for n in namen if n.endswith((".html", ".htm")) or n == "sitemap.xml"]
    uit, plek, tekst = git("cat-file", "--batch", invoer="".join(f"{boom}:{n}\n" for n in kies).encode()), 0, {}
    for n in kies:
        eind = uit.index(b"\n", plek)
        maat = int(uit[plek:eind].split()[-1])
        tekst[n] = uit[eind + 1:eind + 1 + maat].decode("utf-8")
        plek = eind + maat + 2
    return set(namen), tekst


class Pagina(HTMLParser):
    def __init__(self, t):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.ld, self.tekst, self.in_ld, self.stil, self.voet = [], [], [], [], False, 0, 0
        self.feed(t)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.append(a["name"])
        self.links += [a[k] for k in ("href", "src", "poster") if a.get(k)]
        self.links += [s.split()[0] for s in (a.get("srcset") or "").split(",") if s.strip()]
        if tag == "meta" and (a.get("content") or "").startswith(WEB):
            self.links.append(a["content"])
        self.in_ld = tag == "script" and a.get("type") == "application/ld+json"
        self.stil += tag in ("script", "style")
        self.voet += tag == "footer"
        if tag == "meta" and a.get("name") == "description":
            self.tekst.append(a.get("content") or "")

    def handle_endtag(self, tag):
        self.stil -= tag in ("script", "style") and self.stil > 0
        self.voet -= tag == "footer" and self.voet > 0
        self.in_ld = False

    def handle_data(self, d):
        if self.in_ld:
            self.ld.append(d)
        elif not self.stil and not self.voet:
            self.tekst.append(d)


def adres(naam):
    return WEB + re.sub(r"(^|/)index\.html$", r"\1", naam)


def bestand(pad, namen):
    """Welk bestand GitHub Pages voor dit pad geeft (hoofdletters tellen), of None."""
    pad = posixpath.normpath(unquote(pad)).lstrip("/") + ("/" if pad.endswith("/") else "")
    pad = "" if pad in (".", "./", "/") else pad
    kans = [pad + "index.html"] if not pad or pad.endswith("/") else [pad, pad + ".html", pad + "/index.html"]
    return next((k for k in kans if k in namen), None)


def keur(namen, tekst):
    fout, pag = set(), {n: Pagina(t) for n, t in tekst.items() if n != "sitemap.xml"}
    aantal = 0
    for n, p in pag.items():
        for i, c in Counter(p.ids).items():
            if c > 1:
                fout.add((n, f"id {i} staat er {c} keer"))
        for d in p.ld:
            try:
                json.loads(d)
            except ValueError as e:
                fout.add((n, f"JSON-LD leest niet: {e}"))
        for link in p.links:
            u = urlsplit(urljoin(adres(n), link.strip()))
            if u.scheme not in ("http", "https") or u.hostname not in ("dortus.com", "www.dortus.com"):
                continue
            aantal += 1
            doel = bestand(u.path or "/", namen)
            if not doel:
                fout.add((n, f"dode link {link}"))
            elif u.fragment and doel in pag and not u.fragment.startswith(":~:") and u.fragment != "top" \
                    and unquote(u.fragment) not in pag[doel].ids:
                fout.add((n, f"anker bestaat niet: {link}"))
    try:
        ET.fromstring(tekst["sitemap.xml"].encode())
    except ET.ParseError as e:
        fout.add(("sitemap.xml", f"geen geldige XML: {e}"))
    locs = re.findall(r"<loc>([^<]+)</loc>", tekst["sitemap.xml"])
    for loc, c in Counter(locs).items():
        if c > 1:
            fout.add(("sitemap.xml", f"dubbel: {loc}"))
        if not bestand(urlsplit(loc).path or "/", namen):
            fout.add(("sitemap.xml", f"pagina bestaat niet: {loc}"))
    return fout, len(pag), aantal, len(locs)


if wat == "links":
    live, straks = lees(BASIS), lees("")
    oud = keur(*live)[0]
    nu, paginas, links, locs = keur(*straks)
    # de eerlijke testcijfers van de live site mogen door geen enkele patch verdwijnen
    for naam, r in (("Pro 8, 6, 3, 3, 2 en 0 van 9", r"8[,、]\s?6[,、]\s?3[,、]\s?3[,、]\s?2"), ("Click Bind op 98 figuren", r"(?<!\d)98(?!\d)")):
        for n, t in live[1].items():
            if len(re.findall(r, straks[1].get(n, ""))) < len(re.findall(r, t)):
                nu.add((n, f"testcijfer verdwenen: {naam}"))
    print(f"   {paginas} pagina's, {links} interne links, {locs} adressen in de sitemap")
    for n, w in sorted(nu & oud):
        print(f"   stond er al: {n}: {w}")
    for n, w in sorted(nu - oud):
        print(f"   FOUT {n}: {w}")
    sys.exit(1 if nu - oud else 0)

if wat == "sitemap":
    dag = sys.argv[4]
    with open(MAP + "/sitemap.xml", encoding="utf-8", newline="") as f:
        s = f.read()
    datum = set()
    for patch in sys.argv[5:]:
        with open(patch, encoding="utf-8", errors="replace") as f:
            deel = re.search(r"^diff --git a/sitemap\.xml .*?(?=^diff --git |\Z)", f.read(), re.S | re.M)
        vorige = None
        for regel in (deel.group(0) if deel else "").splitlines():
            m = LOC.search(regel)
            if not m or regel[0] == "-":
                continue
            loc = m.group(1)
            if regel[0] == "+":
                datum.add(loc)
                if f"<loc>{loc}</loc>" not in s:
                    anker = re.search(rf"^[^\n]*<loc>{re.escape(vorige)}</loc>[^\n]*\n", s, re.M) if vorige else None
                    plek = anker.end() if anker else s.index("</urlset>")
                    eind = "\r\n" if "\r\n" in s else "\n"
                    s = s[:plek] + f"  <url><loc>{loc}</loc><lastmod>{dag}</lastmod></url>{eind}" + s[plek:]
                    print("   nieuw", loc)
            vorige = loc
    # ook elke pagina waarvan de tekst buiten de voettekst anders is dan op de live site
    basis, nu = lees(BASIS)[1], lees("")[1]
    plat = lambda t: " ".join("".join(Pagina(t).tekst).split())
    for n, t in nu.items():
        if n != "sitemap.xml" and basis.get(n) != t:
            if n not in basis or plat(t) != plat(basis[n]):
                datum.add(adres(n))
            else:
                print("   datum blijft (alleen voettekst, link of code):", n)
    for loc in sorted(datum):
        s, k = re.subn(rf"(<loc>{re.escape(loc)}</loc><lastmod>)[\d-]+", rf"\g<1>{dag}", s)
        if k > 1:
            sys.exit(f"   FOUT sitemap: {k} keer {loc}")
        print(f"   {dag if k else 'staat niet in de sitemap:'} {loc}")
    with open(MAP + "/sitemap.xml", "w", encoding="utf-8", newline="") as f:
        f.write(s)
