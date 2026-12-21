# Keuring docs "What Pro adds, in short" (heupen), 2026-12-21 21:53, aparte keurder taal en claims
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/docs-pro-kort.patch` voor https://dortus.com/click-joints/docs/ (r589)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De oude zin "ball joints at shoulders, hips and neck" klopt niet met de code en de eigen docs: in `betaald/rig.py` r1361 tot 1372 krijgt de heup een scharnier als de kogel niet lukt (en het figuur voeten heeft), anders een gelijmde naad (`heup_lijm.py` r14) of Skipped. Docs r558 (VRoid: heupen als scharnier) en r570 (Mixamo: heupen overgeslagen) zeggen hetzelfde. De nieuwe zin lost dit op. | feit | hoog | code en docs gelezen |
| 2 | De nieuwe zin zegt hetzelfde als docs r176 en r491 ("at the hips a ball joint or a hinge that swings the leg forward when no ball fits"); geen tegenspraak meer op de pagina. | feit | hoog | grep op origin/main |
| 3 | `figuur.py` PRESETS zet HIP wel op BALL, maar dat zijn de handknoppen (docs r507 "Shoulder, Hip and Neck place a ball joint" klopt daarmee). Figure from rig wijkt bij de heup af via rig.py; de nieuwe zin gaat over Figure from rig, dus juist. | feit | hoog | figuur.py r20 tot 27, rig.py r1361 |
| 4 | Een gelijmde naad of overgeslagen heup wordt niet genoemd, maar "tries" plus "results vary by model" dekt dat eerlijk af. | feit | midden | |
| 5 | origin/main is byte voor byte gelijk aan live (curl, 59691 bytes, cmp gelijk). `git -c core.autocrlf=false apply --check` op een schone kopie van origin/main: geslaagd. | feit | hoog | cmp en apply --check |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | A1: geen "whole figure" of "every joint" in de nieuwe zin. A2: geen belofte dat Pro zegt waarom. A3: geen "9 of 9". A5: "tries" plus "results vary by model" in dezelfde zin. A6: niets over met de hand plaatsen. | feit | hoog | claimlijst A1, A2, A3, A5, A6 |
| 2 | In de alinea r589 staat verder geen zin die heupen altijd een kogel noemt of alle gewrichten belooft. "set Labels to All to show every joint at once" gaat over tonen van geplaatste gewrichten, geen belofte. | feit | hoog | claimlijst A1 |
| 3 | Geen persoonsgegevens, geen cijfers zonder bron in de wijziging. | feit | hoog | harde regels 2 en 5 |

## Deel C: is het goed genoeg? (taal)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Natuurlijk Engels en past in de alinea; lidwoorden ("the elbows") lezen beter dan de oude versie. "tries hinges" is iets stroef. | "reads your armature and tries to place hinges ..." | klein |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Taal r589: "tries hinges" vervangen door "tries to place hinges".
2. Elders in de docs, buiten deze patch: r491 "places a joint on each main bone" leest als alle gewrichten (A1/A5). r495 zet de beperking er wel onder, maar strakker is: "Reads the rig and tries to place a joint on each main bone: ...". Ook r176 "Pro places the main joints at once" heeft geen "Results vary by model." in dezelfde stap; bij de volgende wijziging gelijktrekken met A5.
