# Keuring titel Gumroad Pro, ma 21 dec 2026, aparte keurder (Claude, niet de maker)
Wat ik keurde: `organisatie/codex/team/rollen-2112/n4-2112.md`, sectie "Titel Gumroad Pro: voorstel (ma 21 dec, 21:45 NL)" (r68 tot r85)
Akkoord: nee

Gecontroleerd met curl (21 dec, gewone curl zonder browser-user-agent):
- https://duinhouwer8.gumroad.com/l/click-joints-pro: json-ld "name" en og:title = "Click Joints Pro: your VRoid character as a poseable 3D print" (GEZIEN). De titeltag is `<title inertia="title">`, niet `<title>`.
- https://v4ss3ur.gumroad.com/l/cleave: "Cleave - Blender Add-on to Split & Cut  Models for 3D Printing With Connectors (Pegs, Dowel, Rod channel, Magnets, Ball Joints)" (GEZIEN)
- https://alexsokol.gumroad.com/l/catpin: "CatPin - Blender Add-on for Splitting 3D Models for Printing" (GEZIEN)
- Tekens zelf geteld met bash `${#t}`: nu 61, voorstel 78 (GEZIEN).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Eén voorstel, "Blender Add-on" erin, 78 tekens (onder 80), "your VRoid character as a poseable 3D print" letterlijk behouden. Voldoet aan de opdracht. | feit | hoog | eigen telling 61 en 78 |
| A2 | Huidige titel in de sectie klopt met de live pagina (json-ld "name" en og:title). | feit | hoog | curl hierboven |
| A3 | Titels van Cleave en CatPin in de sectie Zoekwoorden kloppen met json-ld "name" (Cleave heeft live een dubbele spatie "Cut  Models"; maakt niet uit). Bewering "Blender Add-on staat bij Cleave en CatPin vooraan" klopt. | feit | hoog | curl hierboven |
| A4 | De controlestap na plaatsen werkt niet: `curl ... \| grep -o '<title>[^<]*'` geeft op onze pagina niets, want Gumroad schrijft `<title inertia="title">`. Na plaatsen lijkt het dan alsof de titel niet staat (of de hoofdchat denkt dat de controle "leeg = ok" is). | feit | hoog | zelf gedraaid: lege uitvoer op onze pagina; op Cleave en CatPin wel uitvoer. Werkt wel: `grep -o '"name":"Click Joints Pro[^"]*"'` of `grep -o 'og:title" content="[^"]*'` |
| A5 | "Link, varianten, XMAS30 en utm-links blijven werken": de link is de permalink `click-joints-pro` (staat in de pagina), varianten Personal en Studio hangen aan het product, XMAS30 is per product ingesteld (geplaatst.md 21 dec 21:27). Meetcode (`meters/meet.py` r34, `meters/zoekplek.py`) gebruikt alleen de permalink, niet de naam. Klopt naar verwachting. | vermoeden | hoog | na plaatsen: curl op de oude link geeft 200 met de nieuwe "name" en de varianten Personal/Studio |
| A6 | "Bij ons ontbreekt het woord Blender helemaal" klopt alleen voor de titel: op de pagina zelf staat "Blender" 27 keer (grep, GEZIEN). Bedoeld is de titel; slordig geformuleerd, geen gevolg voor het voorstel. | feit | hoog | grep -io blender |
| A7 | Daan of Lotte: volgens CLAUDE.md keuren zij alleen het hoofdbeeld van een winkelpagina, een nieuw product, een prijs en tekst onder de naam van Thijs. Een titel valt daar strikt niet onder (geen beeld, Gumroad-pagina staat onder Dortus, niet als tekst van Thijs). De hoofdchat noemt titels wel "het hoofdbeeld"; dan hoort er één blik van Daan of Lotte bij. Het advies van de maker ("wel even laten meekijken") is daarmee juist, maar niet als "moet" geformuleerd. Blinde test voor één toegevoegde categorie: niet nodig, eens met de maker. | feit (regel) / oordeel | midden | CLAUDE.md, sectie Werken, punt Keuren |
| A8 | Timing: de hoofdchat opent om 00:30 NL dezelfde producteditor voor G2 (XMAS30 automatisch). Titel en G2 in dezelfde opslag kan, maar dan moet de controle beide tonen. Niet genoemd in het voorstel. | vermoeden | midden | `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md` G2 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI in de titel, geen persoonsgegevens. | feit | hoog | CLAUDE.md regel 2 en 5 |
| B2 | Geen verboden claim uit de claimlijst toegevoegd: "Blender Add-on" is wat het product is. Geen A1 ("whole figure in one click"), geen C3/C5, geen prijs of korting (E1 tot E5). | feit | hoog | `claimlijst.md` A tot F |
| B3 | D1: geen "VTuber" in de titel, dus geen probleem. | feit | hoog | claimlijst D1 |
| B4 | "VRoid" is smaller dan wat Pro kan (ook VRM, Mixamo), maar niet onwaar en het moest blijven staan. "your VRoid character as a poseable 3D print" belooft geen 9 van 9; bestaande zin, buiten deze opdracht. | oordeel | hoog | opdracht hoofdchat; claimlijst A1/A3 |
| B5 | Spatie-streepje-spatie (" - ") werkt in deze titel als gedachtestreepje. Eerdere keuringen pasten de regel ook op Engelse tekst toe (`site/yt-pro-keuring.md` r28: "Geen gedachtestreepjes in de nieuwe Engelse zinnen"). check.py vangt alleen het lange streepje, dus dit glipt erdoor. Een vorm zonder streepje past wel binnen 80 tekens (zie C). | feit (tekst) / regeluitleg | midden | CLAUDE.md regel 8 |
| B6 | Cijfers: tekenaantallen GEZIEN (bash), titels GEZIEN met link, zoekvolume als GOK. Goed gelabeld. | feit | hoog | CLAUDE.md regel 5 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een koper die "blender add-on" zoekt, ziet nu bij ons niet dat het een Blender-add-on is; bij Cleave en CatPin wel. Het voorstel lost dat op. Duidelijke winst. | (in voorstel) | klein |
| C2 | Google kort titels af rond 60 tekens (GOK, ongeveer 580 pixels). Het voorstel toont dan ongeveer "Click Joints Pro - Blender Add-on: your VRoid character as a..." en het woord "3D print", het sterkste zoekwoord, valt weg. De huidige titel (61) toont het nog net. | Kortere categorie: "Click Joints Pro for Blender: your VRoid character as a poseable 3D print" (73) houdt "pos..." of meer in beeld, maar mist het woord "add-on". | klein |
| C3 | "Blender Add-on" met hoofdletters volgt Cleave en CatPin, prima. Het streepje maakt de titel drieledig (naam, categorie, droom) en leest wat rommelig met de dubbele punt erna. | "Click Joints Pro (Blender add-on): your VRoid character as a poseable 3D print" (78): zelfde woorden, geen streepje, de droom intact. | klein |
| C4 | Naast Cleave (125 tekens trefwoordenlijst) en CatPin (technisch) is onze titel de enige met een droom. Dat is sterker; het toevoegen van de categorie maakt hem gelijk op vindbaarheid. | (in voorstel) | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Vindbaarheid gelijk aan https://v4ss3ur.gumroad.com/l/cleave en https://alexsokol.gumroad.com/l/catpin, droom beter dan beide. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja: je ziet meteen wat het is (Blender add-on) en wat je ermee krijgt (je VRoid-figuur geprint en beweegbaar). |
| Zou Thijs er trots op zijn? | 7 | Het streepje botst met onze eigen regel 8, en de voorgeschreven controle na plaatsen faalt. Met haakjes en een werkende controle wordt dit een 8. |

