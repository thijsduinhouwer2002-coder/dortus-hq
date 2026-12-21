# Keuring antwoord aan Greatestmoon (Proto 9), 2026-12-21, aparte keurder (Claude)
Wat ik keurde: commercie/antwoorden/2026-12-21-greatestmoon.md (mailtekst tussen de ```-blokken)
Akkoord: nee (één moet-punt; na die ene zin is het akkoord, zonder nakeuring van de rest)

Bron voor elk getal: `curl -s https://dortus.com/click-joints/docs/` op 21 dec, GEZIEN:
- "it starts at 60% of the narrowest width of the mesh at the cut (rounded to 0.5 mm) and goes down in steps of 0.5 mm, to at least 2 mm, until the fit is Good fit. If no size gives Good fit, it takes the largest Tight one"
- "Good fit: The thinnest wall around the joint is 1.5 mm or more." / "Tight: Wall between 0.8 and 1.5 mm." / "Too thin: Wall under 0.8 mm ... Not cut."
- "it tries three bend ranges, 30, 25 and 20 degrees, and uses the largest one that still gives Good fit"
- "Bends ±N°: ... Never more than the chosen range (30, 25 or 20) and never more than the smallest measured direction."
- "A hinge with an end stop at 90, 115 or 135 degrees"
- "Type a diameter when you want a specific size, for example to match a ball you already printed."
`python3 organisatie/controle/check.py` op de kaart: "Controle openbare repo: OK".

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Oprechte dank staat er twee keer, kort, zonder verdediging ("You're right about the printer", "I understand why they look fragile"). Voldoet. | feit | hoog | tekst r20, r22, r24, r28 |
| A2 | "we don't have one ourselves" staat erin, eerlijk en zonder uitvlucht. Voldoet. | feit | hoog | r22 |
| A3 | 60%, 1.5 mm, 90/115/135 kloppen letterlijk met de docs. | feit | hoog | curl docs hierboven |
| A4 | "You can also type a larger diameter yourself." De docs zeggen "Type a diameter ... specific size", niet "larger". Auto begint al bij de grootste maat (60%) en zakt tot Good fit; een grotere bal maakt de wand dunner, dus Tight of Too thin (niet gesneden). Als antwoord op "gewrichten lijken fragiel" suggereert de zin een oplossing die de docs niet geven en die de wand juist zwakker maakt. Dat is meer beloven dan getest (regel 5). | feit (docs), gevolg voor sterkte is vermoeden | hoog | docs: Too thin "Not cut"; Auto start bij 60% |
| A5 | "goes down until the wall around the joint is at least 1.5 mm": vereenvoudigd. Volgens de docs stopt het ook bij 2 mm, en lukt Good fit niet, dan neemt het de grootste Tight (wand 0.8 tot 1.5 mm). Niet onwaar als doel, wel te stellig. | feit | midden | docs "If no size gives Good fit, it takes the largest Tight one" |
| A6 | "A ball joint bends 20 to 30 degrees": de docs geven ±N per kant en "never more than the smallest measured direction", dus het kan ook onder 20 uitkomen. Klein, en de zin "depending on what the model allows" vangt het grotendeels af. | feit | midden | docs "Bends ±N°" |
| A7 | Geen licentie, geen nieuwe functie, geen v1.3. "I'll look at how those are designed" is een lichte toezegging om te kijken, geen productbelofte. Toelaatbaar. | feit | midden | r24 |
| A8 | Kort (7 korte alinea's), persoonlijk, ondertekend "Thijs, Dortus". Voldoet. | feit | hoog | r30 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "snap", "clicks", "holds a pose", "whole figure", "we printed", "not print tested". | feit | hoog | claimlijst A1, C3; CLAUDE.md regel 5 |
| B2 | Geen teststrip aangeboden; geen nekhoek genoemd. | feit | hoog | claimlijst B3, A4 |
| B3 | Pro-scharnieren genoemd met de docs-getallen, niet als verkooppraat; hij heeft Pro al. Geen B1/B2-overtreding (geen scharnier aan de gratis versie toegeschreven). | feit | hoog | claimlijst B1, B2 |
| B4 | Geen bedragen, geen persoonsgegevens; alleen een openbare gebruikersnaam in de kop van de kaart. check.py OK. | feit | hoog | CLAUDE.md regel 2 |
| B5 | Getallen in de kaart gemarkeerd als GEZIEN met bron. | feit | hoog | regel 5 |
| B6 | "I" en "we" door elkaar ("I asked for", "we don't have one"). Leest natuurlijk voor een eenmanszaak met merknaam; geen regelbreuk. | feit | laag | stijl |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een maker die kritiek geeft, wil horen dat het landt; de toon doet dat zonder kruiperig te worden. | niets nodig | klein |
| C2 | De getallenalinea is de langste en technisch; voor een maker van 15 cm-figuren is dat juist relevant, maar "starts at 60% ... goes down until" leest als handleiding. | Eén zin minder mechaniek kan, niet verplicht. | klein |
| C3 | Het kopieerpunt krijgt alleen "I'll keep it in mind"; een tikje vlak maar eerlijk, en er is niets te beloven. | mag zo blijven | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Vergeleken met hoe goede solo-makers op kritiek reageren (kort, dank, erkennen, één concreet feit): dit zit op dat niveau. Eén zin (A4) haalt het onderuit tot die weg is. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als ontvanger voel ik me gehoord en krijg ik echte getallen in plaats van verdediging. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk over de printer, geen opsmuk; past bij de regel eerlijk en niet verdedigen. |

## Moet (blokkeert akkoord)
1. Schrap of herschrijf "You can also type a larger diameter yourself." De docs zeggen alleen "Type a diameter when you want a specific size"; Auto begint al bij de grootste maat (60%), en een grotere bal maakt de wand dunner (Tight, of Too thin en dan niet gesneden). Als antwoord op "fragiel" belooft deze zin een oplossing die niet getest is. Toegestaan: de zin weglaten, of letterlijk naar de docs: "You can also type a diameter yourself, but a bigger ball leaves a thinner wall around it."

## Kan (mag later)
1. "goes down until the wall around the joint is at least 1.5 mm" → bijvoorbeeld "goes down until the wall around it is 1.5 mm or more, where the model allows". Zie A5.
2. "A ball joint bends 20 to 30 degrees" → "A ball joint bends up to 30 degrees each way, less where the model is thin". Zie A6.
3. "I'll look at how those are designed" is een kleine toezegging; laat staan alleen als iemand het ook echt bekijkt.

## Nakeuring 21 dec
Nakeuring door een aparte keurder (Claude, skill keuren), 21 dec 19:58 NL. Docs opnieuw met curl gelezen (https://dortus.com/click-joints/docs/). check.py op de kaart: OK.
Akkoord: ja

| Moet | Opgelost | Citaat uit de kaart nu |
|---|---|---|
| 1 diameter-zin | ja | "You can type a diameter yourself, but a bigger ball leaves a thinner wall around it." Letterlijk de toegestane vorm; geen oplossing meer beloofd. Docs: "Type a diameter when you want a specific size" en "Tight: Wall between 0.8 and 1.5 mm ... the wall is thin. Try a thicker spot or a smaller diameter." |

Kan-punten, getoetst tegen de docs:
- Kan 1 ja: "goes down until the wall around it is 1.5 mm or more, where the model allows". Docs: "goes down ... until the fit is Good fit. If no size gives Good fit, it takes the largest Tight one"; "Good fit: The thinnest wall around the joint is 1.5 mm or more." Klopt.
- Kan 2 ja: "A ball joint bends up to 30 degrees each way, less where the model is thin". Docs: "tries three bend ranges, 30, 25 and 20 degrees" en "Bends ±N° ... never more than the smallest measured direction." Klopt.
- 60% en 90, 115, 135: letterlijk in de docs (curl).

Nieuwe fouten: geen.
- Klein (kan, vermoeden): "On a 15 cm figure" staat niet in de feiten van de kaart. Klopt het met zijn mail (zijn figuurmaat), dan prima; zo niet, "On a small figure" schrijven. Stond al in de eerste versie en werd toen niet bekritiseerd.

| Vraag | Cijfer |
|---|---|
| Ziet het er top uit? | 8 |
| Zou ik het zelf kopen of bekijken? | 8 |
| Zou Thijs er trots op zijn? | 8 |
Open moet-punten: geen.
