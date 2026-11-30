# Kopersreis vanaf het gratis testblok tot "I want this!" (issue #601)

Iris, ma 30 nov 2026 ±04:30 NL. Gelopen met curl (Printables-API, Gumroad, dortus.com) en een Chromium op 390 px en 1366 px. Zo ziet een maker het die het testblok vindt en Click Cuts wil hebben.

## De weg, stap voor stap

| Stap | Wat de maker ziet | Oordeel |
|---|---|---|
| 1. Vinden op Printables | Model 1934261 staat 22 uur na plaatsen nog steeds niet in de zoek: 0 uitslagen op de eigen naam, niet in de top 100 op "tolerance test" (273 uitslagen), "clearance test" (69) en "pin tolerance test block" (GEZIEN, API 04:20). Teller: 0 downloads, 1 weergave, 0 likes (GEZIEN). `aiGenerated: true` staat nog aan (GEZIEN). | **Drempel 1, de grootste.** Bijna niemand komt bij stap 2. |
| 2. Modelpagina Printables | Naam "Pin Tolerance Test Block, 5 mm Pin, 0.15 to 0.30 mm Clearance", categorie Test Models, CC BY, 10 tags (GEZIEN, API). De pagina zelf geeft curl een 403 van Cloudflare, dus het beeld van de pagina niet gezien. | GEZIEN (tekst), pagina zelf niet. |
| 3. Beschrijving | Uitleg, maten (gaten 5,30 tot 5,60 mm, 6,3 diep), "How it was made" noemt Click Cuts, laatste regel "Click Cuts for Blender (paid add-on):" met de link (GEZIEN). | GEZIEN, geen drempel. Het woord "paid" staat er (fix #449 werkt). |
| 4. De link | Echte link (`<a href>`, nofollow, nieuw tabblad) naar `duinhouwer8.gumroad.com/l/click-cuts?utm_source=printables&utm_medium=testblok` (GEZIEN). utm klopt. De link gaat rechtstreeks naar Gumroad, niet via dortus.com: één stap minder. | GEZIEN, geen drempel. |
| 5. Gumroad, eerste scherm (390 px) | Bovenaan een Subscribe-blok met mailveld (ongeveer een derde van het scherm), dan de cover "Pick your printer. Click once. Every part fits." met "Fit test block, so pins fit your printer" als derde punt; onderin een roze knop "Choose an option" (GEZIEN, `gum-390`). Het testblok komt terug op de cover: de maker ziet dat hij op de goede plek is. | GEZIEN. Subscribe-blok duwt het product omlaag (kleine drempel, zie 2b). |
| 6. Prijs | Standard $19, Supporter $29 ("Same add-on. Pick Supporter if you want to support updates."), geen van beide aangevinkt (GEZIEN, `price_cents 1900`, `price_difference_cents 1000`). $19 klopt met het besluit "introprijs $19 tot en met 14 dec" (`organisatie/besluiten.md` r. 93). | GEZIEN, prijs klopt. |
| 7. De sale tot di 1 dec 23:59 | Die sale geldt alleen voor Click Joints Pro (CYBER25). Op Click Cuts is CYBER25 ongeldig (`invalid_offer`, GEZIEN), `sale_label` leeg. Nergens op de pagina staat dat $19 een introprijs is tot 14 dec (GEZIEN: geen "intro", "sale", "December" in de tekst). | **Drempel 3:** midden in Cyber Week ziet de maker de volle prijs zonder reden om nu te kopen. |
| 8. Knop | "Choose an option": de knop doet niets tot de maker een versie kiest. Op 1366 px staat de keuze rechts, op 390 px moet hij omlaag scrollen naar de twee kaarten (GEZIEN). Kiezen tussen twee prijzen voor hetzelfde product is een denkmoment op het laatste stuk. | **Drempel 2.** |
| 9. Proef met voorkeuze | Dezelfde link met `option=<id van Standard>` erbij: de knop zegt meteen "I want this!", één tik geeft de kassa met "Version: Standard", US$19, totaal US$19 (GEZIEN, `gum-option-klik`). De utm blijft in de link staan. | De oplossing voor drempel 2 is één stukje link. |
| 10. Gids dortus.com/click-cuts/ (via de Gumroad-tekst) | 200, titel "Click Cuts: split models for 3D printing in Blender · Guide · Dortus", Get-knop naar `duinhouwer8.gumroad.com/l/click-cuts` zonder utm (GEZIEN). | Geen drempel voor de koper. Wel: wie via de gids terugkomt, telt niet meer als printables (GOK, hoe Gumroad dat toerekent weet ik niet). |
| 11. Thingiverse 7442497 | curl geeft op pagina en API een 403 van Cloudflare. | Niet gezien. De link heeft volgens `testblok/plaatsen.md` utm_source=thingiverse (GEZIEN in de repo, niet live). |

Tikken van de link op Printables tot de kassa: nu 3 op 390 px (scrollen naar de kaarten, Standard, I want this), met `option=` 1 (GEZIEN).

## Drempels en wie ze oppakt

1. **Printables-model niet vindbaar en AI-vinkje aan** (drempel 1). Staat al twee keer in `berichten/hoofdchat.md` (29 nov, r. 179 en 199), geen issue. Alleen de hoofdchat kan inloggen. Nieuw bericht onderaan `berichten/hoofdchat.md` met de meting van vannacht: na 22 uur nog niet in de zoek, dus vinkje uit en hulp van Printables vragen.
2. **"Choose an option" zonder voorkeuze** (drempel 2) en Subscribe-blok bovenaan: nieuw issue bij de Productbouwer (link met `option=` in de testbloktekst voor alle sites).
3. **Geen reden om nu te kopen** (drempel 3): nieuw issue bij de Productbouwer (introprijs tot 14 dec in de eerste regel van de Gumroad-tekst, het besluit staat er al).

Doorklikkans per stap (GOK): van weergave naar download 15 procent, van download naar de linkklik 3 procent, van klik naar koop 2 procent. Met 1 weergave in 22 uur is het nu stap 1 die alles bepaalt.
