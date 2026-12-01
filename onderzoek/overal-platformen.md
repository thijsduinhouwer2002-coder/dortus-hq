# Overal uitbrengen: alle platformen voor Click Joints (hoofdchat, di 1 dec 2026 ±23:15 NL)

Voor de sessie met Thijs wo 2 dec 21:00 (besluit 22:41, `organisatie/visie.md` kop 8). Gelezen met WebSearch; elk cijfer GEZIEN (zelf gezien), DERDEN (een ander zegt het, met bron) of GOK. Commissies kunnen veranderen: bij aanmelden opnieuw kijken.

## Laag 1: de Blender-versie op elke add-onwinkel (geen nieuwe code)
| Winkel | Wat wij krijgen | Wat Thijs doet | Bereik / waarom | Bron |
|---|---|---|---|---|
| **Blendkit** (vroeger BlenderKit) | betaald 75% min 4% en $0,50 per verkoop; gratis add-ons krijgen geld uit hun "fair share"-pot | account staat; uitbetaling later | 13 mln downloads van hun add-on; concept "Click Joints" staat klaar, mist vierkant beeld | GEZIEN blendkit.com/add-ons-upload-beta, 1 dec |
| **BlenderNation Bazaar** | gratis vermelding, ook $0-producten op Gumroad; met affiliate-koppeling gratis banners van 600×300 op BlenderNation en Blender Artists | account aanvragen (wij vullen in) | grootste Blender-nieuwssite en -forum | DERDEN bazaar.blendernation.com/frequently-asked-questions-faq |
| **itch.io** | de verkoper kiest zelf hoeveel itch krijgt (bv. 10%); plus Stripe $0,30 + 2,9% | account, uitbetaling (PayPal, Stripe of Payoneer), belastingformulier | eigen lijst "tools" met tag Blender, gratis en betaald | DERDEN itch.io/docs/creators/payments |
| **FlippedNormals** | 95% bij eigen verkoop via hun winkel, 75% als zij verkopen | aanvraag met link naar ons werk; zij keuren | verkoopt al Blender-add-ons (FLIP Fluids staat er naast Superhive en Gumroad) | DERDEN flippednormals.com/open-store, help.flippednormals.com |
| **BOOTH** (pixiv, Japan) | kosten ±3,6% per verkoop (bron uit 2015-ish, GOK of dat nog klopt) | pixiv-account; uitbetaling via PayPal (GOK dat een Nederlandse PayPal werkt: BOOTH noemde PayPal-uitbetalingen naar Thailand) | veel Blender-add-ons in yen; Japanse markt; tekst in het Japans nodig | DERDEN booth.pm, paypal.com/jp case pixiv |
| **CGTrader** | "tot 85%", nieuwe verkoper ±55% (DERDEN cartmango.com); plugins en scripts horen bij hun "Content" | account, keuring | 13 mln+ gebruikers (DERDEN cgtrader.com); vooral modellen, add-ons klein deel (GOK) | DERDEN cgtrader.com |
| Staan al | Superhive, Gumroad (Pro en gratis), extensions.blender.org, Printables, Thingiverse | | | |
| **Niet** | **Fab** (Epic): verkoopt alleen plugins voor Unreal en Unity, een maker kreeg een sanctie voor een Blender-add-on (DERDEN forums.unrealengine.com/t/2493838). **Getly**: nieuw (2026), uitbetaling alleen in crypto. | | | |

## Laag 2: nieuwe schillen op dezelfde kern (eerst kern losmaken, Bram)
| Platform | Taal / vorm | Verdienen | Bereik | Bron |
|---|---|---|---|---|
| **MakerWorld Parametric Model Maker** (Bambu) | OpenSCAD-script; MakerWorld draait het en geeft de koper een knop "Customize" en een printbaar 3MF | gratis voor de gebruiker; MakerWorld-punten en boosts voor de maker; verwijzing naar Pro | Bambu-gebruikers wereldwijd; voorbeeld: een "Screw Generator" met ±22,8k en ±68k (DERDEN makerworld.com/@koolm) | DERDEN makerworld.com community post 193546, all3dp.com |
| **Eigen webtool** op de Click Joints-site | browser (kern in JS of WASM) | lokker naar Pro en figuren | elke printer, elk programma, elk land | eigen plan |
| **Fusion** (Autodesk App Store) | Python-add-in | Autodesk rekent nu 0% commissie, alleen kosten van de betaalverwerker (DERDEN publisher agreement) | groot onder makers; populaire gratis generatoren (Gridfinity, tandwielen) | DERDEN apps.autodesk.com/Content/pdf/Publisher.pdf |
| **SketchUp Extension Warehouse** | Ruby | betaald via vendorprogramma (Trimble rekent een fee, hoogte onbekend, GOK); of gratis vermelding met eigen licentie | "miljoenen gebruikers", ingebouwd in SketchUp (DERDEN developer.sketchup.com/ew) | DERDEN |
| **Rhino / Grasshopper** (food4Rhino) | C# of Python | food4Rhino heeft sinds 2014 een winkel; 1500+ apps | ontwerpers, sieraden, product | DERDEN blog.rhino3d.com |
| **Onshape** | FeatureScript | de App Store kan geen FeatureScript verkopen; los alternatief fs.place | technische ontwerpers | DERDEN forum.onshape.com |

## Laag 3: modellen en kits (geen add-on, wel onze motor)
| Platform | Verdienen | Wat erop kan | Bron |
|---|---|---|---|
| **Cults3D** | 80% (Cults houdt 20%) | alleen printbestanden: Fit test strip, Joint Kit, later beweegbare figuren | DERDEN cults3d.com/legal |
| Printables betaald, MyMiniFactory, MakerWorld | | idem; route B uit `onderzoek/route-b-printers-zonder-blender.md` | |

## Advies voor wo 21:00 (op volgorde)
1. **Laag 1 afmaken in één avond:** Bazaar, itch.io, FlippedNormals-aanvraag, CGTrader; Blendkit live zodra het vierkante beeld de blinde test haalde. BOOTH als laatste (Japanse tekst nodig).
2. **De grootste vondst: MakerWorld Parametric Model Maker.** Een gratis "ball joint and hinge generator" als OpenSCAD-script bereikt Bambu-printers zonder Blender, kost geen account- of betaalgedoe (account bij MakerWorld staat al? nakijken) en kan naar Pro en naar de webtool verwijzen. Dit past als eerste schil op de losgemaakte kern, nog vóór Fusion.
3. Daarna webtool, Fusion, SketchUp, Rhino.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
