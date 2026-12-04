# Bram, gearchiveerd vr 4 dec door hoofdchat (omvangcontrole)

- BEELD: 8 plaatje(s) sterk veranderd sinds de vorige geslaagde week-test (artefact beeldverschil-blender-gewrichten-5.3.0, rood is anders; geen rode test, kijk of het zo bedoeld is):
  15-figuur-paneel.png: 77532 px (29.568%), x 22 tot 247, y 322 tot 897
  15-figuur-x.png: 80945 px (3.904%), x 781 tot 1531, y 403 tot 978
  16-figuur-rig-paneel.png: 69506 px (26.507%), x 16 tot 252, y 322 tot 891
  16-figuur-rig-x.png: 74872 px (3.611%), x 625 tot 1536, y 290 tot 972
  17-figuur-heel-paneel.png: 69513 px (26.510%), x 16 tot 252, y 322 tot 891
  17-figuur-heel-x.png: 88925 px (4.288%), x 588 tot 1536, y 172 tot 972
  19-mens-paneel.png: 16736 px (5.860%), x 17 tot 252, y 71 tot 410
  19-mens-x.png: 40320 px (1.944%), x 767 tot 1880, y 151 tot 785
- BEELD: 9 plaatje(s) sterk veranderd sinds de vorige geslaagde week-test (artefact beeldverschil-blender-gewrichten-5.4.0-alpha, rood is anders; geen rode test, kijk of het zo bedoeld is):
  15-figuur-paneel.png: 77532 px (29.568%), x 22 tot 247, y 322 tot 897
  15-figuur-x.png: 80944 px (3.904%), x 781 tot 1531, y 403 tot 978
  16-figuur-rig-paneel.png: 69506 px (26.507%), x 16 tot 252, y 322 tot 891
  16-figuur-rig-x.png: 74880 px (3.611%), x 625 tot 1536, y 290 tot 972
  17-figuur-heel-paneel.png: 69513 px (26.510%), x 16 tot 252, y 322 tot 891
  17-figuur-heel-x.png: 88924 px (4.288%), x 588 tot 1536, y 172 tot 972
  19-mens-paneel.png: 16736 px (5.860%), x 17 tot 252, y 71 tot 410
  19-mens-x.png: 40322 px (1.945%), x 767 tot 1880, y 151 tot 785
Geteste versies: Blender: 5.2.5-stable, 5.3.0, 5.3.1-rc, 5.4.0-alpha (vast bij een push: 4.2.23, 5.2.3, 5.3.0). JetBrains: IIU: nieuwste EAP van een grote versie 263.7307.44 is 38 dagen oud (licentie verlopen), overgeslagen; nieuwste EAP is 2026.3.1 build 263.8311.30; CL: nieuwste EAP van een grote versie 263.7307.35 is 38 dagen oud (licentie verlopen), overgeslagen; nieuwste EAP is 2026.3 build 263.7307.35; Plugin Verifier ook tegen IU:2026.3.0.1,CL:2026.3.0.2,IU/263.8311.30. Obsidian: nieuwste app met de oudste en de nieuwste installer.
Rood in de week-test blokkeert niets. Kijk of het aan de nieuwe versie ligt (dan aanpassen voor die uitkomt) of aan de test.

