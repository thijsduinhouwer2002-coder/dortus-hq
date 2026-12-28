# Gumroad stil: oorzaak en plakteksten · wo 23 dec 2026, 23:45 NL · gekeurd door aparte keurder, moet-punten verwerkt, NIETS geplaatst
> **Hier niet meer uit plakken.** De teksten staan nu in [de plaklijst](2026-12-24-plaklijst.md). Dit blijft staan als onderzoek.


**Uitslag:** toeval bij weinig bezoek is genoeg om de stilte te verklaren. We zien geen bewijs van een storing, maar sluiten een lek in de kassa niet uit. Rond 13 bezoeken per dag en 1 betaalde verkoop per 100 bezoeken geeft ongeveer één verkoop per 7 tot 8 dagen. De laatste betaalde Gumroad-verkoop was 16 dec, dus 7,3 dagen geleden.

## De cijfers (alle producten samen, uit `meters/winkels-2026-12-22.md` en `organisatie/meten/verkopen.csv`)
| Periode | Bezoeken op Gumroad | Per dag | Betaalde verkopen |
|---|---|---|---|
| 2 t/m 6 dec | 160 | 32 | 1 |
| 14 t/m 16 dec | 51 | 17 | 2 |
| 17 t/m 21 dec | 67 | 13 | 0 |
| 21 nov t/m 21 dec | 699 | 23 | 7 |

- **Toeval?** Ja, dat kan goed. 7 verkopen in 31 dagen: 20% kans op 7 stille dagen. Reken je met het lagere bezoek (13 per dag, 1 op 100), dan is de kans op 0 verkopen 51% over de 5 gemeten dagen en ongeveer 38% over de hele 7,3 dagen (bezoek van 22 en 23 dec is een GOK).
- **Niet in de tabel:** 7 t/m 13 dec, want het bezoek is toen niet genoteerd. Daar vielen 3 van de 7 verkopen.
- **Kassa van Pro:** sinds 16 dec 18:00 15 keer geopend, 0 gekocht. Daarvoor 63 keer geopend en 10 afgerond, waarvan 4 betaald. Reken je met die 4, dan is 0 op 15 ongeveer 37% kans; met alle 10 is het 7%. Eigen controles tellen mee.
- **Bezoek van 22 en 23 dec:** niet gezien, staat achter de inlog.
- **Winkels samen:** de teller ging van 9 naar 12, maar dat zijn drie oudere verkopen die later zijn geteld (Superhive 2 en 13 dec, BOOTH 19 dec). Geen nieuwe opleving.

## Zelf bekeken als koper (23 dec, ingebouwde browser, telefoonmaat, niet ingelogd, niets gekocht)
- Kassa van Pro Personal opent. $19 min XMAS30 is $13.30, plus $2.79 btw voor Nederland: $16.09. PayPal, kaart en een Google Pay-onderdeel laden. **Niet getest: een echte betaling.** Sinds de wijziging van 16 dec 18:00 is er ook geen betaalde Gumroad-verkoop die dat bewijst.
- Dit was één kassa-opening van ons. Trek die van de telling van 23 dec af.
- **Zonder voorgekozen versie staat op de roze knop "Choose an option".** Met `option=` in de link staat er "I want this!". Gezien bij Click Cuts. Op dortus.com misten alle 54 links naar Click Cuts die keuze.
- **/click-cuts/ op dortus.com:** beide koopknoppen bovenaan sprongen naar beneden in de pagina. De eerste echte winkellink stond op een telefoon 12.000 beeldpunten lager. Terwijl juist hier de twee betaalde verkopen met bron dortus.com vandaan komen (5 koopkliks, 13 t/m 18 dec).
- De kassa vraagt "Add a tip?" bij software.

## Doen, op volgorde
### 1. Click Cuts: één keuze (na ja van Daan of Lotte, het raakt het prijsaanbod)
Product > Versions: verwijder **Supporter** ($29, zelfde download). Beide betaalde verkopen waren onder of op $19, dus niet Supporter. Standard blijft $19. Kijk daarna zonder `option=` in een venster zonder inlog: staat er nog "Choose an option", zeg dat dan in het logboek. Of Gumroad één versie vanzelf kiest, weet ik niet. Open daarna één link van dortus.com met `option=`. Staat Standard niet meer gekozen, dan moeten 56 links worden aangepast.

### 2. Fooi uit (kan nu)
Checkout > Form: zet de vraag om een fooi uit, als die schakelaar er staat (niet gezien, wij waren niet ingelogd).

### 3. Click Cuts, alinea onder de eerste zin (kan nu)
Plak direct onder "Click Cuts is a Blender add-on that splits [...] part numbers." en zet de belastingzin eronder:
```
Pick your printer and click Split to fit. It plans all the cuts for you. Most slicers cut one plane at a time. If it doesn't work for you, you have 14 days to get your money back.
```
Waarom: op een telefoon zie je maar ongeveer 400 beeldpunten tekst voor "Read more". Nu gaat die plek naar belasting en een uitleg bij het plaatje.

