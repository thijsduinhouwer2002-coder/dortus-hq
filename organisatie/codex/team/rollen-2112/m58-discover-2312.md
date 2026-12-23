# M58 · Gumroad Discover: toelating, volgorde en onze zes producten · wo 23 dec 2026, 08:55 tot 09:30 NL · CONCEPT, niets geplaatst
**Eerst Thijs vragen:** in de gelezen hulppagina's en code staat geen vraag over hoe een product is gemaakt. Komt die vraag toch in een mail, dan eerst naar Thijs. Ook voor Thijs: welk eigen account hij koppelt (punt 1 van de kliklijst).
**Uitslag:** categorie, tags en beoordelingen staan overal ingevuld. **Omzet bepaalt de plek, tags bepalen alleen of je meedoet.** Er is nog $2,76 nodig. Bron tenzij anders vermeld: GEZIEN in [hulp 79](https://gumroad.com/help/article/79-gumroad-discover), [hulp 13](https://gumroad.com/help/article/13-getting-paid) en de code `app/modules/product/searchable.rb` en `recommendations.rb` op github.com/antiwork/gumroad.
## 1. De $100 en de controle
- **Telt:** het saldo op Payouts na kosten, uit echte verkopen. **Telt niet:** PayPal via onze eigen koppeling (gaat rechtstreeks naar PayPal), codes van 100% ($0), eigen aankopen en aankopen door huisgenoten of partner. Een gewone kaartverkoop van Pro ($13.30) of Click Bind ($14.99) is genoeg (berekend). Een terugbetaling kan ons weer onder $100 brengen.
- **Controle:** hulp 79 zegt gemiddeld 3 weken, hulp 13 zegt 1 tot 3 weken en "typically 3-4 sales with a balance over US$100". Versnellen kan niet. Een eigen social account koppelen geeft de controle meer houvast, zonder garantie.
- **Afwijzing kan komen door:** eigen aankopen, gestolen kaarten, veel chargebacks, materiaal van een ander, verboden producten, misleidende verkoop ([hulp 160](https://gumroad.com/help/article/160-suspension), [161](https://gumroad.com/help/article/161-what-gumroad-considers-fraud), [155](https://gumroad.com/help/article/155-things-you-cant-sell-on-gumroad)). De precieze regels houden ze geheim.
- **Daarna per product:** gepubliceerd, categorie, beoordelingen zichtbaar en minstens 1 geslaagde verkoop. Volgens de code telt een gratis download daar waarschijnlijk ook voor (afgeleid, niet bevestigd). Het tabblad Share noemt per product wat ontbreekt.
## 2. Hoe Discover en zoeken rangschikken
- **Meedoen:** elk zoekwoord moet in titel, makernaam, beschrijving of tags staan. Samenvatting telt niet. Geen meervouden: "3d print" vindt "3d printing" niet, "add-on" vindt "addon" niet.
- **Volgorde:** Gumroads kosten op onze verkopen van de laatste 3 maanden, dan omzet van 3 maanden, dan nieuwste. Best sellers: kosten over 12 maanden. Hot and new: jonger dan 90 dagen, op omzet. Beoordelingen tellen alleen bij het sterrenfilter en bij sorteren op beoordeling. Zoeksuggesties kijken alleen naar de titel. Bezoekers met een winkelmand of aankopen krijgen eerst persoonlijke tips.
- **Gevolg:** gratis producten staan onderaan. Op "blender" (27.537 uitslagen) maken we geen kans, op smalle woorden wel: articulated figure 87, ball joint 87, poseable figure 34, figurine blender 7. Producten zonder beoordeling staan daar soms al in de top 4 (action figure stl: nummer 2 kost $3.97). Welke plek wij krijgen is GOK. Een verkoop via Discover kost 30%.
## 3. Vergelijking: best verkocht in Blender over 12 maanden, cursussen weggelaten
| | Hair Tool | UVPackmaster | CatPin | Goo Physics | VoxelVision | Wij |
|---|---|---|---|---|---|---|
| Beoordelingen | 1.016 | 355 | 94 | 38 | 53 | 0 |
| Tags | 4 | 5 | 5 | 4 | 5 | 10 per product |
| Covers | 7 | eigen pagina | eigen pagina | 2 | 8 | 6, 4, 3, 2, 2, 1 |

Alle vijf staan in 3D > 3D Assets > Blender. "Blender" staat in de titel bij drie van de vijf en als tag bij vier. **Ons gat is verkoop en beoordelingen, niet het aantal tags.**
## 4. Nieuwe tags, letterlijk (10 per product, hooguit 20 tekens; nagerekend: geen van 65 geteste zoekwoorden valt weg)
| Product (covers) | Categorie | Tags | Titel (eerst keuren) |
|---|---|---|---|
| Pro (6) | blijft 3D > 3D Assets > Blender | blender, blender addon, 3d printing, 3d print, action figure, articulated figure, anime figure, figurine, vroid, vrchat | blijft |
| Gratis Click Joints (4) | blijft Blender | blender, blender addon, free addon, 3d printing, 3d print, action figure, articulated figure, poseable figure, figurine, ball joint | Click Joints Free (Blender add-on): ball joints for 3D printed figures |
| Bundel (1) | blijft Blender | blender, blender addon, 3d printing, action figure, articulated figure, figurine, ball joint, rigging, weight painting, vroid | Pose & Print Bundle: Click Joints Pro + Click Bind for Blender |
| Click Bind (2) | blijft Blender | blender, blender addon, blender 3d, rigging, skinning, weight painting, weight paint, auto weights, armature, vroid | blijft |
| Click Cuts (3) | blijft Blender | blender, blender addon, 3d printing, 3d print, split model, model splitting, 3d model cutting, connectors, cosplay prop, stl | Click Cuts (Blender add-on): split 3D models for your printer bed |
| Gratis figuur (2) | blijft Self Improvement > Crafts & DYI > 3D Printing | stl file, stl, 3d printing, 3d print, 3d model, action figure, anime figure, articulated figure, figurine, free | blijft |

**Grootste fout nu:** Click Cuts mist het woord "addon" en doet dus niet mee op "blender addon". Eerste zinnen mogen blijven. Covers: bundel van 1 naar 3 met goedgekeurde beelden van Pro en Click Bind; Gumroad raadt een beeld als eerste aan, geen video.
## 5. Hoofdchat klikt aan
1. Settings > Social connections: Thijs koppelt zijn grootste eigen account. Mag nu al; tijdens de controle is het volgens Gumroad het enige wat helpt.
2. Per product > Share: lees de gele lijst "isn't on Gumroad Discover yet", vervang de tags, laat categorie en "Display your product's 1-5 star rating" staan, Save. **Controleer daarna de titel met curl:** op 16 dec zette opslaan op Share de titel van Pro terug.
3. Click Bind en bundel > Product > Settings: "Specify a refund policy" op **30-day money back guarantee**. De tekst belooft 30 dagen, het vakje is leeg (GEZIEN). Pro en Click Cuts staan goed op 14 dagen.
4. Gratis figuur > Content: zet de zip zelf op Gumroad. Nu staat er geen bestand, alleen een link naar buiten (logboek 6 dec). Geen verbod, wel netter voor de controle.
## 6. Voorkomen tot de controle klaar is
- Niet zelf kopen, ook niet via bekenden, en geen verkoop vragen "om de $100 te halen". Geen beoordelingen kopen of belonen.
- PayPal niet loskoppelen: opnieuw koppelen kan mislukken. Terugbetaalvragen dezelfde dag beantwoorden. Click Cuts belooft nog "or one 3MF" terwijl M38 daar een fout meldt: eerst weghalen. Geen figuren van anderen in beelden of tags. Uitbetaalgegevens, naam en land niet wijzigen.
**Niet gekeken:** de covers zelf op inhoud, het dashboard, en of Click Bind en de bundel al een geldige verkoop hebben (staat in de gele lijst).
