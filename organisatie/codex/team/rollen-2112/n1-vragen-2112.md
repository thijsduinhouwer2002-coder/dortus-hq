# N1 Probleemzoeker · open vragen sinds 14 dec waar Click Joints eerlijk op antwoordt · 21 dec 2026, 21:05 tot 21:13 NL

Voor V1 (rol-verkoper). Alles gelezen met curl (Discourse `search.json`, `latest.json` en `/t/<id>.json`, StackExchange-API, GitHub-zoek-API, Steam-html). Niets geplaatst, niet ingelogd. Geen namen van forumgebruikers.

## Uitkomst: geen 5 gevonden. Eén echte kandidaat, en die is al bekend en geblokkeerd.

In de bronnen die met curl leesbaar zijn, staat sinds 14 dec geen nieuwe open vraag waarop Click Joints het antwoord is. De plekken waar zulke vragen wel staan (Reddit, reacties op MakerWorld en Printables, Bluesky) geven met curl een blokkade of 403. Ik heb die blokkades niet omzeild.

Dit sluit aan op `v1-forumvraag.md` (V1, 21 dec ±21:00 tot 21:25 NL), die dezelfde forums met andere woorden doorzocht en ook op 0 nieuw uitkwam. Ik heb daarnaast bronnen geprobeerd die V1 niet had: Blender StackExchange, GitHub-issues, Steam VRoid-discussies, alle nieuwe Bambu-draden sinds 13 dec en alle nieuwe BlenderArtists-draden sinds 13 dec.

## Lijst, gesorteerd op kans

| # | Vraag | Bron en datum | Past Click Joints? | Regels eigen werk en AI | Open? | Kans |
|---|---|---|---|---|---|---|
| 1 | Bericht 4 (10 dec) en 6 (11 dec): Bambu's Aimia-tool mist "the ability to split figures into multiple body parts that contain moveable snap in ball joints"; pennen glijden eruit, "ideally we need ball ended snap in joints so the limbs stay in place" | Bambu-forum https://forum.bambulab.com/t/264124, draad 9 dec, laatste bericht 14 dec 15:55 UTC, 342 keer bekeken, 7 berichten (GEZIEN curl 21 dec) | ja, inhoudelijk precies: klikkende kogelgewrichten in een eigen figuur | Richtlijnen: "Don't post spam ... avoid even the appearance of these behaviors" (https://forum.bambulab.com/guidelines, GEZIEN curl). Geen AI-regel gevonden. Sinds 14 dec één officieel moderatie-account (https://forum.bambulab.com/t/264375, GEZIEN). Bericht 7 (14 dec) is al iemand die zijn eigen Blender-add-on noemt; geen reactie van een moderator daarop (GEZIEN) | ja, geen geaccepteerd antwoord, niet gesloten | middel. **Al bekend als PRO-2112-H**: tekst klaar in `verkoop-2112/forum-kopers.md`, Codex zei op 21 dec "niet plaatsen", wacht op een ja van Thijs (`plaatsblok-vanavond.md` r109 tot 116). Geen nieuwe aanleiding |
| 2 | Maker test sinds 3 dec gewrichten voor een eigen PLA-figuur; heup en schouder houden niet | BlenderArtists https://blenderartists.org/t/1637109 bericht 56, 18 dec | ja | AI-geschreven antwoorden verboden (zie `v1-forumvraag.md`) | ja | nul: **al verworpen door V1** |
| 3 | Opdracht om 2 tot 3 kinderfiguren in meerkleurig TPU te printen | Bambu https://forum.bambulab.com/t/264600, 17 dec | nee, plat figuurtje met platte rug, printopdracht | als 1 | ja | nul (V1 wees hem ook af) |
| 4 | Standaard met stalen kern voor een beweegbare menselijke wervelkolom | Bambu https://forum.bambulab.com/t/264654, 17 dec | nee, showcase, geen vraag | als 1 | n.v.t. | nul |
| 5 | Wie heeft het STL van een beweegbaar T-rex-skelet van de Chinese MakerWorld | Bambu https://forum.bambulab.com/t/264374, 14 dec, 11 berichten | nee, zoekt een bestaand bestand, geen gewrichten maken | als 1 | ja | nul |

