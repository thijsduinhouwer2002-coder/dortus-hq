# Keuring blender-gewrichten Pro 1.2.33, 29-12-2026, automatische keurder
Wat ik keurde: commits e50024f..173b01b (recht_bot.py, rig.py, drie toetsbestanden, architectuur.md, keuringen 1.2.33), alleen als tekst gelezen
Akkoord: ja

Ik zag alleen de diff en de keuringsteksten, ik draaide niets. Wat de eerdere keurders "gemeten" noemen, neem ik over als hun bewering. Het ja geldt voor de code. Beeld en speelplezier beoordeel ik niet.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code in `recht_bot.py` doet wat het doel vraagt: een bot dat 45 graden of meer naast zijn lid ligt, krijgt een kwartslag, alleen voor het rekenen. De rig van de koper verandert niet (`RechteRig` is een kijk, `echte_arm` gaat naar `benen_vast.klaar`). | Feit (code gelezen) | Hoog | Een run op AvatarSample_D met Bone Dir "Blender" die 9 gewrichten geeft |
| 2 | De slotkeuring meldt 9 gewrichten op AvatarSample_D bij Blender, Temperance en VRM Add-on (oud: 4 of 7). Dat komt uit logs van de bouwer. | Feit uit tweede hand | Midden | De CI-log van `toetsen_reis_vroid.py` met "KLAAR 0 FOUT" op de laatste commit |
| 3 | M1 (knie opzij bij een grens aan één kant) is verwerkt met `_houd_stand`. De nieuwe toets `grens_een_kant` dekt het. De nakeuring meldt dat de oorzaak is opgelost en de buigkant weer klopt. | Feit (code en toets gelezen, uitslag uit nakeuring) | Hoog | Run van `toetsen_rig_omhoog.py` in 4.2.23, 5.2.3 en 5.3.0 op de laatste commit |
| 4 | M2 (schouders vallen weg bij korte botten) is opgelost in `driekwart` via `cj_recht`. De nakeuring meldt 9 van 9 bij botlengte 0,2 tot 0,5. | Feit uit nakeuring | Midden | Dezelfde CI-run als bij 3 |
| 5 | F1 uit de slotkeuring (`d_gewoon` bleef staan na ronde 1) is in `1a463914b` aangepakt: `d_gewoon = None` per ronde. Dat is de reparatie die de keurder zelf voorstelde en zelf testte. | Feit (diff gelezen) | Hoog | Een nieuwe vergelijking van de lus tegen 1.2.32 met de echte commit-zip |
| 6 | Alleen de eerste regel van de commit zegt dat dit "nog niet uitbrengen" is. Er is nog geen akkoord van Daan voor uitbrengen. | Feit | Hoog | Een regel "Akkoord: ja" in `ontwerp.md` |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bestaande toetsen zijn niet versoepeld. Er zijn toetsen bijgekomen (`grens_een_kant`, STANDAARD, LANG). Een kapotte toets (N1, `StopIteration` in `armen_lang`) is gerepareerd, niet omzeild. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | `recht_bot.py` is 150 regels. `rig.py` is ruim boven 400 regels (±1665) en dat was al zo. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` beschrijft `recht_bot.py`, de grensregel en de extra schouderplekken. De latere stappen (`_houd_stand`, `d_gewoon` per ronde) staan er niet in. | Feit | Midden | architectuur.md bijgewerkt |
| 4 | De docstring zegt "een rig die goed stond merkt niets". De keuring (B3) laat zien dat dit niet letterlijk klopt: de som van alle kinderen kan een goed bot toch rechtzetten. De gewrichten bleven gelijk. | Feit | Hoog | Tekst klopt met gedrag |
| 5 | De CI-stap `toetsen_mens` met `CJ_RIG_FBX=1` raakt `recht_bot.py` niet. In de keuring staat "straightened" 0 keer in het log. De dekking komt dus van andere toetsen. | Feit uit keuring | Midden | Toets moet de wijziging dekken |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff gezien. | Feit | Hoog | Geen persoonsgegevens |
| 7 | Er staan geen nieuwe cijfers zonder label of spelerstekst in de wijziging. | Feit | Hoog | GEZIEN/DERDEN/GOK, CONCEPT |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik zie geen beeld of scherm, dus ik kan dit deel niet beoordelen. De keurder noemt happen in de rokzoom boven de dijen op D. Dat is niet vergeleken met de oude uitvoer. | Beeld van D naast het resultaat van 1.2.32 leggen, voordat Daan keurt | Klein |
| 2 | De koper krijgt nu 9 gewrichten op een VRoid-avatar met standaard Bone Dir in plaats van 4. Dat is waarschijnlijk een duidelijke verbetering. | Eerst het beeld bekijken (vermoeden) | n.v.t. |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Geen beeld meegestuurd en geen vergelijking met een concurrent mogelijk |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Dit is een interne wijziging, geen winkelbeeld |
| Zou Thijs er trots op zijn? | Geen cijfer | Daan en Iris keuren beeld en gebruik |
Dit is geen eerste-indruk-beeld, dus de blinde test hoeft hier niet. De cijfers hierboven blokkeren het akkoord niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai na de laatste commit (`1a463914b`) de CI van `toetsen_rig_omhoog.py` en `toetsen_reis_vroid.py` in 4.2.23, 5.2.3 en 5.3.0. De slotkeuring keek naar `59673fc5`, een commit eerder, en het groene log van 5.2.3 hoort ook bij die commit.
- Laat de keurder rij 4 en de F1-vergelijking herhalen met de echte zip van de laatste commit.
- Geef de CI-stap `toetsen_mens` een teenbot, of laat hem de regel "straightened" nakijken, zodat de dekking niet alleen uit andere toetsen komt.
- Laat `grens_een_kant` ook het bereik controleren (120, niet 52) en in 4.2 falen als er geen knie staat.
- Laat `draaien()` dezelfde kindkeuze als `naar_kind` gebruiken en pas de docstring aan.
- Vul `architectuur.md` aan met `_houd_stand` en `d_gewoon` per ronde.
- Leg het beeld van D naast dat van 1.2.32, vooral de rokzoom. Daarna volgt het oordeel van Daan voor uitbrengen.

---
Automatische keurder, model `claude-sonnet-5-5`, 42048 tokens in, 5087 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
