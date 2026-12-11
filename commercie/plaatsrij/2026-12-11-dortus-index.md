STATUS: KLAAR VOOR KEURING (vindbaarheids-agent, vr 11 dec 2026)

# dortus.com in Google: sitemap, interne links, links van buiten, ontdubbelen

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Aanleiding: Search Console (GEZIEN door de hoofdchat, 11 dec): 0 vertoningen op 3D-print-zoekwoorden in 3 maanden; /avatar/ en /click-joints/ "Gevonden, momenteel niet geïndexeerd"; /click-joints/docs/ "URL is onbekend bij Google". Indexering is voor alle drie aangevraagd.

## 1. Sitemap (GEZIEN met curl, https://dortus.com/sitemap.xml, 200, application/xml)
- Alle 19 Click Joints- en avatarpagina's staan er al in, elk met lastmod: /click-joints/, /click-joints/docs/ (sinds 8 dec, site-commit 69e51f6), 6 gidsen onder /click-joints/gids/, /avatar/, /avatar/free-kit/, 6 gidsen onder /avatar/gids/, /ja/avatar/, /ja/avatar/free-kit/, /ja/avatar/gids/vroid-figure-3d-print/. Er is geen /ja/click-joints/.
- Elk bestand in de site staat in de sitemap, op juridische pagina's, bedankpagina's en een paar oude Confluence-pagina's na. Geen sitemapregel zonder bestand.
- robots.txt: `Allow: /` en `Sitemap: https://dortus.com/sitemap.xml`. Niets geblokkeerd.
- **Wat er dus waarschijnlijk mis is (GOK):** Google heeft de sitemap sinds 8 dec niet opnieuw gelezen, of de sitemap is nooit in Search Console ingediend. Google gebruikt geen IndexNow en de oude sitemap-ping van Google bestaat sinds 2023 niet meer, dus alleen Search Console helpt hier.
- Wijziging (site): lastmod naar 2026-12-11 voor /, /click-joints/, /click-joints/docs/ en /avatar/, want die zijn vandaag inhoudelijk veranderd. Bij de push stuurt de workflow `indexnow.yml` alle URL's naar Bing en de andere IndexNow-zoekmachines.

