# Uitslag Ruflo-zwerm, ma 7 dec 2026: opschalen met de goede dingen

Opdracht: `organisatie/ruflo/zwerm-opdracht.md`, daarna bijgestuurd door Thijs (±19:00): "niet afschalen maar opschalen met de goede dingen", plus productonderzoek naar grotere markten. Alleen gelezen, niets gecommit of naar buiten. Alle bevindingen staan in het Ruflo-geheugen (namespace `zwerm-2026-12-07`).

**Eerlijk over hoe dit gemaakt is:** de Ruflo-werkers zijn registraties. Het lees- en zoekwerk deden acht Claude-subagents (vijf hoeken, drie markten). De stemmen in de Ruflo-consensus bracht de koningin uit op basis van hun rapporten.

**Correctie op de eerste versie:** die rekende met kosten (abonnement, "dure hobby") en adviseerde afschalen. Dat was fout. Thijs heeft het grootste abonnement en houdt tokens over: een extra agent kost bijna niets. Capaciteit is geen probleem; de vraag is waar je die inzet.

## Kern in vier zinnen
1. De vraag bestaat, ook voor wat wij al hebben: snijders in Blender verkopen bij concurrenten honderden tot duizenden keren. Wij verkopen 0 omdat we te weinig bereik en geen bewijs hebben, niet omdat het product mis is.
2. Het enige kanaal dat echt bezoek brengt is Shorts, en de Japanse avatar-ingang stuurt 9 keer zoveel mensen door als de Engelse.
3. Meer van dezelfde dingen (winkels, mails) gaf 3,6 keer meer bezoek en 0 verkopen via de site. Opschalen moet dus op de plekken waar het geld zit.
4. Klaar is nog niet live: werk blijft hangen tussen keuring en plaatsen.

