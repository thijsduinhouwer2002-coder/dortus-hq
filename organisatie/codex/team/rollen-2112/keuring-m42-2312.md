# Keuring M42 · Pro bij de gratis download, gratis-knoppen, perskit · wo 23 dec 2026, aparte keurder
**Uitslag: GOEDGEKEURD met `keuring-m42.patch`. De patch uit m42 zelf: AFGEKEURD.**
De nieuwe patch is compleet en vervangt `m42-bezoek-2312.patch`; niet allebei toepassen. Alles hieronder GEZIEN op 23 dec, tenzij anders vermeld.

| # | Aanpassing | m42 | Met mijn patch |
|---|---|---|---|
| 1 | Pro onder de gratis download | AFGEKEURD | GOEDGEKEURD |
| 2 | Gratis-knoppen via `/click-joints/#install` | AFGEKEURD, klein | GOEDGEKEURD |
| 3 | Koopknoppen en meting op de perskit | AFGEKEURD | GOEDGEKEURD |

## Wat ik verbeterde
| # | Was | Nu | Waarom |
|---|---|---|---|
| 1 | Pro stond tussen de gratis download en de uitleg, met net zo'n gele knop | onder de uitleg, met een rustige rand | twee gele knoppen in het vak "The free version" lijken op duwen, en de installatie-uitleg raakte los van de download |
| 2 | alleen de bovenste "Try it free" op de voorpagina ging naar #install, de onderste naar Blender Extensions | allebei naar #install | dezelfde tekst hoort naar dezelfde plek te gaan |
| 3a | perskit toonde $19, de rest van de site $13.30 | $13.30 met kerstregel, via `sale-2212.js` | anders twee prijzen tegelijk op onze site |
| 3b | donkere koopknop als grootste knop | drie rustige knoppen | de pagina is eerst voor schrijvers |
| 3c | meetplek `hero` en `feiten` | `press-boven` en `press-feiten` | het scorebord toont de plek zonder pagina; `hero` telde dan samen met de voorpagina en /click-joints/ |
| 3d | "日本語" | "日本語ページ" | duidelijker dat het een pagina is |
| 3e | niets over belasting | "The Gumroad price excludes tax." | zo staat het ook op de andere pagina's |
| 4 | `--ignore-whitespace` maakte regel 114 van `index.html` LF tussen CRLF | regeleindes gelijk aan HEAD | die vlag is niet meer nodig |

## Antwoord op de vragen
- **Past:** ja, op c463f0f, en dat is ook de stand op GitHub. `index.html` heeft CRLF (regel 257 was al LF), de andere drie LF. HTML sluit.
- **Prijs en kerst:** Gumroad geeft $19 met 30% korting. Met de klok op 27 dec 07:00 NL staan op /click-joints/ en de perskit weer $19 en is de kerstregel weg. BOOTH ¥3,000 klopt en heeft geen korting.
- **Weg naar gratis:** een klik langer voor wie Blender Extensions wil. Niet verwarrend: het vak opent met de gratis download en daarnaast "Blender Extensions". Op 375 px staan beide direct in beeld. Nadeel: meer mensen pakken de zip, die zichzelf niet bijwerkt, en er komen mogelijk minder downloads bij op Extensions (GOK).
- **Koopknop op een perskit:** ja, klein en onder de persinformatie. Het artikel van MoguLive linkt volgens m42 alleen hierheen (niet opnieuw nagekeken).
- **Links:** Gumroad, BOOTH, /ja/avatar/, perskit en zip geven 200. Superhive geeft 403 op curl, dus niet gekeken; dat adres is niet veranderd.
- **Beeld:** 375 en 1280 px bekeken in een browser zonder venster op 127.0.0.1. Niets steekt uit, knoppen 43 tot 50 px hoog. /yt/ alleen in de code bekeken: daar verandert alleen het adres van een knop.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Niveau | 8 | past bij de rest van de pagina; niet naast een concurrent gelegd |
| Zou ik verder klikken | 8 | de vraag over een rig is precies het verschil met gratis |
| Trots | 8 | gratis blijft echt voorop staan |

## Plaatsen
`git -c core.autocrlf=false apply keuring-m42.patch`. Daarna met curl: `press-boven` 3 keer op de perskit, `plek="install"` met `koop-gumroad-pro` 1 keer op /click-joints/.
In de meter dalen `gratis-extensions`-kliks van de voorpagina en /yt/ vanaf dan; die heten nu `naar-gratis`. Dat is geen verlies.

## Let op, stond er al (niet in de patch)
- **27 dec 07:00 NL, /yt/:** die pagina laadt `sale-2212.js` niet. "Get Click Joints Pro, 30% off" en de kerstregel gaan dus niet vanzelf weg. De knoptekst heeft geen klasse `sale-xmas` en valt buiten zoeken op die klasse. Met de hand terugzetten.
- Perskit is op twee punten oud: gratis versie 0.1.11 (nu 0.1.14), en de paststrip staat er als gratis download terwijl /click-joints/ zegt dat die wordt bijgewerkt.
- Perskit na 27 dec: kerstregel en scriptregel meenemen in het opruimen; ze doen dan niets meer.
