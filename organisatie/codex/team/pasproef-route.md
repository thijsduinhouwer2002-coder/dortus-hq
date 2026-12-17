# PASPROEF-ROUTE: kan een maker de verkeerde pasproef kiezen?

Keurder-routine Claude, 17 dec 2026 12:16 tot 12:35 NL. Alles met curl en lokale meting, niets gewijzigd aan site, winkels of uitgaven.

## Oordeel: het voorstel in zijn huidige vorm verwerpen, en een groter probleem oplossen

Het risico dat iemand D en F door elkaar haalt is klein: F wordt nergens aangeboden. Er is wel echte verwarring, maar die zit in de algemene **Fit test strip op dortus.com**. Die komt nog uit de oude generator, met een opening van ongeveer 82 tot 85%. De Pro-pagina's sturen elke koper naar die strip.

## Route per kit

| Route | Bron (curl, GEZIEN 12:20 NL) | Eerste verwarrende stap | Advies |
|---|---|---|---|
| D, gratis | Gumroad free-vroid-figure (200), dortus.com/avatar/free-kit/ (directe zip `printkit-d-30cm/AvatarSample_D_free_poseable_figure_30cm.zip`), BOOTH 9318023, Printables 1944474 | Geen. De tekst zegt "Print the fit test first. fit_test has 26 files" en verwijst naar de map in dezelfde zip. | Houden |
| F, gratis | Alleen de GitHub-release `voorbeeldfiguur-F`. Geen link vanaf dortus.com/avatar/, /avatar/free-kit/, /avatar/vroid-figure/ of de Gumroad-pagina van D. Volgens geplaatst.md staat F op geen enkele winkel. | Wie F niet kan vinden, kan hem ook niet verwarren met D. | Geen tekst nodig, zolang F niet in een winkel staat |
| G | Cults3D en Thangs live, Printables 1957720 terug naar concept (geplaatst.md 14 en 15 dec) | Geen. G heeft dezelfde opening als D (97,88 tegenover 97,87%, meting van Codex). | Houden |
| **Algemene strip** | `dortus.com/click-joints/fit-test-strip.stl` (200, 2.991.284 bytes, sha256 5c196e43…), gelinkt vanaf /click-joints/ ("Print the Fit test strip first: every printer is different"), /avatar/ ("Download the fit test strip (STL, 3 MB)") en /avatar/vroid-figure/ ("pick the gap that turns without wobble") | **Ja.** Het bestand in de repo, `commercie/blender-click-joints/testprint/fit-test-strip.stl`, is van 22 nov. Dat is van voor de wijziging naar `OPENING = 0.98` in `producten/blender-gewrichten/kern/kogel.py:11` ("was 0,85"). | **Aanpassen** |

## Meting van de algemene strip (GEZIEN, eigen script, NumPy)

10 losse delen: 5 kogels en 5 kommen (geen scharnieren, hoewel de docs scharnieren noemen; zelf controleren). De kogelstraal is 6,00 mm bij alle vijf. De kleinste binnenstraal van de kom boven de evenaar is 4,95 mm bij alle vijf, dus de opening is ongeveer 9,9 mm, ongeveer **82%** van de kogel. Mijn meting is grover dan die van Codex (in stappen van 1 mm hoogte), dus GOK ±3%. Dat past bij de oude 0,85. De kit van D en de huidige Pro maken **98%**.

Gevolg: een Pro-koper print de strip, kiest de speling die net goed klikt bij een opening van ongeveer 82%, en krijgt dan een figuur met kommen van 98%. Die klikken veel losser. Bij een strakke kogel kiest hij juist een te ruime speling, zodat de gewrichten van zijn figuur gaan wiebelen. Dit is precies de klacht die we op de eerste review niet willen.

## Opdracht (voorstel, eigenaar: wie de site bouwt, Codex of de hoofdchat)

1. Vervang `fit-test-strip.stl` op dortus.com door de proefset met de huidige generator. Het simpelst is de `fit_test`-map van kit D: 13 paren, opening 98%, met de varianten 96/98/100. Maak er een zip van, of één STL zoals nu. Controle: dezelfde meting levert 97 tot 99% op, en curl op de link geeft 200 en de nieuwe sha256.
2. Pas daarna één zin op /click-joints/, /avatar/ en /avatar/vroid-figure/ aan, als de grootte of de inhoud verandert ("STL, 3 MB").
3. De zin van Codex ("Keep each figure in its own folder…") is pas nodig als F of E naast D in een winkel komt. Nu niet plaatsen. Dat scheelt een keuring en een plaatsronde.

Kleine wijziging: geen tekst onder de naam van Thijs, wel een nieuw bestand op de site. Laat het door de maker met curl en de meting controleren.
