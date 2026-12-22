# Blender-proef bij aanvulling.patch Free 0.1.15, di 22 dec 2026 08:40 NL, HP-halfuurronde

Wat ik keurde: `aanvulling.patch` en de schermbeelden `42.png` en `53.png` uit 5cf7affffb. Maker is Codex, ik bouwde niets.

**Geen tweede oordeel. De keuring van de hoofdchat (2490db0163, `../free-0115-keuring.md`) geldt: ja, met de H-tip aangepast in de eindzip. Dit is het bewijs in echte Blender dat daar nog ontbrak.**

Hoe: beide patches na elkaar op een losse kopie van main, allebei schoon. Daarna `draw()` van het paneel gedraaid in Blender 4.2.23 en 5.3.0 op de achtergrond, met een nagemaakte layout die de labels opvangt. 13 standen, uitslag in beide versies gelijk, geen fout. **De nieuwe tip is niet op een scherm gezien.** De kopie komt van main, dus gesloten.py wijkt daar af van 0.1.14. De tipcode gebruikt dat bestand niet.

## Bevestigd in Blender, al uitgezet door de hoofdchat
| # | Bevinding | Bewijs | Zekerheid |
|---|---|---|---|
| M1 | De tip "Sample blocked? Select the object in front and press H" blijft staan bij elk ander actief object, zolang het ongesneden voorbeeld zichtbaar is. Wie na het bekijken van het voorbeeld een eigen model kiest, krijgt dus het advies iets te verbergen, en het gekozen object is dan het eigen model. Toon de tip alleen als het actieve object het voorbeeld echt omsluit of als er niets zichtbaars actief is. | GEZIEN, stand 6 en 10 | hoog |
| M2 | De nieuwe tip in beeld in 4.2 en 5.3. De twee beelden tonen het eerste pakket, en van de open hulp alleen stap 1 en het begin van stap 2. | GEZIEN | hoog |

## Kan
| # | Bevinding | Bewijs |
|---|---|---|
| K1 | Na H op de kubus blijft er "press H" staan, terwijl dat al gedaan is. Beter in die stand alleen "Now click the sample." | GEZIEN, stand 4 en 7 |
| K2 | Bij de startkubus staat onder de hulp een rode knop "Convert to mm" (2000 mm). Een beginner kan die aanzien voor de eerste stap. Bestond al, hoort niet bij deze patch. | GEZIEN in beide beelden |

## Goed
- Wel een tip bij kubus gekozen en kubus verborgen, geen tip zonder voorbeeld of bij een verborgen voorbeeld. De tips na de eerste snede zijn ongewijzigd. GEZIEN.
- De tips uit het eerste pakket passen op de breedte in beide beelden, niets afgekapt. De langste nieuwe regel telt 32 tekens, evenveel als de langste bestaande. GEZIEN; dat hij past is daarmee een verwachting.
- Tekst: geen Pro, prijs, winkel of link. Heropenen en scrollen staan er nu in. GEZIEN.
- Changelog: 2 regels, en de kop past op de zoekregel van de uitgave. GEZIEN in de workflow, niet gedraaid.

## Let op bij plaatsen
Een push van `producten/blender-gewrichten/CHANGELOG.md` naar main start vanzelf `click-joints-uitgave.yml`, nu nog voor 0.1.14. Zonder tag volgt geen upload naar Blender, wel een CI-run die de bestanden van de release 0.1.14 opnieuw neerzet. Houd het changelog dus in de losse kopie tot de uitgave. De zip 23babf62 bevat deze aanvulling niet, dus daarna is een nieuwe zip met nieuwe hash nodig.
