# House & Rooms (werknaam), proefversie 0.1.0

Voor verhuurders die hetzelfde huis als geheel en per kamer verhuren, op Airbnb, Booking.com en Vrbo. Boekt iemand het hele huis, dan gaan de kamers dicht. Boekt iemand kamer 1, dan gaat het huis dicht en blijft kamer 2 open.

**Stand (24 dec 2026):** werkt met nagebootste platforms. Nog nooit gekoppeld aan een echt account. Niet te koop, nergens gehost.

- Starten: `npm start`, dan http://127.0.0.1:8080
- Testen: `npm test`
- Demo voor de site opnieuw maken: `node build-demo.mjs <map van de pagina>`

## Bestanden
| Bestand | Wat |
|---|---|
| `ics.mjs` | agendabestanden lezen en schrijven |
| `engine.mjs` | de rekenkern: wat is bezet, wat zeggen we tegen welk platform, wat is een dubbele boeking |
| `server.mjs`, `input.mjs`, `safe-fetch.mjs` | proefserver, controle van invoer, veilig ophalen van agendalinks |
| `sim.mjs` | nagebootste platforms voor test en demo |
| `web/` | beheerscherm en de demo voor de site |

## Waarom het zo werkt
**De echo.** Wij zeggen tegen Booking.com dat kamer 1 dicht is. Daarna zegt Booking.com dat ook tegen ons. Wie dat als boeking telt, krijgt een nacht die nooit meer opengaat. Daarom onthouden we welke nachten een platform bij ons heeft opgehaald: alleen die kunnen een echo zijn. En we lezen een platform altijd vlak voor we antwoorden, anders missen we een gast die er net tussendoor boekte.

**Kies veilig.** Is iets niet zeker, dan blijft de nacht dicht en krijgt de verhuurder een melding. Een nacht te veel dicht kost een boeking, een nacht te veel open kost een gast voor een bezette kamer.

**Wat overblijft voor de verhuurder.** Is een dubbele boeking geannuleerd, dan kan een platform dat alles "dicht" noemt niet laten zien of de gast weg is. De verhuurder klikt dan aan welke boeking weg is.

## Moet af voor er een echte klant op mag
- **Rest van K2, bekend gat.** Verwerkt een platform onze agenda pas na een tijdje, en boekt een gast in dat gat precies binnen de nachten die wij dichtzetten, dan zien we die dubbele boeking niet. Alleen bij platforms die niet zeggen of het een gast is. Er staat een test voor klaar (als `todo`). Meten met een echt account hoe vaak dit kan.
- Een proef met echte accounts op Airbnb, Booking.com en Vrbo.

Hersteld na de keuring van 24 dec (`keuring-2026-12-24.md`):
- K1: een trage oude leesbeurt overschrijft geen nieuwere.
- K2 deels: een gast die buiten onze blokkade uitsteekt, of die als tweede blok op dezelfde nacht staat, zien we wel.
- K3: een weggeklikte boeking verbergt geen volgende gast, en wegklikken is terug te draaien.
- K4: een ineens lege agenda geloven we pas na een uur, met meteen een melding.
- K5: een platform wordt niet meer aangezien voor een mens.
- K6: wat bij het begin al dicht was, vragen we: gast of met de hand gesloten?
- K7: de tijdzone is te zien en te kiezen, en vannacht blijft altijd dicht.
- K8: onze eigen link als invoer geeft een fout.

## Nog niet
Echte platforms, mail bij een melding, betalen, hosting, accounts, limieten tegen misbruik. De tekst waarmee Airbnb een gast aanduidt ("Reserved") is een aanname tot we een echte agenda hebben gezien.
