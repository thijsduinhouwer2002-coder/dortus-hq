# Keuring blender-gewrichten Pro 1.2.12 (knie, elleboog en enkel: deel B is het eind van het lid), 29-11-2026, automatische keurder
Wat ik keurde: commit 83d74faf8 (e49e3a3..83d74fa): scharnier.py, kogel_huid.py, test_betaald.py, toetsen_knie_eind.py, architectuur.md
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Opdracht: issue 493 en de melding van Regisseur: na Knee, Elbow en Ankle draait de schuif Bend het hele lijf.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `lid_naar_buiten` draait L en H samen om als de kant van +L groter is. De buigkant blijft gelijk en het frame blijft rechtshandig. Deel B wordt zo het kleinere eind. | Feit (uit de code) | Hoog | De cursorframes in de toets heb ik nagerekend: ze zijn rechtshandig. |
| 2 | De fix werkt alleen bij een figuurpreset (`PRESET`) met as-bron View direction. Place hinge, Figure from rig en 3D cursor blijven gelijk, en toets (d) borgt dat voor Place hinge. | Feit | Hoog | Een groene run van `toetsen_knie_eind`. |
| 3 | Of de toets werkelijk slaagt, is uit de tekst niet te zien. Er staat geen run-nummer bij de commit. | Vermoeden | Midden | Een groene e2e in 4.2.23, 5.2.3 en 5.3.0 voor deze commit. |
| 4 | "Kleinste oppervlak is het eind" is een vuistregel. Een grote laars aan een kort been, of een lid dat als eigen schil in de mesh zit, kan verkeerd uitvallen. | Vermoeden | Laag | Proef op de Knight-STL en een figuur met losse laarzen. |
| 5 | Is de mesh aan de ring niet aaneengesloten, dan zijn beide oppervlakken 0 of klein en blijft het oude gedrag (geen omdraaiing). Dat is stil en onschuldig. | Vermoeden | Laag | Proef met een STL met losse driehoeken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bestaande toets is aangepast. De toets is nieuw en is aan `test_betaald` gekoppeld. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` heeft een nieuw punt voor 1.2.12 met reden, werking en toets. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | Geen persoonsgegevens, sleutels of wachtwoorden. | Feit | Hoog | Geen persoonsgegevens |
| 4 | Aan `kogel_huid.py` is alleen een opmerking veranderd. De gratis build raakt de wijziging niet, dus de eis van `toets_zips` blijft gelijk. | Feit | Hoog | Gratis zip ongewijzigd |
| 5 | `scharnier.py` groeit met ±76 regels. De bestandslengte staat niet in de diff, dus of hij onder ±400 blijft is onbekend. De nieuwe toets is 109 regels. | Vermoeden | Midden | Bestanden onder ±400 regels |
| 6 | In de diff staat geen versieverhoging naar 1.2.12 in het betaalde manifest en geen changelogregel. Dat kan in een andere commit staan. | Vermoeden | Laag | Uitbrengen: versie en changelog |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Uit tekst valt niets te zien of te spelen. Voor de koper is wel duidelijk dat de schuif Bend na de knop Knee het been laat buigen in plaats van het lijf. | Een schermopname van Knee, Elbow en Ankle op de Knight-STL, met de schuif in beweging. | Klein |
| 2 | Bij een onzekere keuze (bijna gelijke oppervlakken) meldt de add-on niets. De koper ziet dus niet dat de kant geraden is. | Een korte melding als de twee kanten dicht bij elkaar liggen. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing op deze wijziging: er is geen hoofdbeeld, omslag of winkeltekst, en een blinde test is niet nodig. Ik geef geen cijfers, want ik kan niets zien of spelen. Het plezier- en beeldoordeel blijft bij Iris en Daan. Voor uitbrengen van 1.2.12 is nog een `Akkoord: ja` van Daan in `ontwerp.md` nodig. Het laatste staat op 1.2.8.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Noem bij de commit het e2e-run-nummer met 4.2.23, 5.2.3 en 5.3.0 groen (zie A3).
2. Controleer op de Knight-STL en een figuur met losse laarzen of de oppervlakteregel klopt (A4).
3. Bewaak de lengte van `scharnier.py` en splits zo nodig een bestand af (B5).
4. Verhoog de versie in het betaalde manifest en zet een korte regel in de changelog voor uitbrengen (B6).
5. Geef een melding bij een bijna gelijke keuze tussen de twee kanten (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 27675 tokens in, 5838 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
