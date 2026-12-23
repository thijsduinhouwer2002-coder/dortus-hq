# Toegang met een Gumroad-code · F21 · wo 23 dec 2026
Ontwerpen is altijd vrij. Dit stukje gaat alleen over de knop Download: mag dit bestand mee, en zo niet, wat zeggen we dan. Geen eigen server, geen pakketten, geen sleutels. **Staat nu uit** (`aan: false`): alles blijft open tot de hoofdchat de producten heeft gemaakt.

| Bestand | Wat |
|---|---|
| `instellingen.js` | product-ID's, links, prijzen, wat gratis is. Het enige bestand dat de hoofdchat invult |
| `teksten.js` | alles wat de klant leest, plus de licentietekst voor bij het bestand. Concept, nog keuren |
| `toegang.js` | de controle zelf |
| `toets.js`, `namaak-gumroad.js` | `node toets.js`. Met `--echt` ook een vraag met een verzonnen code aan de echte Gumroad |
| `plakblad.md` | producten aanmaken in Gumroad, stap voor stap |

## Wie mag wat
| | Passtukje | Proefroos (geen tekst, of HELLO) | Alle ontwerpen | Lijst namen in een keer | Prints verkopen |
|---|---|---|---|---|---|
| Geen code | ja | ja | nee | nee | nee |
| Los ontwerp | ja | ja | alleen dat ene | nee | nee |
| Personal | ja | ja | ja | nee | nee, cadeau geven wel |
| Seller | ja | ja | ja | ja | ja |

Of iemand prints verkoopt, kan een programma niet zien. Daarom zit er ook iets tastbaars in Seller: de lijst namen.

## Aansluiten (voor de bouwer van het scherm)
```js
import { maakToegang } from '../../../toegang/toegang.js';
import { INSTELLINGEN } from '../../../toegang/instellingen.js';
const toegang = maakToegang(INSTELLINGEN);
void toegang.start().then((anders) => { if (anders) toonStand(); }); // niet op wachten

// bovenaan download(), voor het rekenen; downloadTest() geeft 'passtuk' en makeList() geeft 'lijst'
const antwoord = await toegang.magDownloaden('ontwerp', options);
if (!antwoord.mag) return toonKoopvak(antwoord.tekst, antwoord.knoppen); // elke knop: { tekst, link }
// antwoord.licentie als LICENSE.txt in de zip

// het codevak
const uit = await toegang.invullen(veld.value, options); // { goed, tekst }
melding.textContent = uit.tekst; // altijd textContent, nooit innerHTML
```
- `toegang.stand(options)` geeft de regel naast de knop. `toegang.vergeten()` is voor "Remove my code from this device". `TEKST.kwijt` is de link voor wie zijn code kwijt is.
- Knoppen openen als gewone link in een nieuw tabblad (`target="_blank" rel="noopener"`). Dan blijft het ontwerp staan terwijl iemand betaalt.
- Zet `https://api.gumroad.com` in `connect-src` van de CSP-regel op de pagina, anders lijkt Gumroad altijd weg.
- Een los ontwerp hangt aan `shape`, `text` en `second`. Maat, hand en speling mogen daarna anders, want die hangen af van het passtukje. Voor de zwaarden moet `grip` er misschien bij. **Beslis dat voor de eerste verkoop**, daarna werken verkochte ontwerpen anders niet meer.

## Als Gumroad niet bereikbaar is
- Een code die eerder goed was, werkt 30 dagen door. Elke 24 uur kijkt hij opnieuw, bij het openen van de pagina. Zo stopt een terugbetaalde code ook vanzelf.
- Koopt iemand net als Gumroad weg is, dan gaat Personal een keer 24 uur alvast open. Daarna moet de code nagekeken zijn. Niet willen: `noodUren: 0`.
- Storing, te druk, te traag of een advertentieblokker heet nooit "foute code".

