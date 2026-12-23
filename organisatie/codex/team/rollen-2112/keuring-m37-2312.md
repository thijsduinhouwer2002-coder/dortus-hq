# Keuring M37, kerstregel op 8 vertaalde pagina's, wo 23 dec 2026

**GOEDGEKEURD, alleen met `keuring-m37.patch`.** Die bevat alles van M37 plus de verbeteringen hieronder. De patch van M37 niet ook nog toepassen.

Grens: gelezen door een taalmodel, niet door moedertaalsprekers.

| Punt | Uitslag |
|---|---|
| Taal | De acht kerstregels zijn juist en natuurlijk. 7 折 is 30% korting, dus goed. |
| Prijs en datum | GEZIEN op Gumroad: XMAS30 geldig, 30%, tot 27 dec 05:59 UTC (06:59 NL), $19 en Studio $49. Dat geeft 13,30 en 34,30. Gumroad zegt zelf ook "through December 26". |
| Engelse pagina's | Alle 23 met het script, oud naast nieuw, tijdens en na de actie: 46 van 46 gelijk (Edge, verzette klok). |
| Na de einddatum | Alle 8: regel weg, prijzen terug naar 19 en 49. Ook als de pagina open bleef staan. |
| 19 naast 13,30 | Was niet overal uitgelegd, nu wel (zie hieronder). |
| Past op de site | Ja, op site-HEAD 7932600. M29 (Koreaanse pagina) zit daar al in; de Koreaanse avatarpagina houdt een kerstregel en geldige zoekgegevens. |
| Beeld | Frans zelf bekeken op 600 breed tijdens de actie. De andere zeven niet opnieuw bekeken. |

## Verbeterd in de patch
| Waar | Was | Wordt |
|---|---|---|
| Zin onder de knop, de/es/fr/id/pt | Studio, 49 $ (terwijl de kaart 34,30 toont) | Studio, regulär 49 $ / precio normal US$49 / prix normal 49 $ / harga normal US$49 / preço normal US$ 49 |
| Vraag over dollars, de/es/fr/id/pt | (19 $ oder 49 $) | (regulär 19 $ oder 49 $), en zo in elke taal |
| Koreaans en Chinees, tekst en veelgestelde vragen, ook in de zoekgegevens | 19달러, 49달러, 19 美元, 49 美元 | 정가 / 定价 / 定價 ervoor |
| Onder de prijskaart, Duits | Bis 26. Dezember. | Bis zum 26. Dezember. |
| Frans, regel en prijskaart | jusqu'au 26 décembre | jusqu'au 26 décembre inclus |

Deze woorden blijven ook na 27 dec waar.

## Weten
- Zonder JavaScript blijft de kerstregel na 27 dec staan. Bij het opruimen op 27 dec weghalen.
- Na plaatsen kan de site nog 10 minuten het oude script geven (bewaartijd 600 seconden); dan staat er kort een Engelse regel onder de prijskaart.
