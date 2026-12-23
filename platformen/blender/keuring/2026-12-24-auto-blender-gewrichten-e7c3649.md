# Keuring schermproef wegwijs (Click Joints), 24-12-2026, automatische keurder
Wat ik keurde: commit e7c3649 (`e2e/scherm_wegwijs.py` plus 20 schermbeelden, de beelden zelf niet gezien)
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Beloofd in de commit: de proef klikt echt en stopt als een klik niet aankomt.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Nieuwe functie `eis()` logt OK of FOUT en gooit een `RuntimeError`. Dat staat in de diff. | Feit | hoog | n.v.t. |
| 2 | Check mesh, de shift-rechtsklik voor de cursor en de eerste Place joint gaan nu met de muis. Elk heeft een eis: nieuwe sleutels op het model, cursor verplaatst, precies 2 delen. | Feit (code) | hoog | Een groene run waarin de regels "OK Check mesh met de muis" en "OK snede 1 met de muis" staan. |
| 3 | De knopposities zijn vast: y=281 en y=532 op een scherm van 1920x1080. Een andere paneelindeling of een andere versie kan de klik laten missen. | Vermoeden | midden | Een run op 4.2.23 en 5.3.0 waarin beide eisen slagen. De bijgeleverde "voor"-beelden met de oude zip zouden dat ook tonen. |
| 4 | De cursoreis is `cursor.length > u`. Dat is zwak: een klik die ergens anders landt, bijvoorbeeld op de rand van het lijf, slaagt ook. | Vermoeden | midden | Ook de cursorpositie vergelijken met het beoogde punt. |
| 5 | Convert to mm en de tweede Place joint gaan nog via hun operator. De docstring zegt dat eerlijk. De commitzin "klikt echt" is dus maar deels waar. | Feit | hoog | n.v.t. |
| 6 | Het script slaat nu `4a-na-snede-1.png` en `4b-geweigerde-snede.png` op. De meegecommitte beelden heten nog `…-4-geweigerde-snede.jpg`, en 4a/4b staan er niet bij. De beelden komen dus waarschijnlijk niet uit deze versie van het script. | Vermoeden | midden | De bestandslijst van de run, of nieuwe beelden met 4a en 4b. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast om te slagen. De proef is strenger geworden, met eisen erbij. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | hoog | Geen persoonsgegevens |
| 3 | De bestandsgrootte van `scherm_wegwijs.py` is niet te zien. Het is een proefscript van rond de 170 regels, dus waarschijnlijk ruim onder 400. | Vermoeden | midden | Bestanden onder ±400 regels |
| 4 | `architectuur.md` is niet bijgewerkt. Voor een proefscript lijkt dat niet nodig. | Vermoeden | midden | architectuur.md bijgewerkt |
| 5 | De beelden zijn schermafbeeldingen uit Blender. Er is geen AI-beeld, en ze zijn niet voor Steam. | Vermoeden | midden | Geen AI-beeld op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Dit zijn interne proefschermen, geen product dat een klant speelt. Ik heb de beelden niet gezien, dus ik zeg niets over uiterlijk. | Daan of Iris kijken de "voor/na"-paren na. | klein |
| 2 | Het stap-3-beeld is nu het resultaat van een echte klik op Check mesh. Dat is dichter bij wat een beginner ziet. | Doe hetzelfde voor Convert to mm, zodra de knop een vaste plek heeft. | midden |

## Deel C: is het goed genoeg?
Niet van toepassing: het zijn interne proefbeelden, geen hoofdbeeld, omslag of thumbnail voor een klant. Er is geen blinde test nodig en ik geef geen cijfers, want ik heb de beelden niet gezien.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Haal de knopposities uit de zijbalk (via de regio of de knoptekst) in plaats van vaste pixels y=281 en y=532.
- Maak de cursoreis scherper: vergelijk de positie met het beoogde punt, niet alleen "niet in de oorsprong".
- Leg uit of de beelden `4-geweigerde-snede` in de commit uit deze scriptversie komen. Het script maakt nu 4a en 4b.
- Noem in de commit of bij de run het nummer van de groene run, zodat "klikt echt" te controleren is.

---
Automatische keurder, model `claude-sonnet-5-5`, 23124 tokens in, 2919 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
