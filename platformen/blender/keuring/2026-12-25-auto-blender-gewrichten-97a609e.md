# Keuring blender-gewrichten, concept Pro "benen vast", 25-12-2026 12:14 NL, automatische keurder
Wat ik keurde: commit 97a609e6f (map `producten/blender-gewrichten/concept-pro-benen-vast/`: LEESMIJ, patch, twee proefscripts; het plaatje is niet meegestuurd)
Akkoord: ja

Dit akkoord geldt alleen voor het bewaren van het concept. Er verandert niets in de echte add-on. Uitbrengen mag niet op dit oordeel: zie "Moet" en "Kan" onderaan.

## Deel A: doet het wat beloofd is?
(Er staat geen opdracht in `ontwerp.md`. Ik toets tegen de belofte in LEESMIJ.md en het commitbericht.)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De aanpak past bij de belofte. Voor elke snede kijkt de patch naar de botten (`samen`) en weigert met uitleg als beide benen in het afgesneden stuk zitten. Bij vaste schoenen geeft hij een aparte melding en bij de knop Hip een aparte tekst. Zonder twee herkende benen blijft alles zoals het was. | Feit (uit de code) | Hoog | n.v.t. |
| 2 | "0 fout" in de toets en de tabel met aantallen gewrichten komen uit de tekst van de bouwer. Ik kan ze niet draaien. | Vermoeden | Midden | Een groene run van `toets_benen_vast.py` in 4.2.23 en 5.3.0 op de uiteindelijke patch, plus het log van `meet_vroid.py` |
| 3 | Een deel van de metingen is niet met de laatste patch gedaan. Dat zijn de cellen met (*) en de bestaande toetsen in 4.2.23 ("voorlaatste versie"). Het gat in looppas, de melding bij de voeten en de heupen bij vaste schoenen zijn pas daarna aangepast. De bouwer meldt dit zelf eerlijk. | Feit (volgens LEESMIJ) | Hoog | Alle metingen en alle bestaande toetsen opnieuw op de eindversie |
| 4 | "Er komen geen gewrichten bij" en "weigert verder niets extra" lijken niet overal te kloppen. In 4.2.23 geeft HairSample_Male bij 0 graden oud 2 en nieuw 3. Bij 10 graden geeft HairSample_Male oud 6 en nieuw 5. De bouwer zegt zelf dat Make watertight niet elke keer dezelfde mesh geeft, dus het kan ruis zijn. | Vermoeden | Midden | De namen van de gewrichten per run, en een herhaling met vaste mesh (na één keer Make watertight bewaard) |
| 5 | In `rig.py` slaat Figure from rig alleen bij de broekmelding (`MELD`) door naar de volgende plek, niet bij de voetenmelding (`MELD_VOETEN`). Dat kan betekenen dat hij bij vaste voeten eerder stopt dan bij een broek. Of dat de bedoeling is, staat nergens. | Vermoeden | Laag | Een toets of meting met een voetstuk en Figure from rig |
| 6 | Bekende gaten staan eerlijk in LEESMIJ: Place hinge boven het kruis, een lange jas, 10 graden die niet genoeg is. In die gevallen kan een klant nog steeds een fout gewricht met Good fit krijgen. | Feit (LEESMIJ) | Hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande toets aangepast, alleen nieuwe toetsen toegevoegd. De zwakke controle op z 24 en 16 (slaagt ook als er niets gesneden wordt) is bedoeld als "nooit beide voeten los", maar is slap. | Feit | Hoog | Tests niet aangepast om te slagen: geen schending |
| 2 | Alle bestanden zijn kleiner dan ±400 regels (patch 339, `benen_vast.py` 210, toets 164, meet 107). | Feit | Hoog | Bestanden onder ±400 regels: goed |
| 3 | `architectuur.md` is niet bijgewerkt, terwijl de patch een nieuwe module `betaald/benen_vast.py` toevoegt en `rig.py`, `figuur.py` en `een_lid_diep.py` raakt. Zolang het alleen een concept is, kan dat. Bij samenvoegen moet het erbij. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | Persoonsgegevens, sleutels of wachtwoorden zie ik niet in de bestanden. | Feit | Hoog | Geen persoonsgegevens |
| 5 | LEESMIJ bevat cijfers uit eigen metingen en een bronlink voor de figuren. Alleen de kop heeft GEZIEN. De tabel zelf heeft geen label per cijfer. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De testfiguren zijn zelfgemaakt (geen downloads). `meet_vroid.py` gebruikt VRoid-voorbeeldfiguren van derden, hernoemd naar `.glb`. Ze staan niet in de repo. Of hun licentie dit toestaat is niet vermeld. | Feit | Midden | Eigen of CC0-testfiguren |
| 7 | Geen spelerstekst van Hats en geen AI-beeld of -geluid. | Feit | Hoog | Regels Hats en Steam: niet van toepassing |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De weigermelding is erg lang: één blok van ±600 tekens in het smalle zijpaneel met drie stappen in één alinea. In het paneel is dat waarschijnlijk een muur van tekst (vermoeden, niet gezien). | Eén korte zin in het paneel met de drie stappen als lijst of een "Learn more"-link | Klein |
| 2 | De klant krijgt een weigering in plaats van een gewricht. Bij een wijde broek moeten de benen eerst in Pose Mode uit elkaar. Dat is veel gedoe voor een knop die eerst gewoon werkte. | Een knop die de benen automatisch op een kopie opent, of een uitleg met beeld | Groot |
| 3 | In looppas of met een lange jas helpt de uitleg mogelijk niet (staat in LEESMIJ). De klant zit dan vast zonder uitweg. | Een tweede uitweg noemen, bijvoorbeeld de cursor midden tussen de benen voor een jurk | Klein |
| 4 | Een melding die zegt "Figure from rig: the legs are joined here too" (`KORT`) is kort en onduidelijk als hij los wordt gelezen. | De tekst laten verwijzen naar het eerste gewricht met uitleg | Klein |

## Deel C: is het goed genoeg?
Dit is een concept zonder beeld, spel of winkeltekst voor klanten. Ik kan niets zien of spelen en geef daarom geen cijfers. Voor uitbrengen zijn ze wel nodig, met een Read-vergelijking met de beste concurrent.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Er is niets gerenderd of getoond. `zo-ging-het-mis.jpg` kreeg ik niet. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Het is een foutcorrectie, geen verkoopbeeld. |
| Zou Thijs er trots op zijn? | niet te geven | Pas als de melding in het echte paneel is bekeken. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets. Dit blokkeert alleen het bewaren van het concept niet. Voor uitbrengen gelden wel deze voorwaarden:
- Alle metingen (ook de cellen met (*)) en alle bestaande toetsen draaien op de eindversie van de patch, in 4.2.23 en 5.3.0.
- Een nieuwe keuring op die eindversie, want de laatste wijzigingen zijn niet opnieuw gekeurd.
- Een ja van Thijs (zegt LEESMIJ zelf).

**Kan:**
- `architectuur.md` bijwerken bij het samenvoegen.
- Uitzoeken of in 4.2.23 het aantal gewrichten (2 naar 3 en 6 naar 5) ruis is of een echt verschil.
- Controleren of `MELD_VOETEN` ook door moet naar de volgende plek in Figure from rig.
- De weigermelding korter maken en het paneel zien (deel C punt 1).
- De zwakke toetsen op z 24 en 16 sterker maken.
- De licentie van de VRoid-voorbeeldfiguren noteren.

---
Automatische keurder, model `claude-sonnet-5-5`, 37288 tokens in, 7384 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
