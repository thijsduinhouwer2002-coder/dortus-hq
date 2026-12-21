# Keuring site/home.patch en site/click-joints-docs.patch, ma 21 dec 2026 14:25 NL, Lotte (keurder)
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/home.patch` en `site/click-joints-docs.patch` (uitleg `site/LEESMIJ.md`), getoetst tegen `../claimlijst.md`, `../claims-hero-keuring.md`, `producten/blender-gewrichten/click_joints/betaald/rig.py` (r1058 tot 1075, r1419) en de live docs.

## Techniek (beide)
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check op verse curl (14:24) | JA | `git -c core.autocrlf=false apply --check` ok voor beide |
| 2 | -R --check na toepassen | JA | ok voor beide; daarna beide `-R` en `cmp` met de verse curl: gelijk |
| 3 | CRLF voorpagina | JA | `file`: verse curl en gepatchte index.html allebei "with CRLF line terminators" |
| 4 | JSON-LD na de patch geldig | JA | home 1 blok, docs 2 blokken, alle met json.loads ok; de oude FAQ-zin stond niet in de JSON-LD van home |
| 5 | Verboden zinnen na de patch | JA, 0 | grep op beide: geen "whole figure", "whole rigged", "tells you why/which", "do it all", "all the main". Wat overblijft met "every joint" is het filmpje (home r159, r161, docs r155), de naslag (docs r243, r275, r345, r514, r592) en de meetuitslag (docs r562 tot 573): staat in LEESMIJ onder "Laten staan", terecht |

## home.patch
| # | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | r102 "Pro places the joints from your character's rig." | JA | claimlijst A1 toegestaan; "its" uit de nakeuring is opgelost |
| 2 | r124 "Figure from rig: joints and end stops from your rig in one click" | JA | claimlijst A1; docs r590: eindstop uit de rig, zonder grens gespiegeld of preset. "end stops from your rig" stond er al |
| 3 | r198 "Pro skips a joint it cannot fit" | JA | belooft geen melding meer (claimlijst A2) |
| 4 | r198 "you can still place that one by hand, one joint at a time" | NEE | Met de hand plaatsen gebruikt dezelfde controles: `gewricht.te_dicht` (betaald/afstand.py r147 tot 149 wikkelt die om voor elke plaatsing), en de redenen van overslaan zijn "too close to another joint", "joint outside the mesh", "Too thin" (figuur.py r180, rig.py r1161). Op dezelfde plek faalt de hand dus om dezelfde reden. "can still" belooft dat het lukt; dat is dezelfde fout als claimlijst C4 ("Make watertight fixes that") |
| 5 | r198 "Results vary by model." | JA | claimlijst A1 |

Cijfers home: duidelijkheid 8, eerlijkheid 7, verkoopkracht 8.

Moet:
1. r198: "you can still place that one by hand" vervangen door een poging, bijvoorbeeld: "Pro skips a joint it cannot fit; you can try that one by hand, at a spot you pick. Results vary by model."

Mag:
1. r124 is lang voor een prijslijstje; "Figure from rig: joints from your rig in one click" (zelfde als r228 op /click-joints/) plus de eindstops in de regel eronder ("Hinges with end stops at 90, 115 or 135 degrees") is genoeg.

Eindoordeel home.patch: **NIET AKKOORD** (alleen moet 1; nakeuring op die zin en opnieuw apply --check)

## click-joints-docs.patch
| # | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | r125 lede: "(it tells you which ones to place by hand)" eruit, "Results vary by model." erbij | JA | claimlijst A1 en A2. De droom-zin r123 en de h1 blijven bovenaan |
| 2 | r156 "Pro places the joints on your rigged figure in one click" | JA | claimlijst A1 en A5 |
| 3 | r176 "Pro places the main joints at once ... Check the list: each joint shows how far it bends. Missing a joint, or no rig? Put the 3D cursor on a joint and click ..." | JA | geen meldbelofte meer; "Missing a joint?" is een aanwijzing, geen belofte dat het lukt; de presetknoppen zitten in Pro (docs r590 "Six body-part presets") |
| 4 | r205 "Place the joints from your rig in one click with Click Joints Pro, $19" | JA | claimlijst A1 |
| 5 | r495 "Joints it tries but cannot place are listed in the message after Skipped: with the reason. A bone it does not recognise is not in that message, so check the joint list." | JA | klopt met rig.py: `gewrichten(arm, ...)` (r1072) maakt de lijst uit herkende botnamen, alleen die gaan de lus in en kunnen in `overgeslagen` komen; r1419 zet die achter "Skipped:". Niets herkend: r1074 "No shoulders, elbows, hips, knees or neck found in the bone names". Spelling "recognise" past bij "It recognises" twee regels hoger |
| 6 | r583 "Figure from rig: joints from your rig in one click" | JA | claimlijst A1, gelijk aan claims-hero r228 |
| 7 | r593 "; the list tells you which" eruit | JA | claimlijst A2 |

Cijfers docs: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8.

Mag:
1. r495: "A bone it does not recognise" is technisch; "A joint whose bone name it does not recognise is not in that message, so check the joint list for missing joints." zegt de koper meteen wat hij moet doen.
2. "Results vary by model." staat nu in de lede, direct onder de droom-zin. Eerlijk en kort; laten staan, maar niet nog vaker in de bovenste schermhoogte.

Eindoordeel click-joints-docs.patch: **AKKOORD**
