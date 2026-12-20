"""Lokale kopproef op de Blender-ingang. Geen externe kliks.
https://playwright.dev/python/docs/network
"""
from shutil import which
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright
from toets_proknoppen import lees, varianten

SITE = "https://dortus.com"
PAD = "/click-joints/"
BRON = "?utm_source=blender&utm_medium=addon-prefs"
OUD = "You have the free Click Joints. Pro does the whole figure in one click."
NIEUW = "On a supported rig, Pro tries to place up to nine joints in one click."


PRO = "https://duinhouwer8.gumroad.com/l/click-joints-pro"
LABEL = "Selling your own prints? Studio ($49) includes commercial rights. Compare with Personal ($19)."


def controleer_link(knop, opties, naam):
    url = urlsplit(knop.get_attribute("href"))
    assert url._replace(query="").geturl() == PRO
    q = parse_qs(url.query)
    assert q["utm_source"] == ["blender"] and q["utm_medium"] == ["addon-prefs"]
    optie, = q["option"]
    assert opties[optie] == naam
    return q


def studio_route(pagina, blok, knop, opties, *, toetsenbord=False):
    assert blok.locator('a[href="#compare"]').count() == 0
    oud = knop.bounding_box()["y"]
    blok.locator(".cta").evaluate("""(el, label) => {
        const link = document.createElement("a");
        link.href = "#compare";
        link.textContent = label;
        el.after(link);
    }""", LABEL)
    link = blok.get_by_role("link", name=LABEL, exact=True)
    assert link.is_visible() and knop.bounding_box()["y"] == oud
    assert link.evaluate("el => Array.from(el.getClientRects()).every(r => r.left >= 0 && r.right <= innerWidth)")
    controleer_link(knop, opties, "Personal")
    if toetsenbord:
        # https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html
        knop.focus()
        for _ in range(blok.locator("a").count()):
            pagina.keyboard.press("Tab")
            if link.evaluate("el => el === document.activeElement"):
                break
        else:
            raise AssertionError("Vergelijkingslink onbereikbaar vanaf Personal")
        pagina.keyboard.press("Enter")
        pagina.wait_for_url("**#compare", timeout=3000)
    else:
        link.click()
    assert urlsplit(pagina.url).fragment == "compare"
    tabel = pagina.locator("#compare")
    assert tabel.count() == 1
    assert "Pro Personal" in tabel.inner_text()
    personal = tabel.locator('[data-umami-event="koop-gumroad-pro"]')
    assert personal.is_visible() and "$19" in personal.inner_text()
    controleer_link(personal, opties, "Personal")
    studio = tabel.locator('[data-umami-event="koop-gumroad-studio"]')
    assert studio.is_visible() and "$49" in studio.inner_text()
    assert controleer_link(studio, opties, "Studio")["utm_content"] == ["studio"]
    if toetsenbord:
        stappen = []
        for stap in range(1, tabel.locator("a").count() + 1):
            pagina.keyboard.press("Tab")
            assert tabel.locator("a:focus").count() == 1
            if personal.evaluate("el => el === document.activeElement"):
                stappen.append(stap)
            if studio.evaluate("el => el === document.activeElement"):
                stappen.append(stap)
                break
        assert len(stappen) == 2 and studio.evaluate("el => el === document.activeElement")
        print("Tab na Enter naar Personal en Studio", stappen)
    studio.scroll_into_view_if_needed()
    assert studio.evaluate("""el => {
        const r = el.getBoundingClientRect();
        return document.elementFromPoint(r.x+r.width/2, r.y+r.height/2)?.closest('a') === el;
    }""")