**Extra, onder "Pick your printer. Click once.", na de vier stappen (eerste zin vet):**
```
Want to split a figure STL with pegs? Click Cuts makes printed pins (pegs) with matching holes where there is room, and exports one STL per part. Split to fit makes straight cuts along three axes. Want a cut at the neck or shoulder instead? After the split, click that part and drag a line where you want it.
```
De woorden "split figure STL with pegs" komen uit een betaalde klus van een klant bij een ander (`nachtwerk/JURY.md` in de projectbestanden, niet in deze repo). Gebruik ze als zoekwoorden, niet als citaat over ons. Gumroad zoekt ook in de beschrijving.

### 4. Click Joints Pro (tegelijk met het weghalen van de korting, zo 27 dec 07:00)
Samen met `m61-kerst-weg-2312.md`: ook "Automatically apply discount code" uit. Eén keer wijzigen, zodat de vergelijking van deze week niet nog eens verandert.
a. Haal weg: `30% off Personal and Studio through December 26. Already applied at checkout.`
b. Plak op die plek (eerste zin vet):
```
Already use the free version? There you place one joint at a time. Pro reads a supported rig and places the joints in one click. It adds hinges with end stops for elbows and knees, and small fit tests for your printer. Results vary by model.
```
c. Zet de alinea "Read about it in Digital Production [...]" daar direct onder, en de belastingzin daar weer onder.
d. Onder "Your character, in parts that move." haal weg (staat al bij "Will it work on yours?"):
```
On another, the one in the gallery, it placed 8 and skipped the neck, so the head stays fixed.
```
Waarom: gratis gebruikers zijn onze grootste groep (1.317 downloads) en het verschil met gratis staat nu pas onder "Pick yours.".

## Prijs: niet veranderen
7 van de 10 Pro-verkopen (alle winkels samen) gingen zonder korting. De 30% korting gaf in twee dagen nog geen betaalde Gumroad-verkoop; te vroeg voor een oordeel. Er is nu dus geen reden voor een lagere prijs, en ook geen bewijs voor een hogere. Na 26 dec gewoon terug naar $19 en $49.

## De grootste hefboom (GOK)
Gumroad toont ons nog niet in zijn eigen winkelzoeker (Discover). Op 22 dec stond het saldo op $97.24, en $100 is nodig. **Eén gewone kaartverkoop is genoeg; via onze PayPal-koppeling telt niet mee** (`m58-discover-2312.md`). Daarna volgt een controle van gemiddeld 3 weken, zonder garantie. Omzet bepaalt daar de plek en Gumroad houdt 30% van zo'n verkoop. Niet zelf kopen en niet via bekenden: dat kan de controle laten mislukken.

## Vervolg 23:50 NL: kassa van Pro 15 keer geopend, 0 verkocht
**Er is geen fout in de kassa gevonden. De teller betekent sinds 16 dec iets anders.**

| Periode | Kassa geopend | Afgerond | Waarvan betaald |
|---|---|---|---|
| 2 dec tot 16 dec 18:00 | 63 | 10 | 4 (rest $0 met code) |
| 17 tot 21 dec | 15 | 0 | 0 |

- **Wat er op 16 dec veranderde (GEZIEN in `commercie/geplaatst.md`):** om 18:00 haalden we op dortus.com `wanted=true` uit 41 koopknoppen op 12 pagina's. Voor die tijd opende een klik (ook van bots en van onszelf) meteen de kassa, nu eerst de productpagina. Oude en nieuwe cijfers zijn dus niet eerlijk te vergelijken. Begin met tellen op 17 dec. Dezelfde dag gingen de upsells aan en weer uit en kregen alle producten een nieuwe titel.
- **Toeval?** Bij het oude betaalde tempo (4 op 63) is 0 op 15 zo'n 37% kans. Bij alle afgeronde bestellingen (10 op 63) zo'n 7%. Toeval kan dus goed, bewezen is het niet. Met 0 op 15 kan het echte percentage nog overal tussen 0 en 18% liggen. Pas bij 45 openingen zonder verkoop is het bij het oude tempo echt verdacht (kans 5%).
- **Verlopen kortingscode:** tot 21 dec 21:42 stond een verlopen code automatisch aan en zag Gumroad er in de voorvertoning uit met "Sorry, the discount code ... inactive". Die code verliep op 6 dec; op 10, 12 en 16 dec werd er wel verkocht. Het kan kopers hebben afgeschrikt (GOK), maar het verklaart de stilte niet alleen.
- **Zelf nagelopen op telefoonmaat, tot vlak voor betalen (GEZIEN):** niets schuift buiten beeld, korting komt vanzelf, PayPal en betaalknop staan er. Alleen het land gekozen, niets ingevuld. De echte betaling is niet getest.

| Land | Totaal Pro Personal met XMAS30 |
|---|---|
| VS, Brazilië | $13.30 |
| Japan, Zuid-Korea | $14.63 |
| Duitsland | $15.83 |
| VK | $15.96 |
| Nederland | $16.09 |

