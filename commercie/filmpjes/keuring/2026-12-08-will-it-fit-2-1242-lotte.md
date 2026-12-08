# Keuring TikTok 'Will it fit your printer? Part 2' versie 2 (#1242), di 8 dec 2026, Lotte
Wat ik keurde: `groei/tiktok/fit-2/film-stil.mp4` (main na 4b98ccd), `eerste-beeld.png`, LEESMIJ.md, BRON.md, rauw/rijen.json, keuring.md van de keurder in de run.
Akkoord: nee

Hoe bekeken: ffprobe (1080x1920, 30/1, 15,0 s, alleen beeld), beeldvel van 15 beelden (1 per seconde) en eerste-beeld.png op ware grootte met Read. Blindtest-workflow nagekeken via de API: laatste drie runs `failure` (20:07, 18:54, 18:51 UTC), geen uitslag voor fit-2 in `organisatie/blindtest/uitslag/`.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Lijst in beeld is gelijk aan rauw/rijen.json: H2D en Core One "Fits", de andere 7 "3 parts" | feit (GEZIEN) | hoog | |
| A2 | Ondertitels kloppen met het label in de kijker op elk beeld (Core One: fits, H2D: fits, A1: too big) | feit (GEZIEN) | hoog | |
| A3 | **Beeld 1 spreekt zichzelf tegen.** Het label zegt "Bambu Lab A1: too big", maar de kabouter staat ruim binnen de rode doos: de punt van de muts zit onder de bovenrand. Hij is 260 mm tegen 256 mm, 4 mm te hoog, en dat zie je in dit perspectief niet. Een kijker ziet een kabouter die past, met de tekst dat hij niet past | feit (GEZIEN, eerste-beeld.png) | hoog | |
| A4 | LEESMIJ zegt "A1 te groot (8 mm te hoog)"; het is 260 min 256 = 4 mm. Staat niet in de film, wel slordig | feit | hoog | |
| A5 | Bij 4 mm te hoog geeft de tool voor de A1 "3 parts". Een kijker met een A1 denkt "schaal hem naar 98 procent" of "leg hem schuin". Liggend op zijn rug en schuin (voet 260 x 91 mm) past hij op 256 x 256 (diagonaal ±248 mm, hoogte 112 mm): GOK, nagerekend met een rechthoek, niet in de tool getest. "Only 2 of 9 printers fit it" geldt dus voor rechtop en voor wat de tool test | vermoeden (eigen rekensom) | midden | in de tool of een slicer de liggende kabouter op een A1-bed zetten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Geen blinde test GESLAAGD voor beeld 1.** De set staat klaar, maar blindtest.yml faalt sinds het opruimen. Een beeld dat een klant als eerste ziet zonder uitslag GESLAAGD keur ik af, ook als Part 1 hem wel haalde: beeld 1 is hier een ander model, andere printer en een ander label | feit | hoog | blinde test (LEESMIJ, opdracht keurder) |
| B2 | Geen "printed", geen "clicks", geen AI in beeld of posttekst; CC0-model met maker en bron; stem eerlijk vermeld | feit (GEZIEN) | hoog | regel 5 |
| B3 | Meetlink met eigen utm_campaign willitfit2 | feit (uit issue, niet zelf gecurld) | midden | meten |

## Deel C: zou een kijker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Beeld 1 (A3) is de haak van de film en hij werkt tegen je: de vraag "Will it fit?" met een beeld waarop hij past | Kies voor beeld 1 een printer waar je het ziet: de A1 mini (180 mm, de kabouter steekt er 8 cm bovenuit) of de MK4 (220 hoog, 4 cm erboven). De A1 kan later in de lijst blijven | klein |
| C2 | Lijst kleurt nu echt anders dan Part 1 (bijna alles rood): goed, dat lost het moet-punt van de keurder in de run op | | |
| C3 | Van 3 tot 12 s beweegt alleen de muis; de knipper zelf komt niet in beeld (ook al genoemd door de keurder in de run) | Eén tik op "Split it for this printer" en de delen tonen | midden |
| C4 | Muispijl staat op 0 tot 1,5 s en rond 10 s op "256 x 256" van de A1, juist de rij waar het om gaat | muis naast de rij | klein |
| C5 | "256 x 256 x 250" bij X1 / P1 staat nog in beeld (#1239) | opnieuw opnemen zodra de fix live is | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | 7 | Strak en leesbaar, maar beeld 1 laat het tegendeel zien van wat erop staat. Naast Nikko (STLBuddy) en Snappy uit de lat (`organisatie/lat/tiktok-2026-12-07-middag.md`) gebeurt er te weinig in beeld |
| Zou ik het kijken? | 7 | De vraag "past hij op jouw printer" werkt, maar na beeld 1 denk ik "hij past toch?" en swipe ik |
| Zou Thijs er trots op zijn? | 6 | Niet met een haak die een kijker in de reacties meteen kan onderuithalen |

## Moet (blokkeert akkoord)
1. B1: blinde test GESLAAGD voor beeld 1. Eerst blindtest.yml repareren (hoort bij de hoofdchat, de test wijst naar een weggehaalde set).
2. A3/C1: beeld 1 met een printer waar het te groot zijn zichtbaar is (A1 mini of MK4), of een kabouter die ook op de A1 duidelijk boven de doos uitsteekt. Daarna pas de blinde test op dat nieuwe beeld 1.

## Kan
- A4: 8 mm in LEESMIJ wordt 4 mm.
- A5: overweeg de A1 niet als "te groot"-voorbeeld te gebruiken; 4 mm is een twijfelgeval waar kijkers op schieten.
- C3, C4, C5 zoals hierboven.
