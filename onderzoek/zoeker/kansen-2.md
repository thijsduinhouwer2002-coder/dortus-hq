# Zoeker 2: kansen 3D-printen buiten Blender-add-ons (nieuwste bovenaan)

Sprint 30 nov tot en met 2 dec 2026. Per run één kans diep. Opdracht: `onderzoek/zoeker/opdracht.md` en de vaste opdracht van de geplande taak.

---

## Kans 23: een beweegbare mini-me uit een 3D-scan (iemand scant zichzelf of een familielid met een telefoon of de nieuwe Bambu S1, rig via Mixamo, Click Joints Pro knipt er een beweegbare printfiguur van), als dienst of STL op bestelling via Gumroad (di 1 dec, run ±14:53 NL)

**Cijfer: 2 van 10.** Nee. Aanleiding was nieuw bewijs: Bambu Lab bracht op 26 nov de scanner S1 uit, met een kant-en-klare stand voor het menselijk lichaam en één klik naar Bambu Studio. Een scan van een mens is precies het soort gesloten figuur dat Pro in delen knipt, en Pro leest Mixamo-rigs al (elk voorvoegsel sinds #526). De meting zegt: de vraag naar "een figuur van mezelf" bestaat, maar zit bij fysieke producten en gratis beeldjes, niet bij STL's; op de modelsites is ze onzichtbaar, op Gumroad bestaat ze niet, de S1 kost rond $1.700, en Pro haalt op een echt mensenlijf nog heupen en schouders niet.

**Hoe gemeten (1 dec):**
- Printables-API `searchPrints2`, gratis en betaald, en MakerWorld-zoek-API, 10 termen (3d scan figure, 3d scan person, scan of myself, mini me, photogrammetry figure, polycam, action figure of myself, custom figurine, self portrait figure, 3d scanned human). Lijsten: `onderzoek/zoeker/data/minime-printables-2026-12-01.tsv` (393 unieke) en `minime-makerworld-2026-12-01.tsv` (2.308 unieke), scripts `booknook-printables-script.py` en `booknook-makerworld-script.py` met deze termen.
- Bambu-forum (Discourse, `search.json` en `/t/<id>.json`): de aankondiging van de S1 en de lanceringsdraad. Revopoint-forum, zelfde zoek-API.
- Gumroad `products/search`, 5 termen. Reddit, Etsy en Fiverr gaven 403 op curl; de pagina van Hasbro Selfie Series laadt alleen met JavaScript, dus niet gemeten.

**De vraag**
- **Nieuwe scanner, nieuw publiek:** de aankondiging "Bambu Lab S1: 3D scanner, coming November" (12 okt) heeft 302 berichten en 19.256 weergaven; de lanceringsdraad (26 nov) 107 berichten en 1.521 weergaven in 5 dagen (GEZIEN, [forum](https://forum.bambulab.com/t/bambu-lab-s1-easy-in-hand-pro-in-every-scan/263398)). Bambu noemt "the human body" als een van de 14 vaste standen (GEZIEN, zelfde draad). Prijs: "$1700 price tag falls in the prosumer level", schrijft een gebruiker op 28 nov (DERDEN, zelfde draad); er zijn goedkopere scanners rond $650 (DERDEN, zelfde draad). Eén gebruiker schrijft "I mostly like to scan humans" (12 okt, GEZIEN). Verder gaat de draad over Mac-ondersteuning, AMD-kaarten, offline werken en onderdelen namaken; niemand vraagt naar figuren van mensen.
- **Op de modelsites onzichtbaar:** van 393 Printables-treffers gaan er 24 over scans, samen een paar duizend downloads, bovenaan een draaiplateau (1.307) en een gescande hond (654); er staat geen enkel betaald scanmodel (GEZIEN). "Mini me" is daar vooral een hotend-luchtkanaal voor de Ender 3 (4.448). Op MakerWorld hebben 487 van 2.308 treffers "scan" of iets dergelijks in de titel, bovenaan een schedel uit een medische scan (20.697), scanplateaus en markers; figuren van mensen uit een scan haalt geen enkele boven 100, en beweegbaar zijn er 2, allebei robots (GEZIEN). Logisch: een scan van jezelf deel je niet, dus deze vraag kan je hier niet zien en ook niet bereiken.
- **Op Gumroad bestaat ze niet:** "custom figure from photo" (179 treffers), "3d scan figure" (90), "custom action figure head" (97), "custom head sculpt" (75) geven VRChat-avatars en Blender-add-ons, geen enkele dienst of STL van een echt persoon; "figurine from photo stl" 0 treffers (GEZIEN, Gumroad-zoek-API).
- **Waar de vraag wel zit (GOK, niet gemeten):** fysieke producten, zoals Hasbro Selfie Series (een actiefiguur met je eigen gezicht uit een telefoonscan, sinds 2022, rond $60, GOK uit eigen kennis) en Etsy-verkopers van beeldjes naar foto. Wie dat koopt, wil een geverfd figuur in een doos, geen bestand om zelf te printen.

**Het aanbod**
| Wie | Wat | Prijs | Bereik | Stand |
|---|---|---|---|---|
| Bambu Lab MakerLab "AI Scanner" en verwante foto-naar-3D-gereedschappen | foto naar printbaar model, op MakerWorld | gratis | in gebruik sinds 2024 (GEZIEN, forumtitels "Hole in Makerlab AI Scanner Model" 15 mei 2024 en "MakerLab AI Scanner" 12 jul 2025); aantallen niet gemeten | beeldjes, niet beweegbaar |
| Hasbro Selfie Series | actiefiguur van Hasbro met jouw gezicht, fysiek verstuurd | rond $60 (GOK) | grote merkreeksen (Marvel Legends, Star Wars), GOK | niet gemeten (pagina alleen met JavaScript) |
| Bambu Scan bij de S1 | 8 bewerkingsgereedschappen en één klik naar Bambu Studio, gratis bij de scanner | in de scanner van rond $1.700 (DERDEN) | nieuw, 26 nov 2026 (GEZIEN) | maakt een scan printklaar, niet beweegbaar |

(GEZIEN waar vermeld.) Een dienst "beweegbare figuur van je eigen scan" als STL vond ik niet. Dat is geen gat maar een teken dat de koper niet bestaat: de grote spelers verkopen het fysiek (Hasbro) of geven het gratis weg met AI (MakerLab), en dat laatste mogen wij niet gebruiken.

**Waarom wij zouden winnen**
**Half voordeel, technisch, niet commercieel.** Pro knipt een gesloten figuur langs een rig in delen met gewrichten en leest Mixamo, en Mixamo rigt een gescande mens in A-houding vanzelf. Niemand anders levert die keten. Maar: op een echt mensenlijf (MPFB, 150 mm) vallen heupen en schouders nu nog af ("legs touch", "no room", GEZIEN in `producten/blender-gewrichten/KAART.md`, #675), en een scan heeft dezelfde verhoudingen. Daarbij is een pols op een figuur van 15 cm rond 5 mm dik (GOK: een pols van ±6 cm op 1,75 m, schaal 1:12), te dun voor een kogel; beweegbaar wordt pas goed vanaf ±25 cm. En voor wie een scanner van $1.700 koopt, is Pro van $19 zelf het product, geen dienst van ons.

**Hoe we de kopers bereiken**
Niet. Mensen met een eigen scan zijn niet te vinden op Printables of MakerWorld (ze delen hun scan niet, zie boven). Ons YouTube (±9.400 weergaven, GEZIEN in de opdracht) trekt Blender-mensen; het Bambu-forum is een nieuwe plek waar Dortus niets heeft, en plaatsen valt onder `marketing/STOP`. Een dienst op bestelling vraagt bovendien per klant contact en een betaalde opdracht via Gumroad met persoonlijke scans, dus persoonsgegevens van klanten (GOK op de moeite, maar een nieuw soort verantwoordelijkheid).

**Bouwtijd**
GOK: de keten scan, Mixamo, Pro werkt al voor een deel; heupen en schouders op een echt mensenlijf zijn een open gat in Pro (#675) van GOK 2 tot 5 dagen. Per klant daarna GOK 1 tot 2 uur (scan schoonmaken, A-houding, rig, knippen, controleren). Binnen 2 weken kan een proef, maar zonder printer weten we niet of het figuur werkt.

**Verwachte opbrengst eerste 3 maanden (GOK)**
- Laag: €0. Geen kanaal, geen zichtbare vraag op de plekken waar we staan.
- Midden: ±€60. 3 bestellingen à $20 via één uitlegvideo op ons YouTube (bij ±9.400 weergaven in totaal een paar honderd kijkers, 1% bestelt).
- Hoog: ±€400. Een Short "scan jezelf, print een beweegbare jij" slaat aan (50.000 weergaven), 20 bestellingen à $20; dat vraagt een geprinte figuur in beeld, die wij niet hebben.

**Stopregel**
Onderuit door drie feiten: de koper is onzichtbaar en onbereikbaar (geen enkel scanfiguur van een persoon boven 100 downloads, geen enkele dienst op Gumroad), het product dat mensen wel kopen is fysiek en geverfd (Hasbro) of gratis met AI (MakerLab), en Pro kan een echt mensenlijf nog niet heel knippen. Opnieuw alleen als de S1 binnen een paar maanden een eigen "figuur van een mens"-stroom op MakerWorld krijgt (gedeelde scans van mensen met duizenden downloads), of als Thijs een printer heeft en een geprinte beweegbare scan in beeld kan.

**Wat wel bruikbaar is**
- Voor de lat van Pro en de Regisseur: "Bambu S1-scan of telefoonscan, naar Mixamo, naar Figure from rig" is een gebruiksgeval dat geen concurrent van Pro laat zien, en de S1 is net uit. Als heupen en schouders op een mensenlijf werken (#675), is dat een uitlegvideo voor Pro, geen nieuw product.
- Het gat uit #675 (heupen en schouders op een echt mens) raakt elk mensfiguur, ook scans en MPFB; dat is werk voor Pro, niet voor een nieuwe kans.

Bronnen: Printables-API `api.printables.com/graphql/` (`searchPrints2`, gratis en `paid:paid`), MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Bambu-forum `forum.bambulab.com/search.json`, `/t/260968.json` en `/t/263398.json`, Revopoint-forum `forum.revopoint3d.com/search.json`, Gumroad `gumroad.com/products/search`. Alles met curl gelezen op 1 dec 2026.

---

## Kans 22: bordspel-inserts en -organizers (vakjesbakken die in de doos van een bestaand spel passen, plus deck boxes voor kaartspellen) als STL, gemaakt met Blender-scripts en zo nodig in bedpassende delen gesneden met Click Cuts, gratis of betaald op ons Printables-account en Gumroad (di 1 dec, run ±13:53 NL)

**Cijfer: 2 van 10.** Nee. Het idee: inserts zijn een van de grootste onderwerpen op de modelsites, functioneel (dus geen IP-gedoe met personages zoals bij figuren), en een vakjesbak is precies het soort maatwerk dat je met code in varianten kunt opbouwen. De meting zegt: de vraag is groot, maar volledig gratis; betaald verkoopt het vrijwel niet, er is een gratis generator met 504 sterren, en de koper is een bordspeler die wij met geen enkel kanaal bereiken.

**Hoe gemeten (1 dec):**
- Printables-API `searchPrints2`, gratis en betaald, 10 zoektermen (board game insert, boardgame insert, board game organizer, game insert, deck box, token tray, card holder board game, gloomhaven, wingspan insert, catan): 1.694 unieke gratis en 158 betaalde modellen. Lijst: `onderzoek/zoeker/data/bordspel-printables-2026-12-01.tsv` (script `booknook-printables-script.py`, zelfde termen).
- MakerWorld zoek-API, dezelfde 10 termen: 2.333 unieke modellen, 2.097 met insert, organizer, deck, box, token, tray of een spelnaam in de titel. `bordspel-makerworld-2026-12-01.tsv` (script `booknook-makerworld-script.py`).
- Patreon-zoek-API (5 termen, 159 makers), Patreon-campagne-API voor Box To Board, Gumroad `products/search`, GitHub-zoek-API. Cults3D gaf 403 op curl, dus niet gemeten.

**De vraag**
- **Groot, maar gratis (GEZIEN):** Printables 1.694 gratis modellen samen 446.305 downloads (mediaan 114); daarvan 781 echte inserts en organizers samen 115.278 (mediaan 71). MakerWorld: 843 inserts en organizers samen 272.523 downloads, 337 deck boxes en kaartdozen samen 490.574. Bovenaan MakerWorld: MTG Commander Deck Box Lockable (Delta, okt 2025) 20.638 downloads en 15.372 prints; Simple Customizable Card Box, Parametric (Tsinatas, dec 2025) 17.005; bij de inserts Orbit Organizer (garrenmovius) 5.029 en de Catan-insert van AyAyRon 4.570 (GEZIEN, https://makerworld.com).
- **De golf zakt op Printables (GEZIEN, met voorbehoud):** mediaan downloads per gratis model naar jaar van plaatsen: 2023 136, 2024 114, 2025 72, 2026 37,5 (208 modellen). Een deel komt doordat nieuwere modellen korter online staan (GOK: hooguit de helft van de daling).
- **Betaald is dood (GEZIEN):** 158 betaalde modellen op Printables hebben samen 56 makes. De 88 betaalde inserts en organizers (mediaanprijs $8) samen 26 makes. De grootste betaalde insertmaker, ammedia3d, heeft 36 betaalde modellen met samen 8 makes en 139 likes (https://www.printables.com/@ammedia3d). Gumroad: op "board game insert" 8 treffers, waarvan 2 echte inserts: War Chest insert ($5, 4 beoordelingen) en Minecraft Builders & Biomes van Robagon3D ($3, 1 beoordeling) (GEZIEN, https://gumroad.com/products/search?query=board%20game%20insert).
- **Abonnement ook niet (GEZIEN):** de enige echte insertmaker op Patreon, Box To Board, heeft 1.621 leden waarvan 29 betalend (sinds dec 2025; lagen $2, $5 en $15 met verkooplicentie), en zijn modellen zijn gratis (https://www.patreon.com/BoxToBoard3D). De grote tafelspel-Patreons (Titan-Forge 22.864, StationForge 15.426 leden, GEZIEN) verkopen miniaturen, geen inserts.

**Het aanbod**

| Maker | Wat | Prijs | Cijfers | Laatste |
|---|---|---|---|---|
| [dppdppd, The Boardgame Insert Toolkit](https://github.com/dppdppd/The-Boardgame-Insert-Toolkit) | gratis OpenSCAD-generator voor inserts | gratis | 504 sterren (GEZIEN, GitHub-zoek-API) | push sep 2026 |
| [BoardGameMeta](https://makerworld.com) | inserts per spel (Duel for Middle-earth 4.418, Magical Athlete 4.176) | gratis | GEZIEN | nov 2025 |
| [Box To Board](https://www.patreon.com/BoxToBoard3D) | inserts, opslag en spelstukken | gratis, Patreon $2 tot $15 | 29 betalende leden (GEZIEN) | 2026 |

Grote betaalde spelers in STL zijn er niet; het geld in inserts zit in fysieke inserts (hout, schuim, geprint en verstuurd), en dat kunnen wij niet: geen printer, geen verzending.

**Waarom wij zouden winnen**
**Geen voordeel.** Een insert ontwerpen kan met code, maar dat kan iedereen al gratis met de Boardgame Insert Toolkit en met parametrische kaartdozen op MakerWorld (de parametrische Card Box staat op plek 2). Click Joints Pro doet hier niets (geen gewrichten). Click Cuts helpt bijna nooit: een insert wordt per vak ontworpen en past al op het bed. Daarbij moet een insert op de millimeter in een echte doos passen met gestoken kaarten; zonder de doos en zonder printer kunnen wij de maat niet nameten, en kopers kiezen op foto's van de gevulde doos. Dat drukt het cijfer extra.

**Hoe we de kopers bereiken**
Niet. Ons YouTube (±9.400 weergaven, GEZIEN in de opdracht) en onze winkels trekken Blender- en figuurmensen, geen bordspelers. Ons Printables-account kan gratis inserts zetten, maar de mediaan van een nieuw insertmodel uit 2026 is ±38 downloads (GEZIEN, boven), dus een paar honderd bezoekers per maand voor tien modellen (GOK). BoardGameGeek en de bordspel-subreddits zijn nieuwe plekken waar we niets hebben en waar posten via Thijs moet.

**Bouwtijd**
GOK 1 tot 2 dagen per spel (doos en kaartmaten opzoeken, vakken met een script, renderen). Binnen 2 weken kan een reeks van 5 tot 10, maar ongetest.

**Verwachte opbrengst eerste 3 maanden (GOK)**
- Laag: €0. Betaalde inserts op Printables halen gemiddeld 0,3 makes (26 over 88), dus 10 modellen à $8 leveren niets meetbaars op.
- Midden: ±€15. 10 betaalde modellen, 2 verkopen à $8 over 3 maanden (de beste betaalde insert heeft 4 makes in een half jaar).
- Hoog: ±€80. 10 gratis modellen halen samen 2.000 downloads (alleen als er één spel tussen zit dat net uitkomt en nog geen insert heeft), 0,5% gaat naar Gumroad en koopt een pakket van $8, plus 5 losse verkopen.

**Stopregel**
Al onderuit door drie feiten: betaald verkoopt niet (26 makes op 88 betaalde inserts), de bouwvoorsprong bestaat al gratis (BIT, parametrische kaartdozen), en de koper zit niet in onze kanalen. Opnieuw alleen bij nieuw bewijs dat STL-inserts wél betaald verkopen (bijvoorbeeld Cults3D-verkopen boven de 100 per model, wat ik nu niet kon meten), of als Thijs ooit een printer heeft en we per nieuw groot spel als eerste een geteste insert kunnen tonen.

**Wat wel bruikbaar is**
- Snelheid is de enige hefboom in deze markt: de bovenste inserts horen bij spellen die net uit waren (Duel for Middle-earth, Magical Athlete, SETI). Wie op de dag van uitkomst een passende insert heeft, pakt de downloads. Dat vraagt een printer en de doos; wij hebben geen van beide.
- Deck boxes voor kaartspellen (MTG, Pokémon) zijn op MakerWorld groter dan inserts (490.574 tegen 272.523 downloads), maar ook gratis; voor ons hetzelfde oordeel.

Bronnen: Printables-API `api.printables.com/graphql/` (`searchPrints2`, gratis en `paid:paid`), MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Patreon `patreon.com/api/search` en `patreon.com/api/campaigns?filter[vanity]=BoxToBoard3D`, Gumroad `gumroad.com/products/search`, GitHub `api.github.com/search/repositories?q=board+game+insert`. Alles met curl gelezen op 1 dec 2026.

---

## Kans 21: uitbreidingen voor Dummy 13 (harnassen, hoofden, handen, wapens en standaards die op het gratis skelet van Lucky 13 Toys klikken) als STL, gratis op Printables met een betaald pakket of een Patreon met verkooplicentie ernaast (di 1 dec, run ±12:53 NL)

**Cijfer: 2 van 10.** Nee. Het idee: Dummy 13 is het grootste figuuronderwerp in 3D-printen (332.177 downloads op Printables, bouwfilmpje 1,86 mln weergaven, zie `platformen/ideeen/afkijken-2-2026-11-21/B-print-publiek.md`) en de licentie (CC-BY, "Yes, you can sell it") laat toe dat anderen er onderdelen voor verkopen. Wij zouden harnassen en hoofden maken die op dat skelet passen. De meting zegt: er is een enorme stroom uitbreidingen, maar vrijwel alles is gratis, de golf zakt hard in, en de enige maker die er een betaalde Patreon omheen bouwde heeft na 7 maanden 4 betalende leden.

Waarom deze kans: Dummy 13 kwam in kans 15, het plan tot half december en `route-b.md` steeds terug als "grootste figuuronderwerp", maar nooit als markt voor losse onderdelen. Niet eerder onderzocht: grep op "dummy 13" in `onderzoek/zoeker/` en `onderzoek/verkenner/` gaf alleen de Dummy 13-remix in kans 15 en de r/Dummy13-regel (280 leden).

### Hoe gemeten (GEZIEN, di 1 dec ±12:55 tot 13:15 NL)
- MakerWorld-zoek-API met 8 zoektermen (dummy 13, dummy13, dummy 13 armor, head, accessories, hands, weapon, kit), alle treffers: 2.122 unieke modellen, waarvan 1.842 met Dummy 13 in de naam. Lijst: `onderzoek/zoeker/data/dummy13-makerworld-2026-12-01.tsv`.
- Printables-API (`searchPrints2`, gratis en betaald) met 8 zoektermen: 1.831 modellen, waarvan 1.695 gratis met "dummy" in de naam en 4 betaalde. Lijst: `dummy13-printables-2026-12-01.tsv`.
- Thangs (200 treffers), Gumroad (3 zoektermen) en Patreon-zoeken (3 zoektermen, plus campagne en lagen via de API).
- Cults3D gaf 403, Etsy niet gemeten (gaf eerder 403). Daar kan betaalde verkoop zitten die ik mis.

### De vraag
- **Groot, maar gratis (GEZIEN):** MakerWorld 1.842 Dummy 13-modellen samen 2.147.882 downloads; Printables 1.695 gratis samen 2.119.748. De gewilde soorten op MakerWorld: wapens 339 modellen samen 299.954 downloads, standaards 32 modellen samen 117.555 (mediaan 888, de hoogste per model), harnassen 126 samen 104.530 (mediaan 325), hoofden 252 samen 80.733 (mediaan 79), handen 100 samen 56.546.
- **De golf zakt (GEZIEN, MakerWorld, mediaan downloads per maand van uitbrengen):** jun 2025 324, jan 2026 206, mrt 143, apr 67, jun 63, aug 58,5, okt 31, nov 12. Er komen nog steeds 45 tot 66 nieuwe modellen per maand bij, dus meer aanbod op minder aandacht. Per jaar: 2024 mediaan 521,5 (504 modellen), 2025 275 (738), 2026 73 (595). Printables idem: 2024 494, 2025 229, 2026 89. Jonge modellen hebben minder tijd gehad, maar modellen van apr tot jul 2026 staan na 4 tot 7 maanden op 63 tot 74, tegen 324 voor jun 2025.
- **Betaald bijna niets (GEZIEN):** Printables heeft 4 betaalde treffers, alle van makers zelf en geen enkel onderdeel van een derde met makes: soozafone "Dummy 13 design files" $3,50 met 9 makes, Wild 13 (Henriticcus) $5 met 0 makes. Gumroad: geen enkel printbaar Dummy 13-bestand (alleen een gratis VRChat-avatar). Thangs: 47 modellen met Dummy 13 in de naam samen 3.943 downloads, geen betaalde.
- **De enige betaalde Patreon eromheen (GEZIEN):** [V3.6 ARMORY](https://www.patreon.com/V36ARMORY), "Original experimental mech gear for Dummy13 fans", sinds 19 apr 2026, 15 posts, lagen $5, $10 en een "Armory Commercial License" à $15. Stand: 127 leden, waarvan **4 betalend**. En dat terwijl zijn gratis harnassen op MakerWorld goed lopen (V-ARM-003 Armor (BULL) 5.991 downloads, V-ARM-009 Undead Samurai 2.671).
- **Een vijfde van de harnassen is merkwerk (GEZIEN):** van 132 harnas- en pakmodellen zijn er 22 duidelijk van een merk (Stormtrooper, Clone Trooper, Spider-Man, Deadpool) met samen 35.954 downloads; de bestverkochte "skins" (Dummy13 X StormTrooper 36.385) mogen wij niet maken en verkopen.

### Het aanbod (de 3 sterkste)
| Maker | Wat | Prijs | Cijfers | Laatste |
|---|---|---|---|---|
| [soozafone / Lucky 13 Toys](https://www.printables.com/model/981111) | Dummy 13 zelf plus accessories starter pack, standaard, vrouwelijk lijf, nu Carbon 13 en Mini Mechs | gratis; ontwerpbestanden $3,50 | v1.0 334.735 downloads en 3.099 makes op Printables; accessories starter pack 41.255; op MakerWorld v1.0 147.795 (GEZIEN) | Mini Mech #1 op 21 nov 2026 |
| [MyStoopidStuff](https://makerworld.com/en/models/201694) | Dummy 13 Weapons Pack 2.0 | gratis | 27.145 downloads op MakerWorld, 34.482 op Printables (GEZIEN) | feb 2026 |
| [V3.6 ARMORY](https://makerworld.com/en/models/1079637) | eigen mech-harnassen voor Dummy 13 | gratis op MakerWorld, Patreon $5 tot $15 | V-ARM-003 5.991 downloads; Patreon 4 betalend van 127 (GEZIEN) | jan 2026 op MakerWorld |
Daarnaast de kit-card-makers (Vasichkin 119.989 downloads, The3dprintlab 38.420) en de Locking Stand van Shadymilkman (31.606). Grote spelers zijn er dus: de bedenker zelf geeft zijn uitbreidingen gratis weg, en de gemeenschap vult elk gat binnen weken, gratis.

### Waarom wij zouden winnen
**Geen voordeel.** Een harnas of hoofd dat op het skelet klikt, heeft geen nieuwe gewrichten nodig; de gewrichten zijn van Dummy 13 zelf. Click Joints Pro doet hier dus niets, en Click Cuts ook niet (de delen zijn klein). Wat bij de toppers telt, is een sterk eigen ontwerp plus printfoto's en makes (V-ARM, de standaards). Die foto's hebben wij niet: we printen niet zelf, en een harnas waarvan niemand weet of het echt om het skelet klemt, koopt niemand. Lager cijfer om die reden.

### Hoe we de kopers bereiken
- De kopers zitten op MakerWorld en Printables (GEZIEN, zie de aantallen) en kijken bouwfilmpjes op YouTube. Ons Printables-account: level 1, 0 volgers, 3 modellen (GEZIEN, kans 14). MakerWorld: geen account, dus buiten de opdracht. YouTube ±9.400 weergaven in totaal (GEZIEN, bord). r/Dummy13 heeft 280 leden (DERDEN, `B-print-publiek.md`), en Reddit kan alleen via Thijs.
- GOK: een gratis harnas van ons op Printables haalt de 2026-mediaan (89 downloads) of minder, want nieuwe modellen staan nu op 12 tot 31 in hun eerste maanden; een betaald pakket ernaast verkoopt 0 tot 2 keer (zoals 9 makes voor de ontwerpbestanden van de bedenker zelf, met 24.875 volgers).

### Bouwtijd
GOK 3 tot 5 dagen voor een eigen harnaspakket (passen op de maten van het gratis skelet, renders, keuring); kan binnen 2 weken, maar zonder testprint weet niemand of het klemt.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals Wild 13: $5, 0 makes in 20 maanden).
- Midden: $10 (gratis harnas op Printables, 100 downloads; betaald pakket à $5, 2 verkopen).
- Hoog: $60 (een gratis harnas slaat aan als V-ARM-003, 6.000 downloads, en 1 op 1.500 wordt betalend lid à $5 per maand = 4 leden × 3 maanden). Rekensom van de kans daarop: dat is precies wat V3.6 ARMORY met printfoto's haalde; zonder foto en zonder volgers GOK onder 3%.

### Stopregel
Onderuit door drie feiten: de bedenker geeft zijn eigen uitbreidingen gratis, de enige Patreon met uitbreidingen heeft 4 betalende leden, en de mediaan van nieuwe modellen zakte van 324 naar 12 downloads in anderhalf jaar. Opnieuw alleen als Lucky 13 Toys een nieuw skelet uitbrengt dat een tweede golf geeft (Carbon 13 of Mini Mech boven 50.000 downloads op Printables, GEZIEN) én er een testprint is (`commercie/blender-click-joints/echte-print-2026-11-20.md`).

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de etalage van Pro:** standaards zijn de best scorende soort per model (mediaan 888 downloads, Locking Stand 31.606). Als iemand ooit een gratis model van ons op Printables wil zetten om volgers te krijgen, is een standaard die voor veel figuren past de minst riskante: geen gewricht dat moet klikken, dus ook zonder testprint verdedigbaar. Dat is een etalage-idee, geen product.
- De kopersgroep van Dummy 13 is wel precies de groep die "Dummy 13-style joints on your own character" (de Short-hoek uit `route-b.md`) zou moeten zien; de cijfers hier steunen die hoek, maar de golf zakt, dus liever snel dan later.

Bronnen: MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Printables-API `api.printables.com/graphql/` (`searchPrints2`, gratis en `paid:paid`), Gumroad `gumroad.com/products/search`, Thangs `thangs.com/api/models/v3/search-by-text`, Patreon `patreon.com/api/search`, `patreon.com/api/campaigns?filter[vanity]=V36ARMORY` en `patreon.com/api/campaigns/15767701?include=rewards`; [Dummy 13 v1.0](https://www.printables.com/model/981111), [Locking Stand](https://makerworld.com/en/models/696582), [V-ARM-003](https://makerworld.com/en/models/1079637), [Dummy13 X StormTrooper](https://makerworld.com/en/models/945841); alles met curl, di 1 dec ±12:55 tot 13:15 NL. Cults3D gaf 403, Etsy niet gemeten.

---

## Kans 20: beweegbare draagbare onderdelen voor cosplay (vingerklauwen en vingerverlengers, gelede staarten, vleugelframes, gelede handschoenen en harnasdelen) als STL, met de gewrichten tussen de segmenten uit Click Joints Pro (di 1 dec, run ±11:53 NL)

**Cijfer: 2 van 10.** Nee. Het idee: kans 7 keek naar grote draagbare prints die je moet snijden (helmen, koppen); dit kijkt naar het andere draagbare stuk, de delen die moeten **bewegen** aan je lijf (klauwen op je vingers, een staart die zwaait, vleugels die uitklappen). Daar zitten veel gewrichten tussen segmenten, en dat is precies wat Click Joints Pro maakt. De meting zegt: gratis is er een redelijke vraag naar vingerklauwen, maar staarten, vleugels en harnasdelen zijn klein, en betaald verkoopt bijna niets (Printables 19 betaalde modellen, samen 1 make). Wat het meest gedownload wordt is eenvoudig: een klauw met één scharnier per vingerkootje, gratis en in één keer geprint. Daar heeft niemand Pro voor nodig.

Waarom deze kans: in de bijvangst van kans 7 stond dat de Iron Man-helm met 6.101 downloads "Articulated, Wearable" heet, waar snijden en scharnieren samenkomen. Niet eerder onderzocht: grep op gauntlet, staart, tail, klauw, claw en vleugel in `onderzoek/zoeker/` en `onderzoek/verkenner/onderzocht.md` gaf alleen losse treffers in andere kansen.

### Hoe gemeten (GEZIEN, di 1 dec ±11:55 tot 12:05 NL)
- MakerWorld-zoek-API met 13 zoektermen (articulated finger, finger armor, finger claws, claw gauntlet, articulated tail, cosplay tail, wearable tail, articulated wings, cosplay wings, articulated armor en meer), eerste 300 per term: 3.062 unieke modellen, waarvan 309 met een draagbaar of beweegbaar woord én klauw, staart, vleugel of harnas in de naam. Daarvan 86 met een draagwoord (wear, cosplay, costume, glove, gauntlet, claw). Lijst: `onderzoek/zoeker/data/draagbaar-beweegbaar-makerworld-2026-12-01.tsv`.
- Printables-API (`searchPrints2`, gratis en betaald) met 14 zoektermen: 106 gratis en 19 betaalde modellen (Printables zoekt strenger dan MakerWorld). Lijst: `draagbaar-beweegbaar-printables-2026-12-01.tsv`, script `draagbaar-printables-script.py`.
- Gumroad-zoek-API met 8 zoektermen, Thangs-zoek-API met 8 zoektermen (1.053 modellen, 71 relevant).
- Etsy, Cults3D en Reddit niet gemeten (gaven eerder 403, zie kans 1 en 7). Cosplayers kopen veel op Etsy (GOK), dus dat deel van de vraag mis ik.

### De vraag
- **Vingerklauwen gratis gewild, de rest klein (GEZIEN, MakerWorld):** 57 draagbare klauw- en vingermodellen, de top 10 samen 46.447 downloads. Bovenaan Demon Stiletto Nails (squishy.dango, okt 2025) 8.640 downloads en 7.034 prints, Cosplay claws / nails (TomCruiseJesus, feb 2025) 7.829, Wearable Articulated Finger Extension (ShugyoPrint, jul 2026) 5.246 en 4.822 prints, Simple Handy Claws for Cosplay 2.950, Wearable Wolverine Claws 2.634, Articulated Finger Claw (Larry Thrinter 2, okt 2026) 1.744. Uit 2026: 43 modellen, mediaan 12 downloads.
- **Staarten:** 6 draagbare, samen 675 downloads, beste "disassembly drone cosplay tail" 423 (GEZIEN). Gelede staarten bestaan wel veel, maar als speelgoed (flexi-aap, vos), niet om te dragen.
- **Vleugels:** 14 draagbare, samen 3.846, beste Cosplay Wings Framework 2 (bzioo) 1.790 (GEZIEN).
- **Harnasdelen:** 9 draagbare, samen 4.024, beste Veteran Guardsman Chest Armor 1.913 en Flexible Exoskeleton Hand 955 (GEZIEN). Uit 2026 mediaan 94,5, maar van 6 modellen.
- **Printables gratis (GEZIEN):** Iron Man Helmet Articulated Wearable 6.102 downloads, Articulated Finger Extensions (Dragonator, jan 2024) 4.840 en 2.508 likes, Penumbra Finger Claw 2.546, MiraForma Articulated Wearable Easter Bunny Ears 1.875, Tioh Fursuit finger claw 1.824.
- **Betaald bijna niets (GEZIEN):** Printables 19 betaalde modellen in deze termen, samen 1 make (Propsmaker Articulated Scalemail Shoulder Armor, $10). Finger Claw van DarkPrinc $10, 30 likes, 0 makes; Propsmaker Articulated Bone Tail en Segmented Tail $10, 0 makes. Thangs: 60 betaalde of ledenmodellen, samen 2.131 downloads, beste die je draagt Articulated Monster Claws (littletup) 325 in ruim 2 jaar. Gumroad: geen enkel printbaar klauw-, staart- of vleugelbestand met een beoordeling; de treffers zijn VRChat-avatars en naaipatronen.

### Het aanbod (de 3 sterkste)
| Maker | Wat | Prijs | Cijfers | Laatste |
|---|---|---|---|---|
| [squishy.dango](https://makerworld.com/en/models/1912813) | Demon Stiletto Nails, klauwnagels | gratis (MakerWorld, Standard Digital File License) | 8.640 downloads, 7.034 prints (GEZIEN) | okt 2025 |
| [ShugyoPrint](https://makerworld.com/en/models/3078151) | Wearable Articulated Finger Extension | gratis (Exclusive, punten) | 5.246 downloads, 4.822 prints in 4 mnd (GEZIEN) | jul 2026 |
| [Dragonator](https://www.printables.com/model/45240) | Articulated Finger Extensions | gratis | 4.840 downloads, 14 makes, 2.508 likes (GEZIEN) | jan 2024 |
Grote betaalde spelers zijn er niet; de prijs staat op nul. Bijna allemaal met foto's of filmpjes van een echte print aan een hand.

### Waarom wij zouden winnen
**Geen voordeel.** De gewilde modellen hebben 2 of 3 simpele scharnieren per vinger, in één keer geprint; dat maakt elke ontwerper zonder Pro. Waar Pro wel helpt (veel segmenten in een staart of vleugel), is de vraag klein (staart 675 en vleugel 3.846 downloads samen). En of een klauw goed om je vinger past en soepel buigt, zie je alleen aan een echte print op een hand. Die hebben wij niet: lager cijfer om die reden.

### Hoe we de kopers bereiken
- Cosplayers zitten op Instagram, TikTok, Reddit (r/cosplayprops) en conventies (GOK). Wij hebben YouTube ±9.400 weergaven in totaal (GEZIEN, bord), Printables 3 modellen met 0 tot 1 download per model (GEZIEN, kans 6), Gumroad zonder Discover tot $100 omzet. TikTok staat weer aan via de Maker van Roep, maar een klauwfilmpje zonder echte print kan niet.
- GOK: een gratis klauw van ons op Printables haalt de 2026-mediaan van MakerWorld (12 downloads) tot een paar honderd; 1% klikt door naar Pro = 0 tot 2 kopers.

### Bouwtijd
GOK 3 tot 5 dagen voor een klauw of staart (segmenten modelleren, gewrichten met Pro, renders, keuring), 1 tot 2 weken voor een vleugelframe. Kan binnen 2 weken, maar ongetest op pasvorm en speling.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals 18 van 19 betaalde modellen op Printables).
- Midden: $20 (gratis klauw op Printables als etalage, 300 downloads × 0,5% naar Pro à $19 = 1 tot 2 verkopen; een betaalde staart à $8 met 0 tot 1 verkoop).
- Hoog: $150 (een gratis klauw slaat aan als de Finger Extension van ShugyoPrint, 5.000 downloads × 0,15% = 8 kopers van Pro à $19). Rekensom kans daarop: 3 van 57 klauwmodellen haalden 5.000+, en alle drie met printfoto; zonder foto GOK onder 2%.

### Stopregel
Onderuit door drie feiten: betaald verkoopt niet (1 make op 19 betaalde modellen), het gewilde deel (klauwen) vraagt geen Pro, en het verkoopt op een echte print aan een hand. Opnieuw alleen als er een testprint komt (besluit Thijs, `commercie/blender-click-joints/echte-print-2026-11-20.md`) én Etsy of Cults3D meetbaar wordt met merkvrije gelede staarten of vleugels boven 100 verkopen per winkel (DERDEN met link).

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de etalage van Pro:** "Wearable Articulated Finger Extension" haalde 5.246 downloads en 4.822 prints in 4 maanden. Een gelede vinger is het kleinste beweegbare ding dat mensen echt printen. Als gratis voorbeeld van wat Pro maakt (naast het testblok) is dat klein, snel te maken en gewild; zonder printfoto blijft het wel een gok.
- Printables zoekt veel strenger dan MakerWorld (bijvoorbeeld "articulated tail" 33 treffers tegen 1.711): wie op Printables meet, moet meer zoektermen gebruiken.

Bronnen: MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Printables-API `api.printables.com/graphql/` (`searchPrints2`, gratis en `paid:paid`), Gumroad `gumroad.com/products/search`, Thangs `thangs.com/api/models/v3/search-by-text`; alles met curl, di 1 dec ±11:55 tot 12:05 NL. Voorbeelden: [Finger Claw DarkPrinc](https://www.printables.com/model/951015), [Articulated Bone Tail](https://www.printables.com/model/1331135), [Cosplay Wings Framework 2](https://makerworld.com/en/models/1758694). Etsy, Cults3D en Reddit niet gemeten (gaven eerder 403).

---

## Kans 19: een betaalde cursus "beweegbare printfiguren ontwerpen in Blender" (videoreeks plus oefenbestanden, los of gebundeld met Click Joints Pro), verkocht in onze Superhive- en Gumroad-winkel en gevoed vanuit ons YouTube-kanaal (di 1 dec, run ±10:53 NL)

**Cijfer: 2 van 10.** Nee. Aanleiding: elke figuurkans tot nu toe (1, 9, 10, 15, 17) strandde op "wij hebben geen printer en geen printfoto's". Een cursus verkoopt kennis, geen print, en bouwt op wat we al hebben: Click Joints Pro, Click Cuts, onze winkels op Superhive en Gumroad, en het YouTube-kanaal (±9.400 weergaven, GEZIEN in de opdracht). Nagekeken: grep op cursus, course en tutorial in `onderzoek/verkenner/onderzocht.md`, `onderzoek/verkenner/kansen/` en beide kansbestanden: alleen een Kahoot-cursus (ander onderwerp) en losse vermeldingen, nooit onderzocht. De meting zegt: leren printen met Blender is enorm populair, maar gratis op YouTube; betaalde printcursussen verkopen bijna niets, ook niet van de grootste Blender-school.

### Hoe gemeten (GEZIEN, di 1 dec ±10:55 tot 11:05 NL)
- Superhive: alle 726 producten in de categorie Training, elke productpagina gelezen (verkoopklasse, prijs, beoordelingen, datum): `onderzoek/zoeker/data/superhive-training-2026-12-01.jsonl`, script `superhive-training-script.py` plus deel 1 van `superhive-categorie-script.py`. Daarna gefilterd op 3d print, printable, printing, miniature, figurine, resin, articulated, toy, stl en tabletop in titel of beschrijving (13 treffers).
- Gumroad: `gumroad.com/products/search` met 4 zoekzinnen ("blender 3d printing course", "3d printing blender", "print in place course", "articulated figure blender").
- YouTube: zoekpagina (ytInitialData) voor "blender 3d printing course" en "blender articulated figure 3d print". Videopagina's zelf gaven een lege pagina (417 bytes); niet omzeild.
- Udemy (zoekpagina en API) gaf 403 (Cloudflare, GEZIEN, curl); niet omzeild. Udemy is bovendien een nieuw account van Thijs, dus buiten de opdracht.

### De vraag
- **Leren is populair, maar gratis.** YouTube, "blender 3d printing course": Learn Blender for 3D Printing (3D Printer Academy) 1.060.838 weergaven in 4 jaar, How to Design for 3D Printing in Blender (ZeroDotCMD) 290.334, Blender Design Basics for 3D Printing (Kevandram) 175.893, 3DJake 117.868 (GEZIEN). Voor beweegbare figuren: Articulated Dragon 3d print // Blender tutorial (P1lotz) 143.870, How to Make Your Own Flexi STL Files (Nikko Industries, gratis FlexiMaker) 39.381, Blender from Scratch for Action Figures (Skillful Toys) 11.584 in 3 maanden (GEZIEN).
- **Betaald op Superhive verkoopt het niet.** Van de 726 trainingsproducten haalt de top wel geld (Hard Surface Modeling 8.800+, Cinematic Lighting 4.000+, Mechanical Rigging van demnikoart 400+ in een jaar), maar de printcursussen staan onderaan (GEZIEN):
  - Make It: 3D Printing With Blender and a Prusa Printer (CG Cookie, $34,99): 20+ in ruim 2 jaar, 1 beoordeling. CG Cookie is de grootste Blender-school op Superhive (Core Fundamentals 400+ in 5 maanden).
  - Create and 3D Print Your First Character in Blender (threedee, $49): onder 10 in bijna 2 jaar, 0 beoordelingen. Dit is precies ons idee.
  - Blender 2.79 3D Printing (yojigraphics, $40): 10+ in 8 jaar. Blender 2.8 for 3D Printing Workflow (printthatthing, $20): onder 10 in 6 jaar. Printlab van CG Cookie is gratis en heeft geen verkoopcijfer.
  - Mediaan van de hele categorie: 10+; 281 van 726 (39%) tonen geen verkoopcijfer, dus onder 10 (GEZIEN).
- **Op Gumroad hetzelfde beeld.** Sculpting Miniatures for 3D Printing in ZBrush (Dan Kelly, $29) 3 beoordelingen; Blender 4.2: Precise Modeling for Architecture, Engineering, and 3D Printing ($59) 2 beoordelingen (GEZIEN). Wat in deze zoekvragen wel verkoopt, zijn add-ons: CatPin (splitsen voor print, $21) 88 beoordelingen, Precision Bolts ($8) 37 (GEZIEN).
- Forumvragen met datum heb ik niet gezocht; Reddit is niet bereikbaar zonder Thijs.

### Het aanbod (de 3 sterkste)
1. **Gratis YouTube** (3D Printer Academy, ZeroDotCMD, Kevandram): miljoenen weergaven, gratis, nieuwste ZeroDotCMD 11 maanden oud (GEZIEN). Dit is de echte concurrent: de koper leert het gratis.
2. **Make It van CG Cookie** op Superhive: $34,99, 20+ in ruim 2 jaar, groot merk en abonnees (GEZIEN).
3. **Nikko Industries FleXiMaker-tutorial**: gratis uitleg plus gratis gereedschap, 39.381 weergaven (GEZIEN). Voor flexi's is er ook PrintPal en Bambu Flexi Toy Maker (kans 16).
Grote spelers zijn er niet in betaald, omdat er geen betaalde markt is; de grote spelers geven het weg.

### Waarom wij zouden winnen
Geen voordeel. Wij weten hoe je met code een figuur in delen knipt, maar een cursus verkoopt op een docent met gezicht en publiek en op getoonde prints, en wij hebben geen printer (dus geen eindresultaat in de hand om te laten zien). Click Joints Pro doet het knippen al voor de koper; een cursus die uitlegt wat de add-on automatisch doet, concurreert met ons eigen product.

### Hoe we de kopers bereiken
YouTube-kanaal ±9.400 weergaven in totaal (GEZIEN, opdracht). Als 1% van een paar duizend kijkers per maand doorklikt en 2% daarvan koopt: 0 tot 1 koper per maand (GOK). Superhive en Gumroad brengen zelf bijna niemand bij een nieuw product (Lars verhaal 16: Gumroad pas vanaf ±11 verkopen, DERDEN in `onderzoek/strategie/koers.md`).

### Bouwtijd
GOK 2 weken voor 1,5 tot 2 uur video met stem, schermopnames en oefenbestanden. Kan binnen 2 weken, maar zonder printfoto's en zonder gezicht wordt het een zwakke cursus. Valt bovendien onder regel 5: geen AI-stem of AI-persoon, dus de stem moet echt zijn.

### Verwachte opbrengst in de eerste 3 maanden (GOK)
- Laag: 0 verkopen = € 0 (zoals threedee met hetzelfde idee).
- Midden: 5 verkopen × $30 min ±20% winkelaandeel = ±$120.
- Hoog: 20 verkopen × $30 × 0,8 = ±$480 (CG Cookie-niveau van een jaar, in 3 maanden).

### Stopregel
Wat dit onderuit haalt is al gemeten: de enige cursus met precies dit onderwerp (threedee, $49) verkocht onder 10 in bijna 2 jaar, en CG Cookie haalt met zijn merk 20+. Opnieuw bekijken alleen als (a) een video op ons kanaal over beweegbare figuren boven 20.000 weergaven komt en in de reacties om een volledige uitleg wordt gevraagd, of (b) een betaalde cursus over beweegbare printfiguren op Superhive of Gumroad aantoonbaar 100+ verkoopt (DERDEN of GEZIEN met link).

### Bijvangst
- **Concurrent voor de lat van Pro en Click Cuts:** CatPin (AlexSokol, $21, 88 beoordelingen op Gumroad, 4,8) splitst modellen voor print met pennen (GEZIEN). Staat al in de lat van Click Cuts en Pro.
- **YouTube-titels die werken** voor een Short of video van Pro: "Turn ANY 3D Model Into an ACTION FIGURE" (Nunn Breakable, 872 in 1 maand, over een Auto Joints-add-on) en "How to Make Your Own Flexi STL Files" (39.381). Dat laat zien dat "eigen figuur beweegbaar maken" als uitlegvideo aanslaat, gratis, als etalage voor de add-on in plaats van als cursus. Dat past bij de Regisseur, niet bij een nieuwe lijn.

### Bronnen
[Superhive Training](https://superhivemarket.com/categories/training), [Make It: 3D Printing With Blender and a Prusa Printer](https://superhivemarket.com/products/make-it--3d-printing-with-blender-and-a-prusa-printer), [Create and 3D Print Your First Character in Blender](https://superhivemarket.com/products/create-and-3d-print-your-first-character-in-blender), zoekopdracht `superhivemarket.com/search?search[q]=3d+printing+course`, Gumroad `gumroad.com/products/search?query=blender%203d%20printing%20course`, YouTube `youtube.com/results?search_query=blender+3d+printing+course` (alles met curl, di 1 dec ±10:55 tot 11:05 NL). Udemy gaf 403, niet omzeild.

---

## Kans 18: book nooks (kijkdoosjes die tussen de boeken op de plank staan: steegje, klokkentoren, gotisch raam) als STL, opgebouwd met Blender-scripts en in bedpassende delen gesneden met Click Cuts, gratis op Printables met een betaald pakket of commerciële licentie ernaast (di 1 dec, run ±09:53 NL)

**Cijfer: 3 van 10.** Nee, maar de beste van de figuurloze printkansen tot nu toe. Aanleiding: in de lijst van alle betaalde Printables-modellen op makes (bijvangst kans 12) staat op plek 5 een book nook, "Flying Dragon Book Nook" van 3Demon, $3,50, 63 makes en 3.170 likes (GEZIEN). Een book nook is geen figuur maar architectuur (muren, ramen, trappen, bakstenen), en dat kun je met code in Blender opbouwen, anders dan een figuur die een mens moet boetseren (het struikelblok van kans 1, 9, 10, 15 en 17). Nagekeken: grep op book nook, booknook en boekenplank in `onderzoek/` en `organisatie/`: alleen treffers in onze eigen datatabellen, nooit onderzocht. De meting zegt: de vraag is echt en groeit, er wordt voor betaald (Patreon met commerciële licentie), maar het verkoopt op foto's met lampjes erin, en die hebben wij niet.

### Hoe gemeten (GEZIEN, di 1 dec ±09:55 tot 10:20 NL)
- Printables-API (`searchPrints2`, gratis en betaald), 5 termen, alleen "nook" in de titel: `onderzoek/zoeker/data/booknook-printables-2026-12-01.tsv`, script `booknook-printables-script.py`.
- MakerWorld zoek-API, 4 termen, eerste 300 per term, alleen "nook" in de titel: `booknook-makerworld-2026-12-01.tsv`, script `booknook-makerworld-script.py`.
- Gumroad en Thangs: `booknook-gumroad-thangs-2026-12-01.tsv`. Patreon zoek- en campagne-API: `patreon-booknook-2026-12-01.tsv`.
- Cults3D, Etsy en MyMiniFactory gaven 403 (GEZIEN, curl); niet omzeild. Juist op Etsy en Cults3D zit volgens de Patreon-makers de verkoop (zij verkopen licenties aan mensen die book nooks printen en op Etsy verkopen), dus dat deel van de vraag meet ik niet.

### De vraag
- **MakerWorld:** 458 book nooks, samen 323.047 downloads, mediaan 153 (GEZIEN). Nieuwe modellen uit 2026: 311 stuks, mediaan 108 downloads (GEZIEN). Dat is 2 tot 4 keer de mediaan van nieuwe figuren in kans 17 (25 tot 57). Aantal per jaar in de steekproef: 37 (2024), 110 (2025), 311 (2026) (GEZIEN; deels vertekend omdat de zoekfunctie nieuw voorrang geeft).
- **Merk tegen vrij:** 84 modellen met een film- of boekmerk (Harry Potter, Lord of the Rings, Star Wars) halen samen 146.380 downloads, mediaan 519; 374 zonder merk samen 176.667, mediaan 125 (GEZIEN). Merken trekken meer, maar anders dan bij figuren doen vrije gebouwen het ook goed: Gotisch raam 3.481, Steampunk klokkenkamer 3.169, Victoriaanse klokkentoren 3.089, Fantasy Castle 4.110, Retro radio 5.548 (GEZIEN). Dat zijn precies de onderwerpen die je met code kunt opbouwen.
- **Printables:** 93 gratis book nooks met "nook" in de titel, samen 19.433 downloads, mediaan 67; uit 2026 44 stuks, mediaan 27,5 (GEZIEN). Betaald: 10, waarvan alleen Flying Dragon (63 makes) makes heeft; 3Demon heeft er nog 6 voor $3,50 met 0 makes (Witcher, One Piece, Moria) (GEZIEN). Printables is voor dit onderwerp dus klein; MakerWorld en Etsy zijn de markt.
- **Patreon (betaald, het sterkste bewijs):**
  - TREDDIGINEER, "Book Nook - Wall Mount STL Models and Commercial Licensing": 2.053 leden, waarvan 232 betaald, sinds okt 2024; niveaus €1, €5 (commerciële licentie) en €10 (GEZIEN, Patreon-API). Bij gemiddeld €5: ±€1.160 per maand (GOK).
  - Black Cat Lab, "Dark romance 3D printables booknooks, bookmarks, decor": 542 leden, waarvan 107 betaald, pas sinds 25 mrt 2026; één betaald niveau van $19,99 met commerciële licentie (GEZIEN). 107 × $19,99 = ±$2.140 per maand na 8 maanden (rekensom op GEZIEN, zonder kortingen en jaarleden).
  - Kleinere: Book Nook Prints 52 leden waarvan 10 betaald (sinds jun 2026, $7), MisfitNook3d 38, Deland Craven 52 (GEZIEN).
- **Gumroad:** één book nook met beoordelingen (WispyWoo, $40, 16 beoordelingen, inhoud niet te lezen); Julles verkoopt horror-nooks voor $70 tot $100 met 0 of 1 beoordeling (GEZIEN). Gumroad is geen markt hiervoor.

### Het aanbod (de 3 sterkste)
1. **Treddigineer** (MakerWorld gratis plus Patreon): minstens 10 book nooks boven 2.700 downloads (Frankenstein 6.623, Sauron 7.879, Star Wars 8.901), 232 betaalde leden (GEZIEN). Veel merken, wat wij niet mogen.
2. **Nooks4Books** (MakerWorld, gratis): Hogwarts Book Nook 22.609 downloads en 6.310 prints, het grootste model in de meting (feb 2025) (GEZIEN). Merk.
3. **Black Cat Lab** (Patreon, sinds mrt 2026): de snelste nieuwkomer, 107 betaalden à $19,99 in 8 maanden met een eigen hoek (dark romance, voor lezers van romantasy) en een commerciële licentie voor Etsy-verkopers (GEZIEN). Laat zien dat een nieuwe maker met een duidelijke smaak er in 2026 nog in kan.

Geen enkele grote speler die alles heeft; wel een gratis laag op MakerWorld en betaalde licenties op Patreon.

### Waarom wij zouden winnen
Eén half voordeel: **architectuur met code.** Een book nook bestaat uit muren, ramen, trappen, dakpannen en bakstenen, en die kunnen wij met Blender-scripts in varianten opbouwen (een steegje in 5 stijlen, elke maat boekenplank), sneller dan makers die alles met de hand modelleren. Click Cuts snijdt de doos daarna in delen met pennen die op een klein bed passen, wat bij book nooks (vaak 25 cm hoog) echt nodig is. Maar het is half, om drie redenen:
- Book nooks verkopen op sfeer en foto's met lampjes erin. Wij hebben geen printer en geen printfoto's (GEZIEN, opdracht). Renders helpen, maar de topmodellen hebben duizenden prints met foto's van kopers.
- Smaak (een verhaal, licht, kleine details) is het werk; of onze scripts iets maken wat naast Treddigineer kan staan, is niet getest (GOK).
- De betalende kopers zijn Etsy-verkopers die een licentie willen; die bereiken wij niet (zie hieronder).

### Hoe we de kopers bereiken
- Printables: level 1, 0 volgers, 3 modellen (GEZIEN 1 dec, kans 14); voor book nooks is Printables bovendien klein (mediaan 2026: 27,5). MakerWorld: geen account, dus een nieuw account van Thijs; dat valt buiten de opdracht.
- YouTube ±9.400 weergaven in totaal, Blender-publiek, geen lezers of Etsy-verkopers. Marketing ligt stil (`marketing/STOP`).
- GOK: 5 gratis book nooks op Printables halen samen 150 tot 500 downloads in 3 maanden; met 1% naar een betaald pakket of Patreon is dat 1 tot 5 kopers.

### Bouwtijd (GOK)
Een script dat een steegje of toren in stijlen opbouwt, plus de eerste 3 book nooks met renders en LED-uitsparing: 1 tot 2 weken. Kan net binnen 2 weken, maar zonder printproef weten we niet of de delen passen en of het lampje erin past.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals 3Demon: 6 betaalde book nooks op Printables met 0 makes).
- Midden: ±$60 (15 verkopen à $3,50 op Printables, of 3 Patreon-leden à $7 gedurende 3 maanden).
- Hoog: ±$600 (10 leden à $19,99 gedurende 3 maanden, zoals Black Cat Lab in maand 1 tot 2 haalde; vraagt een eigen hoek en een kanaal naar Etsy-verkopers dat we niet hebben).

### Stopregel
Dood als een proef van 1 script-book nook gratis op Printables in 4 weken onder 50 downloads blijft, of als een blinde test (regel 9) het render niet op plek 2 zet tussen Treddigineer, Gothic Window en Steampunk Clock Room. Ook dood zolang er geen printfoto's kunnen komen en Patreon-makers daarop winnen. Opnieuw bekijken als Thijs een printer of een printpartner krijgt (foto's), of als Cults3D en Etsy meetbaar worden en daar vrije architectuur-nooks boven 100 verkopen zitten.

### Bijvangst (geen kans, wel bruikbaar)
- **Commerciële licentie is waar het geld zit bij printbare decor:** Treddigineer en Black Cat Lab verdienen niet aan losse downloads maar aan Etsy-verkopers die maandelijks betalen om prints te mogen verkopen. Hetzelfde als kans 4, maar hier aantoonbaar groeiend in 2026 (Black Cat Lab 107 betaald in 8 maanden).
- **Voor Click Cuts:** book nooks (25 cm hoog, in delen met pennen) zijn een goed voorbeeld voor de etalage van Click Cuts, naast helmen en lampen.

Bronnen: Printables-API `api.printables.com/graphql/`, MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Gumroad `gumroad.com/products/search`, Thangs `thangs.com/api/models/v3/search-by-text`, Patreon `patreon.com/api/search`, `patreon.com/api/campaigns?filter[vanity]=...` en `patreon.com/api/campaigns/<id>?include=rewards`; [TREDDIGINEER](https://www.patreon.com/TREDDIGINEER), [Black Cat Lab](https://www.patreon.com/BlackCatLab), [Book Nook Prints](https://www.patreon.com/BookNookPrints); alles met curl, di 1 dec ±09:55 tot 10:20 NL.

---

## Kans 17: beweegbare figuren van personages uit het publiek domein (Winnie de Poeh, Popeye, Betty Boop, Steamboat Willie, en vanaf 1 jan 2027 Frankenstein en Dracula uit de films van 1931) als STL, gemaakt met Click Joints Pro (di 1 dec, run ±08:53 NL)

**Cijfer: 2 van 10.** Nee. Aanleiding: in kans 10 bleek dat 38% van de MakerWorld-downloads van kit cards naar titels met een merk of film gaat, en dat mogen wij niet verkopen. Personages waarvan het auteursrecht in de VS is verlopen, zijn de enige bekende figuren die wel mogen, en op 1 januari 2027 komen daar Frankenstein en Dracula uit de Universal-films van 1931 bij (DERDEN, [Wikipedia 2027 in public domain](https://en.wikipedia.org/wiki/2027_in_public_domain)). Een vaste datum met aandacht in de pers leek een kans. Nagekeken: grep op public domain, publiek domein, Pooh, Popeye, Steamboat, Frankenstein en Dracula in `onderzoek/`, `kansen.md` en `kansen-2.md`: niets. De meting zegt nee: deze personages zijn op de modelsites klein, bijna alles is gratis, betaald verkoopt vrijwel niets (Printables: 0 makes voor Poeh, Popeye, Betty Boop, Tintin en Steamboat Willie samen), en in Europa, waar Dortus zit, is het meeste nog niet vrij.

### Hoe gemeten (GEZIEN, di 1 dec ±08:35 tot 08:55 NL)
- Printables-API (`searchPrints2`, gratis en betaald apart), 16 termen; alleen modellen met de naam in de titel geteld. `onderzoek/zoeker/data/publiekdomein-printables-2026-12-01.tsv`, script `publiekdomein-printables-script.py`.
- MakerWorld zoek-API, 9 termen, eerste 300 treffers per term, alleen met de naam in de titel. `publiekdomein-makerworld-2026-12-01.tsv`, script `publiekdomein-makerworld-script.py`.
- Rechten: Wikipedia (2027 in public domain) met curl gelezen; de Duke-pagina laadde zonder leesbare tekst. Etsy, Cults3D en Thangs niet gemeten.

### De vraag
| Personage | Printables gratis (aantal, downloads samen, mediaan) | Printables betaald (aantal, makes) | MakerWorld (aantal, downloads samen) | Beweegbaar het beste |
|---|---|---|---|---|
| Winnie de Poeh | 76, 25.588, 150 | 4, 0 | 231, 70.889 | Pooh Mini Flexi #25, 2.836 (MakerWorld) |
| Frankenstein | 165, 27.706, 44 | 13, 9 | 236, 39.997 | Frankenstein Buddy van Fleximania, 3.227 (MakerWorld) |
| Cthulhu (Lovecraft, ter vergelijking) | 151, 35.336, 65 | 8, 4 | 175, 26.053 | Flexi Cthulhu, 1.438 (Printables) |
| Dracula | 106, 17.656, 87 | 12, 5 | 148, 14.952 | Dracula Mini Flexi, 363 (MakerWorld) |
| Tintin | 50, 12.864, 111 | 1, 0 | 94, 21.922 | geen |
| Betty Boop | 41, 4.679, 67 | 0, 0 | 102, 11.094 | Flexi Betty Boop sleutelhanger, 157 |
| Popeye | 37, 7.963, 48 | 3, 0 | 89, 10.300 | geen met downloads |
| Steamboat Willie | 13, 2.060, 65 | 1, 0 | 61, 6.104 | geen |

(Alles GEZIEN.) Ter vergelijking: één Dummy 13 heeft 334.545 downloads (kans 11) en Flexi Holding Cat 63.076 (kans 16). Alle Poeh-modellen op MakerWorld samen halen ongeveer één goede flexi-kat. Nieuwe modellen uit 2026 op Printables: mediaan 25 (Poeh) tot 57 (Tintin) downloads (GEZIEN).

Betaald: de beste betaalde publiek-domeinfiguren op Printables zijn Mini Frankenstein en Mini Dracula van Wekster met 5 en 4 makes, sinds 2023 (GEZIEN). Een betaalde "Articulated Flexi Frankenstein" (2024) en "Articulated Krampus" (nov 2025) staan op 0 makes (GEZIEN).

### Het aanbod (de 3 sterkste)
1. **helder.bernardo, Mini Flexi-reeks** (MakerWorld, gratis): minstens #197 mini-flexi's, waaronder Poeh #25 (2.836 downloads, jan 2026) en Poeh als kerstman #197 (595, 3 nov 2026) (GEZIEN). Elke week een nieuw figuur, gratis, voor punten.
2. **Fleximania** (MakerWorld, gratis): Frankenstein Buddy 3.227 downloads (sep 2025), Articulated Vampire 100 (GEZIEN). Een reeks klassieke monsters als flexi bestaat dus al.
3. **"NO AMS"-makers** (model lover, NoAMS Studio): Poeh 4.508 en Popeye 4.319 downloads, statisch en gratis, in de stijl die op MakerWorld wint (GEZIEN).

Geen grote betaalde speler; wel een gratis muur, net als bij elk figuuronderwerp in de vorige kansen.

### Rechten (belangrijk voor ons)
- In de VS vrij: Poeh (boek 1926), Steamboat Willie (1928), Popeye en Tintin (1929), Betty Boop (1930); per 1 jan 2027 de films Frankenstein en Dracula van 1931 (DERDEN voor 2027, Wikipedia; de rest GOK, eigen kennis, niet nagelezen).
- In de EU telt leven van de maker plus 70 jaar. Hergé overleed in 1983, Ub Iwerks in 1971, de grimeur van Frankenstein (Jack Pierce) in 1968, E.H. Shepard (de tekeningen van Poeh) in 1976: in Europa zijn die nog niet vrij. Alleen Popeye (Segar, overleden 1938) en de Poeh uit de tekst van Milne (overleden 1956, vrij per 2027) lijken veilig (GOK, geen jurist). Daarbij houden Disney en Universal hun merken; "Mickey" of "Universal Monsters" in een titel is een risico (GOK). Dortus zit in Nederland, dus elke verkoop moet het strengste recht volgen.

### Waarom wij zouden winnen
Geen voordeel. Click Joints Pro maakt een figuur beweegbaar, maar het figuur zelf moet iemand boetseren zonder AI, met printfoto's, en dat hebben we niet (kans 1, 9, 10, 15). De mensen die publiek-domeinfiguren printen, krijgen ze nu gratis van makers die elke week een nieuw figuur uitbrengen. Het enige wat wij extra zouden hebben, is een datum (1 januari), en die heeft iedereen.

### Hoe we de kopers bereiken
- Geen kanaal. Printables: level 1, 0 volgers, 3 modellen (GEZIEN 1 dec, kans 14). YouTube ±9.400 weergaven in totaal, Blender-publiek. Gumroad zonder STL-kopers (kans 1). Marketing ligt stil (`marketing/STOP`).
- GOK: een gratis Frankenstein op 1 januari op Printables haalt zoals een gemiddeld nieuw model uit 2026 30 tot 100 downloads; zonder printfoto's minder.

### Bouwtijd (GOK)
Per figuur 1 tot 2 weken boetseren door een mens, plus een dag in Click Joints Pro. Een reeks van 4 kan niet binnen 2 weken, en 1 januari halen met één figuur kan alleen als iemand nu begint.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals de betaalde Articulated Flexi Frankenstein en Krampus: 0 makes).
- Midden: ±$25 (5 verkopen à $5, zoals Mini Frankenstein van Wekster in 3 jaar).
- Hoog: ±$250 (50 à $5; vraagt een figuur dat het haalt bij Poeh Mini Flexi en 2% betaalt, zonder publiek niet te verwachten).

### Stopregel
Dood zolang de beste beweegbare publiek-domeinfiguur onder 5.000 downloads blijft en betaalde versies onder 10 makes. Opnieuw bekijken als in januari 2027 de eerste Frankenstein of Dracula in de Karloff- of Lugosi-look op Printables of MakerWorld boven 10.000 downloads komt, en een jurist bevestigt dat verkoop vanuit Nederland mag.

### Bijvangst (geen kans, wel bruikbaar)
- **Rechtenvalkuil voor iedereen die figuren maakt:** "vrij in de VS" is niet vrij in Nederland. Tintin en Steamboat Willie lijken op de modelsites vrij te staan, maar zijn het in Europa niet (GOK, geen jurist). Wie bij Dortus ooit een bekend figuur wil gebruiken, kijkt eerst naar de sterfdatum van de tekenaar.
- **Wat op MakerWorld bij bekende figuren wint:** "NO AMS" (in één kleur te printen) in de titel en een genummerde reeks (Mini Flexi #1 tot #197). Bruikbaar voor wie ooit gratis modellen plaatst.

Bronnen: Printables-API `api.printables.com/graphql/`, MakerWorld `makerworld.com/api/v1/search-service/select/design2`, [Wikipedia 2027 in public domain](https://en.wikipedia.org/wiki/2027_in_public_domain); alles met curl, di 1 dec ±08:35 tot 08:55 NL.

---

## Kans 16: een flexi-maker als webtool (elk STL in de browser omzetten naar een flexi die in één keer van de printer komt), voortbouwend op de flexi-proef van 23 nov en Click Joints Pro, voor printers zonder Blender (di 1 dec, run ±07:53 NL)

**Cijfer: 2 van 10.** Nee. Aanleiding: flexi (print-in-place beweegbare dieren) is het grootste beweegbare printonderwerp, en de Flexi-maker in Blender stopte op 23 nov omdat Thijs de splitser koos (`producten/blender-product-2/keuze.md`). Die keuze keek naar Blender-kopers. Nieuw hier: dezelfde vraag buiten Blender, zoals kans 3 dat deed voor Click Cuts. Nagekeken: grep op flexi, printpal, flexyslice en makerlab in `onderzoek/`, `kansen.md` en `kansen-2.md`: alleen als bijvangst (kans 11, kans 14) en in `keuze.md`, nergens als webtool. De meting zegt nee: de vraag naar flexi-modellen is enorm, maar het gereedschap om ze te maken is er al gratis in de browser (PrintPal, met AI erbij, sinds feb 2026) en gratis bij Bambu (MakerLab Flexi Toy Maker, sinds apr 2025). De enige betaalde, FlexySliceSTL, haalde zijn doel op MakerWorld, maar modellen die met zulke gereedschappen gemaakt zijn, halen bijna niets: hooguit 875 downloads, de eigen modellen van FlexySlice 62 en 16. Wie flexi's verkoopt, verkoopt een handgemaakt ontwerp met printfoto's, niet een omgezet STL.

### Hoe gemeten (GEZIEN, di 1 dec ±07:53 tot 08:05 NL)
- MakerWorld zoek-API, 7 termen (flexi, articulated, print in place articulated, FlexySliceSTL, FlexySlice, printpal flexi, flexi toy maker): 2.622 modellen, met het veld `customizedByMakerLab` (gemaakt in een gereedschap van Bambu). `onderzoek/zoeker/data/flexi-makerworld-2026-12-01.tsv` (script: `tekenpop-makerworld-script.py` met andere termen).
- Bambu-forum (Discourse JSON): draad FlexySliceSTL (259062) en Flexi Toy Maker (164063), alle berichten gelezen.
- PrintPal: toolpagina en twee blogs gelezen. flexyslice.com laadt alleen in de browser, prijzen niet te lezen. MakerWorld-crowdfunding gaf 403 en Fiverr gaf 403; niet omzeild. YouTube gaf 429.
- Betaalde flexi op Printables uit `printables-betaald-alles-op-makes-2026-12-01.tsv` (kans 12).

### De vraag
- **Flexi-modellen zelf: enorm, maar gratis.** In de steekproef 899 modellen met flexi of articulated in de naam, samen 8.947.463 downloads; top Flexi Holding Cat 63.076, Flexi Rex 49.740, Cute wiggly Kitty 44.434 (jan 2026), Flexi Manta Ray 44.164 (feb 2026) (GEZIEN, MakerWorld). Van de 396 uit 2026 is de mediaan 3.252 downloads (GEZIEN; de zoek-API geeft eerst de populaire, dus te hoog).
- **Betaald, Printables:** 117 betaalde modellen met flexi, articulated of print in place met minstens 2 makes; top McGybeer Articulated Dragon $5 met 34 makes, Articulated Racoon 30, FlexiDinos van AndreasJoskaSutanto 22, 22, 17, 17 (GEZIEN, data kans 12).
- **Vraag naar het gereedschap om flexi te maken:** uitlegvideo's 23K tot 77K weergaven (GEZIEN 23 nov in `keuze.md`). Op het Bambu-forum: de Flexi Toy Maker-draad 7.391 keer bekeken, 16 likes; de FlexySliceSTL-draad 443 keer, 1 like, 4 berichten (GEZIEN). Op Fiverr en Etsy staan flexi-omzetters en STL-winkels voor printverkopers (STLFlexi, primestl met 240+ flexi-dieren op Gumroad), maar aantallen niet te lezen (403).
- **Wat gereedschapsmodellen opbrengen** (GEZIEN, MakerWorld): Flexi Mermaid "Flexi Toy Maker" 875 downloads, Manta-sleutelhanger 340, Flexi 737 14, Banana 13, Sparky 0. FlexySliceSTL eigen modellen: Cute Dragons 62, Cute Bull 16. Parametrische flexi uit MakerLab-sjablonen: Flexigrid 41.698 (een vast raster, geen omgezet model), Parametric Flexi Rex 2.351. Een omgezet STL wint het dus niet van een handgemaakt ontwerp.

### Het aanbod (de 3 sterkste)
1. **PrintPal Flexi / Articulated Model Creator** (printpal.io, sinds 26 feb 2026): gratis in de browser, STL laden, klikken waar een gewricht komt, as en schaal kiezen, booleaans snijden en STL downloaden; erbij een AI-generator van tekst of foto naar model. Gratis lokker voor hun betaalde AI (GEZIEN).
2. **MakerLab Flexi Toy Maker van Bambu** (sinds apr 2025): gratis, van plaatje naar flexi, met een voorbeeld dat buigt; direct naar de slicer en MakerWorld (GEZIEN, forum). Grootste speler, die het gratis houdt.
3. **FlexySliceSTL van Tomczuk Customs** (Polen, campagne 28 sep tot 27 okt 2026 op MakerWorld): app die een STL automatisch omzet (Hex, Fish, Soft Square, later Classic Joints, Bouncy Buddy, Click Buddy), kleuren en 3MF; eenmalig, Maker- en Commercial-licentie, iPad-versie komt. "Initial funding target has already been reached" (DERDEN, maker zelf op het forum); bedrag en aantal kopers niet te lezen (403). Maker heeft eigen flexi met 15.537 downloads (GEZIEN).

Daarnaast: Thangs Flexi Articulator Tool van Granite Studio, $4,50, 5 downloads (GEZIEN in kans 11).

### Waarom wij zouden winnen
Geen voordeel. Onze snijcode, speling meten en de flexi-proef zijn Blender-Python; een webtool moet alles opnieuw in JavaScript (GOK: manifold-3d), net als bij kans 3. Op het scherm doet PrintPal het basiswerk al gratis, Bambu doet het gratis voor de grootste printergroep, en FlexySliceSTL zet het automatisch om met printfoto's. Het echte gat dat een forumlid noemde (richting van de speling, en schalen sluit gewrichten; 10 sep 2026) lost onze speling-per-schaal wel op, maar dat is één functie, geen product, en zonder printer kunnen wij niet laten zien dat het klopt.

### Hoe we de kopers bereiken
- Geen kanaal dat past. YouTube ±9.400 weergaven in totaal, Blender-publiek. Printables: level 1, 0 volgers, 3 modellen (GEZIEN 1 dec, kans 14). Marketing ligt stil (`marketing/STOP`).
- FlexySliceSTL kwam binnen via het eigen MakerWorld-account en de crowdfunding daar (account van Thijs nodig, mag niet); PrintPal via zijn AI-site en blog. GOK: een gratis webtool op dortus.com haalt zonder pers ±30 tot 200 bezoekers per maand, waarvan 1 tot 3% betaalt.

### Bouwtijd (GOK)
3 tot 4 weken voor een webtool op het niveau van PrintPal plus automatisch omzetten zoals FlexySlice (STL laden, lijn of gewrichten, print-in-place scharnier met speling, voorbeeld dat buigt, STL en 3MF eruit). Kan niet binnen 2 weken op het niveau van de beste.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: $0 (gratis PrintPal en Bambu winnen; zelfde als de Thangs-tool, 5 downloads).
- Midden: ±$150 (10 verkopen à $15 via zoeken en de Click Joints-pagina).
- Hoog: ±$1.500 (60 à $25; vraagt dat een printverkoper of YouTuber ons oppikt, zonder kanaal niet te verwachten).

### Stopregel
Dood zolang PrintPal en de Flexi Toy Maker gratis blijven en modellen uit zulke gereedschappen onder de 1.000 downloads blijven. Opnieuw bekijken als (a) FlexySliceSTL na de campagne openbaar 500+ kopers laat zien (eind februari 2027), of (b) Click Joints Pro in Blender eerst verkoopt en de Flexi-maker in Blender weer op tafel komt (dan als functie daarin, niet als webtool).

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de lat van Click Joints Pro:** PrintPal (gratis gewrichten klikken in de browser) en FlexySliceSTL (Click Buddy, Bouncy Buddy) staan nog niet in `organisatie/lat/click-joints-pro.md`. Wie "articulated STL maker" zoekt, vindt die eerst.
- **Het gat dat een forumlid noemde** (10 sep 2026, Bambu-forum): "the clearances are absolute millimetres, so someone who takes your output and scales it to 60% fuses every joint" en verticale spleten die dichtlopen. Onze speling per schaal is daar een antwoord op: bruikbaar als zin op de etalage van Click Joints Pro.
- **Omgezette modellen verkopen niet, ontwerpen wel:** het beste uit een flexi-gereedschap haalt 875 downloads, een handgemaakte flexi uit 2026 mediaan ±3.000. Wie ooit flexi-STL's wil uitbrengen, moet ze ontwerpen, niet laten omzetten.

Bronnen: MakerWorld `makerworld.com/api/v1/search-service/select/design2`, [Bambu-forum FlexySliceSTL](https://forum.bambulab.com/t/stl-models-into-articulated-prints-flexyslicestl/259062), [Bambu-forum Flexi Toy Maker](https://forum.bambulab.com/t/effortless-toy-making-flexi-toy-maker-now-live/164063), [PrintPal Flexi Model Creator](https://printpal.io/tools/flexi-model-creator), [PrintPal-blog flexi](https://blog.printpal.io/how-to-turn-any-3d-model-into-a-flexi-print-with-the-articulated-model-creator/), [PrintPal Tools](https://blog.printpal.io/introducing-printpal-tools-a-free-suite-of-3d-printing-selling-tools-2/), [flexyslice.com](https://flexyslice.com/); alles met curl, di 1 dec ±07:53 tot 08:05 NL. MakerWorld-crowdfunding en Fiverr gaven 403, YouTube 429; niet omzeild.

---

## Kans 15: een printbare tekenpop voor tekenaars (beweegbare houten ledenpop als STL, in meerdere lichaamstypes, plus losse poseerhanden), gemaakt met Click Joints Pro en verkocht op Gumroad (di 1 dec, run ±06:53 NL)

**Cijfer: 3 van 10.** Nee. Aanleiding: in de lijst van alle betaalde Printables-modellen op makes (bijvangst kans 12) staat op plek 2 PAM (Poseable Artist's Model) van soozafone, een tekenpop. Een tekenpop is een gewone, al eeuwen gekochte gebruikspop (de houten ledenpop, Body-kun), en het is precies wat Click Joints Pro doet: een mens in beweegbare delen knippen. Nagekeken: niet in `onderzocht.md`, de verkenner-kansen, `kansen.md` of eerdere kansen hier (grep op mannequin, ledenpop, tekenpop, PAM, drawing reference: alleen PAM als regel in de bijvangst van kans 12 en kans 1). De meting: printbare tekenpoppen worden gewild, maar bijna alleen gratis. Op MakerWorld staan vier tekenpoppen met samen 15.263 downloads, allemaal gratis; op Printables is PAM de enige betaalde met kopers (86 beoordelingen in 21 maanden), bij een maker met 25.048 volgers. Andere lichaamstypes (vrouw, breed, gespierd) bestaan al gratis als Dummy 13-remix. Wij hebben geen tekenaars als publiek en geen printfoto's.

### Hoe gemeten (GEZIEN, di 1 dec ±06:53 tot 07:05 NL)
- Printables-API `searchPrints2`, gratis en betaald, 19 zoektermen (mannequin, manikin, posable, poseable, artist model, articulated hand, hand model, anatomy, body kun, drawing reference en meer): 1.609 modellen, waarvan 111 met een tekenpop, paspop of hand in de naam. `onderzoek/zoeker/data/tekenpop-printables-2026-12-01.tsv`, script `tekenpop-printables-script.py`. Daarna per model `print(id)` voor beoordelingen.
- MakerWorld zoek-API, 12 termen: 2.056 modellen met tekenpop, paspop, poseerhand of vrouwelijke Dummy 13 in de naam. `tekenpop-makerworld-2026-12-01.tsv`, script `tekenpop-makerworld-script.py`; details van de vier tekenpoppen via `design-service/design/<id>`.
- Thangs zoek-API (7 termen, 1.519 modellen, 186 met een treffer in de naam) en Gumroad Discover (8 termen).
- Reddit gaf 403, Etsy en Cults3D niet gemeten (gaven eerder 403). De vraag van tekenaars zonder printer meet ik dus niet.

### De vraag
- **Gratis gewild, betaald dun.** MakerWorld, de vier tekenpoppen (GEZIEN): Manne, Articulated Art Reference Figure (Entropy, nov 2025) 7.709 downloads, 3.210 prints, 416 reacties; PLA-Boy 1.0, Posable Artist Dummy (Timberlake Creations, jan 2026) 4.479 en 1.527 prints, daarna versie 2.0 (544) en 3; FlexBuddy, Artistic Pose Mannequin (jul 2025) 2.531; samen 15.263. Alle vier gratis; drie zijn MakerWorld-exclusief (punten, geen verkoop).
- **Poseerhanden zijn groter** (GEZIEN): MakerWorld Articulated Hand (MingGY) 48.216 downloads en 29.813 prints, Optimus Gen3 Articulated Hand 15.331, Articulated Hand MkII 12.201; Printables Print in Place Fully Articulated Skeleton Hand (KOGI3D) 27.883, Poseable Robot Hand 18.215, Poseable articulated hand model (Michael Wycoff) 9.400. Allemaal gratis; ze worden gekocht als speelgoed en fidget, niet als tekenhulp.
- **Betaald op Printables** (GEZIEN): PAM ($6,30, feb 2025) 85 makes, 86 beoordelingen (4,57), 2.340 likes. Verder: een vrouwelijke tekenpop van 3DgarageWarriors ($5, mei 2024) 0 makes en 1 beoordeling, een Asaro-hoofd voor tekenaars ($6, jul 2024) 0 en 0, Articulated Skeleton Hand van Jopek Design (Club) 34 likes. Beoordelen kan alleen na kopen, dus PAM heeft minstens 86 kopers; met 1 op 10 tot 1 op 30 (GOK, zoals `voorstellen/printables.md`) ±860 tot 2.600.
- **Gumroad en Thangs:** geen enkele printbare tekenpop met een beoordeling. Op Gumroad zoeken tekenaars digitaal: JustSketchMe Pro (poseer-app) 151 beoordelingen, ANASTOMIA 116 (GEZIEN). Op Thangs geen tekenpop in de top 25.

### Het aanbod (de 3 sterkste)
1. **PAM van soozafone (Lucky 13 Toys)**: $6,30 op Printables, 86 beoordelingen, sinds feb 2025; de maker van Dummy 13 met 25.048 volgers en printfoto's (GEZIEN).
2. **Manne van Entropy**: gratis op MakerWorld, 7.709 downloads, magneetjes in voeten en handen, 3.113 volgers (GEZIEN).
3. **PLA-Boy van Timberlake Creations**: gratis op MakerWorld, 4.479 downloads, drie versies in tien dagen, 19.579 volgers (GEZIEN).

Daarbij de gratis Dummy 13-wereld zelf, met vrouwelijke en brede varianten: Dummy 13 MALE/FEMALE 9.470 downloads, Lady Dummy 13 2.589, Female body set (12 varianten) 627 (GEZIEN, MakerWorld). En buiten printen de houten ledenpop en Body-kun in elke winkel (geen cijfer).

### Waarom wij zouden winnen
Geen voordeel. Het enige wat wij sneller kunnen dan de rest is varianten maken (lichaamstypes, schalen, losse handen) met Click Joints Pro. Maar die varianten bestaan al gratis als remix, en wie betaalt kiest voor een maker met printfoto's en makes (PAM). Wij kunnen niet laten zien dat onze pop goed staat en niet omvalt, want we printen niet.

### Hoe we de kopers bereiken
- Tekenaars bereiken we niet: geen kanaal. YouTube ±9.400 weergaven in totaal, gericht op Blender-gebruikers, niet op tekenaars of printers (GEZIEN in de lat).
- Printables: level 1, 0 volgers, 3 modellen, samen 1 download (GEZIEN 1 dec, kans 14). Gumroad: geen eigen publiek voor STL (kans 1).
- Marketing ligt stil (`marketing/STOP`). Zelfs met marketing: PAM verkoopt dankzij 25.048 volgers; met ±1% van de volgers als koper (kans 14, GOK) hebben wij die niet.

### Bouwtijd (GOK)
Een realistische basisfiguur (vrije of eigen mesh) door Click Joints Pro, in 3 lichaamstypes plus 2 handen, renders en tekst: ±1 week. Kan binnen 2 weken. Of de pop zonder testprint goed blijft staan, weten we niet; dat is het echte werk.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals de vrouwelijke tekenpop en het Asaro-hoofd op Printables: 0 makes in ruim 2 jaar).
- Midden: ±$40 (10 verkopen à $5, netto ±$4 na Gumroad).
- Hoog: ±$270 (60 verkopen à $5, netto ±$4,50; dat is in 3 maanden ±70% van wat PAM in 21 maanden minstens verkocht, zonder publiek niet te verwachten).

### Stopregel
Dood zolang Manne en PLA-Boy gratis bijgewerkt worden en PAM de enige betaalde tekenpop met kopers is. Alleen opnieuw bekijken als (a) een betaalde tekenpop van een maker zonder groot publiek 20+ makes of beoordelingen haalt (zelfde scripts, eind februari 2027), of (b) Dortus een testprint met foto's krijgt.

### Bijvangst (geen kans, wel bruikbaar)
- **Tekenaars kopen digitaal:** JustSketchMe Pro 151 beoordelingen op Gumroad. Wie ooit een poseerhulp wil maken, moet bij apps kijken, niet bij STL.
- **Poseerhanden zijn het grootste beweegbare printonderwerp buiten Dummy 13** (MakerWorld 48.216 downloads voor één hand). Mooi testobject voor de etalage of een filmpje van Click Joints Pro (idee, niet getoetst).
- PLA-Boy laat zien hoe makers op MakerWorld bereik halen: drie versies in tien dagen en een lange rij tags (Dummy 13, artists manikin, wooden mannequin). Die tagkeuze is ook bruikbaar als we ooit gratis modellen plaatsen.

Bronnen: Printables-API `api.printables.com/graphql/` (`searchPrints2`, `print`), [PAM op Printables](https://www.printables.com/model/1189615), MakerWorld `makerworld.com/api/v1/search-service/select/design2` en `design-service/design/<id>` ([Manne](https://makerworld.com/en/models/1982486), [PLA-Boy](https://makerworld.com/en/models/2248251), [FlexBuddy](https://makerworld.com/en/models/1628578)), Thangs `thangs.com/api/models/v3/search-by-text`, Gumroad `gumroad.com/products/search`; alles met curl, di 1 dec ±06:53 tot 07:05 NL. Reddit gaf 403.

---

## Kans 14: een Printables Club (maandabonnement op Printables zelf, waar ons account al staat) met beweegbare figuren uit Click Joints Pro, eerst voor leden en een maand later gratis, zoals Lucky 13 met Carbon 13 (di 1 dec, run ±05:55 NL)

**Cijfer: 2 van 10.** Nee. Het idee: Patreon hebben we niet (kans 4), maar Printables heeft sinds aug 2023 een eigen abonnement per maker, de Club ($3 tot $100 per maand, 10% afdracht, geen maandbedrag). Ons account staat er al, dus geen nieuw platform. De meting zegt nee: de hele Club-markt op Printables is klein. Bij de 886 makers achter alle betaalde modellen die ik kon ophalen hebben 147 een Club met leden, **samen 4.270 leden**, mediaan 9 per Club; de grootste heeft 382 (op Patreon heeft één flexi-maker al 7.389). Clubs groeien alleen bij makers met duizenden volgers: leden zijn mediaan 1,1% van de volgers. Ons account heeft level 1, 0 volgers en 1 download, en een Club openen kan pas vanaf level 18 (of met een portfolio dat Prusa moet goedkeuren). Daarbovenop moet Thijs uitbetaling via Stripe koppelen en voorwaarden accepteren, en we kunnen niet printen.

### Hoe gemeten (GEZIEN, di 1 dec ±05:55 tot 06:35 NL)
- Printables-API `morePrints(paid:paid)` op drie volgordes (meeste likes 70 pagina's, meeste makes 40, nieuwste 70; 30 per pagina): 886 verschillende makers van betaalde modellen. Per maker `clubMembersCount`, `premiumPrintsCount`, `followersCount`, `level` en `membership { tiers { name price } }` (de prijzen van de Club-lagen; aantallen per laag zijn verborgen).
- Script en uitkomst: `onderzoek/zoeker/data/printables-clubs-script.py`, `printables-clubs-tiers-script.py`, `printables-clubs-2026-12-01.tsv` (147 Clubs met leden).
- Grens: een Club van een maker zonder enig betaald model in deze lijsten mis ik. Ik denk dat dat er weinig zijn, want Club-modellen staan in dezelfde betaald-lijst (GOK).
- Regels van de Club: blog van Prusa (aug 2023) en de voorwaarden voor makers (DERDEN, links onderaan).

### De vraag
- **Klein.** 147 Clubs met leden, samen 4.270 leden; mediaan 9, 11 Clubs met 100 of meer, 23 met 50 of meer. Nog 45 makers hebben Club-modellen maar 0 leden (GEZIEN).
- Ondergrens omzet van alle 147 samen: leden maal de laagste laag = ±$22.800 per maand voor heel Printables, dus ±$155 per Club per maand (GEZIEN, ondergrens; wie een duurdere laag neemt telt niet mee).
- Mediaan laagste laag $5, mediaan 2 lagen. 80 van de 147 hebben een licentielaag om prints te verkopen (GEZIEN).
- **Ter vergelijking Patreon** (kans 4): 25 printmakers met een licentielaag hebben daar samen 52.784 betaalde leden (GEZIEN 30 nov). Printables Clubs zijn ruim tien keer kleiner.
- **Beweegbare figuren in Clubs** (minstens één flexi-, articulated- of print-in-place-model in de steekproef): fixumdude 152 leden (PIP-trucks), soozafone 181 (de maker van Dummy 13 en Carbon 13, 25.048 volgers), AndreasJoskaSutanto 111 (FlexiDinos), McGybeer 91 (Articulated Racoon), FilliFuu 45, Jopek Design 28, Bearded Printer 22, Torua3D 22, Flexi-Maker 21 (GEZIEN).
- **Nieuwkomers halen weinig:** van de 15 accounts van 2025 of later met een Club heeft de beste 42 leden (Andy Huot Creations, LED-rails), daarna 31 (Model Magic, AI-beelden), de rest 8 of minder (GEZIEN). Van de Clubs waarvan het eerste Club-model dat ik zag van 2025 of later is, hebben er 11 meer dan 20 leden, allemaal makers met al een publiek (GEZIEN).

### Het aanbod (de 3 sterkste Clubs met beweegbare figuren)
1. **soozafone (Lucky 13 Toys)**: 181 leden, lagen $3 (Tip Jar) tot $100, met Seller License $25 en $50; 25.048 volgers, level 24. Carbon 13 kwam eerst voor leden en een maand later gratis (DERDEN, r/Dummy13, 13 feb 2026). Ondergrens ±$540 per maand (GEZIEN).
2. **fixumdude**: 152 leden, lagen $3 tot $35, 41 Club-modellen, 5.939 volgers, print-in-place trucks (GEZIEN).
3. **AndreasJoskaSutanto (FlexiDinos)**: 111 leden, lagen $3 tot $20, 15 Club-modellen, 1.942 volgers, flexi dino's in één keer te printen (GEZIEN).

Geen grote speler zoals op Patreon, maar wel een vaste groep makers met sinds 2023 duizenden volgers en printfoto's. Alle drie printen zelf.

### Waarom wij zouden winnen
Geen voordeel. Click Joints Pro maakt beweegbare figuren sneller, maar Club-leden betalen voor een maker die ze al volgen en voor modellen die bewezen printen (makes). Wij hebben geen volgers, geen makes en geen printer om dat te laten zien.

### Hoe we de kopers bereiken
- Ons Printables-account: level 1, 0 volgers, 3 modellen, samen 1 download (GEZIEN, API 1 dec 06:00). Met 1,1% van de volgers als leden zijn voor 50 leden ±4.500 volgers nodig (GOK op de mediaan).
- Level 18 is de drempel om een Club te openen; de laagste level bij een bestaande Club is 4, dus de portfolio-route bestaat (GEZIEN). Of Prusa een portfolio van Superhive en YouTube goedkeurt, weet ik niet (GOK).
- YouTube ±9.400 weergaven in totaal, op Blender gericht, niet op printers (GEZIEN in de lat).
- Marketing ligt stil (`marketing/STOP`), dus gratis modellen plaatsen om volgers te winnen is nu ook geen route.

### Bouwtijd
Een Club opzetten is een wizard van 4 stappen; 3 tot 5 figuren met Click Joints Pro, renders en tekst ±1 week (GOK). Kan binnen 2 weken als de drempel en de uitbetaling geregeld zijn, maar die liggen bij Prusa en bij Thijs.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: $0 (geen goedkeuring onder level 18, of Club open met 0 leden zoals 45 andere makers).
- Midden: ±$65 (10 leden à $4 netto $3,60, 2 maanden, eerste maand nodig om volgers te krijgen; de mediaan Club heeft 9 leden na jaren).
- Hoog: ±$360 (40 leden à $5 netto $4,50, 2 maanden; zo goed als de beste nieuwkomer van 2025, die 42 haalde met een echt product en printfoto's).

### Stopregel
Alleen opnieuw bekijken als (a) ons Printables-account eerst met gratis beweegbare figuren 1.000 of meer volgers haalt (dan is een Club een kleine stap) of (b) er een testprint van Click Joints met foto's is en Thijs uitbetaling op Printables goedvindt. Komt geen van beide in december, dan blijft dit dicht.

### Bijvangst (geen kans, wel bruikbaar)
- **Printables-API geeft Club-cijfers openbaar:** `user { clubMembersCount premiumPrintsCount level membership { tiers { name price } } }`. Handig om later de groei van Clubs te volgen of een concurrent in de lat te meten.
- **Volgers naar betalers is ±1%** op Printables (mediaan van 76 Clubs met 500+ volgers). Wie schat wat bereik op Printables oplevert, kan daarmee rekenen.
- Lucky 13 (soozafone) heeft 181 Club-leden naast 25.048 volgers en een gratis wereld van 1.205 Dummy 13-modellen (kans 1): zelfs de grootste naam in beweegbare printfiguren haalt op Printables geen 200 betalers.

Bronnen: Printables-API `api.printables.com/graphql/` (`morePrints`, `user`), met curl, di 1 dec ±06:00 tot 06:35 NL; [blog Prusa, Printables Clubs zijn live](https://blog.prusa3d.com/printables-clubs-are-live-you-can-now-support-the-creators-you-love-on-printables_81063/) (level 18, 1 tot 5 lagen, geen maandbedrag); [voorwaarden Club en Store](https://www.prusa3d.com/page/printables-club-store-terms-and-conditions-for-creators_236503/); eerdere meting `onderzoek/verkenner/voorstellen/printables.md` (Clubs $3 tot $100, 10% afdracht).

---

## Kans 13: gesplitste versies van grote populaire modellen voor kleine printers (A1 mini, Prusa Mini, Ender 3), gemaakt met Click Cuts en gratis of betaald op ons Printables-account (di 1 dec, run ±04:55 NL)

**Cijfer: 2 van 10.** Nee. Het idee: wie een kleine printer heeft, kan grote modellen (helmen, lampen, beelden, standaards) niet in één keer printen. Wij hebben Click Cuts, dus wij kunnen van grote, vrij gelicenseerde modellen een "split for small printers"-remix maken en die op ons Printables-account zetten, betaald of als lokker voor Click Cuts ($19). De meting zegt nee: de vraag is klein (25 van 39.995 reacties onder 200 grote modellen gaan over een te klein bed, en de helft daarvan loste het zelf op in de slicer), gesplitste remixen halen weinig (mediaan 31 downloads, de beste 391 in 4 jaar), betaald bestaat dit niet, en de meeste grote modellen hebben een licentie zonder handel (NC), dus verkopen mag niet eens.

Waarom deze kans: kans 3 keek naar Click Cuts als webtool en kans 7 naar al gesneden cosplayhelmen. Nieuw is de vraag of een losse "kleine-printerversie" van bestaande grote modellen een eigen markt is (op Printables zoeken: 5.059 modellen), en het eerste getal van hoe vaak mensen in reacties om een gesplitste versie vragen. De bijvangst van kans 12 ("past op een klein bed" verkoopt bij een ATX-kast, 28 makes) gaf het zetje. grep op a1 mini, klein bed, small bed en split version in `onderzoek/`: niets eerder.

### Hoe gemeten (GEZIEN, di 1 dec ±04:30 tot 05:05 NL)
- Printables-API `searchPrints2`, gratis en betaald, 12 zinnen (a1 mini version, split version, split for smaller printer, 180mm bed, split remix en meer) plus de volle lijst voor split (2.572), a1 mini (633), a1mini (993), smaller bed, in parts en segmented: 5.059 unieke modellen. Daaruit met de naam gefilterd: 177 "A1 mini"-versies en 432 gesplitste versies (zonder splitters, split rings, split-flap en toetsenborden). Lijst: `onderzoek/zoeker/data/printables-gesplitste-versies-2026-12-01.tsv`, script `printables-gesplitst-zoek-script.py`.
- Reacties: de 200 meest gedownloade modellen met reacties uit 16 zoekwoorden voor grote prints (helmet, lamp, vase, planter, dragon, sword, mask, bust, statue, life size, shelf, box, stand, cosplay, organizer, terrain), samen 5.019.140 downloads en 39.995 reacties. Gezocht op split, bed, printer, a1 mini, ender, too big, doesn't fit en meer; 704 ruwe treffers, 77 die een printer of bed én snijden of passen noemen (`printables-reacties-bedmaat-2026-12-01.tsv`, script `printables-reacties-bedmaat-script.py`). Die 77 heb ik een voor een gelezen.
- MakerWorld-zoek-API voor split for a1 mini (2.027 treffers): de top 50 is vooral Y-splitters voor filament, geen gesplitste modellen. Niet verder geteld.

### De vraag
- **Klein.** Van de 77 gelezen reacties gaan er 25 echt over een te klein bed (GEZIEN). Dat is 0,06% van de 39.995 reacties.
- **De helft lost het zelf op:** 8 sneden het model zelf in de slicer ("Cut the long version in half with the slicer to fit my prusa mini. Worked perfectly", Ikea Skadis Shelf, 20 jul 2025), 5 schaalden het kleiner, 1 paste het bestand zelf aan. 4 klaagden zonder oplossing ("noooo im so sad it doesnt fit on my printer", Clone trooper-helm, 28 mei 2024) (GEZIEN).
- **Echte vragen om een gesplitste versie: 6** in 6 jaar, bij 200 modellen met 5 miljoen downloads. Voorbeelden: "can you make a helmet in 2 or 3 parts? I really want to print but it wont fit!" (Mandalorian, 13 okt 2024), "Anyone able to remix a version of the base printable in 2 pieces?" (Incastro, 13 dec 2025), "hoping you will make some Prusa Mini compatible ones" (Solar System Lithophane, 18 dec 2024) (GEZIEN).
- **Wat er al staat:** 432 gesplitste versies, samen 79.938 downloads, mediaan 45,5; 2026: 93 nieuwe, mediaan 23 (GEZIEN). Maar de toppers zijn gesplitst voor kleuren of minder steun, niet voor bedmaat: Voron Canopy Top Hat 14.392, Samurai Mask "split for multiple colors" 10.321 (GEZIEN). Alleen de versies die zeggen dat ze voor een klein bed of een kleine printer zijn: 145 stuks, samen 8.940 downloads, mediaan 31, 2026 mediaan 15,5 (GEZIEN). Ter vergelijking: alle 1.401 modellen uit 2026 in de zoekset hebben mediaan 12.
- **Betaald:** bij 12 zoekzinnen 2 betaalde treffers, geen enkele gesplitste versie voor een klein bed met makes (GEZIEN).
- De 177 "A1 mini"-modellen zijn bijna allemaal onderdelen vóór de printer zelf (afvalbakje, gereedschapskist, spoel); 127 in de categorie 3D Printers (GEZIEN). Geen markt voor "A1 mini-versies" van figuren of beelden.

### Het aanbod (de 3 sterkste gesplitste versies voor een klein bed)
1. **Ray gun prop, "print in parts for smaller printers"** (dmeeze, remix, CC BY, apr 2022): 391 downloads, 3 makes (GEZIEN).
2. **invincible faceshell/mask SPLIT for smaller printers** (DragonDesign, remix, jun 2025): 356 downloads, 0 makes (GEZIEN).
3. **Rogue One ShoreTrooper Helmet Split to fit Smaller 3D Printer** (Jace1969, remix, jul 2020): 353 downloads, 3 makes; dezelfde maker heeft ook een gesplitste Halo Reach-helm (257) (GEZIEN).

Geen grote speler, wel een gratis muur: elke slicer heeft een snijgereedschap met pennen (Bambu Studio, PrusaSlicer, Orca, zie kans 3), en daarnaast gratis webtools (splicestl, 3D Splitter). Dat is precies wat de 8 zelfsnijders deden.

### Waarom wij zouden winnen
Geen voordeel. Click Cuts snijdt mooier en sneller dan het snijgereedschap in de slicer (pennen die passen, nummers in bouwvolgorde), maar een gesplitste remix is daarna gewoon een paar STL's, en die maakt elke koper zelf in 2 minuten in zijn slicer. Een remix van een NC-model mogen we niet verkopen: van de 432 gesplitste versies hebben er 191 een NC-licentie (115 NC-SA en 76 NC), en de grote helmen en beelden zijn vaak fan-art van merken (Star Wars, Halo) die we niet willen (GEZIEN, licentieveld). En we hebben geen printer: een gesplitste helm waarvan we de naden niet in het echt hebben gezien, is een gok voor de koper. Dit cijfer staat daarom lager.

### Hoe we de kopers bereiken
- Ons Printables-account: 3 modellen, samen 1 download, 0 volgers (GEZIEN in kans 12, 1 dec 04:00).
- Een gesplitste remix wordt onder het oorspronkelijke model getoond als remix, dus een beetje bereik komt van daar. Maar de beste haalt 391 downloads in 4 jaar en de mediaan van 2026 is 15,5 (GEZIEN). 10 remixen zou in 3 maanden ±150 tot 400 downloads geven (GOK, 10 maal 15 tot 40).
- Van die downloaders heeft maar een klein deel Blender (de doelgroep van Click Cuts). GOK 2 tot 5%, dus 3 tot 20 mensen die de link naar Click Cuts zien.
- YouTube ±9.400 weergaven in totaal, gericht op Blender (GEZIEN in de lat).

### Bouwtijd
Per remix ±30 tot 60 minuten met Click Cuts, renders en tekst; 10 stuks 1 tot 2 dagen (GOK). Kan binnen 2 weken. Maar posten op Printables valt onder marketing, en die ligt stil (`marketing/STOP`), dus dit zou de hoofdchat moeten doen.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: €0 (remixen halen 15 downloads per stuk, niemand gaat door naar Click Cuts).
- Midden: €17 (1 verkoop van Click Cuts à $19 via 10 remixen: 250 downloads, 3% heeft Blender, 1 op 8 daarvan koopt).
- Hoog: €90 (5 verkopen à $19; vraagt dat één remix aanslaat zoals de ray gun en dat er Prusameters-beloning bij komt die we niet als geld rekenen).
Verkoop van de remixen zelf: €0, want betaald bestaat dit niet en de meeste bronnen zijn NC.

### Stopregel
Alleen opnieuw bekijken als (a) er een gesplitste versie voor een klein bed ergens betaald 20+ makes of verkopen haalt, of (b) Bambu of Prusa het snijden uit de slicer haalt. Zolang 8 van de 25 mensen met dit probleem het zelf in de slicer oplossen, niet doen.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de etalage van Click Cuts:** de zinnen die echte mensen gebruiken zijn "doesn't fit on my printer", "split it in sections", "cut it to fit on my printer", "printable in 2 pieces, connect together with dovetail" en "Prusa Mini compatible" (GEZIEN, reacties hierboven). Dat zijn zoekwoorden voor de hulppagina en de winkeltekst; niet nagegaan of ze er al in staan.
- **Wie schaalt, verliest:** 5 van de 25 schaalden kleiner en meldden nadelen ("the stand at 85% won't fit", Design Moon Lamp, 23 jan 2022). Dat is een eerlijk verkoopargument voor snijden op ware grootte.
- **De mensen met een te klein bed zitten bij lampen, helmen, maskers en draken** (lamp 14, mask 12, dragon 14 van de 106 brede treffers) (GEZIEN). Voor wie later beeld of tekst voor Click Cuts maakt.

Bronnen: Printables-API `api.printables.com/graphql/` (`searchPrints2` gratis en betaald, `comments`), MakerWorld `makerworld.com/api/v1/search-service/select/design2`; alles met curl, di 1 dec ±04:30 tot 05:05 NL. Voorbeelden: [Ray gun prop](https://www.printables.com/model/186045), [Mandalorian-helm](https://www.printables.com/model/527750), [Incastro](https://www.printables.com/model/56992). Etsy, Cults3D en Reddit niet gemeten (gaven eerder 403).

---

## Kans 12: een betaalde speling-kalibratie voor beweegbare prints (testprint plus rekenhulp die zegt welke speling jouw printer nodig heeft, zoals Califlower van Vector 3D), voortbouwend op onze testblokken op Printables en Click Joints Pro (di 1 dec, run ±03:55 NL)

**Cijfer: 2 van 10.** Nee. Het idee kwam uit een nieuwe meting: ik zette alle betaalde modellen op Printables op volgorde van makes om te zien waar betaald wél verkoopt. Daar staat één printgereedschap hoog: Califlower van Vector 3D, een kalibratieprint plus rekenblad voor maat en scheefstand ($6, 59 makes, 1.806 likes). Wij hebben al twee speling-testblokken op Printables en een add-on waarin je speling instelt, dus een betaalde "speling-kalibratie" lijkt een kleine stap. Maar de vraag naar spelingtests is gratis: de grootste heeft 77.207 downloads op Printables en 14.070 op MakerWorld, en de enige betaalde spelingtest (Pin Tolerance Tester, $8) heeft 0 makes. Califlower verkoopt omdat het een echt rekenprobleem oplost (scheefstand omrekenen naar firmwarewaarden) en omdat Vector 3D een bekend kanaal heeft. Speling meten kan iedereen met een gratis blokje en zijn ogen. Wij hebben geen printer om de rekenhulp te ijken, en onze testblokken hebben samen 1 download.

Waarom deze kans: geen eerdere kans keek naar printgereedschap om de printer af te stellen (grep op calibrat, kalibratie, tolerance en Califlower in `onderzoek/`: niets, alleen kans 3 over Click Cuts als webtool). Nieuw bewijs: de eerste volledige lijst van betaalde Printables-modellen op makes (zie de bijvangst).

### Hoe gemeten (GEZIEN, di 1 dec ±03:55 tot 04:10 NL)
- Printables-API `morePrints` (betaald, op volgorde van makes): 2.130 betaalde modellen met 1 of meer makes, samen 7.663 makes; de lijst is volledig voor 2 of meer makes (1.170 modellen, 6.704 makes); de staart met 1 make is afgebroken. `onderzoek/zoeker/data/printables-betaald-alles-op-makes-2026-12-01.tsv`, script `printables-betaald-alles-script.py`. Let op: Printables toont bij betaalde modellen geen downloads, alleen makes en likes.
- Printables-API `searchPrints2` (6 termen: tolerance test, clearance test, print in place tolerance, tolerance gauge, fit test, calibration; gratis en betaald; 446 modellen): `kalibratie-printables-2026-12-01.tsv`, script `kalibratie-printables-script.py`.
- Printables `print` en `userModels` voor Califlower, Calilantern en ons eigen account; MakerWorld-zoek-API (tolerance test, 1.662 treffers); Gumroad-zoek-API (3 termen).

### De vraag
- **Spelingtests zijn gewild, maar gratis.** Printables: 260 gratis modellen met tolerantie, speling of fit test in de naam, samen 281.551 downloads. Top: Complete 3D Printer test all in one 98.336, Clearance Tolerance Test (3DMakerNoob) 77.207, Print in Place Tolerance Test (Windrose) 8.799 (GEZIEN). MakerWorld: All In One Calibration Test 44.746 downloads, Clearance tolerance test 14.070, Multi-Type Tolerance Test 3.100 (GEZIEN).
- **Nieuwe spelingtests komen niet meer boven:** de 43 uit 2026 op Printables hebben een mediaan van 3 downloads (GEZIEN). De markt is vol.
- **Betaald:** bij de 6 zoektermen zijn er 10 betaalde treffers op Printables; alleen de twee van Vector 3D hebben makes. Pin Tolerance Tester (InmarketSystems, $8, aug 2024) 0 makes, Hex Bit Holders + Fit Test ($5, nov 2026) 0 makes (GEZIEN). In de hele betaalde lijst staan in de categorie Test Models 5 modellen met samen 86 makes, waarvan 75 van Vector 3D (GEZIEN).
- **Gumroad:** bij calibration stl, tolerance test en 3d printer calibration geen enkele kalibratieprint met een beoordeling; het dichtst erbij zijn printprofielgidsen van Krak Fox Studios ($12 tot $19, 3 en 4 beoordelingen) (GEZIEN).
- Geen forumvragen gezocht (reddit.com gaf eerder 403).

### Het aanbod
1. **Califlower Mk1 van Vector 3D** ($6, 59 makes, 1.806 likes, 144 reacties; maat en scheefstand in XY met een rekenblad). Er is een Mk2 met een webcalculator, alleen in hun eigen webwinkel en duurder; Printables-kopers krijgen korting. Grote speler in deze nis (GEZIEN). Hoeveel abonnees het YouTube-kanaal van Vector 3D heeft, kon ik niet lezen.
2. **Calilantern Mk1 van Vector 3D** ($10, 16 makes, 336 likes; alle drie de vlakken, 30 pagina's uitleg; Mk2 ook in de eigen winkel) (GEZIEN).
3. **Clearance Tolerance Test van 3DMakerNoob** (gratis, 77.207 downloads, 995 makes, juni 2024): de standaard voor speling, en gratis (GEZIEN).

### Waarom wij zouden winnen
Geen voordeel. Het enige wat wij hebben is dat de uitkomst (bijvoorbeeld "zet 0,20 mm") direct in Click Joints Pro past. Maar Pro heeft die keuze al, en een gratis blokje geeft hetzelfde getal. Califlower verkoopt rekenwerk dat je niet met je ogen doet (scheefstand naar firmwarewaarden); bij speling kijk je gewoon welk pinnetje los draait. En een kalibratietool die niemand van ons heeft geijkt op een echte printer, verkopen we niet eerlijk. Zonder printer krijgt dit een lager cijfer.

### Hoe we de kopers bereiken
- Ons Printables-account (Thijs (Dortus)): 3 modellen, samen 1 download, 0 volgers (GEZIEN, `userModels`, 1 dec 04:00). Het nieuwe Pin Tolerance Test Block van 30 nov staat op 0.
- YouTube: ±9.400 weergaven in totaal (GEZIEN in de lat), gericht op Blender, niet op printer afstellen (GOK).
- Bereik: een paar tientallen mensen in 3 maanden (GOK).

### Bouwtijd
1 tot 2 dagen voor een testprint met 6 spelingen en een rekenpagina op dortus.com (GOK). Kan binnen 2 weken, maar ijken kan niet zonder printer.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: €0 (zoals Pin Tolerance Tester: 0 makes in 2 jaar).
- Midden: €15 (5 verkopen van €3 via Printables of Gumroad).
- Hoog: €120 (30 verkopen van €4, als een gratis versie 1.000+ downloads haalt en 3% koopt; onze huidige blokken halen 1 download).

### Stopregel
Alleen opnieuw bekijken als (a) er een printer of vaste tester komt die de rekenhulp ijkt, én (b) een betaalde spelingtest van een maker zonder groot kanaal ergens 20+ makes of verkopen haalt. Zolang de spelingtest van 3DMakerNoob gratis 77.000 downloads heeft, niet doen.

### Bijvangst (geen kans, wel bruikbaar)
- **Waar betaald wél verkoopt op Printables (nieuw, voor iedereen die een product kiest):** de top 10 van alle betaalde modellen heeft samen 742 makes. Plek 1, 3 en 4 zijn van soozafone, de maker van Dummy 13: Dragon action figure ($4,90, 120 makes), PAM (Poseable Artist's Model) ($6,30, 85) en M13 THOR mecha kit ($8,40, 82). McGybeer: Articulated Dragon ($5, 34) en Articulated Racoon ($5, 30). Beweegbare figuren verkopen dus wel betaald op Printables, maar bij makers die al een groot gratis publiek hebben (Dummy 13: 334.545 downloads, kans 11). Per categorie: Action Figures & Statues 218 betaalde modellen met makes, samen 898 makes, maar maar 12 met 10+ (GEZIEN).
- **Schuimpijl-blasters** zijn de categorie waar betaald het best werkt: Outdoor Toys, 64 modellen, 838 makes, 32 met 10+; bijna allemaal van één maker, Leedle Dynamics ($3,50 tot $5,60, tot 54 makes per model) (GEZIEN). Niet voor ons: mechaniek die je moet testen.
- **Grote functionele behuizingen** verkopen voor $8 tot $22: Modular 10" Server Rack 108 makes, BeamCase 56, NAS CASE 6-bay 30, ATX PC Case "180 x 180 mm print volume!" 28 (GEZIEN). Dat laatste laat zien dat "past op een klein bed" een verkoopargument is; voor de etalage van Click Cuts (idee, niet getoetst).
- **Voor de hoofdchat:** onze 3 modellen op Printables hebben in 4 dagen samen 1 download. Wie Printables als bereik voor Pro wil gebruiken, heeft daar nu niets.

Bronnen: Printables-API `api.printables.com/graphql/` (`morePrints` betaald op makes, `searchPrints2`, `print`, `userModels`), [Califlower op Printables](https://www.printables.com/model/682023), [Calilantern op Printables](https://www.printables.com/model/900441), MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Gumroad `gumroad.com/products/search`; alles met curl, di 1 dec ±03:55 tot 04:10 NL. YouTube gaf geen abonneetal; Etsy, Cults3D en Reddit niet gemeten (gaven eerder 403).

---

## Kans 11: een gewrichtenpakket voor ontwerpers (losse klik- en kogelgewrichten in maten, als STL en STEP, om in je eigen beweegbare figuur te zetten), gemaakt met Click Joints Pro (di 1 dec, run ±02:54 NL)

**Cijfer: 2 van 10.** Nee. Het idee: niet zelf figuren maken, maar de gewrichten zelf verkopen aan mensen die figuren ontwerpen in Fusion, Tinkercad of Onshape en geen Blender gebruiken. Click Joints Pro maakt die gewrichten al; een pakket in vaste maten is snel te maken. Maar er is geen betaalde vraag: op Printables staan 4 betaalde modellen met kogelgewricht of articulatie in de naam, samen 0 makes, en op Gumroad heeft geen enkel los gewrichtenpakket een beoordeling. Losse gewrichten zijn gratis en vooral mechanisch (camerahouders, telefoonhouders, PTFE-geleiders). Wie beweegbare figuren ontwerpt, pakt de gewrichten van Dummy 13: die zijn gratis en zijn de standaard geworden ("Dummy 13 joints" staat in de naam van andere figuren). Daar staat niets tegenover dat wij beter doen.

Waarom deze kans: geen eerdere kans keek naar gewrichten als los product voor andere ontwerpers (grep op joint kit, parts library en gewrichtset in `onderzoek/`: niets). Kans 1, 4 en 9 gingen over hele figuren, kans 8 over beweegbaar maken in opdracht.

### Hoe gemeten (GEZIEN, di 1 dec ±02:54 tot 03:00 NL)
- Printables-API (`searchPrints2`, gratis en betaald, 17 zoektermen, 3.154 modellen): `onderzoek/zoeker/data/gewrichten-printables-2026-12-01.tsv`, script `gewrichten-printables-script.py`.
- MakerWorld-zoek-API (ball joint, joint kit, articulated joint; 1.323 resultaten, 223 losse gewrichtonderdelen zonder dier of figuur in de naam): `gewrichten-makerworld-2026-12-01.tsv`. De API geeft maar een deel van de treffers, op relevantie (GOK: medianen te gunstig).
- Thangs-zoek-API (5 termen, 859 resultaten), Gumroad-zoek-API (10 termen, 9 bovenste per term).

### De vraag
- **Gratis wel, betaald niet.** Printables: 433 gratis modellen met kogelgewricht, articulatie of swivel in de naam (zonder slangen, draken en flexi), samen 107.740 downloads; maar de top is mechanisch: Snap-fit ball joint with locking nut 11.097, Generic lockable ball joint 6.758, Lockable Ball Joint 4.308 (GEZIEN).
- **Echte "pakketjes" om te hergebruiken zijn klein:** 81 gratis generieke gewrichtonderdelen (universal, parametric, library, kit, connector) met samen 31.975 downloads; in 2026 20 nieuwe met een mediaan van 21 downloads (GEZIEN). Voorbeelden: Open Source Universal Ball Joint (to reuse!) 2.994 sinds 2022, Ball Joint (with parametric Fusion 360 source) 1.362, The Perfect 3D-Printed Ball Joint 961 (GEZIEN).
- **Betaald:** 4 betaalde modellen met kogelgewricht of articulatie in de naam op Printables, 0 makes. Van alle 635 betaalde treffers op deze termen (vooral scharnieren voor dozen en printerdeuren) hebben er 18 een make, samen 27 (GEZIEN).
- **Thangs:** 28 treffers met gewricht in de naam, 16 betaald, samen 126 downloads, waarvan 120 voor één octopus (GEZIEN). Een betaald "Flexi Articulator Tool" van Granite Studio ($4,50, feb 2026) heeft 5 downloads (GEZIEN).
- **Gumroad:** wat bij "ball joint" verkoopt is VRChat (SleightlyBall System 216 beoordelingen, $12; Spring Joint Ball Pack 50, $8), geen printonderdelen. Bij "articulated joints" alleen hele figuren (Arkevz Studios 2 tot 18 beoordelingen, fan-art van merken) en CatPin (88). Geen enkel los gewrichtenpakket voor printen met een beoordeling (GEZIEN).
- **De standaard is gratis:** op Printables staan 1.205 gratis Dummy 13-modellen met 1.975.398 downloads (meting kans 1, 30 nov); 28 daarvan zijn losse gewrichten, upgrades of TPU-delen (253.818 downloads, waarvan Dummy 13 Joints+ 4.773 en multi joints for Dummy 13 2.306) (GEZIEN). Op MakerWorld staat "Dragon Poseable Action Figure Kit Card (Dummy 13 joints)": andere ontwerpers bouwen op die gewrichten (GEZIEN).
- Geen forumvragen gezocht (reddit.com gaf eerder 403).

### Het aanbod
1. **Dummy 13 van soozafone** (gratis, 334.545 downloads, 3.096 makes, v1.0 mei 2025): de gewrichten die iedereen hergebruikt. Grote speler, en gratis (GEZIEN).
2. **BasementLAB, Snap-fit ball joint with locking nut** (gratis, Printables 11.097 en MakerWorld 5.579, okt 2026): het populairste losse gewricht, mechanisch (GEZIEN).
3. **Open Source Universal Ball Joint en de OpenSCAD- en Fusion-varianten** (gratis, 700 tot 3.000 downloads): parametrisch, dus elke maat zelf te maken (GEZIEN).
Betaald bestaat in deze hoek niets wat verkoopt.

### Waarom wij zouden winnen
Geen voordeel. Onze gewrichten stoppen waar de botten stoppen omdat Pro de rig leest; als los onderdeel in een CAD-programma valt dat weg en blijft een gewoon kogelgewricht over, waarvan er gratis en parametrisch genoeg zijn. Testen op speling kunnen we niet zonder printer, terwijl de klacht bij beweegbare figuren juist de pasvorm is (kans 8).

### Hoe we de kopers bereiken
Alleen ons Printables-account (testblok Ball Joint Tolerance Test: 1 download in de API, GEZIEN 30 nov) en YouTube (±9.400 weergaven totaal, GEZIEN in de lat). Ontwerpers in Fusion en Onshape kijken niet naar een Blender-kanaal (GOK). Bereik: tientallen mensen, niet honderden.

### Bouwtijd
2 tot 3 dagen voor een pakket van 5 maten kogel- en scharniergewrichten in STL en STEP (GOK). STEP uit Blender vraagt een omweg (kans 6 van Zoeker 1). Kan binnen 2 weken.

### Verwachte opbrengst eerste 3 maanden (GOK)
- Laag: €0 (zoals de 4 betaalde op Printables: 0 makes).
- Midden: €20 (5 verkopen van €4 via Gumroad en Printables).
- Hoog: €150 (30 verkopen van €5, als een gratis versie op Printables 1.000+ downloads haalt en 3% koopt).

### Stopregel
Dit wordt pas iets als een betaald gewrichtenpakket voor figuren (niet voor dozen of houders) ergens 50+ verkopen of beoordelingen heeft, of als Printables-bezoekers in reacties om maten of STEP-bestanden van gewrichten vragen. Zolang Dummy 13 gratis de standaard is, niet doen.

**Bijvangst voor Pro (geen nieuwe kans):** "Dummy 13 joints" is een merk geworden dat andere ontwerpers in hun titel zetten. Een etalagetekst of filmpje van Pro kan laten zien dat je in Pro elk figuur beweegbaar maakt zonder de Dummy 13-gewrichten na te bouwen (idee, niet getoetst).

Bronnen: Printables-API `api.printables.com/graphql/`, MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Thangs `thangs.com/api/models/v3/search-by-text`, Gumroad `gumroad.com/products/search` (alles met curl, di 1 dec ±02:54 tot 03:00 NL); [Dummy 13 v1.0](https://www.printables.com/model/981111); Flexi Articulator Tool: Thangs-model 1517992. Etsy, Cults3D en Reddit niet gemeten (gaven eerder 403).

---

## Kans 10: beweegbare figuren als kit card (alle delen op één plat raam, losbreken en in elkaar klikken, zoals een modelbouwdoos) als STL, met gewrichten uit Click Joints Pro (di 1 dec, run ±01:55 NL)

**Cijfer: 3 van 10.** Nee voor nu. Het idee: een kit card is een plat raampje met alle onderdelen eraan, in één keer te printen zonder steun; je breekt de delen los en klikt ze in elkaar. Die vorm is razend populair en een beweegbaar figuur past er precies in: Click Joints Pro maakt de klikgewrichten, en de delen op een raam leggen ligt dicht bij wat Click Cuts al doet. De vraag is echt groot: op Printables staan 1.323 gratis kit cards met samen 1,7 miljoen downloads, en nieuwe kit cards uit 2026 halen een mediaan van 60 downloads tegen 11 voor een gewoon model. Maar weer betaalt bijna niemand op onze plekken: 30 betaalde kit cards op Printables hebben samen 6 makes, op Gumroad heeft de beste 2 beoordelingen. Het geld zit bij één nieuwe maker op Patreon (Kadis EDR, sinds april 2026, 210 betaalde leden voor een licentie om prints te verkopen), en Patreon hebben we niet. Een kit card staat of valt met de speling tussen de delen, en die kunnen wij zonder printer niet testen; dat verlaagt het cijfer.

Waarom deze kans: geen van de 9 eerdere kansen keek naar kit cards (grep op kit card en sprue in `onderzoek/`: alleen bijvangst in ruwe data, plus Rego Kit Card in de Superhive-meting van Vera, 10+). Nieuw bewijs ten opzichte van kans 1 en 4: een vorm waarin een figuur van ons zich zou onderscheiden, en een maker die er in 7 maanden een betaald publiek mee bouwde.

### Hoe gemeten (GEZIEN, di 1 dec ±01:35 tot 01:55 NL)
- Printables-API (`searchPrints2`, gratis en betaald, 7 zoektermen, 1.488 resultaten; 1.353 met kit card of sprue in de naam): `onderzoek/zoeker/data/kitcard-printables-2026-12-01.tsv`, script `kitcard-printables-script.py`.
- MakerWorld-zoek-API (`search-service/select/design2`, kit card en kitcard, 696 resultaten, 659 met kit card in de naam): `kitcard-makerworld-2026-12-01.tsv`. Let op: de API gaf maar 696 van de 2.403 treffers terug, gesorteerd op relevantie, dus de MakerWorld-medianen zijn te gunstig (GOK).
- Thangs-zoek-API (3 termen, 171 kit cards): `kitcard-thangs-2026-12-01.tsv`. Gumroad-zoek-API (5 termen, 328 producten). Patreon-zoek-API (5 termen, 151 campagnes) en de campagne-API voor de drie kit card-makers.

### De vraag
- **Printables, gratis:** 1.323 kit cards, samen 1.696.496 downloads en 13.873 makes. Bovenaan Jeep Kit Card 52.005, Star Wars B1 Battle Droid 50.935, BD-1 Droid 50.475, AT-ST 45.825, Snowflake TIE Fighter Kit Card Ornament 45.389 (sep 2026) (GEZIEN).
- **Nog altijd groot in 2026:** 216 nieuwe gratis kit cards, mediaan 60 downloads (162 zonder de ene maker die in november 54 auto's plaatste: mediaan 70,5); in kans 7 haalde een gewoon model in 2026 een mediaan van 11 (GEZIEN). Op MakerWorld haalden 229 kit cards uit 2026 in de steekproef een mediaan van 537 downloads, geen enkele op 0 (GEZIEN, maar scheef, zie boven). Ter vergelijking: een gewoon MakerWorld-model van mei tot aug 2026 haalde mediaan 6 (GEZIEN, `onderzoek/verkenner/voorstellen/makerworld.md`).
- **Beweegbare figuren op een kit card bestaan, maar bijna alleen als Dummy 13:** 24 van 659 MakerWorld-kit cards zijn een figuur of robot, samen 284.345 downloads, en de top 8 is vrijwel allemaal Dummy 13 (Vasichkin V1 Kit Card 119.935, The3dprintlab V0.5 38.419, Vasichkin V3 36.487). Een eigen beweegbaar figuur op een kit card: BRICK Action Figure 4.643 (GEZIEN). Het gat is dus een eigen beweegbaar figuur in deze vorm.
- **Betaald, op plekken die wij hebben:**
  - Printables: 30 betaalde kit cards (Galactic Armory $3,50, The Kit Card Guy met commerciële licentie, enkele losse), samen **6 makes** (GEZIEN).
  - Thangs: 115 betaalde kit cards, samen 1.067 downloads, de beste 181 (10xspace.lab Jeep Kit-Card) en Galactic Armory 43 tot 77 per model (GEZIEN).
  - Gumroad: 2 kit cards in de naam, de beste 2 beoordelingen voor $2 (Keller Makes Things) (GEZIEN).
- **Waar het geld wel zit:** Kadis EDR op Patreon, gestart 14 apr 2026, nu 210 betaalde leden van 1.545 (GEZIEN, campagne-API). Lagen: $3 (prints voor jezelf), $6 (prints verkopen), $16 (licentie plus meebeslissen over een Pokémon-ontwerp per maand) (GEZIEN). GOK op de omzet: 210 × gemiddeld $5 tot $7 ≈ $1.050 tot $1.470 per maand. Kadis zet de modellen gratis op MakerWorld (43 kit cards, 37.298 downloads) en verkoopt alleen de licentie. The Kit Card Guy: 80 leden, 0 betaald (GEZIEN).

### Het aanbod (de 3 sterkste)
| Maker | Wat | Prijs | Bewijs | Laatste update |
|---|---|---|---|---|
| [Kadis EDR](https://www.patreon.com/KadisEDR) | kit cards, ook Pokémon (fan-art), gratis op MakerWorld | Patreon $3, $6, $16 per maand | 210 betaalde leden in 7,5 maanden (GEZIEN) | MakerWorld nov 2026 (GEZIEN) |
| Galactic Armory | Star Wars-voertuigen als kit card | $3,50 per model op Printables en Thangs, Patreon sinds 2020 | Thangs 43 tot 77 downloads per model, Printables samen 6 makes (GEZIEN); aantal betaalde leden verborgen | jun 2026 (GEZIEN) |
| planes01 en PB94 | vliegtuigen als kit card, gratis, vaak Exclusive op MakerWorld | gratis (punten) | 27 modellen 233.503 en 36 modellen 188.700 downloads (GEZIEN) | 2026 (GEZIEN) |

Grote spelers: geen bedrijf, wel een gratis muur. En een groot deel leunt op merken: 38% van de MakerWorld-downloads gaat naar titels met een merk of film (Star Wars, Jeep, DeLorean, Pokémon, Dummy 13) (GEZIEN, eigen woordlijst, ruwe telling). Dat mogen wij niet verkopen.

### Waarom wij zouden winnen
Half voordeel. Click Joints Pro maakt de gewrichten, en kit card plus beweegbaar figuur is een lege plek naast Dummy 13. Maar een kit card verkoopt op twee dingen die wij missen: een foto van het losgebroken en in elkaar geklikte figuur, en een speling die in één keer klopt op een gewone printer. In de reacties van kans 8 gingen de klachten bij beweegbare figuren juist over te losse of te strakke gewrichten. Wij hebben geen printer om dat te testen, en geen beeldhouwer zonder AI voor een eigen figuur.

### Hoe we de kopers bereiken
- Ons Printables-account: 314 downloads van het testblok in totaal (GEZIEN 22 nov, kans 3). Een kit card haalt daar in 2026 een mediaan van 60 downloads, dus een gratis kit card zou bereik geven, geen geld (GOK op de mediaan).
- Gumroad: geen Discover vóór $100 omzet (kans 3). YouTube ±9.400 weergaven in totaal (opdracht Zoeker). Patreon en MakerWorld: geen account, en een nieuw account van Thijs mag niet.
- Conclusie: zonder Patreon geen betaalpad dat bewezen werkt; met onze kanalen GOK 0 tot 20 kopers.

### Bouwtijd
GOK 1 tot 2 weken voor een eerste figuur op een kit card (figuur maken, gewrichten met Pro, raam met aanspuitpunten, platte print zonder steun), maar dan ongetest. Kan dus binnen 2 weken, alleen niet op het niveau van de beste concurrent (die laat een geprint exemplaar zien).

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (gratis muur, niemand vindt een betaalde kit card op Gumroad; Printables betaald gaf 30 modellen samen 6 makes).
- Midden: $60 (20 verkopen à $3 op Printables, Thangs en Gumroad samen, zoals Galactic Armory op Thangs ±50 per model).
- Hoog: $900 (alleen met een Patreon-licentielaag zoals Kadis: GOK 50 betaalde leden à $6 gedurende 3 maanden; vraagt een nieuw account van Thijs, dus nu buiten bereik).

### Stopregel
Dood zolang we geen printer hebben: een kit card met een speling die niet klikt, krijgt meteen slechte reacties, en de vorm draait om "breek los en klik in elkaar". Opnieuw bekijken met een hoger cijfer als (a) er een printer of een tester met printer komt (zie kans 6), en (b) Thijs ooit een Patreon toestaat; dan is Kadis (0 naar 210 betaalde leden in 7,5 maanden) het voorbeeld.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de bouwer van Click Joints Pro (geen opdracht, alleen een gegeven):** "kit card" als uitvoer bestaat in Blender al als Rego Kit Card ($24, 10+ op Superhive, Vera nov 2026), met "automatic joints, nozzle-true tolerances, sprue frames". Het is dus een functie die een concurrent al verkoopt; staat nog niet in `organisatie/lat/`. Alleen bouwen als de lat van Pro het als gat noemt (regel 10).
- **Kerst nu:** kerst-kit cards lopen goed (Snowflake TIE Fighter Ornament 45.389 sinds sep 2026, Gingerbread House 18.200, Mini Gingerbread House op MakerWorld 13.402 downloads en 7.415 prints) (GEZIEN). Een gratis merkvrije kerst-kit card op ons Printables-account zou bereik geven, maar dat is marketing en valt onder `marketing/STOP`.

Bronnen: Printables-API `api.printables.com/graphql/`, MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Thangs `thangs.com/api/models/v3/search-by-text`, Gumroad `gumroad.com/products/search`, Patreon `patreon.com/api/search`, `patreon.com/api/campaigns?filter[vanity]=KadisEDR` en `patreon.com/api/campaigns/15856373?include=rewards` (alles met curl, di 1 dec ±01:35 tot 01:55 NL); [Kadis EDR](https://www.patreon.com/KadisEDR), [The Kit Card Guy](https://www.patreon.com/TheKitCardGuy). Etsy en Cults3D niet gemeten (gaven eerder 403).

---

## Kans 9: printbare kogelgewrichtpoppen (BJD, "ball-jointed dolls") als STL, met gewrichten uit Click Joints Pro (di 1 dec, run ±00:55 NL)

**Cijfer: 2 van 10.** Nee. Het idee: een BJD is een pop die bestaat uit kogelgewrichten, precies wat Click Joints Pro maakt. Een printbaar BJD-lichaam (basis plus een paar hoofden) als STL verkopen op onze Gumroad, of als gratis basis op Printables met een betaalde versie ernaast. De vraag groeit echt: op MakerWorld kwamen er in 2026 249 BJD-modellen bij tegen 40 in heel 2025. Maar er gaat bijna geen geld in om op plekken die wij hebben: op Gumroad heeft het beste printbare BJD-bestand 1 beoordeling, op Thangs halen 24 betaalde BJD-modellen samen 8 downloads, op Printables staat er 1 betaald. Het geld zit op Etsy en bij één maker op Patreon (Aelith, 310 betaalde leden), allebei plekken waar we geen account hebben. En een BJD verkoopt op het gezicht en op foto's van een echte geprinte pop; wij hebben geen beeldhouwer zonder AI en geen printer. Dat verlaagt het cijfer.

Waarom deze kans: BJD staat nergens als kans in `onderzocht.md`, `verkenner/kansen/`, `kansen.md` of kans 1 tot 8; alleen r/BJD als plek voor marketing "pas met een echte print". Het is de enige figuurwereld waar het kogelgewricht zelf het product is.

### Hoe gemeten (GEZIEN, di 1 dec ±00:30 tot 00:55 NL)
- Printables-API (`searchPrints2`, gratis en `paid:paid`, 9 zoektermen), Thangs-zoek-API (`search-by-text`, 5 termen, 1.459 resultaten), MakerWorld-zoek-API (`search-service/select/design2`, 3 termen, 1.264 resultaten), Gumroad-zoek-API (8 termen) en Patreon-zoek-API (`api/search`, 9 termen, 252 campagnes) plus de campagne-API voor de grootste. Alleen modellen met bjd of ball jointed doll in de naam tellen mee.
- Ruwe lijsten: `onderzoek/zoeker/data/bjd-modelsites-2026-12-01.tsv` (Printables, Thangs, MakerWorld, Gumroad) en `patreon-bjd-2026-12-01.tsv`; scripts `printables-bjd-script.py`, `thangs-bjd-script.py`, `patreon-zoek-script.py`.
- Etsy, Cults3D en Reddit gaven 403; niet omzeild. Juist daar zit volgens de makers zelf de verkoop, dus het belangrijkste deel van de vraag kon ik niet meten.

### De vraag
- **Groeit, maar klein en gratis (GEZIEN, MakerWorld):** 290 BJD-modellen, 1 uit 2024, 40 uit 2025, 249 uit 2026. Samen 20.307 downloads en 8.229 prints. Mediaan per model: 2025 31,5 downloads, 2026 13, sinds juni 2026 9. Grootste: Homemade BJD 1.349 downloads (sep 2025), BJD 1/6 Bodhisattva Body 1.196 (jun 2026), Bjd Male Boy version 753 (mei 2026). Veel van de groei is Chinees en veel is toebehoren (stoeltjes, kleerhangers, standaards).
- **Printables (GEZIEN):** 35 BJD-modellen, grootste "BJD body, Smart doll compatible" van Flickerwizz 2.292 downloads (sep 2024), daarna 1.247 en 1.053. Betaald: 1 model (Shira, Articulated Fairy Safira, $17, aug 2026, 4 likes).
- **Thangs (GEZIEN):** 54 BJD-modellen, 24 betaald of voor leden, samen 8 downloads. Psychonautic zet zijn poppen er voor $25 tot $38 neer: 0 tot 1 download per pop.
- **Gumroad (GEZIEN):** 7 printbare BJD-bestanden ($15 tot $45, € 30). Meeste beoordelingen: 1 (Chara-Printers, Mileena, € 30). De BJD-producten met beoordelingen op Gumroad zijn VRChat-avatars, geen printbestanden.
- **Patreon (GEZIEN, campagne-API):** 22 campagnes over BJD. De enige grote voor printers is Aelith: 310 betaalde leden van 1.376, sinds 2019, lagen $10 en $15, "BJDs and BJD Accessories for you to print, customize, and sell", met Etsy als tweede inkomen. Daarna Winzerdoll 7 betaald, Psychonautic 3, Thanatoys 1. Ter vergelijking: Flexi Factory 7.389 (kans 4).
- **Waar de verkoop wel zit (DERDEN, de makers zelf):** Psychonautic: "I design and sell ball jointed dolls on Etsy" (patreon.com/psychonautic); Aelith: "Patreon and etsy are my only source of income" (patreon.com/Aelith). Op Upwork bestaat een dienst "Custom Articulated 3D Models & BJD Dolls for 3D Printing" (upwork.com, via zoekmachine, aantal niet te zien).

### Het aanbod (de 3 sterkste)
1. **Aelith (Patreon en Etsy):** 310 betaalde leden à $10 tot $15, dus GOK ±$3.000 tot $4.600 per maand bruto. Mét verkooplicentie. Al jaren de vaste naam.
2. **Gratis makers op MakerWorld en Printables:** Flickerwizz (Smart Doll-compatibele lichamen, 5 modellen boven 300 downloads), munch_beans (MOCHI modulair BJD-systeem 295 en BJD Starter Kit 299, sep tot okt 2026), Shira (Lantea 442 op MakerWorld, betaald $17 op Printables). Een gratis basislichaam bestaat dus al.
3. **Etsy-winkels (Psychonautic, ReekaRose en meer):** niet te meten (403). Eerlijk: daar zitten de grote spelers, en ik weet niet hoe groot.

### Waarom wij zouden winnen
**Geen voordeel dat de koper ziet.** Ons echte pluspunt is dat Click Joints Pro snel nette kogelgewrichten met instelbare speling maakt. Maar een BJD-koper kiest op het gezicht en de lijn van het lichaam (beeldhouwwerk), en op foto's van een geprinte, opgeschuurde, beschilderde pop. Wij hebben geen beeldhouwer zonder AI (regel 5: geen AI-beelden), geen printer en printen niet zelf. Bovendien zijn de meeste BJD's met elastiek geregen, geen klikgewrichten; of klikken bij een pop van 30 cm houdt, weten we niet en mogen we niet beweren.

### Hoe we de kopers bereiken
- Onze kanalen raken deze groep nauwelijks: Printables-testblok 314 downloads (GEZIEN, bord 22 nov), YouTube ±9.400 weergaven in totaal, en Printables zelf is voor BJD een kleine plek (35 modellen, mediaan ver onder 100). GOK: een gratis BJD-basis van ons haalt 50 tot 300 downloads in 3 maanden, net als de mediaan daar.
- r/BJD loopt via het account van Thijs en staat al op "pas met een echte print" (koers.md). Etsy en Patreon vragen een nieuw account: niet zonder Thijs.

### Bouwtijd
GOK: lichaam en gewrichten met Click Joints Pro 3 tot 5 dagen; een hoofd en gezicht van niveau Aelith of Flickerwizz is beeldhouwwerk dat wij niet hebben. Zonder testprint kan het technisch binnen 2 weken, maar niet op het niveau van de beste concurrent (hoofdregel volgorde: eerst etalage op niveau).

### Opbrengst eerste 3 maanden (GOK)
- Laag: € 0 (zoals de 24 betaalde BJD-modellen op Thangs, samen 8 downloads, GEZIEN).
- Midden: € 60 (4 verkopen à $17 op Gumroad, zoals Shira's prijs, met een gratis basis op Printables als lokker).
- Hoog: € 450 (30 verkopen à $15: vraagt een echte geprinte pop op de foto en een plaats op Etsy of Cults3D, dus een ja van Thijs voor een account en een printer).

### Stopregel
Al onderuit: buiten Etsy en één Patreon-maker geen betaalde vraag gevonden, en wij missen beeldhouwer en printfoto. Opnieuw alleen als (a) er een printer of testprint komt (besluit Thijs, `echte-print-2026-11-20.md`) én een gratis BJD-basis van ons op Printables binnen 30 dagen boven 500 downloads komt, of (b) Etsy- of Cults3D-cijfers (DERDEN met link) laten zien dat nieuwe BJD-STL-winkels uit 2026 er 100+ verkopen halen.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor Pro en de Verspreider:** BJD-makers maken lichamen met kogelgewrichten in Meshmixer en ZBrush ("Sculpted this BJD in Meshmixer", BaneNascent op Thangs). De MakerWorld-golf (249 nieuwe in 2026) betekent nieuwe ontwerpers die gewrichten met de hand maken: een gratis-code-mail aan een paar van deze makers past onder de vaste ja, als de hoofdchat zoekt naar mensen die Blender gebruiken.
- **Voor de lat van Pro:** "Smart doll compatible" en vaste maten (1/3, 1/4, 1/6) zijn hier het zoekwoord; maten en schaal noemen in een winkeltekst helpt gevonden worden.

Bronnen: Printables-API `api.printables.com/graphql/`, Thangs `thangs.com/api/models/v3/search-by-text`, MakerWorld `makerworld.com/api/v1/search-service/select/design2`, Gumroad `gumroad.com/products/search`, Patreon `patreon.com/api/search` en `patreon.com/api/campaigns?filter[vanity]=` (alles met curl, di 1 dec ±00:30 tot 00:55 NL); [Aelith](https://www.patreon.com/Aelith), [Psychonautic](https://www.patreon.com/psychonautic), [Upwork BJD-dienst](https://www.upwork.com/services/product/design-custom-articulated-3d-models-bjd-dolls-for-3d-printing-1954486960112069519) (via zoekmachine). etsy.com, cults3d.com en reddit.com gaven 403; niet omzeild.

---

## Kans 8: beweegbaar maken in opdracht voor makers van statische figuren en beelden (dienst of omzetdeling, met Click Joints Pro) (ma 30 nov, run ±23:55 NL)

**Cijfer: 2 van 10.** Nee. Het idee: makers van stilstaande figuren (beelden, bustes, fan-art) laten ons hun model beweegbaar maken met Click Joints Pro, tegen een vast bedrag per model of een deel van de verkoop. Dat bouwt helemaal op onze eigen code en vraagt geen printer van ons. Maar ik vond geen vraag: in 9.331 reacties onder de 150 meest gedownloade stilstaande figuren op Printables vraagt **niemand** om een beweegbare versie. De makers die wel geld verdienen aan beweegbare figuren (kans 4) ontwerpen de gewrichten zelf vanaf het begin. En een verkoopmail aan makers valt niet onder de vaste ja (die geldt alleen voor mails met een gratis code).

Waarom deze kans: nog niet gedaan in `onderzocht.md`, `verkenner/kansen/`, `kansen.md` of kansen 1 tot 7. Kans 1 tot 7 gingen over zelf bestanden verkopen of plaatsen; dit is de enige vorm waarbij wij niet zelf de ontwerper hoeven te zijn.

### Hoe gemeten (GEZIEN, 30 nov ±23:30 tot 23:55 NL)
- Printables-API (`searchPrints2`, met curl): 10 zoektermen (statue, figure, bust, knight, dragon figure, anime figure en meer), 1.469 unieke modellen; 1.334 zonder articulated, flexi, poseable, jointed of print in place in de naam ("statisch"), 135 met ("beweegbaar").
- Van de 150 meest gedownloade statische modellen met reacties alle reacties gelezen (`comments`, tot 500 per model): 9.331 reacties, samen 941.341 downloads. Gezocht op articulat, poseable, posable, movable, jointed, joint(s), flexi, ball joint en "move the arm/leg/head". Ruwe treffers: `onderzoek/zoeker/data/printables-statische-figuren-reacties-beweegbaar-2026-11-30.tsv`, scripts `printables-figuren-zoek-script.py` en `printables-reacties-script.py`.

### De vraag
- **0 van 9.331 reacties vraagt om een beweegbare versie** (GEZIEN). Er zijn 23 treffers bij 8 modellen, maar dat zijn "flexible filament", lijmnaden ("joints") of modellen die al beweegbaar zijn zonder dat het in de naam staat (Dummy 13-harnas, Loftyo). Wie een buste of beeld download, wil een buste of beeld.
- **Beweegbaar trekt wel meer downloads:** modellen uit 2026 in deze set, mediaan 300 downloads bij beweegbaar (n=55) tegen 108 bij statisch (n=354) (GEZIEN). Dat is bereik, geen geld, en het komt door beweegbare ontwerpen, niet door omgebouwde beelden.
- **Ombouw van stilstaand naar beweegbaar bestaat amper als remix:** zoeken op articulated version, articulated remix, poseable remix en articulated conversion geeft 77 remixen met beweegbaar in de naam, mediaan 159 downloads; de grootste zijn remixen van modellen die al beweegbaar waren (Articulated Axolotl Multicolor 88.003, Crystal Night Dragon low poly 28.314) (GEZIEN). "articulated conversion": 1 resultaat.
- **Niemand verkoopt deze dienst zichtbaar:** Gumroad op articulation service, articulated commission, custom articulated: 0 aanbiedingen voor ombouw (GEZIEN, zoek-API). Fiverr en Upwork gaven 403; niet omzeild, dus daar kon ik vraag en prijs niet meten.

### Het aanbod (de 3 sterkste in deze hoek)
1. **De makers zelf.** Flexi Factory (7.389 betaalde leden), Cinderwing3D (6.307) en MatMire Makes (5.056) ontwerpen beweegbaar vanaf de schets (GEZIEN in kans 4). Zij hebben geen ombouw nodig.
2. **Gereedschap om het zelf te doen:** CatPin op Gumroad $21, 88 beoordelingen (GEZIEN 30 nov, staat al in de lat van Click Cuts en Pro), en onze eigen Click Joints Pro. Wie wil ombouwen, koopt het gereedschap, geen dienst.
3. **Freelancers op Fiverr en Upwork:** niet te meten (403).

### Waarom wij zouden winnen
**Geen voordeel bij de koper.** Ons voordeel is snelheid met eigen code, maar dat helpt alleen als er vraag is, en die zag ik niet. Bovendien willen makers die zo'n ombouw zouden kopen eerst een geslaagde print zien; wij hebben geen printer en printen niet zelf, dus dat verlaagt het cijfer. Fan-art (Darth Vader, Batman, Yoda staan bovenaan) mogen we sowieso niet ombouwen en verkopen.

### Hoe we de kopers bereiken
- Makers benaderen kan alleen per mail of bericht. De vaste ja van Thijs (28 nov 10:02) geldt voor mails met een gratis code voor Pro of Click Cuts; een mail die een betaalde dienst aanbiedt, vraagt een nieuwe ja per tekst (regel 4).
- Onze kanalen bereiken deze makers nauwelijks: YouTube ±9.400 weergaven in totaal, Printables 314 downloads van het testblok (GEZIEN, bord en 22 nov). GOK: 30 mails geven 0 tot 2 antwoorden.

### Bouwtijd
Niets te bouwen; per model GOK 1 tot 3 uur ombouw met Click Joints Pro plus renders. Kan binnen 2 weken starten, maar alleen met een ja van Thijs op de mails en een manier van betalen (Gumroad-product "ombouw", of een factuur).

### Opbrengst eerste 3 maanden (GOK)
- Laag: € 0 (geen maker wil het; geen vraag gevonden).
- Midden: € 75 (1 opdracht à € 75).
- Hoog: € 600 (8 opdrachten à € 75, of 1 omzetdeling met een maker met ±1.000 leden; vraagt een testprint die laat zien dat onze gewrichten werken).

### Stopregel
Al onderuit: 0 vragen in 9.331 reacties. Opnieuw alleen als (a) Fiverr of Upwork toch leesbaar wordt en daar 20+ betaalde ombouwopdrachten per maand staan, of (b) een maker zelf om ombouw vraagt na een outreach-mail met een gratis code (dan meldt de hoofdchat dat).

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de etalage van Pro: de klacht bij beweegbare figuren is de pasvorm van de gewrichten.** Uit dezelfde reacties: "the joints are so loose and the toy just falls apart" (Dummy 13-harnas, 24 jul 2024), "the joints being way too hard so had to make a lot of force" en "The shoulder joints were extremely hard to put in" (Loftyo, juli 2026), "Took a lot of sanding the joints to get them to fit" (Batman TAS, 2023) (GEZIEN, zelfde tsv). Te los of te strak is precies wat een instelbare speling oplost. Niet getest; voor de lat van Pro en de schrijver van de winkeltekst, zonder te beweren dat het klikt (regel 5).
- **Loftyo (jul 2026, 9.705 downloads)** kreeg een gebruiker die zelf een versie zonder lijm maakte ("the ball pins are pre-fused into the joints"). Ook dat is een wens die bij Pro past: gewrichten zonder lijm.

Bronnen: Printables-API `api.printables.com/graphql/` (`searchPrints2` en `comments`, met curl op 30 nov ±23:30 tot 23:55 NL), Gumroad-zoek-API `gumroad.com/products/search` (zelfde tijd). fiverr.com, upwork.com en reddit.com gaven 403; niet omzeild.

---

## Kans 7: draagbare grote prints (cosplayhelmen, maskers, protogen- en fursuitkoppen) als STL, al in bedpassende delen gesneden met Click Cuts (ma 30 nov, run ±22:55 NL)

**Cijfer: 2 van 10.** Nee. Het idee: een helm of kop is te groot voor een gewoon printbed, dus wie hem print moet hem in delen snijden; wij verkopen hem kant-en-klaar gesneden (Click Cuts), met pennen en passende naden. Maar betaald verkoopt dit bijna niet: op Printables hebben 215 van 225 betaalde cosplay-, protogen- en fursuitmodellen **nul makes** (samen 22 makes), en alles wat wel loopt is fan-art van een bekend merk (Star Wars, Marvel, Dark Souls). Dat mogen wij niet verkopen. Eigen ontwerpen halen een mediaan van 31 downloads, gratis. Geen beeldhouwer, geen printer (een helm moet passen op een hoofd, dat wil een koper op een foto zien), en geen kanaal naar cosplayers.

Waarom deze kans: Zoeker 1 schreef in kans 4 als bijvangst "cosplayers betalen voor gereedschap, wie een helm print moet hem in delen snijden: dat is Click Cuts". Kans 3 (Click Cuts als webtool) keek naar het gereedschap; dit keek naar het andere eind: de bestanden zelf verkopen. Niet eerder onderzocht in `onderzoek/verkenner/`, `kansen.md` of `kansen-2.md` (grep op cosplay, protogen, fursuit, helmet: alleen die bijvangst en de Armorsmith-meting van Zoeker 1).

### Hoe gemeten (GEZIEN, 30 nov ±22:55 tot 23:20 NL)
- Gumroad-zoek-API (`gumroad.com/products/search`, alle pagina's) met 16 zoektermen (cosplay stl, helmet stl, cosplay helmet, cosplay armor stl, wearable stl, mask stl, props stl, protogen, protogen head, fursuit base, synth head en meer): 750 producten. Ruwe lijst: `onderzoek/zoeker/data/gumroad-cosplay-protogen-2026-11-30.tsv`.
- Printables-API (`api.printables.com/graphql/`, searchPrints2) met 10 zoektermen, gratis (514 modellen) en met het filter `paid:paid` (225 betaalde modellen). Ruwe lijsten: `printables-cosplay-fursuit-gratis-2026-11-30.tsv` en `printables-cosplay-fursuit-betaald-2026-11-30.tsv`, script `printables-zoek-betaald-script.py`.
- Etsy, waar fursuitkoppen en cosplaybestanden het meest verkopen (GOK), geeft 403 met curl (zie kans 1); niet omzeild. Dat is een gat in dit bewijs.

### De vraag
- **Gratis is er veel vraag, maar naar merken (GEZIEN, Printables):** de top 6 gratis draagbare modellen zijn allemaal fan-art: Mandalorian-pak 12.049 downloads, Darth Vader-helm 11.319, Clone trooper-helm 10.820, Dr Doom-masker 7.134, Iron Man-helm 6.101 (scharnierend). Het beste eigen ontwerp: Oni Mask Sculpt 4.710 (Abel Cano Montero, nov 2024). Van 144 draagbare modellen uit 2026 is de mediaan **31 downloads** (Printables in het algemeen 11; skeletten uit kans 5: 233).
- **Betaald nauwelijks (GEZIEN, Printables):** 225 betaalde modellen in deze zoektermen, 215 met 0 makes, samen 22 makes. De beste: Wearable Close Helmet (ridderhelm 16e eeuw, $14, 8 makes, 459 likes, aug 2025) en Chainsaw Man Denji-helm ($13,30, 6 makes). ABYSS ART STUDIO verkoopt complete harnassen van $27 tot $77 (Dark Souls, Berserk, Diablo, allemaal "fan art"), 0 makes. Protogen betaald: 3 modellen; fursuit betaald: 17.
- **Gumroad (GEZIEN):** betaalde draagbare printbestanden met 10+ ratings: 5, en alle 5 merkfiguren: Wicked x Uncle Jessy Magneto-helm $10 (49 ratings; Wicked heeft een licentie van Marvel), Star Lord-pakket $30 (18), Professor X-helm $20 (16), NYMPHA Lucy (Elfen Lied) $20 (18), Dark Fire Designs Bounty Hunting Hermit $7 (15). Wat bij cosplay echt verkoopt op Gumroad zijn geen STL's: Lost Wax foampatronen (bundel $34,99, 636 ratings) en Armorsmith Designer ($40, 566).
- **Protogen- en fursuitkoppen (GEZIEN):** een eigen soort waar geen merk op zit, dus vrij te maken. Maar de printbare koppen zijn gratis: Coela Can't! zet 5 protogens gratis op Gumroad (24, 17, 10, 5, 5 ratings), b0xcat "Protogen head (3d files)" gratis (86 ratings), KOINU reference base gratis (179). Betaald: Snowkat SK3 Protogen $25, 0 ratings; Muridae-kop $12,20, Chimereon-kop $10, beide 0. Op Printables: Tioh zet sinds 2021 tientallen fursuitkoppen gratis neer (beste 1.521 downloads). Het geld in protogens zit in VRChat-avatars (NKD Protogen $40, 362 ratings), niet in printbestanden.

### Het aanbod (de 3 sterkste)
- **Wicked (wickedcomputers)**: licentie van Marvel, samen met Uncle Jessy (YouTube-printkanaal); Magneto $10 met 49 ratings, "Tested and ready for 3D printing" met echte prints. Een merk met licentie; daar kunnen wij niet tegenop.
- **ABYSS ART STUDIO** (Printables, betaald): de grootste in complete harnassen, 10+ sets van $11 tot $77, laatste 20 jul 2026; samen 2 makes. Laat zien hoe weinig betaald loopt, zelfs met mooi werk.
- **Gratis makers** (Christian: Clone troopers 10.820 en 6.916; Tioh: fursuitkoppen; Coela Can't!: protogens). Die zetten de prijs op nul.
Alle sterke modellen hebben foto's van een echte print, vaak op een hoofd.

### Waarom wij zouden winnen
**Geen voordeel.** Al gesneden is fijn, maar de sterke modellen zijn al in delen (Iron Man "Articulated", "Split version V2" Clone trooper-helm van jaztermareal, Tioh in delen), en wie een helm print, kan zelf snijden in zijn slicer (kans 3). Wat kopers hier kiezen is het ontwerp (een bekend merk of een mooi beeldhouwwerk) en het bewijs dat hij op een hoofd past. Wij hebben geen beeldhouwer, geen AI-modellen (regel 5), geen recht op merken, en geen printer en printen niet zelf. Dat laatste weegt hier extra: een helm die niet past, is onbruikbaar.

### Hoe we de kopers bereiken
- **Geen kanaal dat past.** Cosplayers zitten op Reddit, Instagram, TikTok en conventies; furries op Twitter/X, Telegram en Discord. Wij hebben YouTube ±9.400 weergaven in totaal (GEZIEN, bord), Printables 3 modellen met 0 tot 1 download per model in de API (GEZIEN 30 nov 22:00, kans 6), Gumroad zonder Discover tot $100 omzet.
- GOK: een eigen helm gratis op Printables haalt de mediaan van 31 downloads in een paar maanden; 1% klikt naar een betaald pakket = 0 tot 1 koper.

### Bouwtijd
GOK 1 tot 2 weken per eigen helm of kop (ontwerp of aankoop van een vrij basismodel, snijden met Click Cuts, renders, keuring). Kan binnen 2 weken, maar zonder beeldhouwer wordt het ontwerp zwak, en zonder testprint weet niemand of hij past.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals 215 van 225 betaalde modellen op Printables).
- Midden: $25 (2 eigen helmen à $12, samen 2 verkopen; de beste betaalde ridderhelm op Printables haalde 8 makes in 15 maanden, GOK 25 tot 120 kopers bij 3 tot 15 kopers per make uit het Lucky 13-verhaal, en dat is de top).
- Hoog: $300 (één helm slaat aan als de ridderhelm: 25 kopers × $12). Rekensom kans daarop: 1 van 225 betaalde modellen haalde dit, dus GOK onder 1%.

### Stopregel
Onderuit door twee feiten: wat verkoopt is fan-art van merken (mogen wij niet), en betaald heeft 96% nul makes. Opnieuw alleen als (a) Etsy te meten blijkt en daar eigen, merkvrije fursuitkoppen of helmen aantoonbaar verkopen (honderden verkopen per winkel, met link), én (b) er een testprint komt (besluit Thijs, `commercie/blender-click-joints/echte-print-2026-11-20.md`). Beide nodig.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de etalage van Click Cuts:** een gratis, merkvrij draagbaar model (bijvoorbeeld een vrije ridderhelm) dat met Click Cuts in delen is gesneden, op ons Printables-account met "gesneden met Click Cuts" en een link, laat precies zien wat Click Cuts doet. Draagbare modellen halen in 2026 een mediaan van 31 downloads tegen 11 gewoon; minder dan een skelet (233), dus voor bereik is kans 5 sterker. Pas zinvol als `marketing/STOP` eraf is.
- **Voor de lat van Click Cuts:** de Iron Man-helm met 6.101 downloads heet "Articulated, Wearable": scharnierende delen in een draagbaar model. Dat is waar Click Cuts (snijden) en Click Joints (scharnieren) samenkomen. Niet nagegaan of een van beide dat al kan.
- Wicked werkt met Uncle Jessy (YouTube) om bestanden te verkopen: een printkanaal als verkoopkanaal. Voor als we ooit een YouTuber met printer zoeken; geld of benaderen ligt bij Thijs.

Bronnen: Gumroad-zoek-API `gumroad.com/products/search` (16 zoektermen), Printables-API `api.printables.com/graphql/` (searchPrints2, gratis en `paid:paid`), Patreon campagne-API (Tioh, snowkat, arkoss: geen campagne gevonden); alles met curl gelezen op 30 nov ±22:55 tot 23:20 NL. Etsy gaf 403; niet omzeild.

---

## Kans 6: meedoen aan de wedstrijden van Printables met beweegbare figuren uit Click Joints Pro, voor bereik en een kans op een printer (ma 30 nov, run ±21:55 NL)

**Cijfer: 3 van 10.** Nee als geldkans: een wedstrijd levert geen contant geld op, alleen een printer (1e plek) of Prusameters (filamenttegoed). Toch het bekijken waard, want de prijs is precies wat ons bij kans 1, 4 en 5 tegenhield: een printer. Printables hield in 2026 al 39 wedstrijden, mediaan 234 inzendingen, en bij minstens 18 daarvan was de 1e prijs een Prusa-printer. Maar bijna elke winnaar print zelf en laat dat zien, de jury weegt "printbaarheid" mee, en zonder printer staan wij met alleen renders achteraan.

Waarom deze kans: niet eerder onderzocht (grep op contest, wedstrijd, competition in `onderzoek/`: alleen andere platformen). Kans 5 vond dat een gratis model op Printables veel bereik kan halen; wedstrijden zijn de plek waar Printables zelf modellen in de etalage zet. En het past bij wat we hebben: ons Printables-account en Click Joints Pro, zonder geld en zonder nieuw account.

### Hoe gemeten (GEZIEN, 30 nov ±21:55 tot 22:30 NL)
- Printables-API (`api.printables.com/graphql/`, veld `competitions` met `results`, `placement`, `printsCount`, `openFrom`, `openTo`, `description`): de laatste 100 wedstrijden (5 apr 2024 tot nu), samen 44.306 inzendingen en 961 winnende of genoemde modellen. Ruwe lijst: `onderzoek/zoeker/data/printables-wedstrijden-winnaars-2026-11-30.tsv`.
- Van de 15 winnaars van een 1e plek met 0 makes de beschrijving gelezen (woorden als printed, tested, prototype).
- Prijzen van de printers op prusa3d.com (productpagina, veld "price"; munt staat er niet bij).

### De vraag (wat is er te winnen, en hoe druk is het)
- **Veel wedstrijden met een printer als prijs (GEZIEN):** in 2026 39 wedstrijden, 11.970 inzendingen, mediaan 234 per wedstrijd (kleinste 58). Bij minstens 18 was de 1e prijs een printer (bij 17 wedstrijden kon ik de prijs niet uit de tekst halen): Original Prusa MK4S kit (prijsveld 709 op prusa3d.com) of Prusa CORE One+ kit; de feestwedstrijd van nu geeft een Prusa CORE One L+ (prijsveld 1999). 2e en 3e plek: 700 tot 2.100 Prusameters (350 = tegoedbon voor 1 rol filament, GEZIEN 8 nov in `onderzoek/verkenner/voorstellen/printables.md`).
- **Nu open (GEZIEN):** Winter Holidays Decorations 2026, inzenden tot 24 dec, al 684 inzendingen (vorig jaar eindstand 2.494); Pimoroni Badgeware Cyberdecks tot 9 dec (91, vraagt hun hardware); MERKUR Mercury Rover tot 6 dec (58, vraagt hun bouwdoos). Rond eind januari komt Valentine's Classics (2026: 1.108 inzendingen) en in maart Easter (825).
- **Beweegbare figuren winnen mee (GEZIEN):** Halloween 2025, 1e plek "Print in Place Fully Articulated Skeleton Hand" van KOGI3D (27.878 downloads). Halloween 2026 had als thema "Make It Move" (372 inzendingen, 1e prijs MK4S kit, en "clear photos or renders" mocht uitdrukkelijk). Over 100 wedstrijden staan 20 beweegbare of flexibele modellen bij de genoemden, vaak van dezelfde makers (KOGI3D, biocraftlab, bigovereasy).
- **De jury kijkt niet naar makes (GEZIEN):** 15 van de 94 winnaars van een 1e plek hadden 0 makes, 23 hooguit 1. Winter Holidays 2024 won met 549 downloads en 0 makes. Een nieuw account zonder volgers kan dus winnen.
- **Maar winnaars printen zelf (GEZIEN):** van die 15 winnaars zonder makes noemen er 9 in hun tekst dat ze printten, testten of een prototype maakten; de rest zegt het niet, maar toont foto's (GOK, niet nagekeken per beeld). Een sponsorwedstrijd (Camera Accessories, aug 2026) eiste "at least one photo of a printed proof-of-concept". De jury van Halloween gaf 15 van de 100 punten voor "Printability & Practicality". Geen enkele winnaar gevonden die alleen renders had.

### Het aanbod (de 3 sterkste tegenspelers)
- **ThorinOakenshield:** 16 keer bij de winnaars in 100 wedstrijden, o.a. 1e plek Easter 2026 (Cute Easter Bunny, 6.959 downloads, 59 makes).
- **KOGI3D:** beweegbare figuren print-in-place, 1e plek Halloween 2025, ook genoemd in Halloween 2026 (Articulated Frankenstein Hand) en Winter 2025 (Articulated Reindeer). Zelfde maker als in kans 5.
- **bigovereasy:** 11 keer bij de winnaars, flexibele modellen (Flexible Baby Carrot Keychain 4.517 downloads).
Alle drie printen zelf en tonen makes. 705 verschillende makers stonden bij de winnaars; het is geen gesloten club, wel een veld van mensen met een printer.

### Waarom wij zouden winnen
**Geen echt voordeel.** Click Joints Pro maakt sneller een figuur beweegbaar, maar de winnaars zijn juist print-in-place (geen in elkaar zetten), eigen ontwerpen en getest op de printer. Wij hebben geen beeldhouwer (en AI-modellen mogen niet, regel 5) en geen printer, dus geen bewijs dat het past. Een open CC-licentie is verplicht (Halloween), dus een ingezonden ontwerp kunnen we daarna niet meer verkopen.

### Hoe we de kopers bereiken
- Ons Printables-account (ThijsDortus) heeft 3 modellen uit 27 tot 30 nov, met 0 tot 1 download per model in de API (GEZIEN 30 nov 22:00; het telt mogelijk met vertraging). Een wedstrijd zet ons model in een galerij met honderden tot 2.500 andere; de genoemde modellen halen een mediaan van 494 downloads, de 1e plekken 1.547 (GEZIEN, maar dat zijn de besten, dus geen maat voor een gewone inzending).
- GOK: een gewone inzending zonder printfoto haalt 50 tot 300 downloads; met "gemaakt met Click Joints Pro" en een link 1 tot 5 bezoeken naar de winkel per inzending.
- Plaatsen doet de hoofdchat (CLAUDE.md regel 4, na keuring door een ander). Een gewonnen printer moet naar een adres; dat geeft alleen Thijs, en of hij dat wil is zijn keus.

### Bouwtijd
GOK 2 tot 4 dagen per inzending (eigen eenvoudig ontwerp, gewrichten met Click Joints Pro, renders, beschrijving, keuring). Kan binnen 2 weken: de feestwedstrijd loopt tot 24 dec.

### Opbrengst eerste 3 maanden (GOK)
- Laag: €0 (renders tussen 2.500 inzendingen met printfoto's, geen plek, enkele downloads).
- Midden: ±$40 contant plus wat filament: 3 inzendingen × 150 downloads = 450 bezoekers van het model, 1% klikt door en 1 tot 2 kopen Pro à $19; Prusameters uit downloads (10 tot 200 per model per 30 dagen) samen minder dan 1 rol.
- Hoog: een printer (MK4S kit, prijsveld 709) plus ±$100 uit Pro. Rekensom kans: 5 inzendingen in kleinere wedstrijden (±234 inzendingen, 3 juryplekken = 1,3% per inzending bij toeval); zonder printfoto GOK 0,3 tot 0,5% per inzending, dus 1,5 tot 2,5% kans op één printer in 3 maanden. Verwachte waarde dus ±€15, geen geld.

### Stopregel
Onderuit zolang we geen printer hebben: de winnaars printen en de jury telt printbaarheid. Twee dingen kunnen het cijfer veranderen: (a) de algemene wedstrijdregels van Printables zeggen dat renders zonder print gewoon meetellen (niet gelezen; alleen de tekst per wedstrijd, en die eist soms een printfoto), of (b) er komt alsnog een testprint (besluit Thijs, `commercie/blender-click-joints/echte-print-2026-11-20.md`), want met één echte printfoto stijgt de kans per inzending en is dit de goedkoopste route naar een eigen printer. Wie het toch probeert: één inzending in de feestwedstrijd, en haalt die in 3 weken geen 100 downloads, niet opnieuw.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de lat van Pro:** wedstrijden van Printables vragen telkens om iets wat beweegt (Halloween 2026 "Make It Move", Geared Spinners, Flex It, Mini Robots). De winnende beweegbare modellen zijn print-in-place. Dezelfde les als kans 5: een print-in-place stand in Pro zou een gat dichten. Niet nagegaan of Pro dat al kan.
- **Voor de hoofdchat:** de feestwedstrijd heeft een prijs "Community's Picks" (500 Prusameters voor de 5 inzendingen met de meeste makes) en eindigt 24 dec. Als ooit een printer of testprint komt, is een wedstrijd de plek met het meeste gratis bereik op Printables.
- Ons testblok "Ball Joint Tolerance Test" op Printables telt nu 1 download in de API (GEZIEN 30 nov 22:00); de 314 downloads uit kans 5 en de lat zijn een andere telling of een ander model. Niet uitgezocht.

Bronnen: Printables-API `api.printables.com/graphql/` (competitions, results, print), [prusa3d.com CORE One L](https://www.prusa3d.com/product/prusa-core-one-l/) en [MK4S kit](https://www.prusa3d.com/product/original-prusa-mk4s-3d-printer-kit/) (prijsveld); alles met curl gelezen op 30 nov ±21:55 tot 22:30 NL. De algemene wedstrijdregels van Printables niet gevonden of gelezen.

---

## Kans 5: beweegbare skeletten (dieren en dinosaurussen) uit vrije museumscans, gratis op ons Printables-account met een betaald pakket ernaast (ma 30 nov, run ±20:55 NL)

**Cijfer: 3 van 10.** Nee als geldkans, wel een bruikbaar bereikmiddel. Beweegbare skeletten zijn in 2026 het snelst groeiende figuuronderwerp op Printables: een nieuw skeletmodel uit 2026 haalt een mediaan van 233 downloads, twintig keer de gewone mediaan van 11. Maar dat bereik wordt bijna geen geld: de maker met 122.733 downloads aan skeletten heeft 27 betalende leden op Patreon. En het bezwaar "geen beeldhouwer" valt maar half weg: vrije museumscans (CC0) bestaan, maar bijna geen complete skeletten, en een gescand bot is te dun en te fijn voor klikgewrichten zonder testprint.

Waarom deze kans: kans 1 maten betaalde beweegbare figuren in het algemeen (721 op Printables, 84% met 0 makes) en struikelde op twee dingen: geen beeldhouwer en geen printfoto. Nieuw bewijs hier: (1) de skelettengolf van juli tot november 2026, die kans 1 niet apart zag; (2) vrije scans van het Smithsonian als bron, zodat we niet zelf hoeven te boetseren. Niet eerder onderzocht in `onderzoek/verkenner/`, `kansen.md` of `kansen-2.md` (grep op skelet, skeleton, fossil, smithsonian: niets).

### Hoe gemeten (GEZIEN, 30 nov ±20:30 tot 20:55 NL)
- Printables-API (`api.printables.com/graphql/`, searchPrints2) met zes zoektermen (articulated skeleton, flexi skeleton, skeleton print in place, dinosaur skeleton, fossil articulated, skeleton articulated), alleen modellen met skelet, fossil of bone in de naam: 151 gratis modellen. Ruwe lijst: `onderzoek/zoeker/data/printables-skeletten-gratis-2026-11-30.tsv`. Apart dezelfde zoektocht met het filter betaald: 95 betaalde skelet- en FlexiDinos-modellen.
- Patreon campagne-API (`patreon.com/api/campaigns?filter[vanity]=<naam>`) voor de grootste skeletmakers.
- Smithsonian 3D-API (`3d-api.si.edu`) en Open Access-API (CC0) voor vrije scans.

### De vraag
- **De golf (GEZIEN):** gratis skeletmodellen per periode, met downloads samen: 2024 14 modellen (27.192), 2025 30 (31.628), jan tot jun 2026 35 (12.780), **jul tot nov 2026 55 modellen (197.119)**. Van de 83 beweegbare skeletten uit 2026 is de mediaan 233 downloads. Printables in het algemeen: mediaan 11 (GEZIEN 8 nov, `onderzoek/verkenner/voorstellen/printables.md`).
- **De drie die de golf maken (GEZIEN):**

| Maker | Wat | Downloads (skeletten 2026) | Geld | Sinds |
|---|---|---|---|---|
| 3DPrintyi | 14 skeletten op 19 tot 31 jul 2026: haai 31.392, krokodil 21.847, slang 18.021, kikker 14.330 | 122.733 | Patreon: **27 betalende leden** van 1.934 volgers | Patreon apr 2024 |
| StormWatcher | 11+ dinosaurusskeletten op 7 nov 2026: Triceratops 9.477, T. rex 7.373 in 3 weken | 36.153 | geen Patreon gevonden | nov 2026 |
| KOGI3D | skelethand print-in-place 27.877 (28 okt 2026) | 31.242 | Patreon: **70 betalende leden** van 979 | feb 2025 |

- **Betaald loopt het slecht (GEZIEN):** van 95 betaalde skelet- en FlexiDinos-modellen hebben er 68 (72%) nul makes; samen 164 makes. De beste is FlexiDinos (AndreasJoskaSutanto): Spinosaurus $7 met 22 makes en 555 likes (sep 2025), zes andere van $3,50 met 9 tot 22 makes. Diezelfde maker heeft op Patreon 4 betalende leden. GOK op de verhouding uit het Lucky 13-verhaal (3 tot 15 kopers per make): Spinosaurus 70 tot 330 kopers, dus $500 tot $2.300 bruto in 14 maanden voor de beste betaalde skeletdino op Printables.
- Kortom: de vraag naar **gratis** skeletten is groot en vers; de vraag om ervoor te **betalen** is klein.

### Het aanbod
3DPrintyi, StormWatcher en KOGI3D (tabel), allemaal print-in-place: het model komt in één keer beweegbaar van het bed, zonder in elkaar zetten, zonder steun. Allemaal gratis, met echte printfoto's en makes. Geen grote speler die verdient, wel veel makers die het gratis weggeven: de golf van juli trok in oktober en november 34 nieuwe skeletmodellen aan (GEZIEN).

### Waarom wij zouden winnen
**Geen echt voordeel.**
- Vrije scans: het Smithsonian heeft CC0-scans met een Triceratops horridus, een mammoet (Mammuthus primigenius), Diademodon en losse botten van gorilla en chimpansee (GEZIEN, `3d-api.si.edu`, zoekterm skeleton gaf 16 titels; tyrannosaurus 0). Dat is een kleine bron, en een gescand skelet heeft botten van een paar millimeter dik. Click Joints Pro zet klikgewrichten in een figuur; in dunne ribben en staartwervels past geen gewricht dat sterk genoeg is, en zonder printer kunnen we dat niet testen.
- De winnaars zijn print-in-place: geen losse delen. Onze klikgewrichten vragen in elkaar zetten. Dat is voor deze kopers een stap terug.
- Zonder printer geen printfoto en geen makes van onszelf; op Printables zie je bij elk sterk model eerst de makes. Dat verlaagt het cijfer.

### Hoe we de kopers bereiken
- **Printables:** ons account bestaat; het testblok haalde 314 downloads in totaal (GEZIEN 22 nov). Een skelet in deze golf haalt een mediaan van 233 (GEZIEN). Dit is het enige kanaal dat we hebben dat hier past, en gratis modellen zetten mag zonder nieuw account.
- Betaald verkopen op Printables vraagt een Store-account met uitbetaling (nieuwe voorwaarden, dus Thijs). Zonder dat: een link in de beschrijving naar Gumroad.
- YouTube ±9.400 weergaven in totaal (GEZIEN, bord): een filmpje van een skelet dat beweegt kan zonder print (render), maar renders werken slecht tegen printfoto's (GOK).
- GOK: met 3 gratis skeletten bereiken we 700 tot 2.000 printers in 3 maanden; als één aanslaat zoals de haai, 20.000+.

### Bouwtijd
GOK 1 week voor 3 skeletten uit Smithsonian-scans (opschonen, dikker maken, gewrichten met Click Joints Pro, renders). Kan binnen 2 weken, maar zonder testprint weet niemand of de dunne delen heel blijven, en een skelet dat breekt krijgt slechte makes en reacties.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (renders zonder makes; mensen nemen de gratis print-in-place skeletten van 3DPrintyi).
- Midden: $35 (3 gratis modellen × 233 downloads = ±700 bereikt, 1% klikt door en koopt een pakket van $5 op Gumroad = 7 × $5).
- Hoog: $500 (één model haalt 20.000 downloads, 0,5% koopt een pakket van $5 = 100 × $5). Ter vergelijking: 3DPrintyi zet 122.733 downloads om in 27 betalende leden, ±0,02%.

### Stopregel
Dit is onderuit door de omzetting: bereik wordt hier geen geld (27 betalende leden op 122.733 downloads, 72% van de betaalde skeletten nul makes). Opnieuw alleen als (a) een testprint van Click Joints bewijst dat klikgewrichten in dunne delen houden (besluit Thijs, `echte-print-2026-11-20.md`), of (b) we een gratis model op Printables puur als bereik voor Pro of Click Cuts willen inzetten; meet dan na 4 weken: onder 500 downloads of onder 20 bezoeken naar de winkel, stoppen.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de marketing van Pro (als `marketing/STOP` eraf is):** een gratis skelet op ons Printables-account is het sterkste gratis bereik dat ik deze sprint zag (mediaan 233 downloads in 2026, twintig keer het gewone model). Met in de beschrijving "gemaakt met Click Joints Pro" en een link is dat een advertentie zonder geld. Wel eerst een testprint, anders reacties als "breekt". Niet getest.
- Print-in-place wint van in elkaar zetten bij skeletten en flexi-dieren. Voor de lat van Pro: een "print-in-place" stand (gewricht met speling dat in één keer van het bed komt) zou een gat dichten. Niet nagegaan of Pro dat al kan; voor de eigenaar van Pro.

Bronnen: Printables-API `api.printables.com/graphql/` (searchPrints2, gratis en met filter betaald), Patreon campagne-API (3dprintyi, kogi3d, AndreasJoskaSutanto; stormwatcher en flexidinos niet gevonden), [Smithsonian 3D-API](https://3d-api.si.edu/api/v1.0/content/file/search?q=skeleton) en Smithsonian Open Access-API (CC0, DEMO_KEY); alles met curl gelezen op 30 nov ±20:30 tot 20:55 NL. 3d.si.edu/explore gaf 403; niet omzeild.

---

## Kans 4: een abonnement met verkooplicentie voor mensen die prints verkopen ("merchant tier"), met beweegbare figuren uit Click Joints Pro (ma 30 nov, run ±19:55 NL)

**Cijfer: 3 van 10.** Nee voor nu, maar dit is de grootste geldstroom die ik deze sprint zag. Het geld in printbare figuren komt niet van hobbyisten maar van mensen die de prints doorverkopen (Etsy, markten, TikTok Shop) en daarvoor elke maand een licentie betalen. De helft van de 50 grootste printmakers op Patreon verkoopt zo'n licentie, en nieuwe makers halen in 2026 binnen een paar maanden 1.000+ betalende leden. Toch een 3: het zit op Patreon (nieuw account van Thijs), doorverkopers kopen alleen wat bewezen goed print (wij hebben geen printer), het vraagt elke maand 10+ nieuwe, schattige ontwerpen, en we hebben geen enkel kanaal naar deze kopers.

Waarom deze kans: `onderzoek/strategie/koers.md` punt 7 (16 nov) telde 72 flexi-makers en 18.854 betaalde leden, maar keek niet naar **wie** er betaalt. Dat is nieuw bewijs: ik las van de top 50 printmakers op Patreon elke betaalde laag (titel en prijs). Kans 1 tot 3 en Zoeker 1 keken hier niet naar; de "Seller License" van Lucky 13 stond alleen als bijzin in `platformen/ideeen/afkijken-2-2026-11-21/doorlopend/2026-11-22-lucky13-toys.md`.

### Hoe gemeten (GEZIEN, 30 nov ±19:35 tot 19:55 NL)
- Top 50 van de categorie 3D Printing op [Graphtreon](https://graphtreon.com/top-patreon-creators/3d-printing) (plek 50 heeft 844 betaalde leden), daarna per maker de openbare campagne-API van Patreon (`patreon.com/api/campaigns?filter[vanity]=<naam>`): betaalde leden, startdatum en alle betaalde lagen. De gewone Patreon-pagina's gaven 403; niet omzeild. Ruwe lijst: `onderzoek/zoeker/data/patreon-top50-3dprint-tiers-2026-11-30.tsv`, script `patreon-tiers-script.py`.
- Een laag telt als "licentie voor doorverkopers" als de titel commercial, merchant, seller, sell, shop, wholesale, distributor, license of business noemt. Dat is een ondergrens: Flexi Factory ("All-access Patron/3d Print Seller") telt mee, ZOU3D ("ZOU3D ACCESS") niet, ook al kan die het in de tekst geven.

### De vraag
- **25 van de top 50** printmakers op Patreon hebben een laag die in de titel om verkopen of licentie gaat. Samen hebben die 25 makers **52.784 betaalde leden**, van 112.475 in de hele top 50 (GEZIEN).
- **Bij de grootste figuurmakers is de licentie het hele product:**

| Maker | Wat | Betaalde leden | Betaalde lagen | Sinds |
|---|---|---|---|---|
| [Flexi Factory](https://graphtreon.com/creator/FlexiFactory) | flexi-dieren | 7.389 | alleen "All-access Patron/3d Print Seller" $10 | mrt 2022 |
| [Cinderwing3D](https://graphtreon.com/creator/cinderwing3d) | beweegbare draken | 6.307 | alleen "COMMERCIAL LICENSE ACCESS" $10 en "DISTRIBUTOR LICENSE" $100 | jan 2022 |
| [MatMire Makes](https://graphtreon.com/creator/matmire_makes) | beweegbare figuren | 5.056 | "Non-Commercial" $7 en "Merchant: Commercial" $10 | jun 2022 |
| [3DGOB](https://graphtreon.com/creator/3DGOB) | beweegbare figuren | 4.225 | Hobbyist $10,50, Merchant $13, Wholesaler $84,50 | sep 2024 |

(GEZIEN.) Cinderwing3D: Graphtreon schat $19.000 tot $55.000 per maand (DERDEN, [graphtreon](https://graphtreon.com/creator/cinderwing3d)); 6.307 × $10 ≈ $63.000 bruto (GOK, zonder de $100-laag en zonder afdracht).
- **Nieuwkomers groeien snel, juist met de licentie:** Sky Prints (speelsets en seizoensontwerpen, gestart 11 aug 2026) 1.275 betaalde leden met "Commercial License" $10 en "Personal Use" $3; JohnnyCasino (28 jul 2026) 878 met alleen "Commercial Use Membership" $5; Cats3D Studio (feb 2026) 1.294; CritterCRAFT (jan 2026) 1.102; Smoggy3D (jan 2025, gebreide figuren) 1.245 met alleen licentielagen; PrintyJay (mrt 2025) 1.611 met alleen "Print & Sell Tier" $33 (GEZIEN). Dat is meer dan de 200 tot 800 per jaar die koers.md op 16 nov noemde.
- **Lucky 13 Toys** verkoopt dezelfde licentie via zijn Printables Club: $25 per maand tot 100 prints, $50 onbeperkt (GEZIEN 22 nov, zie het Lucky 13-verhaal).
- **Op Gumroad werkt het niet:** abonnementen met verkooplicentie voor STL bestaan er ("Commercial License for 43232 Inserts" $20 per maand, "ModuGrow Commercial Membership" $9,99, "Forge License Membership" $20 per jaar), maar allemaal met 0 beoordelingen (GEZIEN, Gumroad-zoek-API, 30 nov). De kopers zitten op Patreon (en Thangs: Cinderwing3D stuurt nieuwe leden daarheen, GEZIEN in zijn laagtekst).

### Het aanbod (de 3 sterkste in onze hoek)
Flexi Factory, Cinderwing3D en MatMire Makes (tabel hierboven), alle drie sinds 2022, alle drie elke maand nieuwe modellen ("All models released during your active month", Cinderwing3D; Flexi Factory werkt een maandlijst bij), alle drie met printfoto's van echte prints. Grote spelers zijn er dus, en het veld is druk: op plek 50 sta je met 844 betaalde leden.

### Waarom wij zouden winnen
**Geen echt voordeel.** Wij maken een figuur sneller beweegbaar (Click Joints Pro), en dat helpt bij een abonnement waarin elke maand 10+ nieuwe modellen moeten komen. Maar doorverkopers betalen voor twee dingen die wij niet hebben: (1) zekerheid dat het model goed en snel print, want ze printen het tientallen keren; elke maker in de tabel toont echte prints, en wij hebben geen printer en printen niet zelf, dus dat verlaagt het cijfer; (2) schattige, eigen ontwerpen die op Etsy verkopen. Wij hebben geen beeldhouwer, en AI-beelden of AI-modellen mogen niet (regel 5).

### Hoe we de kopers bereiken
- **Geen kanaal dat we hebben, past.** Deze kopers zitten op Patreon, Thangs, in Etsy-verkopersgroepen en op TikTok. Onze kanalen: YouTube ±9.400 weergaven in totaal en 11 bezoeken op /yt in een week (GEZIEN, bord); Printables 314 downloads van ons testblok in totaal (GEZIEN 22 nov); Gumroad zonder Discover tot $100 omzet.
- Patreon zelf brengt weinig nieuwe leden; makers trekken ze binnen met gratis modellen op Printables, MakerWorld en Thangs en met filmpjes van prints (GOK, op hoe Lucky 13 en Cinderwing3D het doen).
- GOK: met wat we hebben bereiken we in 3 maanden een paar honderd printers, en bijna geen doorverkopers.

### Bouwtijd
GOK 1 tot 2 weken voor een start met 10 tot 15 eigen beweegbare figuren (ontwerp, Click Joints Pro, 3MF met printinstellingen, renders), daarna elke maand 8 tot 10 nieuwe. Kan technisch binnen 2 weken, maar zonder testprint verkoop je een licentie op iets wat niemand geprint heeft, en een Patreon-account moet van Thijs komen.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (geen printfoto's, niemand vindt ons; en zonder account van Thijs geen start).
- Midden: $420 (gemiddeld 20 leden à $7 gedurende 3 maanden, min ±10% afdracht niet meegerekend).
- Hoog: $3.600 (gemiddeld 150 leden à $8 gedurende 3 maanden; vraagt echte printfoto's van een tester en één post of filmpje dat aanslaat, zoals de nieuwkomers van 2026 die binnen 4 maanden 878 tot 1.275 leden haalden, maar die hadden wel prints).

### Stopregel
Dit is nu onderuit door drie dingen tegelijk: geen printer, geen beeldhouwer zonder AI, geen Patreon-account. Opnieuw met een hoger cijfer zodra (a) er een testprint van Click Joints komt (besluit Thijs, `echte-print-2026-11-20.md`) én (b) Thijs een Patreon of Printables Club met uitbetaling goed vindt. Dan eerst één gratis figuur op Printables: haalt dat in een maand geen 500 downloads, dan niet starten.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de etalage en de doelgroep van Pro en Click Cuts:** de mensen die betalen in de printwereld zijn doorverkopers. 52.784 betaalde leden bij 25 makers zijn mensen die van printen hun handel maakten. Een woord als "sell your prints" of "for print shops" in de winkeltekst van Pro (eigen figuren beweegbaar maken en zelf verkopen, zonder licentie van een ander) spreekt hen aan. Niet getest; voor de lat van Pro en de schrijver van de winkeltekst.
- **Prijsles:** wie een licentie voor doorverkopen geeft, vraagt $10 per maand of meer (licentielaag) tegen $3 tot $7 voor eigen gebruik. Zelfde les als bij Lucky 13: wie aan het product verdient, betaalt meer.
- Thangs neemt leden over van Patreon (Cinderwing3D: "Consider subscribing via Thangs instead of Patreon", 20% korting op jaarleden). Thangs stond op cijfer 3 (13 nov); niet opnieuw gemeten.

Bronnen: [graphtreon top 3D Printing](https://graphtreon.com/top-patreon-creators/3d-printing), [graphtreon Cinderwing3D](https://graphtreon.com/creator/cinderwing3d), Patreon campagne-API voor alle 50 makers, Gumroad-zoek-API (commercial license membership, merchant tier stl, stl subscription commercial, commercial license stl en meer); alles met curl gelezen op 30 nov ±19:35 tot 19:55 NL. patreon.com-pagina's, etsy.com, cults3d.com, myminifactory.com en kickstarter.com gaven 403; niet omzeild.

---

## Kans 3: Click Cuts los van Blender, als webtool of app voor slicergebruikers (ma 30 nov, run ±18:55 NL)

**Cijfer: 4 van 10.** Nog niet. Dit is de eerste kans in deze sprint waar mensen buiten Blender aantoonbaar betalen: drie losse snijprogramma's haalden in 2025 en 2026 samen ruim 5.300 betalende kopers. Maar in 2026 kwam er bijna elke maand een nieuwe bij, minstens vier zijn gratis, de slicers van Bambu en Prusa kunnen het zelf, en wij hebben geen enkel kanaal naar slicergebruikers. Onze code is Blender-Python en moet voor een webtool helemaal opnieuw.

Waarom deze kans: kans 1 en 2 gingen over printbestanden verkopen, en daar faalt het op printfoto's. Een gereedschap heeft dat probleem minder (het werkt op het scherm), en Click Cuts doet het al in Blender: printer kiezen, één klik, alles past, met pen of magneetgat, nummers en een passingproef. De vraag was: hoe groot is dezelfde vraag bij de miljoenen printers die geen Blender gebruiken? `producten/blender-splitser/concurrentie.md` noemt een paar webtools (regel 84) maar telde geen geld; Zoeker 1 en `onderzoek/verkenner/` keken hier niet naar.

### De vraag
- **Er wordt echt voor betaald, buiten Blender:**
  - Audja (Estland, beta sinds 23 juni 2026, snijden plus verven en repareren): 2.558 lifetime-licenties van $49 tot $99 tot 16 sep 2026, 10.700 aanmeldingen, 4.002 actief per maand (DERDEN, eigen teller van de maker, [audja-blog](https://makers.audja.com/blog/audja-vs-split3r-vs-luban-splitting-big-models)). Rekensom GOK: 1.000 × $49 + 1.000 × $79 + 558 × $99 ≈ $183.000 in drie maanden.
  - Split3r (Frankrijk): 2.459 backers op Kickstarter in sep 2025, ruim € 111.000, nu € 60 en € 95 lifetime (DERDEN, zelfde blog).
  - ModelSplitter (Nick, VK): Kickstarter 3 nov tot 3 dec 2026, £ 11.794 van 332 backers, gemiddeld £ 35, 472% van het doel (DERDEN, [PledgeBox-tracker](https://www.pledgebox.com/projects/modelsplitter), curl 30 nov ±18:50 NL). Dat is nu, deze maand.
  - LuBan3D (sinds 2019): $30 per maand, $150 per jaar, $750 voor altijd (DERDEN, [splicestl](https://splicestl.com/split-stl-luban), prijzen nagekeken 13 okt 2026).
- **Vraag op het forum van Bambu, 20 apr 2026:** "add a function for cutting large models. For example, like Luban3D. It cuts oversized models to size, adds connectors, and numbers the parts" en "you only set the size of your print area, and it cuts it with one click" (GEZIEN, [forum.bambulab.com](https://forum.bambulab.com/t/cutting-big-models-like-luban3d/250540)). Dat is letterlijk wat Click Cuts doet.
- Ter vergelijking, in Blender: Cleave 300+ en Split 3D Print 400+ op Superhive (GEZIEN 23 nov, lat Click Cuts). De markt buiten Blender is dus minstens 5 keer zo groot (GOK, op de kopers hierboven).

### Het aanbod (de 3 sterkste, plus de gratis muur)
| Maker | Wat | Prijs | Bewijs | Laatste update |
|---|---|---|---|---|
| Audja | app Windows en Mac, snijden, verbinders, verven, repareren, 25 talen | gratis beta, lifetime $99 tot $149, daarna $8,99 per maand | 2.558 licenties, 21.168 downloads (DERDEN) | beta 4.3, sep 2026 |
| Split3r | app Windows, Linux, Mac-beta, beste verbinders volgens Audja zelf | € 60 en € 95 | 2.459 backers, € 111.000+ (DERDEN) | 1.5.0, 5 builds jun tot sep 2026 |
| ModelSplitter | webtool met tekenen van een naad (band, touw, vlak, "Auto multi-plane, cuts that fit my printer"), sleutels en magneetgaten | gratis publieke beta, Kickstarter £ 35 gemiddeld | 332 backers (DERDEN); site GEZIEN ([modelsplitter.com](https://modelsplitter.com/)) | Snap 1.0.2 op 8 nov 2026 (GEZIEN, [Snapcraft](https://snapcraft.io/model-splitter)) |

**De gratis muur (GEZIEN of DERDEN):** splicestl (gratis in de browser, 9 soorten verbinding, 152 printers), 3D Splitter (gratis in de browser sinds dec 2025, printerprofielen, zwaluwstaart en gaten, [Notebookcheck](https://www.notebookcheck.net/3D-printing-big-stuff-on-small-printers-made-easy-with-new-free-browser-based-tool.1184411.0.html)), PartFit 3D (gratis, Product Hunt, 7 stemmen, [hunted.space](https://www.hunted.space/product/partfit-3d)), Meshy "3D Splitter, Auto Split into Printable Parts" (gratis bij een groot bedrijf), en het Cut Tool met verbinders in Bambu Studio, PrusaSlicer en Orca ([Bambu-wiki](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool)). Bambu Lab onderzoekt zelf automatisch knippen (DERDEN, kop van all3dp, pagina gaf 403, niet omzeild). Grote spelers zijn er dus: Bambu kan dit morgen gratis in de slicer zetten.

### Waarom wij zouden winnen
**Geen echt voordeel.** Onze één-klik-passing, nummers en passingproef zijn goed, maar Audja, LuBan, 3D Splitter en ModelSplitter doen "past op je bed" ook al automatisch, en LuBan nummert ook. Ons enige pluspunt is dat het snijden bij ons al werkt en getest is (e2e in Blender 4.2 en 5.3). Dat telt maar half, want voor een webtool moet alles opnieuw in JavaScript met een booleaanse bibliotheek in de browser (GOK: manifold-3d). Zonder printer kunnen wij ook geen foto van een in elkaar gezet beeld laten zien, terwijl Split3r en Audja dat wel doen; dat verlaagt het cijfer.

### Hoe we de kopers bereiken
- **Geen kanaal dat we hebben, past.** YouTube ±9.400 weergaven in totaal en 11 bezoeken op /yt in een week (GEZIEN, bord). Printables: 314 downloads van ons testblok in totaal (GEZIEN 22 nov). Gumroad Discover pas na $100 omzet.
- De concurrenten kwamen binnen via Kickstarter (nieuw account, mag niet), pers (Notebookcheck, Fabbaloo, 3DPrint.com: daar zouden we iemand moeten benaderen, alleen via de hoofdchat met de vaste regels) en Reddit-posts (r/BambuLab, alleen via Thijs).
- GOK: een gratis webtool op dortus.com/click-cuts met een betaalde knop haalt zonder pers ±50 tot 300 bezoekers per maand via zoeken, waarvan 1 tot 3% koopt.

### Bouwtijd
GOK 2 tot 3 weken voor een webtool die het kernwerk doet (STL inladen, printer kiezen, vlakke sneden tot alles past, ronde pen, nummer, STL of 3MF eruit), en dan nog zonder naad langs de vorm, verven of reparatie. Kan dus net niet binnen 2 weken op het niveau van de beste concurrent, en regel 10 van CLAUDE.md vraagt dat niveau eerst.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (gratis tools en de slicer winnen, niemand vindt ons).
- Midden: $570 (30 verkopen à $19 via een gratis webtool met betaalde export, vooral via zoeken en de bestaande Click Cuts-pagina).
- Hoog: $5.000 (200 à $25; vraagt één aanslaande Reddit-post of persstuk, zoals ModelSplitter 332 kopers in een maand haalde met Kickstarter).

### Stopregel
Dood zodra Bambu Studio of Orca een knop "cut to fit plate" met verbinders krijgt (de vraag van 20 apr 2026 is precies dat), of als we geen kanaal naar slicergebruikers vinden dat zonder nieuw account werkt. Opnieuw met een hoger cijfer als (a) Click Cuts in Blender eerst verkoopt (10+ verkopen, dan weten we dat de aanpak aanslaat) en (b) ModelSplitter na de Kickstarter laat zien dat een webtool zonder groot bedrijf erachter blijft verkopen.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor de Productbouwer en de lat van Click Cuts:** buiten Blender kost een snijprogramma € 60 tot $149 voor altijd (Split3r, Audja) of $150 per jaar (LuBan). Click Cuts staat op $19. Wie printers bedient, betaalt dus meer dan wij vragen; dat steunt het voorstel van $24 in de lat. Audja en Split3r staan nog niet in `organisatie/lat/click-cuts.md`.
- **Voor de etalage van Click Cuts:** de zin van de Bambu-vraag ("set the size of your print area, and it cuts it with one click") is een kant-en-klare winkelzin in de woorden van een koper.
- ModelSplitter laat verbinders kiezen op "Keeps the drawn step" en "Chamfer, tapered plug": dat is hetzelfde gat als regel 98 van `concurrentie.md` (pen die plat ligt).

Bronnen: [audja-blog](https://makers.audja.com/blog/audja-vs-split3r-vs-luban-splitting-big-models), [splicestl over LuBan](https://splicestl.com/split-stl-luban), [PledgeBox ModelSplitter](https://www.pledgebox.com/projects/modelsplitter), [modelsplitter.com](https://modelsplitter.com/), [Snapcraft](https://snapcraft.io/model-splitter), [Bambu-forum](https://forum.bambulab.com/t/cutting-big-models-like-luban3d/250540), [Bambu-wiki Cut Tool](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool), [Notebookcheck](https://www.notebookcheck.net/3D-printing-big-stuff-on-small-printers-made-easy-with-new-free-browser-based-tool.1184411.0.html), [hunted.space PartFit](https://www.hunted.space/product/partfit-3d); alles met curl gelezen op 30 nov ±18:40 tot 18:55 NL. luban3d.com, alternativeto.net, all3dp.com, fabbaloo.com, meshy.ai en backerkit.com gaven 403 of een Cloudflare-uitdaging; niet omzeild. audja.com laadt alleen in de browser; interne API niet gelezen.

---

## Kans 2: printbare STL-pakketten verkopen in onze eigen Superhive-winkel (ma 30 nov, run ±18:30 NL)

**Cijfer: 2 van 10.** Nee. Superhive heeft een eigen afdeling "3D Printable" met 1.528 producten, maar daar koopt bijna niemand een printbestand. Van de 328 producten uit de laatste 6 maanden haalt geen enkel echt printmodel 10 verkopen.

Waarom deze kans: kans 1 keek naar Gumroad en Printables. Superhive is de winkel waar onze kopers al zitten (Blender-mensen die printen, de kopers van Cleave, Split-3DPrint en straks Click Cuts) en waar wij al een winkel hebben, dus zonder nieuw account. Dat was nog niet gemeten: `onderzoek/verkenner/` en Zoeker 1 keken op Superhive alleen naar add-ons.

### Hoe gemeten (GEZIEN, 30 nov)
- Alle 67 pagina's van [superhivemarket.com/categories/3d-printable/browse](https://superhivemarket.com/categories/3d-printable/browse) gelezen met curl, daarna alle 1.528 productpagina's (prijs, verkoopteller, beoordelingen, datum, maker). Ruwe lijst: `onderzoek/zoeker/data/superhive-3d-printable-2026-11-30.tsv`, script `superhive-categorie-script.py`.
- **Let op de teller:** Superhive toont "Sales" pas vanaf 10 verkopen. Bewijs: onze eigen [Click Joints Pro](https://superhivemarket.com/products/click-joints-pro) heeft 1 verkoop op Superhive (bord, 30 nov) en toont geen verkoopteller (GEZIEN). Geen teller betekent dus 0 tot 9.
- Daarnaast een zoektocht met 10 printwoorden (stl, 3d print, printable, articulated, action figure, miniature, cosplay, flexi en meer): 855 producten, vooral add-ons.

### De vraag
| Leeftijd | Aantal | 10+ verkopen | 100+ | Mediaan prijs |
|---|---|---|---|---|
| jonger dan 3 maanden | 113 | 0 | 0 | $10,00 |
| 3 tot 6 maanden | 215 | 2 | 0 | $7,75 |
| 7 tot 12 maanden | 648 | 1 | 0 | $4,40 |
| 1 tot 2 jaar | 129 | 2 | 0 | $8,00 |
| ouder dan 2 jaar | 216 | 19 | 2 | $11,56 |
| **alles** | **1.528** | **24 (1,6%)** | **2** | |

(GEZIEN.) De 2 met 10+ uit de laatste 6 maanden zijn geen printmodellen maar renderpakketten (150 sci-fi-panelen, 1.300 ornamenten). De twee met 100+ zijn een Gothic architectuurpakket uit 2018 (300+) en de add-on BlendCad (100+). De afdeling is vooral een stortplaats: twee makers zetten er samen 686 producten neer (edjan 419, siddique-art 267, GEZIEN), autokappen en lijsten van $4 tot $11, allemaal zonder teller.

**Het echte printmodel met de meeste verkopen:** een wolf (STL, $3, 5 jaar oud), een kerststal ($31,89, 7 jaar oud) en "Elevated" ($3, 6 jaar oud), elk 10+ (GEZIEN). Over jaren gemeten zijn dat 10 tot 50 kopers per product.

Wat op Superhive voor printers wel verkoopt, zijn **add-ons**: Instant Clean 5.000+, Bildeform (reliëf uit een plaatje) 500+, Cleave 400+, Split-3DPrint 400+, Surface Lab (printtexturen) 200+ (GEZIEN, zoektocht). Superhive-kopers kopen gereedschap, geen printbestanden. Dat is al ons huidige vak (Pro, Click Cuts) en dus geen nieuwe kans.

### Het aanbod (de 3 sterkste)
| Maker | Wat | Prijs | Verkopen | Laatste update |
|---|---|---|---|---|
| [real-fantasy](https://superhivemarket.com/products/gothic-architecture-elements-pack) | Gothic architectuurdelen (ook printbaar) | $10 | 300+, 3 beoordelingen | ±8 jaar oud |
| [praehist3d](https://superhivemarket.com/products/christmas-nativity-figurines-set-3d-printable-3d-scan-) | kerststal, 3D-scan, printbaar | $31,89 | 10+ | ±7 jaar oud |
| [dionizio-lopes](https://superhivemarket.com/products/wolf-howling-stl-file-3dmodel-print) | huilende wolf STL | $3 | 10+ | ±5 jaar oud |

(GEZIEN.) Grote spelers zijn er niet; er is gewoon geen markt. **Precies ons idee draait er nu als proef:** "Flexi Friends", 8 beweegbare print-in-place dieren in STL en 3MF voor $19 van sonneblomdigitaal, geplaatst op 29 nov (GEZIEN, [link](https://superhivemarket.com/products/flexi-friends-print-in-place-creatures)). Dezelfde maker zette op 15 nov een terreinpakket van $39 neer, ook nog zonder teller. En stlforge zette in 3 weken 13 kerst-STL's à $12,99 neer, allemaal zonder teller. Wie wil weten of dit toch werkt, kijkt over een maand of Flexi Friends een teller heeft; dat kost ons niets.

### Waarom wij zouden winnen
**Geen voordeel.** Wij kunnen een figuur met Click Joints Pro snel beweegbaar maken, maar op Superhive is het probleem niet het aanbod: 113 nieuwe printproducten in 3 maanden met 0 die 10 verkopen haalt. Daarbij geen printfoto's (wij hebben geen printer en printen niet zelf), en dat verlaagt het cijfer nog verder. Eén mogelijk klein plusje: een STL-pakket in onze winkel kan dienen als voorbeeld van wat Pro maakt. Dat is etalage voor Pro, geen eigen geld.

### Hoe we de kopers bereiken
- Superhive: 1,69 mln bezoeken in oktober (DERDEN, [Semrush](https://cw.semrush.com/website/superhivemarket.com/overview/), uit `route-b.md`). Onze winkel daar: 1 verkoop van Pro in ruim een week, via de affiliate van Superhive (GEZIEN, bord). Een nieuw product komt even bij "nieuw" te staan, verder niets.
- YouTube: ±9.400 weergaven, maar maar 11 bezoeken op /yt in een week (0,26%, GEZIEN, bord). Dat bereik zet nu al bijna niets om naar onze eigen add-on.
- GOK: met een STL-pakket bereiken we in 3 maanden een paar honderd kijkers op Superhive, en van de 1.528 bestaande producten zet 98% minder dan 10 stuks om.

### Bouwtijd
GOK 2 tot 4 dagen voor één pakket van 3 tot 5 beweegbare figuren met Pro, renders en een winkelpagina. Kan binnen 2 weken, maar vraagt een Superhive-keuring (Click Cuts staat daar sinds 27 nov op Pending).

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals 1.504 van de 1.528 producten, geen teller).
- Midden: $40 (5 verkopen à $10, min ±20% voor Superhive (GOK), plus een paar Pro-kopers die het erbij nemen).
- Hoog: $250 (25 verkopen à $12 min afdracht; dan zouden we bij de beste 2% van de afdeling horen, zonder printfoto).

### Stopregel
Dit is al onderuit: Superhive-kopers kopen geen printbestanden. Opnieuw alleen als (a) Flexi Friends van sonneblomdigitaal binnen een maand een teller van 10+ krijgt (herhaalmeting rond 30 dec, één curl), of (b) Superhive de afdeling 3D Printable zichtbaar gaat promoten.

### Bijvangst (geen kans, wel bruikbaar)
- **Voor Zoeker 1:** "Bildeform, Bas Relief Maker From Your Images and 3D Models" van giamvonnettesheim, $28, 500+ verkopen, 4 beoordelingen (GEZIEN). Reliëf uit een plaatje is een printgereedschap in Blender dat goed verkoopt; nog niet in `kansen.md`. "Surface Lab, 3D Print Textures" $20, 200+, 8 maanden oud. "Lattice Generator for 3D Printing" $60, 100+.
- **Voor de lat van Pro:** nieuw op Superhive "Cut Flex" van topopen, $34,99, ±1 maand oud, al 10+ (GEZIEN, `superhivemarket.com/products/cut-flex`). Niet nagekeken wat het doet; de naam wijst op knippen met flexi-gewrichten. De Afkijker kan kijken of dit een concurrent van Pro of Click Cuts is.

Bronnen: `superhivemarket.com/categories/3d-printable/browse` (67 pagina's) en 1.528 productpagina's, `superhivemarket.com/search` met 10 printwoorden, `superhivemarket.com/products/click-joints-pro` (curl 30 nov ±18:00 tot 18:25 NL). Bord `organisatie/bord.md` voor onze eigen verkopen.

---

## Kans 1: eigen beweegbare figuren als STL verkopen op onze Gumroad, gemaakt met Click Joints Pro (ma 30 nov, run ±17:30 NL)

**Cijfer: 3 van 10.** Nee voor nu. De vraag naar beweegbare figuren is groot, maar wie betaalt, betaalt voor een maker met printfoto's en een eigen publiek, en het grootste publiek (Dummy 13) krijgt alles gratis. Wij hebben geen printer en geen publiek in deze hoek.

Waarom deze kans en niet de Patreon-figuren uit `onderzoek/strategie/koers.md` punt 7: Patreon vraagt een nieuw account van Thijs, Gumroad hebben we al. Printables Store (cijfer 3, 8 nov) en Thangs (cijfer 3, 13 nov) stonden er al; nieuw is hier de meting van Gumroad voor STL-figuren en van de hele Dummy 13-wereld op Printables.

### De vraag
- **Dummy 13 is het grootste figuuronderwerp:** 1.205 modellen op Printables met "Dummy" in de naam, samen 1.975.398 downloads; het skelet zelf 334.545 downloads en 3.096 makes (GEZIEN, Printables-API, `onderzoek/zoeker/data/printables-dummy13-gratis-2026-11-30.tsv`).
- **Maar daar betaalt niemand voor toebehoren:** van die 1.205 staat er niet één te koop in de zoekresultaten. Met het filter "betaald" vond ik voor "dummy 13", "dummy13", "mini 13", "dummy 13 armor" en "dummy 13 head" samen 5 echte treffers: 4 van de maker zelf (soozafone) en één los figuur "Wild 13" voor 5,00 met 0 makes (GEZIEN). Pantsers, hoofden en wapens voor Dummy 13 zijn allemaal gratis.
- **Nieuwe Dummy 13-modellen mei t/m aug 2026:** 68 stuks, mediaan 72 downloads, 5 halen 1.000+ (GEZIEN). Zelfs gratis is het druk.
- **Betaalde beweegbare figuren op Printables:** 721 betaalde modellen met articul, action figure, poseable, flexi of joint in de naam. 84% heeft 0 makes, 14 hebben 10+, 2 hebben 50+ (GEZIEN, `printables-betaald-figuren-2026-11-30.tsv`). Bijna alle makes zitten bij drie makers: soozafone 205, AndreasJoskaSutanto (FlexiDinos) 144, McGybeer 104. Van de 94 nieuwe betaalde uit mei t/m aug: mediaan 0 makes, 5 met 10+.
- **Gumroad:** 352 betaalde producten in 10 zoektermen (articulated stl, action figure stl, print in place stl, flexi, cosplay stl, stl membership en meer). Mediaan 0 ratings, 16 met 10+, 2 met 50+ (GEZIEN, Gumroad-zoek-API, `gumroad-stl-figuren-2026-11-30.tsv`). Gumroad toont alleen producten die tot Discover zijn toegelaten, dus dit is de winkelkant, niet alle verkoop.

### Het aanbod (de 3 sterkste)
| Maker | Wat | Prijs | Bewijs | Hoe ze kopers krijgen |
|---|---|---|---|---|
| [soozafone / Lucky 13 Toys](https://www.printables.com/model/1335739) | Dragon action figure, PAM | 4,9 en 6,3 | 120 en 85 makes (GEZIEN); GOK 400 tot 1.800 kopers per figuur (rekensom in `platformen/ideeen/afkijken-2-2026-11-21/doorlopend/2026-11-22-lucky13-toys.md`) | 2,5 jaar gratis Dummy 13, Reddit-posts met printfoto's tot 6.559 punten, nieuw figuur 21 nov 2026 (Mini Mech, 4 makes) |
| [3dzipguy (ZIPGUY)](https://3dzipguy.gumroad.com/l/3dzipguy) | figuur dat je met tie-wraps in elkaar zet | $20 | 55 ratings, 4,9; winkel samen 181 ratings over 48 producten (GEZIEN). Met ±1 rating op 19 verkopen (meting Gumroad Discover 9 nov) GOK ±1.000 verkopen van dit figuur | eigen YouTube-film op de pagina, "build challenge" |
| [cgproasmr](https://cgproasmr.gumroad.com/l/XEVKqk) | eigen poseerbaar figuur, 12+ gewrichten, 18 cm, plus slicerinstellingen | $5 | twee figuren, 24 en 21 ratings (GEZIEN); GOK ±850 verkopen samen | bouwfilm via YouTube; oude winkel (link via tinyurl) |

Verder: NYMPHA 3D verkoopt bekende personages (Darkstalkers, DC, Metroid) voor $20 met 8 tot 19 ratings per stuk; dat zijn merken van anderen en dat doen wij niet. FlexiDinos en McGybeer verkopen flexi-dieren voor 3,5 tot 7 met 6 tot 34 makes (GEZIEN). Grote spelers zijn er dus: Lucky 13 bezit het basisfiguur, en dat is gratis.

### Waarom wij zouden winnen
**Geen voordeel.** Wij kunnen sneller een figuur beweegbaar maken (Click Joints Pro), maar snelheid is niet wat kopers kopen. Ze kopen een figuur dat aantoonbaar werkt: elke maker in de tabel laat echte prints zien (makes, YouTube-film, Reddit-foto). Wij hebben geen printer en printen niet zelf, dus wij hebben geen enkele printfoto. Een gewrichtsfiguur dat te los of te vast uit de printer komt, krijgt meteen slechte reacties ("The head is limp", `platformen/succes/pro-lijp.md`). Dit cijfer is daarom lager gezet.

### Hoe we de kopers bereiken
- Gumroad: onze winkel bestaat, maar Discover gaat pas open na $100 eigen omzet (`onderzoek/verkenner/onderzocht.md`, 9 nov). Dus de eerste kopers moeten van buiten komen.
- YouTube: ±9.400 weergaven in totaal op ons kanaal (opdracht Zoeker). Ter vergelijking: het bouwfilmpje van Dummy 13 heeft 1.864.176 weergaven (GEZIEN 21 nov, `B-print-publiek.md`).
- Printables: ons testblok staat er; 314 gratis downloads van ons in totaal (GEZIEN 22 nov, Lucky 13-verhaal). Betaald verkopen op Printables vraagt een Store-account met uitbetaling (nieuwe voorwaarden, dus Thijs).
- GOK: met wat we hebben bereiken we in 3 maanden hooguit een paar honderd mensen die een figuur willen printen, en zonder printfoto koopt daarvan bijna niemand.

### Bouwtijd
GOK 3 tot 5 dagen voor één eigen figuur met Click Joints Pro, renders en een winkelpagina. Kan binnen 2 weken, maar zonder testprint verkoop je iets wat je niet weet.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (geen printfoto, niemand vindt het; zoals 84% van de betaalde figuren op Printables met 0 makes).
- Midden: $60 (12 verkopen à $5, via ons YouTube-kanaal en de Pro-kopers).
- Hoog: $600 (60 verkopen à $10; vraagt een echte printfoto van een tester en een post die aanslaat).

### Stopregel
Dit idee is dood zolang wij geen echte printfoto van ons eigen figuur hebben. Gaat de testprint er komen (besluit Thijs, `echte-print-2026-11-20.md`), dan opnieuw meten: komt het figuur dan in de eerste maand niet aan 10 makes of 10 verkopen, stoppen.

### Bijvangst (geen kans, wel bruikbaar)
- De Dummy 13-wereld is 2 miljoen downloads groot en volledig gratis: wie daar iets wil bereiken, geeft iets weg. Een gratis model of de ijktest als lokker voor Pro valt onder marketing (`marketing/STOP`), niet onder deze zoeker; het staat al in het Lucky 13-verhaal punt 2.
- ZIPGUY laat zien dat er figuren verkopen waarvan de gewrichten niet van de printnauwkeurigheid afhangen (tie-wraps). Dat haalt een deel van het "wij kunnen niet testen"-risico weg. Niet verder uitgezocht.

Bronnen: Printables-API `api.printables.com/graphql/` (searchPrints2, ook met het filter betaald, gelezen met curl 30 nov), Gumroad-zoek-API `gumroad.com/products/search` en de twee productpagina's (curl 30 nov). Etsy, Cults3D en MyMiniFactory gaven 403 met curl; niet omzeild.
