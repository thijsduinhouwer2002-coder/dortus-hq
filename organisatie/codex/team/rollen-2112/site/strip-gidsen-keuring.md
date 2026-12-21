# Keuring strip-gidsen.patch (K3-reserve), ma 21 dec 2026 19:02 NL, Lotte (keurder)
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/strip-gidsen.patch` (16 Engelse pagina's, uitleg LEESMIJ blok "Strip gidsen"), tegen een verse curl van alle 16 (19:01 NL).
Akkoord: ja

## Techniek
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check op verse curl | JA | `git -c core.autocrlf=false apply --check` ok; alle 16 live LF |
| 2 | -R --check na toepassen | JA | ok |
| 3 | Kerstpatches | JA | superhive-banner, -beide, -beide-studio (/click-joints/) en yt-xmas, -beide, -beide-studio (/yt/) passen alle zes nog op live; ze raken geen van de 16 bestanden |
| 4 | Geen verwijzing meer naar een strip-download | JA | na toepassen op de 16: 0 keer "fit-test-strip", 0 links naar "#fit-test", 0 keer "fit test strip first", "ready-made fit test strip" of "free STL download" |
| 5 | FAQ en JSON-LD gelijk | JA | alle JSON-LD parst; elk FAQ-antwoord staat na de patch letterlijk in de zichtbare tekst (vrchat-avatar-figure, mixamo, merch, vroid) |

## Inhoud
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | K3-zin leest goed in zijn context | JA | "Clearance: start at 0.20 mm. Every printer is different: before printing the whole figure, print one joint from your model and check how it fits." (5 avatar-gidsen) en "Every printer is different, so before printing the whole figure, ..." (FAQ) lopen goed; tt, merch, mixamo, hinge-joint, print-in-place, articulated en make-model ook |
| 2 | Pro-uitleg onaangeroerd en juist | JA | "Fit test buttons that build a test strip in Blender" blijft; claimlijst B3 (Fit test is Pro). make-model r133 en print-in-place r138 noemen voor de Pro-strip "five joints from 0.10 to 0.30 mm clearance": klopt met betaald/testkaart.py r1 en r13 (SPELINGEN 0.10 tot 0.30) |
| 3 | "being updated" op make-model r133 en print-in-place r138 | JA | dezelfde zin als in de gekeurde strip-tijdelijk.patch |
| 4 | "The ready-made fit test strip (STL) is free." weg op 4 gidsen | JA | de download bestaat niet meer; de Pro-zin ervoor leest zonder hem af |
| 5 | Claimlijst A en C | JA | geen nieuwe zin over wat Pro plaatst; geen "clicks", "holds a pose" of "we printed" (C3); "check how it fits" belooft niets over de uitkomst |
| 6 | make-model r124 "Print a test first. A small strip ..." laten staan | JA | algemeen advies, geen download |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | één vaste zin, overal dezelfde handeling |
| Eerlijkheid | 9 | geen verwijzing meer naar een verouderd of verdwenen bestand |
| Verkoopkracht | 7 | de gratis strip als instap valt weg; de zin is praktisch, geen droom, maar staat in de praktische stukken |

## Mag
1. vrchat-avatar-figure r189: het vette begin "Print one joint first." en daarna "Before printing the whole figure, print one joint from your model ..." zeggen twee keer hetzelfde. Korter: "<strong>Print one joint first.</strong> Every printer is different: check how one joint from your model fits before printing the whole figure."
2. ball-joint r128: "Every printer is different." staat nu na de K3-zin; ervoor leest beter ("Every printer is different: before printing ...", zoals elders).
3. print-in-place r138: de haakjes zijn lang geworden. Kan ook: "Fit test strip, built in Blender with Pro: five joints ... (the free STL is being updated to the current joint shape)."
4. De Japanse pagina's uit LEESMIJ "Niet aangepast" in een volgende ronde, met taalkeuring.

## Eindoordeel: AKKOORD
