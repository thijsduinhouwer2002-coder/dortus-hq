"""Toon alleen de drie intern gekeurde passages voor Gumroad Free.
Bronnen: keuring-free-pro.md en team/short-route.md. Geen winkelwijziging.
"""
from html import escape, unescape
from pathlib import Path
import re
from urllib.parse import parse_qs, urlencode, urlsplit

from toets_free_belofte import VOORSTEL, variant
from toets_free_licentie import BASIS, keuze, licenties, product


def voorstel(free, pro):
    if not all(p["is_published"] for p in (free, pro)):
        raise ValueError("Controleer publicatiestatus")
    tekst = free["description_html"]
    oud, = re.findall(r"Want a whole figure that moves\? [^<]+(?=: <a )", tekst)
    tekst = variant(tekst.replace(oud + ": ", VOORSTEL + ". ", 1))
    tekst = licenties(tekst, pro)
    fragmenten = re.findall(r"<p>(.*?)</p>", tekst, re.S)
    keuring = Path(__file__).with_name("keuring-free-pro.md").read_text()
    for i, begin in enumerate(("With one click,", VOORSTEL, "See the difference.")):
        regel, = [f for f in fragmenten if f.startswith(begin)]
        if unescape(re.sub("<[^>]+>", "", regel)) not in keuring.replace("**", ""):
            raise ValueError("Tekst wijkt af van keuring")
        labels = []

        def link(m):
            url = urlsplit(unescape(m[1]))
            q = parse_qs(url.query, keep_blank_values=True)
            bron = ("", "gumroad-free", "gumroad-free-gif")[i]
            if url._replace(query="", fragment="").geturl() != BASIS + "pro" or q["utm_source"] != [bron]:
                raise ValueError("Onverwachte bestemming")
            q.setdefault("utm_medium", ["conversie"])
            q["utm_campaign"] = ["free-to-pro"]
            doel = url._replace(query=urlencode(q, doseq=True))
            naam = keuze(pro["options"], doel).split()[0]
            if naam not in m[2] or any(len(v) != 1 or not v[0] for v in q.values()):
                raise ValueError("Licentie of meetcode klopt niet")
            labels.append(naam)
            return '<a href="' + escape(doel.geturl()) + '">' + escape(m[2]) + '</a>'

        nieuw = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>([^<]*)</a>', link, regel)
        if labels != (["Personal", "Studio"] if i else []):
            raise ValueError("Controleer aantal of volgorde")
        yield nieuw


if __name__ == "__main__":
    regels = list(voorstel(product("free"), product("pro")))
    for regel in regels:
        print("<p>" + regel + "</p>")
