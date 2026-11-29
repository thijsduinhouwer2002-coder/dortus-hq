# Reis van een mail-ontvanger, van onderwerpregel tot afrekenveld (issue #528)

Iris, zo 29 nov 2026 ±12:40 tot 13:25 NL. Gespeeld: een drukke YouTuber die een outreach-mail krijgt. Niets ingevuld, niets gekocht, niemand benaderd.

**Gelezen mails:** `commercie/outreach/bundel-2026-11-29-codes.md` mail 1 (Braden, Click Cuts), mail 3 (Chris Bosh Props, Click Cuts) en mail 5 (Smalls3dPrints, Pro). Steekproef op `bundel-2026-11-30-codes.md` mail 1 tot 24: zelfde opbouw, alleen onderwerp en eerste zin verschillen (GEZIEN).

**Gevolgd:** de codelink zoals in de mail, `https://duinhouwer8.gumroad.com/l/click-cuts/<code>` en `.../click-joints-pro/<code>`. De echte codes staan niet in de repo, dus met een nepcode, met curl en in Chromium op 390 x 844 (iPhone 13) en op 1366 x 768. Daarna knop "I want this!" tot het afrekenveld. Schermbeelden: `2026-11-29-reis-390-cuts.png` en `2026-11-29-reis-390-pro.png` naast dit bestand.

## Wat er goed is (GEZIEN)
- Bezorging is technisch in orde: dortus.com heeft SPF (Google), DKIM (google._domainkey) en DMARC p=reject (dns.google, 29 nov ±12:45). Ken antwoordde op 28 nov, dus mails komen aan.
- Eerste zin noemt steeds een echte video van de ontvanger met link: persoonlijk, geen massamail.
- Een ongeldige of opgebruikte code meldt Gumroad netjes: "Sorry, the discount code you wish to use is invalid." en dan $19. Een ontvanger ziet dus nooit stil de volle prijs.

## De 3 grootste drempels

### 1. Na de klik zie je geen $0 en geen knop, wel een veld voor je mailadres (GEZIEN)
Op 390 px is het eerste scherm: "Dortus", dan een invulveld "Your email address" met knop "Subscribe", dan het eerste beeld en de lange titel. De onderste balk zegt "Choose an option". Op 1366 px precies zo: het enige veld boven de vouw is Subscribe; prijs en knop staan pas lager. De mail belooft "This link sets the price to $0". Wie die $0 zoekt en een mailveld ziet, kan daar zijn adres typen en krijgt dan een nieuwsbrief, geen download (GOK hoe vaak; Ken schreef "could be useful" en verzilverde niet, GEZIEN in `antwoorden.md` en Gumroad 0 van 40).
**Voorstel:** in de mail na de link één regel met de echte stappen: "Pick Standard, press I want this! (it shows $0), then just your email." En in Gumroad kijken of het Subscribe-blok op de productpagina uit kan (kost niets).

### 2. Twee versies, geen voorgekozen; de code geldt voor Standard (GEZIEN, gevolg GOK)
Click Cuts toont Standard $19 en Supporter $29, geen van beide aangevinkt; de knop zegt "Choose an option" tot je kiest (GEZIEN). De code "Outreach Click Cuts" is gemaakt voor "Click Cuts Standard" (`commercie/geplaatst.md`, 28 nov 10:15). Of Supporter met de code ook $0 wordt, heb ik niet kunnen zien (GOK); zo niet, dan ziet wie Supporter tikt $29. Bij Pro staat op het eerste beeld een sticker "-25% CYBER25" terwijl de mail $0 belooft (GEZIEN): dat leest als een gewone korting, niet als gratis.
**Voorstel:** hoofdchat opent de link met de echte code één keer en tikt Supporter aan; geeft dat geen $0, dan in de mail "Pick Standard" (zie 1). Voor de outreachlink van Pro het beeld zonder CYBER25-sticker vooraan, of de sticker eraf na Cyber Monday (1 dec).

### 3. De mail laat niets zien, en de winkel oogt onbekend (GOK, met GEZIEN feiten)
Een drukke maker beslist in een paar seconden op beeld. De mail is alleen tekst: geen beeld, geen filmpje van het resultaat, terwijl de Short "No seam through the face? Draw your own cut | Blender" live staat (youtube.com/shorts/lpwzHKMwZ-s, oEmbed GEZIEN). De link gaat naar `duinhouwer8.gumroad.com`, verkoper niet geverifieerd, 0 beoordelingen (GEZIEN in de paginagegevens). Het verzoek is zacht ("No obligation at all... if you try it"), zonder reden om nu te kijken. Onderwerp volgt steeds het patroon "<hun video>: free Click Cuts license", wat op een sponsorverzoek lijkt (GOK).
**Voorstel:** direct na de eerste zin één regel "30 second demo: <Short-link>" (voor Pro de Pro-film), zodat de ontvanger eerst ziet wat het doet en pas daarna de winkel opent.

## Kleiner, voor later
- Afrekenveld vraagt mailadres, volledige naam en land, en toont "Add a tip?" met 15, 20 en 25 procent (GEZIEN bij $19; of de fooi ook bij $0 staat: GOK).
- Productnaam van 125 tekens vult op 390 px vier regels vóór de prijs (GEZIEN).

## Uitslag
Het lijkt niet aan de bezorging te liggen. De grootste kans zit in drempel 1 en 3 samen: de ontvanger ziet geen product in de mail en geen $0 na de klik. Beide oplossingen kosten niets en passen in de 10 mails per dag tot de meting van wo 2 dec.