De knop zegt $13.30, een Europeaan betaalt tot 21% meer. Dat staat al op de pagina ("excluding tax"), dus geen fout, wel een moment waarop iemand kan afhaken (GOK).
- **Voor de teller:** deze ronde één keer de kassa met product geopend, en één keer leeg. Met de keer hierboven dus 2 eigen openingen op 23 dec; trek die eraf.

## Koopknoppen op dortus.com
81 pagina's met een winkellink op telefoonmaat nagelopen. De fout van Click Cuts zat nergens anders in de bovenste knop. Click Cuts staat live sinds 23:26 NL (dortus #135). Ook live sinds 23:38 NL (dortus #136): Koreaanse en twee Chinese avatarpagina's (eerste winkelknop stond 2400 tot 2800 pixels diep) en de onderste bundelknop van Click Bind. Click Bind, de bundel en Split Pro hebben geen versies, dus daar hoeft geen `option=` in de link.

## Waar kwamen de 32 bezoeken per dag vandaan? (24 dec, 00:05 NL)
**Kort: er is geen verdwenen bron om terug te halen. Een groot deel van de 32 was ons eigen kijken.** Dat het eigen kijken de hele daling verklaart is een GOK, want per bron is 2 t/m 6 dec nooit apart opgeslagen.

| Periode | Gumroad-bezoek per dag | dortus.com per dag |
|---|---:|---:|
| 2 t/m 6 dec | 32 | 42 |
| 14 t/m 16 dec | 17 | 39 |
| 17 t/m 21 of 23 dec | 13 | 31 |

- **Eigen bezoek:** op 4 dec telde de hoofdchat 335 bezoeken, waarvan 232 "direct" en 277 uit de VS (GEZIEN, `organisatie/archief/besluiten-nieuw-4dec-t-m-5dec.md`). Onze eigen controles vanaf servers tellen zo mee. Dezelfde dag is besloten om Gumroad niet meer met een echte browser te openen.
- **De 13 per dag nu** (17 t/m 21 dec, 67 samen, GEZIEN): 42 direct, mail of chat; 12 via Gumroads aanbevelingen; 7 via ons Gumroad-profiel; 3 dortus.com; 1 BOOTH, 1 itch, 1 Printables.
- **Echt weggevallen: Bing.** Op Gumroad 40 bezoeken in 30 dagen, daarna 0 in 17 t/m 21 dec. Naar dortus.com van 3,8 naar 0,1 per dag. Dat is hooguit een paar per dag. Bing toonde ons vooral op oude Confluence-pagina's, die sinds 11 dec bewust uit de zoekresultaten zijn (GEZIEN, logboek 8 dec). Waarschijnlijk dus geen 3D-kopers (GOK), en het terugzetten niet waard.
- 2 t/m 6 dec had ook de introprijs van $12 en veel berichten op fora. Hoeveel dat bracht is niet te scheiden.

### Eén voorstel: klaarstaan voor Gumroad Discover
**Wat:** zodra het saldo $100 raakt (nog $2,76, stand 22 dec), dezelfde dag de aanvraag nalopen, zodat Gumroad ons in zijn eigen winkelzoeker zet. Thijs koppelt nu alvast zijn eigen grootste social account via Gumroad > Settings > Social connections.

**Waarom:** van de 25 bezoeken met een bekende bron kwamen er 19 van Gumroad zelf. Kopers zijn daar al ingelogd en hebben daar al betaald. Het vraagt geen mails en geen nieuwe gidsen.

**Nadelen:** er is eerst een gewone kaartverkoop aan een echte klant nodig (PayPal telt niet mee, zelf kopen kan de controle laten mislukken). De controle duurt gemiddeld 3 weken, zonder garantie. Gumroad houdt 30% van zo'n verkoop. Zonder omzet en beoordelingen staan we laag. Dit helpt dus niet morgen, wel structureel.

**Maat:** bezoeken via Gumroad zelf, nu 19 in 5 dagen. Drie weken na toelating opnieuw tellen; onder de 40 in 5 dagen, dan verder niets in steken.

## Andere talen en laadsnelheid (24 dec, 00:00 NL)
Click Joints-pagina in het Duits, Spaans, Frans, Indonesisch, Portugees en Koreaans live met belasting bij de prijs, gratis proef, gratis figuur en eerlijke verwachtingen (dortus PR 138). Per taal een aparte vertaalkeurder: zes keer ja, cijfers 8,5 tot 9. Live gelijk aan de gekeurde bestanden (GEZIEN, curl).

| | Telefoon, traag mobiel net nagebootst | Computer |
|---|---|---|
| Zes talen: grootste blok in beeld | 0,7 tot 0,8 s | 0,2 s |
| Engels, eerst | 3,2 s (zwaar videobeeld; streven is 2,5 s) | 0,3 s |
| Engels, na een lichter videobeeld (PR 139, keurder ja, 9) | 2,0 tot 2,2 s | 0,2 tot 0,3 s |
