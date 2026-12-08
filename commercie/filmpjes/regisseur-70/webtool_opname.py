#!/usr/bin/env python3
"""Regisseur 70 (#1060, ma 7 dec 2026): echte schermopname van de live knip-webtool (https://dortus.com/tools/split/).
Chromium met gewone browserbalk onder Xvfb 1920x1080 (paginaschaal 1,25), echte X-muis en kliks met XTest (de pagina
krijgt gewone muisinvoer van X, niet van playwright), scherm met mss op een vaste klok van 30 beelden per seconde
(loopt de pc achter, dan herhaalt hij het laatste beeld, zodat er altijd precies 30 per seconde zijn).
Playwright opent alleen de pagina en leest waar de knoppen staan. Elke stap heeft een naam in film.json["delen"].
    DISPLAY=:99 python3 webtool_opname.py <uitmap>"""
import json
import math
import os
import random
import subprocess
import sys
import threading
import time

import mss
from playwright.sync_api import sync_playwright
from Xlib import X
from Xlib import display as xdisplay
from Xlib.ext import xtest

UIT = sys.argv[1] if len(sys.argv) > 1 and __name__ == "__main__" else "/tmp/webtool-opname"
os.makedirs(UIT, exist_ok=True)
URL = os.environ.get("TOOL_URL", "https://dortus.com/tools/split/")
FPS, SW, SH, DPR = 30, 1920, 1080, 1.25
D = xdisplay.Display()
MUIS = {"x": 1500, "y": 900}
film = {"fps": FPS, "url": URL, "delen": {}, "kliks": [], "metingen": {}, "echt": True}
K = {"t0": None, "n": 0, "stop": False, "ff": None}
random.seed(70)


def log(t):
    print(f"[web] {t}", flush=True)


# ------------------------------------------------------------------ opname op vaste klok
def tijd():
    return 0.0 if K["t0"] is None else time.monotonic() - K["t0"]


def deel(naam):
    film["delen"][naam] = round(tijd(), 3)
    log(f"deel {naam} {tijd():.2f}")


def vanger():
    sct = mss.MSS() if hasattr(mss, "MSS") else mss.mss()
    mon = sct.monitors[0]
    ff = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{mon['width']}x{mon['height']}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "14", "-pix_fmt", "yuv420p",
         "-f", "mpegts", os.path.join(UIT, "scherm-ruw.ts")], stdin=subprocess.PIPE)
    dm = xdisplay.Display()
    mf = open(os.path.join(UIT, "muis.txt"), "w", buffering=1)
    K["t0"] = time.monotonic()
    laatst, herhaald = None, 0
    while not K["stop"]:
        doel = K["n"] / FPS
        nu = time.monotonic() - K["t0"]
        if nu < doel:
            time.sleep(doel - nu)
        laatst = sct.grab(mon).raw
        p = dm.screen().root.query_pointer()
        # achter op de klok: dit beeld zo vaak schrijven als er beelden te laat zijn, de klok blijft 30 per seconde
        keer = max(1, int((time.monotonic() - K["t0"]) * FPS) - K["n"])
        herhaald += keer - 1
        for _ in range(keer):
            ff.stdin.write(laatst)
            mf.write(f"{K['n'] / FPS:.4f} {p.root_x} {p.root_y}\n")
            K["n"] += 1
    ff.stdin.close()
    ff.wait()
    film["metingen"]["beelden"] = K["n"]
    film["metingen"]["herhaald"] = herhaald
    log(f"opname klaar: {K['n']} beelden, {herhaald} herhaald")


# ------------------------------------------------------------------ echte muis
def xzet(x, y):
    xtest.fake_input(D, X.MotionNotify, x=int(round(x)), y=int(round(y)))
    D.sync()
    MUIS["x"], MUIS["y"] = x, y