## Moet (blokkeert akkoord)
1. Controlestap repareren: `grep -o '<title>[^<]*'` vindt op onze Gumroad-pagina niets (`<title inertia="title">`). Gebruik bijvoorbeeld `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o '"name":"Click Joints Pro[^"]*"'` (json-ld en pagina-data) of `grep -o 'og:title" content="[^"]*'`.
2. Geen spatie-streepje-spatie in de titel (regel 8, zoals toegepast in `site/yt-pro-keuring.md`). Voorstel binnen 80 tekens met de droom letterlijk: "Click Joints Pro (Blender add-on): your VRoid character as a poseable 3D print" (78 tekens, geteld met bash).

## Kan (mag later)
1. Advies Daan of Lotte als duidelijke keuze opschrijven: "ja, één blik van Daan of Lotte, omdat de hoofdchat titels als hoofdbeeld telt; geen blinde test". Strikt volgens CLAUDE.md is het niet verplicht.
2. Overweeg "Click Joints Pro for Blender: your VRoid character as a poseable 3D print" (73) als je "3D print" in de Google-uitslag zichtbaar wilt houden; kost het woord "add-on".
3. "Bij ons ontbreekt het woord Blender helemaal" veranderen in "in de titel" (op de pagina staat Blender 27 keer).
4. Titel en G2 (XMAS30 automatisch, 00:30 NL) niet door elkaar heen opslaan, of na één opslag beide controleren.

