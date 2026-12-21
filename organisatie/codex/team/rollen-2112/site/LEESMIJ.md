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

Nog niet gekeurd. Vertalingen (claims-scan C) en de overige pagina's uit A en B komen hierna.
