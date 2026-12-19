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


def licenties(tekst, pro):
    """Aparte lokale variant. Alleen de twee bestaande Pro-ankers vervangen."""
    from html import escape

    ids = [o["id"] for o in pro["options"]]
    if any(not isinstance(i, str) or not i.strip() for i in ids) or len(set(ids)) != len(ids):
        raise ValueError("Lege of dubbele optiecode")
    personal_gif = controle(tekst, pro)
    opties = pro["options"]
    studio, = [o for o in opties if o["name"].startswith("Studio (commercial licence,")]
    if (pro["price_cents"] + studio["price_difference_cents"] != 4900
            or studio["quantity_left"] == 0 or studio["is_pwyw"]):
        raise ValueError("Controleer Studio")
    basis = BASIS + "pro"
    aantal = 0

    def vervang(m):
        nonlocal aantal
        url = urlsplit(unescape(m["href"]))
        if url._replace(query="", fragment="").geturl() != basis:
            return m[0]
        aantal += 1
        q = parse_qs(url.query, keep_blank_values=True)
        bron = q["utm_source"][0]
        q.pop("option", None)
        links = []
        for naam, label in (("Personal", "Click Joints Pro Personal ($19) for personal use"),
                            ("Studio", "Studio ($49) to sell physical prints")):
            if naam == "Personal":
                doel = urlsplit(personal_gif) if bron == "gumroad-free-gif" else url
            else:
                doel = url._replace(query=urlencode(dict(q, option=[studio["id"]]), doseq=True))
            na = parse_qs(doel.query, keep_blank_values=True)
            na.pop("option", None)
            if na != q or (keuze(opties, doel) or "").split(" ")[0] != naam:
                raise ValueError("Verkeerde meetcode of licentie")
            links.append(m["begin"] + escape(doel.geturl(), quote=True) + m["eind"] + label + "</a>")
        return " · ".join(links)

    nieuw = re.sub(r'(?P<begin><a [^>]*href=")(?P<href>[^"]+)(?P<eind>"[^>]*>)[^<]*</a>', vervang, tekst)
    if aantal != 2:
        raise ValueError("Geen twee Pro-ankers")
    return nieuw


if __name__ == "__main__":
    variant = licenties(product("free")["description_html"], product("pro"))
    print("Twee keer Personal en Studio gecontroleerd met behoud van meetcodes.")
