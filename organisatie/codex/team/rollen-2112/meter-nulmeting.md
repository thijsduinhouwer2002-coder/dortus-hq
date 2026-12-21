# Meter: nulmeting en klikproef (rol 5, ma 21 dec 2026, 12:35 NL)

Gemaakt door rol 5 (Meter). Nog te keuren door een losse keurder (bord: werk van rol 5 nooit door rol 5 zelf). Elk getal GEZIEN met bron, GOK of onbekend met reden.

Venster: 14 volle dagen, zo 7 dec tot en met zo 20 dec 2026 (Amsterdamse dagen). Vandaag telt niet mee.

## Bronnen en wat ze wel en niet kunnen

| Bron | Wat erin staat | Grens |
|---|---|---|
| `organisatie/scorebord-data.csv` (scorebord_amami.py) | per dag: bezoekers, bezoeken, weergaven van de hele site; per pagina-groep het getal van Umami-metrics `type=path`, opgeteld per voorvoegsel (`PAGINAS` in scorebord_amami.py r24) | geen losse pagina: `/avatar/free-kit/` valt onder "Avatar", `/click-joints/docs/` onder "Click Joints" (met alle talen en gidsen) |
| `organisatie/scorebord.md` en git-geschiedenis ervan | per dag kliks op `koop-gumroad-pro` per waarde van eigenschap `plek` (Umami event-data, `propertyName=plek`) | alleen `plek`, niet `pagina`; Amami bewaart 7 dagen, oudere dagen alleen via oude versies van scorebord.md |
| `meters/bronnen.md` en `bronnen.csv` (bronnen.py) | sinds 10 dec: kliks per event per dag, bezoek per utm_source, koop-gumroad-pro voor 3 oude plekken | 7 en 8 en 9 dec ontbreken (meting begon 10 dec) |
| Gumroad /v2/sales (`organisatie/meten/verkopen.csv`) | verkoop per utm_source | geen bezoek of klik op Gumroad zelf |
| itch.io | niets | verkopen en bezoek alleen ingelogd; geen ITCH_API_KEY (meters/stand.md r30) |

## (a) Nulmeting per plek, 7 tot en met 20 dec

Kliks per bezoek = koopkliks gedeeld door bezoeken (Umami-paginagetal). Alleen uitgerekend waar beide GEZIEN zijn.

