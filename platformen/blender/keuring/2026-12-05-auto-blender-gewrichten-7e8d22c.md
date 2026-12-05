# Keuring blender-gewrichten Pro 1.2.15 (heupplek met grootste bereik), 05-12-2026, automatische keurder
Wat ik keurde: commits cbedf6a..7e8d22c (7e8d22c93), alleen als tekst gelezen
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `heup_scharnier` stopt niet meer bij de eerste plek die lukt. Haalt een plek de eindstop niet (minder dan 55 graden), dan wordt teruggedraaid, worden de volgende plekken geprobeerd en komt aan het eind de plek met het grootste bereik terug. Dat past bij de belofte "beide heupen 0 tot 60". | Feit (diff) | Hoog | n.v.t. |
| 2 | "Beide heupen 0 tot 60 op AvatarSample_D, 300 mm" staat in KAART en winkeltekst als uitkomst. Bij de run-3 tekst staat geen GEZIEN-cijfer van de eindrun en geen toetsuitslag. Alleen de eerdere plekken (z 153,4 gaf 28, z 150,1 gaf 60) staan als GEZIEN. | Vermoeden | Midden | Het log van `toetsen_vroid_heup.py` op 5.3.0 met beide heupen op 50 of meer, of een groene e2e-run van 7e8d22c. |
| 3 | De nieuwe toets eist minstens 50 graden per heup via `zacht`. Hij is naar ik uit de koptekst begrijp pas streng vanaf Blender 5.3. Onder 4.2 en 5.2 kan hij dus niet falen. | Vermoeden | Midden | De definitie van `zacht` in het toetsbestand, en een e2e-run die op 5.3 draait. |
| 4 | Op AvatarSample_E meldt de tekst 54 graden. Dat ligt onder de grens 55, dus daar probeert de nieuwe code nu alle plekken en snijdt daarna opnieuw. De regel "met en zonder deze wijziging gelijk" komt uit run 2 en is niet opnieuw gemeten. | Vermoeden | Midden | Een run op AvatarSample_E met de tijd per heup en het bereik na run 3. |
| 5 | Mislukt de laatste herhaalsnede op de beste plek, dan geeft de functie `False` terug. De heup valt dan weg, terwijl eerder een plek wél lukte. De herhaalsnede zou hetzelfde moeten opleveren, dus dit is onwaarschijnlijk. | Vermoeden | Laag | Een run waarin de herhaalsnede opzettelijk mislukt, of een extra toetsregel. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets is aangescherpt (minstens 50 graden) en niet versoepeld. Er is geen bestaande toets aangepast om te slagen. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` en `KAART.md` zijn bijgewerkt met run 3 en de reden. Het toetsresultaat van run 3 (rig, rig_armen enzovoort 0 FOUT) staat er niet bij. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | `rig.py` heeft regelnummers boven de 640 en groeit met ongeveer 30 regels. Het bestand was al ruim boven de ±400 regels. | Feit | Hoog | Bestanden onder ±400 regels |
| 4 | Er zijn geen persoonsgegevens, sleutels of AI-beeld of geluid gezien. Het keurbeeld is een testrender in `proeven/` en niet voor de winkel. | Feit | Hoog | Geen persoonsgegevens, geen AI-beeld op Steam |
| 5 | In `pro-volgende.md` staat in de Engelse changelog-regel een Nederlands stuk tussen haakjes: "(Daan Moet 1 #895, 360 mm eruit; ...)". Dat mag niet mee naar de uitgave. | Feit | Hoog | Changelog per regel vanuit de gebruiker, Engels |
| 6 | KAART zegt dat de winkelregel tot de keuring "from about 36 cm" blijft, terwijl de changelog nu 300 mm noemt. Dat is niet tegenstrijdig zolang het nog niet is uitgebracht, maar het moet bij het uitbrengen gelijkgetrokken worden. | Feit | Midden | Winkeltekst klopt met het geteste |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik kon het beeld `vroid-d-300mm-heupen-gebogen.jpg` niet zien, dus ik oordeel niet over uiterlijk of speelplezier. Daan keurt het beeld. | Daan bekijkt het beeld met Read, naast het beste voorbeeld van een concurrent. | klein |
| 2 | De heup zwaait alleen naar voren (0 tot 60 graden) en niet opzij of naar achteren. Dat is eerlijk gemeld, maar voor een poseerbare figuur is het beperkt. | In de winkeltekst duidelijk zeggen wat wel en niet kan, en later eventueel een kogelheup als kogel past. | groot |
| 3 | Bij een mislukte plek kan het plaatsen nu merkbaar langer duren, omdat meerdere plekken worden gesneden. De tekst noemt geen tijden. | Een voortgangsmelding of de tijd per heup meten en noemen. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing in deze wijziging. Er is geen hoofdbeeld, omslag of winkelplaatje veranderd, dus de blinde test geldt hier niet. Het enige beeld is een intern keurbeeld dat ik niet kon zien. Ik geef daarom geen cijfers. Voor winkelbeelden van 1.2.15 blijft een eigen ronde nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Voeg de toetsuitslag van run 3 toe aan `architectuur.md` en `KAART.md` (rig, rig_armen, rig_omhoog 0 FOUT, en de e2e-run op 7e8d22c).
2. Meet AvatarSample_E opnieuw en zet de tijd en het bereik erbij, want die zit onder de nieuwe grens van 55 graden.
3. Haal het Nederlandse stuk tussen haakjes uit de changelog-regel in `pro-volgende.md` voor het uitbrengen.
4. Controleer dat de nieuwe heup-toets op 5.3 echt streng draait en niet alleen in het log.
5. Splits `rig.py` op, want het is ruim boven de ±400 regels.
6. Trek de winkelregel ("from about 36 cm") gelijk met de 300 mm-claim bij het uitbrengen.

---
Automatische keurder, model `claude-sonnet-5-5`, 27861 tokens in, 5658 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
