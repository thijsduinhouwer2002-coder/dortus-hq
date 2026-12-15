"""Maakt van printgids.md een A4-PDF (matplotlib, geen extra pakketten nodig).

    python3 gids_pdf.py <printgids.md> <uit.pdf>

Kent: # en ## koppen, alinea's, "- " en "1. " lijsten, tabellen met |, beelden ![..](pad, relatief aan de md) en
**vet** (alleen als hele kop van een lijstpunt). Lange regels worden afgebroken.
"""
import os
import re
import sys
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.image as mpimg  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402

MD, UIT = sys.argv[1], sys.argv[2]
BASIS = os.path.dirname(os.path.abspath(MD))
W, H = 8.27, 11.69          # A4 in inch
L, R, T, B = 0.75, 0.75, 0.8, 0.8
PAARS, GRIJS = "#5B2A86", "#333333"


class Pagina:
    def __init__(self, pdf):
        self.pdf = pdf
        self.fig = None
        self.nr = 0
        self.nieuw()

    def nieuw(self):
        if self.fig is not None:
            self.sluit()
        self.fig = plt.figure(figsize=(W, H))
        self.y = H - T
        self.nr += 1

    def sluit(self):
        self.fig.text(W / 2 / W, 0.4 / H, f"Poseable Anime Figure G  ·  page {self.nr}", ha="center",
                      fontsize=7.5, color="#888888")
        self.pdf.savefig(self.fig)
        if os.environ.get("GIDS_PNG"):  # om zelf te bekijken
            self.fig.savefig(os.path.join(os.environ["GIDS_PNG"], f"gids-{self.nr}.png"), dpi=80)
        plt.close(self.fig)

    def ruimte(self, h):
        if self.y - h < B:
            self.nieuw()

    def tekst(self, s, size=10, color=GRIJS, weight="normal", inspring=0.0, na=0.06, breedte=None):
        tekens = breedte or int((W - L - R - inspring) * 72 / (size * 0.52))
        regels = textwrap.wrap(s, tekens) or [""]
        lh = size * 1.45 / 72
        for r in regels:
            self.ruimte(lh)
            self.fig.text((L + inspring) / W, self.y / H, r, fontsize=size, color=color, weight=weight, va="top",
                          family="DejaVu Sans")
            self.y -= lh
        self.y -= na

    def beeld(self, pad, max_h=4.2):
        img = mpimg.imread(pad)
        ih, iw = img.shape[:2]
        bw = W - L - R
        bh = bw * ih / iw
        if bh > max_h:
            bh, bw = max_h, max_h * iw / ih
        self.ruimte(bh + 0.1)
        ax = self.fig.add_axes([(W - bw) / 2 / W, (self.y - bh) / H, bw / W, bh / H])
        ax.imshow(img)
        ax.axis("off")
        self.y -= bh + 0.15

    def tabel(self, rijen):
        breed = [0.42, 0.58]
        for i, rij in enumerate(rijen):
            cellen = [c.strip().replace("`", "") for c in rij]
            stuk = []
            for k, c in enumerate(cellen[:2]):
                tekens = int((W - L - R) * breed[k] * 72 / (8.5 * 0.52)) - 2
                stuk.append(textwrap.wrap(c, tekens) or [""])
            n = max(len(s) for s in stuk)
            lh = 8.5 * 1.4 / 72
            self.ruimte(n * lh + 0.05)
            if i == 0:
                self.fig.patches.append(matplotlib.patches.Rectangle(
                    (L / W, (self.y - n * lh - 0.02) / H), (W - L - R) / W, (n * lh + 0.04) / H,
                    transform=self.fig.transFigure, color="#EFE7F7", zorder=0))
            x = L
            for k, s in enumerate(stuk):
                for j, r in enumerate(s):
                    self.fig.text(x / W, (self.y - j * lh) / H, r, fontsize=8.5, va="top", color=GRIJS,
                                  weight="bold" if i == 0 else "normal", family="DejaVu Sans")
                x += (W - L - R) * breed[k]
            self.y -= n * lh + 0.06


def schoon(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    return s.replace("`", "")


regels = open(MD, encoding="utf-8").read().splitlines()
with PdfPages(UIT) as pdf:
    d = pdf.infodict()
    d["Title"] = "Poseable Anime Figure G, 30 cm: print guide"
    d["Author"] = "Dortus"
    p = Pagina(pdf)
    i = 0
    alinea = []

    def leeg():
        if alinea:
            p.tekst(schoon(" ".join(alinea)), na=0.1)
            alinea.clear()

    while i < len(regels):
        r = regels[i]
        if r.startswith("# "):
            leeg()
            p.tekst(r[2:], size=17, color=PAARS, weight="bold", na=0.12)
        elif r.startswith("## "):
            leeg()
            p.ruimte(0.9)
            p.y -= 0.08
            p.tekst(r[3:], size=12.5, color=PAARS, weight="bold", na=0.06)
        elif r.startswith("!["):
            leeg()
            pad = re.search(r"\((.+?)\)", r).group(1)
            p.beeld(os.path.join(BASIS, pad))
        elif r.startswith("|"):
            leeg()
            rijen = []
            while i < len(regels) and regels[i].startswith("|"):
                cel = regels[i].strip().strip("|").split("|")
                if not set("".join(cel).strip()) <= set("-: "):
                    rijen.append(cel)
                i += 1
            p.tabel(rijen)
            p.y -= 0.08
            continue
        elif r.startswith("- ") or re.match(r"^\d+\. ", r):
            leeg()
            m = re.match(r"^(- |\d+\. )(.*)$", r)
            teken = "•" if m.group(1) == "- " else m.group(1).strip()
            p.ruimte(0.2)
            p.fig.text((L + 0.1) / W, p.y / H, teken, fontsize=10, va="top", color=PAARS, family="DejaVu Sans")
            p.tekst(schoon(m.group(2)), inspring=0.38, na=0.04)
        elif r.startswith("http"):
            leeg()
            p.ruimte(0.3)
            p.fig.text(L / W, p.y / H, r, fontsize=10, color=PAARS, weight="bold", va="top", url=r.strip())
            p.y -= 0.3
        elif r.strip() == "":
            leeg()
        else:
            alinea.append(r)
        i += 1
    leeg()
    p.sluit()
print("[gids] KLAAR", UIT, p.nr, "pagina's")
