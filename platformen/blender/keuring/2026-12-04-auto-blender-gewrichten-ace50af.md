# Keuring blender-gewrichten, Pro 1.2.15 heupen als scharnier, 04-12-2026 23:47 NL, automatische keurder
Wat ik keurde: commit ace50af22 (reeks 1893929..ace50af), alleen de tekst en de diff. Het beeld `vroid-d-360mm-heupen-uit-elkaar.png` kreeg ik niet.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code doet wat de commit zegt. Valt de heupkogel af en heeft de rig voeten, dan komt er een scharnier met eindstop 60 graden, met de dij naar voren. Eerst komt er één keer per figuur een spleet van 0,6 mm tussen de dijen. | Feit (uit de diff) | Hoog | n.v.t. |
| 2 | "9 van 9 gewrichten, 10 gesloten delen op 360 mm" staat alleen in de documentatie. In de wijziging zit geen log of run-id. | Vermoeden | Midden | Het e2e-run-id van de push of het proeflog van AvatarSample_D op 360 mm. |
| 3 | `architectuur.md` zegt dat op 300 mm alleen de linkerheup lukt. `vroid-avatarsample-d.md` en KAART zeggen dat op 300 mm beide heupen ontbreken (7 gewrichten, 8 delen). | Feit (de teksten spreken elkaar tegen) | Hoog | Het proeflog op 300 mm laat zien welke van de twee klopt. |
| 4 | Het bewijs komt van één avatar. Over "alle drie geteste VRoid-avatars" staat geen tabel in de wijziging. AvatarSample_E had na ±30 minuten nog geen uitslag. | Vermoeden | Midden | Uitslagen van de andere twee avatars, en een verklaring voor de lange run bij E. |
| 5 | Het akkoord van Daan (#885) geldt "t/m 4c2143e". De proef noemt de eindversie 928170c, en de zin "Daan #885 moet 1" is niet duidelijk. Of de code op main gelijk is aan wat Daan keurde, staat niet in de tekst. | Vermoeden | Laag tot midden | `git diff 4c2143e ace50af` voor de add-on, of Daans keuringsbestand. |
| 6 | `cj_kruis_z` en `cj_benen_los` staan op de scene. Vindt `benen_los` bij een tweede figuur geen kruis, dan blijft de oude `cj_kruis_z` staan en filtert die de heupplekken van dat figuur. Een figuur met dezelfde naam in een nieuwe run slaat de spleet over. | Vermoeden (uit de code gelezen) | Midden | Figure from rig op twee figuren in één scene, en daarna opnieuw op een hernoemde kopie. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In de wijziging staat geen toetsbestand. Er is dus niets aangepast om te slagen. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 2 | Er is geen nieuwe geautomatiseerde toets voor `benen_los` en `heup_scharnier`. Het VRoid-geval staat alleen in een proefscript. De vermelding "toetsen 0 FOUT" heeft geen run-id. | Feit | Hoog | Ontwerp: toetsbaar in de echte Blender. Kan. |
| 3 | `rig.py` is al ver boven de 400 regels (een hunk staat rond regel 1237) en groeit met ±110 regels. | Feit | Hoog | Bestanden onder ±400 regels. Kan: zet de nieuwe functies in een eigen module. |
| 4 | `architectuur.md` is bijgewerkt, maar met de tegenspraak uit deel A rij 3. Ook zegt de docstring "10 tot 40%" en `architectuur.md` "10 tot 35%" (de code gebruikt 35%). | Feit | Hoog | architectuur.md bijgewerkt: bijna |
| 5 | De cijfers dragen GEZIEN en het verlies van 6,3% bij 90 graden is benoemd. Voor "alle drie avatars" en de e2e-uitslag ontbreekt een bron. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De concept-changelogregel opent met "now gives VRoid avatars working hips". Dat is breder dan het bewijs: één avatar, 360 mm, en bij 330 mm lukt rechts niet. De zin "at 300 mm still skipped" staat er wel eerlijk achter. De Nederlandse haakjes moeten eruit voor publicatie. | Feit | Hoog | Winkeltekst eerlijk, geen te grote belofte. Kan. |
| 7 | Persoonsgegevens, sleutels of wachtwoorden: geen gezien in de gewijzigde bestanden. | Feit | Hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het beeld zag ik niet. Over het uiterlijk van de heupen en de spleet zeg ik dus niets. Vermoeden: de spleet van 0,6 mm tussen de dijen valt op als sleuf in de binnenkant van het been. | Daan of Iris bekijkt het beeld en een render van dichtbij. | Klein |
| 2 | De heup gaat alleen naar voren (0 tot 60 graden). De figuur kan niet zitten en het been kan niet opzij. Dat staat eerlijk in de tekst, maar na 30 seconden spelen voelt het stijf. | Een tweede stand voor zitten, of een ander gewricht als er ruimte is. De beperking blijft duidelijk vermeld. | Groot |
| 3 | Op 300 mm, een gewone printmaat, krijgt de koper geen heupen. De winkelregel "from about 36 cm" is wel eerlijk. | De afstandsregel tussen heup en knie aanpassen (volgende poging staat al in `architectuur.md`). | Midden |

Cijfers voor "top uit", "zou ik het kopen" en "trots": niet te geven, want ik kan het resultaat niet zien. De beeldkeuring door Daan en Iris blijft nodig vóór uitbrengen. Dit beeld is een proef en geen winkelbeeld, dus daarvoor geldt de blinde test niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan, en ten minste het eerste en tweede punt vóór uitbrengen van 1.2.15:**
- Zoek uit waarom AvatarSample_E na ±30 minuten nog bezig was. Is dat deze nieuwe code, dan is het een blokkade voor uitbrengen.
- Voeg een e2e-run-id toe, en een toets voor `benen_los` en `heup_scharnier` die in de echte Blender draait.
- Haal de tegenspraak weg tussen `architectuur.md` (300 mm: linkerheup) en de proef en KAART (beide heupen weg). Maak de percentages gelijk (35%).
- Zet `cj_kruis_z` en `cj_benen_los` terug bij elk begin van Figure from rig, zodat een tweede figuur geen oude waarde erft.
- Leg vast dat de code op main gelijk is aan wat Daan keurde (`4c2143e` of `928170c`).
- Maak de changelogregel smaller ("on a 36 cm avatar", of "from about 36 cm") en haal de Nederlandse haakjes eruit.
- Verplaats de nieuwe functies uit `rig.py` naar een eigen module.

---
Automatische keurder, model `claude-sonnet-5-5`, 28596 tokens in, 9831 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
