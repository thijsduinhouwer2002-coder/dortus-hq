# Keuring blender-gewrichten, Figure from rig op VRoid-avatars (#859), 04-12-2026, automatische keurder
Wat ik keurde: commit b40a0d9 (7e589ef..b40a0d9), producten/blender-gewrichten
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code doet wat het verslag beschrijft: de lidas volgt de lijn naar het kind-bot bij 20 tot 170 graden scheefstand, en een elleboog zonder grenzen buigt naar de voorkant uit de voeten, met omhulsel H. | Feit (code gelezen) | hoog | Een groene e2e-run op deze commit. |
| 2 | "6 van 9 gewrichten op 300 mm, was 3" staat alleen in het verslag. Ik kan de logregels `[cj-vroid]` niet zien. | Vermoeden | midden | De logs van `proeven/vroid/proef_vroid.py` of een herhaling in CI. |
| 3 | `cursor_matrix` draait nu voor elk gewricht in elk rig de lidas om als het bot 20 tot 170 graden scheef staat. Dat is meer dan alleen VRoid. Het verslag zegt dat rigs met echte botstanden er niets van merken, maar in deze wijziging staat geen toets of run die dat laat zien. | Vermoeden | midden | Bestaande e2e-toetsen (Rigify, MPFB, robot, MakeHuman) groen op deze commit, met dezelfde aantallen gewrichten als ervoor. |
| 4 | Er is geen nieuwe toets voor de nieuwe tak (`is_scheef`, `figuur_voor`, `buig_naar`). De proef draaide alleen lokaal, op één avatar en één Blender (5.3.0), niet in 4.2 en 5.2. | Feit | hoog | Een e2e-toets met een rig waarvan de botten omhoog wijzen, in 4.2.23, 5.2.3 en 5.3.0. |
| 5 | Een elleboog met grenzen uit de rig (`stop` niet leeg) op een scheef bot krijgt wel de nieuwe lidas maar niet de buigkant naar voren. De grenzen horen bij de oude botassen. De richting kan dan niet kloppen. | Vermoeden | laag | Een proef met een scheef bot dat grenzen heeft. |
| 6 | Zonder voeten valt `figuur_voor` terug op -Y. Een avatar die naar +Y kijkt en geen voeten heeft, buigt zijn ellebogen dan naar de rug. | Vermoeden | midden | Een proef zonder voetbotten. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet bijgewerkt, terwijl Figure from rig een nieuwe regel kreeg voor lidas en buigkant, plus een nieuwe aanroep van `ALTIJD_H`. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | `rig.py` is ruim 1000 regels en groeit met ongeveer 65. De grens is ±400. Dit is al eerder zo, maar het wordt erger. | Feit | hoog | Bestanden onder ±400 regels |
| 3 | De winkelregel in `pro-volgende.md` zegt "works on VRoid and other avatars". Bewezen is één avatar op 300 mm, met nek en heupen overgeslagen en op 200 mm te dunne armen. | Feit | hoog | Belofte moet kloppen met wat gemeten is |
| 4 | Er is geen test aangepast om te slagen. Geen persoonsgegevens of sleutels gezien. De cijfers in het verslag hebben GEZIEN of GOK, en de GOK over de haarkruimel is als zodanig gemarkeerd. | Feit | hoog | Tests, persoonsgegevens, GEZIEN/DERDEN/GOK |
| 5 | Het beeld `vroid-d-300mm-3beelden.jpg` is intern bewijs. Gebruik in een demofilm of winkel vraagt eerst om de licentie van het VRoid-voorbeeldmodel. Dat staat nergens. | Vermoeden | laag | Beeld en licentie |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Het beeld is niet meegestuurd, dus ik heb niets gezien. De punten hieronder volgen uit de tekst en zijn vermoedens.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een koper met een VRoid-avatar verwacht negen gewrichten met één klik en krijgt er zes. Nek en heupen zet hij zelf, en de rok valt weg. | Zet dit in de winkeltekst en in het paneel (bijvoorbeeld "neck and hips: place yourself"), zodat het niet als fout voelt. | klein |
| 2 | De gids "laad de VRM met de VRM-add-on" ontbreekt nog. | Eén korte regel in de FAQ of het paneel. | klein |
| 3 | Of de film met ellebogen en knieën aantrekkelijk is, kan ik niet zien. Daan of Iris moet kijken. | Keuring van de render en de film door Daan of Iris. | klein |

## Deel C: is het goed genoeg?
Niet te cijferen. Ik kreeg geen beeld, geen blinde test en geen concurrentvoorbeeld. Er is niets bij dat een klant als eerste ziet, dus de blinde test is hier niet vereist. Het cijfer voor een demofilm komt van Daan en Iris.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | niet beoordeeld | Geen beeld ontvangen. |
| Zou ik het kopen of bekijken? | niet beoordeeld | Idem. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Laat zien dat de rig-toetsen die er al waren (Rigify, MPFB, robot, MakeHuman) op deze commit nog groen zijn, in 4.2.23, 5.2.3 en 5.3.0, met dezelfde aantallen gewrichten. De nieuwe lidas geldt voor elk rig (A3, A4).
2. Voeg een toets toe voor de nieuwe tak met een rig waarvan de botten omhoog wijzen. Controleer daarin de lidas, de buigkant naar voren en dat de delen waterdicht zijn (A4).
3. Werk `architectuur.md` bij voor `naar_kind`, `is_scheef`, `figuur_voor`, `buig_naar` en de nieuwe `ALTIJD_H`-voorwaarde (B1).

**Kan**
1. Maak de winkelregel smaller: "elbows, knees and shoulders on VRoid avatars imported with glTF, tested on one avatar" (B3).
2. Zoek uit wat er gebeurt met een elleboog met grenzen op een scheef bot, en met een avatar zonder voeten (A5, A6).
3. Splits `rig.py` op, bijvoorbeeld naar een eigen module voor assen en buigkant (B2).
4. Haal de lege regel die onderaan `rig.py` is toegevoegd weg.
5. Leg vast onder welke licentie het VRoid-voorbeeldmodel in een film of winkelbeeld mag (B5).
6. Voeg de VRM-importgids en de grenzen (nek, heupen, rok) toe aan de winkeltekst en de FAQ (C1, C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 27134 tokens in, 6036 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
