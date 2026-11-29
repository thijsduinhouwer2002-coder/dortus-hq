# Keuring Figure from rig met View direction (Pro 1.2.11, issue 455), 29-11-2026, automatische keurder
Wat ik keurde: commit e49e3a38e (cdfc28a..e49e3a3): `betaald/rig.py`, `e2e/toetsen_rig_kijk.py`, `architectuur.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `execute` zet `as_bron` op CURSOR, roept `_uit_rig` aan en zet de keuze van de koper in een `finally` terug. De rig zet per bot al een cursorframe, dus de as komt nu uit de rig en niet uit de kijkrichting. Dat past bij de beschreven fout. | Feit (diff) | Hoog | Een groene run van `toetsen_rig_kijk.py` op 4.2, 5.2 en 5.3. In deze tekst staat geen uitslag. |
| 2 | Het herstel loopt ook bij een fout of weigering in `_uit_rig`, en de returnwaarde wordt doorgegeven. | Feit (diff) | Hoog | n.v.t. |
| 3 | Dat de fout zonder deze fix echt optrad (kogels weg, knieën zijwaarts) staat alleen in de tekst van architectuur.md ("GEZIEN lokaal 5.3.0"). Ik zie geen bewijs. | Vermoeden | Midden | Dezelfde toets zonder de fix laten draaien: die moet dan rood zijn. |
| 4 | De toets vervangt `kijk_regio` door een vast vooraanzicht. Een echte `space_data.region_3d` vanuit het paneel wordt dus niet geraakt. De route zelf lijkt wel gedekt, want de fout zat in de keuze van de as. | Vermoeden | Midden | Een Xvfb-toets die de knop vanuit het paneel start (zoals `schermen.py`). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | architectuur.md heeft een nieuwe alinea voor 1.2.11 met oorzaak, aanpak en toets. | Feit | Hoog | architectuur.md bijgewerkt: ja |
| 2 | Er is een nieuwe toets en geen bestaande toets is aangepast. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 3 | `rig.py` is al langer dan 650 regels (de hunk begint bij regel 649) en groeit met 14 regels. De toets is 115 regels. | Feit | Hoog | Bestanden onder ±400 regels: overschreden, al eerder (kan) |
| 4 | Het diff noemt geen aanroep van `toetsen_rig_kijk.py` vanuit `test_betaald.py` of de workflow. Andere toetsen zoals `toetsen_maat_leesbaar` doen dat wel. Mogelijk draait hij dus niet in CI. | Vermoeden | Midden | Toets moet in de run zitten |
| 5 | Geen persoonsgegevens of sleutels in de wijziging. | Feit | Hoog | Geen persoonsgegevens: ok |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Tijdens Figure from rig negeert de knop de instelling View direction, zonder melding. Dat is logisch, maar de koper ziet niet waarom. | Eén regel in het paneel of in de melding: "Figure from rig uses the rig's own axes". | klein |
| 2 | Ik kan hier niets spelen of zien. Of de knieën nu echt voorwaarts buigen en de schouders goed staan, blijft voor Daan of Iris om te zien. | Een schermafbeelding op tak `schermen` van een yeti of army_man met de gewrichten. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Dit is gedragscode zonder nieuw beeld, winkeltekst of omslag. Er is geen blindtest nodig en ik geef geen cijfers, omdat ik niets kan zien. Voor het uitbrengen van 1.2.11 geldt de keuring van Daan en een agent; mijn oordeel vervangt die niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Haak `toetsen_rig_kijk.py` vast aan `test_betaald.py` of de workflow en laat een groene run zien (Deel B 4).
- Toon aan dat de toets zonder de fix rood is (Deel A 3).
- Op 4.5+ eist de toets exact dezelfde gewrichtenlijst bij CURSOR en KIJK. Eerdere notities (23 nov) beschrijven snijuitkomsten die per processor verschillen, dus dat kan af en toe rood geven. Overweeg dezelfde mildere eis als bij 4.2.
- Voeg een toets of schermafbeelding toe vanuit een echte 3D-weergave (Deel A 4).
- Splits `rig.py` op (al eerder te groot).
- Kopersbericht of changelog voor 1.2.11 (zoals in `CHANGELOG.md`): niet in dit diff zichtbaar, dus ik kan niet nagaan of die er al is.

---
Automatische keurder, model `claude-sonnet-5-5`, 23756 tokens in, 3222 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
