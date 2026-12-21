# Keuring click-joints-r139.patch, ma 21 dec 2026 14:38 NL, Lotte (keurder)
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/click-joints-r139.patch`, https://dortus.com/click-joints/ r139 (Quickstart, stap "Look and bend").
Oud: "A skipped joint tells you why."
Nieuw: "Some joints may be skipped, so check every joint, even if you see no warning."

## Inhoud
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Oude zin was een A2-belofte | JA | claimlijst A2: een niet herkend bot komt nooit achter "Skipped:" (rig.py r1072, r1419) |
| 2 | Nieuwe zin toegestaan | JA | A2-slotzin zonder "Results vary by model:", dezelfde vorm (z) als in ronde 4 gekeurd |
| 3 | Past in de stap | JA | "drag Bend. Past the stop, the parts turn red." en dan het nakijken: logisch in een stap die over kijken gaat |
| 4 | Verboden zinnen op de pagina na de patch | JA, 0 | "whole figure" 0; "tells you" alleen nog r171 "The panel tells you why, in millimetres" (over de pasvorm, klopt met docs) |

## Techniek (verse curl 14:37 NL, LF)
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check en -R --check | JA | ok |
| 2 | superhive-banner.patch | JA | past op live; banner dan r139 en r139 dan banner: heen en terug, `cmp` gelijk aan de curl |
| 3 | superhive-banner-beide.patch | JA | idem, beide volgordes |
| 4 | superhive-banner-beide-studio.patch | JA | idem, beide volgordes |
| 5 | claims-hero.patch | n.v.t. | staat al live (hero r115 en r207 live gezien), maar met de mag uit de nakeuring: r207 zegt "from your character's rig" in plaats van "from its rig". Daardoor faalt claims-hero.patch zowel vooruit als met -R. Geen botsing met r139; het patchbestand zelf is alleen niet meer gelijk aan wat live staat |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | kort, zegt wat je moet doen |
| Eerlijkheid | 9 | geen meldbelofte meer |
| Verkoopkracht | 7 | een waarschuwing in de Quickstart, maar eerlijk en kort; de droom staat in stap "Print and pose" vlak eronder |

## Mag
1. r93 zegt al "Results vary by model: some joints may be skipped, so check every joint before you print." Twee keer bijna dezelfde zin op één pagina; in de Quickstart zou ook "Check every joint in the list, even if you see no warning." volstaan.
2. claims-hero.patch in de repo gelijktrekken met wat live staat (r207), zodat een latere controle niet vals alarm geeft.

## Eindoordeel: AKKOORD
