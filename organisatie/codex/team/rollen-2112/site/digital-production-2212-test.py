"""Offline toets, voer uit met het pad van een schone dortus-site op origin/main.
Vereist Python 3, Playwright, Chromium en git. Geen checkout, browserprofiel of netwerk nodig.
"""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright

SITE = Path(sys.argv[1]).resolve()
PATCH = Path(__file__).with_name("digital-production-2212.patch")
BASE = "https://dortus.com/click-joints/"
DP = "?van=digitalproduction&utm_source=digitalproduction.com"
CONTROLS = [
    DP + "&utm_medium=news&utm_campaign=review",
    DP + "&utm_medium=email",
    "?utm_source=blender&utm_medium=addon-prefs&utm_campaign=pro",
    "", "?utm_source=other", "?utm_source=digitalproduction.com",
]
FILES = ["utm-door.js", "sale-2212.js", "dortus.css", "click-joints/index.html",
         "click-joints/pro-opening.js", "click-joints/pro-opening.css"]


def source(path):
    return subprocess.check_output(["git", "show", "origin/main:" + path], cwd=SITE)


def route_test(browser, width, query, files):
    page = browser.new_page(viewport={"width": width, "height": 844}, service_workers="block")

    def serve(route):
        url = urlsplit(route.request.url)
        path = url.path.lstrip("/")
        if path == "click-joints/":
            path += "index.html"
        if url.hostname != "dortus.com" or path not in files:
            return route.abort()
        mime = {".js": "application/javascript", ".html": "text/html", ".css": "text/css"}
        return route.fulfill(content_type=mime[Path(path).suffix], body=files[path])

    page.route("**/*", serve)
    page.goto(BASE + query)
    links = page.locator('a[href*="gumroad.com/l/click-joints-pro"]').evaluate_all("""
        els => els.map(a => {
            a.dispatchEvent(new Event('mousedown', {bubbles:true}));
            return [a.href, a.getBoundingClientRect().width > 0];
        })
    """)
    page.close()
    return links


if __name__ == "__main__":
    before = {path: source(path) for path in FILES}
    with tempfile.TemporaryDirectory() as work:
        script = Path(work) / "utm-door.js"
        script.write_bytes(before["utm-door.js"])
        subprocess.run(["git", "apply", str(PATCH.resolve())], cwd=work, check=True)
        after = {**before, "utm-door.js": script.read_bytes()}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        for width in [390, 1440]:
            for query in [DP, *CONTROLS]:
                old, new = [route_test(browser, width, query, files) for files in (before, after)]
                assert len(old) == len(new) > 0
                if query != DP:
                    assert old == new, query
                    continue
                visible = 0
                choices = set()
                for (u, shown), (v, now) in zip(old, new):
                    x, y = urlsplit(u), urlsplit(v)
                    assert x._replace(query="") == y._replace(query="") and shown == now
                    params = parse_qs(x.query, keep_blank_values=True)
                    assert params["utm_source"] == ["digitalproduction.com"]
                    assert "utm_medium" not in params and "utm_campaign" not in params
                    assert parse_qs(y.query, keep_blank_values=True) == dict(
                        params, utm_medium=["referral"], utm_campaign=["click-joints-article"])
                    if shown:
                        visible += 1
                        choices.update(params.get("option", []))
                assert visible and len(choices) == 2
                print(width, visible, "zichtbare links,", len(old), "totaal")
            print(width, len(CONTROLS), "controles gelijk")
        browser.close()
