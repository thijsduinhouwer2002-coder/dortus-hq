"""Meet statische dekking van Pro-links. Geen scripts, kliks of persoonsgegevens.
python3 toets_proknoppen.py [--hele-site]
https://umami.is/docs/track-events
"""
from collections import Counter, defaultdict
from html import unescape
import json
import re
from html.parser import HTMLParser
import subprocess
from urllib.parse import parse_qs, urlsplit
import xml.etree.ElementTree as ET


def lees(url):
    return subprocess.check_output(["curl", "-fsSL", "--max-time", "20", url])


class Knoppen(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        waarden = dict(attrs)
        doel = urlsplit(waarden.get("href") or "")
        if (doel.hostname == "duinhouwer8.gumroad.com" and
                doel.path.rstrip("/") == "/l/click-joints-pro"):
            labels = tuple(waarden.get("data-umami-event" + k) or "-"
                           for k in ("", "-pagina", "-plek"))
            opties = parse_qs(doel.query, keep_blank_values=True).get("option", [])
            self.links.append((*labels, opties))


def varianten(bron):
    # Openbare productgegevens, geen aanname over volgorde of standaardkeuze.
    tekst = unescape(bron.decode())
    lijsten = [json.JSONDecoder().raw_decode(tekst, m.end())[0]
               for m in re.finditer(r'"options"\s*:\s*(?=\[)', tekst)]
    kandidaten = [rijen for rijen in lijsten if any(
        isinstance(r, dict) and r.get("name") == "Personal" for r in rijen)]
    if len(kandidaten) != 1:
        raise ValueError("Gumroad-varianten niet eenduidig")
    namen = {r["id"]: r["name"].split()[0] for r in kandidaten[0]}
    if len(namen) != len(kandidaten[0]) or not {"Personal", "Studio"} <= set(namen.values()):
        raise ValueError("Onbekende licentie-indeling")
    return namen


def controle(laden=lees, *, hele_site=False):
    sitemap = ET.fromstring(laden("https://dortus.com/sitemap.xml"))
    urls = sorted({e.text for e in sitemap.findall(".//{*}loc")
                   if e.text and e.text.startswith("https://dortus.com/")
                   and (hele_site or {"avatar", "click-joints"} & set(urlsplit(e.text).path.split("/")))})
    if not urls:
        raise ValueError("Geen productpagina’s gevonden")
    namen = varianten(laden("https://duinhouwer8.gumroad.com/l/click-joints-pro"))
    keuzes = Counter()
    events = Counter()
    plekken = defaultdict(set)
    combinaties = Counter()
    paginas = defaultdict(set)
    for url in urls:
        parser = Knoppen()
        parser.feed(laden(url).decode())
        parser.close()
        pad = urlsplit(url).path
        for event, pagina, plek, opties in parser.links:
            keuze = "geen optie" if not opties else "onbekend of dubbel"
            if len(opties) == 1:
                keuze = namen.get(opties[0], "onbekend")
            keuzes[event, keuze] += 1
            if keuze != {"koop-gumroad-pro": "Personal", "koop-gumroad-studio": "Studio"}.get(event):
                print("Controleer variant", pad, plek, keuze)
            events[event] += 1
            if event == "koop-gumroad-pro":
                paginas[pagina].add(pad)
                plekken[plek].add(pad)
                combinaties[pagina, plek] += 1
                if "-" in (pagina, plek):
                    print("Onvolledig", pad)
            else:
                print("Ander of ontbrekend event", pad, event)
    print(len(urls), "pagina’s", sum(events.values()), "links", events)
    print("Varianten", keuzes)
    print("Pagina ontbreekt", sum(n for (p, k), n in combinaties.items() if p == "-"))
    print("Plek ontbreekt", sum(n for (p, k), n in combinaties.items() if k == "-"))
    print("Gedeelde paginalabels", sorted(p for p in paginas if len(paginas[p]) > 1))
    for plek, paden in sorted(plekken.items()):
        if len(paden) > 1:
            print(plek, len(paden), sorted(paden))
    print("Herhaalde combinaties", {k: n for k, n in combinaties.items() if n > 1})


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hele-site", action="store_true", help="Inclusief tools en overige sitemappagina’s")
    controle(hele_site=parser.parse_args().hele_site)
