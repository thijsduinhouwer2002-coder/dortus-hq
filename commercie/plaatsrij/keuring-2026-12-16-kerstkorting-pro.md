# Keuring kaart kerstkorting Click Joints Pro, 16 dec 2026 22:10, keurder-kerstkorting
Wat ik keurde: `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md` (onbekend commit, werkbestand 16 dec ±22:00)
Getoetst tegen: onderste regel `organisatie/besluiten.md` (Thijs 16 dec 21:56) en de opdracht van de hoofdchat.
Bronnen zelf gelezen met curl op 16 dec 22:05: Superhive-help artikel 315, Gumroad-help artikel 128, Gumroad-productpagina Pro, Superhive-productpagina Pro, `booth.pm/ja/items/9296907.json`.
Akkoord: nee (drie kleine moet-punten, daarna ja zonder nieuwe volledige keuring)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Superhive-help klopt met de kaart: menu Sale Campaigns, Shop Sale Campaigns, New Sale Campaign; velden Name, Slug, Start Time, End Time, Discount Type, Discount Percent zonder %, "Include All Products", Add Product, oranje knop "Create Sale campaign"; tijden "Central Daylight Time (CDT)"; tot 30 min herindexering; weken vooruit plannen mag; sitebrede sale zet eigen campagne uit; advies een dag afstand; ondergrens $1. | feit (GEZIEN artikel 315, bijgewerkt 23 nov 2026) | hoog | |
| A2 | Gumroad-help klopt: Discounts-tab op Checkout, New discount, alleen letters en cijfers, validity period vooraf, "Automatically apply discount code" in de producteditor bij de prijs, code mag niet verlopen zijn, doorgestreepte prijs, grootste korting wint, niet stapelen, PPP-regel, "Limit to new customers" kan niet samen met automatisch toepassen. | feit (GEZIEN artikel 128) | hoog | |
| A3 | Huidige prijzen kloppen: Gumroad `price_cents` 1900, Studio `price_difference_cents` 3000, Supporter +500 met `quantity_left` 0; Superhive `price` 1900, `min_price` 1900, `max_price` 4900, `on_sale` false; BOOTH `price` "¥ 3,000", één variant. | feit (GEZIEN) | hoog | |
| A4 | Rekensommen kloppen: 19 x 0,7 = 13,30; 49 x 0,7 = 34,30; 24 x 0,7 = 16,80; 3000 x 0,7 = 2100. Bundel: 13,30 + 14,99 = 28,29 > 27, dus bundel blijft goedkoopste route. | feit | hoog | |
| A5 | Tijden kloppen: di 22 dec 00:00 Amsterdam = 21 dec 23:00 UTC = 21 dec 17:00 CST; 27 dec 06:59 Amsterdam = 05:59 UTC = 26 dec 23:59 CST; BOOTH 22 dec 00:00 JST = 21 dec 16:00 Amsterdam, 27 dec 00:00 JST = 26 dec 16:00 Amsterdam; `data-van`/`data-tot` in beide scriptjes juist. Rekent Superhive echt in CDT (UTC-5), dan begint de korting een uur eerder (23:00 Amsterdam op 21 dec) en eindigt hij 05:59; voor de klant onschadelijk. | feit (rekensom) | hoog | |
| A6 | **Fout weekdag:** bij "Venster en prijzen" staat "Eind: **za** 27 dec 06:59 Amsterdam". 27 dec 2026 is een **zondag** (25 dec is vrijdag). Sectie 5 zegt wel goed "zondag 27 december". | feit | hoog | kalender |
| A7 | **Gat in de controle Superhive:** G4 controleert op 22 dec alleen Gumroad. Voor Superhive is er geen controle bij de start, terwijl de grootste valkuil (sitebrede sale zet de campagne stil uit, rood kruisje) pas na S1 kan ontstaan: Superhive kan tot 21 dec nog een wintersale aankondigen. Dan mist elke Superhive-klant de korting terwijl de Shorts en dortus.com hem beloven. | feit (help: "your campaign will be deactivated") | hoog | curl op 22 dec ±00:45 (na de 30 min herindexering): `"on_sale":true` en `"price":1330` op de productpagina; S1 nog eens op 21 dec |
| A8 | **Te late controle Gumroad G2:** zet de hoofdchat het vinkje vandaag aan, dan is de eerste controle pas op 17 dec. Toont Gumroad meteen een doorgestreepte prijs terwijl de code nog niet geldig is (de kaart noemt dit zelf mogelijk, GOK), dan ziet een klant tot de volgende dag $13.30 en betaalt hij bij de kassa $19. | vermoeden over Gumroad, feit over de kaart | midden | controle direct na het opslaan van G2, in een privévenster |
| A9 | Na 26 dec blijft niets hangen: Superhive en de Gumroad-code lopen vanzelf af, de banner verbergt zich vanzelf, het vinkje G2 gaat 27 dec uit, BOOTH alleen bij ja met eigen terugzetmoment. Terugzetplan per winkel met curl-controle is er. | feit | hoog | |
| A10 | Bovenaan staat welke stappen vandaag kunnen, met begindatum. BOOTH staat duidelijk als voorstel. Exacte velden per winkel staan er. | feit | hoog | |
| A11 | Gumroad-help noemt naast het vinkje in de producteditor ook een instelling **"Apply automatically on product pages"** op de kortingscode zelf. De kaart noemt die niet; de hoofdchat kan hem in het formulier van G1 tegenkomen en niet weten wat te kiezen. | feit (help noemt hem), vermoeden over het formulier | midden | het formulier zelf |
| A12 | Superhive Studio-prijs $34.30: dat 30% ook op de licentie-upgrade tot $49 werkt, staat niet in de help. De kaart zet het vet als feit in de tabel. | vermoeden | midden | Superhive-pagina op 22 dec, licentiekeuze Studio |
| A13 | Gumroad Studio $34.30: de kaart zegt zelf GOK en controleert het in G4. Goed. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `check.py` op het bestand: "Controle openbare repo: OK". Geen mailadressen, geen persoonsgegevens; de winkel-URL met `duinhouwer8` is de openbare winkel. | feit | hoog | 2 |
| B2 | Cijfers hebben GEZIEN, DERDEN of GOK met bron, op A12 na. | feit | hoog | 5 |
| B3 | Geen gedachtestreepjes (alleen lijststreepjes). Geen nep-aftelklok, geen "only X left", "last day" pas op 26 dec en dan waar. Niets uit v1.3. | feit | hoog | 5, 8 |
| B4 | Niets ingesteld, alles klaargezet voor de hoofdchat. | feit | hoog | 4, 6 |

