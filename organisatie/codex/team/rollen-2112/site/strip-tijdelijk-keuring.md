# Keuring strip-tijdelijk.patch (UUR-1725), ma 21 dec 2026 16:40 NL, Lotte (keurder)
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/strip-tijdelijk.patch` (14 pagina's, uitleg LEESMIJ blok "Strip tijdelijk"), tegen een verse curl van alle 14 (16:3x NL).
Akkoord: nee (twee kleine moets)

## Techniek
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check op verse curl | JA | `git -c core.autocrlf=false apply --check` ok; alle 14 live LF |
| 2 | -R --check na toepassen | JA | ok |
| 3 | superhive-banner, -beide, -beide-studio | JA | elk past vóór en na strip-tijdelijk; met de banner erop gaat strip -R ook nog |
| 4 | Geen link meer naar fit-test-strip.stl | JA | na toepassen: 0 bestanden met "fit-test-strip" |
| 5 | Ankers blijven | JA | #fit-test (click-joints), #fittest en #fittest-print (docs), #rewards (prints) elk 1 keer aanwezig; de patch haalt geen id weg |
| 6 | JSON-LD | JA | alle blokken op de 14 pagina's parsen (prints heeft er geen); elk FAQ-antwoord staat letterlijk in de zichtbare tekst, ook de ingekorte ko-, zh-hans- en zh-hant-FAQ |
| 7 | Geen Pro-code voor een foto meer | JA | grep "Pro code" na toepassen: alleen de nieuwe zin "on hold" op /prints/ |

## Inhoud
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Zin Z eerlijk | JA | zegt alleen dat de strip wordt bijgewerkt, belooft geen datum; product: maat.py KLIK 0.98 en OPENING_SMAL 0.85, eigenschappen.py default 0.98, dus de oude strip (85%) past echt niet meer bij de huidige vorm |
| 2 | "test one joint from your own model" | JA | doet wat het voorbehoud uit b59b6dd al aanraadde, nu zonder verouderd bestand |
| 3 | Kopjes "Fit test strip (free STL)" op /click-joints/ #fit-test en docs #fittest-print | NEE | het kopje belooft een gratis STL, maar er staat geen STL meer onder. Een lezer zoekt de downloadknop |
| 4 | /click-joints/ r136 Quickstart "Print the Fit test strip first ... Click Fit test: ball" | JA, laten staan | dat is de Pro-knop in Blender; betaald/testkaart.py maakt openingen 0.96, 0.98 en 1.00, dus de huidige vorm |
| 5 | /prints/ h2 "A Studio licence every month." en de rest van het blok | JA | klopt met wat overblijft: title, description en og:description noemden alleen de Studio-licentie per maand, die blijven gelijk. Regels (r135 tot r162) noemen geen strip meer |
| 6 | /prints/ r82 "The free Pro code for a photo of it is on hold until then." | JA | eerlijk over de pauze; "of it" verwijst naar de strip in de zin ervoor |
| 7 | /prints/ r158 (regel die de patch herschrijft) | NEE | de herschreven regel houdt "see how Click Joints Pro turns your whole rigged character into a figure in one click": claimlijst A1, verboden |
| 8 | Vertalingen na alleen schrappen | JA | de, es, fr, id, pt: alleen de knop weg, de rij leest als "gratis download, Blender Extensions"; ja: fit-note en knop weg, de koopknoppen blijven; ko, zh-hans, zh-hant: stap 4 eindigt nu op "print met je eigen printer", FAQ-antwoord "Nee, het zijn renders in Blender." Leest af. Geen restverwijzing naar de strip behalve ja r175 (Fit test strip als Pro-functie, de knop in Blender, klopt) |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 7 | Z is helder; de twee kopjes "(free STL)" zonder STL verwarren |
| Eerlijkheid | 8 | het oude bestand verdwijnt als pasbewijs, de pauze van de code staat er eerlijk; alleen r158 houdt een A1-zin |
| Verkoopkracht | 7 | een gratis instap valt tijdelijk weg; "test one joint from your own model" is een redelijke vervanging |

## Moet (blokkeert akkoord)
1. Kopje op /click-joints/ #fit-test en docs #fittest-print: "Fit test strip (free STL)" wordt "Fit test strip" (of "Fit test strip (being updated)"). Ankers laten staan.
2. /prints/ r158: in dezelfde regel die de patch al herschrijft "turns your whole rigged character into a figure in one click" vervangen door "places the joints from your rigged character in one click" (claimlijst A1).

## Mag
1. ko, zh-hans, zh-hant stap 4 "print met je eigen printer" (bestaande tekst): later gelijktrekken met C1 ("thuis of bij een printservice"), met taalkeuring.
2. ko, zh-hans, zh-hant stap 3 zegt nog dat de lijst de reden van een overgeslagen gewricht toont (A2). Hoort bij de vertaalronde (claims-scan C), niet bij deze patch.

## Punten voor Thijs (verandering in een aanbod)
1. Het aanbod "gratis Pro-code voor een foto van de teststrip" gaat op pauze op /click-joints/, docs en /click-joints/prints/. Print of the month (Studio per maand) blijft gelijk.
2. Wie al een foto van de oude strip stuurde of hem nu nog print (het bestand blijft bereikbaar op de oude URL en via oude links in mails en gidsen), kreeg die code beloofd. Advies: zo iemand de code nog wel geven.
3. Dezelfde belofte staat mogelijk nog buiten de site: `commercie/plaatsrij/2026-12-12-mailreeksen.md`, `commercie/plaatsrij/2026-12-13-gumroad-workflows.md`, `platformen/blender/fit-test-strip-tekst.md` (git grep op "Fit test photo" en "free Pro code"). Als die mails of workflows live staan, beloven ze de code nog. Hoofdchat laten nakijken.

## Eindoordeel: NIET AKKOORD
Alleen moet 1 en 2; daarna nakeuren op die regels plus apply --check en de bannerpatches.

## Nakeuring, ma 21 dec 2026 16:42 NL, Lotte
Gekeurd: strip-tijdelijk.patch v2, tegen een verse curl van alle 14 pagina's (16:41 NL).

| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Moet 1: kopjes | JA | /click-joints/ r266 en docs r544 nu `<h3>Fit test strip</h3>`; "(free STL)" 0 keer op beide |
| 2 | Moet 2: /prints/ r158 | JA | "see how Click Joints Pro places the joints from your rigged character in one click" (claimlijst A1); "whole rigged" 0 keer |
| 3 | apply --check en -R --check | JA | beide ok |
| 4 | superhive-banner, -beide, -beide-studio | JA | elk past vóór de strip-patch, en erna (toepassen, strip -R --check, banner terug): ok |
| 5 | Geen link naar fit-test-strip.stl | JA | 0 bestanden |
| 6 | JSON-LD | JA | alle blokken op de 14 pagina's parsen |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 7.
De punten voor Thijs (pauze Pro-code voor stripfoto, al beloofde codes, mailreeksen en Gumroad-workflows) blijven staan.

## Eindoordeel nakeuring: AKKOORD
