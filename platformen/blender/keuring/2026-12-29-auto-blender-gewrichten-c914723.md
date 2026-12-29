# Keuring blender-gewrichten Click Joints gratis 0.1.15, 29-12-2026 11:01 NL, automatische keurder
Wat ik keurde: commits 23873b3..c914723 (be9d72fbb, 372553a95): alleen de tekst van `CHANGELOG.md`. De zip `uitgave/click_joints-0.1.15.zip` is binair en niet meegestuurd, dus die heb ik niet gezien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
Er is voor 0.1.15 geen opdracht of ontwerpregel in `ontwerp.md`. Ik toets daarom de changelog aan zichzelf en aan de regels in de kop van `CHANGELOG.md`.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De sectie 0.1.15 staat onder "0.1.16 (not released yet)" en boven 0.1.14. Dat klopt voor een release die van 0.1.14 is afgetakt. | Feit | Hoog | Niet nodig. |
| 2 | De sectie heeft 4 regels (max 5) en is naar mijn schatting ongeveer 800 tekens (max 1024 voor de release notes). Ze is geschreven vanuit de gebruiker. | Feit (tekens geschat) | Midden | Een telling door de workflow `click-joints-uitgave.yml`. |
| 3 | De claim dat een tweede gewricht niet meer "Too close" of "Too thin" geeft bij Exploded view of Bend, volgt uit de tekst niet. | Vermoeden | Laag | Een groene e2e-run met twee gewrichten achter elkaar in Exploded view en in Bend. |
| 4 | De claim "vorm, pasvorm en export zijn gelijk aan 0.1.14" is niet te controleren. | Vermoeden | Laag | Een diff van de add-on-code tussen 0.1.14 en 0.1.15 (alleen paneel en tips), of de toets_zips-run. |
| 5 | Of de zip versie 0.1.15 heeft en geen 0.1.16-code bevat, kan ik niet zien. | Vermoeden | Laag | `blender_manifest.toml` in de zip (versie 0.1.15) en een zip-vergelijking met de tak van 0.1.14 plus de wijzigingen. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen Pro-verwijzing, geen persoonsgegevens, geen sleutels in de changelog. | Feit | Hoog | Extensions-voorwaarden 6.1 en 6.3, persoonsgegevens. |
| 2 | Geen tests aangepast en geen bestand boven de 400 regels in deze wijziging. | Feit | Hoog | Testregel, bestandsgrootte. |
| 3 | `architectuur.md` is niet gewijzigd. Het nieuwe "First steps"-blok en de tips in het paneel staan er dus waarschijnlijk niet in. | Vermoeden | Midden | architectuur.md bijgewerkt. Bevestigen kan met een zoekopdracht naar "First steps" in `architectuur.md`. |
| 4 | Er is geen run-id, sha256 of Akkoord van Daan voor 0.1.15 genoemd, in tegenstelling tot eerdere releases. | Feit | Hoog | Releasegewoonte in `ontwerp.md`. |
| 5 | Er staan geen cijfers in de changelog en geen AI-beeld of -geluid. | Feit | Hoog | GEZIEN/DERDEN/GOK, Steam. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik heb alleen tekst gezien, geen paneel.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het blok "First steps: two knees" met negen stappen zou de eerste minuut duidelijker maken. Dat het dicht begint, houdt het paneel kort. Of het ook leuk is, weet ik niet. | Een schermafbeelding van het paneel, open en dicht, op tak `schermen`. | Klein |
| 2 | Een nieuwe gebruiker weet bij de tweede knip nu wat hij moet doen: een tip wijst het te knippen deel aan. Het is nog niet duidelijk of de tip ook verschijnt als de gebruiker hem nodig heeft. | Controleer in Xvfb of de tips op het juiste moment en niet steeds verschijnen. | Klein |

## Deel C: is het goed genoeg?
Ik geef geen cijfers, omdat ik niets heb gezien en niets heb kunnen vergelijken met een concurrent. Daan of Iris keurt het paneel nog op beeld en speelplezier. Het is hier geen eerste klantbeeld (hoofdbeeld, omslag of thumbnail), dus de blinde test is niet nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen. Het akkoord geldt alleen voor de tekst van de changelog.

**Kan:**
- Voor het uitbrengen op extensions.blender.org: noem de e2e-run (4.2, 5.2 en 5.3), de sha256 van de zip en de toets_zips-uitslag in `ontwerp.md`, en laat Daan het paneel keuren (deel A 3 tot 5).
- Controleer dat `architectuur.md` het "First steps"-blok en de tips beschrijft (deel B 3).
- Controleer dat de zip precies de 0.1.15-inhoud heeft, zonder code uit de sectie 0.1.16 (deel A 5).

---
Automatische keurder, model `claude-sonnet-5-5`, 19419 tokens in, 4489 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