def vergelijktekst(pagina):
    # Zelfde beperking als bij de kop, apart getest op de bestaande vergelijking.
    tabel = pagina.locator("#compare")
    intro = tabel.locator(".section-head p")
    regel = tabel.get_by_text("Figure from rig: the whole figure in one click", exact=True)
    oud = "Pro does the whole figure from its rig."
    assert oud in intro.inner_text() and regel.count() == 1
    links = tabel.locator("a")
    doelen = links.evaluate_all("links => links.map(a => a.outerHTML)")
    assert doelen and tabel.inner_text().lower().count("whole figure") == 2
    intro.evaluate("(el, tekst) => el.textContent = tekst", intro.inner_text().replace(
        oud, "On a supported rig, Pro tries to place up to nine joints. Some may be skipped."))
    regel.evaluate("(el, tekst) => el.textContent = tekst", "Figure from rig: One click to try placing up to nine joints on a supported rig.")
    personal = tabel.locator(".plan").filter(has_text="Pro Personal")
    assert "on a supported rig" in personal.locator("li").filter(has_text="Figure from rig").inner_text()
    assert "whole figure" not in tabel.inner_text().lower()
    assert "Some may be skipped." in tabel.inner_text()
    assert doelen == links.evaluate_all("links => links.map(a => a.outerHTML)")
    assert tabel.evaluate("""el => [el, ...el.querySelectorAll('p, li, .plan, .btn')].every(e =>
        e.scrollWidth <= e.clientWidth + 1 && e.getBoundingClientRect().right <= innerWidth + 1)""")
    print("Vergelijking zonder volledige plaatsingsbelofte,", len(doelen), "links gelijk")


def telefoonroute(browser, lokaal, blok, opties):
    # Manifestlink in producten/blender-gewrichten/KAART.md (#639).
    # https://www.rfc-editor.org/rfc/rfc6068#section-2
    pagina = blok.page
    gevallen = [
        (BRON, False), (BRON, True),
        ("?utm_source=blender&utm_medium=site", False),
        (BRON + "&utm_campaign=demo", False),
        (BRON + "&utm_campaign=self-link", False),
        (BRON + "&utm_medium=site", False),
        ("?utm_medium=addon-prefs&utm_source=blender", False),
        ("?utm_source=blender", False),
    ]
    for nummer, (query, verwacht) in enumerate(gevallen):
        if nummer:
            pagina.goto(SITE + PAD + query)
        knop = blok.locator('a[data-umami-event="mail-link"]')
        assert knop.is_visible()
        if nummer:  # eerste geval is de ongewijzigde referentie
            knop.evaluate("""(el, [bron, doel]) => {
                if (location.search !== bron) return;
                const url = new URL(el.href);
                url.searchParams.set("body", doel);
                el.href = url.href.replaceAll("+", "%20");
            }""", [BRON, SITE + PAD + BRON + "&utm_campaign=self-link"])
        mail = urlsplit(knop.get_attribute("href"))
        assert mail.scheme == "mailto" and not mail.path and not mail.netloc
        velden = parse_qs(mail.query, keep_blank_values=True)
        assert set(velden) == {"subject", "body"} and velden["subject"] == ["Click Joints Pro"]
        doel, = velden["body"]
        assert doel == SITE + PAD + (BRON + "&utm_campaign=self-link" if verwacht else "")
        # Nieuw browserprofiel per doel, zonder sessionStorage van de telefoon.
        pc = browser.new_page(service_workers="block")
        pc.route("**/*", lokaal)
        pc.goto(doel)
        assert pc.locator("#from-blender").is_visible() == verwacht
        for event, naam in (("pro", "Personal"), ("studio", "Studio")):
            link = pc.locator(f'#compare [data-umami-event="koop-gumroad-{event}"]')
            if verwacht:
                assert controleer_link(link, opties, naam)["utm_campaign"] == ["self-link"]
            else:
                url = urlsplit(link.get_attribute("href"))
                assert url._replace(query="").geturl() == PRO
                q = parse_qs(url.query)
                assert q.get("utm_source") != ["blender"]
                optie, = q["option"]
                assert opties[optie] == naam
        pc.close()
    pagina.goto(SITE + PAD + BRON)
    print("Telefoon naar pc:", len(gevallen), "routes met beide licenties goed")


def proef():
    opties = varianten(lees(PRO))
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
            if breedte in (320, 390):
                telefoonroute(browser, lokaal, blok, opties)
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
            kop.evaluate("(el, tekst) => el.textContent = tekst", OUD)
            studio_route(pagina, blok, knop, opties)
            print(breedte, "Personal en Studio met Blender-bron OK")
            pagina.goto(SITE + PAD + BRON)
            pagina.reload()
            vergelijktekst(pagina)
            kop.evaluate("(el, tekst) => el.textContent = tekst", NIEUW)
            studio_route(pagina, blok, knop, opties, toetsenbord=True)
            assert kop.inner_text() == NIEUW
            assert "Some may be skipped." in pagina.locator("#compare").inner_text()
            pagina.close()
        browser.close()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Voer uit zonder -O")
    proef()
