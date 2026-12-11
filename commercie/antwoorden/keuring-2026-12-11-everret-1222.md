# Keuring vervolgmail Pro 1.2.22 aan de Pro-koper met de MakeHuman-mens, 11 dec 2026 18:14, aparte keurder (Claude)
Wat ik keurde: `commercie/antwoorden/2026-12-11-everret-1222.md` (de mail, regel 8 tot 25), tegen de vorige verzonden mail en logs bij Thijs (`dortus-uitgaven/klanten/everret/2026-12-11/`), de scratchpad-logs `run1222/klantM.log`, `klantNB.log`, `b_klantM.log`, de code `producten/blender-gewrichten/click_joints/betaald/rig_dicht.py` en de Gumroad-pagina (curl).
Akkoord: ja, na één kleine wijziging (moet 1)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 1.2.22 is live op Gumroad: de pagina noemt `click_joints_pro-1.2.22.zip`, "1.2.22 is a free update: download it again from your Gumroad library" en de changelog "1.2.22 (11 Dec 2026): Figure from rig on a mesh that is closed but very detailed". "free update ... from your Gumroad library" klopt met de winkel. | Feit (curl 17:13 UTC) | hoog | |
| A2 | Dat hij op Gumroad kocht staat alleen in de opdracht; niet nagekeken in verkoopgegevens (en hoort niet in deze repo). | Vermoeden | midden | Hoofdchat ziet de bestelling op Gumroad voor het versturen. |
| A3 | "Your mesh passes Check mesh": alle drie de logs regel 3 "basicmaleMesh is watertight" / "basicmalenobonesMesh is watertight". | Feit | hoog | |
| A4 | "some cuts lost part of the model" en "1.2.21 gave 7" en "gave none": `zonder-watertight-BasicMale-log.txt` r. 54 "7 joints. Skipped: Right shoulder (...lost part...); Neck (...)", `zonder-watertight-BasicMaleNoBones-log.txt` r. 99 "No joints placed", bijna alles "the cut lost part of the model here". | Feit | hoog | |
| A5 | "does the figure again on a watertight copy by itself ... original mesh stays in the file, hidden": `rig_dicht.py` draait de eerste ronde terug bij minstens één "lost part", maakt `dichte_kopie` (zelfde voxel als Make watertight) en zet `bron.hide_set(True)`. Logs: "[cj-rig] 9 joint(s) lost part of the fine mesh: again on a watertight copy". | Feit | hoog | |
| A6 | 8 gewrichten op het bestand met de MakeHuman-rig, Neck overgeslagen met "the cut lost part of the model here": `klantM.log` r. 128 en `b_klantM.log` r. 128, Blender 5.2.5 LTS, geïnstalleerde code is `rig_dicht.py` met kop "Pro 1.2.22". Het citaat in de mail is letterlijk. | Feit | hoog | |
| A7 | 6 gewrichten op het bestand met de Mixamo-rig, Neck en beide schouders overgeslagen: `klantNB.log` r. 168. | Feit | hoog | |
| A8 | "8 joints, where 1.2.21 gave 7" klopt alleen zonder de Make watertight-stap. De koper kreeg vanmorgen te horen dat 1.2.21 mét die stap ook 8 gaf (plus nek met de hand 9). Hij kan nu lezen dat 1.2.22 meer gewrichten geeft dan zijn huidige werkwijze; in feite is het hetzelfde resultaat, alleen zonder de console-stap. De zin "without Make watertight" staat erboven, dus het is niet onwaar, wel makkelijk verkeerd te lezen. Zelfde voor Mixamo (6 = 6 met de stap). | Feit | hoog | Vorige mail stap 6 ("It placed 8 joints") en Mixamo-alinea ("gave 6 joints"). |
| A9 | "the neck by hand from my last mail still applies": niet opnieuw geprobeerd op 1.2.22 (de bronnen zeggen zelf GOK). Waarschijnlijk klopt het (zelfde mesh, zelfde voxel, delen heten in beide runs naar het origineel), maar het is een belofte die niet getest is. | Vermoeden | midden | De nek met de cursorgetallen uit de vorige mail één keer draaien op de uitkomst van `klantM`, of de zin zachter maken. |
| A10 | "several minutes on your model here": 592 s, 574 s en 381 s in de logs (6 tot 10 minuten); "several minutes" is eerlijk en belooft niets. | Feit | hoog | |
| A11 | "very fine detail can come out a little softer": de kopie is een voxel remesh (`dichte_kopie`); klopt met hoe het werkt. | Feit | hoog | |
| A12 | Foto bij printen en korte review gevraagd; geen bewering dat wij printten of dat het klikt ("If you do print it"). Geen v1.3, geen korting. | Feit | hoog | |
| A13 | "my mail from this morning": vorige mail verzonden 11 dec 08:3x; nu 11 dec 18:14. Klopt alleen als hij vandaag nog weggaat. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen naam, adres of mailadres van de koper in de mail of het bestand ("staat bij Thijs"); de twee bestandsnamen stonden al in de vorige mail aan hem. `check.py`: "Controle openbare repo: OK". | Feit | hoog | 2 |
| B2 | Klaargezet, niet verstuurd; status "wacht op keuring", de hoofdchat verstuurt in de bestaande draad. | Feit | hoog | 4 |
| B3 | Elke zin heeft een bron; de enige GOK (nek) staat als GOK in de bronnen, maar de mailzin zelf klinkt als feit (zie A9). | Feit | hoog | 5 |
| B4 | Geen gedachtestreepjes (grep op lange en halve streep: niets). Engels voor de koper, bronnen in het Nederlands. | Feit | hoog | 8 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De koper ziet zijn eigen model als reden voor een update: dat voelt persoonlijk en serieus. Kort (ongeveer 245 woorden), duidelijk wat hij moet doen. | | |
| C2 | 6 tot 10 minuten zonder voortgang laat Blender bevroren lijken; een koper die dat niet weet, sluit Blender af. | Halve zin: "Blender looks frozen while it works, just let it run." | klein |
| C3 | Zie A8: hij wil weten of hij iets wint ten opzichte van vanmorgen. | "8 joints, the same as with the extra step from my last mail (1.2.21 without it gave 7)." Idem 6 voor Mixamo. | klein |
| C4 | Hij weet niet welke 8 het zijn; de vorige mail noemde ze. | Mag weg blijven (kort houden); "the same 8 as before" lost het samen met C3 op. | klein |

