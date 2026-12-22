# Click Cuts 1.1.21 · technische controle 22 december

De [Gumroad-pagina](https://duinhouwer8.gumroad.com/l/click-cuts) noemt 1.1.21. De winkeldownload zelf kon ik niet uitlezen. Getest met de bestaande lokale uitgave, SHA256 `20c18f1f36815c8767a4ca956557a2c84db7241e10655e18425f03b5a39ed767`. Alle 36 bestanden komen byte voor byte overeen met `92c603c2:producten/blender-splitser/split_joints` uit het uitgaveregister. Niets herbouwd of gewijzigd.

## Bevindingen op volgorde van risico

1. **3MF bevat ongeldige driehoeken in deel 2.** In alle zes bestanden zijn driehoeken zonder oppervlakte gevonden in piece_02. Geteld met exacte coördinaten uit Sword_parts.3mf, in miljoensten mm. Blender 4.2 geeft bij pin, magneet en staaf respectievelijk 37, 34 en 34, waarvan telkens 10 met samenvallende hoekpunten. In 5.3 zijn het 24, 22 en 22, waarvan telkens 4 met samenvallende hoekpunten. De overeenkomstige STL van deel 2 heeft er nul. Gebruik voor dit zwaard voorlopig losse STL's. Oorzaak en gevolgen in de slicer onbekend.
2. **De montagehandleiding verdubbelt de beschreven speling bij staven.** Bij beide exportformaten en Blender-versies zegt README.txt “0.20 mm on every side of each pin”. Voor een staaf van 6 mm rekent de planner met straal 3,10 mm. Dat geeft nominaal 0,20 mm over de diameter en 0,10 mm per kant. Zie leesmij.py regel 23 en verbinders.py regels 54–57. De fout zit in de instructie.

## Herhaalproef

Schone Linux-profielen, Blender 4.2.0 en 5.3.0, Install from Disk. Eigen zwaard uit ontwerp/cuts-prop/bron/zwaard.py van 237,13 × 64 × 1030 mm. Bambu Lab A1, 256 mm per as, PLA 0,20 mm. Splits tot het past, leg plat en exporteer per verbindertype naar STL en 3MF.

- Zes van zes keer vijf delen, verbindingen 1–2–3–4–5. Geen open of niet-manifold randen in de modellen voor export. Alle 34 STL-bestanden doorstaan de randcontrole, liggen op Z=0 en passen binnen het volume. Grootste maat 237,13 mm.
- Tegenoverliggende gaten met straalmetingen gecontroleerd. Drie D-pinnen en twee ronde pinnen van 5 × 12 mm, tien gaten 6,30 mm diep. Acht magneetgaten voor 6 × 2 mm, diepte 2,30 mm. Vier staven van 6 × 40 mm, acht gaten 20,30 mm diep.
- Alleen digitaal gecontroleerd. Geen fysieke passing, sterkte of print getest.

## Holle helm · antwoord 09.00 NL

Dezelfde ongewijzigde 1.1.21 als hierboven. Schone profielen, Bambu Lab A1, PLA, PIN, Thin walls: add inner bosses aan, Split to fit, plat exporteren. 5.3.1 was niet aanwezig. Eigen gladde open helmschaal zonder vizier of ornamenten, 236 × 298 × 236 mm. Onderste 96 mm elliptische cilinder, daarboven halve ellipsoïde met stralen 118, 149 en 140 mm. 96 segmenten, fase 0,23 segment, 24 stappen tot de kruin. Solidify naar binnen met Even Thickness en nominale wand 2 of 3 mm.

| Blender | Wand | Binnenverbindingen | STL nuloppervlak | 3MF nuloppervlak delen 1 + 2 |
|---|---:|---:|---:|---:|
| 4.2.0 | 2 mm | 2 | 0 | 3 + 7 |
| 4.2.0 | 3 mm | 2 | 0 | 1 + 7 |
| 5.3.0 | 2 mm | 2 | 0 | 3 + 7 |
| 5.3.0 | 3 mm | 2 | 0 | 1 + 7 |

- Beide helften eindigen op hetzelfde vlak Y = 0,0137 mm, elk circa 236 × 149 × 236 mm. In alle vier proeven vallen de tegenoverliggende gaten samen en wijzen ze tegengesteld. Voor twee ronde pennen van 3 × 12 mm is per helft 6,30 mm diepte beschikbaar. De straal van het gat is 1,70 tot 1,71 mm, gemeten in 128 richtingen op 1 en 5 mm diepte. Vanaf de holle kant ligt de buitenrand van het blokje circa 3,3 mm van de as. Er zit dus echt materiaal rond het gat.
- Op 2.401 oorspronkelijke buitenpunten en 4.704 vlakcentra is de grootste afstand tot de samengevoegde oppervlakken kleiner dan 0,00004 mm vóór export. Geen zichtbare uitstulping gevonden. De naad blijft. De blokjes nemen binnenruimte in. Vrije ruimte voor hoofd en voering, fysieke passing en andere helmvormen zijn onbeproefd.
- Alle 12 losse STL-bestanden hebben gepaarde randen en geen driehoeken zonder oppervlakte. Ook de 3MF-randen sluiten op deze helm, maar de nuloppervlakken zijn al aanwezig in de driehoeken bij binnenkomst in model_xml_samen, vóór afronding. Dezelfde driehoeken blijven plat in de XML. Meer decimalen helpt hier niet. Blind verwijderen kan gaten maken. Onderzoek eerst triangulatie van snijvlakken en toets daarna gesloten randen en oppervlak op helm én zwaard. Omvang nog onzeker. Voorlopig losse STL per onderdeel adviseren. Geen slicer of fysieke print getest, niets gewijzigd.

## 09.30 NL · oorzaakanalyse op papier, geen herstel

Herhaling met ongewijzigde 1.1.21. De driehoekindices uit de gezamenlijke 3MF zijn teruggezocht in de bronvlakken van dezelfde run. Oppervlak gecontroleerd met kruisproducten vóór plaatsing op de bedden en op de XML-coördinaten in miljoensten mm. Ook de oorspronkelijke bestanden opnieuw geteld. De aantallen komen overeen, de zwaardbestanden zijn niet allemaal bytegelijk.

**Helm.** Alle nuldriehoeken zitten op Y = 0,0137 mm. Per helft gaat het om één groot vlak met 314 hoekpunten bij 2 mm of 318 bij 3 mm. De drie punten liggen op een rechte lijn bij de kruin, op Z rond 234 of 233 mm aan de binnenkant en 236 mm bovenop. De vlakverdeling in drie_mf.py, regels 32–80, accepteert het juiste aantal driehoeken en diagonalen zonder hun oppervlakte te toetsen. Geen van deze vlakken kwam in de lijst met botsende diagonalen. Alle nuldriehoeken waren er vóór afronding.

**Zwaard.** Correctie op de eerste steekproef van deel 2. Ook deel 3–5 zijn geraakt. Bij pennen in 4.2 zijn het per deel 0, 37, 16, 23 en 12. In 5.3.0 zijn het 0, 24, 3, 15 en 5. Vooral op de sneden rond Z = 206, 412, 618 en 824 mm. Ook buiten de sneden rond Z = 234–244 mm in deel 2. Per uitvoering komen bij plaatsing en opslag op zes decimalen 8 extra nuldriehoeken in 4.2 en 4 in 5.3.0 erbij. Geen nuldriehoeken in de 34 oorspronkelijke zwaard-STL's.

**Kleinste herstelrichting om na toestemming te toetsen.** Controleer in de 3MF-export per getroffen vlak of een andere binnendiagonaal met het aangrenzende driehoekje twee positieve oppervlakken geeft. Behoud elke rand van het oorspronkelijke vlak en de draairichting. Geen nieuwe botsende diagonalen of overlap. Geen driehoeken weggooien. Bij samenvallende punten na opslag helpt een andere diagonaal niet altijd. Toets daar extra schrijfprecisie en valideer opnieuw na bedplaatsing en serialisatie. Als geen veilige verdeling lukt, meld deel en vlak en adviseer STL in plaats van stil een fout bestand te leveren. Dit is een hypothese, geen geteste reparatie.

**Raming.** Eén tot twee ontwikkelaarsdagen inclusief regressie als lokale herverdeling en precisie volstaan. Opnieuw ramen zodra brongeometrie of complexere veelhoeken apart herstel vragen. Toets beide helmen en alle drie zwaardverbindingen op 4.2 en 5.3.0, ook 5.3.1 indien beschikbaar. Los en gecombineerd, plat aan en uit, gespiegeld en de eerdere gevallen met dubbele diagonalen. Herlees XML, eis positieve oppervlakken, per rand twee tegengestelde buren, geen zelfdoorsnijding, gelijk volume binnen tolerantie, behoud passing, buitenhuid en STL. Controleer in een slicer zonder automatische reparatie. De tekst bij staven apart toetsen.