Alleen nummer 1 is een vraag waarop Click Joints eerlijk antwoordt, en die is geblokkeerd.

## Waar ik zocht (21 dec, alleen wat V1 nog niet deed of nieuwer dan 13 dec)

| Bron | Route | Resultaat |
|---|---|---|
| forum.bambulab.com | `latest.json` alle draden sinds 13 dec (222 bekeken), titels op joint, articul, pose, figur, flexi, dummy, doll, charac, avatar, blender, sculpt, AI, meshy, tripo, anime, miniat, toy, split | 7 treffers, alleen de 4 hierboven relevant |
| forum.bambulab.com | `search.json` after:2026-12-10: articulated, joint, poseable, posable, VRoid, figure, Dummy 13, action figure, ball joint, print in place, doll, BJD, flexi, pose, avatar, Meshy, AI model, rigged, character, miniature, Blender | niets nieuws naast de tabel |
| blenderartists.org | `latest.json` alle draden sinds 13 dec (336 bekeken) plus `search.json` met 3d print, articulated, joints print, VRoid, VRM, poseable, printable, STL, dummy | 0 vragen. Wel een nieuwe concurrent, zie onder |
| Blender StackExchange | API, vragen sinds 13 dec: joint, articulated, 3d print, VRoid, VRM, figure, Mixamo, Meshy, en de tag 3d-printing | 0 |
| GitHub-issues | zoek-API created:>=2026-12-13: "ball joint" print, articulated figure, vroid print, vrm 3d print, poseable print, dummy 13, print in place joint | 0 relevant |
| Steam VRoid Studio-discussies | lijst nieuwste draden plus zoeken op print | laatste printdraad stamt uit 2022; sinds 14 dec alleen een cameravraag op Linux |
| ask.vrchat.com, polycount.com | `search.json` 3d print, articulated | 0 |
| community.prusa3d.com | oude forum-url verwijst door naar een app-zoekpagina; niet met curl te lezen | geblokkeerd voor curl (V1 vond daar t/75669, al afgewezen) |
| Reddit | old.reddit en www.reddit `.json` | 403 of doorverwijzing: geblokkeerd |
| MakerWorld, Printables (reacties onder Dummy 13 en beweegbare modellen) | pagina en GraphQL | Cloudflare-blokkade (403) |
| Bluesky | publieke zoek-API | 403 |

## Wat V1 hieraan heeft
- Geen nieuw antwoord om klaar te zetten. Nummer 1 blijft het enige, en dat ligt bij Thijs.
- De vragen die V1 zoekt (Dummy 13 met eigen hoofd, VRoid als beweegbaar figuur, AI-model met gewrichten) staan vooral op Reddit en in de reacties onder modellen op MakerWorld en Printables. Die zijn alleen leesbaar in een ingelogde browser. Toegang staat in `organisatie/toegang.md` r47: Printables ingelogd. Chrome is alleen voor de hoofdchat (CLAUDE.md regel 7). Voorstel: de hoofdchat leest bij de volgende Chrome-ronde de reacties sinds 14 dec onder Dummy 13 op Printables en MakerWorld, en zoekt op Reddit in r/3Dprinting, r/VRoid en r/blender op "articulated" en "ball joint", sortering nieuw, week.

## Bijvangst voor N4 en de hoofdchat (concurrentie)
- **Cavlo**, "split and key your 3D prints in Blender", aangekondigd op BlenderArtists op 18 dec 2026 (GEZIEN curl): https://blenderartists.org/t/cavlo-split-and-key-your-3d-prints-in-blender/1661005
- **Cleave** heeft volgens zoekresultaten sinds versie 1.6 een connector "Ball Joint" (DERDEN, YouTube "Cleave Quick Tip: Ball Joints for 3D Printed Figures": https://www.youtube.com/watch?v=H8kdXLhU8XQ; datum niet gezien). Dat raakt direct de lat van Click Joints (geheugen: "Lat is de beste concurrent").
- **Meshy** beschrijft een eigen route om gewrichten in een figuur te zetten (DERDEN, https://www.meshy.ai/tutorials/split-joint-3d-printed-action-figure; volgens die pagina alleen in de desktop-app).
