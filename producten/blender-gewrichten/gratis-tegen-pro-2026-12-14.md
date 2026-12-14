# Gratis tegen Pro: is gratis te goed, en hoe leiden we gratis gebruikers naar Pro (14 dec 2026)

Vraag Thijs 14 dec: "als gratis te goed is dan zou ik hem toch ietsje nerfen, en wel echt ff kijken of we toch niet op meer manieren de mensen naar de click joints pro kunnen lokken". Onderzoek en voorstel, niets gebouwd en niets uitgebracht. Let op: op 12 dec zei Thijs nog "de gratis versie wordt niet slechter gemaakt" (`commercie/plaatsrij/2026-12-12-gratis-tegen-pro-tijd.md`); dit voorstel houdt rekening met allebei.

## Advies in 5 regels
1. Ja, gratis is goed genoeg voor een hele figuur: 8 van 9 gewrichten op de VRoid-voorbeeldavatar, ±50 klikken, voor een beginner 20 tot 30 minuten (meting 12 dec GEZIEN, tijd GOK). Maar het grootste lek is het kanaal, niet de kracht: bijna alle 1007 downloads komen van extensions.blender.org, en daar mogen we in Blender niets over Pro laten zien (regels 6.1 en 6.3).
2. De keuze voor Thijs is recht: nu niet nerfen, of N2 (pen en gat alleen in Pro, gratis houdt kogel en kom). "v1.3 alleen in Pro" is geen nerf, dat besloot Thijs al op 12 dec (`organisatie/besluiten.md` r. 105). Een harde grens zoals "hooguit 4 gewrichten" kan niet: dat is betalen om iets vrij te krijgen, verboden door regel 3.10 op extensions.blender.org.
3. Mijn advies: nu niet nerfen. N2 raakt 1007 gebruikers bij de update, riskeert dat de eerste review (er zijn er 0) een boze wordt, en lost het kanaalprobleem niet op. Kiest Thijs toch voor een nerf, dan N2 en niets anders.
4. Doe deze twee: (a) op al onze eigen pagina's de eigen gratis build (met Pro-knoppen) als eerste downloadknop, Extensions als tweede; (b) in die eigen build een teller: na het derde gewricht met de hand "3 joints placed by hand. Figure from rig places all of them at once." met één knop naar Pro.
5. Moet los hiervan nu: de Pro-alinea op de listing van extensions.blender.org staat er nog (GEZIEN 14 dec), terwijl regel 6.2 dat verbiedt en de hoofdchat op 11 dec besloot hem weg te halen; vervang hem door de toegestane steunzin.

## Deel A: onderzoek

### A1. Wat kan gratis, wat alleen Pro
Bronnen: code `click_joints/*.py` en `click_joints/betaald/*.py` (labels van de knoppen, GEZIEN), `CHANGELOG.md`, `architectuur.md`, listing extensions.blender.org, Gumroad gratis en Pro, Superhive Pro (alle drie curl 14 dec 2026 ±09:15 UTC, GEZIEN).

| Functie | Gratis 0.1.11 | Pro Personal $19 / Studio $49 |
|---|---|---|
| Place joint: kogel en kom, of pen en gat, één gewricht per klik op de 3D-cursor | ja | ja |
| Bereik in graden (8 richtingen), rood waar het botst, Auto size | ja | ja |
| Passingring groen, geel, rood met wand in mm, speling in mm | ja | ja |
| Check mesh, Make watertight (ook kleren en haar op hetzelfde rig samen, sinds 0.1.9) | ja | ja |
| Convert to mm (Mixamo, FBX van 17 m) | ja | ja |
| Load sample character (117 mm) | ja | ja |
| Export STL of 3MF, één bestand per deel, alle delen | ja | ja |
| Figure from rig: de hele figuur met één knop, eindstops uit het rig | nee | ja |
| Place hinge: scharnier met eindstop op 90, 115 of 135 graden en achterstop | nee | ja |
| Zes lichaamsdeelknoppen voor modellen zonder rig (Place figure joint, enkel erbij) | nee | ja |
| Fit test strip: vijf testgewrichten van 0,10 tot 0,30 mm | nee | ja |
| Make figurine: één beeldje met magneetvoet | nee | ja |
| Dunne kleding zoals rokken blijft in de delen (Pro 1.2.25) | nee | ja |
| Nek met haar dat de rug raakt (gratis weigerde, Pro 1.2.24 lost het op) | nee | ja |
| Verkopen van wat je maakt (licentie) | GPL, mag alles met de code; geen aparte verkooplicentie | alleen Studio |

