# V41 · Na het antwoord: waar lekt het? · do 24 dec 2026
**Uitslag: het grootste lek zit tussen "ja" en het ophalen van de gratis licentie. Van 18 gesprekken met een ja of serieuze vraag haalden er 6 zeker iets op. Wie dezelfde dag antwoord kreeg: 5 van 11. Wie langer wachtte: 1 van 7.** Een gratis licentie leverde nog geen print met Pro, beoordeling of betaalde verkoop op. Register: geen nieuw product.

**Bronnen:** `commercie/geplaatst.md` (r), `commercie/antwoorden/`, `organisatie/meten/verkopen.csv` (24 dec 08:06), `licenties-8-2212.md`, `keuring-m57-2312.md`, `warm-2212.md`. **De mailbox kon ik niet lezen** (koppeling gaf 0 resultaten). Namen en berichten staan bij Thijs (privemap: `antwoorders-2412.md`, `vervolg-warm.md`).

## 1. Correctie op `wat-werkt.md`
Daar staat dat nog geen betaalde verkoop aan een mail te koppelen is. **Eén wel:** de Studio-verkoop van 12 dec ($36,75) ging met een code die wij op 10 dec aan precies één persoon mailden (r483, r498, r618, GEZIEN). Hij stond niet in de telling omdat de mail-utm leeg bleef. Dat gebeurt vaker (`verkoop-2112/demo-meting.md`), dus "nul met een mail-utm" is niet hetzelfde als "nul door mail". Het was geen koude mail: een gebruiker van de gratis versie liep vast en schreef zelf.

## 2. Wie schreef er terug?
39 gesprekken met mensen in onze logboeken (GEZIEN daar). De tel van 49 bevat ook automatische antwoorden; ik kon de twee lijsten niet naast elkaar leggen.

| Soort | Aantal |
|---|---|
| Ja, of serieuze vraag over een gratis licentie | 18 |
| Nee (vier keer geen printer of gewoon nee, een keer "nu niet") | 5 |
| Alleen tegen betaling | 2 |
| Kopers | 2 |
| Samenwerking, pers, gids | 6 |
| Onduidelijk of ander product | 6 |

## 3. De trap van de 18
| Stap | Aantal | Bewijs |
|---|---|---|
| Ja of serieuze vraag | 18 | GEZIEN, logboek |
| Kreeg dezelfde dag iets | 11 | GEZIEN; minstens vijf daarvan binnen drie kwartier |
| Kreeg het later | 7 | GEZIEN; 2, 3, 4, 4, 11, 12 en 23 dagen |
| Haalde de licentie op | 6 zeker, 1 onzeker | GEZIEN; de onzekere is een gedeelde code |
| Toonde iets | 2 | GEZIEN: een artikel, en een print van de gratis figuur (nek brak, voor de reparatie) |
| Beoordeling | 0 | GEZIEN |
| Kocht | 0 | GEZIEN in de export; kopers via hun kanaal zijn niet te zien |

**Waar het stopt: 12 van de 18 haalden niets (zeker) op.** Daarna stopt het bijna helemaal: van de 6 toonde er 1 iets.

- **Snel antwoord hangt samen met ophalen** (5 van 11 tegen 1 van 7, GEZIEN). Kleine aantallen, dus geen bewijs van oorzaak. De laatste haalde de licentie dertien minuten na ons antwoord op.
- **Studio blijft vaker liggen:** Personal 4 van 7 opgehaald, Studio 2 van 9; de 2 voor Click Cuts allebei niet (GEZIEN). Drie Studio-links kozen de licentie niet vooraf en toonden een prijs (`warm-2212.md`). Of dat de oorzaak is: GOK.
- **Wij vroegen te veel.** Na een ja vroegen we om een print. Dat kost een model, een printer en een avond. Niemand kreeg een stap van vijf minuten (GOK dat dit helpt).
- **Een gratis licentie kan zelf geen verkoop worden.** Ontvangers hebben het product al. Geld komt dan alleen via hun publiek.

## 4. Het ene pad dat wel betaalde
Vastgelopen met de gratis versie, eigen model gestuurd, 10 dec 09:19 beelden van Pro op dat model, 22:16 kortingscode, 12 dec 04:18 Studio gekocht: 43 uur na de beelden (GEZIEN). Eén persoon, die vooraf zei te willen kopen. De gratis "Pro demo" doet hetzelfde: hij staat op dortus.com en Gumroad (curl, vandaag) en `commercie/pro-demo/maak.py` maakt de beelden zonder handwerk.

