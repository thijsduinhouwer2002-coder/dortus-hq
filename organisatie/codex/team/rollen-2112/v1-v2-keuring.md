# Keuring V1 en V2 (TIEN-2112), ma 21 dec 2026 ±21:10 NL, aparte keurder (Claude-agent, niet de maker)
Wat ik keurde: `organisatie/codex/team/rollen-2112/v1-forumvraag.md` en `organisatie/codex/team/rollen-2112/v2-breuk-montage.md`, tegen de opdracht in `organisatie/codex/aan-claude.md` (tabel "Tien rollen", rijen V1 en V2). Alles met curl gelezen op 21 dec ±21:05 tot 21:10 NL; niets geplaatst, niets verstuurd.

---

# Stuk 1: V1 nieuwe open 3D-printvraag
Akkoord: **ja**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Draad https://blenderartists.org/t/1637109 heet "Fun with 3D printing?", categorie 24, closed false, archived false, 56 berichten, laatste bericht 18 dec 2026 00:39:51 UTC. Klopt precies met V1 r8 en r9. | feit | hoog | curl `/t/1637109.json` |
| A2 | Bericht 56 (maker, 18 dec): "be nice to get something with better longevity for shoulder and hip" en "it quickly failed due to not having enough grab". Letterlijk juist geciteerd. Berichten 47, 50, 51, 54, 55 gaan over zijn eigen gewrichtproeven (gespleten kom, bultjes, ratel 8 en 12 standen, zeskantpen die los gaat); samenvatting klopt. | feit | hoog | curl `/posts.json?post_ids[]=...` |
| A3 | Het is een open, actuele printwens, geen letterlijke vraag (geen vraagteken); "open vraag" is een redelijke lezing. Niemand antwoordde na 56. | feit | hoog | zelfde curl |
| A4 | Bericht 48 is van Thijs-Dortus, 3 dec 08:05:32 UTC, trust level 0, noemt de gratis Click Joints en de gratis teststrip (Printables 1929497). Klopt met `commercie/geplaatst.md` r200. | feit | hoog | curl en geplaatst.md r200 |
| A5 | AI-regel letterlijk juist: "Using AI to write a reply is not- you did not ideate those words. They are not human thoughts." en "majority AI generation is a no-go"; draad "Clarification on AI generated work", 24 jun 2025, gesloten. Uitzondering vertaler ook juist. | feit | hoog | curl `/t/1598841.json` |
| A6 | Guidelines: "Don't post spam or otherwise vandalize the forum ... avoid even the appearance of any of these things". Met weglating juist geciteerd. | feit | hoog | curl `/guidelines` |
| A7 | Verwerpen is terecht: elke tekst van ons is door een Claude geschreven, Thijs plaatst niet zelf, en een tweede bericht na een onbeantwoord eerste met een nu gepauzeerde strip oogt als spam. Lijn met `verkoop-2112/forum.md` r15 (t/1656400 om dezelfde AI-regel afgewezen). | feit | hoog | n.v.t. |
| A8 | Nieuw tegenover `verkoop-2112/forum-kopers.md`: t/1637109 staat daar niet in; de daar afgewezen draden (264600, 264654, 75669, 55093, 44681) staan in V1 correct als "al afgewezen" of "eigen berichten". | feit | hoog | grep forum-kopers.md |
| A9 | Steekproef Bambu (search.json, `ball joint after:2026-12-14`, `articulated after:2026-12-14`, `poseable after:2026-12-10`): 264654 (al afgewezen), 264374 (iemand zoekt een STL van een T-rex-skelet van de Chinese MakerWorld, geen gewrichtvraag, valt onder "printerhulp"), 81 (Successful Prints, showcase). Prusa `ball joint after:2026-12-10`: 0 treffers. Geen gemiste vraag. | feit | midden (steekproef, niet alle woorden) | meer zoekwoorden |
| A10 | Bronnentabel r27 "search.json vanaf 1 tot 10 dec" is onduidelijk (vanaf welke datum zocht hij?). | feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen naam van de forumgebruiker in de tekst, alleen "de maker"; eigen account wel genoemd. Geen persoonsgegevens. | feit | hoog | CLAUDE.md regel 2 |
| B2 | Elke datum en status met GEZIEN en tijd van de curl. | feit | hoog | regel 5 |
| B3 | Niets geplaatst; voorstel over bericht 48 netjes als besluit voor Thijs, niet zelf uitgevoerd. | feit | hoog | regel 4 en 6 |
| B4 | V1 noemt bij bericht 48 alleen de gepauzeerde strip. Bericht 48 bevat ook "holds a pose much longer" en "tend to snap", woorden uit claimlijst C3. Dat is een extra reden voor het voorgestelde besluit over 48. | feit | hoog | claimlijst C3, regel 5 |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste? | 8 | Bron, datum, letterlijke regels en reden allemaal nagekeken en juist; vergeleken met `verkoop-2112/forum-kopers.md` (eerdere rondes) minstens even grondig. |
| Zou ik hierop handelen? | 8 | De verwerping is helder en voorkomt een ban; de volgende stap is concreet. |
| Zou Thijs er trots op zijn? | 8 | Geen papier om bezig te lijken: kort, eerlijk, met een besluitvoorstel over een oud bericht dat nu niet meer klopt. |