Drie builds uit één bron (`architectuur.md`, "Twee builds" en "Direct-zip"): de extensions-zip (noemt Pro nergens), de eigen gratis build `click_joints_direct` (zelfde functies plus drie Pro-knoppen met slotje en "Get Pro", alleen voor eigen winkels) en Pro.

### A2. Hoe ver kom je met gratis tot een printbare figuur
- Meting 12 dec (GEZIEN, `commercie/plaatsrij/2026-12-12-gratis-tegen-pro-tijd.md`, script `sneeuwbal/meet_gratis_tijd.py`, uitslag `sneeuwbal/meting-2026-12-12-gratis.json`): VRoid AvatarSample_D op 300 mm. Gratis 0.1.9 plaatste 8 van 9 gewrichten (nek geweigerd) in 56 s rekentijd; Pro 1.2.24 plaatste 9 van 9 met één knop in 222 s.
- Klikken: ±50 voor gratis, telling op papier (GOK). Tijd van een beginner: 20 tot 30 minuten (GOK, niet met een mens gemeten).
- Wat gratis mist voor een goede figuur: knieën en ellebogen worden kogels of pennen zonder eindstop (knie kan naar achteren klappen), geen testkaartje voor de speling, rokken en de nek op VRoid gaan mis.
- **Oordeel:** waarschijnlijk wel (GOK): de meting was een script, geen mens, en gaf 8 van 9 gewrichten, zonder eindstops en zonder nek. Iemand met geduld komt met gratis dus tot een bijna complete poseerbare figuur, naar onze schatting in 20 tot 30 minuten. In die zin is gratis te goed. Of dat de reden is dat er weinig verkocht wordt, is niet bewezen: we weten niet hoeveel gratis gebruikers ooit een hele figuur maken (geen meting in de add-on, 0 reviews op 1007 downloads, GEZIEN). Dat 0 van 1007 iets terugzegt, wijst eerder op mensen die na één proef stoppen (GOK).