## Nakeuring
Wat ik keurde: `n4-2112.md`, sectie "Titel Gumroad Pro: voorstel", versie 2 (alleen de 2 moet-punten en de gewijzigde regels)
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| M1 | Controlestap nu `grep -o 'og:title" content="[^"]*'`. Zelf gedraaid op de live pagina: geeft "Click Joints Pro: your VRoid character as a poseable 3D print". Werkt, en ook de uitleg over `<title inertia="title">` klopt. Haakjes in de nieuwe titel worden in og:title niet omgezet, dus de controle toont hem leesbaar. | feit (controle) / vermoeden (haakjes) | hoog |
| M2 | Titel versie 2: "Click Joints Pro (Blender add-on): your VRoid character as a poseable 3D print". Zelf geteld met bash: 78 tekens. Geen " - " en geen lang of halflang streepje (grep: 0). De droom-zin staat er letterlijk in. | feit | hoog |
| N1 | Nieuwe regels: "In onze titel ontbreekt het woord Blender (op de pagina zelf staat het wel)" klopt. De G2-waarschuwing staat bij Plaatsen. Daan of Lotte is nu een duidelijke ja, zonder blinde test. De keuze tegen "for Blender" is beargumenteerd en het zoekvolume staat als GOK. Geen nieuwe fouten, geen AI en geen claim uit de claimlijst. | feit | hoog |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Even vindbaar als Cleave en CatPin, en de enige titel met een droom. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | In één regel staat wat het is en wat je krijgt. |
| Zou Thijs er trots op zijn? | 8 | Houdt zich aan de huisregel (geen streepje), en de controle werkt. |

Moet: geen. Kan: na het plaatsen de controle uit Plaatsen draaien en de uitkomst in geplaatst.md zetten.

## Daan
Wat ik keurde: titel Gumroad Pro versie 2, als koper die in Google en Gumroad scrolt (ma 21 dec, curl op og:title van onze pagina, Cleave en CatPin, GEZIEN).
Akkoord: ja

- Leest goed: naam, wat het is, droom. De haakjes lezen rustiger dan Cleave ("Cleave - Blender Add-on to Split & Cut  Models ... Ball Joints)", 125 tekens, trefwoordenlijst) en zijn even duidelijk als CatPin ("CatPin - Blender Add-on for Splitting 3D Models for Printing", 60 tekens). Wij zijn de enige met een droom.
- Afkappen: de eerste 60 tekens (bash) zijn "Click Joints Pro (Blender add-on): your VRoid character as a". In Google valt "poseable 3D print" dus weg (GOK, Google kapt rond 60 tekens). "your VRoid character as a..." maakt nog nieuwsgierig, en Cleave wordt veel harder afgekapt. Op Gumroad zelf en in de pagina staat de hele titel.
- Droom komt over: ja, VRoid-figuur blijft in beeld; "3D print" moet in Google dan uit de beschrijving komen.

Moet: geen.
Kan: na plaatsen in Search Console of met een zoekopdracht "click joints pro" kijken welke titel Google echt toont; als "3D print" structureel wegvalt, "Click Joints Pro for Blender: ..." (73) alsnog proberen.