## Deel C: zou een klant het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Engelse banner is helder, goed Engels, eerlijk ("on Gumroad and Superhive" voorkomt een belofte voor BOOTH/Jinxxy). Wel droog. | Eén droomwoord ervoor mag: "Christmas sale: turn your character into a poseable figure for 30% less. Click Joints Pro, Dec 22 to 26: ..." | klein |
| C2 | Shorts-beschrijving goed en eerlijk; titel `Christmas sale: Click Joints Pro 30% off, Dec 22 to 26` werkt, maar zegt niet wat het is voor wie het niet kent. | "Your VRoid as a poseable figure: 30% off for Christmas, Dec 22 to 26" | klein |
| C3 | "until tonight" op 26 dec: de korting loopt tot 23:59 US Central, voor Europa en Japan dus langer dan "tonight". Nooit korter, dus eerlijk. | "until midnight US Central time" is preciezer | klein |
| C4 | Japanse regel is natuurlijk en duidelijk. Kleinigheid: `30%OFF：¥3,000 → ¥2,100` leest vlotter als `30%OFF（¥3,000 → ¥2,100）`. | haakjes in plaats van dubbele punt | klein |
| C5 | Japanse klant ziet op 22 dec 's ochtends (JST) nog geen korting op Gumroad/Superhive, terwijl de Engelse tekst "Dec 22" zegt zonder tijdzone. Klein, Japanners kopen via BOOTH. | eventueel "(US and EU time)" in de banner | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Zelfde route als Cleave (automatisch, zonder code, Superhive On sale), alleen de valkuilen van A7 en A8 moeten dicht. |
| Zou ik op basis hiervan kopen? | 8 | Korting is duidelijk en eerlijk; teksten kunnen wervender (C1, C2). |
| Zou Thijs er trots op zijn? | 8 | Stap voor stap uitvoerbaar, niets blijft hangen. |

## Moet (blokkeert akkoord)
1. **A6:** "za 27 dec 06:59" wordt "zo 27 dec 06:59".
2. **A7:** controle Superhive toevoegen: S1 (sitebrede sale) nog eens op ma 21 dec, en op di 22 dec ±00:45 curl op de productpagina: `"on_sale":true` en prijs 1330; zo niet, campagnestatus in het dashboard nakijken (rood kruisje = sitebrede sale) en Shorts/banner aanpassen.
3. **A8:** in G2 de eerste controle direct na het opslaan (privévenster: geen doorgestreepte prijs vóór 22 dec), niet pas op 17 dec.

## Kan (mag later)
- A11: in G1 zeggen wat te doen met "Apply automatically on product pages" op de code (uit laten, het vinkje in de producteditor regelt het; of juist dat gebruiken, maar één van de twee).
- A12: Superhive Studio $34.30 als GOK markeren tot de controle op 22 dec.
- C1 tot C5: teksten iets wervender en preciezer.
