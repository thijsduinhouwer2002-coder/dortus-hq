# Keuring nieuwe hoofdrender VRoid-gids, 14 dec 2026, keurder (aparte agent)
Wat ik keurde: dortus-site click-joints/media/results/vroid-pose.jpg (800x1000, 86,7 KB, nog niet live), de volle render vh/d/p0000.png (1600x2000) in de scratchpad van de maker, en de wijziging in click-joints/vroid/index.html (alt regel 87, onderschrift regel 91, `git diff` dortus-site).
Akkoord: ja

Geen moet-punten. Wel kan-punten onderaan.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Echte figuurhouding, geen T-pose: handen op de heupen (ellebogen naar buiten), hoofd gedraaid, rechterheup 14 en rechterknie 32 graden. Opdracht van de vorige keurder ("een render in een echte figuurhouding") is uitgevoerd. | feit (beeld bekeken, log d.log regel 108) | hoog | |
| 2 | Pose blijft binnen de gemeten grenzen: figuur_kern.py `lokaal()` knipt scharnieren op 0 tot max min 1 graad en kogels op een kanteling van max min 1 graad. Schouders kantelen 12,8 en 19 graden (grens 25 en 20), nek 8 (grens 20). De 90 graden bij de schouder is draaiing om de eigen as van de bovenarm, geen kanteling. Ellebogen 115 en 92 (scharnier 0 tot 135, staat in bouwlog bouw-1225-def.log regels 26 en 27). | feit (code en log gelezen) | hoog | |
| 3 | Rok komt uit de echte delen: in de render zijn de plooien echte vorm, de dijen onder de rok zijn huidkleur, geen donkere band. De rokband in figuur_kern.py staat standaard uit (`MET_ROK` alleen met CJ_ROKBAND). De originele VRoid-meshes (ORIG_) worden in proef.py regel 129 en 130 verborgen voor de render, dus geen menging van origineel en kopie. Dezelfde rok met dezelfde rafelige zoom staat ook in vroid-front.jpg en vroid-exploded.jpg (de gekleurde delen): consistent. Bouwlog: "Thin clothing kept: 48 thin pieces (skirt ...)". | feit | hoog (CJ_ROKBAND staat niet in de log; het beeld zelf laat geen band zien) | een regel `MET_ROK False` in de log zou het helemaal dichttimmeren |
| 4 | Label "Render" staat linksonder op het beeld, goed leesbaar. Onderschrift zegt "Renders in Blender, not prints". Nergens staat dat wij printten. | feit | hoog | |
| 5 | Onderschrift en alt kloppen met het beeld: handen op heupen ja, hoofd gedraaid ja, snijmat ja, "the same parts" klopt (zelfde bouw 1.2.25, 9 gewrichten, 10 delen). "one knee bent" klopt maar is licht (32 graden, op 800 px net te zien aan het achterste been). | feit | hoog | |
| 6 | "Three-quarter view" in de alt is wat ruim: het gezicht staat bijna in profiel, de romp ongeveer driekwart. Niet onwaar. | feit | midden | |
| 7 | Gewrichten zijn weinig zichtbaar: alleen de knienaden (donkere ring) zie je duidelijk; schouder, elleboog en heup vallen onder mouw en rok of in de schaduw. Wat Pro doet (delen en gewrichten) laten de twee beelden ernaast zien (gekleurde delen en uit elkaar), dus samen vertellen ze het verhaal: droom groot, techniek klein. Past bij "de droom verkopen, niet de techniek". | feit | hoog | |
| 8 | Ogen zijn opgeplakte lagen uit het originele gezicht (figuur_kern.py "geverfde ogen"), zoals in de al gekeurde droom-poster.jpg. Op een echte print verf je ze; geen geometrie die de klant niet krijgt aan vorm. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen AI-beeld, geen AI-persoon: CC0 VRoid-voorbeeldfiguur door Pro, gerenderd in Blender. | feit | hoog | regel 5 |
| 2 | Geen persoonsgegevens in beeld of tekst. | feit | hoog | regel 2 |
| 3 | Cijfers in het onderschrift (30 cm, 9 van 9 gewrichten, 1.2.25) staan in de bouwlog: GEZIEN. | feit | hoog | regel 5 |
| 4 | Geen gedachtestreepjes of verboden claims ("clicks", "print tested") in de nieuwe tekst. | feit | hoog | regel 5 en 8 |
| 5 | Blinde test: niet nodig, dit is een beeld op een gidspagina van dortus.com, geen hoofdbeeld van een winkelpagina (CLAUDE.md). Gaat dit beeld ooit als winkel- of og-beeld dienen, dan eerst de blinde test. | feit | hoog | CLAUDE.md keuren |
| 6 | Bestand 86,7 KB voor 800x1000 jpg: redelijk; de andere drie beelden zijn 35 tot 41 KB omdat ze een vlakke achtergrond hebben. | feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Groot verschil met het oude beeld: dat was een zwevende T-pose van opzij met een raar hangend been, dit is een figuurtje op je bureau. Een VRoid-maker ziet meteen "dat kan mijn character zijn". | | |
| 2 | De rokzoom is rafelig en heeft rechtsachter een hap eruit; links lichte strepen aan de binnenkant van de plooien. Dat is echt wat Pro maakt (eerlijk), maar het oogt net als slijtage. | later: zoom van dunne kleding gladder in Pro (productwerk, niet dit beeld) | groot |
| 3 | Op de strik zitten witte spikkels onderaan (kleur van het overhemd doorgelekt). Op 800 px nauwelijks te zien. | kleur van de strik bij de volgende render nakijken | klein |
| 4 | Het figuur staat wat donker in vergelijking met droom-poster.jpg, en bovenin is veel lege donkere achtergrond. | iets meer licht op het gezicht, of iets strakker kader | klein |
| 5 | Knie licht gebogen valt weinig op; een duidelijker gebogen knie of een stap toont beter dat de benen echt scharnieren. | knie 45 tot 60 graden | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde tafereel, licht en materiaal als de gekeurde hero droom-poster.jpg (beide met Read naast elkaar bekeken); echte pose, mooie scherptediepte, bureau en snijmat geven schaal. Minder dan een foto van een echte geprinte figuur (rafelige rokzoom, facetten op het vest), maar ver boven het oude vroid-joints.jpg (4). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als VRoid-maker zie ik mijn soort character als figuurtje; met de twee beelden ernaast snap ik ook hoe het in delen gaat. |
| Zou Thijs er trots op zijn? | 8 | Past bij zijn lijn "droom eerst" en bij de hero op /click-joints/; eerlijk gelabeld. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Alt: "three-quarter view" eventueel "three-quarter side view" (gezicht staat bijna in profiel).
2. Bij een volgende render: knie duidelijker buigen, iets meer licht op gezicht en figuur, spikkels op de strik nakijken.
3. `MET_ROK` in de log schrijven, zodat elke keurder zonder het beeld te bekijken ziet dat de rokband uit stond.
4. Productwerk (Pro, niet dit beeld): rafelige zoom van dunne kleding gladder maken; dat maakt elk VRoid-beeld beter.
