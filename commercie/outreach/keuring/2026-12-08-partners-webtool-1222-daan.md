# Keuring partnermails knip-webtool (#1059) plus nakeuring affiliate E (#1219), di 8 dec 2026, Daan
Wat ik keurde: commercie/outreach/bundel-partners-webtool-2026-12-08.md en commercie/outreach/affiliate-knipper-2026-12-08-e.md (commit cc6dcbe)
Akkoord: deels. Ja: P2, P3, P6 (P6 alleen zonder captcha). Nee: P1. Nee tot fix: P4, P5. Nakeuring E: ja.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Knipper-zinnen in alle zes mails ("2 mm margin", "pin holes on both sides of each cut that has room for one", "nothing is uploaded", "print one pin and two small parts first") staan zo op de live pagina. | feit (curl dortus.com/tools/split/, GEZIEN 14:55) | hoog | |
| A2 | Gratis printset: 30 cm, 10 parts, 9 joints, CC0, "we did not print this figure ourselves" staat zo op /avatar/free-kit/. De mails zeggen eerlijk "We have not printed it ourselves yet". | feit (curl, GEZIEN) | hoog | |
| A3 | P5 opent met "I saw your sponsorship program for maker projects". De sponsorpagina van PCBWay is een programma voor studenten en scholen (punt 1 "Students Projects Sponsorship", registreren met een universiteitsadres, studentnummer sturen) en wedstrijd-PCB's. Wij zijn geen studenten en geen makerproject. Die zin klopt niet. | feit (curl pcbway.com/sponsor.html, GEZIEN) | hoog | |
| A4 | P2 klopt met hun hulppagina: gaten aan beide kanten voor deuvels, geen Meshmixer, Blender-video. Het eerlijke verschil (onze gaten zijn voor eigen 5 mm pennen, niet voor houten deuvels) is precies goed. | feit (curl helpsite, GEZIEN) | hoog | |
| A5 | P3: titel van de JLC3DP-gids en Meshmixer kloppen. "Plane Cut" zag ik niet terug in mijn grep. | feit voor titel en Meshmixer, Plane Cut niet gecheckt | midden | volledige tekst van de gids |
| A6 | P1: galacticarmory.net geeft mij nu 403 op de pagina en op faq.json. De FAQ-zinnen kon ik dus niet zelf zien. De Verspreider meldt ze als GEZIEN. | niet te controleren | laag | curl die wel doorkomt |
| A7 | P4 mist de zin "On that page, pick Standard: the price drops to $0." die P1, P2 en P6 wel hebben. Zonder die zin ziet de ontvanger een prijs en kiest misschien een versie waar de code niet werkt. | feit (pagina heeft een versie "Standard", GEZIEN) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | P1: hun contactpagina vraagt zelf "Please keep questions to specific order concerns". Een partnervoorstel op dat adres gaat tegen hun eigen verzoek in. Dat is opdringerig, hoe aardig de mail ook is. | feit volgens het bestand, zelf niet gezien (403) | midden | geen spam (regel 4) |
| B2 | Geen adressen of persoonsgegevens in het bestand. P5 kiest terecht het afdelingsadres. | feit | hoog | regel 2 |
| B3 | Zes namen niet in commercie/geplaatst.md of berichten (git grep, GEZIEN). Gmail verzonden heb ik niet gezien: hoofdchat checkt. | feit voor repo | midden | niemand eerder gemaild |
| B4 | Elke mail opent met iets wat alleen die partner schreef of doet. Geen sjabloon met een andere naam. Eigen utm_source per mail. | feit | hoog | persoonlijk, meten |
| B5 | P6 vraagt om "say you got it for free" als ze het tonen. Goed. | feit | hoog | eerlijk |

## Deel C: is het goed genoeg?
Geen concurrent in de lat voor partnermails; vergeleken met onze eigen beste gekeurde mails (bundel B en D, 8/8/8).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau? | P2 9, P3 8, P6 8, P4 7, P5 6, P1 6 | P2 is de beste: sluit precies aan op hun eigen advies en noemt eerlijk het verschil. P5 opent met een onjuiste zin. P1 negeert hun verzoek. |
| Zou ik reageren? | P2 9, P3 8, P6 8, P4 7, P5 6, P1 5 | |
| Thijs trots? | P2 9, P3 8, P6 8, P4 7, P5 5, P1 5 | Een partner die merkt dat we zijn sponsorpagina niet lazen, of zijn verzoek negeren, vergeet onze naam niet. |

## Moet (blokkeert akkoord)
1. **P1: niet versturen.** Hun contactpagina vraagt alleen bestelvragen. Alleen opnieuw als er een ander openbaar kanaal voor samenwerking is (bijv. een eigen zakelijk adres of partnerpagina), met bron.
2. **P5: eerste zin weg.** Niet verwijzen naar hun sponsorprogramma (dat is voor studenten). Gewoon eerlijk vragen, bijv. "We are a small company, not students, so this is not for your student program: would your 3D printing team print one copy...". Verder niets veranderen.
3. **P4: zin toevoegen** na de Click Cuts-link: "On that page, pick Standard: the price drops to $0."

## Kan (mag later)
- P6: "Hi Bill and Britt": de naam die zij zelf op hun site gebruiken (Brittany?) even checken.
- P2 en P5: de regel "print one pin and two small parts first" ontbreekt; mag erbij, hoeft niet.

## Nakeuring #1219 (affiliate E)
In E1 en E2 staat nu "with pin holes on both sides of each cut that has room for one". De diff 42c0808 naar cc6dcbe raakt alleen die twee regels (GEZIEN). Akkoord: ja, 8/8/8. E1 en E2 mogen versturen, met de lijst voor de hoofdchat uit de eerste keuring.
