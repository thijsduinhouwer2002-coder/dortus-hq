# Keuring vindbaarheid Click Cuts en Pin Cut op itch.io, wo 9 dec 2026, Daan

Keurder: Daan (niet de maker). Niets gebouwd of aangepast. Alles met curl (geen WebFetch), beelden met de Read-tool.

## Kort
| Bestand | Akkoord | Moet |
|---|---|---|
| `2026-12-09-clickcuts-vindbaar.md` | **Akkoord: ja** voor de meting en kans 1 (mag nu geplaatst). **Akkoord: nee** voor kans 3 zoals hij er staat | M1 (timing kans 3) |
| `2026-12-09-pincut-itch.md` | **Akkoord: ja** (tekst en omslag) | geen |

---

# Deel 1: Keuring `commercie/plaatsrij/2026-12-09-clickcuts-vindbaar.md`
Wat ik keurde: het bestand zoals het nu in de werkmap staat (niet gecommit).
Akkoord: ja voor meting en kans 1; nee voor kans 3 (zie M1)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Steekproef itch "split model for 3d printing": plek 1 BedSplit Lite, 2 BedSplit, 3 Click Cuts. Klopt met de tabel. | Feit (curl 9 dec) | hoog | |
| A2 | Steekproef itch "split stl": plek 1 Click Cuts, dan Dark Chess Queen, PrintForge Split & Pin. Klopt. | Feit | hoog | |
| A3 | Steekproef Gumroad "split stl": CatPin, Cleave, Split 3D Print bovenaan, Click Cuts niet op de eerste pagina. Klopt. | Feit | hoog | |
| A4 | `superhivemarket.com/products/click-cuts` geeft HTTP 403. Klopt (nog niet live). | Feit | hoog | |
| A5 | Gumroad Discover-uitleg: de vier aangehaalde zinnen ($100 uit echte verkopen, risk review gemiddeld 3 weken, minstens één verkoop, categorie, ratings aan) staan letterlijk op het help-artikel 79. Conclusie "betere Gumroad-titel brengt nu geen Discover-bezoekers" volgt daaruit. | Feit | hoog | |
| A6 | Kans 1: oude korte beschrijving klopt met de live og:description van https://thijs-dortus.itch.io/click-cuts. De pagina noemt "Version 1.1.21" en verkoopt `click_cuts-1.1.21.zip` (GEZIEN). | Feit | hoog | |
| A7 | "Thin helmet shells get pins too" klopt met CHANGELOG 1.1.21 op main ("helmet, mask or armor shell with a thin wall (we tested 2 and 3 mm) ... adds a small round boss ... with the pin hole"). Getest op 2 en 3 mm wanden, dus de zin belooft niet meer dan getest. Alleen bij Pins (niet bij Magnets of Rods), maar de zin staat na "with pins", dus eerlijk. | Feit | hoog | |
| A8 | Tag `miniatures` naar `helmet`: redelijk, kost niets, eerlijk als GOK gemerkt. | Vermoeden (effect) | midden | meting met `zoekplek.py` na 2 dagen |
| A9 | Kans 3, inhoud mail: "Since the submission we have released version 1.1.21. It adds pins for thin walls ... and a new joint type for rods." Ingediend 27 nov; Rods kwam in 1.1.20 (8 dec), dunne wanden in 1.1.21 (9 dec), beide na de indiening. Ten opzichte van de ingediende versie voegt 1.1.21 dus echt allebei toe: de zin is waar. Strikt per versie hoort Rods bij 1.1.20 (zie K2). | Feit | hoog | CHANGELOG + git log |
| A10 | Kans 3, toon: vriendelijk, kort, biedt hulp aan, geen haast, geen eigen sale. Goed. | Feit | hoog | |
| A11 | Kans 3, timing: CLAUDE.md regel 4 zegt **één** vriendelijke herinnering na 5 dagen. Die ging al: vraag 3 dec, herinnering 8 dec 22:44 (`commercie/geplaatst.md` regel 434: "Volgende stap alleen als zij antwoorden"; ook 7 dec: "nogmaals vragen zou zeuren"). Een bericht op zo 13 dec dat weer vraagt of de review klaar kan is een tweede herinnering. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Cijfers met GEZIEN, DERDEN (met link) en GOK gemerkt. | Feit | hoog | regel 5 |
| B2 | Geen persoonsgegevens (alleen voornaam support "Adam" en "Thijs / Dortus" als ondertekening, geen adres of mail). | Feit | hoog | regel 2 |
| B3 | Kans 3 als vaste stap op 13 dec gaat tegen "één vriendelijke herinnering" en tegen het besluit van de hoofdchat van 8 dec in. | Feit | hoog | regel 4 |
| B4 | Punt 4 onder "Wat dit zegt": BedSplit "gebruikt bijna dezelfde 10 tags" maar heeft er 8 (tabel in het Pin Cut-bestand). Intern, klein. | Feit | hoog | regel 5 |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De nieuwe tagline is een zin langer en eindigt op de functie die niemand anders noemt. Goed voor de helmzoeker. | Eventueel "Cosplay helmets and other thin shells get pins too." zodat het woord cosplay in de zichtbare zin staat. | klein |

