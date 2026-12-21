# Keuring V2 FAQ "breekt de figuur bij de montage?", ma 21 dec 2026, aparte keurder (Claude-agent, niet de schrijver)
Wat ik keurde: `organisatie/codex/team/rollen-2112/v2-2112.md`, sectie 5 (lang, Engels) en sectie 6 (kort, winkel-FAQ).
Akkoord: nee

Cijfers: 7 / 7 / 7 (zie deel C). Vier moet-punten; na die vier is het naar mijn oordeel een 8.

Getoetst tegen: live docs (curl https://dortus.com/click-joints/docs/, 21 dec, tekst GEZIEN), `commercie/antwoorden/2026-12-14-jim-printfeedback.md`, `producten/blender-gewrichten/CHANGELOG.md` (0.1.13 en 0.1.14), `producten/blender-gewrichten/click_joints/eigenschappen.py` r30 tot 33 (Opening), `claimlijst.md` (A, B, C). Cleave op Superhive gaf met curl 403; niet omzeild (claimlijst G1), dus geen directe vergelijking.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 60% van de smalste breedte, stappen van 0.5 mm, Good fit 1.5 mm, Tight 0.8 tot 1.5 mm, Too thin onder 0.8 mm: lang en kort kloppen letterlijk met de docs | feit | hoog | docs, sectie Diameter en Fit |
| A2 | 30/25/20 graden, "Bends ±N°" (dus "each way" klopt), nooit meer dan de kleinste gemeten richting; scharnier 90/115/135 alleen Pro (vergelijkingstabel "Free No"); clearance 0.20; "about 30 cm" en "have not tested smaller ones yet": kloppen | feit | hoog | docs |
| A3 | Printbewijs klopt met het Jim-bestand: schouder- en hoofdkogel gingen er niet in, nekkogel brak, knie en elleboog "really good". 98% in plaats van 85% klopt met CHANGELOG 0.1.13. "We haven't seen a print of that newer version yet" is eerlijk en juist | feit | hoog | Jim-bestand r6 tot 9, CHANGELOG r16 tot 21 |
| A4 | Kort: "shrinks until the wall is 1.5 mm or more" leest als: elk gewricht krijgt minstens 1.5 mm wand. Klopt niet: lukt Good fit niet, dan neemt Auto de grootste Tight-maat (wand 0.8 tot 1.5 mm). In een FAQ over sterkte is dat te veel beloofd (moet 2) | feit | hoog | docs: "If no size gives Good fit, it takes the largest Tight one" |
| A5 | Lang: "If the ball is stuck or won't go in, add clearance". "Won't go in" is precies Jims probleem, en onze eigen diagnose was dat de opening van de kom het probleem was, niet de speling (Jim-bestand, "Wat het betekent"). De knop daarvoor bestaat: Opening (0.90 tot 1.00, "higher pushes in easier", CHANGELOG 0.1.13, eigenschappen.py r31). De docs noemen alleen "stuck or fused: more clearance" (moet 3) | feit | hoog | docs Clearance; CHANGELOG 0.1.13 |
| A6 | "at twice the size, the starting ball is twice as wide": wiskundig juist (60% van een breedte die mee schaalt, op 0.5 mm afgerond), maar "twice the size" van wat is onduidelijk: het volgt op "30 cm" en leest als "op 60 cm". En de klant wil weten wat het eindresultaat doet, niet de startmaat (moet 4) | feit | midden | docs, Diameter Auto |
| A7 | "the neck is thicker where the wall allows it": in de CHANGELOG is dat de nek (steel) van elke kogel, niet de nek van de figuur. Direct na "the neck ball broke off" leest het als alleen de figuurnek. Niet fout, wel smaller dan wat er veranderde (kan 2) | feit | midden | CHANGELOG 0.1.13 r2 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "we printed", "it clicks", "snap", "holds a pose", "not print tested", "in any pose" | feit | hoog | CLAUDE.md regel 5, claimlijst C3, C5 |
| B2 | "We test figures at about 30 cm" staat letterlijk in de docs, daar over plaatsen. In een FAQ met de vraag "will it break / strong enough" leest "we test" als: wij testen de sterkte op een print. Dat hebben wij niet gedaan (geen printer). Dit is de grens van regel 5 en geldt voor lang en kort (moet 1) | vermoeden (hoe de lezer het leest) | hoog | CLAUDE.md regel 5, claimlijst C2 |
| B3 | Kort, "Pro hinges stop at 90, 115 or 135": "Pro" staat erbij, dus in een gratis winkel klopt het met B1/B2 van de claimlijst. Wel: "degrees" ontbreekt, en het zegt niet dat de gratis versie geen scharnier heeft; een lezer van de gratis pagina kan denken dat hij een scharnier krijgt zonder eindstop (kan 3) | feit | midden | claimlijst B1, B2 |
| B4 | Geen gratis fit-test-strip aanbevolen, wel "test one joint from your own model": klopt met B3 en C3 | feit | hoog | claimlijst B3 |
| B5 | Geen namen of persoonsgegevens: "one early customer print" is anoniem | feit | hoog | CLAUDE.md regel 2 |
| B6 | Op extensions.blender.org mag geen Pro-verwijzing (regel 6.1/6.3); sectie 7 noemt die winkel niet. Goed; houd het zo | feit | hoog | CLAUDE.md, masterplan |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Lang opent met "we can't promise it won't". Eerlijk, maar de eerste zin is een nee. Sterke winkel-FAQ's (Gumroad, Superhive) openen met wat de koper zelf in de hand heeft en geven daarna de grens | open met de knoppen (maat, Good fit, Opening, clearance), zet "no promise" in de tweede zin (kan 1) | klein |
| C2 | De twijfel was ook "Dummy 13 heeft dikkere gewrichten". Het antwoord legt uit waarom, maar zegt niet wat de koper kan doen: de figuur groter schalen is de enige echte knop voor dikkere gewrichten | in moet 4 meegenomen | klein |
| C3 | Kort heeft een koptekst die "ja" belooft ("strong enough to assemble?") en geen antwoord in de eerste zin | eerste zin: "That depends mostly on size, and you can check it before you print." (kan 4) | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Feiten kloppen en zijn scherp, maar de opening is defensief en één advies (clearance bij "won't go in") wijst de verkeerde knop aan. Cleave op Superhive niet te zien met curl (403), vergeleken met het gebruikelijke FAQ-patroon: kort ja/nee, dan wat je zelf regelt |
| Zou ik het zelf kopen op basis van dit? | 7 | De eerlijke printgeschiedenis wekt vertrouwen; "we test" bij een sterktevraag ondermijnt dat als iemand later merkt dat het Blender was |
| Zou Thijs er trots op zijn? | 7 | Na de vier moet-punten wel |

## Moet (blokkeert akkoord)
1. **"We test figures at about 30 cm" bij een sterktevraag (lang en kort).** Leest als printtest.
   - Lang, vervang "We test figures at about 30 cm and have not tested smaller ones yet;" door:
     "Make your figure about 30 cm tall: that's the size we check joints at in Blender, and we haven't tried smaller figures yet."
   - Kort, vervang "Small figures get small joints, so we test at about 30 cm." door:
     "Small figures get small joints, so make yours about 30 cm tall (the size we check in Blender)."
2. **Kort belooft altijd 1.5 mm wand.** Vervang "the ball starts at 60% of the narrowest width and shrinks until the wall is 1.5 mm or more. Under 0.8 mm it isn't cut." door:
   "the ball starts at 60% of the narrowest width and shrinks until the wall is 1.5 mm or more (Good fit). If it can't get there, it uses the largest Tight size (wall 0.8 to 1.5 mm) and tells you; under 0.8 mm it doesn't cut."
3. **Verkeerde knop bij "won't go in" (lang, laatste alinea).** Vervang "If the ball is stuck or won't go in, add clearance (default 0.20 mm)." door:
   "If a printed joint is stuck or fused, add clearance (default 0.20 mm). If the ball won't push into the socket, raise Opening under Clearance (0.90 to 1.00; higher pushes in easier)."
   (Opening staat in de CHANGELOG en in de add-on, nog niet in de docs; zie kan 5.)
4. **"at twice the size" is onduidelijk en geeft geen handeling (lang).** Vervang "at twice the size, the starting ball is twice as wide." door:
   "Want thicker joints, like on a Dummy 13? Scale the figure up: at twice the height, Auto starts with a ball twice as wide, and the wall around it grows too."

## Kan (mag later)
1. Lang, opening: vervang "Honest answer: it depends on your model's size, your printer and your material, and we can't promise it won't." door "It depends mostly on size, and you can check every joint before you print. Your printer and material matter too, so we can't promise a joint won't break."
2. Lang: "and the neck is thicker where the wall allows it" wordt "and the stem under each ball is thicker where the wall allows it".
3. Kort: "Pro hinges stop at 90, 115 or 135." wordt "Knees and elbows that bend one way and stop are a Pro hinge (90, 115 or 135 degrees)." (claimlijst B2, toegestane zin).
4. Kort: eerste zin na de kop: "That depends mostly on size, and you can check it before you print."
5. Docs: Opening (0.90 tot 1.00) ontbreekt in de sectie Clearance op /click-joints/docs/; daar hoort het bij "Typical problem": "Ball won't push in: raise Opening." Eigenaar rol 6 Site.
6. Lang, bereik: na "pick the lowest stop the pose needs" toevoegen "The panel shows the range measured on your model, which can be lower." (docs, Bends up to).

## Nakeuring
Aparte keurder, alleen de vier moet-punten en de verwerkte kan 1, 2, 3, 4 en 6 in `v2-2112.md` secties 5 en 6. Opening nagekeken in `producten/blender-gewrichten/click_joints/paneel.py` r131 tot 133: direct onder Clearance, alleen bij Type Ball.
Akkoord: ja
Cijfers: 8 / 8 / 8

| Moet | Opgelost | Toelichting |
|---|---|---|
| 1 "We test at 30 cm" | ja | lang en kort zeggen nu "check ... in Blender" |
| 2 altijd 1.5 mm wand (kort) | ja | Tight 0.8 tot 1.5 mm staat erin, letterlijk volgens docs |
| 3 verkeerde knop bij "won't go in" | ja | stuck/fused = clearance, won't push in = Opening; plaats in het paneel klopt |
| 4 "twice the size" | ja | nu een handeling: groter schalen voor dikkere gewrichten |

Kan 1, 2, 3, 4 en 6 breken niets: geen verboden zinnen (C3, C5), B2-zin letterlijk, gemeten bereik volgens docs.
Nog kan (blokkeert niet): "raise Opening, just under Clearance" kan gelezen worden als "tot net onder de Clearance-waarde"; duidelijker: "raise the Opening slider (right under Clearance, for ball joints)". En Opening staat nog niet in de docs (kan 5, rol 6 Site).