| Plek | Bezoeken 14 d | Koopkliks koop-gumroad-pro 14 d | Kliks per bezoek | Bron |
|---|---|---|---|---|
| Hele site dortus.com | 507 bezoeken, 461 bezoekers, 593 weergaven | 6 | 6 / 507 = 0,012 | GEZIEN, scorebord-data.csv (som 14 dagen); kliks GEZIEN, scorebord.md git-geschiedenis, trechter: 8 dec hero 1, 11 dec boven 1, 12 dec hero 1, 14 dec hero 1, 17 dec hero 1, 18 dec hero 1 |
| free-kit (`/avatar/free-kit/`) | onbekend: zit in groep "Avatar" (56 voor heel /avatar/ samen, GEZIEN); de losse pagina wordt niet weggeschreven | plek `onder-download`: 0 van 10 tot en met 20 dec (GEZIEN, bronnen.csv, regels dortus-free-kit-top); 7 tot 9 dec onbekend (meting begon 10 dec). De lijstlink "Pro on Gumroad" lager op de pagina heeft geen `plek`: die kliks staan niet in de plek-tabel (zie meetgat 2) | onbekend (noemer onbekend) | zie links |
| docs (`/click-joints/docs/`) | onbekend: zit in groep "Click Joints" (108, GEZIEN, samen met /click-joints/, talen en gidsen) | plek `docs-gif`: 0 van 10 tot en met 20 dec (GEZIEN, bronnen.csv); plek `gids` (pagina docs): 0, want `gids` komt in geen enkele dag van de trechter voor (GEZIEN, scorebord.md geschiedenis) | onbekend (noemer onbekend) | zie links |
| click-joints (`/click-joints/` en onderpagina's) | 108 paginagetal (GEZIEN, scorebord-data.csv, groep Click Joints) | onbekend per pagina: de 5 kliks met plek `hero` kunnen van 10 pagina's komen (hero staat ook op home, avatar, ja-avatar, vroid-figure en click-joints-de/es/fr/id/pt, GEZIEN in dortus-site af86966). Plek `already-free`: 0 (GEZIEN, bronnen.csv); `compare`, `onder`, `quick-start`, `blender-landing`: 0, komen in geen trechterdag voor | onbekend; bovengrens 5 / 108 = 0,046 (GOK, alleen als alle hero-kliks van click-joints komen) | zie links |
| /yt (YouTube-adres) | 15 (GEZIEN, groep YouTube-adres) | plek `boven`: 1 op 11 dec (GEZIEN, trechter); `boven` staat alleen op /yt/ | 1 / 15 = 0,067 | GEZIEN |
| itch.io (Pro-pagina thijs-dortus.itch.io/click-joints-pro) | onbekend: itch toont bezoek alleen ingelogd | onbekend: itch-kliks naar Gumroad gaan buiten dortus.com om, dus geen Amami-event. Wat wel te zien is: doorverwijzingen itch naar dortus.com 3 (15, 18 en 20 dec, GEZIEN, verwijzer thijs-dortus.itch.io); utm itch-docs 1 bezoek (17 dec, GEZIEN, bronnen.md); verkopen Gumroad met utm_source itchio of itch-*: 0 (GEZIEN, bronnen.csv) | onbekend | zie links |

Ter vergelijking over dezelfde 14 dagen: verwijzer youtube.com 23 bezoeken, moguravr.com 18, bing.com 24 (GEZIEN, scorebord-data.csv).

Verkopen in het venster met utm van een van deze plekken: 0 (GEZIEN, scorebord.md "Herkomst Gumroad-verkopen": geen verkoop met utm dortus-free-kit, docs of itchio tussen 7 en 20 dec).

### Tegenstrijdigheid in de bronnen

Totaal koop-gumroad-pro is in beide bronnen 6, maar de dagen verschillen: de trechter (scorebord.md) zegt 8, 11, 12, 14, 17, 18 dec; bronnen.md zegt 10, 11, 12, 14, 17, 18 dec. Op 8 dec heeft bronnen.md nog geen meting; 10 dec staat in de trechter als "geen". Oorzaak onbekend (GOK: andere tijdzone of ander meetbereik in bronnen.py). Voor de nulmeting telt 6 in 14 dagen; per dag niet betrouwbaar.

## (b) Klikproef free-kit

Stand: kit.patch staat al live (dortus-site af86966, geplaatst.md "2026-12-21 12:33 NL"). Gecontroleerd met curl op dortus.com/avatar/free-kit/ om 11:33 UTC (12:33 NL): de 4 links hieronder staan precies zo in de live pagina (GEZIEN).

| # | Link op de pagina | Event | pagina / plek | utm_source | utm_medium | utm_campaign | utm_content | Gumroad-optie | curl -sIL |
|---|---|---|---|---|---|---|---|---|---|
| 1 | "Pro Personal for your own use ($19)" onder de download | koop-gumroad-pro | free-kit / onder-download | dortus-free-kit-top | conversie | gratis-kit-d | geen | 1mHrvgaPRTHFGYM4QWZSCA== = "Personal" | 200, 0 doorverwijzingen, eind-URL gelijk aan link, utm behouden |
| 2 | "Studio ($49)" onder de download | koop-gumroad-studio | free-kit / onder-download | dortus-free-kit-top | conversie | gratis-kit-d | studio | Lzd8uGgbNKd3Wcu8rV1RBQ== = "Studio (commercial licence, up to 5 people)" | 200, 0, gelijk, utm behouden |
| 3 | "Pro on Gumroad" in de lijst | koop-gumroad-pro | free-kit / GEEN plek | dortus-free-kit | free-kit | gratis-kit-d | geen | Personal | 200, 0, gelijk, utm behouden |
| 4 | "Studio on Gumroad" in de lijst | koop-gumroad-studio | free-kit / GEEN plek | dortus-free-kit | free-kit | gratis-kit-d | studio | Studio | 200, 0, gelijk, utm behouden |

Optienamen GEZIEN in de productdata van duinhouwer8.gumroad.com/l/click-joints-pro (curl, veld `options`). Of Gumroad de optie ook echt voorselecteert, toont curl niet (de pagina wordt met JavaScript opgebouwd): onbekend zonder browser.

### Wat het event afvuurt (gelezen in de live code)

- `https://analytics.amami.dev/script.js` (Umami-tracker, 4655 bytes, GEZIEN): luistert op elke klik naar het dichtstbijzijnde element met `data-umami-event`, stuurt de naam plus alle `data-umami-event-*` als eigenschappen (hier `pagina` en `plek`) naar `/api/send`. Bij een gewone link doet hij `preventDefault`, wacht op het verzoek en opent dan pas de link. Bij ctrl, shift, cmd, middelste knop of `target=_blank` gaat de link meteen en wordt het verzoek met `keepalive` gestuurd.
- Het event bewaart de URL met querystring (geen `data-exclude-search` op de scripttag, GEZIEN), dus `utm_content=hoofdchat-test` op de landings-URL is in Amami terug te vinden.
- `/utm-door.js` (GEZIEN): komt de bezoeker binnen met een utm_source, dan vervangt het script bij de klik utm_source, utm_medium en utm_campaign van elke Gumroad-link door die van de bezoeker en zet de eigen waarden van de link in utm_content (als die leeg is). utm_content van de bezoeker gaat NIET mee naar Gumroad.

## Meetgaten en wat nodig is

1. **Eén klik is één event: niet bewezen.** Zonder browser niet te zien. Nodig: in Chrome (alleen de hoofdchat) dortus.com/avatar/free-kit/?utm_source=hoofdchat-test&utm_content=hoofdchat-test openen, elk van de 4 links één keer gewoon klikken, in DevTools Network per klik precies één POST naar analytics.amami.dev/api/send zien met name koop-gumroad-pro of koop-gumroad-studio en de juiste pagina en plek; daarna in Amami (event-data, filter op URL met hoofdchat-test) 2 en 2 tellen. Ook nakijken op Gumroad dat Personal of Studio is voorgeselecteerd.
2. **(free-kit gedicht 12:38, nog niet live) Lijstlinks 3 en 4 hebben geen `plek`.** Hun kliks vallen buiten de plek-telling die scorebord en bronnen.py lezen. Ook 19 andere pagina's (gidsen, /click-joints/vroid/, ko/zh avatar) hebben koop-gumroad-pro zonder plek (GEZIEN, grep in dortus-site). Nodig: `data-umami-event-plek="lijst"` op links 3 en 4 (kleine wijziging, rol 2), of de meting ook per `pagina` laten lezen.
3. **Plek is niet uniek per pagina.** `hero` staat op 10 pagina's, `onder` op 11. Nodig: bronnen.py en scorebord_amami.py ook event-data met `propertyName=pagina` laten lezen (zelfde API-aanroep, andere eigenschap), zodat koopkliks per pagina zichtbaar worden.
4. **Bezoek per losse pagina wordt niet bewaard.** Free-kit en docs zitten in een groep. Nodig: `/avatar/free-kit` en `/click-joints/docs` als eigen regel in `PAGINAS` (scorebord_amami.py r24), dan vanaf morgen een eigen noemer. Terug in de tijd kan niet (Amami bewaart 7 dagen); de laatste 7 dagen kunnen nog één keer met de Amami-sleutel worden opgehaald. **Stand 12:50:** PAGINAS aangepast en scorebord.py haalt 15 tot en met 20 dec één keer opnieuw op zodra de hoofdchat het commit (zie Uitgevoerd, deel 2). 14 dec is niet meer te halen: de code kijkt 6 dagen terug (AMAMI_DAGEN = 6) en Amami bewaart 7; 14 dec blijft onbekend.
5. **Testkliks uitsluiten.** utm-door.js geeft utm_content=hoofdchat-test niet door aan Gumroad, en de scripts filteren events niet op URL. Een testklik telt dus nu mee in de kliks per plek. Nodig: testkliks per tijd en plek noteren en met de hand aftrekken, of de scripts laten filteren op URL met hoofdchat-test.
6. **itch is blind.** Geen bezoek, klik of verkoop per link. Nodig: ITCH_API_KEY als secret (alleen Thijs) of itch-dashboard via Chrome.
7. **Daguitlijning trechter tegen bronnen.md** verschilt (zie boven). Nodig: in bronnen.py nakijken welk tijdbereik per dag wordt gevraagd.
8. **(gedicht 12:50, nog niet gecommit) Studio-kliks niet per plek.** scorebord_amami.py en bronnen.py vroegen event-data alleen voor koop-gumroad-pro; links 2 en 4 vuren koop-gumroad-studio. Gevonden door de keurder. Verwant, nog open: utm-door.js zet de eigen utm van een link alleen in utm_content als die leeg is; Studio-links hebben al utm_content=studio, dus bij een bezoeker die met utm binnenkomt is op Gumroad niet te zien dat de Studio-koop van free-kit kwam.

## Uitgevoerd (ma 21 dec, 12:38 NL, rol 5, niet gecommit)

Gat 4 en gat 2 (alleen free-kit). Gat 4: free-kit en docs staan vóór /avatar en /click-joints, want pagina_van neemt de eerste passende regel. Gevolg vanaf de volgende meting: Avatar en Click Joints tellen zonder free-kit en docs (trendbreuk in de csv); voor oudere dagen tonen de nieuwe kolommen "?". Getest: ast ok, scorebord_herkomst_test.py 11 OK, scorebord_codes_test.py 5 OK, pagina_van droog: /avatar/free-kit/ naar free-kit, /click-joints/docs/?utm_source=x#first-figure naar docs, /click-joints/de/ naar Click Joints, /avatar/gids/x/ naar Avatar. Gat 2: na live zetten tellen de lijstlinks in de plek-telling als lijst-pro en lijst-studio; bronnen.py leest nu alleen 3 vaste plekken, de trechter in scorebord.md toont alle plekken.

```diff
diff --git a/organisatie/controle/scorebord_amami.py b/organisatie/controle/scorebord_amami.py
index e7dec7e164..4e265da356 100644
--- a/organisatie/controle/scorebord_amami.py
+++ b/organisatie/controle/scorebord_amami.py
@@ -20,8 +20,9 @@ AMAMI_START = "2026-11-16"  # Amami staat sinds 16 nov ±20:30 op dortus.com; ee
 AMAMI_PAUZE = 7
 # productpagina's op dortus.com; alles eronder telt bij dat product
 # Meter 5 dec: /avatar (de zet, live 4 dec 22:47) en /click-cuts apart, stonden onder overig.
+# Meter 21 dec: /avatar/free-kit en /click-joints/docs apart (meetgat 4); staan vóór /avatar en /click-joints, want de eerste passende regel telt.
 # Meter 8 dec: /tools/split (gratis knipper, trechter naar Split Pro, voorrang Verspreider) apart, stond onder overig.
-PAGINAS = {"/click-joints": "Click Joints", "/avatar": "Avatar", "/click-cuts": "Click Cuts", "/tools/split": "Knipper", "/ebb": "Ebb", "/rollwright": "Rollwright", "/bison-flex": "Bison & Flex", "/tt": "TikTok-adres", "/yt": "YouTube-adres"}
+PAGINAS = {"/avatar/free-kit": "free-kit", "/click-joints/docs": "docs", "/click-joints": "Click Joints", "/avatar": "Avatar", "/click-cuts": "Click Cuts", "/tools/split": "Knipper", "/ebb": "Ebb", "/rollwright": "Rollwright", "/bison-flex": "Bison & Flex", "/tt": "TikTok-adres", "/yt": "YouTube-adres"}
 
 
 # Bezoekcijfers dortus.com: (datum, product, maat, waarde); datum is de bezoekdag, niet de meetdag
diff --git a/avatar/free-kit/index.html b/avatar/free-kit/index.html
index 187ea13..717aa78 100644
--- a/avatar/free-kit/index.html
+++ b/avatar/free-kit/index.html
@@ -85,8 +85,8 @@
         <h2>Make a figure like this of your own character</h2>
         <ul class="joints">
           <li><strong>Free:</strong> Click Joints for Blender places ball and pin joints one at a time, with the bend range in degrees. <a href="https://extensions.blender.org/add-ons/click-joints/?utm_source=dortus-free-kit" data-umami-event="naar-gratis" data-umami-event-pagina="free-kit">Get it on Blender Extensions</a></li>
-          <li><strong>Pro Personal ($19):</strong> make your own figures for personal use. Figure from rig placed nine joints on this sample. Results vary by model. <a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=dortus-free-kit&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d&amp;option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="free-kit">Pro on Gumroad</a></li>
-          <li><strong>Studio ($49):</strong> the same download with a commercial licence: sell the figures, prints and STLs you make, also on commission. <a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&amp;utm_source=dortus-free-kit&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d&amp;utm_content=studio" data-umami-event="koop-gumroad-studio" data-umami-event-pagina="free-kit">Studio on Gumroad</a></li>
+          <li><strong>Pro Personal ($19):</strong> make your own figures for personal use. Figure from rig placed nine joints on this sample. Results vary by model. <a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=dortus-free-kit&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d&amp;option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="free-kit" data-umami-event-plek="lijst-pro">Pro on Gumroad</a></li>
+          <li><strong>Studio ($49):</strong> the same download with a commercial licence: sell the figures, prints and STLs you make, also on commission. <a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&amp;utm_source=dortus-free-kit&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d&amp;utm_content=studio" data-umami-event="koop-gumroad-studio" data-umami-event-pagina="free-kit" data-umami-event-plek="lijst-studio">Studio on Gumroad</a></li>
         </ul>
         <p class="honest">No Blender? Want a figure like this of your own VRoid avatar? <a href="/avatar/" data-umami-event="naar-avatar" data-umami-event-pagina="free-kit" data-umami-event-plek="tekst">How it works</a>.</p>
       </div>
```

## Uitgevoerd, deel 2 (ma 21 dec, 12:44 NL, rol 5, niet gecommit): keuring-moet 1 en 2

**Moet 1, meetgat 8 (Studio per plek).** Keuze per script, zo dat de bestaande uitvoer het minst breekt:
- scorebord_amami.py (trechter in scorebord.md, alleen md, geen csv): Pro en Studio in dezelfde cel; een Studio-plek krijgt `studio:` ervoor (bijv. `onder-download 1, studio:onder-download 1`). Geen nieuwe kolom; kop en uitleg zeggen het.
- bronnen.py (csv-reeks "kliks naar Gumroad" per bron): Pro en Studio samen opgeteld. De bron (utm_source) is voor de Pro- en Studio-link gelijk, dus samen is de juiste maat per bron; Studio was tot 21 dec op alle dagen 0 (GEZIEN, bronnen.csv knop:koop-gumroad-studio), dus geen breuk in de reeks. De bronregel in de csv noemt welke events gelezen zijn.
- Nieuw: `KOOP_EVENTS` en `plek_rijen()` in scorebord_amami.py, door bronnen.py hergebruikt.

**Moet 2, ophalen 14 tot en met 20 dec.** Antwoord: met de oude code NEE, met deze wijziging JA voor 15 tot en met 20 dec, zodra hij op main staat.
- Waarom nee: scorebord.py slaat een dag over die al in de csv staat (totaal plus verwijzer); 15 tot en met 20 dec staan er al, dus de nieuwe PAGINAS-regels zouden pas vanaf de volgende dag gelden. bronnen.yml haalt helemaal geen paginabezoek.
- Wat ik heb toegevoegd: `met_alle_paginas()` (scorebord_amami.py) en één regel in scorebord.py: een dag zonder `free-kit`-regel telt als niet gemeten en wordt één keer opnieuw gehaald, binnen het venster van 6 dagen. Daarna staat de regel er en gebeurt het niet meer. Een opnieuw gehaalde dag vervangt al zijn dortus.com-regels (totaal, pagina's, verwijzers) door de verse cijfers van Amami; kleine verschillen met de oude cijfers zijn mogelijk.
- Geen opdrachtbestand gestart: de workflow draait op main, en daar staat deze code nog niet. Een run nu zou niets ophalen. Een push die `organisatie/controle/scorebord*.py` raakt start scorebord.yml vanzelf (klok.py, `--paden`), dus de commit van de hoofdchat is genoeg.
- **Wie en wanneer:** de hoofdchat commit vandaag vóór 24:00 NL (scorebord_amami.py, scorebord.py, scorebord_herkomst_test.py, bronnen.py). Na middernacht valt 15 dec buiten het venster. Daarna: `python3 organisatie/controle/actions.py scorebord.yml` voor de uitslag, en de getallen staan in scorebord-data.csv als product `free-kit` en `docs`. 14 dec blijft onbekend.

**Getest:** scorebord_herkomst_test.py 14 tests OK (3 nieuw: Studio per plek en de tabel, eigen PAGINAS-regels, dag zonder free-kit opnieuw), scorebord_codes_test.py OK, import bronnen OK. Droge run met nep-Amami: bronnen.py geeft dortus-free-kit-top 3 bij Pro 1 plus Studio 2; trechter geeft `onder-download 1, studio:onder-download 1`. Regeleinden gelijk aan HEAD (bronnen.py CRLF, de rest LF).

```diff
diff --git a/meters/bronnen.py b/meters/bronnen.py
index a3e0b76457..52b5edd1f9 100644
--- a/meters/bronnen.py
+++ b/meters/bronnen.py
@@ -2,7 +2,7 @@
 
 Per utm_source: bezoek op dortus.com (Amami, bezoeken met die utm_source) en betaalde verkopen op Gumroad
 (Gumroad /v2/sales: vers uit de API als GUMROAD_ACCESS_TOKEN er is, anders uit organisatie/meten/verkopen.csv
-die scorebord.py schrijft). Per knop op dortus.com: kliks (Amami-events), en koop-gumroad-pro ook per plek.
+die scorebord.py schrijft). Per knop op dortus.com: kliks (Amami-events), en koop-gumroad-pro en -studio samen ook per plek.
 Plus Superhive-verkopen uit organisatie/meten/verkopen-superhive.csv (met de hand).
 Schrijft meters/bronnen.md en meters/bronnen.csv (datum, bron, maat, waarde, label).
 
@@ -170,16 +170,18 @@ def amami_dagen(rijen, noten):
                 rijen[(d, "knop:" + k, "kliks")] = (n, "GEZIEN, Amami event")
         else:
             noten.append(f"Kliks per knop {d}: Amami niet leesbaar.")
-        p = lijst(amami.amami_get(f"/websites/{site}/event-data/values",
-                                  dict(bereik, eventName="koop-gumroad-pro", event="koop-gumroad-pro", propertyName="plek"), sleutel))
-        if isinstance(p, list):
-            plek = {}
-            for x in p:
-                if isinstance(x, dict):
-                    w = str(x.get("value") or x.get("x") or "")
-                    plek[w] = plek.get(w, 0) + int(amami.getal_uit(x.get("total", x.get("y"))) or 0)
+        # Meter 21 dec (meetgat 8): Pro en Studio samen per plek; de bron (utm_source) is voor beide links gelijk
+        plek, gelezen = {}, []
+        for ev in amami.KOOP_EVENTS:
+            p = lijst(amami.amami_get(f"/websites/{site}/event-data/values",
+                                      dict(bereik, eventName=ev, event=ev, propertyName="plek"), sleutel))
+            if isinstance(p, list):
+                gelezen.append(ev)
+                for w, n in amami.plek_rijen(p):
+                    plek[w] = plek.get(w, 0) + n
+        if gelezen:
             for w, b in PLEKKEN.items():
-                rijen[(d, b, "kliks naar Gumroad")] = (plek.get(w, 0), f"GEZIEN, Amami event koop-gumroad-pro, plek {w}")
+                rijen[(d, b, "kliks naar Gumroad")] = (plek.get(w, 0), f"GEZIEN, Amami event {' en '.join(gelezen)}, plek {w}")
     return True
 
 
@@ -306,7 +308,7 @@ def maak_md(alles, noten, gemeten):
     for k in extra:
         v = som(alles, 'knop:' + k, 'kliks', vandaag)
         r.append(f"| {k} | ander event | ? | {cel(som(alles, 'knop:' + k, 'kliks'))} | {cel(0 if v is None and gelezen else v)} |")
-    r += ["", "Kliks op koop-gumroad-pro per plek (oude bronnen van 10 dec):", "", "| Plek | Bron | Kliks |", "|---|---|---|"]
+    r += ["", "Kliks op koop-gumroad-pro en koop-gumroad-studio samen per plek (oude bronnen van 10 dec; Studio telt mee sinds 21 dec, was tot dan 0):", "", "| Plek | Bron | Kliks |", "|---|---|---|"]
     for w, b in PLEKKEN.items():
         r.append(f"| {w} | {b} | {cel(som(alles, b, 'kliks naar Gumroad'))} |")
     r += ["", "## Per dag", "", "| Dag | Bron of knop | Maat | Waarde |", "|---|---|---|---|"]
diff --git a/organisatie/controle/scorebord.py b/organisatie/controle/scorebord.py
index 43a6062553..4304667821 100644
--- a/organisatie/controle/scorebord.py
+++ b/organisatie/controle/scorebord.py
@@ -386,6 +386,9 @@ def main():
     met_verw = {r["datum"] for r in geschiedenis if r["platform"] == "dortus.com" and str(r["product"]).startswith("verwijzer ")}
     totaal_al = {r["datum"] for r in geschiedenis if r["platform"] == "dortus.com" and r["product"] == "dortus.com"}
     al = totaal_al & met_verw
+    # Meter 21 dec (meetgat 4): free-kit en docs staan sinds 21 dec apart in PAGINAS; een dag zonder free-kit-regel
+    # één keer opnieuw halen, zolang Amami hem nog heeft (dortus_bezoek kijkt AMAMI_DAGEN terug). Daarna staat de regel er.
+    al = amami.met_alle_paginas(al, geschiedenis)
     try:
         amami.dortus_bezoek(al, haal, NOTEN, zonder_verw=totaal_al - met_verw)
         amami.dortus_detail(haal, NOTEN)
diff --git a/organisatie/controle/scorebord_amami.py b/organisatie/controle/scorebord_amami.py
index 4e265da356..3d97e808d3 100644
--- a/organisatie/controle/scorebord_amami.py
+++ b/organisatie/controle/scorebord_amami.py
@@ -75,6 +75,13 @@ def pagina_van(pad):
     return "overig"
 
 
+def met_alle_paginas(al, geschiedenis, nieuw="free-kit"):
+    """Gemeten dagen min de dagen zonder regel voor de nieuwste PAGINAS-groep: die worden opnieuw gehaald."""
+    met = {r["datum"] for r in geschiedenis
+           if r["platform"] == "dortus.com" and r["product"] == nieuw and r["maat"] == "pagina"}
+    return {d for d in al if d in met}
+
+
 def verwijzer_van(x):
     """Umami-referrer (domein of adres) naar een korte host, zonder pad of query. Leeg is direct."""
     x = (x or "").strip().lower()
@@ -278,6 +285,7 @@ def detail_tabel():
 # en de kliks op koop-gumroad-pro per plek (event-data, eigenschap plek). Amami bewaart 7 dagen.
 TRECHTER = {}  # (dag, "utm"|"plek") -> [(waarde, aantal)]
 TRECHTER_START = "2026-12-01"
+KOOP_EVENTS = {"koop-gumroad-pro": "", "koop-gumroad-studio": "studio:"}  # event -> voorvoegsel in de plek-cel
 
 
 def utm_uit_query(q):
@@ -315,26 +323,37 @@ def dortus_trechter(haal, noten):
             TRECHTER[(naam, "utm")] = sorted(tel.items(), key=lambda t: -t[1])
         else:
             noten.append(f"dortus.com: utm per dag ({naam}) niet leesbaar.")
-        r = amami_get(f"/websites/{site}/event-data/values",
-                      dict(bereik, eventName="koop-gumroad-pro", event="koop-gumroad-pro", propertyName="plek"), sleutel)
-        rijen = r.get("data", []) if isinstance(r, dict) else r
-        if isinstance(rijen, list):
-            TRECHTER[(naam, "plek")] = [(str(x.get("value") or x.get("x") or "onbekend"),
-                                        int(getal_uit(x.get("total", x.get("y"))) or 0))
-                                       for x in rijen if isinstance(x, dict)]
-        else:
-            noten.append(f"dortus.com: kliks per plek ({naam}) niet leesbaar.")
+        # Meter 21 dec (meetgat 8): ook koop-gumroad-studio per plek, in dezelfde cel met "studio:" ervoor
+        plek, gelezen = [], False
+        for ev in KOOP_EVENTS:
+            r = amami_get(f"/websites/{site}/event-data/values",
+                          dict(bereik, eventName=ev, event=ev, propertyName="plek"), sleutel)
+            rijen = r.get("data", []) if isinstance(r, dict) else r
+            if isinstance(rijen, list):
+                gelezen = True
+                plek += plek_rijen(rijen, KOOP_EVENTS[ev])
+            else:
+                noten.append(f"dortus.com: kliks {ev} per plek ({naam}) niet leesbaar.")
+        if gelezen:
+            TRECHTER[(naam, "plek")] = plek
         dag += dt.timedelta(days=1)
 
 
+def plek_rijen(rijen, voor=""):
+    """Umami event-data/values naar [(plek, kliks)]; voor = "studio:" voor koop-gumroad-studio."""
+    return [(voor + str(x.get("value") or x.get("x") or "onbekend"), int(getal_uit(x.get("total", x.get("y"))) or 0))
+            for x in rijen if isinstance(x, dict)]
+
+
 def trechter_tabel():
     if not TRECHTER:
         return []
     dagen = list(dict.fromkeys(k[0] for k in TRECHTER))
-    regels = ["", "## Trechter per bron op dortus.com (Amami: bezoeken per utm_source, kliks op koop-gumroad-pro per plek)", "",
+    regels = ["", "## Trechter per bron op dortus.com (Amami: bezoeken per utm_source, kliks op koop-gumroad-pro en -studio per plek)", "",
               "Bezoeken per utm_source uit Umami-metrics type query (alleen paginabezoeken met een querystring; "
-              "\"zonder utm\" is een querystring zonder utm_source). Kliks per plek uit event-data, eigenschap plek.", "",
-              "| Dag | Bezoeken per utm_source | Kliks koop-gumroad-pro per plek |", "|---|---|---|"]
+              "\"zonder utm\" is een querystring zonder utm_source). Kliks per plek uit event-data, eigenschap plek; "
+              "\"studio:\" ervoor is een klik op koop-gumroad-studio (sinds 21 dec), anders koop-gumroad-pro.", "",
+              "| Dag | Bezoeken per utm_source | Kliks koop-gumroad-pro en -studio per plek |", "|---|---|---|"]
     for d in dagen:
         cel = [", ".join(f"{x} {n}" for x, n in TRECHTER.get((d, s), [])) or ("niet leesbaar" if (d, s) not in TRECHTER else "geen")
                for s in ("utm", "plek")]
diff --git a/organisatie/controle/scorebord_herkomst_test.py b/organisatie/controle/scorebord_herkomst_test.py
index 3279b26394..76b4b6ec48 100644
--- a/organisatie/controle/scorebord_herkomst_test.py
+++ b/organisatie/controle/scorebord_herkomst_test.py
@@ -100,5 +100,32 @@ class Verwijzer(unittest.TestCase):
         self.assertEqual(a.verwijzer_tabel([]), [])
 
 
+
+class KoopPerPlek(unittest.TestCase):  # Meter 21 dec: meetgat 8 en 4
+    def test_studio_per_plek(self):
+        import scorebord_amami as a
+        self.assertEqual(set(a.KOOP_EVENTS), {"koop-gumroad-pro", "koop-gumroad-studio"})
+        self.assertEqual(a.plek_rijen([{"value": "onder-download", "total": 2}, {"x": "hero", "y": {"value": 1}}, "rommel"]),
+                         [("onder-download", 2), ("hero", 1)])
+        self.assertEqual(a.plek_rijen([{"value": "lijst-studio", "total": 1}], "studio:"), [("studio:lijst-studio", 1)])
+        a.TRECHTER.clear()
+        a.TRECHTER[("2026-12-21", "plek")] = [("hero", 1), ("studio:onder-download", 1)]
+        self.assertIn("| 2026-12-21 | niet leesbaar | hero 1, studio:onder-download 1 |", "\n".join(a.trechter_tabel()))
+        a.TRECHTER.clear()
+
+    def test_paginas_eigen_regel(self):
+        import scorebord_amami as a
+        self.assertEqual(a.pagina_van("/avatar/free-kit/"), "free-kit")
+        self.assertEqual(a.pagina_van("/click-joints/docs/?utm_source=x#first-figure"), "docs")
+        self.assertEqual(a.pagina_van("/click-joints/de/"), "Click Joints")
+        self.assertEqual(a.pagina_van("/avatar/gids/x/"), "Avatar")
+
+    def test_dag_zonder_free_kit_opnieuw(self):
+        import scorebord_amami as a
+        g = [{"datum": "2026-12-19", "platform": "dortus.com", "product": "Avatar", "maat": "pagina"},
+             {"datum": "2026-12-20", "platform": "dortus.com", "product": "free-kit", "maat": "pagina"}]
+        self.assertEqual(a.met_alle_paginas({"2026-12-19", "2026-12-20"}, g), {"2026-12-20"})
+
+
 if __name__ == "__main__":
     unittest.main()
```
