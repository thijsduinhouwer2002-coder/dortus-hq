"""Maakt een kort adres voor een filmpje, zodat we per filmpje bezoek, kliks en verkopen zien.

Gebruik: python3 commercie/filmpjes/filmlink.py <woord> [product] [map van repo dortus]
Voorbeeld: python3 commercie/filmpjes/filmlink.py helmet
  maakt dortus.com/helmet, dat doorstuurt naar /click-cuts/ met utm_source=film-helmet.

Waarom een kort adres: links in de beschrijving en reacties van YouTube Shorts zijn niet aanklikbaar. Zet het adres dus
in beeld en in de beschrijving. Kies een woord dat je in het filmpje ziet. Zelfde filmpje op YouTube en TikTok: neem twee
woorden als je de twee los wilt meten. Daarna: commit in repo dortus, en lees de cijfers in meters/bronnen.md, "Per filmpje".
"""
import re, sys
from pathlib import Path

PAGINA = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="robots" content="noindex" />
  <meta name="referrer" content="no-referrer" />
  <meta http-equiv="refresh" content="0; url={doel}" />
  <title>Dortus</title>
</head>
<body style="background:#1d1426;color:#fff4e0;font:18px sans-serif;padding:24px">
  <p><a style="color:#ffd25c" href="{doel}">Go to {product}</a></p>
</body>
</html>
"""


def main():
    woord = sys.argv[1] if len(sys.argv) > 1 else ""
    product = sys.argv[2] if len(sys.argv) > 2 else "click-cuts"
    site = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).resolve().parents[3] / "dortus"
    if not re.fullmatch(r"[a-z0-9]{2,20}", woord):
        sys.exit("Woord: alleen kleine letters en cijfers, 2 tot 20 tekens.")
    if not (site / product / "index.html").exists():
        sys.exit(f"{site / product} bestaat niet.")
    if (site / woord).exists() or (site / f"{woord}.html").exists():
        sys.exit(f"dortus.com/{woord} bestaat al. Kies een ander woord.")
    doel = f"/{product}/?utm_source=film-{woord}&amp;utm_medium=video&amp;utm_campaign={product}"
    (site / woord).mkdir()
    (site / woord / "index.html").write_text(
        PAGINA.format(doel=doel, product=product.replace("-", " ").title()), encoding="utf-8", newline="\n")
    print(f"dortus.com/{woord} -> {doel.replace('&amp;', '&')}")


if __name__ == "__main__":
    main()