## Deel C: is het goed genoeg?
Geen nieuw beeld in dit bestand; tekstwijziging klein. Geen cijfers nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
- **M1 (kans 3):** niet als vaste stap op zo 13 dec versturen. Vervang "pas vanaf zondag 13 dec" door: "alleen als Superhive antwoordt of iets vraagt, als antwoord in het gesprek van 3 dec". Wil de hoofdchat toch een tweede bericht, dan is dat een bewust besluit van de hoofdchat (en dan alleen het aanbod van de nieuwe versie, zonder opnieuw te vragen of de review klaar kan). De mailtekst zelf is goed.
- **K1:** "bijna dezelfde 10 tags" wordt "bijna dezelfde tags (8)".
- **K2:** in de mail eventueel "versions 1.1.20 and 1.1.21 add pins for thin walls ... and a new joint type for rods", of "the current version, 1.1.21, adds ...". Beide waar; huidige zin is ook waar.
- **K3:** zie C1.

Kans 1 mag nu door de hoofdchat geplaatst worden: gekeurd door Daan.

---

# Deel 2: Keuring `commercie/plaatsrij/2026-12-09-pincut-itch.md`
Wat ik keurde: het bestand (werkmap), de zip-gegevens, `producten/blender-splitser/lite/plakkaart.md`, `click_cuts_lite/__init__.py` en manifest, de omslag `ontwerp/cuts-lite-eerste/beelden/pincut-itch-cover-630x500.png` op 630x500 en verkleind tot 315x250, naast de omslagen van BedSplit Lite en BedSplit (og:image, curl 9 dec).
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De beschrijving is woordelijk gelijk aan de gekeurde beschrijving in `plakkaart.md`, plus installatie, licentie en de regel naar Click Cuts. | Feit | hoog | |
| A2 | Code: knoppen "Add cut", "Cut with pins", "Make fit test", "Export STL files", "Make watertight copy", "Apply scale" bestaan; tab `bl_category = "Cut"`; materialen PLA, PETG, ABS/ASA, TPU, Resin; kleinste pen `min_d 3.0`; standaard pen 5 mm (past bij label op de omslag). | Feit | hoog | |
| A3 | Manifest: `blender_version_min = "4.2.0"`, licentie `GPL-3.0-or-later`. Installatieregel (Get Extensions, menu rechtsboven, Install from Disk, niet uitpakken) klopt voor 4.2+. | Feit | hoog | |
| A4 | Regel naar Click Cuts: "many cuts that all fit your printer bed, with part numbers and thin-wall pins". Klopt met de live itch-pagina van Click Cuts en CHANGELOG 1.1.21; de zip op itch is `click_cuts-1.1.21.zip` (GEZIEN). De GOK in het bestand is daarmee weg. | Feit | hoog | |
| A5 | Interne notitie zegt "pennen in binnennaven ... sinds 1.1.20"; CHANGELOG zet het onder 1.1.21 (git log: eerst als 1.1.20 gebouwd, uitgebracht als 1.1.21). Niet zichtbaar voor de klant. | Feit | hoog | |
| A6 | Pricing "No payments" met reden: logisch voor een instap zonder drempel. | Vermoeden (effect) | midden | plek na 2 dagen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen platform aanvinken, met letterlijke itch-regel en link. Goed (en beter dan BedSplit). | Feit | hoog | itch quality guidelines |
| B2 | AI-disclosure eerlijk: beelden geen AI, code en tekst met hulp van Claude: "yes". | Feit | hoog | regel 5 |
| B3 | Paard: render van Horse Statue 01 (Poly Haven, CC0), niet als print gepresenteerd. Omslag zegt nergens "printed" of "tested". | Feit | hoog | regel 5 |
| B4 | Regel naar betaalde versie alleen op itch, niet in de add-on of op Extensions. Goed. | Feit | hoog | Extensions 6.2 |
| B5 | Geen persoonsgegevens. Cijfers gemerkt. | Feit | hoog | regel 2, 5 |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Onderregel omslag "Split a model for 3D print, with pins" leest wat stroef in het Engels. | "Split a model for 3D printing, with pins" (als er later toch een r2 komt; niet nu opnieuw maken). | klein |
| C2 | Na het plaatsen: een korte GIF of video van Add cut tot Cut with pins zou BedSplit verslaan; zij hebben alleen stilstaande beelden. | later | midden |

## Deel C: is het goed genoeg?
Blinde test: GESLAAGD (Gemini gemiddeld plek 1,5 van 4; Mistral deed niet mee door geen tegoed). Naast elkaar bekeken op 315x250 met BedSplit Lite en BedSplit.
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Grotere, scherpere titel dan BedSplit Lite (https://mendbox.itch.io/bedsplit-lite); FREE-label even duidelijk; de uitvergrote pen toont in één blik wat het doet. Op 315x250 zijn titel, FREE, paard en pen goed leesbaar; label "5 mm pin" klein maar leesbaar. BedSplit toont meer onderdelen (bed-vullen), wij de verbinding. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja: gratis, Blender, pennen, alles zichtbaar zonder te lezen. |
| Zou Thijs er trots op zijn? | 8 | Rustig, donker, net; geen rommel, geen AI-gevoel. |

## Moet (blokkeert akkoord) / Kan (mag later)
- Moet: geen.
- **K1:** "sinds 1.1.20" in de notitie wordt "sinds 1.1.21".
- **K2:** zie C1 (onderregel omslag) bij een volgende versie.
- **K3:** Status bovenaan bijwerken naar "GEKEURD door Daan (tekst en omslag)".

Pin Cut op itch mag door de hoofdchat geplaatst worden (eerst Draft, kijken, dan Public): gekeurd door Daan.