## Moet
Geen.

## Kan
1. Bij het voorstel over bericht 48 ook noemen dat het "holds a pose much longer" en "tend to snap" bevat (claimlijst C3), niet alleen de gepauzeerde strip (https://blenderartists.org/t/1637109/48).
2. Bronnentabel r27: "vanaf 1 tot 10 dec" vervangen door de echte zoekperiode (bijvoorbeeld `after:2026-12-14`).
3. In r10 "open vraag" nuanceren tot "open printwens zonder antwoord" (bericht 56 heeft geen vraagteken).

---

# Stuk 2: V2 breekt de figuur bij montage?
Akkoord: **ja**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Twijfel van maker A klopt met de kop "Aanleiding" van de bron (fragiel op de beelden, dikkere FDM-Dummy-13-gewrichten, meer bewegingsbereik). | feit | hoog | `commercie/antwoorden/2026-12-21-greatestmoon.md` r5 |
| A2 | Z3: docs letterlijk "30, 25 and 20 degrees" en "never more than the smallest measured direction" (V2 schrijft "Never" met hoofdletter; inhoud juist). | feit | hoog | curl docs |
| A3 | Z4 noemt als docs-bron "Pro werkt het best vanaf ±25 cm". Dat staat niet in de docs (0 treffers "25 cm"); het komt uit een eigen mail (`2026-12-17-gin-hamill-ja.md` r22). De docs zeggen wel: "We test figures at about 30 cm and have not tested smaller ones yet." en "make it about 30 cm tall". | feit | hoog | curl docs |
| A4 | P1 en P2 juist uit de bron r6 en r7 (scharnieren "really good"; schouder- en hoofdkogels gingen er niet in, niet harder durven duwen, nekkogel brak af; X1 Carbon, PLA, gratis kit D). Foto alleen GEZIEN door de hoofdchat, terecht vermeld. | feit | hoog | `2026-12-14-jim-printfeedback.md` |
| A5 | P3 klopt: na 14 dec geen printfoto of printmelding in `commercie/antwoorden/` of `geplaatst.md` (alleen eigen mails met adviezen). | feit | hoog | grep 21 dec |
| A6 | De vetgedrukte zin "bij de enige bekende print brak er iets bij de montage" zegt meer dan de bron: die zegt dat de nekkogel brak, niet wanneer (bij duwen, bij het uitnemen of bij het hanteren). Waarschijnlijk bij montage, maar niet bewezen. De Engelse tekst zegt terecht alleen "a neck that broke". | vermoeden | midden | navraag bij koper 1 |
| A7 | CHANGELOG 0.1.13 en 0.1.14 juist weergegeven (98% in plaats van 85%, citaat "after the first customer print...", nek dikker waar de wand het toelaat, schuif Opening 0.90 tot 1.00, kraagspleet). | feit | hoog | `producten/blender-gewrichten/CHANGELOG.md` r8 tot r21 |
| A8 | Docs: "Too thin: Wall under 0.8 mm ... Not cut", "Tight: Wall between 0.8 and 1.5 mm", "step 3 says Tight", "Printed joint is stuck or fused: more clearance". De Engelse zinnen "won't cut a joint with a wall under 0.8 mm", "says Tight under 1.5 mm" en "if the ball is stuck, add clearance" staan dus in de docs. | feit | hoog | curl docs |
| A9 | Nederlandse alinea zegt "bij een kogel die vastzit of niet in de kom gaat meer clearance nemen". "Niet in de kom gaat" staat niet in de docs, en bij de echte print was de komrand (85%) het probleem, niet de speling (bron r12 en r13). Of meer clearance dan helpt, is een GOK. | feit (dat het er niet staat) / vermoeden (of het helpt) | midden | test of docs |
| A10 | Geplaatst r781: koper 1 kreeg 15 dec 15:08 de update-mail met de nieuwe kit D. Juist. | feit | hoog | `commercie/geplaatst.md` r781 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Engelse formulering heeft geen "snap", "clicks", "holds a pose", "not print tested", "we printed", geen teststrip, geen "in any pose", geen v1.3-functie. Advies "Print one joint from your own model first" volgt claimlijst B3 en C3. | feit | hoog | claimlijst B3, C3; CLAUDE.md regel 5 |
| B2 | Eerlijk: de breuk staat er gewoon in, en "Since then" belooft niets over de nieuwe versie. De Nederlandse tekst zegt expliciet dat er geen print van de nieuwe versie is. | feit | hoog | regel 5 |
| B3 | Scheiding ZAG / PRINT / alleen in Blender (GOK) is zuiver opgezet in drie aparte blokken, met bronnen. Twee kleine lekken: A6 (moment van de breuk) en A9 (clearance bij "niet in de kom"). | feit | hoog | regel 5 |
| B4 | Anoniem: het antwoord (NL en EN) noemt geen namen. Het bestand verwijst wel naar bronbestanden met namen in de bestandsnaam (`...greatestmoon.md`, `...jim-printfeedback.md`) en Z1 gebruikt "zijn mail". Die bestanden staan al in de openbare repo, dus geen nieuw lek, maar "maker A" wordt zo direct herleidbaar. | feit | hoog | regel 2 (geen persoonsgegevens; namen zijn geen adres of mail, dus niet blokkerend) |
| B5 | "One early customer print": koper 1 kreeg de kit gratis; "customer" staat ook al in de openbare CHANGELOG 0.1.13, dus consistent. | feit | midden | regel 5 |
| B6 | "the knee and elbow hinges were fine": eerlijk weergegeven ("really good" wordt bescheidener). Maar scharnieren met eindstop zijn Pro (claimlijst B2); aan een gratis gebruiker kan dit lezen alsof gratis die scharnieren heeft. | vermoeden | midden | claimlijst B2 |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste? | 8 | Vergeleken met het verstuurde antwoord aan maker A (`2026-12-21-greatestmoon.md`, gekeurd 8/8/8): even eerlijk, korter, en het geeft de lezer iets te doen (één gewricht eerst printen). |
| Zou ik hierop kopen of verder lezen? | 8 | Een maker die twijfelt krijgt een eerlijk verhaal met een concrete eerste stap; dat wekt meer vertrouwen dan een belofte. |
| Zou Thijs er trots op zijn? | 8 | Geen mooipraterij, geen verboden woorden, en het zegt wat we niet weten. |

## Moet
Geen.

## Kan
1. Z4: de bron "Pro werkt het best vanaf ±25 cm" niet aan de docs toeschrijven (staat in eigen mail `2026-12-17-gin-hamill-ja.md`); gebruik de docszin "We test figures at about 30 cm and have not tested smaller ones yet." Die past ook goed als laatste zin van de Engelse tekst.
2. Vetgedrukte conclusie (r22): "brak er iets bij de montage" wordt "brak de nek (de bron zegt niet of het bij de montage was)".
3. Nederlandse alinea: "of niet in de kom gaat" schrappen bij het clearance-advies, of als GOK markeren; in het Engels "if the ball is stuck" niet direct na "would not go into the socket" laten volgen, zodat het niet leest als de oplossing voor dat probleem.
4. Bij gebruik tegenover een gebruiker van de gratis versie "the knee and elbow hinges (a Pro feature) were fine" schrijven, of de scharnieren weglaten (claimlijst B2).
5. Voor een strenger anoniem intern bestand: bronbestanden noemen zonder naam in de tekst (bijvoorbeeld "antwoordbestand 21 dec") en "zijn mail" vervangen door "de mail".