def zacht5(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def glij(x, y, duur=None, boog=1.0, knop=None):
    """Zoals een hand: versnellen, afremmen, kleine boog; op echte tijd, 120 stapjes per seconde."""
    x0, y0 = MUIS["x"], MUIS["y"]
    d = math.hypot(x - x0, y - y0)
    if duur is None:
        duur = max(0.28, min(0.75, 0.22 + d / 2400.0))
    nx, ny = ((-(y - y0) / d, (x - x0) / d) if d > 0 else (0.0, 0.0))
    b = min(34.0, d * 0.07) * boog * random.choice((1, -1))
    t0 = time.monotonic()
    while True:
        t = min(1.0, (time.monotonic() - t0) / duur)
        e = zacht5(t)
        s = math.sin(math.pi * e) * b
        xzet(x0 + (x - x0) * e + nx * s, y0 + (y - y0) * e + ny * s)
        if t >= 1.0:
            break
        time.sleep(1 / 120)


def klik(k=1):
    xtest.fake_input(D, X.ButtonPress, k)
    D.sync()
    time.sleep(0.07)
    xtest.fake_input(D, X.ButtonRelease, k)
    D.sync()
    film["kliks"].append(round(tijd(), 3))


def wiel(omhoog, keer, tussen=0.07):
    for _ in range(keer):
        k = 4 if omhoog else 5
        xtest.fake_input(D, X.ButtonPress, k)
        xtest.fake_input(D, X.ButtonRelease, k)
        D.sync()
        time.sleep(tussen)


def sleep(dx, dy, duur):
    """Linkerknop vast en slepen (draaien in de 3D-weergave)."""
    xtest.fake_input(D, X.ButtonPress, 1)
    D.sync()
    time.sleep(0.05)
    glij(MUIS["x"] + dx, MUIS["y"] + dy, duur, boog=0.2)
    time.sleep(0.05)
    xtest.fake_input(D, X.ButtonRelease, 1)
    D.sync()


def schuif(dx, dy, duur):
    """Rechterknop vast en slepen (de 3D-weergave verschuiven)."""
    xtest.fake_input(D, X.ButtonPress, 3)
    D.sync()
    time.sleep(0.05)
    glij(MUIS["x"] + dx, MUIS["y"] + dy, duur, boog=0.15)
    time.sleep(0.05)
    xtest.fake_input(D, X.ButtonRelease, 3)
    D.sync()


# ------------------------------------------------------------------ pagina naar schermpunten
class Pagina:
    def __init__(self, pg):
        self.pg = pg

    def boven(self):
        ih = self.pg.evaluate("innerHeight")
        return SH - ih * DPR

    def vak(self, sel):
        b = self.pg.locator(sel).bounding_box()
        y0 = self.boven()
        return (b["x"] * DPR, y0 + b["y"] * DPR, b["width"] * DPR, b["height"] * DPR)

    def punt(self, sel, fx=0.5, fy=0.5):
        x, y, w, h = self.vak(sel)
        return (x + w * fx, y + h * fy)


def wacht_op(pg, js, timeout=30000):
    """Peilt de pagina (geen wait_for_function: de CSP van de pagina staat geen eval toe)."""
    t0 = time.monotonic()
    while not pg.evaluate("() => " + js):
        if time.monotonic() - t0 > timeout / 1000:
            raise TimeoutError(js)
        time.sleep(0.1)


def lijst_meten(x, onder):
    """Blauwe regel (gekozen printer) in de open lijst: (regelhoogte, midden). Valt terug op de maat van proef 1."""
    sct = mss.MSS() if hasattr(mss, "MSS") else mss.mss()
    top = int(onder)
    im = sct.grab({"left": int(x) - 100, "top": top, "width": 200, "height": 300})
    rijen = []
    for yy in range(im.height):
        blauw = 0
        for xx in range(0, im.width, 10):
            r, g, b = im.pixel(xx, yy)
            if r < 70 and 80 < g < 130 and b > 180:
                blauw += 1
        rijen.append(blauw >= 12)
    if any(rijen):
        y0 = rijen.index(True)
        y1 = y0
        while y1 + 1 < len(rijen) and (rijen[y1 + 1] or any(rijen[y1 + 1:y1 + 8])):
            y1 += 1
        h = y1 - y0 + 1
        if 25 <= h <= 60:
            return float(h), top + (y0 + y1) / 2
    log("lijst niet gemeten, maat van proef 1")
    return 39.0, onder + 39 * 1.55


def naar_en_klik(pag, sel, naam, fx=0.5, fy=0.5, voor=0.25, na=0.3):
    x, y = pag.punt(sel, fx, fy)
    glij(x + random.uniform(-3, 3), y + random.uniform(-2, 2))
    time.sleep(voor)
    deel(f"knop {naam}")
    klik()
    time.sleep(na)


def scrol_naar(pg, y, duur=0.9):
    """Rustig scrollen met het muiswiel van X (echte invoer). Gesloten lus: eerst één wielklik meten (Chromium scrolt
    soepel en de stap hangt af van de schaal), dan de rest in gelijke klikken, dan bijsturen tot de plek klopt."""
    def stil():
        vorig, t0 = pg.evaluate("scrollY"), time.monotonic()
        while time.monotonic() - t0 < 1.5:
            time.sleep(0.08)
            nu = pg.evaluate("scrollY")
            if abs(nu - vorig) < 0.5:
                return nu
            vorig = nu
        return vorig
    nu = stil()
    if abs(y - nu) < 30:
        return
    wiel(y < nu, 1, 0.05)
    na = stil()
    stap = max(20.0, abs(na - nu))
    rest = int(round(abs(y - na) / stap))
    if rest > 0:
        wiel(y < na, rest, max(0.04, duur / rest))
    for _ in range(6):
        nu = stil()
        if abs(y - nu) <= stap / 2:
            break
        wiel(y < nu, 1, 0.05)


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(headless=False, args=[
            "--window-position=0,0", f"--window-size={int(SW / DPR)},{int(SH / DPR)}",
            f"--force-device-scale-factor={DPR}", "--no-first-run", "--test-type", "--disable-infobars",
            "--hide-crash-restore-bubble", "--lang=en-US", "--enable-unsafe-swiftshader"])
        ctx = b.new_context(no_viewport=True, accept_downloads=True, locale="en-US")
        pg = ctx.new_page()
        pg.goto(URL, wait_until="networkidle")
        pag = Pagina(pg)
        # pagina zo zetten dat het hele formulier en de weergave in beeld staan (zoals iemand die naar "Split" scrolt)
        pg.evaluate("window.scrollTo(0, document.getElementById('tool').offsetTop - 10)")
        wacht_op(pg, "document.fonts.status === 'loaded'")
        time.sleep(2.0)
        film["metingen"]["boven"] = pag.boven()
        film["metingen"]["form"] = pag.vak("#form")
        film["metingen"]["weergave"] = pag.vak("#view")
        xzet(1540, 760)
        th = threading.Thread(target=vanger)
        th.start()
        while K["t0"] is None:
            time.sleep(0.01)
        try:
            verloop(pg, pag)
        finally:
            K["stop"] = True
            th.join()
            b.close()
            with open(os.path.join(UIT, "film.json"), "w") as f:
                json.dump(film, f, indent=1)
    log(json.dumps(film["metingen"], ensure_ascii=False))


def verloop(pg, pag):
    if True:
        time.sleep(1.2)
        deel("start")
        # 1. voorbeeldzwaard
        naar_en_klik(pag, "#example", "voorbeeld", fx=0.55, voor=0.35)
        wacht_op(pg, "document.getElementById('size').textContent.includes('Model')", 30000)
        deel("model geladen")
        film["metingen"]["model"] = pg.locator("#size").text_content()
        film["metingen"]["bestand"] = pg.locator("#fileinfo").text_content()
        time.sleep(0.9)
        # 2. printer: lijst open, langs de namen, A1 kiezen
        x, y = pag.punt("#printer", 0.45)
        glij(x, y)
        time.sleep(0.25)
        deel("knop printer")
        klik()
        time.sleep(0.5)
        deel("printerlijst")
        film["metingen"]["printerlijst_vak"] = pag.vak("#printer")
        sh = pag.vak("#printer")[3]
        # de lijst van Chromium staat onder het vak; de gekozen regel (A1) is blauw. Die zoeken in het scherm, zodat het
        # ook klopt als het lettertype van de lijst anders is (Actions). Proef 1 (ma 7 dec 16:31): regels van 39 px.
        regel, a1 = lijst_meten(x, y + sh / 2)
        film["metingen"]["lijst"] = [regel, a1]
        ly0 = a1 - regel                           # midden van de eerste regel (A1 mini)
        glij(x - 20, ly0 + regel * 4, 0.75)       # langs de lijst naar beneden (Prusa MK4)
        time.sleep(0.45)
        glij(x - 40, ly0 + regel * 1, 0.5)        # terug naar Bambu Lab A1
        time.sleep(0.4)
        deel("knop A1")
        klik()
        time.sleep(0.6)
        film["metingen"]["printer"] = pg.evaluate("document.getElementById('printer').selectedOptions[0].text")
        # 3. Split to fit. Sinds di 8 dec staat het vak "Split Pro" boven de knop, dus de knop valt onder het scherm:
        #    eerst met het wiel omlaag (muis boven het formulier), na de uitslag weer omhoog naar de weergave.
        boven0 = pg.evaluate("scrollY")
        fx0, fy0, fw0, fh0 = pag.vak("#form")
        glij(fx0 + fw0 * 0.62, min(SH - 160, fy0 + fh0 * 0.5), 0.5)
        time.sleep(0.15)
        deel("omlaag")
        onder = pg.evaluate("(() => { const b = document.getElementById('go').getBoundingClientRect();"
                            " return scrollY + b.bottom - innerHeight + 120; })()")
        if onder > boven0:
            scrol_naar(pg, onder, 0.8)
            time.sleep(0.35)
        naar_en_klik(pag, "#go", "Split", voor=0.4, na=0.1)
        wacht_op(pg, "!document.getElementById('result').hidden", 180000)
        deel("uitslag binnen")
        time.sleep(0.5)
        fx0, fy0, fw0, fh0 = pag.vak("#form")
        glij(fx0 + fw0 * 0.62, min(SH - 160, max(200, fy0 + 200)), 0.45)
        time.sleep(0.1)
        if pg.evaluate("scrollY") > boven0:
            scrol_naar(pg, boven0, 0.8)
            time.sleep(0.4)
        film["metingen"]["go_vak"] = pag.vak("#go")
        deel("delen")
        film["metingen"]["uitslag"] = pg.locator("#sum").text_content()
        film["metingen"]["onder"] = pg.locator("#sub").text_content()
        film["metingen"]["bestanden"] = pg.evaluate(
            "[...document.querySelectorAll('#files li')].map(li => li.textContent)")
        film["metingen"]["weergave"] = pag.vak("#view")
        time.sleep(1.2)
        # 4. draaien in de 3D-weergave
        vx, vy, vw, vh = pag.vak("#view")
        glij(vx + vw * 0.42, vy + vh * 0.62)
        time.sleep(0.2)
        deel("draaien")
        sleep(int(vw * 0.30), -int(vh * 0.06), 2.2)
        time.sleep(0.3)
        glij(vx + vw * 0.36, vy + vh * 0.60, 0.4)
        sleep(int(vw * 0.18), int(vh * 0.04), 1.6)
        time.sleep(0.4)
        # 5. van iets onder kijken, inzoomen en schuiven naar de snede tussen rood en groen (pengat in de onderkant
        #    van rood; standen gezocht in proeven ma 7 dec 16:50)
        glij(vx + vw * 0.5, vy + vh * 0.5, 0.45)
        time.sleep(0.15)
        deel("kantelen")
        sleep(0, -int(vh * 0.16), 0.8)
        time.sleep(0.25)
        deel("inzoomen")
        wiel(True, 26, 0.05)
        time.sleep(0.3)
        schuif(0, int(vh * 0.35), 0.9)
        time.sleep(0.2)
        wiel(True, 8, 0.06)
        time.sleep(0.2)
        deel("dichtbij")
        x, y = MUIS["x"], MUIS["y"]
        glij(x + 60, y - 40, 0.9)
        time.sleep(1.4)
        film["metingen"]["dichtbij_muis"] = [MUIS["x"], MUIS["y"]]
        wiel(False, 34, 0.03)
        time.sleep(0.4)
        # 6. omlaag naar de uitslag en de bestanden
        glij(150, vy + vh * 0.7, 0.6)   # naast de weergave, anders zoomt het wiel de 3D in plaats van de pagina
        deel("scrollen")
        # 8 dec: de uitslag staat nu onder de weergave; zo ver scrollen dat de kop van de uitslag bovenin staat, dan
        # vullen uitslag, zipknop en bestanden de staande uitsnede (niet de lege weergave)
        doel = pg.evaluate("scrollY + document.getElementById('sum').getBoundingClientRect().top - 230")
        scrol_naar(pg, doel, 1.0)
        time.sleep(0.4)
        deel("uitslag")
        sx, sy = pag.punt("#sum", 0.1)
        glij(sx + 40, sy + 8, 0.55)
        time.sleep(0.6)
        fx_, fy_, fw, fh = pag.vak("#files")
        glij(fx_ + fw * 0.35, fy_ + fh * 0.7, 0.8)
        deel("bestanden")
        time.sleep(1.2)
        # 7. zip
        naar_en_klik(pag, "#zip", "zip", voor=0.35, na=0.2)
        deel("zip")
        time.sleep(2.6)
        deel("eind")
        glij(MUIS["x"] + 160, MUIS["y"] - 120, 0.8)
        time.sleep(2.0)
        film["metingen"]["weergave_na_scrol"] = pag.vak("#view")
        film["metingen"]["zipvak"] = pag.vak("#zip")


if __name__ == "__main__":
    main()
