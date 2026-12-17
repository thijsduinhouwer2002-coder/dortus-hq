# Van de gratis VRoid-kit naar Click Joints Pro

**GEZIEN op 17 december 2026.** De README in [kit D](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm) bevat [deze link](https://dortus.com/avatar/?utm_source=kit-readme&utm_medium=kit). De landingspagina en de Pro-link bovenaan het hoofdgedeelte gaven HTTP 200. De optie in de link komt overeen met Personal in de productgegevens van Gumroad. Geen aankoop uitgevoerd.

**GEZIEN** · De proef gebruikt de drie knoppen uit de opgehaalde HTML en het actuele [script](https://dortus.com/utm-door.js) in een lege lokale Chromium-pagina met onderschepte netwerkverzoeken. Alle negen combinaties hielden de gekozen productoptie. Controleer opnieuw met Python, Playwright en Chromium via onderstaande opdrachten in een tijdelijke map.

```sh
curl -fsSL 'https://dortus.com/avatar/?utm_source=kit-readme&utm_medium=kit' -o route17
curl -fsSL https://dortus.com/utm-door.js -o door17
python3 /pad/naar/kooproute/proef.py
```

| Ingang | Bron | Medium | Campagne | Waar staat de knopnaam? |
|---|---|---|---|---|
| Direct | dortus | avatar | menu, hero of onder | campagne |
| README nu | kit-readme | kit | leeg | utm_content |
| Lokale proef | kit-readme | kit | avatar-d | utm_content |

**GEZIEN** · Het [scorebord](../../controle/scorebord.py) leest voor de verkoopbron alleen utm_source, utm_medium en utm_campaign. De knopnaam valt dus bij de kitroute buiten die rapportage. Het is onbekend welke waarden Gumroad bij een echte betaling teruggeeft. Er is geen bewijs dat bestellingen verloren gaan.

**GOK** · Geef een koper direct naast de gratis onderdelen een visueel voorbeeld van dezelfde omzetting op een andere avatar, met een link naar de bestaande Pro-pagina. Gebruik per kit een vaste campagne zoals avatar-d om betaalde aankopen uit verschillende kits te onderscheiden. Controleer vóór de proef op een bestaande geanonimiseerde transactie of de campagne werkelijk terugkomt. Meet betaalde Pro-aankopen per unieke bezoeker vanuit de kit. Zolang de bron of bezoekersteller ontbreekt, geen conversieclaim of uitrol. Niets gepubliceerd.
