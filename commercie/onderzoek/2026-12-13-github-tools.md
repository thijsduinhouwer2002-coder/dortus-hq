# GitHub-tools die Click Joints kunnen helpen (13 dec 2026)

Onderzoek voor de hoofdchat. Alleen gelezen: GitHub-zoek-API en README's met curl, niets geïnstalleerd of gedraaid.
Sterren, laatste push en licentie komen uit de GitHub-API van 13 dec 2026 (GEZIEN). "Laatste push" is de laatste
push naar de repo, bijna altijd gelijk aan de laatste commit. Wat niet in de README stond, staat er als GOK bij.

Twee dingen uit onze eigen stand die de keuze sturen:
- Thijs besliste 12 dec: geen video's maken of plaatsen tot er een echte print is (`commercie/filmpjes/recept/RECEPT.md`).
  Videotools zijn dus voor later; deze week telt outreach en de winkels.
- Inplannen en statistieken van TikTok en YouTube doen we al met Metricool. Een eigen planner is dubbel werk.

## Top 3 voor deze week

1. **Mails per dag omhoog met crawl4ai plus de officiële YouTube Data API.** Met de YouTube-client zoeken we kanalen
   die al figuren printen (zoektermen als "VRoid 3D print", "BJD print", "print my vtuber"), en lezen de link naar hun
   eigen site uit de kanaalbeschrijving. crawl4ai leest die eigen site en haalt met de ingebouwde `RegexExtractionStrategy`
   een openbaar contactadres eruit. Zo gaat het zoeken van 15 tot 20 adressen per dag van handwerk naar een lijst om te
   keuren. Meter: mails per dag, daarna verkopen per utm-link. Werk: ongeveer een halve dag voor een eerste script.
2. **Verkopen per product exact meten met gumroad-mcp.** Alleen-lezen MCP-server voor de Gumroad-API die alle pagina's
   van de sales afloopt en alleen het domein van de koper toont, geen mailadres. Past bij "cijfers exact" en bij de
   openbare repo. Meter: verkopen per product, sneller in `meters/stand.md`. Werk: een uur, plus de code eerst zelf lezen
   (1 ster, jong project).
3. **Schone beelden van de printdelen met f3d.** Snelle 3D-viewer (BSD, 5187 sterren) die STL, OBJ en glTF opent en met
   `--output` een plaatje opslaat. Daarmee maken we in batch nette beelden van de onderdelen die Click Joints uitspuugt,
   voor de winkels, de docs en de gratis versie ("dit krijg je"). Eerlijk en zonder print te beweren: het label Render
   blijft. Meter: kliks van winkelpagina naar kopen. Werk: een paar uur.

## 1. TikTok en YouTube Shorts (voor later, zodra er een echte print is)

