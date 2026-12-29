# Keuring blender-gewrichten Pro 1.2.33 (knie met grens aan één kant, schouder bij korte botten), 28-12-2026, automatische keurder
Wat ik keurde: commit f226dff38 (9d03dc3..f226dff): `architectuur.md`, `betaald/recht_bot.py`, `betaald/rig.py`, `e2e/toetsen_rig_omhoog.py`
Akkoord: ja

Ik zie alleen tekst. Er staat geen testuitslag bij, dus alles hieronder over "werkt het" is een vermoeden.

## Deel A: doet het wat beloofd is?
De opdracht is het commitbericht, in lijn met de rig-regels in `ontwerp.md` en `architectuur.md`. Het laatste akkoord in `ontwerp.md` gaat over 1.2.8 en dekt deze wijziging niet.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Knie met een grens aan één kant: `_houd_stand` laat een bot met eigen grens staan, en het bot met dezelfde sleutel aan de andere kant ook. De rechterknie krijgt zo dezelfde grens en buigkant. De logica klopt met de beschreven fout. | Feit (code) en vermoeden (werking) | midden | Een groene run van `toetsen_rig_omhoog.py` in 4.2.23, 5.2.3 en 5.3.0 met "buigt naar achteren" voor Left en Right knee. |
| 2 | Schouder bij korte botten: `driekwart` pakt voor een rechtgezet bot met kinderen de kop van het verste kind. Dat komt overeen met de bestaande regel voor scheve botten. | Vermoeden | midden | Een run op VRoid AvatarSample_D met een schouder die geplaatst wordt. |
| 3 | In `draaien` telt nu ook de hoek met het langste kind. Een bot wordt daardoor minder snel rechtgezet. Dit kan de eerdere winst van 9 in plaats van 4 gewrichten op VRoid raken. | Vermoeden | midden | De vierde ronde van `toetsen_reis_vroid.py` blijft op 9 van 9 gewrichten. |
| 4 | De nieuwe toets `grens_een_kant` beweert alleen "beide knieën geplaatst" bij Blender 4.5 of nieuwer. Op 4.2 slaagt de eis ook met 0 knieën, en de buigkant-controle wordt dan overgeslagen. | Feit (code) | hoog | Op 4.2 loggen hoeveel knieën gezien zijn. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bestaande toets is aangepast. Er is één toets bijgekomen. | Feit | hoog | Tests niet aangepast om te slagen: ok |
| 2 | `architectuur.md` is bijgewerkt: recht_bot, `_houd_stand` en de toets staan erin. | Feit | hoog | architectuur.md bijgewerkt: ok |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens: ok |
| 4 | De wijziging voegt geen cijfers toe, en dus ook geen cijfers zonder label. | Feit | hoog | GEZIEN/DERDEN/GOK: niet van toepassing |
| 5 | `rig.py` is meer dan 1300 regels, ver boven de ±400. Dat was al zo, maar het groeit door. | Feit | hoog | Bestanden onder ±400 regels |
| 6 | Voor de schouderwijziging (`cj_recht` in `driekwart`) staat geen eigen toets in de diff. Alleen de knie heeft er een. | Feit | midden | Elke gedragswijziging een toets |

## Deel C: zou een gebruiker het leuk en fijn vinden?
De wijziging bevat geen beeld, geluid of winkeltekst, dus ik kan er geen cijfers voor geven.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een koper merkt dit pas aan het resultaat: knieën die naar achteren buigen en schouders die op de goede plek komen. Dat kan ik niet zien. | Daan of Iris kijkt naar een scherm van de VRoid-figuur met beide knieën gebogen. | klein |
| 2 | Voor beelden die een klant eerst ziet is de blinde test niet nodig, want er is geen nieuw beeld. | Geen actie | klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Zet de uitslag van de CI-run (4.2.23, 5.2.3, 5.3.0) bij de commit of in `architectuur.md`, met GEZIEN. Nu is werking alleen een vermoeden.
2. Maak de toets op 4.2 strenger of log daar het aantal geplaatste knieën, zodat de controle niet stil wegvalt.
3. Voeg een toets toe voor de schouder bij korte botten (`cj_recht` in `driekwart`).
4. Controleer dat de vierde ronde in `toetsen_reis_vroid.py` nog 9 van 9 gewrichten geeft na de aanpassing in `draaien`.
5. Splits `rig.py` op zodra het kan.
6. Geef uitbrengen van Pro 1.2.33 een eigen akkoord van Daan. Het laatste akkoord in `ontwerp.md` is voor 1.2.8.

---
Automatische keurder, model `claude-sonnet-5-5`, 27327 tokens in, 4256 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
