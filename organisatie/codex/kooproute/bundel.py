"""Lokale tekstproef. Alleen openbare HTML en CSS via curl ophalen."""
import subprocess
from playwright.sync_api import sync_playwright


def lees(pad):
    return subprocess.check_output(
        ["curl", "-fsSL", "--max-time", "25", "https://dortus.com/" + pad],
        text=True,
    )


bron = lees("click-bind/")
stijl = lees("dortus.css")
oud = "Bundle with Click Joints Pro, $27"
nieuw = "Click Bind + Click Joints Pro Personal, $27"
zin = "Both add-ons for $27 instead of $33.99 separately."
voorstel = ("Save $6.99 for personal use. Selling figures or STLs? "
            "Buy Pro Studio and Click Bind separately.")
assert bron.count(oud) == bron.count(zin) == 1, "Bron veranderd. Controleer de tekst opnieuw."
proef = bron.replace(oud, nieuw).replace(zin, voorstel)
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
    for breedte in (320, 390, 1366):
        pagina = browser.new_page(viewport={"width": breedte, "height": 850}, java_script_enabled=False)
        knoppen = []
        for tekst in (bron, proef):
            pagina.set_default_timeout(3000)
            pagina.route("**/*", lambda r: r.fulfill(content_type="text/html", body=tekst) if r.request.is_navigation_request() else (r.fulfill(content_type="text/css", body=stijl) if r.request.url.endswith("/dortus.css") else r.abort()))
            pagina.goto("https://offline.test/click-bind/")
            pagina.unroute("**/*")
            blok = pagina.locator("#bundle")
            knop = blok.locator("a[href*='pose-and-print-bundle']")
            assert knop.is_visible()
            knoppen.append(knop.evaluate("a=>a.outerHTML"))
            assert blok.evaluate("e=>e.scrollWidth<=e.clientWidth")
            vak = knop.bounding_box()
            assert 0 <= vak["x"] and vak["x"] + vak["width"] <= breedte
            print(breedte, round(blok.bounding_box()["height"]), knop.inner_text())
        assert knoppen[0] == knoppen[1]
        pagina.close()
    browser.close()
