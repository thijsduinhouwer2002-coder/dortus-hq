# Keuring PRO-2112-H forumantwoord Bambu 264124, 21 dec 2026, Lotte
Wat ik keurde: organisatie/codex/team/verkoop-2112/forum-kopers.md, conceptantwoord onder de naam van Thijs voor https://forum.bambulab.com/t/264124
Opdracht: organisatie/codex/aan-claude.md, Rollenbord 1 · PRO-2112-H
Akkoord: nee (twee kleine moet-punten, daarna nakeuring van alleen die punten)

Alles gelezen met curl op 21 dec: /t/264124.json, /t/260698.json, /guidelines, /faq, https://dortus.com/click-joints/docs/, https://extensions.blender.org/add-ons/click-joints/ en de extensie-API. Geen namen van forumgebruikers overgenomen.

## Deel A: doet het wat beloofd is?
| # | Punt | JA/NEE | Bewijs | Zekerheid |
|---|---|---|---|---|
| 1a | Vraag staat echt open | JA | Bericht 4 (10 dec) vraagt om "moveable snap in ball joints", bericht 5 oppert strakke pennen, bericht 6 (11 dec) wijst dat af: "Ideally we need ball ended snap in joints so the limbs stay in place". Bericht 7 (14 dec) gaat over foto's van de achterkant. Niemand gaf een oplossing voor gewrichten. | hoog |
| 1b | Draad recent en niet gesloten | JA | closed false, archived false, 7 berichten, laatste 14 dec 15:55 UTC. Zeven dagen stil: nog net actueel. | hoog |
| 1c | Waren wij er al | JA op het forum, NEE in deze draad | Niet in 264124 (postlijst nagekeken; 264124 komt verder nergens in de repo voor). Wel op het Bambu-forum: `commercie/geplaatst.md` regel 388, 8 dec 02:20, antwoord onder t/260698 bericht 9 (account dat ook in die draad staat, toen vertrouwensniveau 0). forum-kopers.md noemt dat bericht niet bij "Eerdere contacten"; het verandert het oordeel niet, maar hoort erbij. | hoog |
| 2a | Installatiestap klopt met docs | JA | Docs: "Also on Blender Extensions: in the same window (Edit > Preferences > Get Extensions), search for joints and press Install". Concept zoekt op "Click Joints"; de extensie heet zo in de API (click_joints, 0.1.14), dus vindt hij hem. | hoog |
| 2b | Check mesh, Make watertight op een kopie | JA | Docs: "Make watertight makes a watertight copy ... The original is kept, hidden" en "Make watertight works on a copy". | hoog |
| 2c | Shift + rechtsklik, Place joint, kogel en kom, melding te dunne wand | JA | Docs: "Free: Shift + right click on the joint to put the 3D cursor there, then click Place joint"; "Too thin here for a ball joint. Try a thicker spot"; bij Too thin "nothing is cut". | hoog |
| 2d | Export per deel, STL of 3MF, mm, Bambu Studio | JA | Docs: "every part becomes its own file, in millimetres"; "3MF opens in Bambu Studio, PrusaSlicer and Cura". | hoog |
| 2e | Ontbrekende stap: formaat | NEE | Docs hebben een vaste stap "Bring in your character and make it about 30 cm tall" en "If the Click Joints panel shows Convert to mm, click it". Het concept slaat dat over. Een model uit Aimia, Meshy of Tripo komt vaak in een willekeurige maat binnen; zonder schalen klopt "in mm" niet met wat de lezer verwacht en klopt de wandmeting niet met de echte print. | midden (maat van Aimia-uitvoer niet zelf gemeten, GOK) |
| 2f | Stap 1 "Import the STL or OBJ" | JA, met kanttekening | Docs noemen glTF, FBX en .blend; STL en OBJ importeert Blender zelf. Niet fout, wel niet letterlijk uit de docs. | midden |
| 2g | Wat de gratis versie kan | JA | Vergelijkingstabel docs: gratis "Ball and pin joints, one at a time, with bend range, fit colour, clearance in mm, Make watertight, STL and 3MF"; "Hinges with an end stop at elbows and knees" alleen Pro. Het concept noemt niets van Pro en belooft per gewricht één klik. Klopt. | hoog |
| 2h | Teststrook 0,10 tot 0,30 mm | JA, onvolledig | Docs: "The free fit test strip on the Click Joints page ... has joints from 0.10 to 0.30 mm". De knop Fit test is Pro. Het concept zegt niet waar de gratis strook staat, dus de lezer moet zelf iets bedenken. | hoog |

