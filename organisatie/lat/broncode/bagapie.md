# BagaPie (Antoine Bagattini, F12 Studio)

Afkijker, ma 30 nov 2026 ±00:30 NL, issue #20. Code uit de zip van Blender Extensions (v11.0.12), alleen gelezen, niets uitgevoerd.

## Wat het is en waarom het telt
Gratis add-on met 50+ gereedschappen (verstrooien, klimop, random arrays, muren, trappen, ramen). Het verdienmodel zit ernaast: dezelfde gratis add-on staat op Superhive als variant van $0 op de pagina van de betaalde assetpakketten.

| Waar | Cijfer | Bron |
|---|---|---|
| Blender Extensions | 115.471 downloads, 31 ratings, versie 11.0.12 | GEZIEN, https://extensions.blender.org/add-ons/bagapie/ |
| Superhive "Baga Pie" | Sales 3600+, Downloads 87500+, 35 ratings gemiddeld 5, bijna 5 jaar online | GEZIEN, https://superhivemarket.com/products/bagapie-assets |
| Superhive BagaIvy (los betaald broertje) | Sales 2000+, 14 ratings, $79 (sale $51,35) | GEZIEN, https://superhivemarket.com/products/bagaivy |
| Superhive bundel van al hun add-ons | $169 (sale $109,85), 1 rating | GEZIEN, https://superhivemarket.com/products/bagapack-addon-bundle |
| Verhouding betaald op Superhive | 3.600 / 87.500 = ±4% van de Superhive-downloads betaalt | GOK (Superhive telt "Sales" en "Downloads" apart; of Sales de $0 meetelt staat er niet) |

Licentie: GPL-3.0-or-later voor de code (GEZIEN, `blender_manifest.toml`); node trees en assets onder een eigen royalty-free licentie, niet doorverkopen (GEZIEN op de Superhive-pagina). 19.450 regels Python (GEZIEN, `wc -l`).

## De prijsladder op één pagina (GEZIEN, Superhive, Cyber Sale 35% korting t/m 2 dec)
| Variant | Sale | Gewoon (sale / 0,65) | Wat |
|---|---|---|---|
| BagaPie Modifier | $0 | $0 | de gratis add-on |
| BagaTips | $6,50 | $10 (GOK, uitgerekend) | add-on + "Support us with a coffee + Gift"; **deze staat standaard aangevinkt**, niet de $0 |
| BagaPie Assets Lite | $25,35 | $39 (GOK) | add-on + 250 assets |
| BagaPie Assets Full | $60,45 | $93 (GEZIEN als max_price 9300) | add-on + 750 assets + biomen + 40 presets |

Let op voor ons: een variant van $0 op Superhive kost een abonnement van $49 of $199 per maand (hoofdchat, #417, 29 nov). BagaPie betaalt dat kennelijk terug met ±3.600 verkopen; wij met 1 Superhive-verkoop niet. Pas weer bekijken na 20 verkopen.

## Wat ze slim doen (bestand en regels)
1. **Bij elk gereedschap een knop "Tutorial" met precies die video.** `bagapie_ui.py` r. 2464 tot 2470: een toggle "Tutorial" in het paneel van Scatter, die opent "Scatter Tutorial" (YouTube, op het goede filmpje) en "Documentation". Niet één algemene hulplink, maar de video van dat ene gereedschap, op de plek waar je vastloopt.
2. **Hulp in het taartmenu.** `bagapie_ui.py` r. 262 tot 273: in het J-menu zelf een blokje "About" met Tutorials en Documentation.
3. **"Common Issues !" in de voorkeuren.** `__init__.py` r. 1516 tot 1570: vijf vaste problemen met de oplossing in twee regels ("When I apply my modifier, everything disappears": apply via het paneel), daaronder "Still get an issue? Contact us on Discord".
4. **"What's new" in de voorkeuren** met per versie de nieuwe dingen en een knop "Full Changelog" naar de versiepagina op Extensions (`__init__.py` r. 1224 tot 1273, kop "What's new in V11 ?").
5. **Gereedschappen aan en uit in de voorkeuren** (`__init__.py` r. 1276 en verder, `add_line` r. 1282): wie maar 5 van de 50 gebruikt, ziet een kort menu.
6. **Netwerkrecht eerlijk uitgelegd** in het manifest: `network = "Open web browser for documentation and tutorials"`. De add-on zelf gaat nergens heen, alleen `wm.url_open` als de gebruiker klikt.
7. **Geen koopknop in de add-on.** Geen enkele link naar Superhive, Gumroad of de betaalde pakketten in de code (grep op buy, market, superhive, gumroad: 0, GEZIEN). Het verkopen gebeurt op de winkelpagina, niet in Blender (zelfde les als ND).

## Wat gebruikers zeggen (reviews op Extensions, GEZIEN)
- "It's insane to me that this addon is free. It's unbelievably powerful."
- "Absolutely wonderful addon, and the fact that it's available here, on Blender's Extension browser, is incredible."
- "Currently i am a student so i can't support you, But when i grew up I am promising That i will support you"
Geen klachten in de zichtbare reviews. De lof gaat over gratis en veel; dat is waar hun bereik vandaan komt.

## Wat wij ervan leren
- **Click Cuts (Productbouwer), `split_joints/paneel.py` r. 83:** naast Draw cut een klein afspeelknopje naar onze eigen Short "No seam through the face? Draw your own cut" (https://youtube.com/shorts/lpwzHKMwZ-s, live sinds 29 nov, `commercie/geplaatst.md`). Draw cut is het lastigste gereedschap (lijn trekken in de 3D-weergave) en we hebben precies die video al. Elke klik is ook een weergave op ons kanaal. Gat uit de lat Click Cuts, regel "Uitleg": Cleave heeft 2 tutorials op de pagina, wij alleen tekst. Gezet als issue bij de Productbouwer.
- **Click Joints Pro (Bram):** de ladder gratis, fooi, klein pakket, groot pakket werkt bij BagaPie omdat het gratis deel veel geeft en de betaalde delen inhoud zijn (assets), geen afgeknepen knoppen. Onze Lite van $3 ("same code as the free version") verkocht 0 (GEZIEN, stand.md): een fooivariant moet iets extra's geven ("+ Gift"), niet hetzelfde. Geen issue nu: bouwstop Pro tot 20 verkopen.
- **"Common Issues" in Blender:** Click Cuts heeft al een goede FAQ op dortus.com/click-cuts/#faq en de ?-knop; de meeste problemen daar (installeren, Safari pakt uit) spelen vóór de add-on draait. Daarom niet als issue gezet.
