"""Lokale controle van Free naar Pro. De selectieregel en bronnen staan in toets_licentiekeuze."""
from html import unescape
import json
import re
from urllib.parse import parse_qs, urlencode, urlsplit

from toets_licentiekeuze import keuze
from toets_proknoppen import lees

BASIS = "https://duinhouwer8.gumroad.com/l/click-joints-"


def product(naam):
    pagina = lees(BASIS + naam).decode()
    data = re.search(r'data-page="([^"]+)"', pagina)
    return json.loads(unescape(data[1]))["props"]["product"]


def controle(tekst, pro):
    opties = pro["options"]
    personal, = [o for o in opties if o["name"] == "Personal"]
    prijs = pro["price_cents"] + personal["price_difference_cents"]
    if (pro["native_type"] != "digital" or pro["currency_code"] != "usd" or prijs != 1900
            or personal["quantity_left"] == 0 or personal["is_pwyw"]):
        raise ValueError("Controleer de prijs en beschikbaarheid van Personal")
    links = {}
    for href, label in re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', tekst, re.S):
        url = urlsplit(unescape(href))
        if url._replace(query="", fragment="").geturl() != BASIS + "pro":
            continue
        query = parse_qs(url.query, keep_blank_values=True)
        bron, = query["utm_source"]
        if bron in links or "variant" in query or len(query.get("option", [])) > 1:
            raise ValueError("Dubbele bron of onduidelijke licentie")
        links[bron] = (url, label)
    if set(links) != {"gumroad-free", "gumroad-free-gif"}:
        raise ValueError("Controleer de twee Pro-links opnieuw")
    eerste, _ = links["gumroad-free"]
    tweede, label = links["gumroad-free-gif"]
    if keuze(opties, eerste) != "Personal" or label != "Click Joints Pro, $19":
        raise ValueError("Controleer eerste licentie of prijslabel")
    oud = parse_qs(tweede.query, keep_blank_values=True)
    if "option" in oud or oud.get("utm_medium") != ["conversie"]:
        raise ValueError("Bestaande selectie of meetcode gewijzigd")
    proef = tweede._replace(query=tweede.query + "&" + urlencode({"option": personal["id"]}))
    if (keuze(opties, proef) != "Personal" or
            parse_qs(proef.query, keep_blank_values=True) != dict(oud, option=[personal["id"]])):
        raise ValueError("Licentie of meetcodes wijken af")
    return proef.geturl()


if __name__ == "__main__":
    print(controle(product("free")["description_html"], product("pro")))
