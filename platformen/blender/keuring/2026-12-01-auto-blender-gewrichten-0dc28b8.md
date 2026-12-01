# Keuring blender-gewrichten zoekwoord articulated action figure (#648), 01-12-2026, automatische keurder
Wat ik keurde: commits 6285f21..0dc28b8 (0dc28b8ea), bestanden `KAART.md` en `winkel/plak-na-sale-2dec.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit belooft titel, meta en eerste zin met "articulated action figure" op /click-joints/ in tak `claude/na-sale-2dec` (26b3b42). Die wijziging zit in repo dortus en niet in deze diff. Ik zie alleen de beschrijving ervan in twee notities. | Feit (beschrijving), vermoeden (dat de pagina dit echt toont) | midden | `curl` op de preview of `git show 26b3b42 -- click-joints/index.html` met de nieuwe `<title>`, meta en eerste zin. |
| 2 | Een ja van Daan staat in de commit ("Daan ja") en in KAART ("Daan ja 8 (#734)"). Het keuringsbestand zelf kreeg ik niet te zien. | Vermoeden | midden | Het bericht of keuringsbestand #734, met `Akkoord: ja` en de geleverde tekst. |
| 3 | De titel in KAART ("Click Joints: articulated action figures for 3D printing in Blender · Dortus") noemt alleen kogel- en penwerk en geen Pro. Dat past bij de opdracht, die alleen gratis functies belooft in de zoektitel. | Feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het zijn alleen notities. Er is geen code of test aangepast en geen architectuurwijziging nodig. | Feit | hoog | Tests niet aangepast, architectuur.md |
| 2 | In `plak-na-sale-2dec.md` staat nog "Hij bevat twee commits" met alleen `9f53f3c` en `4c8e015`. De tak heeft nu 26b3b42 erbij, dus de lijst is verouderd. Wie plakt kan denken dat er iets niet klopt. | Feit | hoog | Notities kloppen met de werkelijkheid |
| 3 | De tekst "botst nergens" op main 42a11af is niet opnieuw getoetst na de nieuwe commit. Dat is hooguit een vermoeden. | Vermoeden | midden | `git merge-tree` of een proefsamenvoeging op 42a11af |
| 4 | Er staan geen persoonsgegevens, sleutels of nieuwe cijfers in de wijziging. | Feit | hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De titel is ±76 tekens en wordt in Google vermoedelijk afgekapt, zodat "Dortus" en een deel van "in Blender" wegvallen. | Titel korter, bijvoorbeeld "Click Joints: articulated action figures in Blender". | klein |
| 2 | Zoekwoord en eerste zin zelf kan ik niet beoordelen, want ze staan niet in deze diff. | De tekst bekijken in de dortus-diff. | klein |

## Deel C: is het goed genoeg?
Geen beeld, spel of hoofdbeeld in deze wijziging, dus geen blinde test nodig. De winkeltekst zelf zag ik niet. Daarom geef ik geen cijfers en blokkeer ik hier ook niet op. Daan keurde de tekst volgens de notities al, en de dortus-diff moet apart worden gekeurd.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Werk in `plak-na-sale-2dec.md` de regel "Hij bevat twee commits" bij met 26b3b42 (alleen `click-joints/index.html`).
- De tagline voor Extensions in KAART ("Articulated action figures for 3D printing: ball and pin joints and bend range") is ±78 tekens. Vermoedelijk zit de limiet voor het manifest op 64 tekens, dus die moet korter. Controleer dit in de manifestregels voor de eigen keuring.
- Kijk de pagina-wijziging in repo dortus (26b3b42) apart na met `curl` voor het live zetten van 2 dec. Controleer ook of de tak nog zonder conflict op main samengaat.
- Overweeg een kortere paginatitel (zie deel C, rij 1).

---
Automatische keurder, model `claude-sonnet-5-5`, 19200 tokens in, 3378 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
