# Keuring site ronde 2 en 3 (vijf patches), ma 21 dec 2026 14:28 NL, Lotte (keurder)
Wat ik keurde: in `organisatie/codex/team/rollen-2112/site/`: avatar.patch, avatar-vroid-figure.patch, avatar-gids-vrchat-avatar-figure.patch, click-joints-vroid.patch, tools-joint.patch (uitleg LEESMIJ.md, blokken Ronde 2 en Ronde 3). Getoetst tegen `../claimlijst.md`, `../claimlijst-keuring.md` (voorstel A6), rig.py (r1072, r1419) en de live docs.

## Techniek (alle vijf, verse curl 14:27 NL in een lege map)
| Patch | Regeleinden live | apply --check | -R --check na toepassen |
|---|---|---|---|
| avatar | LF | ok | ok |
| avatar-vroid-figure | LF | ok (op live, dus na vindbaar-vroid) | ok |
| avatar-gids-vrchat-avatar-figure | LF | ok | ok |
| click-joints-vroid | LF | ok | ok |
| tools-joint | LF | ok (met core.autocrlf=false op de live kopie) | ok |

JSON-LD na de patch: alle blokken parsen (avatar 1, vrchat-gids 2, vroid-figure 1, click-joints/vroid 2, tools/joint geen). Elk FAQ-antwoord in de JSON-LD staat letterlijk in de zichtbare tekst; de gewijzigde vrchat-FAQ (r67 en r230) is in beide gelijk.

Verboden zinnen na de patch (grep op "tells you", "says why", "told which", "with the reason", "whole figure", "whole VRoid", "every elbow", "all the main", "can still place"): 0 op alle vijf pagina's. "own printer" staat nog op vrchat-gids r188 en r213 en vroid-figure r63/r224, telkens naast een printservice of als "your own printer" bij de gratis kit: geen C1-fout.

Let op: de claimlijst zelf (`../claimlijst.md`) bevat nog geen regel A6; bord.md r88 zegt "A6 erbij", maar grep op "A6" in claimlijst.md geeft niets. Geen van deze patches gebruikt de A6-zin, dus het raakt deze keuring niet.

## avatar.patch
| # | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | r129 skip-belofte weg, A2-slotzin erin | JA | claimlijst A2 toegestaan, letterlijk |
| 2 | r151 "Every avatar is different: some joints may be skipped, so check every joint, even if you see no warning." | JA | A2; zelfde belofte als r129 was, nu eerlijk |
| 3 | Leest goed | JA, met kanttekening | r129 begint met de kop "Check every joint." en eindigt nu op "so check every joint": dubbel in één lijstpunt |

Cijfers: duidelijkheid 7, eerlijkheid 9, verkoopkracht 8.
Mag:
1. r129: "You see how far each joint bends, in degrees, before you print. Results vary by model: some joints may be skipped, even if you see no warning." (de kop zegt al "Check every joint").
2. Buiten de patch, wel op deze pagina: meta description r9 en JSON-LD r55 zeggen "in any pose" (claimlijst C5 verboden). Meenemen in dezelfde push: "in the pose you pick".

Eindoordeel: **AKKOORD**

## avatar-vroid-figure.patch
| # | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | r214 "Pro tells you why" weg, A2-slotzin erin | JA | dit was letterlijk de verboden zin uit A2 |
| 2 | Leest goed | JA, met kanttekening | "Every avatar is different. Results vary by model:" zegt twee keer hetzelfde |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8.
Mag: "Every avatar is different: some joints may be skipped, so check every joint, even if you see no warning." (zoals avatar r151).

Eindoordeel: **AKKOORD**

## avatar-gids-vrchat-avatar-figure.patch
| # | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | r67 en r230 FAQ "with the reason" weg, slotzin erin, JSON-LD en zichtbaar gelijk | JA | A2; vergelijking JSON-LD tegen zichtbare tekst: gelijk |
| 2 | r163 "hinges at the elbows and knees with an end stop" | JA | "every" weg (claims-scan); klopt met docs #from-rig |
| 3 | r165 Pro-kaart: slotzin zonder punt | JA | A2; past bij de andere lijstpunten zonder punt |
| 4 | r198 "Thin parts are skipped, so check every joint before you print, even if you see no warning." | JA | A2, "told which ones" weg |
| 5 | r208 bijschrift | JA | A2; de meetuitslag "9 of 9 joints" ervoor blijft bij het voorbeeld (A3 toegestaan) |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8.

Eindoordeel: **AKKOORD**

## click-joints-vroid.patch
| # | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | r193 "Pro ($19) places the joints from your VRoid skeleton in one click. Results vary by model." | JA | claimlijst A1; de demo-zin erna ("an honest note on which joints worked") sluit aan |
| 2 | r57 HowTo JSON-LD "print it at home or at a print service" | JA | claimlijst C1 toegestaan; HowTo parst |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8.

Eindoordeel: **AKKOORD**

## tools-joint.patch
| # | Regel | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | r156 "places joints from your rig in one click, at the hips, knees, shoulders and elbows where they fit" | JA | A1; "where they fit" plus "Results vary by model." dekt de overgeslagen heupen (docs #resultaten, Mixamo 7 van 9) |
| 2 | Rest van de zin ("hinges for knees and elbows, a fit check before you print, and a fit test strip for your printer") | JA | docs vergelijkingstabel: hinges met eindstop, fit test strip button zijn Pro |
| 3 | Leest goed | JA, met kanttekening | na de dubbele punt volgt een lijst die niet allemaal "joints" zijn (fit check, test strip): de zin loopt wat stroef |

Cijfers: duidelijkheid 7, eerlijkheid 9, verkoopkracht 7.
Mag:
1. In twee zinnen: "Click Joints Pro for Blender places joints from your rig in one click, at the hips, knees, shoulders and elbows where they fit. It adds hinges for knees and elbows, a fit check before you print and a fit test strip for your printer. Results vary by model."
2. Bezoekers van deze webtool hebben vaak geen rig; de body-part buttons van Pro (docs: "No rig? Six body-part presets") zijn voor hen het echte argument. Een halve zin erbij kan later.
3. Bij toepassen in dortus-site: daar staat het werkbestand als CRLF uitgecheckt, dus `git -c core.autocrlf=true apply` of eerst opnieuw uitchecken (zoals LEESMIJ zegt). Op de live kopie (LF) past hij met autocrlf=false.

Eindoordeel: **AKKOORD**

## Samen
Alle vijf AKKOORD. Geen moet. Sterkste mag: "in any pose" op /avatar/ (meta description en JSON-LD) meenemen, want die pagina wordt nu toch aangeraakt en C5 verbiedt het.
