# Keuring vragen online en docs-hoogte, vr 11 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-11-vragen-online.md` en `scratchpad/docs-diff.patch` (site `click-joints/docs/index.html`, stap 1, nog niet gepusht)
Akkoord: nee (één moet-punt, klein; na die ene zin akkoord ja zonder nieuwe keuring van de rest)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Reddit zonder inloggen: `old.reddit.com/r/VRoid/new.json` geeft 302 naar `/login/?reason=lor2`, `www.reddit.com/r/VRoid/new.json` geeft 403. Klopt met de kaart. Niet omzeild. | feit (curl, 11 dec) | hoog | |
| A2 | Blender Artists AI-regel: staf (joseph, 24 jun 2025) in t/1598841: "Using AI to write a reply is not- you did not ideate those words." Het citaat op de kaart is juist; "[fine]" is een eigen invulling tussen haken, dat mag. | feit | hoog | |
| A3 | Blender Stack Exchange: "Generative artificial intelligence ... tools may not be used to generate content for Blender Stack Exchange." Letterlijk zo op /help/gen-ai-policy. /help/promotion geeft 200. | feit | hoog | |
| A4 | Eigen steekproef Blender Artists (ball joint, poseable, articulated, mixamo print, action figure, vroid print, vrchat print, bjd, na 1 jan 2026): enige passende vraag is t/1656400, en daar antwoordde Thijs-Dortus al op 3 dec (gezien in de draad). "Fun with 3D printing?" (t/1637109) is een werkdraad, geen vraag; "Articulated" (t/1653992) is een kunstwerk. Niets gemist. | feit | hoog | |
| A5 | Eigen steekproef Blender Stack Exchange (API, 2026, print, joint, vroid, mixamo, figure): geen vraag over een figuur met gewrichten printen. "Problem with generic joints" (347645) gaat over robotfysica, "How to rig bending, sliding joints" (347792) over animatierig. Niets gemist. | feit | hoog | |
| A6 | Eigen steekproef Bambu-forum (articulated figure, ball joint, poseable, print in place figure, vroid, mixamo, na 1 sep): geen open hulpvraag die past. Wel een concurrent-showcase "STL models into articulated prints, FlexySliceSTL" (t/259062); die staat al in onze onderzoeksmappen. | feit | hoog | |
| A7 | De opdracht vroeg 10 kaarten met antwoord. Die zijn er niet, maar de reden is juist en getoetst: de passende vragen staan op Reddit (onleesbaar zonder inloggen) en de twee leesbare Blender-fora verbieden door AI geschreven antwoorden. Het besluit om niets te schrijven is goed. | feit | hoog | |
| A8 | Docs-regel: in Blender 5.3 getoetst. Armature geschaald met 0,1764, kind-mesh 1,7 m hoog: mesh Dimensions Z = 0,2999, armature Dimensions Z = 0,1764. De oude zin (hoogte van de armature aflezen) gaf dus een verkeerde maat; de nieuwe zin (Dimensions Z van de mesh) klopt en is gelijk aan de Mixamo-gids. | feit (Blender 5.3.0, achtergrond) | hoog | |
| A9 | utm-links in het spiekbriefje: alle 4 geven 200. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Spiekbriefje VRChat: "Getest met CATS- en Unity-humanoid-botnamen." Volgens `architectuur.md` (#1152, #1153) en de 1.2.18-tekst is dat getest op een eigen testfiguur met VRChat-botnamen, **nog niet op een echte VRChat-avatar**. De gids zelf zegt ook "not yet on every BOOTH avatar". Zonder die toevoeging kan Thijs meer beloven dan getest is. | feit | hoog | 5 (beloof niet meer dan getest is) |
| B2 | VRoid-feiten (vrm naar glb, Bone Dir Temperance, 300 mm, heupen scharnier sinds 1.2.15), Mixamo-feiten (FBX T-pose, 300 mm, Ctrl+A All Transforms, op 10 dec op een klantmodel alleen beide ellebogen in 5.2.5, bevindingen punt 1) en ball-joint-feiten (0,20 mm, wand 1,5 mm, teststrip) kloppen met de gidsen en `bevindingen-mixamo-2026-12-10.md`. | feit | hoog | 5 |
| B3 | Besluit geen antwoorden te schrijven voor Blender Artists en Stack Exchange past bij regel 4 en 5 en bij de regels van die fora. Het spiekbriefje geeft feiten, geen zinnen, en zegt "in zijn eigen woorden" en "I make this add-on". Goed. | feit | hoog | 4, 5 |
| B4 | Cijfers hebben GEZIEN of GOK. Geen persoonsgegevens (alleen de forumnaam Thijs-Dortus, die openbaar is). `check.py`: OK. Geen gedachtestreepjes in kaart en docs-regel. | feit | hoog | 2, 5, 8 |
| B5 | Docs nog niet live: dortus.com/click-joints/docs/ toont nog de oude zin. Na push met curl controleren. | feit | hoog | werken (zelf live zetten en curlen) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De nieuwe docs-zin is duidelijk voor een beginner: wat je selecteert, welke toets, welk veld. Twee keer selecteren (eerst armature, dan mesh) is een kleine stap extra, maar wel de juiste. | Niets nodig. | |
| C2 | Het spiekbriefje is bruikbaar voor Thijs: per gids drie feiten en een link. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Docs-regel is nu juist en getest; kaart is eerlijk en getoetst. Geen klantbeeld. |
| Zou ik het zelf gebruiken? | 8 | Als Thijs: ja, het spiekbriefje scheelt zoekwerk. |
| Zou Thijs er trots op zijn? | 8 | Geen 10 kaarten, maar terecht niet, en goed uitgelegd. |

## Moet (blokkeert akkoord)
1. Spiekbriefje VRChat: zet erbij "op een eigen testfiguur, nog niet op een echte VRChat-avatar" (B1).

## Kan (mag later)
1. Docs na push live controleren met curl op de nieuwe zin (B5).
2. Geef elke subreddit een eigen `utm_campaign` (bijvoorbeeld `utm_campaign=r-vroid`), dan zie je welke sub iets oplevert.
3. Ballgids zegt "The free fit test strip", maar onderaan staat de Fit test strip bij Pro. Eén van beide klopt niet; nakijken (buiten deze opdracht).
4. Mixamo-gids belooft een hinge per elleboog en knie; op het klantmodel van 10 dec kwamen alleen de ellebogen. Zolang punt 1 uit de bevindingen open is, kan de gids zeggen dat het per model verschilt.
