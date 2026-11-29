# Keuring blender-gewrichten, Figure from rig leest elk Mixamo-voorvoegsel (#526), 29-11-2026 14:13 NL, automatische keurder
Wat ik keurde: commit 31b86cdaa (39c97af..31b86cd): `click_joints/betaald/rig.py`, `e2e/toets_namen.py`, `e2e/toetsen_rig.py`, `winkel/pro-volgende.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Getoetst tegen de commitbeschrijving en de vier namen uit de test. Het issue zelf (#526) zag ik niet. De opdracht in `ontwerp.md` loopt tot Pro 1.2.8 en noemt dit werk niet.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `kant_en_kern` haalt nu alles tot en met de laatste ":" weg en daarna `mixamorig<cijfers>_`. Dat dekt `mixamorig3:`, `mixamorig12:`, `mixamorig_`, `mixamorig5_` en `Armature_mixamorig:`, dus de namen uit de commit. | Feit (uit de code gelezen) | Hoog | Een groene run van `toets_namen.py` en `toetsen_rig.py`. |
| 2 | Andere rigs (Rigify, Unreal, Daz, CC, VRoid, ARP) hebben geen ":" in hun namen en blijven gelijk. De oude lijstjes `mixamorig:`, `mixamorig1:` en `mixamorig2:` zitten nu in de algemene regel. | Feit | Midden | De rest van `herken()` en `kant_en_kern` staat niet in de wijziging. De bestaande namen in `VERWACHT` moeten blijven slagen. |
| 3 | De toets eist ook de leesbare naam ("Left knee", "Right hip") voor vier namen. Dat is nieuw, want de oude toets keek alleen naar de soort. | Vermoeden | Midden | `herken()` moet precies die labels teruggeven. Dat blijkt uit een run. |
| 4 | De toets zonder Blender knipt `rig.py` af bij "# ---------- Operator" en laadt het deel erboven met een lege mathutils. Dat werkt alleen als die kopregel bestaat en dat deel geen `bpy` gebruikt. | Vermoeden | Midden | Eén keer `python3 -I e2e/toets_namen.py` draaien en kijken of het afsluit met exit 0. |
| 5 | In de wijziging staat geen run of log waaruit blijkt dat de tests slagen. | Feit | Hoog | Een run-id van de e2e met 4.2, 5.2 en 5.3. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De lijst met namen is verplaatst naar `toets_namen.py` en uitgebreid. Er is niets weggehaald en de labelcontrole is strenger. Dat is geen aangepaste test om te slagen. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | De nieuwe bestanden en wijzigingen zijn klein. De totale lengte van `rig.py` zie ik niet. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet aangepast. Of het de naamregels van `rig.py` beschrijft, zie ik niet. | Vermoeden | Laag | architectuur.md bijgewerkt |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de gewijzigde bestanden. | Feit | Hoog | Geen persoonsgegevens |
| 5 | In `pro-volgende.md` staat de bewering "Mixamo Rig heeft hem in zijn README" zonder label. | Feit | Hoog | Bronnen met GEZIEN/DERDEN/GOK |
| 6 | De nieuwe toets staat in geen enkele workflow die in deze wijziging zit. Hij draait alleen mee via `toetsen_rig.py` in Blender, of als iemand hem met de hand draait. | Feit | Midden | Tests moeten echt draaien |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen, alleen een naamherkenning en een changelogregel.

| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een Mixamo-gebruiker met `mixamorig7:` kreeg eerst "no joints found" en krijgt nu gewrichten. De changelogregel is duidelijk en vanuit de gebruiker geschreven. | Niets nodig. | klein |
| 2 | Een rig met een andere naam die nog steeds niets oplevert, krijgt waarschijnlijk dezelfde melding. Die kan de eerste paar botnamen laten zien, zodat de gebruiker ziet wat er mis ging. | Bij "no joints found" een paar herkende of gemiste botnamen tonen. | klein |
| 3 | De FAQ-vraag over de Blender-fout `acquire(): cookie doesn't exist` helpt kopers die bij het installeren vastlopen. | Opnemen in de eerstvolgende tekstronde, zoals al genoteerd. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: geen hoofdbeeld, omslag, thumbnail, spel of winkelbeeld in deze wijziging. Daarom geef ik geen cijfers en is er ook geen blindtest nodig. Dit blokkeert het akkoord niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai `python3 -I e2e/toets_namen.py` en de e2e en zet het run-id in de keuring. Zonder run is "slaagt" een vermoeden (A3, A4, A5).
- Controleer of `herken()` echt "Left knee" en "Right hip" teruggeeft en of de markering "# ---------- Operator" in `rig.py` staat.
- Zet `toets_namen.py` als vaste stap in de workflow, zodat hij elke push draait (B6).
- Kijk of `architectuur.md` de naamregels van `rig.py` noemt en pas dat zo nodig aan (B3).
- Zet bij de README-bewering in `pro-volgende.md` het label DERDEN (B5).
- Laat bij "no joints found" zien welke botnamen zijn gelezen (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 23068 tokens in, 5511 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
