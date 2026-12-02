# Keuring Click Joints itch.io-plakkaart en twee omslagen, 02-12-2026, automatische keurder
Wat ik keurde: commit a955e688f (producten/blender-gewrichten/winkel/plak-itchio.md, de twee omslagscripts en vier PNG's die ik niet kon zien)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De beschrijving van de gratis pagina past bij de gratis functies in ontwerp en changelog: kogel en pen, bereik in graden, passingring, Auto, exploded view, Maak gesloten, STL en 3MF. | Feit | Hoog | Tekst naast CHANGELOG.md gelegd. |
| 2 | De Pro-tekst (scharnier met eindstop, Figure from rig, presets, proefstrip) komt overeen met wat architectuur.md aan de betaalde build toeschrijft. Dat de zip 1.2.12 en de gratis zip 0.1.4 is, kon ik niet nalopen. Het ontwerp keurt hooguit Pro 1.2.8 en de changelog stopt bij 0.1.2. | Vermoeden | Midden | De keuringen van 1.2.12 en 0.1.4, en `GELIJK aan de geteste zip` uit het bouwscript. |
| 3 | De gratis pagina stuurt naar `dortus.com/click-joints/#fit-test` met "Print the Fit test strip first". In architectuur.md hoort de proefstrip bij de betaalde build. Of dit een gratis printbaar bestand is, staat niet in de tekst. | Vermoeden | Laag | Die pagina openen en kijken of het kaartje gratis te downloaden is. |
| 4 | De prijs klopt niet met ontwerp.md ($12, lanceerprijs $9). Het plakkaart noemt $19 en zegt dat dit gezien is op Gumroad (`price_cents 1900`). Ik nam dat over zonder het zelf na te lopen. | Feit (tegenstrijdig, ontwerp oud) | Midden | Ontwerp.md bijwerken of de huidige prijs laten bevestigen. |
| 5 | Op de Pro-omslag staat "Knee stops at 135°". Dat valt binnen het bereik van het scharnier (30° tot 150°) en volgt volgens het script uit een bestaand beeld. | Vermoeden | Midden | De bron `held-knie-r4` bekijken. |
| 6 | Het plakkaart zegt zelf "WACHT op de blinde test van beide omslagen en op Daan". Er is geen uitslag meegestuurd. | Feit | Hoog | Een uitslag GESLAAGD in `organisatie/blindtest/` voor beide sets. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De blinde test voor beide omslagen ontbreekt. Het plakkaart noemt de sets, maar er staat geen uitslag. | Feit | Hoog | Eerste klantbeeld: eerst blinde test, anders akkoord nee. |
| 2 | Geen testbestand is aangepast. Alle bestanden zijn ruim onder 400 regels (het grootste is 173). architectuur.md is niet nodig, want er is geen add-onwijziging. | Feit | Hoog | Tests, regelgrens, architectuur.md. |
| 3 | Er staat een bedrijfsmailadres in plak-itchio.md. Het is bewust gepubliceerd contact van de winkel en geen privégegevens. Sleutels of wachtwoorden zag ik niet. | Feit | Hoog | Geen persoonsgegevens. |
| 4 | Cijfers hebben bijna overal een label: GEZIEN voor de concurrentieprijzen, GOK voor de $16,25 netto per verkoop. Die som klopt. | Feit | Hoog | Cijfers met GEZIEN, DERDEN of GOK. |
| 5 | De omslagen zijn gebouwd uit bestaande renders en inpainting, niet uit nieuw AI-beeld. De AI-verklaring voor itch.io is als keuze aan Thijs voorgelegd, niet stilgelaten. | Feit (volgens de tekst) | Midden | Geen AI-beeld, eerlijk blijven. |
| 6 | De scripts lezen lettertypes uit `/mnt/skills/...`, een pad buiten de repo. Een ander systeem kan de omslag zo niet opnieuw maken. | Feit | Hoog | Reproduceerbaarheid. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie alleen de scripts, geen beelden. Dit zijn vermoedens uit de code.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Op 315x250 (zoals itch.io in lijsten toont) worden de pillen ongeveer 11 px hoog en het kniebijschrift ongeveer 9 px. Dat is waarschijnlijk niet leesbaar. | Pillen en bijschrift groter, of schrappen op de kleine maat. | Klein |
| 2 | De lijn van de Pro-inzet naar de knie is met "GOK ±8 px" geplaatst. Hij kan naast de knie landen. | De omslag bekijken op 630x500 en de positie meten. | Klein |
| 3 | De gratis omslag legt een zwart vlak over de oude kop en pillen en wist de rand met een verloop. Dat kan zichtbare randen geven. | Bekijken met Read of in de blinde test. | Klein |
| 4 | Pro en gratis gebruiken dezelfde opbouw (donker, kop links, pillen, inzet). Naast elkaar in de lijst vallen ze waarschijnlijk niet uit elkaar. | Kleur of beeld per pagina laten verschillen, mits de blinde test het toelaat. | Midden |

## Deel C: is het goed genoeg?
Voor beide omslagen is geen blinde test beschikbaar, en ik kan zelf geen beeld beoordelen. Ik geef daarom geen cijfers: die zouden verzonnen zijn. Zonder uitslag GESLAAGD is het akkoord altijd nee.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te geven | Geen beeld gezien. Vergelijken met BedSplit en LayerMechanic Pin & Socket Maker (Pro) en BedSplit Lite (gratis) moet via de blinde test. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te geven | Zelfde reden. |
| Zou Thijs er trots op zijn? | Niet te geven | Zelfde reden. Daan heeft het nog niet beoordeeld. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Beide omslagen (`itchio-pro-omslag-r1` en `itchio-gratis-omslag-r1`) hebben geen blinde test met uitslag GESLAAGD. Het plakkaart zegt het zelf. Draai de blinde test (sets `click-joints-pro-itchio-omslag` en `click-joints-itchio-omslag`) en leg de uitslag vast.
2. De kwaliteitscijfers van deel C ontbreken, omdat nog niemand de beelden heeft gezien. Daan of de blinde test moet ze invullen, en elk cijfer onder 8 betekent opnieuw nee.

**Kan**
1. Controleer of de proefstrip achter `#fit-test` gratis te downloaden is. Anders hoort de zin niet op de gratis pagina.
2. Werk de prijs in ontwerp.md bij naar $19, of vermeld dat het oud is.
3. Controleer op 315x250 of de pillen en het kniebijschrift leesbaar zijn.
4. Controleer of de lijn naar de knie op de Pro-omslag echt bij de knie uitkomt.
5. Zet de lettertypes in de repo of beschrijf in de scripts waar ze vandaan komen.
6. Bevestig de zips (1.2.12 en 0.1.4) met het bouwscript en de sha256 zoals in het plakkaart staat, voor je plakt.

---
Automatische keurder, model `claude-sonnet-5-5`, 31250 tokens in, 6009 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
