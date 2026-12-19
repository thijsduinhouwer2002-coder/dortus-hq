"""Lokale proef op de vier Pro-links zonder optie. Geen checkout of publicatie.
Selectieregel gecontroleerd in https://assets.gumroad.com/vite/assets/common-PyUfukng.js
https://github.com/antiwork/gumroad/blob/d3ac7f0254b8a2998972b5cf144eabeff9bbf4d9/app/javascript/components/Product/purchaseReadiness.ts#L13-L26
"""
from html import unescape
from html.parser import HTMLParser
import json
import re
from urllib.parse import parse_qs, urlencode, urlsplit

from toets_proknoppen import lees


class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        event = a.get("data-umami-event")
        if tag == "a" and event in ("koop-gumroad-pro", "koop-gumroad-studio"):
            self.links.append((event, urlsplit(a["href"])))


def keuze(opties, url):
    q = parse_qs(url.query, keep_blank_values=True)
    for optie in opties:
        if (optie["id"] == q.get("option", [None])[0] or
                optie["name"] == q.get("variant", [None])[0]):
            return optie["name"] if optie["quantity_left"] != 0 else None
    return None  # Alleen digitaal product met meerdere opties.


def proef():
    basis = "https://duinhouwer8.gumroad.com/l/click-joints-pro"
    data = re.search(r'data-page="([^"]+)"', lees(basis).decode())
    product = json.loads(unescape(data[1]))["props"]["product"]
    opties = product["options"]
    if product["native_type"] != "digital" or len(opties) < 2:
        raise ValueError("Producttype of aanbod gewijzigd")
    personal, = [o["id"] for o in opties if o["name"] == "Personal"]
    aangepast = bestaand = 0
    for pad in ("avatar/free-kit", "click-joints", "click-joints/docs"):
        parser = Links()
        parser.links = []
        parser.feed(lees(f"https://dortus.com/{pad}/").decode())
        parser.close()
        for event, url in parser.links:
            if url._replace(query="", fragment="").geturl() != basis:
                raise ValueError("Andere bestemming")
            voor = keuze(opties, url)
            if voor is not None:
                verwacht = "Studio" if event.endswith("studio") else "Personal"
                if voor.split()[0] != verwacht:
                    raise ValueError("Afwijkende bestaande keuze")
                bestaand += 1
                continue
            if event != "koop-gumroad-pro" or {"option", "variant"} & parse_qs(
                    url.query, keep_blank_values=True).keys():
                raise ValueError("Bestaande optie niet overschrijven")
            query = "&".join(filter(None, (url.query, urlencode({"option": personal}))))
            na = keuze(opties, url._replace(query=query))
            if na != "Personal":
                raise ValueError("Personal niet selecteerbaar")
            print(pad, voor, "->", na)
            aangepast += 1
    print("Lokaal gewijzigd", aangepast, "bestaande keuzes gecontroleerd", bestaand)
    if aangepast != 4 or not bestaand:
        raise ValueError("Controleer gewijzigde uitgangssituatie")


if __name__ == "__main__":
    proef()
