# Keuring winkelpagina Click Joints Pro (kaart A, B, C, D), di 15 dec 2026 17:15 NL, keurder Daan (aparte agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-15-winkelpagina-verbeteringen.md`, de beelden `commercie/plaatsrij/winkelpagina-2026-12-15/pro-bewijs-r7-1920x1080.jpg` en `-2400x1200.jpg`, `ontwerp/pro-avatar-geposeerd/beelden/geposeerd-1920x1080.jpg`, en de live pagina's Gumroad Pro en Superhive Pro (curl 15 dec 17:10 NL).
Akkoord: ja (na nakeuring, zie onderaan; eerste keuring was nee)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | C: de claim over 1.2.29 klopt. `betaald/figuur.py` regel 22 en 24: Elbow en Knee HINGE 135, Ankle 90. `kern/botten.py` `eindstop()`: grootste kant van de rig-grens, afgerond, tussen 30 en 150; onder 5 graden geen grens. `betaald/rig.py` kop: geen grens in de rig geeft het preset. `b-heel-r5.json`: "Left elbow 0–140° from rig", "Left knee 0–120° from rig". 140 en 120 kwamen dus uit de MakeHuman-rig. | feit | hoog | gelezen in de code en de json |
| A2 | C: r7 is pixel voor pixel gelijk aan r6 behalve de pillen. Verschil met Pillow (drempel 24): alleen vak (90,680) tot (557,792) in 1920x1080 en (100,756) tot (616,880) in 2400x1200. De render, de boog "stop 120°" en "Rendered in Blender with the add-on's own joints." blijven. | feit | hoog | zelf gemeten |
| A3 | C: de tegenspraak is weg. "Knee stop 120°: taken from this rig" past bij de boog in het beeld; "Rig without limits: 0° to 135°" is hetzelfde getal als cover 4 en de paneelregel "0–135° · preset". Geen 140 meer. | feit | hoog | beelden naast elkaar bekeken |
| A4 | A: "ball joints at the shoulders, hips and neck" klopt niet altijd. `rig.py` regel 366 tot 509: past er geen bewegende kogel in de heup, dan wordt de heup een scharnier (HEUP_STAND 90, eindstop 60), zoals bij de VRoid-heup. Gumroad en Superhive schrijven daarom nu bewust "Ball joints at the shoulders and neck" en "joints at the shoulders, neck and hips". De nieuwe tekst belooft meer. | feit | hoog | code `rig.py` r. 366, 495 tot 509; curl Gumroad en Superhive |
| A5 | A: "A good fit: ... VRChat" zonder voorbehoud. De Gumroad-FAQ zegt "VRChat (CATS or Unity humanoid names, tested on our own figure, not yet on an avatar bought from BOOTH)". Op Superhive staat dat voorbehoud nergens (curl: geen "BOOTH" op de pagina), en daar komt deze lijst ook. Dan belooft het lijstje meer dan getest is. | feit | hoog | curl Gumroad FAQ en Superhive |
| A6 | A: "stop where the rig says (0° to 135° when the rig sets no limit)" klopt met de code, maar op dezelfde pagina staat nog "(or at 90, 115 or 135 degrees)". Dat zijn de standen van de losse knop Place hinge (`scharnier_vorm.py` STANDEN, standaard 115). Een lezer ziet twee verschillende reeksen getallen. | feit | midden | curl Gumroad, `scharnier_vorm.py` r. 32 |
| A7 | A: de rest klopt met de Gumroad-FAQ (GEZIEN): 25 cm (10 in), Blender 4.2 of nieuwer en best 4.5, 9 van 9 op VRoid, alleen de twee ellebogen op een Mixamo-model, gratis Pro-demo per mail. "Fingers, tails and wings: Pro adds no joints there" klopt met `kern/botten.py` STANDAARD (schouder, elleboog, heup, knie, nek; enkel via More bones). | feit | hoog | curl, code |
| A8 | B: de volgorde volgt het afgekeken patroon (belofte, resultaat op een echte figuur, dan pas Blender). `geposeerd-1920x1080.jpg` is eerlijk: "hinge stops at 135°", "Shoulders and neck turn on ball joints" (geen heupen), voetregel "Rendered in Blender". Past naast r7. | feit | hoog | beeld bekeken |
| A9 | D: de mails vragen om een eerlijke review, ook de minder goede kanten, zonder beloning, zonder sterren te vragen, zonder te zeggen dat het klikt of dat wij printten. Geen review-gating. Maar: de ontvangers kregen Pro gratis met een code. Een review zonder die vermelding leest voor de volgende koper als een gewone aankoop. Japan heeft sinds okt 2023 de ステマ-regel, de FTC wil bij een gratis product een vermelding. Eén zin met het verzoek dat te noemen maakt het eerlijk. | vermoeden (juridisch), feit (geen vermelding in de tekst) | midden | regel 5; tekst van de mails |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens in de kaart: "Adressen staan bij Thijs". Klantnamen zijn openbare makersnamen (VTuber, kanaal). De codenamen CJE[code staat bij Thijs] en CJB[code staat bij Thijs] staan in de openbare repo; dat zijn 100%-codes. Weet de hoofdchat of ze eenmalig zijn? Anders kan iemand ze gebruiken. | feit (codes staan erin), vermoeden (misbruik) | midden | regel 2 |
| B2 | Elk cijfer heeft een bron (GEZIEN, DERDEN met link in het onderzoek). | feit | hoog | regel 5 |
| B3 | Label "Rendered in Blender" blijft op beide r7-beelden. Geen AI-beeld. Geen bewering dat wij printten of dat het klikt. | feit | hoog | regel 5 |
| B4 | Geen namen van concurrenten in de tekst. "Split add-ons ... nothing moves" is een algemene uitspraak; CatPin en Cleave schrijven het zelf, maar niet elke split-tool is bekend. | vermoeden | laag | regel 5 |
| B5 | Superhive Pro galerij beeld 1 krijgt r7: alleen de pillen veranderen, compositie gelijk, dus geen nieuwe blinde test nodig. Eens. | feit | hoog | blindtest |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | "Rig without limits: 0° to 135°" kan op 670 breed even lezen als "zonder grenzen" (een belofte), omdat dit beeld juist een rig met grens toont. | "No limit in your rig? 0° to 135°" of "Rig sets no limit: 0° to 135°" | klein |
| C2 | Op 670x377 (Gumroad) en 670x335 (Superhive) zijn de pillen goed leesbaar; geen rand van het oude vlak te zien. | niets | |
| C3 | Japanse mail 1 en 2 zijn beleefd en natuurlijk. Twee keer achter elkaar "嬉しいです" (review-alinea en foto-alinea). "印刷したフィギュアの写真" gaat ervan uit dat ze printten. | foto-zin: "もし印刷されていたら、その写真も見せていただけると幸いです（もちろん任意です）" | klein |
| C4 | Mail 2 opent met "Click Joints" en vraagt dan om een review op "Click Joints Pro". | ook in de opening "Click Joints Pro" | klein |
| C5 | Engelse mail 3 is kort en warm. "leave a few stars and a line" is prima. | niets | |
| C6 | Tekst A: het blok "Not a split tool" is helder en verkoopt het verschil (beweging) in twee zinnen; "A good fit / Not yet" haalt twijfel weg, zoals bij CatPin. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | C-beeld 8, B-volgorde 8, tekst A 7 (om A4 en A5), mails D 8 | naast r6 en het paneelbeeld; volgorde naast Cleave op Superhive (links in `commercie/vindbaar/2026-12-15-winkelpagina-afkijken.md`) |
| Zou ik kopen op basis van dit? | 8 | het geposeerde VRoid-beeld op plek 2 is sterker dan de grijze GIF |
| Zou Thijs er trots op zijn? | 8 na de moet-punten, 7 nu | een koper die een heupkogel verwacht en een scharnier krijgt, of een BOOTH-avatar die niet werkt, schrijft precies de review die we niet willen |

