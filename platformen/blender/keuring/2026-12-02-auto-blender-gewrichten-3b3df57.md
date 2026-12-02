# Keuring Blendkit-plakkaart Click Joints Pro, 02-12-2026, automatische keurder
Wat ik keurde: commit 3b3df57d0 (producten/blender-gewrichten/KAART.md en winkel/plak-blendkit-pro.md)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De status gaat van "wacht op Daan" naar "klaar om te plakken". Dat past bij de commit ("Daan ja 8, #767") en bij KAART.md, die hetzelfde zegt. | Feit (de teksten spreken elkaar niet tegen) | hoog | Niets nodig. |
| 2 | Het keuringsbestand `platformen/blender/keuring/2026-12-02-plakkaart-blendkit-pro-769.md` en de blindtest-uitslag zitten niet in deze wijziging. Ik kan dus niet zien dat Daan echt "ja" en een 8 gaf. | Vermoeden dat het klopt | midden | Het keuringsbestand openen en kijken of er "Akkoord: ja" en cijfers van 8 of hoger staan. |
| 3 | De plakkaart noemt #767 voor de opdracht en #769 voor de keuring. De commit zegt "Daan ja 8, #767". Waarschijnlijk is #769 het keur-issue, maar het is niet uitgelegd. | Vermoeden | laag | Kijken welk issue de keuring van Daan bevat. |
| 4 | De prijsregel is nu eerlijker: Blendkit geeft 15% korting, de korting is niet uit te zetten, en we doen niet mee aan extra acties. 19 × 0,85 = 16,15 klopt. Dat de korting niet uit te zetten is, staat als DERDEN en ik kan het niet nalopen. | Feit (rekensom), vermoeden (uitzetten) | midden | De pagina https://www.blendkit.com/add-ons-upload-beta/ nalezen. |
| 5 | De downloadlinks wijzen naar `raw.githubusercontent.com/.../main/...jpg`. Of die bestanden op main staan en voor de hoofdchat te openen zijn (de repo kan privé zijn), staat nergens. | Vermoeden | midden | Eén link openen met curl en de statuscode 200 en het bestandstype jpg zien. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alleen markdown, geen code of tests. De architectuur hoeft niet bijgewerkt. | Feit | hoog | Tests en architectuur.md |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens |
| 3 | Bij de cijfers staat GEZIEN, DERDEN of GOK, ook bij de $13 per verkoop (GOK). De sommen 75% van $19 = $14,25 en 4% plus $0,50 kloppen. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De nieuwe zin "geen extra korting" is een keuze van Bram (met herzien na de eerste verkopen) en geen feit. Dat staat er ook zo. | Feit | hoog | Feit los van vermoeden |
| 5 | Het hoofdbeeld heeft de blinde test GESLAAGD volgens de tekst, met pad naar de uitslag. Dat bestand zit niet in deze wijziging. | Vermoeden | midden | Blinde test voor klantbeelden |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik zie alleen tekst en geen beelden, dus ik kan niets zeggen over hoe de pagina eruitziet. De tekstblokken zijn kort en tonen de voordelen (scharnier met eindstop, bereik in graden, teststrip). | Een mens kijkt het eerste scherm van de Blendkit-pagina na het plakken na. | klein |
| 2 | De beelden in blok 3, 5, 7 en 8 zijn 16:9, het hoofdbeeld is vierkant. Of Blendkit dat netjes toont, kan ik niet zien. | Na het plakken de pagina bekijken en de uitsnede controleren. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Ik zie geen beeld. Volgens de tekst gaf Daan een 8 en haalde de blinde test een gemiddelde plek van 1,0. Ik kan dat niet nalopen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Alleen tekst gezien, dus geen oordeel. |
| Zou Thijs er trots op zijn? | geen cijfer | Alleen tekst gezien, dus geen oordeel. |

Beeld en speelplezier keuren Daan en Iris. Daans 8 komt uit de plakkaart en staat niet in de wijziging.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Controleer één van de raw-links met curl voor de hoofdchat gaat plakken (Deel A, 5).
- Leg uit welk issue de keuring bevat: #767 of #769 (Deel A, 3).
- Voeg bij het plakken het keuringsbestand en de blindtest-uitslag toe, zodat een volgende keurder "Daan ja 8" kan nalezen (Deel A, 2).
- Het ja in `ontwerp.md` gaat tot en met Pro 1.2.8. Zet daar ook een regel voor 1.2.12, zodat het akkoord op één plek te vinden is.

---
Automatische keurder, model `claude-sonnet-5-5`, 22146 tokens in, 3626 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
