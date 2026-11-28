# Keuring blender-gewrichten 0.1.3 (Pro 1.2.10), 28-11-2026, automatische keurder
Wat ik keurde: commits 560eb9b..cd8d22d (cd8d22db9), alleen de tekst van de diff, niets gedraaid
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: de commit en de changelog-regel van 0.1.3 ("een knie bij losse tenen laat geen teenstukjes meer in het lichaamsdeel"). In ontwerp.md (afgekapt) staat nog geen ja voor 0.1.3 of 1.2.10.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `_samen` telt de vereniging pas als goed als elk punt van het lid in H ligt (`_lid_buiten`). Valt dat tegen, dan eerst `_voxel`, daarna de oude terugval. Dat past bij de oorzaak die de bouwer noemt (tenen die weggelaten worden). | Feit (code), werking is vermoeden | midden | Een groene run van `toetsen_tenen.py` op 4.2.23 en 5.3.0 met de regel `deel A: lijf en ogen, geen losse stukjes`. |
| 2 | Er staat geen runnummer bij de commit. Het bericht zegt "e2e op de echte 1.2.10", maar ik zie geen uitslag. | Vermoeden | midden | Het runnummer en het log met `[cj-tenen] KLAAR 0 FOUT`. |
| 3 | De test eist `buiten == 0`, zonder de 2% die Pro in `omhulsel.py` toestaat (`BUITEN_MAX`). In een holte klopt het controlepunt volgens de eigen architectuur niet altijd. Een goede snede kan daardoor afgekeurd worden en in de "los"-terugval belanden, waar Manifold onbetrouwbaar was. | Vermoeden | midden | De bestaande e2e (army_man, Rigify, Meshy-knight) groen na deze wijziging, en `h_soort` in het log. |
| 4 | De wijziging geldt ook voor Pro: `omhulsel.samen_schoon` roept met Manifold deze `_samen` aan. Alleen de gratis tenentoets is in de diff te zien. | Feit | hoog | Pro-e2e groen op 1.2.10 (4.2.23, 5.2.3, 5.3.0). |
| 5 | Het volumeverlies van de voxelvorm is begrensd op 6% en wordt getoetst (keuring #326 K1). De tijd van de voxelstap (grens 250000 vlakken met Manifold) wordt niet getoetst. | Feit | midden | Een tijdmeting in het log; het ontwerp eist onder 5 s per gewricht. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In `toets_zips.py` zijn de GEKEURD-hashes van `een_lid.py` en het manifest aangepast. Dat is hier de bedoelde bewaker en er staat een toelichting bij, geen verzwakking van een toets. De hashes zelf kon ik niet narekenen. | Feit | hoog | Tests niet aangepast om te slagen: ok |
| 2 | De commentaarregel in `toets_zips.py` zegt "Wacht op keuring Daan", terwijl de commit "Daan ja #326" noemt. Dat ja staat niet in ontwerp.md. | Feit | midden | Akkoord van Daan vastleggen in ontwerp.md voor uitbrengen |
| 3 | `architectuur.md` is bijgewerkt voor `een_lid.py` (0.1.3), met oorzaak, drempels en toets. | Feit | hoog | architectuur.md bijgewerkt: ok |
| 4 | `een_lid.py` is al langer dan ±400 regels (de diff reikt tot voorbij regel 420) en groeit met ruim 60 regels. | Feit (de precieze lengte is een vermoeden) | midden | Bestanden onder ±400 regels |
| 5 | Geen persoonsgegevens of sleutels in de wijziging. De nieuwe toetsfiguur is CC0 (Blender Studio). Aan de gratis kant verwijst niets naar Pro. | Feit | hoog | Geen persoonsgegevens, ToS 6.1 |
| 6 | De vorm van `LAATSTE["h_pogingen"]` is veranderd van 4 naar 5 velden. Of een toets of log daarop leunt, zie ik niet. | Vermoeden | laag | Zoeken naar `h_pogingen` in `e2e/` |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets zichtbaars bij gekomen: het is een foutherstel in de geometrie.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Voor de gebruiker is het resultaat dat de voet heel bij het onderbeen blijft. Dat is goed, mits de run groen is. | Een beeld van de knie van Human Base Meshes voor en na de fix in de changelog of op de productpagina. | klein |
| 2 | Het ontbrekende stukje wordt stil opgevangen. Faalt ook `_voxel`, dan valt de code terug op de oude "los"-weg zonder dat de gebruiker iets leest. | Een korte melding in het paneel als `h_soort` "los" wordt. | klein |

## Deel C: is het goed genoeg?
Geen beeld, video of winkeltekst die een klant als eerste ziet, dus de blinde test geldt hier niet. Ik geef geen cijfers, want ik kan niets zien of spelen en er is geen concurrentvoorbeeld om naast te leggen. Het akkoord hangt hier niet aan.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet het runnummer van de groene e2e (Pro 1.2.10 en gratis 0.1.3, drie Blender-versies) in ontwerp.md bij het akkoord (A2, A4).
- Leg het ja van Daan voor 0.1.3 en 1.2.10 vast in ontwerp.md voor er iets wordt uitgebracht (B2).
- Overweeg de 2%-tolerantie van `BUITEN_MAX` ook in `_lid_buiten`, of toets op een tweede figuur met holtes dat geen goede snede ten onrechte wordt afgekeurd (A3).
- Splits `een_lid.py` (B4).
- Meet de tijd van de voxelstap (A5).

---
Automatische keurder, model `claude-sonnet-5-5`, 30997 tokens in, 5273 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
