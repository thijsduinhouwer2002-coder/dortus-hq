# Keuring blender-gewrichten Pro 1.2.39 (testversie), 01-01-2027 22:42 NL, automatische keurder
Wat ik keurde: commit 9b19bdf29 (6c24c60..9b19bdf): `afstand.py`, `rig.py`, `scharnier_vorm.py` onder `producten/blender-gewrichten/click_joints/betaald/`
Akkoord: ja

(Alleen voor een testversie. Uitbrengen kan pas na een groene e2e op de figuren die al werkten, zie de kan-lijst.)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Bij een figuur waarvan het hoofdbot de nek is, gaat de nek eerst. De kraag van die snede telt niet meer mee bij de afstand tot schouder, elleboog en knie (`kraag_weg`, `kogel_van(kraag=False)`). | Feit (uit de code) | Hoog | Een e2e-run met Rogue (KayKit) met alle gewrichten en de beweegproef. |
| 2 | Bij grote hoofden met korte armen (Carol North) volgt één nieuwe ronde met de nek eerst. De lus kan niet oneindig draaien, want `hoofd_nek` is daarna gevuld. | Feit | Hoog | Een log met de regel "again with the neck first" en daarna alle armen gelukt. |
| 3 | Bij dikke, korte leden wordt de snede nog eens geprobeerd met de kogel op het ruimste punt van het lid (`nek_ruim_plekken`). Dat gebeurt pas nadat alles faalde. | Feit | Midden | `nek_ruim.py` zit niet in deze wijziging. Een log met de regel "again in the middle of the limb" op een figuur met dikke leden. |
| 4 | De heup heeft drie rondes: eerst dichter bij de nek (bij "too close"), dan de as midden in het lid (bij "too thin"). | Feit | Midden | Een run met Prototype Pete waarin de heup lukt zonder dat de nek breekt. |
| 5 | `rig.py` importeert nu `from . import afstand` binnen de functie. Gebruikt dezelfde functie `afstand` eerder (regel ±1508 of 1868), dan geeft Python een UnboundLocalError. | Vermoeden | Laag | Een groene e2e of een blik op de functiegrenzen in `rig.py`. |
| 6 | Voor niet-heup staat `dicht_op` in `heup_scharnier` nu altijd aan, ook bij het eerste scharnier. Dat is een gedragswijziging buiten de nek-figuren. | Vermoeden | Midden | Een regressierun op figuren die al slaagden (Shino, AvatarSample_D), met dezelfde bereiken als voorheen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test of testuitslag in de wijziging voor de nieuwe paden (nek eerst, ruimste punt, heup in drie rondes). | Feit | Hoog | Toetsbaar in de echte Blender. De e2e kan buiten deze diff staan. |
| 2 | Er zijn geen bestaande tests aangepast. | Feit | Hoog | Tests niet aangepast om te slagen: goed. |
| 3 | `rig.py` is ver boven de ±400 regels en wordt langer (ongeveer +60 regels). | Feit | Hoog | Bestanden onder ±400 regels. Het was al te groot, de nieuwe logica had in een eigen module gekund. |
| 4 | `architectuur.md` en `CHANGELOG.md` zitten niet in deze commit. De nieuwe vlag `kraag_weg` en de nek-eerst-volgorde staan dus niet beschreven. | Vermoeden | Midden | architectuur.md bijgewerkt. Eerdere 1.2.39-commits kunnen het al gedaan hebben. |
| 5 | De opmerkingen zeggen "GEZIEN" (Rogue, Carol North, Prototype Pete, maten 142 en 181 mm) zonder runnummer. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK: het label staat er, de bron niet. |
| 6 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. Er is geen AI-beeld of -geluid en er is geen spelerstekst. | Feit | Hoog | Persoonsgegevens, Steam. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik zie alleen code, geen beeld of gebruik. Of de figuren met groot hoofd er na de snede netjes uitzien, kan ik niet zeggen. | Daan kijkt naar de nek, schouder en ellebogen van Rogue en Carol North op het scherm, en naar de beweegproef. | klein |
| 2 | Er is geen cijferlijst (deel C, 1 tot 10) gegeven: dit is een tussenversie en geen klantbeeld. De blinde test is niet van toepassing. | Een cijfer pas bij de uitbrengkeuring. | klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voor uitbrengen: een groene e2e (4.2, 5.2, 5.3) met regressie op figuren die al slaagden, en een log van de nieuwe paden op Rogue, Carol North en Prototype Pete.
- Controleer dat `afstand` in `rig.py` niet door de nieuwe lokale import te laat gebonden wordt (deel A 5). Controleer ook dat `te_dun` nergens anders meer wordt gebruikt.
- Zet de nieuwe logica in een eigen module in plaats van in `rig.py`.
- Werk `architectuur.md` en `CHANGELOG.md` bij met `kraag_weg`, nek eerst en de heup-rondes.
- Zet bij de GEZIEN-cijfers een runnummer.
- Daan of Iris keurt beeld en gebruik van de nek en de leden.

---
Automatische keurder, model `claude-sonnet-5-5`, 26751 tokens in, 5611 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
