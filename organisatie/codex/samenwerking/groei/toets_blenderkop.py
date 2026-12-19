"""Lokale kopproef op de Blender-ingang. Geen externe kliks.
https://playwright.dev/python/docs/network
"""
from shutil import which
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from toets_proknoppen import lees

SITE = "https://dortus.com"
PAD = "/click-joints/"
BRON = "?utm_source=blender&utm_medium=addon-prefs"
OUD = "You have the free Click Joints. Pro does the whole figure in one click."
NIEUW = "On a supported rig, Pro tries to place up to nine joints in one click."


def proef():
    bestanden = {pad: lees(SITE + pad) for pad in
                 (PAD, "/dortus.css", "/utm-door.js", PAD + "landing.js")}

    def lokaal(route):
        url = urlsplit(route.request.url)
        if url.hostname != "dortus.com" or url.path not in bestanden:
            return route.abort()
        soort = "text/html" if url.path == PAD else (
            "text/css" if url.path.endswith(".css") else "application/javascript")
        route.fulfill(body=bestanden[url.path], content_type=soort + "; charset=utf-8")

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which("chromium"))
        for breedte in (320, 390, 1340):
            pagina = browser.new_page(viewport={"width": breedte, "height": 800}, service_workers="block")
            pagina.route("**/*", lokaal)
            blok = pagina.locator("#from-blender")
            kop = blok.locator("h2")
            pagina.goto(SITE + PAD)
            assert blok.count() == 1 and blok.is_hidden()
            pagina.goto(SITE + PAD + BRON)
            assert blok.is_visible() and kop.inner_text() == OUD
            links = blok.locator("a").evaluate_all("as => as.map(a => a.outerHTML)")
            assert len(links) == 5
            knop = blok.locator('[data-umami-event="koop-gumroad-pro"]').first
            voor = knop.bounding_box()["y"]
            kop.evaluate("(el, tekst) => el.textContent = tekst", NIEUW)
            assert kop.inner_text() == NIEUW and kop.evaluate("el => el.scrollWidth <= el.clientWidth")
            assert links == blok.locator("a").evaluate_all("as => as.map(a => a.outerHTML)")
            na = knop.bounding_box()["y"]
            assert na <= voor and knop.is_visible()
            print(breedte, "eerste koopknop in px", round(voor), round(na))
            pagina.close()
        browser.close()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Voer uit zonder -O")
    proef()