## Deel B: regels
| # | Punt | JA/NEE | Bewijs | Regel |
|---|---|---|---|---|
| 3a | Forumregels over eigen belang en spam | JA, toegestaan | /guidelines: "Don't post spam ... Avoid even the appearance of these behaviors." Geen verbod op eigen werk, niets over AI-tekst. /faq stuurt door naar bambulab.com en geeft 403: daar niets te lezen. | forumregels |
| 3b | Is "I make Click Joints ... so I'm biased" genoeg | JA | Openlijk, in de eerste zin, vóór de uitleg. Geen domeinnaam, dus geen automatische link (linkify). Meer is niet nodig. | eerlijk |
| 3c | Risico op "schijn van spam" | klein | Bericht 7 in dezelfde draad is al een andere add-onmaker met een eigen betaald product. Wij worden dan het tweede verkopersbericht op rij. Ons concept is wel echt hulp (stappen, geen prijs, geen link), dus het valt aan de goede kant. | forumregels |
| 4a | Geen "clicks", "holds a pose", "we printed", geen link, geen verkooppraat | JA | Geen van die woorden of zinnen in het concept; geen link; geen prijs; geen Pro. | regel 5 |
| 4b | Geen beloofde werking die niet getest is | NEE | "On the 'ball ended joints so the limbs stay in place' point: I make Click Joints, a Blender add-on that does exactly that cut". "Exactly that" hangt aan "so the limbs stay in place": dat leest als belofte dat de ledematen blijven zitten. Dat is niet aangetoond (geen eigen print, regel 5: nooit beweren dat het klikt of houdt). | regel 5 |
| 5 | Eerdere berichten op andere fora maken dit spam | NEE | Creality t/55093 en Snapmaker t/44681 (3 en 4 dec) zijn andere fora en andere draden. Op Bambu één bericht op 8 dec in een andere draad, 13 dagen geleden. Eén nieuw bericht in een draad waar de vraag echt openstaat is geen patroon van spam. Wel: hooguit dit ene bericht, geen tweede zonder reactie (staat al in forum-kopers.md). | regel 4 |
| 6 | Persoonsgegevens | JA, schoon | Geen namen, profielen of mail in forum-kopers.md of het concept. | regel 2 |

## Deel C: cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Behulpzaam | 7 | Concrete stappen die de lezer meteen kan doen, gratis, en een aanbod om mee te kijken. Mist de maatstap en waar de teststrook staat; juist die twee bepalen of de eerste print lukt. |
| Eerlijk | 7 | Eigen belang netjes vooraf, geen Pro, geen link. "Does exactly that cut" naast "so the limbs stay in place" belooft net te veel. |
| Toon | 8 | Kort, gewone woorden, sluit aan op het citaat. "these models are often not watertight" klinkt als kennis, niet als reclame. |

## Moet (blokkeert akkoord)
1. Eerste zin: koppel ons product niet aan "so the limbs stay in place". Bijvoorbeeld: "On the ball joint point: I make Click Joints, a Blender add-on that cuts a limb into a ball and socket, so I'm biased, but this might help while MakerLab doesn't have it."
2. Voeg de maatstap uit de docs toe, tussen import en Check mesh: schaal het model naar de hoogte die je wilt printen (de docs zeggen ongeveer 30 cm) en klik Convert to mm als het paneel dat toont. Zonder dit klopt "in mm" en de wandmelding niet met de print.

## Mag (later of naar keuze)
1. Zeg waar de teststrook staat zonder link, bijvoorbeeld "there's a free fit test strip on the add-on's page", want de knop Fit test zit alleen in Pro.
2. Plaats het antwoord als reply op bericht 6 (met citaat), zodat de vrager een melding krijgt.
3. Vul bij "Eerdere contacten" in forum-kopers.md het Bambu-bericht van 8 dec (t/260698) aan.
4. Stap 1: "Import your model (File > Import, STL, OBJ or glTF)" ligt dichter bij de docs.

Eindoordeel: NIET AKKOORD. Na moet 1 en 2 is het een goed, eerlijk antwoord; nakeuring alleen van die twee punten.

## Nakeuring, 21 dec 2026, Lotte (alleen moet 1 en 2, plus de teststrook)
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Eerste zin los van "so the limbs stay in place" | JA | forum-kopers.md regel 23 is letterlijk het voorstel: "On the ball joint point: I make Click Joints, a Blender add-on that cuts a limb into a ball and socket, so I'm biased, ..." Geen belofte meer dat ledematen blijven zitten. |
| 2 | Maatstap toegevoegd | JA | Regel 26: schalen naar printhoogte, "about 30 cm", "press N and read Dimensions Z", "Convert to mm". Docs (curl): "make it about 30 cm tall", "press N and read Dimensions Z in the Item tab", "If the Click Joints panel shows Convert to mm, click it". |
| 3 | Teststrook bestaat en staat zo in de docs | JA | curl -I https://dortus.com/click-joints/fit-test-strip.stl: 200, application/vnd.ms-pki.stl, 2991284 bytes. Click Joints-pagina: `href="/click-joints/fit-test-strip.stl" download>Fit test strip (STL, 3 MB)`. Docs: "The free fit test strip on the Click Joints page ... has joints from 0.10 to 0.30 mm" met link naar /click-joints/#fit-test. "On the Click Joints site" zonder link klopt daarmee. |

Nog steeds geen link, geen Pro, geen "clicks", "holds a pose" of "we printed". "How tight it holds" gaat over de passing, niet over een pose: mag blijven.

Nakeuring: AKKOORD.