### A3. Wat mogen we waar
**extensions.blender.org**, Terms of Service, "Last updated: 10 August 2026" (curl 14 dec 2026, GEZIEN, https://extensions.blender.org/terms-of-service/), letterlijk:
> (3.1) No surprises: An extension must have an easy-to-read description mentioning everything it does. It must be abundantly clear from the extensions listing what functionality it offers, and users should not be presented with unexpected experiences when they download and install the extension.

> (3.3) Extensions offered on extensions.blender.org should be fully functional, documented and actively maintained products.

> (3.10) It is not allowed to have additional requirements (such as purchasing additional content, registration on external service, payments or keys, etc.) blocking functionality of the extension.

> (6.1) Advertisements (links to commercial and funding websites, donation buttons, images or text labels prompting users to purchase anything) are not allowed inside the Blender UI. Linking to external funding platforms is allowed on the platform (in the extension's description).

> (6.2) The description and images on the platform should only showcase features that are available in the version that is available on the platform. Showcasing features from commercial versions will be considered an advertisement and is not allowed.

> (6.3) Extension must not use Blender's UI elements to promote its updates, commercial versions, or other extensions.

Wat dat betekent (onze lezing):
| Vraag | Op extensions.blender.org | Bron |
|---|---|---|
| Mag gratis beperkter zijn dan Pro? | Ja, zolang wat erin zit volledig werkt. Een functie die er gewoon niet in zit is geen probleem. | 3.3 |
| Mag er een proefversie, een grens (hooguit N gewrichten) of een vergrendelde knop in? | Nee. Een grens die met betalen weggaat is "payments or keys ... blocking functionality". Een knop met slotje is een label dat tot kopen aanzet. | 3.10, 6.1 |
| Mag er een Pro-knop, Pro-tekst of telling "Pro doet dit in één klik" in Blender? | Nee. | 6.1, 6.3 |
| Mag een functie uit gratis weg? | Ja, als de beschrijving het meteen zegt en er in Blender geen verwijzing naar Pro komt. De update gaat opnieuw langs de moderatoren. | 3.1, 6.3 |
| Mag de beschrijving Pro noemen? | Alleen als steunlink, zonder Pro-functies. Zo doet UniV het ("The addon is free, but you can support the author and purchase this addon from Blender Marketplace", curl 14 dec GEZIEN, 118.621 downloads). | 6.1 tweede zin, 6.2 |
| Mag de knop "Rate Click Joints" (0.1.11)? | Ja, die gaat naar de reviews op het platform zelf en noemt geen Pro. | 6.1 |

**Wat nu op de listing staat (curl 14 dec, GEZIEN):** een alinea "Click Joints Pro" met Pro-functies ("cuts it into printable parts with joints at the shoulders, elbows, hips and knees. Knees and elbows get hinges that stop where your rig stops. It also makes a Fit test strip"). Dat is "showcasing features from commercial versions" (6.2). Besluit hoofdchat 11 dec 17:58 (`organisatie/besluiten.md` r. 103): Pro-alinea weg. Nog niet uitgevoerd. Een moderator kan de listing verbergen; dan verliezen we het kanaal van 1007 downloads.

**Eigen winkels (dortus.com, itch, Gumroad gratis, BOOTH gratis, Printables, GitHub):** daar gelden de regels van extensions.blender.org niet. Pro-knoppen, slotjes, tellers, kortingscodes en een proefversie mogen. Masterplan-regel (CLAUDE.md): Pro-knoppen alleen in de gratis versie van eigen winkels. Zo staat het al: de eigen build heeft sinds 0.1.9 drie slotknoppen en "Get Pro" (`architectuur.md`). Twee kanttekeningen: de code is GPL, dus wie wil haalt een grens eruit (in de praktijk doet bijna niemand dat, GOK); en de eigen build krijgt geen automatische updates in Blender (dortus.com levert nu 0.1.10, extensions 0.1.11, GEZIEN).

**Waar de gratis gebruikers zitten:** extensions.blender.org 1007 downloads (GEZIEN 14 dec), Gumroad gratis 0, Printables-model van de add-on 2, itch onbekend (`meters/stand.md` 14 dec 07:23). De eigen build bereikt dus bijna niemand. Ook dortus.com stuurt bezoekers eerst naar Extensions: de bovenste knop is "Try it free on Blender Extensions", de eigen zip staat pas daaronder (curl 14 dec, GEZIEN).

### A4. Hoe anderen de grens trekken
| Add-on | Gratis | Betaald | Waar de grens ligt | Bron |
|---|---|---|---|---|
| FLIP Fluids | Demo-add-on, "can do almost everything that the full version can" | Volledige versie op Superhive | Watermerk in de gesimuleerde mesh, geen Mixbox-kleurmenging, geen voorbeeldscènes. De demo staat niet op extensions.blender.org (404). | DERDEN: https://github.com/rlguy/Blender-FLIP-Fluids/wiki/FLIP-Fluids-Demo-Addon, https://superhivemarket.com/products/flipfluids (curl 14 dec) |
| TrailPrint3D | Gratis add-on, ook als model op Printables (3.885 downloads, 1e op "blender addon") | Premium via Patreon | Premium-functies met slotje in de gratis add-on; ons voorbeeld voor de eigen build | DERDEN via ons eigen onderzoek 27 nov: `producten/blender-gewrichten/vindbaar/printables-addon.md` |
| UniV | Volledig gratis op extensions.blender.org, 118.621 downloads, 79 beoordelingen | Zelfde add-on te koop op Superhive als steun | Geen grens: kopen is steunen, één zin in de beschrijving | GEZIEN: https://extensions.blender.org/add-ons/univ/ (curl 14 dec) |
| BagaPie | Volledig gratis op extensions.blender.org, 118.956 downloads, 31 beoordelingen | Niet nagekeken | Gratis is het hele gereedschap; geen Pro in de listing | GEZIEN: https://extensions.blender.org/add-ons/bagapie/ (curl 14 dec) |
| RetopoFlow 4 | Geen gratis versie gevonden op de winkelpagina | $59.99, 12.300+ verkopen, GPL | Alles betaald, verkoopt op vertrouwen (65 beoordelingen) en steun | GEZIEN: https://superhivemarket.com/products/retopoflow (curl 14 dec) |

Les: wie op extensions.blender.org staat, geeft daar het hele product of een duidelijk eigen gratis product, en verdient via een steunzin of via functies die een groep echt mist (FLIP: watermerk). Niemand die we vonden zet een grens van N keer gebruiken in een gratis versie op het platform. Het watermerk van FLIP werkt omdat het de uitkomst raakt, niet het proberen.

## Deel B: voorstel

### B1. Nerf-opties (hooguit 3)
| # | Nerf | Wat het doet met een hele figuur in gratis | Kost aan goodwill en reviews | Mag op extensions.blender.org? |
|---|---|---|---|---|
| N1 | **Bevriezen** (geen echte nerf: al besloten door Thijs op 12 dec, besluiten r. 105). Gratis krijgt alleen nog reparaties; alles uit v1.3 alleen in Pro. | Niets nu; de afstand groeit met elke Pro-versie. | Geen. | Ja. |
| N2 | **Pen en gat alleen in Pro.** Gratis houdt kogel en kom. | Knieën en ellebogen worden kogels, op slanke ledematen vaker "Too thin" (GOK). Een hele figuur met gratis wordt merkbaar slechter; het scharnier van Pro valt meer op. | Midden tot hoog (GOK): wie de pen gebruikt verliest hem bij de update in Blender; met 0 reviews kan de eerste review boos zijn. Listing, beelden en docs moeten mee. | Ja, als de beschrijving het meteen zegt (3.1) en Blender geen Pro noemt (6.3). Opnieuw langs de moderatoren. |
| N3 | **Grens: hooguit 4 gewrichten per bestand.** | Een hele figuur kan niet meer in één bestand. | Hoog: voelt als een proefversie, past niet bij "Make your own character move, for free". | Nee: 3.10 (betalen om functies vrij te krijgen) en 3.3 (volledig werkend). In de eigen build mag het, maar daar is het zinloos zolang de volledige gratis versie op Extensions staat. Afraden. |

Advies: N1 loopt al. Nu geen N2: eerst de ideeën hieronder. Oordeel over N2 pas als de eigen zip minstens 100 keer gedownload is (GOK als drempel; nu bereikt de eigen build bijna niemand, dus een termijn van 14 dagen zou niets meten). Geeft de eigen build bij 100 downloads 0 kliks met `utm_source=free-addon`, dan is N2 de volgende stap. N3 nooit.

### B2. Andere manieren om gratis gebruikers naar Pro te leiden
Verkoop per link is de maat; elke link krijgt een eigen utm. Impact is overal GOK: Click Joints Pro heeft 6 verkopen (Gumroad 4, Superhive 2, GEZIEN `meters/stand.md`) en geen enkele met een utm, dus geen basis om te rekenen.

| Rang | Idee | Verwachte impact (GOK) | Werk | Regels |
|---|---|---|---|---|
| 1 | **Eigen build als eerste gratis download** op dortus.com (bovenste knop wordt "Download free" naar de eigen zip, Extensions eronder als "also on Blender Extensions"), en ook op itch, Gumroad gratis, BOOTH gratis en Printables de eigen build. Eigen zip meteen bijwerken naar 0.1.11. | Midden: iedereen die via onze pagina's komt ziet daarna in Blender de drie Pro-dromen. Nu gaan die bezoekers naar de build zonder Pro. | Klein: één knop en één zip op dortus.com (eigenaar site), zip in de winkels (hoofdchat). | Mag: eigen winkels. Nadeel: geen automatische updates, en de teller op Extensions groeit trager. |
| 2 | **Teller in de eigen build.** Na het derde gewricht met Place joint een regel onder de slotknoppen: "3 joints placed by hand. Figure from rig places all of them at once." met "Get Pro" (`utm_content=teller`). Telt per bestand, geen venster. | Midden: komt precies op het moment dat het handwerk gaat vervelen, en meet zichzelf via de utm. | Klein: één teller in de scene en één regel in `direct.py`, plus toets in `toets_direct_zip.py`. | Mag alleen in de eigen build (6.1, 6.3); `toets_direct_zip.py` bewaakt al dat de extensions-zip Pro nergens noemt. |
| 3 | **Listing op extensions.blender.org: Pro-alinea eruit, steunzin erin** ("Click Joints is free and stays free. If it saves you time, you can support development by buying Click Joints Pro on Gumroad.", tekst al gekeurd in `platformen/blender/verwijzing-pro.md`). | Klein voor verkoop, groot voor het risico: houdt het kanaal van 1007 downloads open. | Klein: plakken op de beheerpagina (hoofdchat). | Moet, regel 6.2. |
| 4 | **"Pro demo" in het Pro-venster van de eigen build:** "Not sure it works on your character? Send it, we show you Pro on it, free." met mailknop. | Klein tot midden: haalt de grootste twijfel weg (werkt het op mijn personage), staat al op Gumroad en Superhive. | Klein. | Mag alleen in de eigen build. |
| 5 | **Mail na gratis download via Gumroad Workflows** (5 mails klaar in `commercie/plaatsrij/2026-12-13-gumroad-workflows.md`). | Midden zodra het kan, maar raakt alleen Gumroad-downloaders (nu 0). | Klein, maar geblokkeerd: Gumroad eist $100 verkopen en een uitbetaling (GEZIEN in `geplaatst.md`, 3 en 8 dec); Gumroad bruto nu $86.75. | Mag. |
| 6 | **FREE2PRO vast maken** (25% voor gratis gebruikers, nu tot 17 dec op Gumroad gratis, GEZIEN) en de code ook in de eigen build en de docs. | Klein: korting helpt pas als iemand al wil. | Klein, maar prijsbesluit: Thijs. | Mag op eigen plekken; niet in de extensions-build. |
| 7 | **Kopersfoto's en printfoto's** bij Pro en in het Pro-venster. | Midden op termijn; nu nul, want er zijn geen foto's van echte prints. | Groot: hangt af van kopers en gratis gebruikers (Thijs heeft geen printer). | Mag; op Extensions alleen foto's van gratis werk (6.2). |
| 8 | **Pro-proefversie in eigen winkels** (bijvoorbeeld 1 figuur of 7 dagen). | Onbekend. | Groot: extra build, sleutel of teller, uitleg; GPL maakt de grens makkelijk weg te halen. | Mag alleen buiten Extensions (3.10). Afraden voor nu. |

### B3. De twee gekozen
1. **Eigen build als eerste gratis download op al onze eigen pagina's** (idee 1). Beste verhouding: klein werk, en zonder dit zien de mensen die via onze pagina's komen de Pro-knoppen nooit. Meting: downloads van de eigen zip en kliks met `utm_source=free-addon` per week. Let op: voor `click-joints-free.zip` op dortus.com is er nog geen teller in `meters/stand.md`; die moet er bij dit idee bij (tellerlink of serverlog), anders zie je de drempel van 100 niet.
2. **Teller in de eigen build** (idee 2). Raakt de gebruiker op het moment dat het handwerk zwaar wordt, zonder de gratis versie slechter te maken. Meting: verkopen met `utm_content=teller`.

Plus, los van de keuze en zonder verkoopdoel: idee 3 (Pro-alinea van de listing halen) moet, anders riskeren we het hele kanaal.

## Wat niet in dit voorstel zit
- Niets gebouwd of uitgebracht. De teller en de nerf zijn werk voor de bouwer van Click Joints, na een ja van Thijs (N2 en de prijs bij idee 6 zijn besluiten van Thijs).
- De feedbackpagina "What stopped you?" op dortus.com maakt een andere agent; die zou de vraag "waarom niet gekocht" direct beantwoorden en kan N2 alsnog onnodig maken.