## Uitgezocht bij Gumroad (GEZIEN 23 dec)
- **Mag dortus.com dit direct vanuit de browser vragen? Ja.** Hun uitleg zegt het letterlijk ("Yes, you can send API requests to api.gumroad.com from the browser", [License keys](https://github.com/antiwork/gumroad/blob/main/app/views/help_center/articles/contents/_76-license-keys.html.erb)), en het antwoord op een vraag met herkomst dortus.com heeft `access-control-allow-origin: *`. Niet in een echte browser geprobeerd: dat doet de hoofdchat met de testaankoop.
- **Welke velden komen terug** ([documentatie](https://gumroad.com/api), [broncode](https://github.com/antiwork/gumroad/blob/main/app/controllers/api/v2/licenses_controller.rb)): `success`, `uses` en `purchase` met onder meer `product_id`, `sale_timestamp`, `variants`, `custom_fields`, `refunded`, `disputed`, `dispute_won`, `chargebacked`, `email`, `price`. Koopdatum en versie komen dus mee; dat was nog een open vraag in `verkoop.md`. Een foute code geeft 404 met `success: false`.
- **Er komt ook een mailadres mee.** Wij bewaren alleen code, soort, ontwerpafdruk en tijd. Naar Gumroad gaan alleen product-ID en code.
- **Los ontwerp verkopen kan zonder server.** Gumroad vult een eigen tekstveld in vanuit de link en geeft het terug bij de codecontrole. Wij zetten daar een korte afdruk van het ontwerp in, zoals `ROSE-335D7-K1KJ3R`. Het vullen vanuit de link staat in hun uitleg en in hun eigen test, wij hebben het nog niet geprobeerd.
- **Maar de kosten eten er veel van op:** 10% + $0,50 en 2,9% + $0,30 per betaling. Van $3 blijft $1,81 over, van $4 $2,68, van $5 $3,56. Advies: niet onder $5, of eerst zonder beginnen.
- **Zelf kopen met je eigen kaart mag niet**, daar kan het account voor dicht. Ingelogd als verkoper is een testaankoop gratis. De betaalde testaankoop in `verdienmodel.md` (11 en 12 jan) vervalt dus.

## Wat iemand zonder betalen kan
Het programma draait helemaal bij de bezoeker, dus wie kan programmeren, komt er altijd langs. Elke controle in de browser heeft dat.
1. **Een code doorgeven.** Wij tellen geen apparaten. Zien we een code overal opduiken, dan zetten wij hem uit in Gumroad en stopt hij binnen een dag, of binnen 30 dagen bij wie Gumroad tegenhoudt.
2. **De code van de pagina aanpassen** of het geheugen van de browser zelf vullen. Vraagt kennis van JavaScript.
3. **Doen alsof Gumroad weg is.** Geeft een keer 24 uur Personal per browser; browsergegevens wissen geeft weer een keer.
4. **Een gekocht bestand doorsturen.** Dat kan bij elk STL-bestand dat iemand verkoopt.
5. **Prints verkopen met Personal.** Alleen de licentietekst zegt dat het niet mag.
6. **Geld terugvragen en de bestanden houden.** De code stopt, het bestand niet.

**Waarom dat niet erg is:** een bestand kost ons niets om te maken, dus een meelifter kost geen geld. Wie dit kan en doet, was zelden een koper (GOK). Het echte gevaar is een betalende klant die niet kan downloaden vlak voor Valentijn, daarom kiest dit stukje bij twijfel voor de klant. **Wanneer wel iets doen:** als een code in het openbaar rondgaat, of als er veel meer codes gebruikt worden dan verkocht. Dan pas een klein servertje dat de bestanden maakt.

## Getest en niet getest
19 toetsen goed met de nagemaakte Gumroad, plus een echte vraag met een verzonnen code: netjes "onbekend". Twaalf fouten met opzet ingebouwd: acht meteen gevangen, twee na aanscherpen, een regel bleek overbodig en is weg, en een mist de toets nog (rommel in het geheugen met een geldige code maar zonder tijd; die geeft geen toegang). **Niet getest:** een echte code, een echte terugbetaling, een echte browser, en het scherm zelf (niet aangesloten).
