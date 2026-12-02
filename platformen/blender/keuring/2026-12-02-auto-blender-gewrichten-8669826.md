# Keuring Blendkit-hoofdbeeld en plakkaart blender-gewrichten, 02-12-2026, automatische keurder
Wat ik keurde: commit 866982681 (33aba04..8669826), bestanden `producten/blender-gewrichten/KAART.md` en `producten/blender-gewrichten/winkel/plak-blendkit.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging zet alleen de status van de plakkaart van "wacht op de blinde test en Daan" naar "hoofdbeeld GESLAAGD, wacht op Daan (#765)". Plakken blijft geblokkeerd tot er "klaar om te plakken" staat. Dat past bij de regel dat een eerste klantbeeld eerst de blinde test moet halen. | Feit (uit de tekst) | Hoog | n.v.t. |
| 2 | Er staat dat het hoofdbeeld twee keer op plek 1 kwam, met Gemini gemiddeld 1,0. Het uitslagbestand `organisatie/blindtest/uitslag/click-joints-blendkit-vierkant-2026-12-02-0219.md` zit niet in de wijziging. Ik kan de claim dus niet zelf nalezen. | Vermoeden | Midden | Het uitslagbestand openen: staat daar GESLAAGD, set `click-joints-blendkit-vierkant`, plek 1 in beide rondes? |
| 3 | De KAART en de plakkaart zijn onderling consistent: beide noemen #764 (plakken) en #765 (keuring Daan), en beide houden Pro als vervolgstap. | Feit | Hoog | n.v.t. |
| 4 | De 13 blokken met alleen gratis 0.1.4-functies en het ene Pro-blok staan niet in deze diff. Of de winkeltekst klopt met wat 0.1.4 doet, kan ik hier dus niet toetsen. | Vermoeden | Laag | De hele plakkaart naast `CHANGELOG.md` en de gratis zip leggen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests of code aangepast, alleen twee Markdown-bestanden met een paar regels erbij. | Feit | Hoog | Tests niet aangepast, bestanden onder ±400 regels |
| 2 | De cijfers dragen een bron of label: "GEZIEN" bij het hoofdbeeld, DERDEN bij de Blendkit-voorwaarden. De "75%" en de "fair share" waren al gelabeld. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. "Account van Thijs is al ingelogd" is alleen een status. | Feit | Hoog | Geen persoonsgegevens |
| 4 | `architectuur.md` hoeft niet mee, want de add-on is niet veranderd. | Feit | Hoog | architectuur.md bijgewerkt |
| 5 | Het is geen Steam en geen spelerstekst van Hats, dus die regels gelden hier niet. | Feit | Hoog | Geen AI-beeld op Steam, Hats-concept |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Het beeld zelf zit niet in de wijziging. Ik kan er dus niets over zeggen als koper. | Daan keurt het beeld (#765), met het beste Blendkit-voorbeeld van een concurrent ernaast. | klein |
| 2 | "Gemini 1,0" in de commit en op de KAART kan als een cijfer worden gelezen. Het is een gemiddelde plek. | Schrijf het uit: "gemiddelde plek 1,0". | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Ik heb geen beeld gezien, alleen tekst. De blinde test is volgens de tekst GESLAAGD (vermoeden, uitslagbestand niet gezien). Daan moet het beeld nog zien. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | Geen cijfer | Zelfde reden. |

Dit akkoord geldt alleen voor de statuswijziging in de tekst. Het beeld en de winkeltekst zijn hiermee niet goedgekeurd.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer of het uitslagbestand bestaat en GESLAAGD zegt, voor Daan akkoord geeft.
- Schrijf "gemiddelde plek 1,0" in plaats van "Gemini 1,0".
- Plak pas na Daans ja (#765). Leg de 13 blokken dan naast wat 0.1.4 echt doet.

---
Automatische keurder, model `claude-sonnet-5-5`, 19486 tokens in, 3011 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