## 2. Homepage en interne links
- De homepage gaat al helemaal over Click Joints: title, h1, prijzen en vragen. Geen Confluence- of Jira-tool op de homepage (GEZIEN, `grep -i confluence index.html` geeft 0).
- Wel: /click-joints/ stond alleen onderaan (laatste alinea en voettekst), /avatar/ alleen achter het heldenbeeld zonder tekstlink.
- Interne links per pagina geteld (andere pagina's die linken, GEZIEN in de site-repo): /click-joints/ 23, /avatar/ 11, /click-joints/docs/ 4. Drie gidsen waren bijna wees: make-model-poseable-3d-print 0 links van buiten de gidsen, mixamo-character-3d-print 1, print-in-place-joints 1.

Wijzigingen (site):
| Pagina | Wat |
|---|---|
| homepage, menu bovenaan | twee nieuwe eerste items: `Click Joints` (/click-joints/) en `VRoid avatars` (/avatar/), met umami-gebeurtenis naar-click-joints en naar-avatar |
| homepage, voettekst | nieuwe regel `Guides:` met 6 gidsen: VRoid to 3D print, VRChat avatar to 3D print, Mixamo character to 3D print, Make a model poseable, Ball joints in Blender, Print-in-place joints |
| /click-joints/, alinea met gidsen | nieuwe zin: `More guides: How to make a 3D model poseable, Mixamo character to 3D printed figure, when print-in-place joints work, and VRoid avatar to 3D print.` (elk een link) |
| /click-joints/docs/, sectie from-rig | achter de bestaande VRoid-link: `Mixamo step by step: Mixamo character to 3D printed figure.` (link) |

Het menu is getest op 920 en 1280 px breed (Edge headless): past op één regel. Onder 900 px is het menu verborgen, zoals het al was.

## 3. Links van buiten (GEZIEN met curl, 11 dec)
| Plek | Linkt nu naar | Ontbreekt |
|---|---|---|
| Superhive Pro | alleen https://dortus.com (profiel van de maker, nofollow), niets in de tekst | link naar /click-joints/docs/ |
| Gumroad Pro | niets (alleen mailadres) | link naar /click-joints/docs/ |
| Gumroad gratis VRoid-figuur | /avatar/ met utm | niets |
| itch Pro | niets (alleen mailadres) | link naar /click-joints/docs/ |
| itch gratis | /click-joints/#fit-test | niets |
| BOOTH Pro 9296907 | niets (alleen mailadres) | link naar /ja/avatar/ |
| BOOTH gratis 9296940 | /click-joints/#fit-test | niets |
| BOOTH kit 9318023 | /avatar/ met utm | niets |
| extensions.blender.org | website-veld https://dortus.com/click-joints/ | niets |
| GitHub README click-joints | /click-joints/#fit-test | link naar /click-joints/docs/ (kan) |
| Printables 1944474 | /avatar/ met utm (via api.printables.com) | niets |
| Cults3D | niet te meten: curl krijgt 403 | onbekend |

De drie Pro-pagina's buiten BOOTH linken nergens naar onze site. Dat is de grootste gat, en het zijn juist de pagina's met de meeste bezoekers.

### Voor de hoofdchat: plakken (één regel per winkel, onderaan de beschrijving, boven het blok over steun of mail)
Superhive (Pro):
```
New to Blender? Step-by-step beginner guide and every setting explained: https://dortus.com/click-joints/docs/?utm_source=superhive-docs&utm_medium=winkel
```
Gumroad (click-joints-pro):
```
New to Blender? Step-by-step beginner guide and every setting explained: https://dortus.com/click-joints/docs/?utm_source=gumroad-docs&utm_medium=winkel
```
itch (click-joints-pro):
```
New to Blender? Step-by-step beginner guide and every setting explained: https://dortus.com/click-joints/docs/?utm_source=itch-docs&utm_medium=winkel
```
BOOTH (9296907, Pro):
```
VRoid アバターからフィギュアまでの流れ（日本語）：https://dortus.com/ja/avatar/?utm_source=booth-pro&utm_medium=winkel
```
GitHub README click-joints (kapitein of hoofdchat), onder de bestaande link naar #fit-test:
```
New to Blender? [Beginner guide and every setting](https://dortus.com/click-joints/docs/?utm_source=github-readme&utm_medium=docs)
```
Geen browser op live Gumroad /l/-pagina's: plakken in het Gumroad-dashboard.

## 4. Ontdubbelen (GEZIEN)
- Canonical op elke Click Joints- en avatarpagina wijst naar zichzelf met slash aan het eind (19 van 19).
- hreflang en/ja/x-default klopt in beide richtingen voor /avatar/, /avatar/free-kit/ en de VRoid-gids met hun /ja/-pagina.
- http, www en zonder slash geven 301 naar https://dortus.com/.../ (curl). /index.html-varianten geven 200, maar hun canonical wijst naar de versie met slash: goed.
- Homepage en /click-joints/ verkopen hetzelfde product, maar met andere title en h1 (homepage: VRoid-avatar als figuur; /click-joints/: ball joint Blender add-on). Geen dubbele pagina gevonden.

## 5. Voor Thijs of de hoofdchat in Search Console (alleen zij hebben toegang)
1. Sitemaps: kijk of `sitemap.xml` is ingediend en wanneer Google hem het laatst las. Niet ingediend of ouder dan 8 dec: dien `https://dortus.com/sitemap.xml` (opnieuw) in.
2. URL-inspectie op https://dortus.com/click-joints/docs/ na de push: hij moet nu "verwijzende sitemap" en verwijzende pagina's tonen.
3. Over 7 dagen (vr 18 dec): Pagina's, filter op /click-joints/ en /avatar/: hoeveel geïndexeerd. Eén regel onder deze kaart.

## Ik beloof niets over Google
Of en wanneer Google indexeert is niet te sturen (GOK). Wat wel vaststaat: alle pagina's staan in de sitemap, worden vanaf de homepage in één klik bereikt, en na plaatsing linken alle winkels erheen.
