# Keuring yt-pro.patch (dortus.com/yt/), ma 21 dec 2026 20:30 NL, Claude (aparte keurder, taal en claims)
Wat ik keurde: `organisatie/codex/samenwerking/groei/yt-pro.patch` (Codex) op `yt/index.html` van dortus-site 6b4b817 (md5 gelijk aan curl https://dortus.com/yt/ om 20:28 NL). Getoetst aan `../claimlijst.md`, `.claude/skills/keuren/SKILL.md`, `producten/blender-gewrichten/click_joints/betaald/rig.py`, `producten/blender-gewrichten/KAART.md` en de live docs (curl https://dortus.com/click-joints/docs/).
Akkoord: nee

## Techniek
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check en apply op de huidige versie | JA | `git -c core.autocrlf=false apply` op een kopie: ok, 5 regels anders (r10, r39, r41, r61, r69); `apply -R --check` ok. Let op: zonder `core.autocrlf=false` maakte git op deze Windows-machine van het hele bestand CRLF; het origineel is LF |
| 2 | Gumroad-links en meetvelden ongewijzigd | JA | diff van alle `href="https://duinhouwer8..."` en `data-umami-*` voor en na: gelijk. Beide Pro-links houden `utm_source=youtube&utm_medium=short` en `utm_content=pagina` (boven) en `utm_content=kassa` (onder) |
| 3 | noindex, canonical, CSP | JA | niet geraakt |

## Deel A: klopt wat er beloofd wordt?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | "tries to place up to nine joints": klopt. Figure from rig neemt standaard nek, schouders, ellebogen, heupen en knieën (rig.py r4 en r5, samen 9); enkels alleen via "More bones". Docs r549: "Figure from rig tries 9 joints". Met "tries" en "Results vary by model" erbij is het geen "all 9" (A3) | feit | hoog | rig.py r4 tot 5, docs r549 |
| 2 | "Pro looks for elbows and knees to place hinges with end stops. It tries to place ball joints at the shoulders, hips and neck.": klopt. Scharnieren eerst, dan kogels (rig.py r1109 tot 1112); de eindstop alleen bij scharnieren (r1122) | feit | hoog | rig.py r1109 tot 1122 |
| 3 | "If a hip ball joint cannot move freely, Pro may use a hinge instead.": klopt in de kern, met "may" goed afgezwakt. De code (rig.py r1361 tot 1367) probeert het heupscharnier bij elke mislukte heupkogel, niet alleen als hij niet vrij beweegt, en alleen als Pro de voorkant uit de voeten kan halen (`uit_voeten`). De docs (r176, r491) zeggen "when no ball fits"; de Mixamo-figuur in de docs kreeg geen scharnier maar sloeg beide heupen over (r570). "cannot move freely" is dus iets smaller dan de werkelijkheid, maar belooft niet te veel | feit | hoog | rig.py r1361 tot 1372, docs r491 en r570 |
| 4 | Fit-test-zin vervangen door "Before printing the whole figure, print one joint from your model and check how it fits.": past bij B3 en C3 (gratis strip op pauze). Geen "it clicks", "snap", "holds a pose" | feit | hoog | claimlijst B3, C3 |
| 5 | Lede: "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." is letterlijk de A2-slotzin | feit | hoog | claimlijst A2 |
| 6 | Na de patch staat nergens meer een verboden zin: grep op "whole figure", "all 9", "tells you", "any pose", "snap", "holds", "printed", "print tested", "Fit test", "strip": alleen "Before printing the whole figure" (r69), en dat is de toegestane B3-zin. Meta description, title, eyebrow en lijst schoon | feit | hoog | grep op de gepatchte kopie |
| 7 | Image alt (r51) "a hinge at each elbow and knee and a ball joint at shoulders, hips and neck, a degree number at every joint": klopt met het beeld zelf (pro-rig.jpg bekeken: 9 joints, heupen Ball ±20°, knieën en ellebogen Hinge). Het beschrijft dit ene voorbeeld, geen belofte | feit | hoog | Read van `click-joints/pro-rig.jpg` |
| 8 | Lijstpunt r62 "No limit gives a preset per body part": docs r589 zeggen eerst gespiegeld, dan preset. Niet fout, niet door deze patch geraakt | feit | midden | docs r589 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen AI in tekst, geen persoonsgegevens, geen cijfer zonder bron (de 30 cm en de $19 stonden er al) | feit | hoog | CLAUDE.md regel 2 en 5 |
| 2 | Geen gedachtestreepjes in de nieuwe Engelse zinnen | feit | hoog | CLAUDE.md regel 8 |
| 3 | Droom eerst: niet gehaald. De h1 is nu een functieomschrijving ("Add moving joints to your rigged figure in Blender.") en van de drie zinnen in de lede zijn er twee voorbehoud. Wie vanaf het YouTube-kanaal komt, leest bovenaan eerst wat er mis kan gaan, niet wat hij krijgt: een eigen figuur om te printen | feit | hoog | CLAUDE.md "de droom verkopen, niet de techniek", Masterplan |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Eerlijkheid | 9 | alle claims kloppen met code en docs |
| Duidelijkheid | 8 | helder, "a supported rig" is wat vaag |
| Verkoopkracht | 6 | de oude h1 had een beeld (elbows and knees stop where your rig stops), de nieuwe niet; "Next to each joint you see how far it bends" (waar, en zichtbaar in het beeld) is uit de lede weg. Cleave en de beste Blender-add-ons openen met het resultaat, niet met het voorbehoud |

Elk cijfer onder 8 betekent akkoord nee.

## Moet
1. Hero (r39 en r41): droom eerst, voorbehoud blijft letterlijk staan. Vervang de h1 door:
   "Turn your rigged character into a figure you can 3D print, with joints that move."
   en de lede door:
   "Select a character with a supported rig and press one button: Click Joints Pro tries to place up to nine joints, with hinges that stop at the elbows and knees and ball joints at the shoulders and neck. Next to each joint you see how far it bends, in degrees. Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning."
   (Alles erin staat al op de pagina of in de docs: B2 "bend one way and stop" is toegestaan, de graden staan in het beeld, de slotzin is A2. Geen hipclaim in de lede, die staat in de lijst.)

## Kan
1. Meta description (r10) mag ook de droom dragen, bijvoorbeeld: "Turn your rigged character into a figure you can 3D print, with joints that move. Click Joints Pro for Blender tries to place up to nine joints in one click; results vary by model." (noindex, maar dit is de tekst bij een gedeelde link.)
2. Lijstpunt r61 loopt stroef en wijkt licht af van de docs. Gelijk met docs r491: "<strong>Figure from rig.</strong> Hinges with an end stop at elbows and knees, ball joints at shoulders and neck, and at the hips a ball joint or a hinge that swings the leg forward when no ball fits. Results vary by model."
3. "a supported rig" concreter: "a rig with common bone names (Rigify, Mixamo, VRoid and more)". Dan staat de lijst r64 ook bovenaan.
4. Bij het toepassen `git -c core.autocrlf=false apply` gebruiken, anders wordt het bestand CRLF.

Na de moet: nakeuring alleen op r39 en r41, plus opnieuw apply --check.

## Nakeuring
Ma 21 dec 2026 20:32 NL, zelfde keurder. Wat ik keurde: `organisatie/codex/team/rollen-2112/site/yt-pro.patch` (rol-site: Codex-patch plus moet 1, kan 1 en kan 2), op een schone kopie van `git show origin/main:yt/index.html` (6b4b817, md5 gelijk aan curl https://dortus.com/yt/ om 20:32 NL).
Akkoord: ja

| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check, apply en -R --check met `core.autocrlf=false` | JA | alle drie ok; uitkomst byte voor byte gelijk aan `scratchpad/ytwt/yt/index.html`; bestand blijft LF |
| 2 | Alleen r10, r39, r41, r61 en r69 anders | JA | diff met origin/main: precies die vijf regels |
| 3 | r39 h1 | JA | letterlijk de moet-zin |
| 4 | r41 lede | JA | letterlijk de moet-zin; A2-slotzin staat erin |
| 5 | r10 meta description | JA | letterlijk kan 1; "tries", "up to nine" en "results vary by model" erin (A1, A3) |
| 6 | r61 lijstpunt | JA | letterlijk kan 2, gelijk aan docs r491 en rig.py r1361 tot 1367 |
| 7 | Gumroad-links en meetvelden | JA | diff van alle duinhouwer8-hrefs en data-umami-velden: gelijk (utm_source=youtube, utm_medium=short, utm_content=pagina en kassa) |
| 8 | Verboden zinnen | JA, 0 | grep: alleen "Before printing the whole figure" (r69, toegestane B3-zin) |

Kan 3 ("a supported rig" concreter) niet verwerkt: mag later, blokkeert niet.