## Moet (blokkeert akkoord)
1. **A4**: tekst A: "ball joints at the shoulders, hips and neck" wordt "ball joints at the shoulders and neck, and at the hips where a ball fits" (of gelijk aan de huidige pagina: "Ball joints at the shoulders and neck").
2. **A5**: in "A good fit" bij VRChat het voorbehoud uit de FAQ, kort: "VRChat (tested on our own figure, not yet on a BOOTH avatar)". Of VRChat uit dit lijstje halen.
3. **A9**: mails 1, 2 en 3: één zin dat ze in de review mogen of graag noemen dat ze Pro gratis kregen. Bijvoorbeeld JP: "無料コードでお受け取りいただいたことも、レビューに一言添えていただけると助かります。" EN: "It helps if you mention you got it with a free code."

C (r7, beide maten) en B (volgorde Gumroad) hebben geen moet-punten: die mag de hoofdchat nu plaatsen.

## Kan (mag later)
- C1: pil 2 als vraag: "No limit in your rig? 0° to 135°".
- A6: op Gumroad en Superhive "(or at 90, 115 or 135 degrees)" in "What you get" gelijk trekken met de nieuwe zin, bijv. "(135 when the rig sets no limit; 90, 115 or 135 when you place a hinge by hand)".
- B4: "Most split add-ons" in plaats van "Split add-ons".
- C3 en C4: de foto-zin met "もし" en zonder tweede "嬉しい"; opening mail 2 "Click Joints Pro".
- B1: nagaan of CJE[code staat bij Thijs] en CJB[code staat bij Thijs] eenmalig zijn; zo niet, uit de openbare kaart halen.

## Nakeuring (alleen de moet-punten), di 15 dec 2026, Daan
| Moet | Opgelost? | Wat ik zag |
|---|---|---|
| 1 heupen (A4) | ja | blok A: "ball joints at the shoulders and neck, and at the hips where a ball fits". Klopt met `rig.py` (heup wordt scharnier als er geen kogel past) en met de huidige pagina's. |
| 2 VRChat (A5) | ja | "A good fit": "VRChat too (tested on our own figure, not yet on a BOOTH avatar)", gelijk aan de Gumroad-FAQ. |
| 3 gratis code (A9) | ja | mail 1 en 2: "無料コードでお受け取りいただいたことも、レビューに一言添えていただけると助かります。" Mail 3: "It helps if you mention you got it with a free code." Beleefd, geen druk, geen beloning. |

Ook gezien (kan-punten): pil 2 is nu "No limit in your rig? 0° to 135°" op beide r7-beelden. Het verschil met r6 zit weer alleen in het vak met de pillen (Pillow, beide maten). Leesbaar op 670 breed. "Most split add-ons" staat erin. De fotozin heeft nu "もし印刷されていたら" en 嬉しい staat er niet meer dubbel in. Mail 2 opent met "Click Joints Pro". A6 staat in blok E. CJB[code staat bij Thijs] staat niet meer in de kaart.

Cijfers na nakeuring: beeld C 8, volgorde B 8, tekst A 8, mails D 8. Geen moet-punten meer open.
**Akkoord: ja.** De hoofdchat mag C, B en A plaatsen en de mails volgens de timing in blok D versturen.
