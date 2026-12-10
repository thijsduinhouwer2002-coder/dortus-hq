# Keuring blender-gewrichten, Click Joints 0.1.9 klaar voor de tag, 10-12-2026, automatische keurder
Wat ik keurde: commit f520778fc (CHANGELOG.md en de zip click_joints-0.1.9.zip, de zip alleen als bestandsnaam: de inhoud is niet meegestuurd)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In CHANGELOG.md krijgen 0.1.9 en 0.1.8 de datum 10 Dec 2026 in plaats van "not released yet". Het diff doet precies dat. | Feit | hoog | n.v.t. |
| 2 | De commit zegt "uitgave-workflow op 0.1.9", maar geen workflowbestand staat in de gewijzigde bestanden. | Vermoeden | midden | De lijst is misschien alleen de productmap. Het diff van `.github/workflows/` bevestigt het. |
| 3 | De zip "uit git" kon ik niet openen. Ik weet niet of de versie in `blender_manifest.toml` 0.1.9 is of of hij gelijk is aan de bron op de tag. | Vermoeden | laag | `unzip -p ... blender_manifest.toml` en een vergelijking met `maak_zip.sh` op de tag. De toets `e2e/toets_zips.py` groen. |
| 4 | De regel over de beoordeling zegt "after your first export", "No pop-up, no button". `architecture.md` beschrijft voor 0.1.6 een knop "Rate Click Joints" na de eerste Good fit, zonder export. | Vermoeden | midden | Vergelijk met `meld.py` in de zip. Is het gedrag echt veranderd, zet het dan onder "Changed". Is het niet veranderd, schrap de regel. |
| 5 | 0.1.8 wordt vandaag als uitgebracht gedateerd. De vorige stand was "not released yet", dus misschien is 0.1.8 nooit ingediend. | Vermoeden | laag | Controleer op extensions.blender.org welke versie live staat. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast. Alleen CHANGELOG en zip zijn gewijzigd. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | De 0.1.9-sectie heeft 5 regels. Ik schat haar op ±900 tekens, dus onder de 1024 van de uitgave-workflow, maar dat is geteld op het oog. | Vermoeden | midden | Max 5 regels en 1024 tekens per versie |
| 3 | In de changelog staat de sectie 0.1.4 twee keer, met verschillende inhoud en datumnotatie. De uitgave-workflow pakt de sectie op versienummer, dus dit kan later de verkeerde tekst opleveren. Dit stond er al vóór deze commit. | Feit | hoog | Releasenotes moeten kloppen |
| 4 | `architecture.md` is niet bijgewerkt. In het zichtbare deel staat niets over 0.1.7 tot 0.1.9. Het bestand is afgekapt, dus misschien staat het verderop. | Vermoeden | laag | architectuur.md bijgewerkt |
| 5 | In de changelog staan geen persoonsgegevens, sleutels of verwijzingen naar Pro. In de zip kon ik niet kijken. | Feit (changelog), vermoeden (zip) | hoog / laag | Geen persoonsgegevens, gratis zonder Pro-link (extensions 6.1 en 6.3) |
| 6 | De regel over een beoordeling kan opnieuw afwijzing uitlokken, zoals bij Click Cuts Lite ("intrusive pop-up asking for rating"). Hier staat uitdrukkelijk "No pop-up", dus dat lijkt bewust opgelost. | Vermoeden | midden | Extensions-voorwaarden |
| 7 | In `ontwerp.md` staat geen akkoord van Daan of een agent voor gratis 0.1.9. Het laatste akkoord gaat over Pro 1.2.8. Voor deze commit, die alleen de uitgave klaarzet, is dat nog geen blokkade. Voor de tag en het uploaden wel. | Feit | hoog | Live zetten vraagt een keuring door een agent en een akkoord van Daan |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De notes zijn geschreven vanuit de gebruiker. De voorbeeldfiguur en de volgende stap (Shift + rechtermuisklik op een knie, dan Place joint) staan er duidelijk in. | Niets nodig. | klein |
| 2 | Twee nieuwe punten, "Make watertight takes the whole character" en "no longer shrinks a model with a small hole", zijn het sterkst voor de koper. Ze staan nu midden in de lijst. | Zet de watertight-regels bovenaan. | klein |
| 3 | De regel over een beoordeling staat onder "Added" als iets nieuws, terwijl ze eerder al bestond. Dat leest als een verkooptruc. | Weglaten, of eerlijk onder "Changed" zetten. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Ik zie alleen de changelogtekst, geen pagina of beeld, en ik heb geen concurrent ernaast kunnen leggen. De tekst zelf is helder en kort. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Een changelog verkoopt niet. Dat doen de winkelpagina en de plaatjes, en die zijn in deze wijziging niet aangeraakt. |
| Zou Thijs er trots op zijn? | niet te geven | Dat is smaak. Daan of Iris kijkt naar de uiteindelijke zip in Blender. |

Dit akkoord geldt alleen voor de gewijzigde changelog en de datums. Voor de tag en de upload moet eerst de zip zelf worden gekeurd (versie in het manifest, inhoud gelijk aan de bron) en moet er een akkoord in `ontwerp.md` staan.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Open de zip en controleer manifest, versie en gelijkheid met de bron, voor je de tag zet (A3).
- Controleer dat de uitgave-workflow echt op 0.1.9 staat (A2).
- Maak de beoordelingsregel in de changelog kloppend met het gedrag in de code (A4, C3).
- Ruim de dubbele sectie 0.1.4 op (B3).
- Controleer of 0.1.8 al live stond voor je hem als uitgebracht dateert (A5).
- Tel de tekens van de 0.1.9-sectie met een commando (B2).
- Vraag een akkoord voor gratis 0.1.9 vóór het uploaden (B7).

---
Automatische keurder, model `claude-sonnet-5-5`, 19477 tokens in, 6382 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
