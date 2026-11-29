# Keuring blender-gewrichten (docs bij #526), 29-11-2026, automatische keurder
Wat ik keurde: commit 4a1c3b65d (881370f..4a1c3b6), alleen KAART.md, architectuur.md en winkel/pro-volgende.md. De code (main 31b86cd) en de toetsen zitten niet in deze wijziging.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De KAART-regel zegt dat Figure from rig nu elk Mixamo-voorvoegsel leest (`mixamorig3:`, `mixamorig_`, `Armature_mixamorig:`). | Feit dat dit er beschreven staat. Vermoeden dat het klopt. | midden | De code in `betaald/rig.py` (`kant_en_kern`, `herken`) en het log van run 46266292873. |
| 2 | "51 namen 0 FOUT, zonder de fix 6 FOUT" en "e2e groen in 4.2.23, 5.2.3 en 5.3.0" staan als GEZIEN. Ik kan de run niet openen. | Vermoeden | midden | Run 46266292873 bekijken en `e2e/toets_namen.py` lezen. |
| 3 | De winkelregel in pro-volgende.md is begrijpelijk en eerlijk. Hij belooft alleen wat #526 oplost en noemt 1.2.12 als vast. | Feit | hoog | n.v.t. |
| 4 | De documentatie spreekt zichzelf niet tegen: 1.2.12 blijft 06d47ad, de fix gaat mee na 1.2.12, en de keuring van Daan (#538) staat als open. | Feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | architectuur.md is bijgewerkt met de naamregels, de grens met bpy en de toetsen. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | De nieuwe bewering over Mixamo Rig (README met cookie-fout) heeft nu een bron: DERDEN, met zip-versie, link en pad naar het eigen bronbestand. | Feit | hoog | cijfers met GEZIEN/DERDEN/GOK |
| 3 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | geen persoonsgegevens |
| 4 | Of er een test is aangepast om te slagen, kan ik hier niet zien. De toetsbestanden zitten niet in de diff. De tekst zegt dat dezelfde 51 namen zonder fix 6 FOUT geven, wat tegen aanpassen pleit. | Vermoeden | midden | tests niet aangepast om te slagen |
| 5 | architectuur.md en KAART.md bestaan uit zeer lange regels, dus de ±400 regels zeggen weinig. Ik kan het aantal niet zien. | Vermoeden | laag | bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen, alleen interne documentatie en een conceptregel voor de volgende Pro-uitgave. Ik kan er geen oordeel over spelen of beeld geven. | Bij de code van #526: eerst een rig met `mixamorig7:` laden en kijken of de lijst met gewrichten er echt staat. | klein |

## Deel C: is het goed genoeg?
Geen beeld, video, winkelpagina of spel in deze wijziging, dus geen cijfers en geen blinde test. De Engelse regel in pro-volgende.md is alleen een concept voor een latere tekstronde. De klantkeuring van de uitgave zelf valt onder #538 (Daan).

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer bij Daan #538 dat run 46266292873 echt groen is en dat `e2e/toets_namen.py` niet is versoepeld. Deze keuring kan dat niet zien.
- Laat architectuur.md en KAART.md niet verder uitgroeien in lange regels. Splits ze op als ze de ±400 regels naderen.
- Zet de FAQ-vraag over de cookie-fout in de eerstvolgende tekstronde, zoals pro-volgende.md al van plan is.

---
Automatische keurder, model `claude-sonnet-5-5`, 22787 tokens in, 3030 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
