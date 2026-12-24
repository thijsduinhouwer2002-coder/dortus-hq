# D82 · Van gratis naar Pro op dortus.com · do 24 dec 2026, 05:50 NL
**Uitslag:** de weg naar de winkel is al kort (op acht van de tien pagina's een klik). Wat mist is het antwoord op "werkt het op mijn figuur?" en "wat als het tegenvalt?". Vijf wijzigingen staan klaar in `d82-site.patch`. Het gratis demo-aanbod haal ik er apart uit (`d82-demo-weg.patch`), want dat wilde Thijs op 15 dec zelf boven de prijs: **eerst zijn ja.** Niets geplaatst, niet in een browser gezien, nog te keuren.

## 1. De tien pagina's (bezoekers 17 t/m 22 dec, GEZIEN; automaten zitten erin)
Per pagina is echt en nep niet te scheiden. Drie pagina's (mailview-confluence 6, klopt/prijs 6, support 3) sloeg ik over: ander product.
| Pagina | Bez. | Wat wil hij (GOK) | Kliks tot koopknop / gratis add-on | Wat ontbrak |
|---|---|---|---|---|
| / | 27 | zien wat het is | 1 / 1 | reden achter 8, 6, 3, 3, 2, 0 |
| /click-joints/ | 19 | past het bij mijn figuur; elke dag 1 via de gratis add-on | 1 / 1 | idem |
| /avatar/ | 11 | mijn VRoid als figuur | 1 / **geen link** | geld terug, gratis add-on |
| /ja/avatar/ | 11 | idem, in het Japans | 1 (BOOTH) / 1 (BOOTH) | belooft nog de gratis demo |
| docs | 7 | hulp (4 van 4 met bekend land: China) | 1 / 1 | belooft de demo 3 keer |
| /click-cuts/ | 5 | groot model splitsen | 1 (eigen product) / 2 | past niet bij Pro, zo laten |
| /yt/ | 5 | zag een Short, vaak op telefoon | 1 / 2 | geld terug, "werkt het bij mij" |
| /tools/split/ | 3 | groot bestand splitsen | geen link naar Click Joints | zo laten: zonder skelet is Pro handwerk |
| /avatar/free-kit/ | 3 | gratis figuur printen | 1, verstopt in een alinea / 1 | een knop, geld terug |
| gids VRoid naar print | 3 | stappenplan | 1, pas onderaan / 1 | hoofdknop was een mail aan ons |

## 2. Klopt wat er staat?
- **Aantallen:** 9, dan 8, 6, 3, 3, 2, 0 en Mixamo 7 kloppen overal met D70; de koper met 4 is weg. "All with clothes" stond nog op 18 Engelse pagina's: weg, behalve op `/click-joints/free/` (daar loopt de proef). Japans, Koreaans en Chinees hebben het nog (9 pagina's); eerst D57 plaatsen.
- **Gratis demo:** beloofd op 29 pagina's (19 Engels, 6 vertaald, 4 Japans). Sinds 10 dec staan de demoknoppen in de meter op 0 kliks. Weghalen kost dus weinig.
- **Kerst:** na mijn patches eindigt het script van D68 op SCHOON (oefening).
- **Printen:** geen zin gevonden die zegt dat wij printten. De kit zegt juist dat wij het niet deden.

## 3. De vijf wijzigingen (`d82-site.patch`, 23 pagina's, basis 2df3fe7)
| # | Voor | Na |
|---|---|---|
| 1. Kijktest: home, /click-joints/, /avatar/, vroid-figure, kit, VRoid-gids | "On six others, all with clothes, it placed 8, 6, 3, 3, 2 and 0" | "**Look between the legs.** A short skirt or a dress above the knee works best. A long coat, or trousers whose legs touch, usually costs you the knees and hips." Op twee pagina's ook: "You can change the outfit in VRoid Studio before you export." |
| 2. Geld terug bij de koopknop: /avatar/, vroid-figure, /yt/, kit, 13 gidsen | stond er niet | "14 days to get your money back on Gumroad" |
| 3. Wie uit de gratis add-on komt (/click-joints/ met utm blender) | "Results vary by model ..." | "The free version places one joint at a time. If your character has a rig, Pro tries up to nine in one click ...", dan de kijktest en een link naar de testuitslagen |
| 4. Dertien gidsen: hoofdknop | "Get a free Pro demo of my character" (mail) | "Get Click Joints Pro, $19", dan gratis, dan pas de demo |
| 5. Ontbrekende stap | kit: Pro in een alinea; /avatar/: geen gratis add-on | kit: knop "Make one of your own avatar, $19" (utm `dortus-kit-knop`); /avatar/: "Try one joint with the free version". Koopknoppen /avatar/ krijgen utm `dortus-avatar` |

**Na een ja van Thijs, bovenop de eerste:** `d82-demo-weg.patch` (25 pagina's). Demo weg uit het Engels en zes vertalingen; het blok wordt "Not sure? Try your own character first" met de gratis versie. Op /free/ wijzigt alleen de tweede knop, niet de gemeten knop. Japans (4 pagina's) en de winkels blijven dan nog over.
**Plaatsen:** eerst D57, D74 en D73, dan D82. In een verse kopie van de site: `python <pad>/d82-wissel.py A` (en later `B`). Het script zoekt op tekst en stopt als er iets anders staat. Zo getest: goed. `d82-demo-weg.patch` zelf botst na D57 op de perspagina, het script niet. Patch A past ook voor D57; de demo-patch voor D57 breekt de partnerpatch.
**Getest:** links en ankers op 171 pagina's zonder nieuwe fout. **Nog doen:** keuren, en op 390 breed kijken naar /avatar/ (langere tekst onder de knop) en de kit (twee knoppen).

## 4. Zien we over twee weken of het werkte?
**Aan verkopen: nee.** Alle vijf Gumroad-verkopen van Pro staan zonder utm; er is nog geen verkoop aan de site te koppelen.
**Aan kliks: alleen een verdubbeling, en dan net.** Van 10 t/m 23 dec waren er 12 kliks op een koopknop van Pro (9 Pro, 1 Studio, 1 Superhive, 1 BOOTH), met kerstkorting erbij. Bij ongeveer 10 kliks per twee weken is 15 gewoon toeval (kans 21%); pas vanaf 20 is toeval onwaarschijnlijk (5%). De korting stopt bovendien op 27 dec, dus voor en na zijn niet eerlijk te vergelijken.
**Wel doen op 7 jan:** kliks per plek lezen (`knop-boven`, `naar-werkt-het`, `naar-gratis` op avatar) en de bronnen `dortus-avatar` en `dortus-kit-knop`. Een klik zegt dat de stap gezien wordt, nul zegt weinig. Niets terugdraaien op deze cijfers. Zet beide bronnen en de knop `naar-werkt-het` in `meters/bronnen.py`.
De echte rem is het aantal bezoekers. Deze patch maakt de pagina eerlijker en korter, maar vervangt geen bezoek.
