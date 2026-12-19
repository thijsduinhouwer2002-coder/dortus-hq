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
        const knop = link('gids', '#results', 'See which joints Pro skipped');
        knop.className = gids.className;
        gids.replaceWith(knop);
        const p = document.querySelector('[data-umami-event="results-demo"]').parentElement;
        const [voor, na] = p.textContent.split('Want to see yours first?');
        if (!na || !na.includes('We only show')) throw Error('Controleer de brontekst');
        p.replaceChildren(voor, link('tabel', '#compare-table', 'Compare Free and Pro'),
                          '. ' + na.slice(na.indexOf('We only show')));
    } else {
        document.querySelector('.demo-line').replaceChildren(
            'Pro needs a rig for automatic placement. Results vary by model. ',
            link('boven', '#results', 'See which joints worked and which were skipped'));
        const box = document.querySelector('#pro-demo');
        box.querySelector('h3').textContent = 'Does your character have a rig?';
        box.querySelector('p').textContent =
            'Pro uses bones to place joints automatically. Without a rig, try one joint at a time in Free.';
        const knop = link('gratis', '#install', 'Try one joint in Free');
        knop.className = 'btn';
        box.querySelector('a').replaceWith(knop);
        document.querySelector('[data-umami-event="twijfel-demo"]').replaceWith(
            link('vraag', '#results', 'Check the sample results'));
    }
}"""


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
                links = p.locator('a[data-umami-event^="zelfkeuze-"]')
                assert links.count() == aantal
                for knop in links.all():
                    knop.evaluate("a => {if (a.closest('details')) a.closest('details').open = true}")
                    doel = knop.get_attribute("href")
                    assert doel in ("#results", "#install", "#compare-table")
                    assert p.locator(doel).count() == 1
                    knop.click(timeout=4000)
                    assert p.url == SITE + pad + doel and p.locator(doel).is_visible()
                    assert knop.evaluate("a => a.getBoundingClientRect().right <= innerWidth + 1")
                print(breedte, pad, aantal, "routes OK,", len(voor), "Pro-links behouden")
                p.close()
        browser.close()


if __name__ == "__main__":
    proef()
