# D44 · Click Bind klaar voor de dag dat Superhive hem goedkeurt · wo 23 dec 2026
**Uitslag:** beste hoofdbeeld is `hoofd-1-losse-delen.jpg`. Tekst en FAQ zijn herschreven rond de vraag "waarom niet gratis". Nog nodig: aparte keurder, en Daan of Lotte plus blinde test voor het hoofdbeeld. Niets geplaatst. Register: geen nieuw product.
Alles staat in `ontwerp/winkelset/bind-hoofdbeeld/` (hierna MAP). Superhive zelf: niet gekeken.

## 1. Hoofdbeelden (2400x1200, geen tekst, zelf bekeken op vol formaat en 300 pixels)
| Bestand | Wat je ziet | Op 300 pixels | Bron en licentie |
|---|---|---|---|
| **hoofd-1-losse-delen** (keuze) | links rood: de hand scheurt uit elkaar; rechts groen: de hand is heel en zwaait | verschil meteen te zien | schermopname Blender 5.3, Click Bind 0.2.4 (`langbind/vol/ridder`, b0276 en b0569). KayKit Knight, CC0 |
| hoofd-3-vroid-dichtbij (tweede) | links T-houding met losse gele botten; rechts zwaait ze | goed, maar je moet weten wat de gele staafjes zijn | render `gumroad-rest/renders/bind-voor` en `bind-na`, 0.2.3. VRoid AvatarSample_D, CC0 |
| hoofd-2-vroid-heel | zelfde, met voeten en voetstuk | figuur te klein | zelfde |

- **Eerlijk over beeld 1:** links is de uitkomst NA de gratis stap (losse delen splitsen, dan Automatic Weights), niet de eerste foutmelding. Dat staat als bijschrift bovenaan de tekst; laat het staan. Alleen de achtergrond is gekleurd, het figuur niet. Bij de rechterelleboog is een vlekje van een paar pixels groen meegekleurd. Door het uitvergroten iets zacht op vol formaat.
- **Let op:** de hoofdchat keurde dit figuur vanavond af voor de Shorts, omdat het niet op een ridder lijkt. Hier noemt de tekst het "low-poly character". Wil je het hier ook niet, neem dan hoofd-3 en haal de regel "Main image" uit de tekst.
- **Galerij daarna:** `bind-1-hoofd` (met tekst), `bind-2-stappen`, `bind-4-handen`, `bind-3-meting`, `bind-5-grenzen`. Opnieuw maken: `python ontwerp/winkelset/bind-hoofdbeeld/maak.py`.

## 2. Tekst: `superhive-beschrijving.html` en `superhive-faq.txt` (vervangen 1 en 3 uit het pakket `bind-d6-2312`)
| Oud | Probleem | Nu |
|---|---|---|
| Opent met VRoid | daar is ons voordeel klein (18 tot 19 tegen 13 tot 14 van de 100 punten fout) | opent met losse delen, daar is het groot: 73 tot 91 tegen 0 tot 2 |
| Niets over gratis in de tekst | eerste vraag van elke koper | eigen kop, met "Try that first" en de meting |
| "On our clean test models Click Bind did no better" | klopt niet meer: soms beter, soms slechter | "Skip it if Automatic Weights already work" |
| Geen verlies genoemd | meting M27: 11 beter, 5 gelijk, 4 slechter van 20 | staat erin, met de tien nieuwe figuren (3, 4, 3), drie zware uitrekkingen en de 15 minuten |
| FAQ gratis route | oude volgorde, keuring D6 was nooit in het bestand gezet | gekeurde volgorde |
| Geen tijd genoemd | 18 van 19 onder een minuut, een keer 117 seconden | staat erin |

- **Bewijs:** `m27-uitslag-2312.md` en `dortus-uitgaven/bindmeting-2312/*.json` (GEZIEN); E3 rekende 11, 5 en 4 en de KayKit-zin na. De drie waarschuwingen in het rapport zelf nagekeken.
- **Niet beweren:** "beter dan gratis". De voxelkopie, Surface Heat en andere add-ons zijn nooit gemeten. Dat staat ook in de tekst.
- **Oordeel:** M27 zei stoppen met bouwen. Deze tekst verkoopt alleen wat er is. Het getal 11, 5 en 4 staat nog niet op dortus.com of Gumroad: wijzigen we het hier, dan daar ook.
- **Ongewijzigd:** naam, korte tekst, tags, $14.99, zip 0.2.4 en handleiding uit `plakblad-bind-2312.md`. De update-log komt uit `keuring-d6d7-2312.md`, niet uit het plakblad.
- **Fout elders, nu herstellen:** de film van 25 dec zegt "refused to bind" over de soldaat (E3). Hij weigerde niet, wij stopten hem na 15 minuten.

## 3. De dag dat hij live gaat (hoofdchat)
**Tot dan:** elke ochtend en avond de status in Chrome. Nog Pending op wo 30 dec: de herinnering uit D31. Mag je zelf publiceren: ma, di of wo overdag, want nieuw staat maar een keer vooraan. Gaat hij vanzelf live: meteen beginnen. Vraagt een veld hoe het gemaakt is: niets kiezen, eerst Thijs.

**Eerste uur**
1. Zip 0.2.4 erop, want kopers krijgen anders 0.1.0. Daarna versie en scan nakijken.
2. Beschrijving, handleiding, FAQ, dan het tekstloze beeld als Featured Image. Oude beelden naar achteren, pas weg na ja van Thijs.
3. Uitgelogd de openbare pagina bekijken, ook smal. Ctrl+F: `Raise the arm`, `11, level on 5`, `Click Bind 0.2.4`, `within 30 days`. Weg: `11.9 seconds`, `0.1.0` buiten Version History.
4. Nulmeting opschrijven: tijd live, verkopen, bezoekers als het dashboard die toont, en de plek op automatic weights, bone heat, weight paint, skinning, rigging en vroid (in Chrome).
5. Tekstlink "Also on Superhive" onder de koopknop op dortus.com/click-bind, met eigen utm. Regel in `geplaatst.md` met de datum van dag 14.

**Dag 3 (15 minuten)**
- Zelfde meting, plus Staff Picks (gekozen op ma, wo en vr) en vragen van kopers. Vragen dezelfde dag beantwoorden.
- Niet bij de eerste 24 op automatic weights: alleen de titel wijzigen, na keuring. Voorstel: `Click Bind: Automatic Weights Failed? Bind Your Character to Its Rig`.
- Wel gevonden en bezocht, geen verkoop: alleen het hoofdbeeld wisselen naar hoofd-3. Nooit twee dingen tegelijk, geen korting.

**Dag 14 (besluit)**
| Betaald, na terugbetalingen | Doen |
|---|---|
| 5 of meer | doorgaan; de vragen en terugbetalingen bepalen de volgende versie, eerst losse delen |
| 1 tot 4 | laten staan, geen bouwtijd en geen promotie meer (besluit 16 dec) |
| 0 | zelfde, en opschrijven of het aan vinden (weinig bezoek) of aan overtuigen (wel bezoek) lag |

**Verwachting:** 1 tot 4 verkopen in 14 dagen (GOK, 65%), dus waarschijnlijk onder de grens. Geen uitstel vragen als het 4 wordt.
