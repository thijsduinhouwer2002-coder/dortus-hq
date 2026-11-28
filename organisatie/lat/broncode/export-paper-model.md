# Export Paper Model (gratis Blender-add-on: van een model een papieren bouwplaat met lijmflappen en nummers)

Afkijker, zo 29 nov 2026 ±00:30 NL, issue #20. Waarom deze: dezelfde taak als Click Cuts, maar dan in papier: een model in losse delen knippen die je daarna in elkaar zet, met nummers die zeggen wat waar hoort. Hij bestaat sinds 2010, staat als officiële extensie op extensions.blender.org en vervangt volgens kopers het betaalde Pepakura. GitHub valt buiten de toegang van deze taak (git clone en api.github.com 403, GEZIEN), dus code uit de zip van Extensions.

## Feiten (curl, GEZIEN 29 nov ±00:10)
- Zip 1.4.2 van https://extensions.blender.org/add-ons/export-paper-model/ (sha256 0d49e141..., vraagt Blender 5.0; 1.4.1 voor 4.2). Maker Adam Dominec, site projects.blender.org/extensions/io_export_paper_model. Niets uitgevoerd, alleen gelezen. 2.779 regels Python. Let op: de zip heeft een eigen `json.py` (eigen exportformaat), dus nooit Python vanuit die map draaien.
- Licentie **GPL-3.0-or-later** (manifest en pagina). Click Cuts is ook GPL: ideeën en code mogen we overnemen met naamsvermelding.
- **61.592 downloads, 12 reviews, gemiddeld 5,0**, op Extensions sinds 14 mei 2024, laatst bijgewerkt ±1 jaar geleden (pagina, GEZIEN). ±110 downloads per dag (GOK uit GEZIEN: 61.592 gedeeld door ±565 dagen).
- Twee van de 12 reviews zijn reclame voor pdf-sites met een link (Jakub-Nowak-2 en Oliver-J, GEZIEN). Extensions haalt zulke reviews niet weg; tel ze niet mee als je reviews van concurrenten leest.

## Wat ze slim doen (bestand en regels)
1. **Een cijfer dat ondersteboven iets anders betekent krijgt een punt.** `unfolder.py` r. 24 tot 29 (`is_upsidedown_wrong`): bestaat een nummer alleen uit tekens die je kunt omdraaien (0, 8, 6, 9 en een paar letters) en zit er een 6 of 9 in, dan komt er een punt achter ("6." en "9."). Gebruikt bij elk nummer, r. 477 en r. 493. Wie een los stuk papier in de hand heeft weet niet wat boven is; met de punt is het nooit fout.
2. **Nummers alleen waar ze nodig zijn.** `unfolder.py` r. 423 tot 431 (`is_index_obvious`): ligt de lijmflap direct naast zijn partner, dan geen nummer. Minder tekst, sneller bouwen.
3. **Een fout wijst de schuldige aan en noemt de knop.** `unfolder.py` r. 300 tot 316 en r. 148 tot 157 (`UnfoldError.mesh_select`): "The model contains: 3 zero-length edge(s), 2 twisted polygon(s). The offenders are selected and you can use Remove Doubles and Triangulate to fix them." De add-on zet Blender in de goede selectiemodus en selecteert precies de foute randen en vlakken. Bij een gespiegeld object: "You can use Object -> Apply -> Scale to fix it."
4. **Vóór het opslaan zie je of het past.** `unfold_operator.py` r. 410 tot 420: in het opslagvenster staat live "An island is roughly 2.3x bigger than page" met een waarschuwingsicoon, of "Largest island is roughly 1/3.0 of page". Met Automatic Scale rekent hij zelf de schaal uit (r. 362 tot 363, r. 402 tot 408).
5. **Eigen namen blijven staan als je opnieuw uitvouwt.** `unfold_operator.py` r. 97 tot 111: de namen en afkortingen die de gebruiker gaf worden onthouden per label en teruggezet na een nieuwe Unfold. Afkortingen zijn altijd uniek, hooguit 3 tekens (r. 680 tot 707).
6. **Melding na het opslaan zegt wat er kwam.** `unfold_operator.py` r. 393: "Saved a 3-page document to ...".

## Wat gebruikers zeggen (12 reviews op Extensions, GEZIEN 29 nov)
- Lof: "no need to use Pepakura anymore", "saved my project", "when you need it, nothing else will do the job". Gebruikt voor modelbouw, verpakkingen en pottenbakken.
- Wensen: textuur op de bouwplaat (bestond al, de maker legde in een antwoord uit welke instelling), en pdf groter dan A3.
- Klacht uit eigen ervaring van een reviewer: "the tabs don't align or the scaling is slightly off ... a pile of mismatched flaps". Kopers zijn bang dat delen niet passen of dat ze niet weten wat waar hoort. Dat is bij Click Cuts precies zo.
- De maker antwoordt op een wens met de instelling die het al doet en zijn mailadres voor een kapot bestand. Kort en behulpzaam.

## Wat dit betekent voor ons
- **Click Cuts graveert nummers die ondersteboven een ander geldig nummer zijn.** Ons pixelfont in `producten/blender-splitser/split_joints/vormen.py` r. 103 tot 112 maakt de 6 precies tot de 9 als je hem 180 graden draait; 0, 2, 5, 8 en het streepje blijven zichzelf. Gegraveerd wordt "p-q" (`verbind_3d.py` r. 140). Nagerekend met een kort script op dat font (GEZIEN): bij stukken 1 tot 20 lezen 28 labels ondersteboven als iets anders, waaronder "6-8" dat "8-9" wordt, "5-6" dat "9-5" wordt en "2-9" dat "6-2" wordt. Een snijvlak in je hand heeft geen boven, dus de koper zet stuk 6 tegen stuk 9. De fix is klein: een punt onder de 6 en de 9 (de punt zit al in `PIXELS`), net als Export Paper Model. Gezet als #456 bij de Productbouwer.
- **Foute randen aanwijzen in plaats van alleen tellen.** Click Cuts zegt "not watertight (N bad edges). Use Make watertight first." (`splitsen.py` r. 293) maar laat niet zien waar. Export Paper Model selecteert de schuldigen. Kleiner gat dan de 6 en 9; bewaard voor later, past bij #426.
- **Past het, vóór de klik**: Click Cuts laat al vooraf zien wat er gesneden wordt (issue #69) en kleurt stukken die niet op het bed passen. Op dit punt staan we gelijk.
