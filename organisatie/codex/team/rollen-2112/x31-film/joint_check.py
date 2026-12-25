"""B1: de gratis check op dortus.com met hetzelfde figuur. python3 joint_check.py avatar.glb uit.png
Telt niet mee in onze meter: umami staat uit en het telscript wordt niet geladen. Het figuur blijft in deze browser (de pagina uploadt niets).
De pagina staat geen losse scripttekst toe (Content Security Policy), dus wachten gaat met locators, niet met wait_for_function (dat ging mis in run 3).
Lukt het niet, dan staat de reden in uit.png.fout.txt; nakijken.py laat die zien."""
import os, sys, traceback
from playwright.sync_api import sync_playwright
GLB, UIT = sys.argv[1:3]; zegt = []


def maak(p):
    b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None); c = b.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=2, locale="en-US")
    c.add_init_script("localStorage.setItem('umami.disabled','1')"); c.route("**/analytics.amami.dev/**", lambda r: r.abort()); g = c.new_page(); g.on("pageerror", lambda e: zegt.append(f"pagina: {e}"))
    try:
        g.goto("https://dortus.com/click-joints/joint-check/", wait_until="load", timeout=60000); g.set_input_files("#kies", GLB)
        g.locator("#uit:not([hidden]) #lijst li").first.wait_for(state="visible", timeout=200000); g.wait_for_timeout(1200)
        print("uitslag:", g.inner_text("#kop"), "|", g.inner_text("#lijst").replace("\n", " | "))
        g.mouse.move(640, 300); d = g.locator("#beeld").bounding_box(); g.mouse.wheel(0, d["y"] - max(20, (720 - d["height"]) / 2)); g.wait_for_timeout(900); g.screenshot(path=UIT)
    except Exception:
        zegt.append("stand op de pagina: " + g.locator("#stand").inner_text(timeout=2000)); raise
    finally: b.close()


for poging in (1, 2):
    try:
        with sync_playwright() as p: maak(p)
        if os.path.exists(UIT + ".fout.txt"): os.remove(UIT + ".fout.txt")
        sys.exit(0)
    except Exception as e:
        traceback.print_exc(); open(UIT + ".fout.txt", "w", encoding="utf-8").write(f"poging {poging}: {str(e)[:600]}\n" + "\n".join(zegt)[:600] + "\n")
sys.exit(1)
