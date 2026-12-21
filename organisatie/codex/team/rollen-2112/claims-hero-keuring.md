# Keuring claims-hero.patch, ma 21 dec 2026 14:13 NL, Lotte (keurder)
Wat ik keurde: `organisatie/codex/team/rollen-2112/claims-hero.patch` (uitleg `claims-scan.md`), hero-lead r115 van https://dortus.com/click-joints/
Akkoord: nee

Oud: "Pro does the whole figure in one click."
Nieuw: "Pro places the joints from your character's rig in one click, and tells you which joint it skipped and why."

## Deel A: klopt de zin met docs en code?
| # | Punt | JA/NEE | Bewijs | Zekerheid |
|---|---|---|---|---|
| 1 | "whole figure" eruit is terecht | JA | docs (curl 14:12) #resultaten: Mixamo-testfiguur 7 van 9, "Skipped (2): both hips"; "on one buyer's own Mixamo model Pro placed only the two elbows" | hoog |
| 2 | "places the joints from your character's rig in one click" klopt met docs #from-rig | JA | docs: "Reads the rig and places a joint on each main bone" | hoog |
| 3 | "tells you which joint it skipped and why" klopt altijd | NEE | rig.py r1058 tot 1062: `gewrichten(arm, ...)` haalt de lijst uit de botnamen. Een gewricht waarvan het bot niet herkend wordt komt nooit in de lijst en dus nooit in `overgeslagen` (alleen r1161, 1372, 1380, 1387 vullen die, allemaal binnen de lus over de gevonden lijst). r1419 toont "Skipped:" alleen voor wat geprobeerd is. GEZIEN: onderzoek/09.md, Cat Pilot met Pro 1.2.30: vijf gewrichten, "Geen schouder in de resultaten of de uitleg". Precies wat de zin belooft, gebeurt dan niet | hoog |
| 4 | Docs zeggen het voorzichtiger | JA | docs: "Joints it cannot place are listed in the message after Skipped:" en r176 "a joint it skipped shows the reason". "Which joint it skipped" in de hero leest voor een koper als: elk gewricht dat ontbreekt wordt genoemd. Dat is sterker dan de docs en sterker dan de code | midden |
| 5 | pro-melding/keuring-c.md lost dit op in het product | NEE | dat is een losse proef (`terugvinden.py`, `proef_c.py`) in de organisatiemap, niet in de verkochte add-on; en die gaat over records buiten de export, niet over niet-herkende botten | hoog |
| 6 | Dubbel met de regel eronder | JA (zwak punt) | de demo-regel direct eronder zegt al "an honest note on what it skipped" | hoog |

## Deel B: regels en techniek
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check op verse curl-kopie | JA | curl 14:12 in lege map, `git -c core.autocrlf=false apply --check` ok |
| 2 | Samen met superhive-banner.patch | JA | claims-hero toegepast, daarna superhive-banner `--check` ok; claims-hero `-R` terug, `cmp` met verse curl: gelijk |
| 3 | from-blender al live | JA | from-blender.patch `--check` faalt (r89), `-R --check` ok: staat dus al op de live pagina, geen botsing |
| 4 | Geen persoonsgegevens, geen AI in tekst | JA | alleen de lead-zin |
| 5 | Pagina na de patch nog tegenstrijdig | JA, blijft | r207 "Pro does the whole figure from its rig." en r228 "Figure from rig: the whole figure in one click" staan op dezelfde pagina nog |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 7 | lange zin, twee beloftes in één adem in de hero |
| Eerlijkheid | 6 | beter dan "whole figure", maar "tells you which joint it skipped" geldt niet voor een gewricht waarvan Pro het bot niet herkent (Cat Pilot: schouder weg zonder melding) |
| Verkoopkracht | 6 | "skipped" is het eerste wat een koper over Pro leest in de hero, nog voor de knop: dat is een zorg planten, niet de droom. De demo-regel eronder doet het eerlijke deel al |

## Moet (blokkeert akkoord)
1. Skip-zin uit de hero, of zo dat hij niet meer belooft dan de code. Voorstel (droom eerst, eerlijk, kort): "Pro reads your character's rig and places the joints in one click." De eerlijke noot staat al in de demo-regel eronder en in de docs. Wil de bouwer toch iets over overslaan: "Pro reads your character's rig and places the joints in one click. Results differ per model." (zelfde woorden als docs #resultaten).

## Mag
1. r207 en r228 in dezelfde push meenemen ("Pro places the joints from its rig." en "Figure from rig: joints from your rig in one click", zoals claims-scan.md al voorstelt), anders zegt de pagina twee dingen.
2. In het product: botten die niet herkend worden ook noemen in het eindbericht ("No bone found for: Left shoulder"). Pas dan mag de hero "tells you which joint it skipped" zeggen.

## Eindoordeel: NIET AKKOORD
Na moet 1 alleen dat punt nakeuren; apply-check blijft geldig zolang alleen de nieuwe zin verandert.

## Nakeuring, ma 21 dec 2026 14:16 NL, Lotte
Gekeurd: claims-hero.patch v2 (drie hunks: r115, r207, r228), tegen een verse curl van https://dortus.com/click-joints/ (14:15).

| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Moet 1 opgelost | JA | hero: "Pro reads your character's rig and places the joints in one click. Results vary by model." Geen belofte meer over welk gewricht genoemd wordt; "Results vary by model" sluit aan op docs #resultaten ("Results differ per model") en op r92 tot 93 van dezelfde pagina |
| 2 | "whole figure" na de patch | JA, 0 keer | grep op de gepatchte kopie |
| 3 | r228 in de Pro-kolom | JA | "Everything in Free / Figure from rig: joints from your rig in one click / Hinges with end stops" leest goed en klopt met docs #from-rig |
| 4 | r207 in de kop van de prijstabel | JA, met een kanttekening | "Start free with one joint at a time. Pro places the joints from its rig." Klopt inhoudelijk. "its" verwijst nu naar niets (in de oude zin was dat "the whole figure"); een lezer snapt het wel |
| 5 | apply --check en -R --check op verse kopie | JA | beide ok |
| 6 | Samen met superhive-banner.patch | JA | hero dan banner, en banner dan hero: beide toepasbaar, beide terug te draaien, `cmp` met de verse curl daarna gelijk |
| 7 | Overige claims op de pagina | JA | r92 "Pro adds the joints to your rigged figure in one click" met "some joints may be skipped", r138 en r186 zijn meetuitslag of beschrijving, geen nieuwe tegenstrijdigheid |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8 (droom en één klik blijven, de zorg staat niet meer voorop).

Mag: r207 "from its rig" wordt "from your character's rig" (of "from the rig"), zodat "its" ergens naar verwijst. Niet blokkerend.

## Eindoordeel nakeuring: AKKOORD
