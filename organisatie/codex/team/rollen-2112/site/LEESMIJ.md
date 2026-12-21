# Site: claims eerlijk (rol 6, ma 21 dec 2026)

Opdracht van de hoofdchat (afspraak met Codex UUR-1420): de te grote claims uit `../claims-scan.md` per pagina eerlijk maken, eerst de pagina's met gemeten verkeer naar Pro. Alleen patches, dortus-site is niet aangeraakt.

Overgeslagen: /click-joints/ (claims-hero.patch), /avatar/vroid-figure/ (vindbaar-vroid.patch), /yt/ en /click-joints/press/ (ongecommitte wijzigingen van een ander in dortus-site).

## Volgorde
Per losse pagina is bezoek niet gemeten (meter-nulmeting.md r24 tot 26: Amami telt per groep). Wat wel GEZIEN is:
- voorpagina: eigen groep in scorebord.md, 73 als paginagetal over 7 tot en met 20 dec (som van de kolom voorpagina), met een koopknop in de prijstabel;
- /click-joints/docs/: binnen groep Click Joints (108 over 14 dagen) de pagina met twee eigen koopplekken (docs-gif en gids) en de enige met een eigen utm-bron in de trechter (docs-feedback, itch-docs; scorebord.md trechter 17 dec);
- daarna komen /click-joints/vroid/, /tools/joint/ en de gidsen (geen eigen meting).

Dus eerst home, dan docs.

## Patches
| Pagina | Patch | Oud | Nieuw | Bron |
|---|---|---|---|---|
| / r102 (kop prijstabel) | home.patch | "Pro does the whole figure from its rig." | "Pro places the joints from your character's rig." | claims-scan A; "its" naar "your character's rig" volgt de mag uit de nakeuring claims-hero |
| / r124 (Pro-kolom) | home.patch | "Figure from rig: the whole figure in one click, end stops from your rig" | "Figure from rig: joints from your rig in one click" (v2) | claims-scan A; zelfde als r228 in claims-hero.patch; eindstops staan al in de regel eronder (home-docs-keuring mag 1) |
| / r198 (FAQ "Will every joint fit?") | home.patch | "A joint that does not fit is skipped, and Pro tells you why." | "Pro skips a joint it cannot fit; you can try that one by hand, at a spot you pick. Results vary by model." (v2) | claims-hero-keuring A3: geen belofte over melden. v1 "you can still place that one by hand" afgekeurd (home-docs-keuring moet 1: met de hand lopen dezelfde controles) |

