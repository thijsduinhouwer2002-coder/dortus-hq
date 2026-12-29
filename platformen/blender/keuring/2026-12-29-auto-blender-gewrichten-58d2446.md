# Keuring blender-gewrichten Pro 1.2.33, 29-12-2026, automatische keurder
Wat ik keurde: commits f9ea496..58d2446 (tot en met 1a463914b): recht_bot.py, rig.py, de e2e-toetsen en de drie keuringsbestanden, alleen als tekst gelezen
Akkoord: ja

Ik zie alleen de diff en de keuringsteksten van eerdere keurders. De metingen daarin (aantal gewrichten, buigkant, CI-uitslagen) neem ik over als bewering van de bouwer en de eerdere keurders, niet als eigen waarneming. Er is geen beeld, speelplezier of winkeltekst in deze wijziging.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het doel is bedoeld: met Bone Dir "Blender" op AvatarSample_D moet Figure from rig 9 gewrichten geven in plaats van 4. De diff bouwt dat met `recht_bot.py` en een aanroep in `figuur_uit_rig`, alleen bij een rig met voeten. | Feit over de code; de uitslag (9 van 9) is vermoeden uit logs van anderen | midden | Een run van `toetsen_reis_vroid.py` (ronde STANDAARD) met "KLAAR 0 FOUT" op de uitgebrachte zip. |
| 2 | M1 uit de eerste keuring (knie met een grens aan één kant boog opzij) is in de code opgelost: `_houd_stand` laat ook het bot aan de andere kant ongemoeid. Er is een toets `grens_een_kant` bijgekomen. | Feit over de code; uitslag volgens keuringsbestand | midden | Run van `toetsen_rig_omhoog.py`: beide knieën `buig.y < -0.9`. |
| 3 | M2 (schouders vielen weg bij korte botten) is opgelost: `driekwart` kijkt bij een rechtgezet bot met kinderen naar de kop van het kind. De bestaande toets `toetsen_rig_omhoog.py` is niet versoepeld. | Feit over de code | midden | Dezelfde toets in 4.2.23, 5.2.3 en 5.3.0 met 0 FOUT. |
| 4 | De extra schouderplekken (half zo lang bot) staan als laatste in de lijst en vallen terug op de uitslag van daarvoor. De commit "maat per ronde" lijkt F1 uit de slotkeuring te herstellen (`d_gewoon` per ronde leeggemaakt, gezet bij `i == extra_vanaf`). | Feit over de code; dat het gedrag nu gelijk is aan 1.2.32 is vermoeden | midden | Hermeting van rij 4 uit de slotkeuring met de zip van deze laatste commit: nul verschillen met 1.2.32. |
| 5 | N1 (de toets LANG crashte op `J_Sec_*_UpperArm` zonder `_LowerArm`) is opgelost met `next(..., None)` en een controle op `onder is not None`. | Feit | hoog | Staat zo in de diff. De CI-uitslag staat alleen in het keuringsbestand. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen toets verzwakt of aangepast om te slagen. Er zijn alleen toetsen en rondes bijgekomen. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` heeft een nieuwe regel voor `recht_bot.py` en de schouderwijziging. Het getal "4 in plaats van 9" staat er zonder GEZIEN/DERDEN/GOK. | Feit | hoog | architectuur.md bijgewerkt, cijfers met label |
| 3 | `rig.py` is volgens de keuring 1665 regels en groeit met deze wijziging. `recht_bot.py` is 150 regels. | Feit | midden | Bestanden onder ±400 regels |
| 4 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit | hoog | Geen persoonsgegevens |
| 5 | Dit is betaalde code en de tekst zegt "nog niet uitbrengen". Het laatste akkoord in `ontwerp.md` is voor 1.2.8, dus er is nog geen ja van Daan voor 1.2.33. | Feit | hoog | Akkoord Daan en keuring door een agent vóór live zetten |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging. De koper merkt alleen dat een VRoid-avatar met de standaard Bone Dir nu bijna alle gewrichten krijgt. | Zodra er een zip is: de 9 gewrichten op AvatarSample_D bekijken met de Read-tool (rokzoom met happen werd eerder opgemerkt, niet vergeleken). | klein |

## Deel C: is het goed genoeg?
Geen cijfers. Er is geen hoofdbeeld, omslag, thumbnail of winkeltekst gewijzigd, dus de blinde test en de vergelijking met concurrenten zijn hier niet van toepassing. Winkelbeeld en speelplezier blijven een zaak van Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Meet na de laatste commit de ronde met kleinere kogels (rij 4 van de slotkeuring) en AvatarSample_F opnieuw, want de F1-reparatie is na de slotkeuring gekomen en niet apart gekeurd.
- Maak `grens_een_kant` strenger. In 4.2 slaagt de toets ook als er geen knie geplaatst is, en hij controleert het bereik (120 tegenover 52) niet.
- Laat de CI-stap `toetsen_mens` met `CJ_RIG_FBX=1` het nieuwe pad echt raken. Volgens de eerste keuring (B2) kwam de regel "straightened" daar 0 keer voor.
- Splits `rig.py` (±1665 regels) verder op. Het bestand groeit met elke versie.
- Voeg GEZIEN/DERDEN/GOK toe aan het getal in de nieuwe regel van `architectuur.md`.
- Vraag voor het uitbrengen Daans ja bovenaan `ontwerp.md` en een live-keuring door een agent op de echte zip aan. Echte avatars, Rigify, Mixamo en 4.2.23 of 5.2.3 met de laatste zip zijn alleen uit logs bekend.

---
Automatische keurder, model `claude-sonnet-5-5`, 42049 tokens in, 4696 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
