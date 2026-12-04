# Keuring blender-gewrichten VRoid-proef (glTF-import, 7 van 9 gewrichten), 04-12-2026, automatische keurder
Wat ik keurde: commit d4b74f6d0 (6d48991..d4b74f6): `proeven/vroid-avatarsample-d.md`, `proeven/vroid/proef_vroid.py`, `proeven/vroid/render.py`. De twee png's zijn niet meegestuurd en dus niet bekeken.
Akkoord: ja

## Deel A: doet het wat beloofd is?
Dit is een proef met notitie, geen verandering aan de add-on zelf. Ik toets tegen de eigen claim in de notitie: "oorzaak is de glTF-import, 7 van 9 gewrichten op 300 mm".

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De claim dat `bone_heuristic="TEMPERANCE"` de ellebogen en schouders oplost, staat consistent in tabel en script. `CJ_BOTTEN` is nu instelbaar, standaard "BLENDER". | Feit (uit de tekst) | hoog | Het scriptlog van een run met `CJ_BOTTEN=TEMPERANCE` en één met `BLENDER` op dezelfde glb. |
| 2 | De cijfers kloppen onderling: 5 plus 4 overgeslagen is 9, en 7 plus 2 heupen is 9. | Feit | hoog | n.v.t. |
| 3 | "Alles waterdicht" en "8 delen" kan ik niet uit de wijziging halen. Er staat geen log of uitvoer bij, alleen de tabel. | Vermoeden | midden | Het log van de proef met de regels voor gesloten en aantal delen. |
| 4 | De kop zegt "GEZIEN", maar het beeld is niet meegestuurd en ik kan het niet zien. Of de kogels op het lijf zichtbaar zijn, weet ik dus niet. | Vermoeden | laag | `vroid-d-300mm-uit-elkaar.png` bekijken met Read. |
| 5 | De oude punten 1 en 2 (ellebogen "mogelijk een fout", rok) staan er nog onder, terwijl de oorzaak voor de ellebogen nu bekend is. | Feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests aangepast. Alleen proefscripts en notitie zijn gewijzigd. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | Bestanden zijn klein en `architectuur.md` hoeft niet mee, want de add-on is niet veranderd. | Feit | hoog | ±400 regels, architectuur bijgewerkt |
| 3 | Er staan geen persoonsgegevens of sleutels in. De paden `/home/claude/...` zijn onschuldig. | Feit | hoog | Geen persoonsgegevens |
| 4 | De aanname dat de VRM Add-on botten ook naar hun kind laat wijzen is terecht als GOK gemarkeerd. De hoofdclaim heeft wel GEZIEN, maar zonder log erbij in de wijziging. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | De licentie van AvatarSample_D staat nergens. Alleen Base_Female heeft "CC0". Voor een demofilm of winkelbeeld moet dit vaststaan. | Vermoeden | midden | Rechten van beeldmateriaal, geen AI-beeld op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zag geen beeld of spel, dus alleen wat uit de tekst volgt.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een gebruiker met een standaard glTF-import krijgt "Too thin here for a hinge" terwijl de echte oorzaak de botrichting is. Dat is misleidend en voelt als een fout van de add-on. | Waarschuw in het paneel als de botten van de rig niet naar hun kind wijzen, met de tip "Bone Dir: Temperance". | midden |
| 2 | VRoid is een groot publiek voor figuurprinters. Zonder gidsregel haakt een nieuwe gebruiker meteen af op ellebogen en schouders. | Zet de importtip in de productbeschrijving en de eerste-stappen-gids. | klein |
| 3 | Heupen en rok blijven mislukken bij dit populaire figuurtype. In een demo valt dat op. | Eerlijke melding in de tekst, of toon een demo met een figuur zonder rok. | midden |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is een interne proefafbeelding, geen hoofdbeeld, omslag of thumbnail voor klanten. Ik geef geen cijfers omdat ik de beelden niet zag. Bij gebruik als winkelbeeld is eerst de blinde test nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voeg het proeflog toe (aantal delen, gesloten, overgeslagen gewrichten per variant) naast de tabel (A3, A4).
- Markeer de oude punten 1 en 2 in de notitie als achterhaald of opgelost, zodat niemand de ellebogen nog als add-on-fout leest (A5).
- Leg de licentie van AvatarSample_D vast voordat een beeld ervan naar buiten gaat (B5).
- Overweeg de waarschuwing voor de botrichting in Pro (Deel C1). Dat is een besluit van Bram, want de bouwstop geldt.
- Bekijk `vroid-d-300mm-uit-elkaar.png` met Read voordat je "GEZIEN" op het beeld laat staan.

---
Automatische keurder, model `claude-sonnet-5-5`, 20918 tokens in, 3713 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
