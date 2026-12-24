# E41 · Hulppagina Click Bind (https://dortus.com/click-bind/help/) · do 24 dec 2026
**Uitslag:** concept klaar in `e41-bind-help.patch` (basis site 2df3fe74, om 05:30 nog de nieuwste). Niet live, niet gekeurd, **niet in een browser gezien**, stappen niet zelf in Blender nagelopen. Register: geen nieuw product.

## Waarom een aparte pagina
/click-bind/ verkoopt en heeft vier regels installatie. Uitleg per melding, een scheve arm en een contactblok stonden nergens. De verkooppagina krijgt alleen twee links erbij (stappen en vraag "What if it doesn't work?"). Verder: sitemap, llms.txt en `click-bind/media/help-panel-1460.jpg` (schermbeeld van D72, KayKit Knight, CC0; bijschrift zegt dat het een figuur uit eigen proeven is).

## Nagekeken
- `toets.py` (kladmap E41): opbouw, 38 interne links en ankers, koppen, sitemap, 22 knop- en meldingteksten tegen de code van 0.2.4: GOED. Met een expres kapot anker geeft hij FOUT. `d57-controle.py links`: geen fouten. Patch past met Windows- en Linux-regeleinden.
- Menunamen van Blender nagezocht in de bestanden van 5.3.0 en 4.2.23 (GEZIEN). "Rest Position" en "Object Data" komen uit eigen kennis.
- Cijfers alleen uit `d56-clickbind-2412.md`. De tips Off, On, helper bones, Deform en Bone Dir volgen uit code en oude notities; niet gemeten hoe vaak ze helpen. De pagina belooft dat ook niet.

## Bij goedkeuring op Superhive (pas dan, in de laatste alinea van het contactblok)
Oud: `Bought somewhere else? Mail us and name the store.`
Nieuw: `Bought on Superhive? Message us through Superhive within 30 days and we will approve a full refund. Bought somewhere else? Mail us and name the store.`
Controleer dan dat Superhive 0.2.4 levert: de pagina gaat over die versie. BOOTH heeft 0.2.3, met hetzelfde paneel.

## Los blok voor 0.3 (nu nergens zichtbaar, pas plaatsen als 0.3 in de winkel staat)
Komt boven "Bind your first character":
> **New in 0.3: Method.** Click Bind now starts with *Fast*. It works out the weights from the distance between the skin and the bones. If that doesn't fit your model, it uses *Classic*, the method from 0.2, and says so in the report. Not happy with the result? Set *Method* to *Classic* and bind again.

| Plek op de pagina | Aanpassen bij 0.3 |
|---|---|
| Kop en tabel "When free is enough" | versienummer en alle cijfers: opnieuw meten, die van 0.2.4 niet overnemen |
| Rapport | regel erbij: `Fast method skipped, classic method used (...)`; Hands-regels gelden alleen voor Classic |
| Fix, bovenaan | stap erbij: Method op Classic |
| "you pay for the voxel route in one click" | vervalt, Fast maakt geen voxelkopie |
| Schermbeeld en regel over de soldaat | nieuw beeld met Method; tijd opnieuw meten |

## Nog doen (hoofdchat)
1. Laten keuren, op telefoon en computer bekijken (tabellen klappen onder 680 pixels om), stappen een keer in Blender nalopen.
2. Plaatsen: `git apply e41-bind-help.patch` in een schone sitekopie. Daarna link in de Gumroad-bon en de Superhive-FAQ: `https://dortus.com/click-bind/help/?utm_source=gumroad&utm_medium=receipt&utm_campaign=bind-help` (bij Superhive `utm_source=superhive&utm_medium=faq`).
