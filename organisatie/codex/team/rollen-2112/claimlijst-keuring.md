# Keuring claimlijst Click Joints (UUR-1420), ma 21 dec, keurder (los van rol 5)
Wat ik keurde: `organisatie/codex/team/rollen-2112/claimlijst.md` (27 claims, 7 tabellen). Steekproef van 13 claims tegen bron; docs met curl (https://dortus.com/click-joints/docs/, 200), live site via dortus-site en curl.
Akkoord: nee (3 moet-punten, alle drie tekstwerk in de lijst zelf)

## Steekproef
| # | Claim | Bron gecontroleerd | Klopt | Opmerking |
|---|---|---|---|---|
| 1 | A1 whole figure | docs (curl): "Skipped (2): both hips", "on one buyer's own Mixamo model Pro placed only the two elbows"; `claims-hero-keuring.md` r11, r49, r51 | JA | Toegestane zinnen kloppen met docs #from-rig en #resultaten. |
| 2 | A2 Skipped-melding | `producten/blender-gewrichten/click_joints/betaald/rig.py` | JA inhoudelijk, NEE in verwijzing en toegestaan | Zie moet 1 en 2, mag 1. De lus (r1072 `lijst = gewrichten(arm, ...)`, r1127 `for ... in enumerate(lijst)`) gaat alleen over herkende botten; `overgeslagen` wordt alleen in die lus gevuld (r1161, 1372, 1380, 1387); r1419 meldt "Skipped:". Een niet-herkend bot komt dus nooit in de melding. GEZIEN. |
| 3 | A3 9 van 9 | `KAART.md` r27: AvatarSample_D, 300 mm, 9 van 9 | JA | Grens "alleen deze kit, verleden tijd" is juist. |
| 4 | A4 nek | `nek-ab.md` r28, r29, r33 | JA | Letterlijk zo. |
| 5 | A5 from-blender | `from-blender-keuring.md` r7 (mijn keuring) | JA | Wel ongelijk aan A2-slot, zie mag 2. |
| 6 | B1/B2 hinges Pro | docs: "Hinges with an end stop at elbows and knees No Yes Yes" | JA | |
| 7 | B3 Fit test | docs: "Fit test strip PRO", "Ready-made fit test strip (free STL) ... 0.10 to 0.30 mm" | JA | |
| 8 | B4 updatepad zip | docs r163-164: alleen Install from Disk, geen updatepad | JA | Toegestane zin volgt de docs letterlijk. |
| 9 | E1 knop tijdens actie | `superhive-banner-keuring.md` r9, r23 | JA | |
| 10 | E4 Superhive only | `superhive-banner-keuring.md`, `short-neck-keuring.md` K5 | NIET BEWEZEN | Zie moet 3. |
| 11 | F1 links in Shorts | curl support.google.com/youtube/answer/13748639: "URLs placed in YouTube Shorts comments and Shorts descriptions are non-clickable" | JA | Ook juist dat `short-neck-keuring.md` 4d (r40) fout zat. Zie mag 3. |
| 12 | G1 Cloudflare | `short-neck-keuring.md` r102 | JA | |
| 13 | C3 verboden zinnen | CLAUDE.md harde regel 5 | JA | |

## Moet (blokkeert akkoord)
1. **A2 spreekt zichzelf tegen.** Verboden: "a joint that doesn't fit is skipped, and Pro tells you why". Toegestaan: de docs-zin "Joints it cannot place are listed in the message after Skipped: with the reason." Die zegt hetzelfde en wekt dezelfde verwachting (elk ontbrekend gewricht wordt gemeld). Haal de docs-zin uit "Toegestaan", of sta hem alleen toe samen met "check every joint, even if you see no warning".
2. **A2 mist waar de verboden claim nu nog live staat.** Makers kopiëren van live pagina's, dus de lijst moet die plekken noemen als "staat nog live, niet overnemen", met een eigenaar die ze aanpast:
   - dortus.com/avatar/ (`dortus-site/avatar/index.html` r129): "A joint that does not fit is skipped, and the list tells you why."
   - dortus.com/avatar/vroid-figure/ (r214): "A joint that does not fit is skipped, and Pro tells you why." Dat is letterlijk de verboden zin.
   - dortus.com/avatar/gids/vrchat-avatar-figure/ (r165): "... and the list tells you why".
   - itch Pro (`meters/winkeltekst/itch-click-joints-pro.txt` r82 "the list tells you why and what to try", r90 "the list tells you which").
   - Superhive Pro (geplaatste tekst 14 dec, `superhive-actie.md` §5): "A joint that does not fit is skipped, and the list tells you why".
   - docs zelf (curl): "places the main joints for you (it tells you which ones to place by hand)" en "the list tells you which".
   De lijst noemt nu alleen de itch-alinea van PRO-2112-B.
3. **E4 is niet GEZIEN en botst mogelijk met het besluit.** `organisatie/besluiten.md` (16 dec 21:56, Thijs): "30% korting ... Superhive en Gumroad, zonder code". De kaart `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md` plant stap G1 (Gumroad-code). In geplaatst.md staat geen regel dat G1 gedaan of geschrapt is. Gumroad-pagina nu (curl 21 dec): `price_cents` 1900, `discount_code` null. Een ingeplande code is vóór 22 dec niet te zien. Schrijf bij E4 de status (GOK tot gezien) en de voorwaarde erbij: op 22 dec 00:30 NL Gumroad bekijken. Staat daar 30%, dan moet "Superhive only" van /click-joints/ en /yt/ af. De hoofdchat moet ook beslissen of G1 alsnog gebeurt, want Thijs gaf er een ja op. (Ik keurde "Superhive only" vandaag twee keer goed zonder Gumroad te controleren. Dat neem ik hier mee.)

## Mag
1. A2-verwijzing klopt niet meer: het bestand is `producten/blender-gewrichten/click_joints/betaald/rig.py`, en r1058-1062 is nu `finally`-code. De lijst wordt gemaakt op r1072 en doorlopen vanaf r1127. r1419 klopt.
2. A2 en A5 laten twee slotzinnen toe ("..., even if you see no warning" en "... before you print"). Kies er één voor overal (de free-kit-versie dekt meer).
3. F1: "search \"Click Joints Pro\" on superhivemarket.com" is niet getest. `short-neck-keuring.md` mag K6 raadt het korte productadres aan. Noem ook de route via een gerelateerde lange video, waarvan de beschrijving wel klikbaar is.
4. Een tabel H "Nog niet bewezen" (Studio-korting, tijdzone Superhive, Meshy/Tripo voxelmaat) helpt makers om GOK niet als feit te gebruiken.

## Tegenstrijdigheden
Behalve moet 1 en mag 2: geen. E1 tot en met E5 sluiten op elkaar aan, B1 tot en met B3 ook.

## Eindoordeel
NIET AKKOORD. Na de drie moet-punten is een nakeuring van alleen A2 en E4 genoeg.

## Nakeuring (alleen A2 en E4), ma 21 dec, zelfde keurder
Wat ik keurde: `claimlijst.md` na verwerking door rol 5: rij A2, tabel A2-live, rij A5, rij E4 en tabel H.

| Punt | JA/NEE | Bewijs |
|---|---|---|
| Moet 1: A2 niet meer tegenstrijdig | JA | De docs-zin staat nu bij Verboden ("als losse belofte"). Toegestaan is alleen nog de slotzin "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." A5 verwijst naar dezelfde zin. De codeverwijzing is goed gezet (`betaald/rig.py` r1072, r1161/1372/1380/1387, r1419). |
| Moet 2: A2-live | JA | Alle 6 plekken uit mijn keuring staan erin, plus de nog niet geplaatste itch-alinea PRO-2112-B. Elke plek heeft een eigenaar (rol 6, de hoofdchat met rol 2, of rol 2). |
| Moet 3: E4 | JA | Gemarkeerd als NOG NIET BEWEZEN, met het besluit van Thijs, kaartstap G1, de curl-stand van Gumroad en de 00:30-controle als voorwaarde. Benoemt ook dat de gekeurde patches en de Short-tekst ("Superhive only", "30% off on Superhive") pas daarna kloppen. In tabel H staat het als H1. |
| Tabel H | JA | H1 tot en met H6 zijn juist omschreven, met een bron en een moment waarop het bewezen is. |

**Claim van de Site-keurder** ("you can still place that one by hand, one joint at a time", `site/home-docs-keuring.md` r19): hoort in de lijst, maar niet bij C4. C4 gaat over Make watertight. Dit is een A-claim over wat Pro doet. Met de hand plaatsen gebruikt dezelfde controles (te dicht, buiten de mesh, te dun), dus "can still" belooft wat niet zeker is. Voorstel A6: verboden "you can still place that one by hand" / "tells you which ones to place by hand"; toegestaan "you can try that one by hand, at a spot you pick. Results vary by model." (`site/home-docs-keuring.md` r25). Dit blokkeert het oordeel over A2 en E4 niet. Rol 5 kan het toevoegen zonder nieuwe keuring, als het letterlijk uit die site-keuring komt.

Mag: de live free-kit zegt "check every joint, even if you see no warning", zonder "before you print". Laat A2 die variant ook toe, of zet de free-kit op de lijst om gelijk te trekken. Anders is een gekeurde, live pagina volgens de lijst zelf niet in orde.

Eindoordeel nakeuring: **AKKOORD** (A2 en E4), met A6 als aanvulling.