## 5. Afgekeken (gelezen met curl, robots.txt eerst; hun cijfers zijn DERDEN)
| Wie | Wat ze doen | Past bij ons? |
|---|---|---|
| [Patrick McKenzie, eenmansbedrijf](https://training.kalzumeus.com/newsletters/archive/lifecycle_emails_2) | Kiest een teken dat iemand het product echt gebruikt. Wie dat na 20 van de 30 dagen niet haalt, krijgt een mail met twee vragen: meer tijd nodig, of liep je vast? Eén zo'n mail leidde tot een order van $6.000; hij zegt zelf dat dat een uitschieter is | Ja. Ons teken: licentie opgehaald, daarna een schermfoto van het eerste gewricht. De twee vragen staan nu in w06 |
| [Stomod, indie-maker](https://dev.to/hirvesh/weekly-indie-log-7-4c7o) | Een mail 24 uur na elke gemiste stap, per stap een andere tekst; korting na 4 dagen. Geeft geen uitslag | Deels: per stap een andere tekst. Geen reeks en geen korting |
| [PostHog, groter bedrijf](https://posthog.com/blog/how-we-built-email-onboarding) | Stopt na twee mails zes weken als iemand niets doet. Helft van de mails kwam van een echt adres en kreeg antwoorden. Andere onderwerpregels maakten geen merkbaar verschil | Ja: weinig mails, van Thijs, en niet blijven schaven aan woorden |

Indie Hackers niet gelezen: hun robots.txt noemt onze soort agents. Over gratis licenties aan makers met een kanaal vond ik geen bron met verkoopcijfers.

## 6. Vast recept na een ja
1. **Binnen een uur, eerst hun vraag.** Tekst: "Antwoord na een ja" in `v8-mails-klaar.md`, met `v20-gids-klaar.txt` eronder. Prijsvraag of "werkt het op mijn personage": `v20-na-een-ja.md` deel 2 en 3. Geld, Studio of AI: naar Thijs.
2. **Eigen code, eigen utm, licentie vooraf gekozen (`option=`), met curl op $0 gekeken.** Nooit een gedeelde code.
3. **Vraag één ding van vijf minuten:** `Which character will you try first? A screenshot is enough, no print needed.`
4. **Schrijf één regel in `geplaatst.md`:** tijd van hun ja, tijd van ons antwoord, kenmerk van de code.
5. **Dag 3, kijk op Gumroad.** Niet opgehaald: dit is de ene herinnering: `Did the link work? It should show $0. If you saw a price, tell me and I'll fix it. If you just need more time, that's fine, the code stays open.`
6. **Dag 3, wel opgehaald:** niets sturen.
7. **Dag 10, opgehaald en stil:** dan is dit de ene herinnering: `Did you get to a first joint, or did it get stuck? A screenshot is enough and I'll help.`
8. **Per persoon dus één herinnering, nooit twee.** Vroeg iemand om rust of een datum, dan geldt dat. EU, EER en VK: alleen als zij zelf iets vroegen.
9. **Toont iemand iets:** dezelfde dag bedanken, toestemming vragen, en dan pas de 40%-link uit v8.
10. **Schrijft een gebruiker van de gratis versie met een eigen model:** geen gratis code, wel de Pro demo en daarna de gewone kooplink.

De korte teksten in 3, 5 en 7 zijn nieuw en nog niet gekeurd. "The code stays open" alleen als er geen einddatum op staat; v20 stelt 60 dagen voor.

## 7. Vervolgberichten
**Zeven klaar, geen tien**, tussen 29 dec en 13 jan. Meer mensen voldoen niet aan de regels. Vier andere staan apart: daar kiest de hoofdchat, twee ervan raad ik af. Vijf van de zeven bouwen op tekst uit `keuring-m57` en `keuring-d56`; de wijzigingen daarin en de andere twee zijn niet gekeurd.
**Twee eigen beloften stonden open** (GEZIEN in het logboek, mailbox niet gelezen): een antwoord aan een avatarmaker van 7 dec zonder regel over verzending, en een toegezegde testuitslag van 10 dec. Het affiliatevoorstel van een nieuwssite van 28 nov wacht nog op het account van Thijs.

## 8. Meten
Tel op 13 jan van elke nieuwe ja: dezelfde dag beantwoord, opgehaald binnen 3 dagen, schermfoto binnen 10 dagen. Doel (GOK): ophalen van 6 op 18 naar de helft. Haalt het recept dat niet bij de eerste tien, dan ligt het aan het aanbod en niet aan de opvolging.
