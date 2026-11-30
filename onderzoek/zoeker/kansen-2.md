# Zoeker 2: kansen 3D-printen buiten Blender-add-ons (nieuwste bovenaan)

Sprint 30 nov tot en met 2 dec 2026. Per run één kans diep. Opdracht: `onderzoek/zoeker/opdracht.md` en de vaste opdracht van de geplande taak.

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
