# Keuring affiliate-mails G (4 magneetwinkels, Split Pro), di 8 dec 2026, Daan
Wat ik keurde: commercie/outreach/affiliate-knipper-2026-12-08-g.md (stand a146aa7), issue #1226.
Akkoord: nee, alle vier. Twee kleine moet-punten, daarna één nakeuring.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alle vier gidsen bestaan met de genoemde titel (curl, 200, GEZIEN). Total Element: pocket "0.1 to 0.3 mm wider", "Print a test coupon". OzFDM: "Written by Logan F.", 28 sep 2026, "Printed holes usually come out" klein, tabel met 6 × 2, 6 × 3 en meer. Magnetenspecialist: korte antwoord bovenaan met recess, wand 0,4 tot 0,8 mm en Ø6 x 2, Ø8 x 3, Ø10 x 3, 15 jun 2026. Magnet Store: pagina plus gratis "3D Print Magnet Designer". De openingszinnen kloppen dus. | feit | hoog | |
| 2 | **De gatmaat staat verkeerd in alle vier.** Mails: "the hole is that size plus the clearance you choose". Live code (dortus.com/tools/split/knip.js, regel 248, GEZIEN): straal = d/2 + speling, dus het gat is magneet plus **twee keer** de speling. Standaard 0,20 geeft een 6 mm magneet een gat van 6,4 mm. Alle vier gidsen raden 0,1 tot 0,3 mm wijder aan (Magnetenspecialist zelfs 0,1 tot 0,2). Juist deze lezers rekenen dat na; wie met de standaard print, krijgt een losse magneet en denkt dat wij het fout doen. Het onderzoeksdeel van het bestand zegt het wel goed ("speling rondom"), de mailtekst niet. | feit | hoog | |
| 3 | Speling is in te stellen van 0 tot 1 mm in stappen van 0,05 (invoer `clear`, GEZIEN). Dus de persfit uit hun gids (0,1 mm wijder) kan: speling 0,05. Dat is meteen een persoonlijke haak. | feit | hoog | |
| 4 | Split Pro-zinnen kloppen met Gumroad (price 19.0, "two per cut where they fit so parts cannot turn", "how many magnets you need", "print two small parts first", curl 200, GEZIEN). Magneetvelden 2 tot 20 mm en 0,5 tot 10 mm, standaard 6 x 2 (GEZIEN). | feit | hoog | |
| 5 | Adressen: Total Element help-adres op de contactpagina, Magnet Store info-adres, OzFDM sales-adres, Magnetenspecialist info-adres (alle vier op de genoemde pagina, GEZIEN). Een algemene winkelinbox voor één zakelijk voorstel vind ik niet te veel gevraagd. | feit / oordeel | hoog / midden | |
| 6 | Magnet Store: "Orders will be dispatched from Monday 4 January" bovenaan de site (GEZIEN). De winkel ligt mogelijk stil tot januari; antwoord kan laat komen. Geen reden om niet te sturen. | feit | hoog | |
| 7 | Niet eerder gemaild: de vier namen komen in commercie/, organisatie/ en berichten/ alleen in bundel G voor (git grep, GEZIEN). Gmail verzonden kan ik niet zien. | feit (repo) / niet gezien (Gmail) | midden | Gmail verzonden op de vier domeinen |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adressen in het bestand, alleen waar ze staan. | feit | hoog | harde regel 2 |
| 2 | Geen "wij printten", geen "het klikt", eerlijk "a small test print first". | feit | hoog | harde regel 5 |
| 3 | Elke link een eigen utm_source (mail-totalelement, mail-magnetstore, mail-ozfdm, mail-magnetenspecialist). | feit | hoog | meten |
| 4 | Dag-teller 15 van 20 na F (berichten/hoofdchat.md 16:17, GEZIEN); G maakt 19. Past. | feit | hoog | 20 per dag |
| 5 | Persoonlijk: openingen echt per winkel. G2, G3 en G4 koppelen de Split Pro-alinea aan hun eigen stuk (Magnet Designer, "the 6 x 3 from your guide", "Ø6 x 2 or Ø8 x 3"). G1 niet: daar staat alleen de standaard 6 x 2. Bij F schreef ik dat dit de volgende ronde een moet-punt wordt. | feit | hoog | opdracht: geen sjabloon |

## Deel C: goed genoeg?
Vergeleken met mail D1 (gekeurd 8 dec) als beste eigen voorbeeld.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau? | 7 | Beste vijver tot nu toe: echt belang aan hun kant (onze kopers kopen magneten) en elke opening laat zien dat de gids gelezen is. Maar de gatmaat is fout uitgelegd, precies tegenover mensen die gidsen over gatmaten schrijven. |
| Zou ik antwoorden? | 7 | Als winkel ja, eerder dan een YouTuber. Tot ik zie dat 6 mm plus 0,2 bij hen 6,4 wordt. |
| Thijs trots? | 7 | Na de twee fixes een 8. |

## Moet (blokkeert akkoord)
1. **Alle vier:** vervang "and the hole is that size plus the clearance you choose" door een zin die klopt, liefst met hun eigen getal. Bijvoorbeeld: "and you set the clearance on each side: the default 0.2 mm gives a 6.4 mm hole for a 6 mm magnet, and 0.05 gives the 0.1 mm press fit your guide recommends." Pas het getal per gids aan (Total Element 0,1 tot 0,3; OzFDM 0,1 persfit, 0,2 lijm; Magnetenspecialist 0,1 tot 0,2; Magnet Store noemt zelf geen getal op de pagina, daar zonder "your guide").
2. **G1:** koppel de Split Pro-alinea aan hun gids, zoals G3 en G4 al doen (bijvoorbeeld de 6 × 3 die hun gids noemt, of hun testcoupon).

## Kan (mag later, blokkeert niet)
- G4 in het Nederlands is persoonlijker (Nederlandse afzender, Nederlandse winkel, hoofdsite is Nederlands). Lever je bij de fix ook een Nederlandse G4, dan keur ik die in de nakeuring mee en kiest de hoofdchat. Engels mag ook: hun gids staat in het Engels op /en/.
- Voor de Webtool (product, geen mailpunt): standaard speling 0,20 rondom geeft bij magneten een gat dat wijder is dan alle vier magneetwinkels aanraden. Een eigen standaard voor magneten (bijvoorbeeld 0,10) zou beter passen. GOK dat dat beter zit; niet geprint.

## Voor de hoofdchat vóór versturen (na nakeuring ja)
- [CODE] invullen (Split Pro, 100%) en met curl controleren dat hij $0 toont.
- Gmail verzonden checken op de vier domeinen.
