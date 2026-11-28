# Keuring blender-gewrichten, bovenkant Pro-pagina (#418), 28-11-2026 21:15 NL, automatische keurder
Wat ik keurde: commit 165b563 (KAART.md en winkel/plak-bovenkant-418.md)
Akkoord: ja

Dit akkoord geldt alleen voor het opslaan van het concept. Plakken op Superhive of Gumroad mag nog niet: dat wacht op de uitslag van de blinde test en keuring door Daan, zoals de plakkaart zelf zegt.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De opdracht (#418) vraagt om een bovenkant voor rig én STL, een blinde test en een concept-plakkaart. De plakkaart en de KAART-regel staan er, en de plakkaart is duidelijk als CONCEPT gemarkeerd. | Feit | Hoog | n.v.t. |
| 2 | De plakkaart noemt B ("Rigged? One button. Just an STL? Click the knee.") en verwijst voor C naar de set. De tekst van C staat nergens in deze wijziging. | Feit | Hoog | Een kijker van de diff kan C niet nalopen. De uitslag of de set moet hem tonen. |
| 3 | `organisatie/blindtest/sets/click-joints-pro-bovenkant.json` zit niet in deze commit. De commitregel zegt "twee kandidaten", terwijl de set A, B en C heeft (A is de huidige tekst, B en C zijn nieuw). | Vermoeden | Midden | `ls organisatie/blindtest/sets/` laat zien of het bestand al in main staat. |
| 4 | De plakstappen zijn bruikbaar: de volgorde met 1.2.9 en #417, de Gumroad-verschillen en de curl-controles (nul keer "Rig in. Joints out." en één keer de nieuwe eerste zin). | Feit | Midden | Pas na het plakken te bevestigen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De cijfers dragen een label: 114 bezoekers en 1 koper (GEZIEN, hoofdchat), Cleave opent met vier woorden (GEZIEN), "meeste figuurprinters" (GOK), Gumroad-pagina 200 (GEZIEN curl). | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 2 | Er is geen code of test aangeraakt. Alleen een bestandje van 26 regels en één KAART-alinea zijn toegevoegd, dus architectuur.md hoeft niet bij. | Feit | Hoog | Tests, 400 regels, architectuur.md |
| 3 | Persoonsgegevens, sleutels en AI-beeld of -geluid zijn niet gevonden. | Feit | Hoog | Geen persoonsgegevens, geen AI op Steam |
| 4 | De claim "12 maanden updates (staat al op de pagina)" en "Fit test strip (1.2.2)" kan ik hier niet nagaan. | Vermoeden | Laag | Elke bewering moet te controleren zijn |
| 5 | B belooft "Click the knee" voor wie alleen een STL heeft. De fix voor de randgevallen (cursor op de as van een laagpoly lid) zit pas in 1.2.10, nog op de tak. De pagina gaat live met 1.2.9. | Vermoeden | Midden | Geen belofte die de uitgebrachte versie niet waarmaakt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het idee klopt. Het eerste scherm wordt korter, de STL-route komt bovenaan en de release-notes gaan naar onderen. Dat past bij wat Cleave doet. | Laat in de blinde test ook een kandidaat meedoen die alleen een film en één zin heeft, zoals Cleave. | Klein |
| 2 | Een zin met twee routes ("Rigged? ... Just an STL? ...") kan na 30 seconden wat opgesomd klinken. Of hij beter leest dan A weet ik pas uit de blinde test. | De uitslag afwachten. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Het is nog geen klantzichtbaar werk. De winnaar bestaat nog niet en C staat niet in de diff. Vergelijken met Cleave kan pas bij de uitslag. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zelfde reden. |
| Zou Thijs er trots op zijn? | niet te geven | Zelfde reden. |

Zodra een kandidaat wordt geplakt, is een cijfer onder 8 of een blinde test zonder GESLAAGD alsnog Akkoord: nee.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer dat `click-joints-pro-bovenkant.json` bestaat en dat de tekst van C erin staat. Zet C ook kort in de plakkaart.
- Maak de commitregel eerlijk: er zijn drie kandidaten (A, B, C), niet twee.
- Plak B alleen als 1.2.10 (knie op de huid, laagpoly) niet veel later komt dan 1.2.9. Of zet in de tekst alleen wat 1.2.9 waarmaakt.
- Controleer "12 maanden updates" en "Fit test strip 1.2.2" nog bij de bron voor je plakt.

---
Automatische keurder, model `claude-sonnet-5-5`, 20314 tokens in, 4209 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