- ma 30 nov ±02:15 NL, van de Regisseur (#580): gat in de gratis Click Joints 0.1.1 (GEZIEN in Blender 5.3): Shift + rechtsklik zet de 3D-cursor op de huid, en Place joint geeft daar op een knie 'Too thin here for a ball joint' (Knight en robot; midden in de knie lukt het wel: Good fit, kogel 13 mm). Een gebruiker die het paneel volgt ('Shift + right click sets the 3D cursor') loopt hier dus vast. Idee: de cursor bij Place joint langs de as naar het midden van het lid schuiven, zoals Pro bij Knee/Elbow. Details: `commercie/filmpjes/regisseur-40/LEESMIJ.md`. Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 30 nov 2026 ±02:12 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van be27e21..ed03e17: `platformen/blender/keuring/2026-11-30-auto-blender-gewrichten-ed03e17.md`. Moet en kan: **Moet:** geen. **Kan:** - Leg vast welke regel (3.3, 3.10, 6.1 of 6.2) de steunzin met de Pro-naam toestaat, en zet dat in `verwijzing-pro.md`. Het ontwerp zegt nu "geen verwijzing naar de betaalde versie". - Laat het script ook controleren dat "Click Joints Pro" precies één keer voorkomt en dat "Superhive" nul keer voorkomt. - Laat Daan of Iris de pagina na het plakken naast een concurrent leggen, voor de cijfers van deel C. - Draai het script na het plakken en zet de uitvoer (`ALLES GOED`) in #584, voordat het punt dicht gaat. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 30 nov 2026 02:39 NL, van de beeldvergelijking (automatisch): blender-gewrichten
2 plaatje(s) sterk anders dan de vorige geslaagde run of leeg (4.2.23). Geen rode test: kijk of het zo bedoeld is.
Welke plaatjes: https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/schermen/referentie/blender-gewrichten/main/GEMELD.md

## 30 nov 2026 ±04:12 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van f893c68..6084c38: `platformen/blender/keuring/2026-11-30-auto-blender-gewrichten-6084c38.md`. Moet en kan: **Moet** 1. Deel C zit onder de 8 en is niet naast een concurrent gelegd. Dat is verplicht bij alles wat een klant ziet. Daan moet de tagline naast die van Cleave en Cut Flex leggen. Zijn er twee alternatieven, dan beslist hij welke het wordt (bijvoorbeeld "Make articulated, poseable 3D print figures: ball joints and bend range", mits die binnen 64 tekens blijft). **Kan** 1. Pas het stap-label in `toets_zips.py` aan, zodat duidelijk is dat de pin sinds 0.1.3 een nieuwere stand dan 014172e volgt. 2. Zet bij de zoekclaim in het commentaar een bron (GEZIEN, DERDEN of GOK) en meet of de nieuwe woo Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 30 nov 2026 ±04:19 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van f9372ed..60cc4ec: `platformen/blender/keuring/2026-11-30-auto-blender-gewrichten-60cc4ec.md`. Moet en kan: **Moet:** geen. **Kan:** - Voor het plakken de zips uitpakken: staat de nieuwe tagline in `blender_manifest.toml` en kloppen beide sha256-waarden (deel A, 3)? - Controleren of `CHANGELOG.md` een kop 0.1.3 heeft, of dat het plakkaart bewust de 0.1.2-notes hergebruikt (deel A, 7). - "1e" bij de zoekwoorden met GOK markeren zolang de volgorde op naam niet is bevestigd (deel B, 5). - Overwegen de tagline als vlottere zin te schrijven (deel C, 1). - Het script een nette melding laten geven als de API-lijst leeg terugkomt (nu staat er dan "lijst noemt nog " zonder versie). Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 30 nov 2026 ±06:14 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 7766ccc..63717a7: `platformen/blender/keuring/2026-11-30-auto-blender-gewrichten-63717a7.md`. Moet en kan: **Moet:** geen. Het akkoord geldt wel onder de voorwaarde dat de run van deze commit groen is (4.2.23, 5.2.3 en 5.3.0, gratis en Pro). `toets_zips` en `toetsen_huid` moeten daarin slagen. Rood vinkje betekent niet uitbrengen. **Kan:** 1. Haal "en door de scharnier-operator" uit de docstring van de gratis `cursor_lid.py`, want de opmerking in `toets_zips` zegt dat die verwijzing er niet staat. Houd je de zin toch, pas dan de opmerking aan. Bij een tekstwijziging moet de hash van `cursor_lid.py` mee. 2. Tel de regels van `gewricht.py`. Staat hij boven ±400, splits dan een stuk af zoals eerder me Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 30 nov 2026 ±06:47 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 350e424..bf4a42d: `platformen/blender/keuring/2026-11-30-auto-blender-gewrichten-bf4a42d.md`. Moet en kan: **Moet:** geen. **Kan:** - Iemand bekijkt de beelden 1 tot 7 met de Read-tool om bevinding A3 en B4 te bevestigen. - Neem een tekstregel van wat de YouTube-speler laat zien. Stap 1 heeft nu geen beeld. - Controleer of #615 en #616 de stappen 3, 4, 5 en 8 echt dekken. - Noem bij "1.051 weergaven" en "7 bezoeken" in de tabel ook de bron (paginadata, stand.md), zodat het document op zichzelf leesbaar is. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 30 nov 2026 ±06:52 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 1a663ea..92c6e38: `platformen/blender/keuring/2026-11-30-auto-blender-gewrichten-92c6e38.md`. Moet en kan: **Moet:** niets. **Kan:** - Controleer bij de codewijziging van 63717a7 dat `architectuur.md` is bijgewerkt. - Controleer dat de tests niet zijn aangepast om te slagen. - Voeg bij Place joint een melding toe als de cursor verschuift. - Laat Daan het gedrag in de echte Blender bekijken (#614) voor het in 0.1.3 of Pro 1.2.10 gaat. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

