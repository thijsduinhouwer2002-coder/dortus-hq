# Keuring X93 van de Japanse makerspagina: JA, 8
Za 26 dec 2026, 03:49 tot 03:56 NL. Verbeteringen staan al in `index.html`. Plaatsen samen met `engels.patch` en `sitemap.patch` (proefdraai op de live bestanden: beide passen).
1. **Japans: goed.** Beleefd en natuurlijk, geen gedachtestreepjes. Aangepast: "税別" werd "税抜" zoals op onze andere pagina's, "1から3週間" werd "1〜3週間", een scheve zin in de blogtekst en in de X-tekst hersteld. Keuring door een agent, geen moedertaalspreker.
2. **Feiten: kloppen (GEZIEN op de Gumroad-hulp, 26 dec).** 30 dagen, laatste klik, 7 dagen, dinsdag voor Japan, controle 1 tot 3 weken, 15.000 yen in de tabel, tot invoering 100 dollar. 6,30 dollar nagerekend: 19 min 3,25 kosten, maal 40%. Toegevoegd: de bank kan een hoger minimum vragen en het geld is soms pas na enkele werkdagen binnen.
3. **BOOTH: gat gedicht.** Onze Japanse pagina's hebben BOOTH-knoppen, dus een maker die daarheen linkt verdient niets. Dat staat er nu bij, met de raad de eigen link direct te plaatsen.
4. **Tweedeling: eerlijk, maar begon met "niet voor iedereen".** Nu begint hij met de keus tussen vasthouden en op het scherm. Zonder printer kan ook via een printdienst, eerst de gratis check, en wie later toch een figuur wil komt bij Pro uit.
5. **Kant-en-klare teksten: PR staat overal vooraan.** Toegevoegd: affiliatelink in de korte tekst, Blender nodig en scherm vooral in het Engels, en dat er bij sommige kleding bijna geen gewrichten in komen (gemeten: 8, 6, 3, 3, 2 en 0 van 9). Wie niet zelf testte, haalt het kopje met eigen ervaring weg. Niets over AI, nergens de indruk dat er geprint is.
6. **YouTube Shorts toegevoegd** bij de plekken waar links niet klikken (DERDEN: https://support.google.com/youtube/answer/13748639, via zoekresultaat, pagina zelf niet geopend).
7. **Gratis Pro:** het aanbod stond al op de Engelse pagina. Nu vragen we om een link naar blog of kanaal, zodat Thijs kan zien wie het is.
8. **Techniek: goed.** teller-wacht.js staat voor Umami, CSP gelijk aan het Engels, hreflang en canonical kloppen over en weer na de patch, video's hebben poster en preload none, alle beelden een alt-tekst, geen dubbele id's. Alle eigen links 200, behalve de pagina zelf (nog niet live). X-tekst weegt 228 van 280.
9. **Bekeken** in Edge (lokale kopie, zonder teller) op 1200 en 500 breed: netjes. De twee schermbeelden van X92 zijn van voor deze wijzigingen. Kopieerknoppen niet opnieuw geklikt; de code ervan is niet veranderd.

**Niet nagekeken:** of het aanmeldformulier op 40% staat voor Pro en Studio (alleen zichtbaar in Gumroad zelf), en waar de makerslink uitkomt.
**Na plaatsing:** met curl de Japanse en Engelse pagina, `creators.js` en de sitemap controleren.
