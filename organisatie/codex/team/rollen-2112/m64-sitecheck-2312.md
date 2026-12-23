# M64 sitecontrole dortus.com, 23 dec, 09:30 tot 10:10 NL

**Uitslag (GEZIEN):** geen tweede fout zoals op /click-bind/. Drie fouten hersteld in `m64-sitecheck-2312.patch`, een prijskeuze voor de hoofdchat.
Gemeten: 168 pagina's op 375 en 1280 breed, plus 81 productpagina's op 320, 768 en 1024. Lokale kopie van site 1535905; de Click Bind-pagina's opnieuw op 63cd2e7 (op 375 en 1280).

## Fouten, ergste voor een koper eerst
1. **/yt/ blijft na de actie "30% off" beloven.** De kerstregel en de bovenste koopknop hebben geen einddatum in de code, want `sale-2212.js` ontbreekt op deze pagina. Proef met de klok op 28 dec: beide staan er nog, terwijl XMAS30 op 27 dec 06:59 NL stopt. Patch: script erbij en knoptekst gelijk aan /tt/. Getest: nu "$13.30", na de actie "$19" en geen kerstregel. **Voor 27 dec live zetten.** Dit was de enige van de 34 kerstpagina's met deze fout.
2. **/atlassian.html: de knop "See the apps" doet niets** (anker #apps bestaat niet). Patch: naar #editors, het eerste blok met apps.
3. **/click-joints/docs/ schuift 27 px opzij op een telefoon van 320 breed** (vergelijktabel). Op 375 is het goed. Patch: tabel in het bestaande schuifvak; getest, weg.

## Keuze voor de hoofdchat (niet in de patch)
- **/ja/click-joints/merch/ toont overal $49 voor Studio, de kassa rekent $34.30.** Er staat geen kerstregel. Studio is daar alleen via Gumroad te koop, dus geen botsing met BOOTH. Advies: kerstregel en script toevoegen, na keuring van het Japans.
- Ook /ja/avatar/ en twee gidsen (vroid-figure-3d-print, vroid-figure-after-pixivfactory) noemen Gumroad $19 zonder korting. Advies: zo laten, anders is Gumroad veel goedkoper dan BOOTH ¥3,000.
- In lopende tekst staat nog "$19" of "$49" zonder "regular" op onder meer /avatar/free-kit/, /avatar/vroid-figure/, /click-joints/vroid/, /merch/, /press/ en de Mixamo-gids. Dat klopt na 27 dec weer vanzelf en de koper betaalt minder dan er staat. Advies: laten.

## Schoon
- Overlap, tekst buiten beeld, afgeknipte of bedekte tekst, kapotte of uitgerekte beelden: 0. Consolefouten: alleen op /email-check.html, waar de eigen beveiligingsregel de bezoekteller tegenhoudt (geen hinder voor de bezoeker, wel geen bezoekcijfers).
- Interne links en beelden: 0 dood. Ankers: alleen punt 2.
- Hreflang heen en terug klopt. Tien Atlassian-pagina's met hreflang staan op noindex; onschadelijk.
- Sitemap: geen dode, dubbele of ontbrekende pagina's. Dubbele titel: alleen /tt/ en /yt/, beide met canonical naar /click-joints/, dus goed.
- Gumroad: alle zes producten en de affiliatepagina geven 200. Pro: beide keuzes (Personal en Studio) bestaan en XMAS30 staat vanzelf aan. Click Bind $14.99, bundel $27, Click Cuts en Split Pro $19 kloppen.
- BOOTH: vijf eigen items geven 200, met ¥3,000 en ¥1,500 zoals op de site.
- Overige externe links, ook itch.io (253 opgevraagd): geen 404. Let op: Atlassian-sites kunnen ook bij een verdwenen pagina 200 geven.

## Niet gekeken
- Superhive (403), en daarmee zes koopknoppen naar Pro daar. Ook niet: Polar, Jinxxy, twee BOOTH-items van anderen (op merch) en de Blender-sites.
- Geweigerd (403 of 429): Printables, Tripo, VRoid-help, Makeship, KnowBe4, Apple, Microsoft Marketplace. Twee sites (Digital Production, OpenGameArt) sluiten ons uit in robots.txt.
- De kassa, en menu's of knoppen die pas na een klik iets tonen (uitklapvragen zijn wel open gemeten).

## Hoe gemeten
Script vergelijkt de vlakken van alle tekstregels, ook met uitklapvragen open. Proef vooraf: het vond de oude fout op /click-bind/ (versie 21c11a4, alleen op 1280) en alle zes nagemaakte fouten op een testpagina. /flowchart-confluence-cloud.html liep een keer vast op 375 en was bij herhaling schoon.
Patch past op 63cd2e7, regeleindes gelijk (LF). Niets gecommit of gepusht; eigen browsers en servers zijn dicht.
