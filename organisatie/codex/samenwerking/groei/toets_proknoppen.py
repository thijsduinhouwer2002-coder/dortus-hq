"""Meet statische dekking van Pro-links. Geen scripts, kliks of persoonsgegevens.
python3 toets_proknoppen.py
https://umami.is/docs/track-events
"""
from collections import Counter, defaultdict
from html.parser import HTMLParser
import subprocess
from urllib.parse import urlsplit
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
            self.links.append(tuple(waarden.get("data-umami-event" + k) or "-"
                                    for k in ("", "-pagina", "-plek")))


def controle(laden=lees):
    sitemap = ET.fromstring(laden("https://dortus.com/sitemap.xml"))
    urls = sorted({e.text for e in sitemap.findall(".//{*}loc")
                   if e.text and e.text.startswith("https://dortus.com/")
                   and {"avatar", "click-joints"} & set(urlsplit(e.text).path.split("/"))})
    if not urls:
        raise ValueError("Geen productpagina’s gevonden")
    events = Counter()
    plekken = defaultdict(set)
    combinaties = Counter()
    paginas = defaultdict(set)
    for url in urls:
        parser = Knoppen()
        parser.feed(laden(url).decode())
        parser.close()
        pad = urlsplit(url).path
        for event, pagina, plek in parser.links:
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
    print("Pagina ontbreekt", sum(n for (p, k), n in combinaties.items() if p == "-"))
    print("Plek ontbreekt", sum(n for (p, k), n in combinaties.items() if k == "-"))
    print("Gedeelde paginalabels", sorted(p for p in paginas if len(paginas[p]) > 1))
    for plek, paden in sorted(plekken.items()):
        if len(paden) > 1:
            print(plek, len(paden), sorted(paden))
    print("Herhaalde combinaties", {k: n for k, n in combinaties.items() if n > 1})


if __name__ == "__main__":
    controle()
