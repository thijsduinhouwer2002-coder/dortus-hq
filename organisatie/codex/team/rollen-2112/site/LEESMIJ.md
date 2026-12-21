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
| / r124 (Pro-kolom) | home.patch | "Figure from rig: the whole figure in one click, end stops from your rig" | "Figure from rig: joints and end stops from your rig in one click" | claims-scan A; zelfde lijn als r228 in claims-hero.patch |
| / r198 (FAQ "Will every joint fit?") | home.patch | "A joint that does not fit is skipped, and Pro tells you why." | "Pro skips a joint it cannot fit; you can still place that one by hand, one joint at a time. Results vary by model." | claims-hero-keuring A3: een bot dat Pro niet herkent komt nooit in de melding (Cat Pilot), dus geen belofte over melden. Met de hand plaatsen kan: Pro bevat alles uit Free (docs tabel) |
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

Nog niet gekeurd. Vertalingen (claims-scan C) en de overige pagina's uit A en B komen hierna.
