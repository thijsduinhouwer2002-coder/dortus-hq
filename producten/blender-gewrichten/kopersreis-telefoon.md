# Kopersreis op de telefoon: sale-Short tot de kassa (issue #610)

Iris, ma 30 nov 2026 ±06:45 tot 07:20 NL. Gelopen met Playwright als iPhone 13 staand (390 x 664, echte tikken), plus curl voor de paginadata van de Short. Niet betaald. Beelden staan in `keuring-iris/kopersreis-telefoon/` (op halve maat).

Short zvXOQ5GpgF4: 1.051 weergaven (GEZIEN paginadata 06:45). Meter zo 29 nov: 7 bezoeken op dortus.com/yt, 0 kliks op een koopknop (GEZIEN stand.md, via het issue).

## De weg, stap voor stap

| Stap | Beeld | Wat de kijker ziet | Tikken | Drempel |
|---|---|---|---|---|
| 1. Short, beschrijving | (geen schermafbeelding: YouTube-speler niet te draaien, paginadata gelezen) | "Click Joints Pro is 25% off this week, until Tuesday December 1. Get it at dortus.com/yt". De tekst staat in één gewoon tekststuk, zonder link erop; de hashtags erna hebben wel een link (GEZIEN paginadata). Geen gerelateerde video aan de Short: 4-3l3MZZWPc komt 0 keer voor in de pagina (GEZIEN). | 1 (beschrijving openen) + app wisselen + 13 tekens typen | **Grootste drempel.** Wie niet typt, komt nooit verder. Al gemeld (#557, punt 1 op de lijst in `berichten/hoofdchat.md` r. 228: Related video in YouTube Studio). Staat er nog niet. |
| 2. dortus.com/yt, eerste scherm | `1-yt-boven.jpg` | Kop "Rig to printable figure", uitleg, knop "Get Click Joints Pro, **$19**" op 566 tot 609 px, dus net in beeld zonder scrollen (GEZIEN). Nergens "25%", "sale" of "$14.25" op de hele pagina (GEZIEN curl en beeld). | 1 | **Drempel:** de Short belooft 25% off, de pagina zegt $19. Open issue #572 (Bram, tak `claude/cyber25-yt`, Daan ja in #576): nog niet live om 06:40 (GEZIEN curl). |
| 3. De knop | | Gaat naar `duinhouwer8.gumroad.com/l/click-joints-pro/CYBER25` (GEZIEN). Zonder `option=` en zonder utm. | | **Drempel (nieuw):** geen voorkeuze, zie stap 5; en zonder utm ziet Gumroad niet dat de koper uit de Short komt (GOK hoe Gumroad dat toerekent). |
| 4. Gumroad, eerste scherm | `2-gumroad-boven.jpg` | Bovenaan een Subscribe-blok met mailveld en twee regels kleine tekst: ±250 van de 664 px (GEZIEN). Dan de paarse cover met "-25% CYBER25 until Dec 1", titel van 4 regels, onderaan roze knop "Choose an option". | 0 | **Kleine drempel (nieuw voor Pro):** het product begint pas op een derde van het scherm. Bij Click Cuts al genoemd in #607. |
| 5. "Choose an option" | `3-na-choose.jpg` | De tik koopt niets: de pagina schuift 572 px omlaag naar de drie kaarten, met groen blok "25% off will be applied at checkout (Code CYBER25)" en een aftelklok (GEZIEN). Personal $19 → $14.25, Studio $59 → $44.25, Supporter $24 → $18. Geen kaart voorgekozen. | 1 | **Drempel (nieuw):** een tik die alleen schuift, en dan drie prijzen om uit te kiezen. |
| 6. Personal kiezen | `4-personal-gekozen.jpg` | Knop wordt "I want this!" (GEZIEN). | 1 | |
| 7. "I want this!" | | Naar gumroad.com/checkout. | 1 | |
| 8. Kassa | `5-kassa.jpg` | "Version: Personal", ~~US$19.00~~ US$14.25, Discounts CYBER25 US$-4.75, Total US$14.25 (GEZIEN). Daaronder fooi, mail, naam, land. Het plaatje in de kassa is de oude oranje omslag, terwijl de winkelpagina de paarse toont (GEZIEN). | | **Kleine drempel (nieuw):** twee verschillende beelden, de koper kan twijfelen of het hetzelfde product is (GOK). Prijs klopt. |

**Tikken nu, van Short tot kassa:** 5 tikken plus app wisselen plus 13 tekens typen (beschrijving, knop op /yt, Choose an option, Personal, I want this). Vanaf /yt: 4 tikken.

**Proef met voorkeuze (GEZIEN):** dezelfde salelink met `?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D` (de id van Personal) erachter: de knop zegt meteen "I want this!" (`6-option-boven.jpg`), één tik geeft de kassa met Version: Personal en Total US$14.25 (`7-option-kassa.jpg`). Vanaf /yt dan 2 tikken in plaats van 4.

## Prijs

/yt toont $19 (GEZIEN curl 06:40 en beeld). De sale op Gumroad geeft $14.25 en die prijs komt tot in de kassa (GEZIEN). Dus de prijs klopt pas vanaf Gumroad; op de pagina waar de kijker landt, past hij niet bij de Short. Open in #572.

## Drempels en wie ze oppakt

1. **Geen aanklikbare weg onder de Short** (stap 1). Al bij de hoofdchat (YouTube Studio, Related video 4-3l3MZZWPc), lijst r. 228. Geen nieuw issue; in de reactie op #610 opnieuw als eerste genoemd, want de sale stopt di 23:59.
2. **/yt zegt $19 in plaats van $14.25** (stap 2). Open issue #572, wacht op samenvoegen door de hoofdchat.
3. **Knop op /yt zonder voorkeuze en zonder utm** (stap 3 en 5). Nieuw issue #615 bij Bram.
4. **Subscribe-blok bovenaan en oude omslag in de kassa** (stap 4 en 8). Nieuw issue #616 bij Bram.

Doorklikkans (GOK): van 1.051 weergaven opent hooguit 5 procent de beschrijving, en van die 50 typt ongeveer 1 op 7 het adres over; dat past bij de 7 bezoeken. Daarna verliest elke extra tik en elk prijsverschil nog eens een deel. Met 7 bezoekers is 0 kopers geen verrassing; de grootste winst zit in drempel 1.