## Deel C: is het goed genoeg?
Persoonlijke mail aan één koper; geen hoofdbeeld, dus geen blinde test nodig. Vergeleken met een goede support-reply van een kleine Blender-maker (persoonlijk, één nieuws, wat hij moet doen, eerlijk over nadelen).
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Persoonlijk, concreet met zijn eigen bestanden en echte getallen, eerlijk over nadelen (tijd, zachter detail, nek). Puntje: A8 kan als vooruitgang gelezen worden die er niet is. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als koper zou ik dit fijn vinden: iemand die mijn model echt draaide en de update uitlegt. Met C2 erbij een 9. |
| Zou Thijs er trots op zijn? | 8 | Ja, mits de nek niet als getest wordt gebracht. |

## Moet (blokkeert akkoord)
1. A9: de nekzin niet als getest brengen. Bijvoorbeeld: "The neck was still skipped (...), so place it by hand as in my last mail; I have not redone that step on 1.2.22, but it is the same watertight copy." Of de nek eerst één keer draaien op 1.2.22 en dan pas "still works" schrijven.

## Kan (mag later, wel aangeraden)
- A8/C3: "where 1.2.21 gave 7" vervangen door "the same as with the extra step from my last mail" (en bij Mixamo "the same 6"), zodat het niet als meer gewrichten leest.
- C2: halve zin dat Blender bevroren lijkt en hij moet wachten.
- A2: hoofdchat checkt voor verzenden dat de aankoop op Gumroad was (anders "from the store where you bought it").
- A13: gaat de mail pas morgen weg, dan "my mail from yesterday".

## Nakeuring (11 dec, zelfde keurder, alleen de verwerkte punten)
| Punt | Oordeel |
|---|---|
| Moet 1 (nek) | ok: "place it by hand as in my last mail. I have not redone that step on 1.2.22, but it is the same kind of watertight copy." Belooft niets wat niet getest is. |
| A8/C3 (zelfde aantal) | ok: "8 joints, the same as with the extra step from my last mail (1.2.21 without that step gave 7)" en voor Mixamo "also the same as with the extra step (1.2.21 without it gave none)". Klopt met de vorige mail (8 en 6) en de logs. |
| C2 (Blender lijkt vast) | ok: "Blender can look frozen while it works, so just let it run." Een knop die 6 tot 10 minuten loopt, blokkeert het venster. |
| A2 (Gumroad) en A13 (this morning) | ok: als voorwaarde voor versturen in de statusregel (r. 4). |
| Rest van de mail | ongewijzigd, nog steeds geen bewering over printen of klikken, geen persoonsgegevens, geen gedachtestreepjes. |

Akkoord: ja. Geen moet-punten meer.
