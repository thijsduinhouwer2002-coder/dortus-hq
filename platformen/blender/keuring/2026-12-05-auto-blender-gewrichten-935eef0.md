# Keuring blender-gewrichten, winkelzin "all 9 joints" alleen voor Blender 5.2 en 5.3, 05-12-2026, automatische keurder
Wat ik keurde: commit 935eef0b1 (882d18b..935eef0): CHANGELOG.md, KAART.md, winkel/plak-42-eerlijk.md, winkel/pro-volgende.md
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging raakt alleen tekst. De zin "all 9 joints" geldt nu alleen voor 5.2 en 5.3, met een eerlijke regel dat 4.2 LTS gewrichten kan overslaan. Dat past bij de opdracht: eerlijke winkelbeloftes en 4.2 als minimumversie. | Feit | Hoog | Alleen de diff gelezen. |
| 2 | De 4.2-cijfers (6 van 9 zonder haar, 8 van 9 met haar, e2e 47525187736) staan in KAART.md als GEZIEN. Ik heb de run niet zelf kunnen openen. | Vermoeden | Midden | Het log van die run, of de e2e-regels uit toetsen_vroid_haar.py. |
| 3 | KAART.md noemt voor 4.2 zonder haar "7 van 9" en "6 van 9" in één alinea. Waarschijnlijk is dat een oudere run naast een nieuwere, maar dat staat er niet bij. | Feit | Hoog | Een zin die zegt welke run de huidige stand is. |
| 4 | De plakkaart spreekt van de "live 1.2.15-zin" op Gumroad, Superhive en BOOTH. KAART.md en pro-volgende.md zeggen dat 1.2.15 "nog niet uitgebracht" is. Eén van de twee klopt niet. | Feit (tegenstrijdig) | Midden | Curl op de winkelpagina's: staat 1.2.15 al live? |
| 5 | De plakkaart noemt de Japanse pagina en BOOTH, maar niet de Engelse dortus.com/avatar/. Die kan dezelfde zin bevatten. | Vermoeden | Laag | Curl op dortus.com/avatar/ en zoeken naar "9 joints". |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen code of test aangepast, dus er is niets aangepast om te slagen. architectuur.md hoeft niet bij. | Feit | Hoog | Tests en architectuur |
| 2 | De nieuwe cijfers zijn gemarkeerd als GEZIEN, met runnummer en commit. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | Geen persoonsgegevens of sleutels in de diff. | Feit | Hoog | Geen persoonsgegevens |
| 4 | De plakkaart herhaalt de regel dat webpagina's met curl worden gelezen en niet met WebFetch. | Feit | Hoog | Skill keuren |
| 5 | Bestandsgrootte kan ik niet goed zien. KAART.md heeft hele alinea's op één regel. | Vermoeden | Laag | `wc -l` en `wc -c` op KAART.md |
| 6 | De regel in CHANGELOG.md "Next" is nu langer (±600 tekens). De sectie voedt de release-notes met een limiet van 1024 tekens, en de hele sectie lijkt daar al ruim boven te zitten. De regel gaat bovendien over Figure from rig, dat volgens architectuur.md alleen in Pro zit, terwijl dit het changelog van de gratis versie is (ToS 6.2). Dat speelde al vóór deze commit. | Vermoeden | Midden | Tekens van de sectie tellen vóór `click-joints-uitgave.yml` draait, en nagaan of de Pro-regels naar een Pro-changelog moeten. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | "one or more joints can be skipped" is eerlijk maar vaag. Een 4.2-koper wil weten wat hij krijgt. | Noem het concreet: "6 to 8 of 9 on 4.2" en raad 5.2 of nieuwer aan voor de avatar-workflow. | Klein |
| 2 | Veel avatarmakers zitten waarschijnlijk op 4.2 LTS, omdat dat de minimumversie is. Voor hen is de belofte nu zwakker. | Kijk of de 4.2-gaten (nek, schouder, heupen) te verhelpen zijn, of zet een kopje "Best on 5.2+" op de pagina. | Midden |

## Deel C: is het goed genoeg?
Er is geen beeld, video, spel of pagina gewijzigd. Alleen de tekst voor de winkel is aangepast. Ik geef daarom geen cijfers: uit tekst kan ik niet beoordelen of het er top uitziet of of Thijs er trots op is. De blinde test is hier niet van toepassing. De plakkaart wordt pas een winkeltekst als hij is geplakt, en dan keurt Daan de pagina's.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Deel A 4: zoek uit of 1.2.15 al live staat en maak KAART.md, pro-volgende.md en de plakkaart gelijk. Zo niet, dan is "live" op de plakkaart fout.
- Deel A 3: zet erbij welke 4.2-run de huidige stand is (6 of 7 van 9 zonder haar).
- Deel A 5: controleer ook dortus.com/avatar/ met curl en voeg die pagina toe aan de plakkaart.
- Deel B 6: tel de tekens van de changelogsectie en haal Pro-regels uit het gratis changelog voor de uitgave.
- Deel C 1: maak de 4.2-zin concreter met getallen.

---
Automatische keurder, model `claude-sonnet-5-5`, 23297 tokens in, 4828 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
