# V10 · Gewrichtencheck in het Japans, met deelbeeld · do 24 dec 2026 · CONCEPT, eerst keuren
**Uitslag:** `v10-check-ja.patch` staat klaar op site-commit c56a97a en past daar schoon op. Niets geplaatst of gecommit.
**Wat erin zit**
- `/ja/click-joints/joint-check/`: eigen Japanse tekst en `teksten.js` met alle zinnen en meldingen. De rekendelen, `pagina.js` en `pagina.css` worden gedeeld met de Engelse pagina, dus een verbetering geldt meteen voor beide.
- `pagina.js`: alle zinnen staan nu in een lijst bovenin. Zonder `teksten.js` is alles Engels, precies als eerst.
- Deelbeeld 1200 x 630, Engels en Japans. De rondjes zijn de echte uitslag van de check op VRoid-figuur G bij 30 cm: 8 waarschijnlijk, nek niet (GEZIEN, vandaag gedraaid). Pro deed op G hetzelfde (LEESMIJ van de check). "3D render" staat erop.
- hreflang heen en terug, sitemap, taalknop op beide pagina's, en een link vanaf `/ja/avatar/` en `/ja/click-joints/vroid/`.
- Knoppen: gratis versie en Pro (¥3.000, GEZIEN op BOOTH) gaan naar BOOTH; `/ja/click-joints/free/` bestaat nog niet. De uitleg voor broeken is alleen Engels; dat staat erbij.

**Getoetst (GEZIEN)**
- `d57-controle.py links`: 175 pagina's, 5626 links, 0 fouten.
- `test-pagina.js` en `test-kunst.js` (21 van 21) goed op de nieuwe `pagina.js`.
- `v10-check-ja/test-ja.js`: Engels in 77 standen letter voor letter gelijk aan de oude pagina; Japans 50 zinnen, nergens Engels; elke melding vertaald; id's en hreflang gelijk.

**Let op**
1. De opdracht zei "90 figuren, 79 goed". Het zijn 90 gewrichten op 10 figuren; zo staat het er ook.
2. Niet in een browser gezien (geen Chrome). Na live een keer openen op telefoon en computer, met een echte .vrm.
3. Niet door een moedertaalspreker gelezen.
4. De bron in `producten/blender-gewrichten/gewrichten-check/pagina.js` heeft deze lijst nog niet (en wel E53, dat uit staat). Zet hem over voordat iemand die bron weer naar de site kopieert, anders wordt de Japanse pagina Engels. Gaat E53 aan, dan moeten die zinnen ook nog in het Japans.

**Daarna:** `v10-mogulive.md` keuren, datum invullen, insturen. Beeld opnieuw maken: `python v10-check-ja/maak_og.py UITMAP`.
