"""Lokale proef met de expliciete Personal-regel. Chromium krijgt alleen curl-kopieën.
https://playwright.dev/python/docs/network
"""
import json
import re
from html import unescape
from urllib.parse import urlencode, parse_qs, urlsplit

from playwright.sync_api import sync_playwright
from toets_proknoppen import lees
from toets_licentiekeuze import keuze


def proef():
    basis = "https://dortus.com"
    pad = "/avatar/free-kit/"
    winkel = "https://duinhouwer8.gumroad.com/l/click-joints-pro"
    data = re.search(r'data-page="([^"]+)"', lees(winkel).decode())
    product = json.loads(unescape(data[1]))["props"]["product"]
    opties = product["options"]
    personal, = [o for o in opties if o["name"] == "Personal"]
    studio, = [o for o in opties if o["name"].startswith("Studio (")]
    assert product["native_type"] == "digital" and product["currency_code"] == "usd"
    assert [product["price_cents"] + o["price_difference_cents"] for o in (personal, studio)] == [1900, 4900]
    bron = lees(basis + pad).decode()
    oud = winkel + "?utm_source=dortus-free-kit&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d"
    assert bron.count(oud) == 1
    nieuw = oud + "&amp;" + urlencode({"option": personal["id"]})
    bestanden = {"/styles.css": ("text/css", lees(basis + "/styles.css")),
                 "/utm-door.js": ("application/javascript", lees(basis + "/utm-door.js"))}

    def lokaal(route):
        url = urlsplit(route.request.url)
        if url.hostname == "dortus.com" and url.path in bestanden:
            soort, inhoud = bestanden[url.path]
            return route.fulfill(content_type=soort, body=inhoud)
        route.abort()

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        for breedte in (360, 1440):
            for query in ("", "?utm_source=proef&utm_medium=video&utm_campaign=kit"):
                resultaten = []
                for html in (bron, bron.replace(oud, nieuw)):
                    bestanden[pad] = ("text/html", html)
                    p = browser.new_page(viewport={"width": breedte, "height": 800}, service_workers="block")
                    p.route("**/*", lokaal)
                    p.goto(basis + pad + query)
                    links = []
                    for tekst, prijs in (("Pro on Gumroad", "Pro Personal ($19)"),
                                         ("Studio on Gumroad", "Studio ($49)")):
                        knop = p.get_by_role("link", name=tekst, exact=True)
                        assert knop.is_visible() and prijs in knop.locator("xpath=ancestor::li").inner_text()
                        url = urlsplit(knop.get_attribute("href"))
                        assert url._replace(query="", fragment="").geturl() == winkel
                        params = parse_qs(url.query)
                        if query:
                            assert params["utm_source"] == ["proef"] and params["utm_content"]
                        links.append((keuze(opties, url), params))
                    resultaten.append(links)
                    p.close()
                (a, b), (c, d) = resultaten
                assert a[0] is None and c[0] == "Personal"
                assert c[1] == dict(a[1], option=[personal["id"]])
                assert b == d and b[0] == studio["name"]
                print(breedte, "UTM" if query else "direct", "OK")
        browser.close()


if __name__ == "__main__":
    proef()
