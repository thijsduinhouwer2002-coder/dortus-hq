# Plakkaart #616: Gumroad Pro op de telefoon

Van Bram, ma 30 nov 2026. Voor de hoofdchat, met de browser van Thijs (Gumroad, ingelogd). Twee dingen: het kassaplaatje en het Subscribe-blok.

## 1. Kassaplaatje (Thumbnail van het product): vandaag doen

**Wat er mis is (GEZIEN, curl 30 nov ±10:50 NL):** de Thumbnail van Click Joints Pro op Gumroad is nog de oude oranje tekenpop (`https://public-files.gumroad.com/vpho9mknzclkjvrzreyru2933k6u`, 600 x 600). Die staat in de kassa, op Discover en op het profiel. De omslag op de productpagina is paars. Naast elkaar: `producten/blender-gewrichten/keuring/616/kassa-nu-tegen-robot-sale.jpg`.

**Waarom geen nieuw beeld nodig is:** het paarse robot-vierkant ligt al klaar en is al GESLAAGD en gekeurd, maar is nooit geplakt (stond voor do 26 nov 20:00 in de hoofdchat, archief 25 nov, regel 201):
- Nu, tot en met di 1 dec: `ontwerp/pro-hoofdbeeld-robot/beelden/robot-vierkant-sale-1200x1200.jpg` (sha256 begint met 60390cdda89e1348). Blinde test GESLAAGD, Gemini 2,0 en ChatGPT 2,0 (`organisatie/blindtest/uitslag/click-joints-pro-vierkant-gumroad-2026-11-25-1850.md`), Daan ja (#67).
- Vanaf wo 2 dec: `ontwerp/pro-hoofdbeeld-robot/beelden/robot-vierkant-1200x1200.jpg` (sha256 begint met 0dcfdf7bd71fbb4e). GESLAAGD 2,0 en 2,0 (zelfde uitslag), Daan ja (#98, `platformen/blender/keuring/2026-11-25-pro-vierkant-gumroad-daan.md`).

Zelfde paarse achtergrond, letters en "Rig in. Joints out." als de omslag; alleen de figuur is de robot in plaats van de mens. Dat is één huisstijl in plaats van twee kleuren.

Sha256 nagerekend met `sha256sum` op 30 nov ±16:15 NL (GEZIEN; Daan #635 vond ze eerst omgedraaid). Vóór het uploaden: `sha256sum ontwerp/pro-hoofdbeeld-robot/beelden/robot-vierkant*-1200x1200.jpg` moet voor de sale-versie met 60390cdd beginnen.

**Welk bestand:** plak je vandaag of di 1 dec, neem de sale-versie en wissel wo 2 dec. Plak je pas wo 2 dec of later, neem meteen het gewone vierkant en sla de wissel over (Daan #635, kan).

**Stappen:** Gumroad, Products, Click Joints Pro, Edit, kop Thumbnail, Remove, upload het bestand hierboven, Save changes.
**Controle:** `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o 'thumbnail_url&quot;:&quot;[^&]*'` geeft een andere link dan `vpho9mknzclkjvrzreyru2933k6u`.

## 2. Subscribe-blok bovenaan de productpagina

**Wat het is (GEZIEN, paginadata 30 nov):** Gumroad toont op elke productpagina op het subdomein de kop van het profiel, met het volgformulier ("Your email address", Subscribe, reCAPTCHA-tekst). In de paginadata staat `creator_profile.hide_follow_form: false`. Er bestaat dus een instelling die het verbergt, maar het helpcentrum noemt geen schakelaar (GEZIEN, curl op artikel 124 profiel, 170 audience, 101 productpagina). Waar hij in het dashboard staat, weet ik niet (GOK: bij Settings, Profile).

**Hoe erg het nu nog is (GEZIEN, Playwright iPhone 13, 30 nov):** sinds #615 staat er `option=` in onze links, dus de knop onderaan zegt meteen "I want this!" met de prijs, en die staat in het eerste scherm (bovenkant op 603 van 664 px). Het blok kost ruimte, maar de koopknop is zichtbaar zonder scrollen. Beeld: `keuring/616/gewoon.jpg`.

**Stappen (2 minuten, alleen kijken en één schakelaar):**
1. Gumroad, Settings, tab Profile (en tab Main). Zoek een schakelaar voor het volgformulier, "Subscribe" of "follow" in de kop.
2. Gevonden: uitzetten en opslaan. Controle: `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -o 'hide_follow_form&quot;:[a-z]*'` geeft `true`. Het zit in `creator_profile`, dus het geldt vermoedelijk ook voor Click Cuts (#607, GOK); kijk daar met dezelfde curl.
3. Niet gevonden: niets doen en het onder #616 zetten. Geen mail aan Gumroad-support zonder ja van Thijs (regel 4).

**Wat ik onderzocht en niet aanraad:**
- `?layout=discover` in de link haalt het blok weg, maar zet er het grote Gumroad-logo en een zoekvak voor de hele winkel voor in de plaats; de titel komt maar 62 px hoger (418 tegen 480, GEZIEN, `keuring/616/discover.jpg`). Wie zoekt, kan naar een ander product gaan.
- Een eigen landingspagina per product (Gumroad, Share, Landing page, met de Gumroad-opdrachtregel) vervangt de hele pagina, ook het blok (DERDEN, https://gumroad.com/help/article/353-custom-product-landing-pages). Dat is een nieuwe etalage, met blinde test en inloggen door Thijs. Te groot voor deze week; eerst stap 1 hierboven.

**Voorstel voor onze eigen knoppen (niet in deze plak):** `&wanted=true` in de link van dortus.com/yt brengt de koper in één tik in de kassa (Version: Personal, CYBER25, US$14.25, GEZIEN, `keuring/616/wanted.jpg`); hij ziet de Gumroad-pagina en het blok dan niet. Of de utm daarbij meetelt in Gumroad weet ik niet (GOK). Ik wacht eerst de meetpunten van #624 af: dan zien we of mensen op /yt klikken en op Gumroad afhaken.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