## Wat de cijfers zeggen (bewijs)
- **Knippen is de heetste niche.** CatPin: 2.195 verkopen op Gumroad, +153 in 14 dagen (GEZIEN, Gumroad-JSON, eerder 2.042 op 23 nov in `producten/blender-splitser/concurrentie.md`). Cleave van 300+ naar 600+, Dovetail Key 900+ op Superhive (GEZIEN). ModelSplitter Pro haalde £14.283 op bij een doel van £2.500 (GEZIEN, https://www.pledgebox.com/projects/modelsplitter). Click Cuts: 0 verkopen, 0 tot 9 bezoeken per dag (GEZIEN, `organisatie/meten/stand.md`).
- **De Japanse avatarmarkt is groot.** De categorie 3D-modellen op BOOTH had in 2025 ongeveer 10,4 miljard yen omzet en 281.000 kopers (DERDEN, https://www.gamebusiness.jp/article/2026/02/07/26157.html). Avatarmakers verkopen zelf al geprinte figuren van hun avatar voor ¥2.000 tot ¥5.500 (GEZIEN, BOOTH). De Japanse VRoid-Short stuurde 4,1% van de kijkers door, de Engelse 0,45% (GEZIEN, `organisatie/meten/wat-werkt.md`).
- **Het lek zit bij vertrouwen.** 734 gratis downloads leverden 3 betaalde verkopen op (0,4%). Pro heeft 0 beoordelingen en nergens staat een foto van een echte print (GEZIEN).
- **Gereedschap om modellen te repareren is een grote markt.** 3D Print Toolbox 714.846 downloads, InstantClean 5.000+ verkopen voor $12,99 (GEZIEN, https://extensions.blender.org/add-ons/print3d-toolbox/ en https://superhivemarket.com/products/instantclean).
- **Klaar maar niet live.** 62% van de issues #796 tot #1095 is een Keur-issue (GEZIEN, GitHub-API). De avatar-gids staat sinds 12:59 klaar en gaf om ±19:00 nog 404 (GEZIEN, curl).
- **Eigen bezoek vertroebelt de meting.** Gumroad: 232 van de 335 weergaven waren "Direct" (GEZIEN, besluit 4 dec 12:55).

## Productkansen, gerangschikt op kans op geld binnen 4 weken

| # | Product | Bewijs van vraag | Past bij onze techniek | Eerste versie (GOK) | Thijs beslist |
|---|---|---|---|---|---|
| 1 | **Click Cuts plus Split Pro** (betaalde laag op dortus.com/tools/split: pennen, nummers, plat leggen, 3MF, zelf naden kiezen) | CatPin 2.195, ModelSplitter £14.283, LuBan $125 per jaar | 5 | 1 tot 2 weken | prijs Split Pro |
| 2 | **Avatar Japans: kit voor je eigen VRoid** op BOOTH plus **"stuur je VRM, krijg je printbestand"** als dienst | BOOTH 10,4 mld yen, 4,1% doorklik, geen concurrerende dienst gevonden | 4 tot 5 | 1 tot 2 weken | prijs dienst |
| 3 | **Beeldjes-modus**: avatarpose naar één dicht beeldje met voet en magneetgat (in Pro of los $15) | Pose to Print ($24) laat vraag zien; rigging-tools 700 tot 1.300+ verkopen | 5 | 1 week | los of in Pro |
| 4 | **Print Doctor**: kapot model (sculpt, scan, "made in AI tools like Meshy or Tripo") in één klik waterdicht en printbaar. Gratis basis op Extensions, Pro $15 tot $19 | InstantClean 5.000+, 3D Print Toolbox 714.846 | 4 | 1 tot 2 weken | nieuw product: ja nodig (focusregel) |
| 5 | **Uit de vriezer als gratis trechter**: Dummy 13-gewrichten en de gewrichtengenerator op MakerWorld | Dummy 13: 335.180 downloads; Hinge Generator 11.561 (GEZIEN, `producten/dummy13-gewrichten/LEESMIJ.md`) | 5 | bijna klaar | ontdooien; wacht op printfoto |
| 6 | **Flexi Maker** (print-in-place gewrichten op elke STL, web) | Cinderwing3D 9.259 leden van $10 per maand (DERDEN); JointLab 30+ voor $65 | 4 tot 5 | 2 tot 3 weken | na de printer |

**Niet doen:** Gridfinity, sleutelhangers, naamplaatjes (gratis generators, geen prijsruimte), mallenmaker (geen bewijs dat iemand betaalt), passingproef los verkopen (lage prijs, net nieuwe concurrent).

Waarom 3 snel kan: een beeldje heeft geen gewrichten, dus het hangt niet af van het bewijs dat het klikt.

## Het opschaalplan: zo zetten we de ploeg in

### Team Knippen (Click Cuts en Split Pro), grootste inzet
- Productbouwer en Webtool: Split Pro bouwen op de bestaande manifold-code, en Click Cuts elke week bijwerken. CatPin en Cleave winnen met wekelijkse updates en video's, niet met de meeste functies (GOK, volgens de tellers).
- **Twee Shorts-makers alleen voor knippen**: 2 tot 4 Shorts per dag, korte vraag als titel (dat haalde twee keer meer weergaven, GEZIEN, `wat-werkt.md`).
- Maat week 1: eerste betaalde Click Cuts. Maat week 2: 5 verkopen Click Cuts plus Split Pro samen (GOK als doel).

### Team Avatar Japans
- Bram: beeldjes-modus en de kit voor eigen VRoid-avatars (alleen eigen VRoid, vanwege de licentie VN3).
- **Een Japanse Shorts-maker**: 1 tot 2 per dag. Dit is ons best doorklikkende kanaal.
- Eén agent voor de dienst: bestellingen van "stuur je VRM" maken, keuren, leveren.
- /avatar/ omdraaien: eerst "wij maken het voor je", de Blender-route als tweede.
- Maat week 1: eerste betaalde bestelling of kit via `utm_medium=avatar`.

### Team Print Doctor (alleen na ja van Thijs)
- Eén bouwer met skill `bouwen-in-stappen`: de gratis versie op Extensions (zonder reclame in de add-on, regel 6 van Extensions), Pro op Gumroad en Superhive.
- Maat: gratis versie binnen 2 weken ingediend; daarna downloads per dag en de eerste Pro-verkoop.

### Trechters uit de vriezer
- Vindbaar of Groei: Dummy 13-gewrichten en de generator op MakerWorld en Printables, met een link naar Pro, zodra er een printfoto is.

### Bewijs (voor alle teams)
- Printer: koopt Thijs (advies staat in `organisatie/hoofdchat/HANDOFF.md`). Eerste opdracht: de proefstrip, één figuur, één gesneden helm. Film daarvan wordt het hoofdbeeld van alle drie de producten.
- Tot die tijd: één agent alleen voor de foto-vraag aan mensen met een gratis code, met opvolging.

### De doorstroming sneller maken (meer werk moet ook meer live betekenen)
- **Tweede keurder** naast Daan. Volledig keuren alleen voor wat een klant als eerste ziet; mails volgen een gekeurde vaste vorm met een steekproef.
- **Plaatsen niet alleen bij de hoofdchat**: een vaste plaatsronde elk uur, en gekeurde pagina's op dortus.com mag de maker zelf live zetten (vraagt een besluit van Thijs, want nu plaatst alleen de hoofdchat).

### Meten, elke week
- Eigen bezoek eruit: agents bekijken de live sites niet meer met een browser, of filteren zichzelf eruit in Amami.
- Eén tabel per week: verkopen en geld per product per utm, en kliks per Short. Commits en de ruismeter tellen niet als maat.
- Een team dat na 3 weken 0 verkopen heeft, krijgt zijn agents afgepakt voor het team dat wel verkoopt.

## Waar de werkers het oneens waren
- **Webtool:** gratis trechter naar Click Cuts, of een eigen betaald product? De zwerm zegt: allebei, gratis rechte snede plus betaalde Split Pro, op dezelfde code.
- **Avatar:** doorzetten of stoppen tot er een klikkende print is? Opgelost door de beeldjes-modus en de dienst voorop te zetten: die hangen niet af van de klik.
- **Printer zelf of foto's van anderen:** allebei, de printer eerst. Van de code-houders gebruikte er maar 1 op ongeveer 70 zijn code (GEZIEN volgens werker Strategie).
- **Print Doctor:** past niet in de huidige focusregel (alleen Click Joints Pro en Click Cuts). Grote markt, maar een nieuw product: dat beslist Thijs.

## Wat alleen Thijs kan doen
1. De printer kopen.
2. Ja of nee op: prijs Split Pro, prijs avatar-dienst, Print Doctor als derde product, de vriezer ontdooien voor Dummy 13 en de generator, en makers zelf laten plaatsen op dortus.com.
3. Twee weken geen nieuwe lagen in de werkwijze, zodat de teams hierboven meetbaar draaien. Opschalen gebeurt binnen de teams: meer makers en Shorts waar het verkoopt.
