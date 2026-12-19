"""Interne proef op twee curl-kopieën. Geen publicatie, analytics of echte winkelkliks.
Bronnen: ../praktijk.md en https://playwright.dev/python/docs/network
"""
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright
from toets_proknoppen import lees

SITE = "https://dortus.com"
CJ = "/click-joints/"
DOC = CJ + "docs/"

# Vervang alleen de handmatige demo. Behoud #pro-demo voor bestaande inkomende links.
VARIANT = """docs => {
    function link(event, url, text) {
        const a = document.createElement('a');
        a.href = url;
        a.textContent = text;
        a.dataset.umamiEvent = 'zelfkeuze-' + event;
        a.dataset.umamiEventPagina = docs ? 'click-joints-docs' : 'click-joints';
        return a;
    }
    if (docs) {
        const gids = document.querySelector('[data-umami-event="gids-demo"]');
        const knop = link('gids', '#results', 'See what Pro placed and skipped');
        knop.className = gids.className;
        gids.replaceWith(knop);
        const p = document.querySelector('[data-umami-event="results-demo"]').parentElement;
        const [voor, na] = p.textContent.split('Want to see yours first?');
        if (!na || !na.includes('We only show')) throw Error('Controleer de brontekst');
        p.replaceChildren(voor,
            'Pro looks for familiar bone names. The size and proportions of your figure determine how much room each joint has. ',
            link('tabel', '#compare-table', 'Compare Free and Pro'), '.');
    } else {
        document.querySelector('.demo-line').replaceChildren(
            'Pro reads bone names for automatic placement. On smaller figures, joints may be too close together. ',
            link('boven', '#results', 'See which joints worked and which were skipped'));
        const box = document.querySelector('#pro-demo');
        box.querySelector('h3').textContent = 'Does your character have a rig?';
        box.querySelector('p').replaceChildren(
            'With a supported rig, Pro can place joints automatically. Without a rig, use the six body-part buttons in Pro or ',
            link('gratis', '#install', 'place one joint at a time in Free'), '.');
        const knop = link('vergelijk', '#compare', 'Compare Free and Pro');
        knop.className = 'btn gold';
        box.querySelector('a[data-umami-event="pro-demo-mail"]').replaceWith(knop);
        document.querySelector('[data-umami-event="twijfel-demo"]').replaceWith(
            link('vraag', '#results', 'Check the sample results'));
    }
}"""


def oude_demolink(browser, lokaal, breedte):
    """Open een bestaande deeplink op de gewijzigde HTML vóór enige interactie.
    https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html
    """
    for stappen, doel in enumerate(("#install", "#compare"), 1):
        pagina = browser.new_page(viewport={"width": breedte, "height": 800}, service_workers="block")
        pagina.route("**/*", lokaal)
        pagina.goto(SITE + CJ + "#pro-demo")
        pagina.add_style_tag(content="html {scroll-behavior:auto!important}")
        for _ in range(stappen):
            pagina.keyboard.press("Tab")
        focus = pagina.locator("#pro-demo a:focus")
        assert focus.get_attribute("href", timeout=3000) == doel
        assert focus.evaluate("""a => {
            const r = a.getClientRects()[0];
            return a.contains(document.elementFromPoint(r.left + r.width/2, r.top + r.height/2));
        }""")
        pagina.keyboard.press("Enter")
        assert pagina.url == SITE + CJ + doel
        pagina.close()
        print(breedte, "oude demolink via toetsenbord", doel, "OK")


def proef():
    bestanden = {pad: lees(SITE + pad) for pad in (CJ, DOC, "/styles.css", "/dortus.css")}

    def lokaal(route):
        u = urlsplit(route.request.url)
        if u.hostname == "dortus.com" and u.path in bestanden:
            soort = "text/css" if u.path.endswith(".css") else "text/html"
            return route.fulfill(content_type=soort + "; charset=utf-8", body=bestanden[u.path])
        route.abort()

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        for breedte in (360, 1440):
            for pad, aantal in ((CJ, 3), (DOC, 2)):
                p = browser.new_page(viewport={"width": breedte, "height": 800}, service_workers="block")
                p.route("**/*", lokaal)
                p.goto(SITE + pad)
                oud = p.locator('a[data-umami-event*="demo"]')
                koop = p.locator('a[href*="gumroad.com/l/click-joints-pro"]')
                urls = 'links => links.map(a => a.href)'
                voor = koop.evaluate_all(urls)
                assert voor and oud.count() == aantal
                p.evaluate(VARIANT, pad == DOC)
                assert oud.count() == 0 and koop.evaluate_all(urls) == voor
                assert p.locator("#pro-demo").count() == int(pad == CJ)
                if pad == CJ:
                    origineel = bestanden[CJ]
                    bestanden[CJ] = p.content().encode()
                    try:
                        oude_demolink(browser, lokaal, breedte)
                    finally:
                        bestanden[CJ] = origineel
                links = p.locator('a[data-umami-event^="zelfkeuze-"]')
                assert links.count() == aantal + int(pad == CJ)
                if pad == CJ:
                    box = p.locator("#pro-demo")
                    assert "six body-part buttons" in box.inner_text()
                    assert box.locator('a[href="#install"]').count() == 1
                    assert box.locator('a[href="#compare"]').count() == 1
                    assert p.locator('#compare a[data-umami-event="koop-gumroad-pro"]').count() >= 1
                else:
                    tekst = p.locator('[data-umami-event="zelfkeuze-tabel"]').locator("..").inner_text()
                    assert "We only show" not in tekst and "only the two elbows" in tekst
                    assert "size and proportions" in tekst and "bone names" in tekst
                    assert "both hips" in p.locator("body").inner_text()
                for knop in links.all():
                    knop.evaluate("a => {if (a.closest('details')) a.closest('details').open = true}")
                    doel = knop.get_attribute("href")
                    assert doel in ("#results", "#install", "#compare-table", "#compare")
                    assert p.locator(doel).count() == 1
                    knop.click(timeout=4000)
                    assert p.url == SITE + pad + doel and p.locator(doel).is_visible()
                    assert knop.evaluate("a => a.getBoundingClientRect().right <= innerWidth + 1")
                print(breedte, pad, links.count(), "routes OK,", len(voor), "Pro-links behouden")
                p.close()
        browser.close()


if __name__ == "__main__":
    proef()
