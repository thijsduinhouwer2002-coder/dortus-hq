# Keuring PRO-2112-A gratis kit, ma 21 dec 2026 11:42 NL, keurder (Claude, niet de bouwer)
Wat ik keurde: organisatie/codex/team/verkoop-2112/kit.patch en kit.md, tegen een verse curl van https://dortus.com/avatar/free-kit/ (sha256 da05ce3a...352e, gelijk aan de basis in kit.md).
Opdracht: organisatie/codex/aan-claude.md, VERKOOP-DOOR, rij PRO-2112-A.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Toets | JA/NEE | Bewijs | Zekerheid |
|---|---|---|---|---|
| 1 | Patch past op verse kopie en draait terug | JA | Lege map in scratchpad, verse curl, `git -c core.autocrlf=false apply --check -v`: check=0; apply=0; `-R --check`: terug=0; na `-R` weer sha256 da05ce3a...352e (gelijk aan live). | hoog |
| 2 | "placed the 9 joints of this kit" is een bewezen feit over dit voorbeeld | JA | producten/blender-gewrichten/KAART.md r.25 en r.27: AvatarSample_D op 30 cm 9 van 9, 10 delen (GEZIEN, proef 5 dec); keuring-blender-pro.md r.35 en r.37: opname 14 dec (Pro 1.2.25, Blender 5.3.0) toont AvatarSample_D met tien STL-bestanden; de kit zelf heet printkit-d-30cm en de alt-tekst noemt 10 delen. Klopt met elkaar. | hoog |
| 2b | Koper leest het NIET als belofte voor eigen model | JA | Zin zegt "of this kit" (verleden tijd, dit voorbeeld) en direct daarna "Results vary by model: some joints may be skipped". Oude zinnen "all 9 joints" en "Pro tells you why" zijn weg. Ook regel 88: "on this sample. Results vary by model." | hoog |
| 3 | Beperking eerlijk en begrijpelijk voor beginner | JA | Gewone woorden, één zin, sluit aan bij kit-belofte.patch en keuring-blender-pro.md ("Check for skipped joints"). Belooft geen meldingen meer, wat klopt met pro-schouder/stand.md (Cat Pilot: twee ongemelde schouders). Kanttekening onder "mag" 1. | hoog |
| 4 | Vier licentielinks juist, Studio vindbaar naast Personal | JA | Zelf live Gumroad gelezen (11:41 NL): Personal 1mHrvgaPRTHFGYM4QWZSCA== +0, Studio Lzd8uGgbNKd3Wcu8rV1RBQ== +3000 cent, Supporter uitverkocht. Na patch: r.55 pro=Personal, r.55 studio=Studio, r.88 pro=Personal, r.89 studio=Studio (zelfde regel als `keuze()` in toets_licentiekeuze.py). Studio staat nu ook direct onder de downloadknop ("Selling prints? Studio ($49)"). | hoog |
| 5 | Geen download, gids, utm of data-attribuut geraakt | JA | Diff raakt alleen r.55 en r.88. Downloadknop r.52 is context, onveranderd. Beginnersgids-link en events in r.55 letterlijk gelijk. Bestaande utm_source/medium/campaign en data-umami-attributen gelijk; alleen `&option=` toegevoegd en één nieuwe Studio-link (eigen utm_content=studio, plek onder-download). | hoog |
| 6 | Droom eerst, gewone woorden, geen "we printed", geen "it clicks", geen AI | JA | Opent met "Want this figure of your own avatar?". grep op de plus-regels naar we printed, clicks, AI, guarantee, all 9, gedachtestreepje: niets. `check.py`: OK. | hoog |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, check.py OK | feit | hoog | harde regel 2 |
| 2 | Cijfer "9" heeft bron (GEZIEN, KAART.md, demo 14 dec) | feit | hoog | harde regel 5 |
| 3 | "No Blender experience needed" staat er nog: toegestaan volgens CLAUDE.md | feit | hoog | masterplan |
| 4 | Niets geplaatst, alleen patch | feit | hoog | regel 4 en 6 |

## Deel C: cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | Eén lijn: droom, feit, beperking, keuze Personal of Studio. Iets lang voor één alinea; "Figure from rig" zegt een beginner niets. |
| Eerlijkheid | 9 | Feit beperkt tot dit voorbeeld, beperking zonder belofte van meldingen. Precies wat de opdracht vroeg. |
| Verkoopkracht | 8 | Studio wordt nu gezien op de plek waar mensen klikken, en de link kiest de licentie al voor (minder stappen). Regel 88 verliest de concrete functie "hinges with end stops", dat is iets zwakker. |

## Moet (blokkeert akkoord)
Geen.

## Mag (later of bij plaatsen)
1. "check every joint, even if you see no warning" zegt niet hoe. Eventueel "(the beginner guide shows how)" of de gidslink daaraan koppelen.
2. "9 joints" op r.55 en "nine joints" op r.88: kies één schrijfwijze.
3. Regel 88: "hinges with end stops" terugzetten als concreet voordeel, naast de beperking.
4. Volgorde in r.55 kan korter: "Click Joints Pro placed the 9 joints of this kit with one button (Figure from rig)." Droom en product eerst, functienaam erachter.

Eindoordeel: AKKOORD. Klaar voor de hoofdchat om te plaatsen (live zetten en met curl controleren).
