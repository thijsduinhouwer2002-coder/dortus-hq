# Keuring blender-gewrichten (Pro 1.2.33 en gratis 0.1.15), 29-12-2026 13:40, automatische keurder
Wat ik keurde: commits 3c536c8..4c12ac0 (tekst en diff; recht_bot.py, rig.py, de twee e2e-toetsen, de drie keuringsbestanden, CHANGELOG en architectuur.md). De gratis zip 0.1.15 kreeg ik niet te zien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Pro 1.2.33 moet AvatarSample_D met Bone Dir "Blender" 9 gewrichten geven in plaats van 4. Volgens de keuringsbestanden en de logs van de bouwer klopt dat, en `recht_bot.py` doet wat de docstring zegt. | Feit uit tekst, zelf niet gedraaid | Midden | Een groene CI-run op 4c12ac0 met de rondes STANDAARD en LANG in 4.2.23, 5.2.3 en 5.3.0. |
| A2 | De twee blokkerende fouten uit de eerste keuring zijn volgens de nakeuring en slotkeuring opgelost: de gespiegelde knie met een grens aan één kant (M1) en de weggevallen schouders bij korte botten (M2). In de diff staan de bijbehorende reparaties (`_houd_stand`, `cj_recht` in `driekwart`) en de toets `grens_een_kant`. | Feit uit tekst en diff | Midden | `toetsen_rig_omhoog.py` groen en `grens_een_kant` groen op 4c12ac0. |
| A3 | De laatste code bevat de fix "maat per ronde" (`d_gewoon` per ronde teruggezet), die de slotkeuring als F1 voorstelde. Die slotkeuring keurde zip z36 zonder deze fix. De fix komt overeen met het voorstel, maar is zelf niet gekeurd. | Vermoeden | Midden | Slotkeuring rij 4 opnieuw draaien op de nieuwste zip, plus groene CI. |
| A4 | De slotkeuring is gedaan op eigen testfiguren. AvatarSample_D, 4.2.23 en 5.2.3 kwamen alleen uit logs van de bouwer en zijn niet zelf gedraaid. | Feit | Hoog | CI-uitslag per Blender-versie. |
| A5 | Gratis 0.1.15 belooft een fix voor "Too close" of "Too thin" bij Exploded view of Bend, en een nieuw paneelstuk "First steps: two knees". In deze wijziging staat alleen de changelog en de zip, geen code of toets. De code zat dus waarschijnlijk al in eerdere commits. | Vermoeden | Laag | De commit met de code, een groene e2e-run en de inhoud en sha256 van de zip. |
| A6 | Het kopje "0.1.15 (29 Dec 2026)" ziet eruit als een uitgebrachte versie. Voor 0.1.15 staat in het stuk dat ik zag geen akkoord. | Vermoeden | Laag | Een akkoord van Daan of Iris op het nieuwe paneel, of een kop "not released yet". |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er is geen test aangepast om te slagen. Er zijn alleen toetsen en rondes bijgekomen. In Blender onder 4.5 loggen `zacht` en de knie-toets alleen, dus daar bewaken ze niets. | Feit | Hoog | Tests niet aanpassen om te slagen |
| B2 | `recht_bot.py` is ±150 regels. `rig.py` is 1665 regels (al eerder te groot) en kreeg er ±40 bij. | Feit | Hoog | Bestanden onder ±400 regels |
| B3 | `architectuur.md` beschrijft recht_bot, `_houd_stand` en de extra schouderplekken. De fix "maat per ronde" en de paneelwijziging van 0.1.15 heb ik er niet in gezien. | Vermoeden | Midden | architectuur.md bijgewerkt |
| B4 | De nieuwe regels in architectuur.md en de commentaren in `rig.py` noemen cijfers zonder GEZIEN, DERDEN of GOK (4 tegen 9 gewrichten, 7,5 tot 12,8 mm). | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| B5 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de diff. De nieuwe code staat in `betaald/`, dus niet in de gratis build. | Feit | Hoog | Geen persoonsgegevens, twee builds |
| B6 | De CHANGELOG-sectie 0.1.15 heeft 4 regels (maximaal 5) en is naar mijn schatting ruim onder de 1024 tekens. Zij is vanuit de gebruiker geschreven. | Feit | Midden | Changelog-regels |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De uitklapbare uitleg "First steps: two knees" met negen stappen en een standaard ingeklapte stand lijkt een goede drempelverlager voor nieuwe gebruikers. Of hij leesbaar is en het paneel kort houdt, kan ik uit tekst niet zien. | Een schermafbeelding van het paneel, open en dicht, laten bekijken door Daan. | Klein |
| C2 | Dat Exploded view en Bend een tweede gewricht blokkeerden, was een valkuil voor beginners. Nu werkt het zonder uitleg, wat prettig is voor de gebruiker. | Laat de tip ook zien als het toch misgaat. | Klein |
| C3 | Pro zet botten stilzwijgend recht, met alleen een regel in de console. De koper ziet niets in het paneel. Dat hoeft niet, zolang de uitkomst klopt. | Optioneel een korte regel in het eindbericht. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Ik heb alleen tekst en geen beeld. Een cijfer zou verzonnen zijn. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Zelfde reden. Er is geen vergelijking met een concurrent mogelijk. |
| Zou Thijs er trots op zijn? | Geen cijfer | Zelfde reden. |

Dit is geen goedkeuring van het uiterlijk. Er is geen hoofdbeeld, omslag of thumbnail meegestuurd, dus de blinde test is niet van toepassing. Het nieuwe paneelstuk van gratis 0.1.15 moet Daan of Iris zien voordat het live gaat.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai na de fix "maat per ronde" de slotkeuring opnieuw op de nieuwste Pro-zip (rij 4). Wacht op groene CI op 4c12ac0 voor het live gaat (A1, A3).
- Zet bij 0.1.15 de verwijzing naar de code, de e2e-run en de zip-sha256 erbij, en laat Daan of Iris het paneel zien voor het live gaat (A5, A6).
- Laat de toetsen ook onder Blender 4.5 echt falen. Nu loggen ze daar alleen en bewaken ze niets (B1).
- Zet GEZIEN, DERDEN of GOK bij de nieuwe cijfers en werk architectuur.md bij voor de fix en het 0.1.15-paneel (B3, B4).
- Knip `rig.py` verder op. Het bestand is 1665 regels en groeit nog (B2).
- Uit de eerdere keuring: laat de CI-stap `toetsen_mens` met `CJ_RIG_FBX=1` de regel "straightened" nakijken, en zorg dat `draaien()` dezelfde kindkeuze gebruikt als `naar_kind`.

---
Automatische keurder, model `claude-sonnet-5-5`, 42691 tokens in, 10599 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