| Repo | Sterren | Laatste push | Licentie |
|---|---|---|---|
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 27480 | 2026-11-25 | MIT |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | 26766 | 2026-11-21 | BSD-2-Clause |
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | 6417 | 2026-12-13 | Unlicense |
| [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) | 5796 | 2026-12-01 | Apache-2.0 |
| [Draggypy/raw-to-reel](https://github.com/Draggypy/raw-to-reel) | 2 | 2026-10-04 | MIT |

- **faster-whisper of whisperX**: spraak naar tekst met tijd per woord, lokaal en gratis. Daarmee maken we woord voor
  woord ondertitels onder een voice-over, de stijl van virale shorts. whisperX lijnt woorden nauwkeuriger uit (README:
  "word-level timestamps", forced alignment). Werk: klein, onze `monteer.py` doet de montage al met ffmpeg.
- **auto-editor**: knipt stiltes weg uit een opname, en met `--edit motion` ook stukken waar niets beweegt. Handig voor
  schermopnames van Blender: alleen de klikken en het resultaat blijven over. Werk: een commando per opname.
- **Kokoro-FastAPI**: Kokoro (onze gekozen stem, besluit 8 dec) als lokale dienst met een OpenAI-achtige API. De
  hoofdrepo hexgrad/kokoro had zijn laatste push op 2025-08-06; deze wrapper wordt wel onderhouden. Werk: een uur,
  Docker nodig (GOK of dat op de HP draait).
- **raw-to-reel**: voorbeeld dat het bovenstaande al samenvoegt: faster-whisper, stiltes en stopwoorden eruit, `.ass`
  ondertitels, inbranden met ffmpeg, verticaal of liggend. 2 sterren, dus als leesvoorbeeld, niet als fundament.
- Meter: weergaven en kliks per video (utm per video), daarna verkopen.

Bewust overgeslagen:
- MoneyPrinterTurbo (149037 sterren, MIT): maakt video's uit stockbeelden van Pexels en Pixabay plus AI-tekst. Dat past
  niet bij "geen AI-beelden" en niet bij een productvideo van ons eigen ding.
- davidteather/TikTok-Api, drawrowfly/tiktok-scraper, wkaisertexas/tiktok-uploader en haziq-exe/TikTokAutoUploader:
  onofficiële TikTok-API of uploaden met browsercookies. Dat gaat tegen de regels van TikTok in.
- Remotion (79285 sterren): eigen licentie, bedrijven hebben in sommige gevallen een betaalde licentie nodig (README).
- Postiz (43705 sterren, AGPL-3.0, TikTok en YouTube) en TryPost (1671 sterren, AGPL-3.0, MCP-server): goede gratis
  planners als we zelf hosten, maar Metricool doet dit al. Alleen bekijken als Metricool tekortschiet.
- Trends en hashtags: geen nette open-source tool gevonden; de bruikbare repo's scrapen TikTok. Gebruik de TikTok
  Creative Center-pagina met de hand.

Statistieken van ons eigen YouTube-kanaal: de officiële client (zie hieronder) kan ook de YouTube Analytics API lezen.
Metricool geeft dit al; alleen nodig als we per video dieper willen (GOK of Metricool dat per video laat zien).

## 2. Outreach: makers vinden die al printen

| Repo | Sterren | Laatste push | Licentie |
|---|---|---|---|
| [googleapis/google-api-python-client](https://github.com/googleapis/google-api-python-client) | 8996 | 2026-12-12 | Apache-2.0 |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 88945 | 2026-11-30 | Apache-2.0 |
| [scrapy/scrapy](https://github.com/scrapy/scrapy) | 65881 | 2026-12-03 | BSD-3-Clause |
| [wuhutakeoffyoo/booth-cli](https://github.com/wuhutakeoffyoo/booth-cli) | 6 | 2026-10-09 | MIT |

- **google-api-python-client** met de YouTube Data API: officieel en gratis binnen het dagquotum (GOK: 10000 eenheden
  per dag, een zoekopdracht kost er 100, dus rond 100 zoekopdrachten per dag). Zoekt video's en kanalen op trefwoord en
  geeft kanaalbeschrijving en links. Het mailadres achter de knop "e-mailadres bekijken" zit achter een captcha: dat
  laten we met rust. Werk: halve dag, plus een API-sleutel in Google Cloud (gratis, staat bij Thijs).
- **crawl4ai**: leest een website en zet hem om naar tekst; draait lokaal met `pip install` of in Docker, zonder hun
  betaalde cloud (README). Met `RegexExtractionStrategy` haal je mailadressen en links naar BOOTH, Etsy of Ko-fi van de
  eigen site van een maker. Alleen openbare pagina's, nooit achter een login. Werk: een paar uur.
- **scrapy**: het klassieke alternatief, zwaarder om op te zetten; alleen kiezen als we honderden sites per dag doen.
  Bij 15 tot 20 mails per dag is crawl4ai genoeg.
- **booth-cli**: zoekt op BOOTH (VRChat- en dojinmarkt) en geeft JSON met producten en winkels, zonder AI-sleutel
  (README, Chinees). Daarmee vind je BOOTH-makers die VRoid-figuren of 3D-printbare modellen verkopen. Jong en klein
  project: eerst de code lezen en rustig aan doen met het aantal verzoeken.
- Meter: mails per dag (doel 15 tot 20) en antwoorden; daarna verkopen per affiliate-link.

Bewust overgeslagen:
- MakerWorld en Printables: er is geen officiële openbare API. kloshi-io/makerworld-api-reverse (4 sterren, Apache-2.0)
  is nagebouwd en zegt zelf dat je de regels van MakerWorld moet volgen; de printables-scrapers zijn oud of zonder
  licentie. Hier blijft het zoeken met de hand.
- reacherhq/check-if-email-exists (10618 sterren, MIT): controleert adressen via SMTP, maar heeft open poort 25 nodig en
  voor meer dan kleine aantallen betaalde proxy's (README). Bij 20 persoonlijke mails per dag niet nodig.
- theHarvester (18638 sterren, GPL-2.0): OSINT op een heel domein. Te grof voor een maker met een eigen site.

## 3. Winkels en vindbaarheid

| Repo | Sterren | Laatste push | Licentie |
|---|---|---|---|
| [stcmain/gumroad-mcp](https://github.com/stcmain/gumroad-mcp) | 1 | 2026-08-01 | MIT |
| [antiwork/gumroad](https://github.com/antiwork/gumroad) | 10297 | 2026-12-13 | MIT |
| [moiz-za/etsy-seller-seo-system](https://github.com/moiz-za/etsy-seller-seo-system) | 61 | 2026-10-23 | MIT |

- **gumroad-mcp**: drie alleen-lezen tools: `list_products`, `sales` (alle pagina's, waarschuwt als het niet compleet is)
  en `revenue_summary` (bruto en netto na terugbetalingen). Toont van de koper alleen het domein. De sleutel komt uit
  een omgevingsvariabele (staat bij Thijs). Meter: verkopen per product, dagelijks exact in `meters/stand.md`. Werk: een uur.
- **antiwork/gumroad**: Gumroad zelf is open source. In de code staat hoe Discover zoekt en rangschikt op tags en
  categorie (GOK: niet zelf in de code gezien). Een uur lezen kan ons zeggen welke tags en velden op Gumroad tellen.
  Meter: vindbaarheid op Gumroad Discover, kliks.
- **etsy-seller-seo-system**: methode om titels en 13 tags te kiezen op basis van echte zoeksuggesties en de top 10
  concurrenten, als prompt voor een AI-chat. Wij staan niet op Etsy, maar de werkwijze (eerst kijken wat kopers typen)
  is over te zetten naar Gumroad, itch en BOOTH (GOK hoe goed dat werkt buiten Etsy).

Niet gevonden: een onderhouden open-source tool die sales van Gumroad, Superhive, itch en BOOTH samen bijhoudt. Een
eigen klein script per winkel blijft de weg; gumroad-mcp is het startpunt voor Gumroad.

## 4. Blender: productbeelden en draaiende figuren in batch

| Repo | Sterren | Laatste push | Licentie |
|---|---|---|---|
| [f3d-app/f3d](https://github.com/f3d-app/f3d) | 5187 | 2026-12-12 | BSD-3-Clause |
| [wolsrisibde1985/framelark-render](https://github.com/wolsrisibde1985/framelark-render) | 112 | 2026-12-12 | GPL-3.0 |
| [DLR-RM/BlenderProc](https://github.com/DLR-RM/BlenderProc) | 3853 | 2026-01-20 | GPL-3.0 |
| [mono2025/blender-batch-tools](https://github.com/mono2025/blender-batch-tools) | 0 | 2026-11-24 | MIT |

- **f3d**: opent STL, OBJ, glTF, FBX en meer en slaat met `--output=bestand.png` een plaatje op. Snel genoeg om van
  elke set printdelen een overzichtsbeeld te maken, zonder Blender te starten. Werk: een paar uur voor een batch.
- **framelark-render**: Blender-add-on (4.2 of nieuwer) met een renderwachtrij: alle camera's, scènes en view layers
  in één keer, met uitvoerpresets. Handig voor een set winkelbeelden per figuur (voor, zij, achter, detail van het
  gewricht). Werk: een uur. Het is een add-on in Blender, dus GPL is geen probleem voor gebruik.
- **BlenderProc**: zware pijplijn voor fotorealistische renders met willekeurige camera's en licht, gemaakt voor
  trainingsdata. Te groot voor ons; alleen interessant voor het idee van camerabanen rond een figuur.
- **blender-batch-tools**: twee korte scripts, een draaiende turntable-render van elk gekozen object en batch-export
  naar STL. Eén commit, 0 sterren: als voorbeeld om te lezen, de code schrijven we liever zelf in ons bpy-script.
- Meter: kliks van winkelpagina naar kopen; ook een "Load sample character"-demo in de gratis versie kan zo'n
  turntable tonen.

Overgeslagen: yuki-koyama/blender-cli-rendering (laatste push 2023-11-29, niet meer onderhouden) en ChestMimic/
blender-automatic-turntable (2017).

- 13 dec 20:45 hoofdchat, steekproef gumroad-mcp: server.py (7495 bytes) zelf gelezen via curl. Alleen GET naar https://api.gumroad.com/v2 met urllib, token uit GUMROAD_ACCESS_TOKEN, geen andere hosts, geen subprocess of eval; enige afhankelijkheid mcp (GEZIEN). Veilig om te gebruiken, maar vraagt een Gumroad-toegangssleutel: aanmaken alleen na een ja van Thijs. Tot dan lezen we verkopen in Chrome.
