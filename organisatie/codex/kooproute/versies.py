"""Toets de website uit de gratis ZIP lokaal. Voer uit vanuit de hoofdmap."""
import io
import re
import subprocess
import tomllib
import zipfile
from urllib.parse import urlsplit, parse_qs
from playwright.sync_api import sync_playwright

pad = "producten/blender-gewrichten/uitgave/click_joints-0.1.14.zip"
with zipfile.ZipFile(io.BytesIO(subprocess.check_output(["git","show","HEAD:"+pad]))) as z:
    naam, = [n for n in z.namelist() if n.endswith("blender_manifest.toml")]
    url = tomllib.loads(z.read(naam).decode())["website"]
assert url == "https://dortus.com/click-joints/"


def lees(link):
    return subprocess.check_output(["curl","-fsSL","--max-time","20",link], text=True)


bron = lees(url)
bestanden = {"/dortus.css": ("text/css", lees("https://dortus.com/dortus.css")),
             "/click-joints/landing.js": ("application/javascript", lees(url+"landing.js")),
             "/utm-door.js": ("application/javascript", lees("https://dortus.com/utm-door.js"))}
tekst = ('<p class="demo-line">Already using Free? '
         '<a href="#compare">Compare Free, Pro and Studio</a>. '
         'Choose Studio to sell your figures.</p>')
proef, aantal = re.subn(r'<p class="demo-line">.*?</p>', tekst, bron)
assert aantal == 1


def lokaal(route):
    u = urlsplit(route.request.url)
    if u.hostname != "dortus.com":
        return route.abort()
    if u.path == "/click-joints/":
        return route.fulfill(content_type="text/html", body=html)
    if u.path in bestanden:
        soort, inhoud = bestanden[u.path]
        return route.fulfill(content_type=soort, body=inhoud)
    route.abort()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
    for breedte in (320, 390, 1366):
        knoppen = []
        for variant, html, suffix in (("live",bron,""), ("proef",proef,""),
                                      ("controle",bron,"?utm_source=blender")):
            p = browser.new_page(viewport={"width":breedte,"height":800})
            p.route("**/*", lokaal)
            p.goto(url+suffix)
            assert p.locator("#from-blender").is_visible() == bool(suffix)
            if not suffix:
                knop = p.locator('#pro a[href*="gumroad.com/l/click-joints-pro"]').first
                knoppen.append(knop.get_attribute("href"))
                print(breedte, variant, "bovenrand koopknop", round(knop.bounding_box()["y"]))
            if variant == "proef":
                link = p.locator("#pro .demo-line a")
                assert link.is_visible()
                assert link.evaluate("a=>a.parentElement.scrollWidth<=a.parentElement.clientWidth")
                link.click(timeout=4000)
                assert p.url.endswith("#compare")
                opties = p.locator('#compare a[href*="gumroad.com/l/click-joints-pro"]')
                ids = [parse_qs(urlsplit(h).query)["option"][0]
                       for h in opties.evaluate_all("lijst=>lijst.map(a=>a.href)")]
                assert set(ids) == {"1mHrvgaPRTHFGYM4QWZSCA==","Lzd8uGgbNKd3Wcu8rV1RBQ=="}
            p.close()
        assert knoppen[0] == knoppen[1]
    browser.close()
