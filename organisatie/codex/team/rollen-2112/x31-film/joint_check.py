"""B1: de gratis check op dortus.com met hetzelfde figuur. python3 joint_check.py avatar.glb uit.png
Telt niet mee in onze meter: umami staat uit en het telscript wordt niet geladen. Het figuur blijft in deze browser (de pagina uploadt niets)."""
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=2, locale="en-US"); c.add_init_script("localStorage.setItem('umami.disabled','1')")
    c.route("**/analytics.amami.dev/**", lambda r: r.abort()); g = c.new_page(); g.goto("https://dortus.com/click-joints/joint-check/", wait_until="load"); g.set_input_files("#kies", sys.argv[1])
    g.wait_for_function("!document.querySelector('#uit').hidden && document.querySelector('#lijst').children.length > 0", timeout=200000); g.wait_for_timeout(1500)
    print("uitslag:", g.inner_text("#lijst").replace("\n", " | ")); print("kop:", g.inner_text("#kop"))
    g.evaluate("document.querySelector('#beeld').scrollIntoView({block:'center'})"); g.wait_for_timeout(600); g.screenshot(path=sys.argv[2]); b.close()
