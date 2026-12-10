# Keuring verkeer met de film gratis tegen Pro (BA, r/blender, BlenderNation), 10 dec 2026, aparte keurder-agent
Wat ik keurde: `commercie/plaatsrij/2026-12-10-verkeer-film.md` (werkboom, niet gecommit), film https://dortus.com/click-joints/media/gratis-vs-pro.mp4 (12,07 s, 1920x1080, geen geluidsspoor)
Akkoord: **nee** (in totaal)

| Onderdeel | Akkoord |
|---|---|
| 1. Blender Artists, nieuwe draad | **nee** (niet plaatsen, zie M1) |
| 2. r/blender | **nee**, ja na M2 en M3 (klein) |
| 3. BlenderNation A (gratis, na 0.1.9) | **ja**, onder de voorwaarde die de plakkaart zelf al stelt: 0.1.9 staat live op extensions.blender.org |
| 3. BlenderNation B (betaald) | niet gekeurd: geen tekst, en geld alleen na ja van Thijs (de plakkaart zegt dat goed) |
| Uitleg geen r/VRoid | klopt |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "Wat er al staat", Blender Artists: klopt. search.json op `"click joints"` geeft alleen post van Thijs-Dortus in t/1637109 (3 dec); t/1656400 heeft één post van Thijs-Dortus (3 dec, topic-json). Zoeken op "dortus" geeft 0. Geen eigen draad. | feit | hoog | curl search.json en t/1656400.json, 10 dec |
| A2 | BlenderNation: klopt. De zoekpagina toont precies twee berichten: 2026/11/18 `click-joints-free-add-on-that-cuts-printable-ball-joints-and-shows-how-far-they-bend` en 2026/12/09 `click-joints-0-1-4-smarter-joint-placement` ("Community Reporter"). Geen bericht over Pro. | feit | hoog | curl blendernation.com/?s=click+joints |
| A3 | r/blender: klopt. Arctic Shift: Immediate_Offer_630 16 nov (gratis, niet verwijderd, score 2), DortusGames 27 nov (Pro). r/VRoid: 0 posts van beide accounts. | feit | hoog | Arctic Shift, 10 dec |
| A4 | Waarom niet r/VRoid: klopt met `commercie/verspreiden/2026-12-05-reddit-vrchat-avatar.md` regel 16 ("Absolutely NO AI. None.") en regel 15 (r/VRchat: promotie buiten Reddit 1 keer per maand, dus vanaf 5 jan). | feit | hoog | bestand gelezen |
| A5 | **Maar de plakkaart mist dat Blender Artists door ons zelf is afgesloten.** Besluit 3 dec 11:12 (`organisatie/archief/besluiten-nieuw-24nov-t-m-3dec.md` r. 26): "Geen door ons geschreven antwoorden meer op Blender Artists en Stack Exchange ... De BA-draad uit plak-blender-artists.md gaat ook niet door. Voor elke nieuwe plek eerst de AI-regel van die site lezen; staat er een verbod, dan niet plaatsen." Nog steeds als vaste regel in `commercie/verspreiden/plekken-overzicht.md` r. 12 en r. 88; niet ingetrokken in `organisatie/besluiten.md`. De staf van BA zegt letterlijk: "Using AI to write a reply is not [fine] - you did not ideate those words" en "Did an AI do 51% or more of the work? If so, it's not allowed here" (https://blenderartists.org/t/1598841, GEZIEN curl). Dezelfde redenering waarmee de plakkaart r/VRoid terecht overslaat, geldt hier ook. | feit | hoog | besluitenarchief, plekken-overzicht, t/1598841 |
| A6 | BA-tekst, beweringen over het product kloppen: ball of pin, twee waterdichte delen, speling in mm, gemeten buigbereik op het model (dortus.com/click-joints: "measures how far it bends before the parts collide, in 8 directions"); "Load sample character" staat in de live 0.1.8 op extensions.blender.org (What's New 0.1.8, GEZIEN); Pro: "Figure from rig reads common rigs (Mixamo, VRoid, Rigify, Auto-Rig Pro and more) ... shoulders, elbows, hips, knees and neck" staat woordelijk op dortus.com/click-joints; hinges stoppen bij de grens van de rig of de preset (docs: "Without a limit in the rig, it uses the preset: 135° for elbows and knees"); overgeslagen gewricht met reden (docs: "Skipped: with the reason"). "Tested on 4.2 LTS, 5.2 LTS and 5.3" staat zo op dortus.com; extensions.blender.org zegt alleen "4.2 LTS and 5.2 LTS" (klein verschil, geen leugen). | feit | hoog | curl dortus.com/click-joints/, /docs/, extensions.blender.org |
| A7 | r/blender-tekst zegt: "Left: the free add-on cuts one ball joint ... **and shows how far it bends before the parts hit**." In de film (frames om de 0,5 s bekeken) toont de linkerhelft dat niet: een houten ledenpop, een groene ring halverwege onderarm/bovenarm en scheen, één exploded view van kogel en kom. Geen graden, geen kegel, geen rood. Het product doet het wel, maar de zin begint met "Left:" en beschrijft dus de film. Een kijker ziet het niet en dat kost geloof. | feit | hoog | `links.jpg` (contactblad linkerhelft, 24 frames) |
| A8 | r/blender rechts klopt met de film: "reads the rig and places the joints and hinges for you, here on a rigged robot. Every joint shows how far it bends, in degrees": robot met armature, daarna kegels en labels ±30°, 140°, 120°, ±22°, ±20°, en "Left knee: bends 0° to 120°". | feit | hoog | `rechts.jpg`, f_6, f_11.5 |
| A9 | BlenderNation A: elke bewering staat in CHANGELOG 0.1.9 op `origin/claude/blender-stap2` (sample character bovenaan met de volgende stap; Make watertight neemt het hele personage met kleren en haar, "a joint cuts the trousers along with the leg"; afstand voorbij de 3D-cursor; teller op grote modellen). 0.1.9 is nog niet live (extensions.blender.org: Version 0.1.8). De plakkaart zegt dat terecht als voorwaarde. | feit | hoog | git show, curl extensions.blender.org |
| A10 | Links werken: Gumroad /l/click-joints-pro 200 (naam "Click Joints Pro: Turn Your VRoid..."), dortus.com/click-joints/ en /docs/ 200 met utm, mp4 200 (825 kB), gif 200 (3,1 MB), bend-loop-first.jpg 200. | feit | hoog | curl -L |
| A11 | BA-categorie heet nu "Resources > Released Add-ons and Extensions" (slug released-scripts-and-themes, id 50), niet "Coding > Released Scripts and Themes"; daar is de tag `free` of `commercial` verplicht (`commercie/blender-click-joints/lancering.md` r. 26). Speelt alleen als BA ooit weer open gaat. | feit | hoog | categories.json |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Eigen utm per plek: `blenderartists-film`, `reddit-blender-film`, `blendernation-film`, allemaal met `utm_medium=verkeer`. Goed. | feit | hoog | Meten |
| B2 | Geen geld: BlenderNation B (EUR 25) staat expliciet op "alleen na ja van Thijs", eerst navragen wat er met het betaalde bericht van 27 nov gebeurde. Goed. | feit | hoog | regel 1 |
| B3 | BlenderNation A is echt niet-commercieel: geen Pro-woord, geen Pro-link, geen Pro-beeld, alleen de link naar extensions.blender.org, beeld alleen de gratis helft. Het formulier vraagt "Is your post about a commercial product or service?" en zegt "Commercial promotions require ... EUR 25 per post" (GEZIEN curl submit-news): "No" is hier eerlijk. Wel: de pagina op extensions.blender.org heeft zelf een blok "Click Joints Pro"; de vorige twee BN-berichten linkten daar ook heen en werden geplaatst, dus aanvaardbaar. | feit | hoog | regel 1, opdracht |
| B4 | BA-tekst onder de naam van Thijs ("I make Click Joints ... Thijs") is door AI geschreven, op een forum dat dat verbiedt. Dat botst met regel 5 (eerlijk) en met het besluit van 3 dec. | feit | hoog | regel 5, besluit 3 dec 11:12 |
| B5 | r/blender: de AI-regel van de sub is met curl niet te lezen (403, GEZIEN). De plakkaart zegt alleen "Regels van de sub bij plaatsen nalezen", zonder stopvoorwaarde. Het besluit van 3 dec en `lancering.md` r. 250 zeggen: staat er een verbod op AI-gemaakte inhoud of software, dan niet plaatsen. Dat moet er als harde stop in staan, net als bij r/VRoid. | feit (regel ontbreekt), vermoeden (of r/blender een AI-regel heeft) | hoog / laag | besluit 3 dec 11:12, regel 5 |
| B6 | Geen persoonsgegevens: alleen de voornaam Thijs, accountnamen die al openbaar zijn, geen adressen. `check.py` niet door mij gedraaid (ik wijzig niets). | feit | hoog | regel 2 |
| B7 | Geen AI in titels, geen bewering dat wij printten of dat het klikt; "If you've printed a jointed figure before" vraagt het de lezer. r/blender noemt eerlijk wat niet werkt ("a joint that has no room is skipped ... thin parts are the hard case"). Goed. | feit | hoog | regel 5 |
| B8 | Cijfers in de plakkaart met GEZIEN (55 en 30 weergaven, Amami). Goed. Film: robot en ledenpop eigen werk, opname uit Blender (keuring conversie-4 B1). | feit | hoog | regel 5 |
| B9 | Toon r/blender: kort, geen prijs, geen opsomming, link pas in de eerste reactie, precies de les van 27 nov. Eén ding mist: nergens staat dat de plaatser het zelf maakt. "the paid version" zonder "I/we made" leest als verkapte reclame; op r/blender wordt dat eerder afgebrand dan een eerlijk "we make this". | vermoeden | midden | toon, les 27 nov |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De rechterhelft verkoopt: robot, één klik, graden overal, knie die tot 120° buigt. De linkerhelft is zwak: een ledenpop die al gewrichten heeft, met een ring halverwege de onderarm, precies waar niets buigt, terwijl de kop zegt "Click where it bends". Een Blender-gebruiker vraagt zich af waarom daar. | In de tekst niet beloven wat links niet te zien is (M2); later een linkerfilm met een knie of elleboog en de kegel met graden. | klein (tekst) / midden (film) |
| C2 | r/blender-titel is lang (99 tekens) en zegt pas aan het eind waar het over gaat. | Korter, bijv. "Cutting printable joints into a character in Blender: one at a time (left) or the whole rig at once (right)". | klein |
| C3 | BlenderNation A is één dichte alinea die leest als een changelog. De haak ("try it on a sample character, no model needed") staat pas in zin twee. | Eerste zin: wat je nu zonder eigen model kunt doen. Make watertight in een eigen zin. | klein |
| C4 | BlenderNation plaatste ons op 18 nov en 9 dec. Een derde gratis bericht kort na het vorige kan de redactie weigeren of overslaan. | Insturen als 0.1.9 live is en minstens een week na 9 dec, en de sample character vooraan. | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld: blinde test niet nodig (film al gekeurd in conversie-4, alleen als galerij en forumbeeld). Vergeleken met de vorige r/blender-post van 27 nov (lang, reclame) en met showposts op r/blender waar de maker één zin uitleg geeft en een vraag stelt.

| Vraag | r/blender | BlenderNation A | BA | Waarom |
|---|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | 8 | n.v.t. | r/blender: rechts sterk, links zwak en de tekst belooft links iets wat je niet ziet. BN: feitelijk sterk, sample character is een echte drempelverlager. |
| Zou ik als Blender-gebruiker doorklikken? | 7 | 8 | n.v.t. | r/blender: de robot met graden maakt nieuwsgierig, maar zonder "I made" en met een lange titel voelt het als advertentie; na M2/M3 een 8. BN: gratis, nieuwe functie, geen model nodig: ja. |
| Zou Thijs er trots op zijn? | 8 | 8 | 3 | BA: een draad die volgens de eigen regels van het forum dicht en verborgen wordt, onder zijn naam, terwijl wij dat op 3 dec zelf besloten hadden. |

## Moet (blokkeert akkoord)
1. **M1 Blender Artists niet plaatsen.** Besluit 3 dec 11:12 staat nog (geen door ons geschreven posts op BA, de BA-draad gaat niet door) en BA verbiedt door AI geschreven tekst (t/1598841). Haal deel 1 uit de plakkaart of zet er "NIET PLAATSEN (besluit 3 dec 11:12)" boven. Alleen als Thijs de draad zelf in eigen woorden schrijft, of het besluit herroept, kan het weer; dan ook de categorie "Resources > Released Add-ons and Extensions" en de tag `commercial` (er staat een Pro-link in; hooguit één commerciële post per maand, t/1131607).
2. **M2 r/blender: de zin over links in lijn brengen met de film.** "and shows how far it bends before the parts hit" staat niet in de linkerhelft. Schrap dat stuk, of maak er een losse zin van die niet met "Left:" begint (bijv. "Both show how far each joint bends before the parts collide; on the right you see it in degrees.").
3. **M3 r/blender: harde stop op de AI-regel.** Voeg bij "Regels van de sub bij plaatsen nalezen" toe: staat er een verbod op AI-gemaakte inhoud, tekst of software, of een karma- of zelfpromotiegrens die u/DortusGames niet haalt, dan niet plaatsen (besluit 3 dec 11:12, `lancering.md` r. 250). Zelfde maat als r/VRoid.

## Kan (mag later)
- r/blender: één eerlijke regel dat jullie het maken ("We make this add-on; left is the free version, right the paid one"), en een kortere titel (C2).
- BlenderNation A: haak vooraan (C3), en insturen minstens een week na het bericht van 9 dec (C4). Voor insturen met curl nagaan dat de What's New op extensions.blender.org 0.1.9 noemt.
- BA-tekst "Tested on 4.2 LTS, 5.2 LTS and 5.3" gelijktrekken met extensions.blender.org (daar staat 5.3 niet), als BA ooit doorgaat.
- Plakkaart "Wat er al staat": naast de week-regel ook de regel van één commerciële post per maand (t/1131607) en de AI-regel (t/1598841) noemen.
- Film, later: linkerhelft met een gewricht op een plek die echt buigt, plus de buigkegel in graden, zodat gratis net zo overtuigt als Pro.

## Nakeuring, 10 dec 2026, dezelfde keurder-agent
Wat ik keurde: `commercie/plaatsrij/2026-12-10-verkeer-film.md` na verwerking (werkboom)
Akkoord: **ja** (r/blender ja; BlenderNation A ja onder de voorwaarde 0.1.9 live plus een week na 9 dec; Blender Artists terecht NIET PLAATSEN)

| Moet | Oordeel | Bewijs |
|---|---|---|
| M1 Blender Artists | Opgelost. Kop "1. Blender Artists: NIET PLAATSEN (besluit 3 dec 11:12)", reden met bron (besluitenarchief r. 26, plekken-overzicht, t/1598841) en de voorwaarden (Thijs in eigen woorden of besluit herroepen; dan categorie, tag `commercial`, één per maand, "Tested on" gelijk). Titel van de plakkaart noemt BA bij "waarom niet". | plakkaart r. 3, 15-16 |
| M2 r/blender film | Opgelost. Links belooft alleen nog "cuts one ball joint where you put the 3D cursor", wat je in de film ziet (ring, exploded view). Het buigen in graden staat alleen bij rechts, en dat toont de film (±30°, 140°, 120°, "Left knee: bends 0° to 120°"). "We make this add-on" maakt meteen eerlijk wie post. | plakkaart r. 58-59, frames `links.jpg`/`rechts.jpg` |
| M3 r/blender harde stop | Opgelost. "Harde stop: verbod op AI-gemaakte inhoud, tekst of software, of karma- of zelfpromotiegrens die u/DortusGames niet haalt, dan niet plaatsen", met bron. | plakkaart r. 49 |
| Kan BlenderNation A | Verwerkt: curl-check op What's New 0.1.9 en minstens een week na 9 dec. | plakkaart r. 87 |

Deel C opnieuw, r/blender: 8 / 8 / 8 (tekst klopt nu met wat je ziet en zegt eerlijk wie het maakt). BlenderNation A blijft 8 / 8 / 8.

Kan (niet blokkerend): r. 18 onder de NIET PLAATSEN-kop zegt nog "Categorie: Coding > Released Scripts and Themes" en "Pas plaatsen als er een week na 3 dec voorbij is (dat is nu)". Dat spreekt de kop tegen voor wie snel leest; schrappen of ook als "alleen voor Thijs" markeren. De r/blender-titel blijft lang (99 tekens).