home.patch v2 (14:28 NL): verse curl gelijk aan de eerdere, `apply --check` ok, na toepassen `-R --check` ok, resultaat gelijk aan de bedoelde kopie en CRLF bewaard; `apply --check` in dortus-site ok. Docs is AKKOORD en live (dortus-site 239df02).
| /click-joints/docs/ r125 (intro) | click-joints-docs.patch | "places the main joints for you (it tells you which ones to place by hand), so ..." | "places the main joints for you, so ... by hand. Results vary by model." | zelfde reden als home r198 |
| /click-joints/docs/ r156 (bijschrift bij koopknop docs-gif) | click-joints-docs.patch | "Pro does your whole rigged figure in one click" | "Pro places the joints on your rigged figure in one click" | claims-scan A |
| /click-joints/docs/ r176 (stap Pro) | click-joints-docs.patch | "Every main joint is placed at once ... and a joint it skipped shows the reason. No rig? Put the 3D cursor ..." | "Pro places the main joints at once ... Check the list: each joint shows how far it bends. Missing a joint, or no rig? Put the 3D cursor ..." | claims-scan B (r176); skipzin weg om de reden bij home r198; de hint om een ontbrekend gewricht met de hand te plaatsen is nieuw en klopt met docs #presets |
| /click-joints/docs/ r205 (koopzin gids) | click-joints-docs.patch | "Do it all in one click with" | "Place the joints from your rig in one click with" | claims-scan A |
| /click-joints/docs/ r495 (#from-rig, naslag) | click-joints-docs.patch | "Joints it cannot place are listed in the message after Skipped: with the reason." | "Joints it tries but cannot place are listed in the message after Skipped: with the reason. A bone it does not recognise is not in that message, so check the joint list." | claims-hero-keuring A3 (rig.py r1058 tot 1062, r1419). Niet in claims-scan; naslag mag het precieze gedrag noemen, dit belooft niets nieuws |
| /click-joints/docs/ r583 (tabel) | click-joints-docs.patch | "Figure from rig: the whole figure in one click" | "Figure from rig: joints from your rig in one click" | claims-scan A |
| /click-joints/docs/ r593 (Updates, Blender 4.2) | click-joints-docs.patch | "some Pro joints may need to be placed by hand; the list tells you which." | "some Pro joints may need to be placed by hand." | zelfde reden als home r198; niet in claims-scan |

Laten staan: home r154 en r161 (beschrijving van het filmpje), docs r133 en #results (meetuitslag), docs "every setting" (gaat over de uitleg, niet over Pro).

## Controle (GEZIEN, ma 21 dec 14:20 NL)
- Verse curl van https://dortus.com/ en https://dortus.com/click-joints/docs/ in een lege map: `git -c core.autocrlf=false apply --check` ok voor beide, na toepassen `-R --check` ok voor beide.
- Na toepassen: 0 keer "whole figure", "whole rigged", "tells you why", "tells you which", "do it all" op beide pagina's.
- Live gelijk aan dortus-site HEAD f3d73f8 (cmp, 13:1x NL); `apply --check` in dortus-site ok, niets toegepast. index.html en click-joints/docs/index.html hebben daar geen ongecommitte wijziging.
- Patches gemaakt met `diff -u` en a/ b/ labels: de voorpagina heeft CRLF-regeleinden, `git diff --no-index` via de rtk-hook gooide de CR weg en de patch paste dan niet.

- Nagelopen tegen `../claimlijst.md` (14:35): geen verboden zin uit A1, A2, A3 of C3 in de nieuwe tekst; de toegestane zinnen uit A1 zijn letterlijk gebruikt waar ze passen. Docs r495 blijft binnen A2 (noemt alleen wat het product doet, en zegt erbij dat een niet herkend bot ontbreekt).

## Ronde 2: plekken uit claimlijst-keuring.md moet 2 (ma 21 dec 14:25 NL)
Slotzin overal dezelfde, de free-kit-versie (claimlijst A2, keuring mag 2): "Results vary by model: some joints may be skipped, so check every joint, even if you see no warning."

| Pagina | Patch | Oud | Nieuw | Bron |
|---|---|---|---|---|
| /avatar/ r129 | avatar.patch | "A joint that does not fit is skipped, and the list tells you why." | de slotzin | claimlijst-keuring moet 2, A2 |
| /avatar/ r151 (resultaten) | avatar.patch | "Every avatar is different: a joint that does not fit is skipped, and the list Pro gives you says why." | "Every avatar is different: some joints may be skipped, so check every joint, even if you see no warning." | A2; niet in de keuring genoemd, zelfde belofte |
| /avatar/vroid-figure/ r214 | avatar-vroid-figure.patch | "Every avatar is different. A joint that does not fit is skipped, and Pro tells you why." | "Every avatar is different." plus de slotzin | moet 2, letterlijk de verboden zin; gemaakt op de live versie na vindbaar-vroid (dortus-site 21653b7) |
| /avatar/gids/vrchat-avatar-figure/ r67 en r230 (FAQ en JSON-LD, gelijk gehouden) | avatar-gids-vrchat-avatar-figure.patch | "A joint that does not fit is skipped, with the reason." | de slotzin | A2 en keuring moet 1 (de reden-zin wekt dezelfde verwachting) |
| idem r163 (Pro-kaart bij koopknop) | idem | "a hinge at every elbow and knee with an end stop" | "hinges at the elbows and knees with an end stop" | claims-scan "every" (zoals print-in-place-gids) |
| idem r165 (Pro-kaart) | idem | "A joint that does not fit is skipped, and the list tells you why" | de slotzin zonder punt (lijstpunt) | moet 2 |
| idem r198 | idem | "Thin parts are skipped, and you are told which ones." | "Thin parts are skipped, so check every joint before you print, even if you see no warning." | A2 |
| idem r208 (bijschrift testfiguur) | idem | "a joint that does not fit is skipped, and the list in Pro says why." | "some joints may be skipped, so check every joint, even if you see no warning." | A2 |

Controle (GEZIEN, 14:25 NL): verse curl van alle drie in een lege map, live gelijk aan dortus-site HEAD 21653b7 (cmp), geen ongecommitte wijziging op die drie bestanden. `apply --check` ok, na toepassen `-R --check` ok, resultaat gelijk aan de bedoelde kopie. Daarna 0 keer "tells you", "says why", "told which", "with the reason", "every elbow". JSON-LD van de drie pagina's parst nog (python json). `apply --check` in dortus-site ok, niets toegepast. Deze drie bestanden hebben LF, de patches dus ook.

## Ronde 3: /click-joints/vroid/ en /tools/joint/ (ma 21 dec 14:26 NL)
| Pagina | Patch | Oud | Nieuw | Bron |
|---|---|---|---|---|
| /click-joints/vroid/ r193 (bij de Pro-demo-link) | click-joints-vroid.patch | "Pro ($19) does your whole VRoid character from its skeleton in one click." | "Pro ($19) places the joints from your VRoid skeleton in one click. Results vary by model." | claims-scan A, claimlijst A1 |
| /click-joints/vroid/ r57 (JSON-LD HowTo) | idem | "print it on your own printer." | "print it at home or at a print service." | claimlijst C1 (kopers zonder printer); niet in claims-scan |
| /tools/joint/ r156 | tools-joint.patch | "Click Joints Pro for Blender does a whole figure in one click: hips, knees, shoulders and elbows, hinges ..." | "Click Joints Pro for Blender places joints from your rig in one click, at the hips, knees, shoulders and elbows where they fit: hinges ... Results vary by model." | claims-scan A (heupen werden bij Mixamo overgeslagen) |

Laten staan op /click-joints/vroid/: r82 en r204 "places the main joints in one click" (claims-scan: 7 van 9 staat vlakbij).

Controle (GEZIEN, 14:26 NL): verse curl in een lege map, `apply --check` ok, na toepassen `-R --check` ok, gelijk aan de bedoelde kopie, 0 keer "whole" en "own printer"; JSON-LD van /click-joints/vroid/ parst. In dortus-site: click-joints-vroid.patch `apply --check` ok. tools-joint.patch: live en de git-blob hebben LF, maar het werkbestand in dortus-site staat met CRLF uitgecheckt (geen git-status-wijziging), dus `git -c core.autocrlf=false apply --check` faalt daar en `git -c core.autocrlf=true apply --check` slaagt. Bij toepassen dus autocrlf=true gebruiken, of het bestand eerst opnieuw uitchecken.

## Ronde 4: overige live A2-plekken op dortus.com (ma 21 dec 14:28 NL)
Gevonden met `git grep` op dortus-site 239df02 naar "tells you why/which", "says why", "with the reason". Slotzin Z = "Results vary by model: some joints may be skipped, so check every joint, even if you see no warning."; z is dezelfde zin zonder "Results vary by model:".

| Pagina | Patch | Oud | Nieuw |
|---|---|---|---|
| /avatar/gids/mmd-model-3d-print/ r124, r134 | avatar-gids-mmd-model-3d-print.patch | "a hinge at every elbow and knee with an end stop"; "A joint that does not fit is skipped, and the list tells you why."; "a joint that does not fit is skipped, and the list in Pro says why." | "hinges at the elbows and knees with an end stop"; Z; z |
| /avatar/gids/vrchat-avatar-3d-print/ r120, r130 | avatar-gids-vrchat-avatar-3d-print.patch | idem | idem |
| /avatar/gids/vrm-to-stl/ r127, r137 | avatar-gids-vrm-to-stl.patch | idem | idem |
| /avatar/gids/vroid-vrm-to-3d-print/ r125, r134 | avatar-gids-vroid-vrm-to-3d-print.patch | de twee skipzinnen (geen "every elbow") | Z; z |
| /avatar/gids/vtuber-model-3d-print/ r125, r135, r143 | avatar-gids-vtuber-model-3d-print.patch | idem als mmd, plus "the list in Pro tells you which joints fit." | idem, plus "check every joint before you print." |
| /click-joints/gids/ai-3d-model-poseable/ r110, r111, r140 | click-joints-gids-ai-3d-model-poseable.patch | "a hinge with an end stop at every elbow and knee"; "A joint that does not fit is skipped, and the list says why."; "and Pro skips it and says why." | "hinges with an end stop at the elbows and knees"; Z; "and Pro skips it." v2 (14:35 NL, na keuring: "it" verwees nergens naar): r111 "You can add it by hand: put the 3D cursor on the joint and click a preset (...)." wordt "A joint missing? Put the 3D cursor on the joint and click a preset (...) to try it by hand, at a spot you pick." (claimlijst A6). Verse curl: apply --check en -R --check ok, dortus-site ok. |
| /click-joints/gids/mixamo-character-3d-print/ r165, r166, r195, r204 | click-joints-gids-mixamo-character-3d-print.patch | "a hinge with an end stop at every elbow and knee"; "... and the list tells you why and what to try."; "skips the hips and says why."; "A joint that is skipped is listed with the reason. Then you put the 3D cursor ... to add the joint by hand." | "hinges with an end stop at the elbows and knees"; Z; "skips the hips."; "A joint missing? Put the 3D cursor ... to try it by hand, at a spot you pick." |
| /click-joints/gids/print-in-place-joints/ r137, r153 | click-joints-gids-print-in-place-joints.patch | "puts a hinge at every elbow and knee"; "... and the list tells you why and what to try." | "puts hinges at the elbows and knees" (claims-scan B); Z |
| /click-joints/merch/ r196 | click-joints-merch.patch | "some joints can be skipped, and the panel says why." | "some joints can be skipped, so check every joint before you print." |

Bron voor alle regels: claimlijst A2 en claimlijst-keuring moet 1 en 2 (melden geldt niet voor een bot dat Pro niet herkent); "every elbow and knee" volgt claims-scan B. "Met de hand" volgt de formule uit home-docs-keuring moet 1 ("try ... at a spot you pick").

Laten staan: "every elbow, knee, shoulder ... has a bone" (vrchat-avatar-3d-print r119, vtuber r124; gaat over het skelet), merch r121 "the panel says Rig found" (schermafdruk).

Niet in mijn opdracht, wel nog live: /click-joints/ r139 "A skipped joint tells you why." (pagina van claims-hero.patch).

Controle (GEZIEN, 14:28 NL): verse curl van alle negen in een lege map, gelijk aan dortus-site HEAD 239df02 en LF. Alle negen `apply --check` ok, na toepassen alle `-R --check` ok, resultaat gelijk aan de bedoelde kopieën (diff -r). Daarna 0 treffers op de oude zinnen. JSON-LD parst op alle negen. `apply --check` van alle negen samen in dortus-site ok, niets toegepast.

## Ronde 5: gidsen uit claims-scan B (ma 21 dec 14:30 NL)
| Pagina | Patch | Oud | Nieuw | Bron |
|---|---|---|---|---|
| /click-joints/gids/hinge-joint-3d-print-blender/ r139 (h3) | click-joints-gids-hinge-joint-3d-print-blender.patch | "A whole figure at once" | "Your rigged figure at once" (id="more" blijft) | claims-scan B |
| idem r140 | idem | "places every joint in one go: ... when no ball fits. If a bone has" | "places the joints in one go: ... when no ball fits. Results vary by model. If a bone has" | claims-scan B, claimlijst A1 |
| /click-joints/gids/articulated-figure-3d-print-blender/ r15 (og:title) en r69 (h1) | click-joints-gids-articulated-figure-3d-print-blender.patch | "...: every joint from your rig" | "...: the joints from your rig" | claims-scan B |
| idem r142 (Size matters) | idem | "then that joint is skipped instead of made weak, and the message in the status bar says which one and why (for example ... for both hips of our test figure with a Mixamo rig)." | "then that joint is skipped instead of made weak (for example both hips of our test figure with a Mixamo rig: ...). Results vary by model: some joints may be skipped, so check every joint, even if you see no warning." | claimlijst A2 (AKKOORD); het meetvoorbeeld blijft |
| /click-joints/gids/print-in-place-joints/ | al in ronde 4 (click-joints-gids-print-in-place-joints.patch: r137 en r153) | | | |

Laten staan op articulated-figure: r73 "a joint at every elbow, knee, shoulder, hip and the neck where there is room" (heeft de beperking), r99 en r122 (lijst van geplaatste gewrichten en waar het bereik vandaan komt), r117 (meetuitslag 9 van 9 bij AvatarSample_D).

Controle (GEZIEN, 14:30 NL): verse curl van de drie gidsen gelijk aan dortus-site HEAD 239df02, LF. `apply --check` ok voor alle drie (ook print-in-place opnieuw), na toepassen `-R --check` ok, resultaat gelijk aan de bedoelde kopie, 0 treffers op de oude zinnen, JSON-LD parst. `apply --check` van de drie samen in dortus-site ok, niets toegepast.

## Ronde 5b: /click-joints/ r139 (ma 21 dec 14:33 NL)
| Pagina | Patch | Oud | Nieuw | Bron |
|---|---|---|---|---|
| /click-joints/ r139 (stap "Look and bend") | click-joints-r139.patch | "A skipped joint tells you why." | "Some joints may be skipped, so check every joint, even if you see no warning." | claimlijst A2 (AKKOORD); "Results vary by model" staat al op r93 en is hier weggelaten |

Laten staan: r171 "The panel tells you why, in millimetres" (gaat over de pasring van een geplaatst gewricht, niet over overslaan).

Controle (GEZIEN, 14:33 NL): verse curl (met claims-hero en from-blender erin) gelijk aan dortus-site HEAD, LF. `apply --check` ok. superhive-banner.patch en superhive-banner-beide.patch passen op de live pagina en ook na r139. Met banner erop gaat r139 `-R` nog; na banner `-R` ook. Resultaat gelijk aan de bedoelde kopie; `apply --check` in dortus-site ok.

## Ronde 6: vertalingen de en es (ma 21 dec 14:33 NL), GEPAUZEERD, TAAL NAKIJKEN
**GEPAUZEERD na UUR-1530 (Codex en hoofdchat): niet keuren of plaatsen tot de hoofdchat het vrijgeeft, zodat de gewijzigde pagina's hun meetvenster krijgen. De patches blijven staan.**

**Deze twee patches zijn vertaald door rol 6, die geen Duits of Spaans als moedertaal heeft. Iemand die de taal leest moet de nieuwe zinnen nakijken voor ze live gaan.** Elke patch begint met een regel "TAAL NAKIJKEN" (git apply slaat tekst vóór de diff over; check ok). Alleen meta, og, JSON-LD en de zinnen met "ganze Figur" of "figura entera"; een meldbelofte stond op deze twee pagina's niet (grep op warum, Grund, sagt, por qué, te dice).

| Pagina | Patch | Oud | Nieuw | Engels voorbeeld |
|---|---|---|---|---|
| /click-joints/de/ r9, r24, r46 (description, og, JSON-LD) | click-joints-de.patch | "Pro baut die ganze Figur mit einem Klick." | "Pro setzt die Gelenke aus deinem Rig mit einem Klick." | joints from your rig in one click |
| /click-joints/de/ r67 (lead) | idem | "Pro baut die ganze Figur mit einem Klick." | "Pro liest das Rig deiner Figur und setzt die Gelenke mit einem Klick. Das Ergebnis hängt vom Modell ab." | hero op /click-joints/ (gekeurd) |
| /click-joints/de/ r112 | idem | "Pro baut die ganze Figur aus dem Rig." | "Pro setzt die Gelenke aus dem Rig deiner Figur." | home r102 |
| /click-joints/de/ r133 | idem | "Figure from rig: die ganze Figur mit einem Klick" | "Figure from rig: Gelenke aus deinem Rig mit einem Klick" | r228 /click-joints/ |
| /click-joints/es/ r9, r24, r46 | click-joints-es.patch | "Pro hace la figura entera con un clic." | "Pro coloca las articulaciones desde tu esqueleto con un clic." | idem |
| /click-joints/es/ r67 (lead) | idem | "Pro hace la figura entera con un clic." | "Pro lee el esqueleto de tu personaje y coloca las articulaciones con un clic. Los resultados varían según el modelo." | idem |
| /click-joints/es/ r112 | idem | "Pro hace la figura entera desde su esqueleto." | "Pro coloca las articulaciones desde el esqueleto de tu personaje." | idem |
| /click-joints/es/ r133 | idem | "Figure from rig: la figura entera con un clic" | "Figure from rig: articulaciones desde tu esqueleto con un clic" | idem |

Controle (GEZIEN, 14:33 NL): verse curl gelijk aan dortus-site HEAD, LF. `apply --check` ok, na toepassen `-R --check` ok, resultaat gelijk aan de bedoelde kopie, 0 keer "ganze Figur" en "figura entera", JSON-LD parst. `apply --check` in dortus-site ok.

Nog niet gekeurd. Overige vertalingen (claims-scan C: fr, pt, id, zh-hans, zh-hant, ko): niet gestart, gepauzeerd (UUR-1530). Rol 6 pauzeert tot de hoofdchat een concrete taak geeft. en de overige pagina's uit A en B komen hierna.

## Strip tijdelijk (UUR-1725, ma 21 dec 16:35 NL)
Doel: niemand gebruikt de verouderde teststrip (kom 85%, nu 98%) als pasbewijs. Eén patch: `strip-tijdelijk.patch`, 14 pagina's. Het bestand /click-joints/fit-test-strip.stl zelf blijft staan (curl 200). Vaste zin Z: "The free fit test strip is being updated to the current joint shape."

| Pagina | Wat eruit | Wat erin |
|---|---|---|
| /click-joints/ #fit-test (r265 tot 274) | h3 "Older fit test strip", voorbehoud (b59b6dd), maat-alinea, downloadknop, "Printed it? Email a photo ... for a free Pro code" | h3 "Fit test strip" (v2) en "Z Until then, test one joint from your own model before printing the whole figure." Anker #fit-test blijft |
| /click-joints/docs/ r182, r346 | link "older strip" / "older free strip" met de zin over de kom | Z (zonder link) |
| /click-joints/docs/ #fittest-print | h3 "Older fit test strip", voorbehoud, downloadlink, maten, Pro-code voor foto | h3 "Fit test strip" (v2) en Z plus "Until then, test one joint ..." Anker blijft |
| /click-joints/prints/ r82 | "print the fit test strip. One photo of it gets you a free Pro code right away." | "Z The free Pro code for a photo of it is on hold until then." |
| /click-joints/prints/ #rewards | h2 "A photo now, a Studio licence every month."; het hele blok "Right away: a free Pro code" met downloadlink | h2 "A Studio licence every month."; alleen Studio-blok blijft |
| /click-joints/prints/ r105, r142, r162 | "the fit test strip or a whole figure"; "A whole figure, the fit test strip or a single joint all count."; "print the fit test strip first" | "a single joint or a whole figure"; "A whole figure or a single joint both count."; "print one joint first" |
| /avatar/ r163, r166 | fit-note "Print the Fit test strip first"; downloadknop | "Z Until then, test one joint from your own model first: every printer is different."; knop weg |
| /avatar/vroid-figure/ r167 | "Print the Fit test strip (STL, 3 MB) first and pick the gap ..." met link | "Z Until then, test one joint from your own model first." |
| /click-joints/de, es, fr, id, pt r161 | knop "Fit test strip (STL)" | niets (alleen de knop weg, geen nieuwe vertaling) |
| /ja/avatar/ r207, r211 | fit-note "最初に Fit test strip をプリントしてください..." en downloadknop | niets |
| /ko/avatar/, /zh-hans/avatar/, /zh-hant/avatar/ r94/95 en FAQ (ook JSON-LD) | zin met link "먼저 Fit test strip ... 추천합니다" / "建议先打印 Fit test strip..." / "建議先列印 ..."; in de FAQ de zin "print eerst de strip" | niets (alleen geschrapt, geen nieuwe vertaling) |

| /click-joints/prints/ r158 (v2) | "turns your whole rigged character into a figure in one click" | "places the joints from your rigged character in one click" (claimlijst A1) |

v2 (16:41 NL, na strip-tijdelijk-keuring.md): kopjes zonder "(free STL)", prints r158 volgens A1. Verse curl ongewijzigd, `apply --check` en `-R --check` ok, gelijk aan de bedoelde kopieën, banner-patches passen voor en na, JSON-LD parst, dortus-site b59b6dd `apply --check` ok.

Op vertaalde pagina's alleen geschrapt, niets nieuw vertaald, zodat er geen taalkeuring nodig is.

Controle (GEZIEN, 16:35 NL): verse curl van alle 14 in een lege map, gelijk aan dortus-site HEAD b59b6dd, alle LF. `git -c core.autocrlf=false apply --check` ok, na toepassen `-R --check` ok, resultaat gelijk aan de bedoelde kopieën (diff -r). Daarna 0 keer "fit-test-strip.stl" en 0 keer een Pro-code voor een foto. JSON-LD parst op alle 14. `apply --check` in dortus-site ok, niets toegepast. Na strip-tijdelijk passen de gepauzeerde de/es-patches nog (`--check` ok), en superhive-banner.patch en superhive-banner-beide.patch ook. click-joints-r139.patch staat al live (`-R --check` ok op de live pagina).

Niet aangeraakt, wel nog een opdracht "print the fit test strip first" zonder link (lezer vindt dan op /click-joints/#fit-test de nieuwe zin): avatar/gids (mmd, vrchat-avatar-3d-print, vrchat-avatar-figure, vrm-to-stl, vroid-vrm-to-3d-print, vtuber), click-joints/gids (ai-3d-model-poseable, articulated-figure, ball-joint, hinge-joint, make-model-poseable, mixamo-character, print-in-place), click-joints/merch, click-joints/vroid, tt, ja/avatar/gids (2), ja/click-joints/merch, ja/click-joints/vroid, en "Fit test strip" als Pro-functie op /click-joints/ r136 en r230. Ook buiten bereik: yt/ en click-joints/press/ (ongecommitte wijzigingen van een ander), tools/joint r156.

## Strip gidsen (K3-reserve, Codex bbdd2f22a6, ma 21 dec 19:00 NL)
Eén patch: `strip-gidsen.patch`, 16 Engelse pagina's. De gratis aanwijzing "print the fit test strip first" (en varianten) is vervangen door de akkoord bevonden zin uit `../../verkoop-2112/strip-winkel-k3.md`: "Before printing the whole figure, print one joint from your model and check how it fits." Waar de zin midden in een zin valt, staat "before printing ..." met kleine letter na "Every printer is different, so" of na een dubbele punt. Pro-uitleg (Fit test-knoppen) blijft staan.

| Pagina | Oud | Nieuw |
|---|---|---|
| avatar/gids mmd-model-3d-print, vrchat-avatar-3d-print, vrm-to-stl, vroid-vrm-to-3d-print, vtuber-model-3d-print (Clearance-punt); click-joints/gids articulated-figure r145, hinge-joint r125, make-model-poseable r152 | "Print the Fit test strip first: every printer is different." (met link naar #fit-test) | "Every printer is different: before printing the whole figure, print one joint from your model and check how it fits." |
| FAQ "Are the pictures real prints?" op avatar/gids/vrchat-avatar-figure, click-joints/gids/mixamo-character, click-joints/merch, click-joints/vroid (zichtbaar en JSON-LD) | "Every printer is different, so print the fit test strip first and use the clearance of the joint that turns without wobble." | "Every printer is different, so before printing the whole figure, print one joint from your model and check how it fits." |
| click-joints/merch JSON-LD r62 | "..., so print the fit test strip first." | idem |
| avatar/gids/vrchat-avatar-figure r189 | "<strong>Print the Fit test strip first.</strong> ... the strip shows which gap ..." | "<strong>Print one joint first.</strong> Every printer is different. Before printing the whole figure, ..." |
| click-joints/gids/ai-3d-model-poseable r115 | "print the free fit test strip first: five joints ... and use the one that moves well." | "so before printing the whole figure, ..." |
| click-joints/gids/ball-joint r128 | "Print one test joint before the whole figure, ... The free fit test strip (an STL download ...) prints five joints ... Pro can also build one ..." | de K3-zin, "Every printer is different.", "Pro can also build a fit test strip in Blender with its Fit test buttons." |
| click-joints/gids/hinge-joint r100 | "Print the Fit test strip first." | de K3-zin |
| click-joints/gids/mixamo-character r197 | "Print the Fit test strip first: five joints ..." | de K3-zin |
| click-joints/gids/print-in-place r154 | "Every printer is different. Print the fit test strip first." | "Every printer is different." plus de K3-zin |
| click-joints/merch r125 | "Print the fit test strip first: it shows which clearance ..." | de K3-zin |
| click-joints/vroid r179 | "Print the fit test strip first and use the clearance of the joint ..." | de K3-zin plus "Too tight or too loose? Change the clearance." (link naar docs #clearance blijft) |
| tt r62 | "Print the Fit test strip first to find the right clearance for your printer." | de K3-zin |
| ball-joint r158, make-model r163, mixamo r218, print-in-place r166 | "The ready-made fit test strip (STL) is free." | weg (de download bestaat niet meer; de Pro-zin ervoor blijft) |
| make-model r133 | "The ready-made strip is a free STL download; Pro can also build one in Blender." | "Pro can build one in Blender. The free fit test strip is being updated to the current joint shape." |
| print-in-place r138 | "(a free STL download, or built in Blender with Pro)" | "(built in Blender with Pro; the free fit test strip is being updated to the current joint shape)" |

De laatste drie rijen zijn geen "print first"-opdracht, maar wijzen naar de gratis download die sinds strip-tijdelijk niet meer bestaat. Bij r133 en r138 staat de al gekeurde zin uit strip-tijdelijk.

Laten staan: make-model r124 "Print a test first. A small strip with the same joint at several clearances ..." (algemeen advies, geen gratis download), Pro-uitleg "Fit test buttons that build a test strip in Blender".

Niet aangepast (vertaald, apart te doen na taalkeuring): ja/avatar/gids/vroid-figure-3d-print r142, ja/avatar/gids/vroid-figure-after-pixivfactory r171, ja/click-joints/merch r101 en r173, ja/click-joints/vroid r75 (JSON-LD), r155 en r182. ja/avatar/free-kit r75 gaat over de fit_test-map in de gratis kit, niet over deze strip.

Controle (GEZIEN, 19:00 NL): verse curl van alle 16 gelijk aan dortus-site HEAD b0441fe, alle LF. `git -c core.autocrlf=false apply --check` ok, na toepassen `-R --check` ok, resultaat gelijk aan de bedoelde kopieën. Daarna geen "print the fit test strip first" en geen link naar #fit-test op deze 16. JSON-LD parst. `apply --check` in dortus-site ok, niets toegepast. Kerstpatches (superhive-banner, -beide, -beide-studio op /click-joints/ en yt-xmas, -beide, -beide-studio op /yt/) passen nog: deze patch raakt die bestanden niet. Let op: kooproute-tt.patch staat al live; na strip-gidsen gaat zijn `-R` niet meer (zijn context raakt tt r62). Terugdraaien van kooproute-tt dan eerst strip-gidsen terug.
