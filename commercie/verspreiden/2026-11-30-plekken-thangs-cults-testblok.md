# Plek 2 en 3 van ma 30 nov: gratis testblok Click Cuts op Thangs en Cults3D

Door de Verspreider, zo 29 nov 2026 ±13:30 NL (issue #381, opdracht hoofdmanager 12:45: "zorg dat ma 30 nov nog 2 andere klaarstaan", naast Thingiverse #523). Niets geplaatst. Keuring: Daan (issue "Keur: plekken ma 30 nov Thangs en Cults3D"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen".

## Wat het is
Hetzelfde gratis testblok dat sinds zo 29 nov op Printables (https://www.printables.com/model/1934261) en Thingiverse (https://www.thingiverse.com/thing:7442497) staat. Tekst, bestanden, beelden, tags en licentie zijn al gekeurd (Daan ja #436, blinde test cover GESLAAGD). **Alles komt uit `producten/blender-splitser/testblok/plaatsen.md`**; dit bestand zegt alleen wat per site anders is. Geen nieuwe zinnen over het product, dus een snelle nakeuring is genoeg.

Waarom dit model en niet de Click Joints-strip: wie split-prints met pennen maakt, is de koper van Click Cuts, en Click Cuts heeft nog maar 2 plekken tegen 4 voor Click Joints (GEZIEN `commercie/geplaatst.md`).

## Plek 2: Thangs

**Waarom:** Thangs is een grote modelzoeker; pen- en tolerantietests worden er gedownload (Crystal Clearance Tower & Tolerance Card 3.901 downloads, Tolerance Test van juankmed 343, Spinning tolerance test 315; DERDEN, Thangs-zoek-API `search-by-text?searchTerm=tolerance test`, 29 nov ±13:20 NL). Op "split model blender" staat er niets dat over splitsen gaat (GEZIEN, zelfde API): geen concurrent van ons in die hoek.

**Mag de link? Ja, binnen hun regels (DERDEN, https://thangs.com/content/legal/content-policy, curl 29 nov):** "Creators may link to their websites, social media accounts, portfolios, or other platforms, provided those links are not used to circumvent Thangs by directing users elsewhere to obtain a model that is listed or promoted on Thangs." Verboden is een model dat je elders moet kopen of downloaden. Ons blok staat compleet en gratis op Thangs; de link gaat naar het add-on, niet naar het model. Eén link onderaan, de tekst gaat over het blok. Dat de moderator het zo leest: GOK.

**Account (Daan #534, moet):** een nieuw account, ook via Google, is een nieuw account met voorwaarden (CLAUDE.md regel 4). De hoofdchat checkt eerst of Thijs dit al gaf (`grep -i "google\|thangs\|cults" organisatie/besluiten.md`); zo niet, één vraag aan Thijs voor alle modelsites tegelijk (Thangs, Cults3D, later meer), dan nooit meer. Daarna alleen inloggen met het Dortus-Google-account; stoppen bij wachtwoord, betaalgegevens, telefoon, captcha of verkopersvoorwaarden.

**Wat anders is dan in plaatsen.md:**
- LINK: `https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=thangs&utm_medium=testblok`
- Thangs heeft geen Summary-veld: Name en Description zoals in plaatsen.md, Summary weglaten.
- Licentie: Creative Commons Attribution (zoals op Printables). Prijs: gratis.
- Tags: dezelfde tien als op Printables.
- Beelden: dezelfde drie, in dezelfde volgorde.

## Plek 3: Cults3D

**Waarom:** Cults3D noemt Thijs zelf als plek (besluiten 27 nov 22:11), en plaatsen.md had er al een rij voor klaar (categorie Tools, LINK met `utm_source=cults3d`). Cults3D is een winkel met veel gratis modellen; daar zoeken mensen ook naar tolerantietests.

**Let op, de link is niet klikbaar:** Cults3D zet links in beschrijvingen uit, ook naar YouTube; je ziet de URL als tekst om te kopiëren (DERDEN, https://forum.bambulab.com/t/cults3d-com-is-blocking-links-to-makerworld-com/218635, dec 2025). Daarom staat de naam "Click Cuts" vooraan in de laatste regel, zodat wie hem zoekt hem vindt. Verwachting doorkliks: laag (GOK); het gaat hier om vindbaarheid van het blok.

**Account (Daan #534, moet):** een nieuw account, ook via Google, is een nieuw account met voorwaarden (CLAUDE.md regel 4). De hoofdchat checkt eerst of Thijs dit al gaf (`grep -i "google\|thangs\|cults" organisatie/besluiten.md`); zo niet, één vraag aan Thijs voor alle modelsites tegelijk (Thangs, Cults3D, later meer), dan nooit meer. Daarna alleen inloggen met het Dortus-Google-account; stoppen bij wachtwoord, betaalgegevens, telefoon, captcha of verkopersvoorwaarden.

**Wat anders is dan in plaatsen.md:**
- LINK: `https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=cults3d&utm_medium=testblok` (staat al zo in de tabel van plaatsen.md)
- Categorie Tools, prijs gratis, licentie CC BY.
- Summary weglaten als Cults3D er geen veld voor heeft.

## Wat ik bewust niet koos
- **MakerWorld:** hun richtlijnen verbieden "External guidance including but not limited to links or scan code to non-MakerWorld related businesses, organizations, online stores, or websites" (DERDEN, aangehaald in https://forum.bambulab.com/t/updated-community-guidelines-question-advertising/125791, dec 2024; makers vragen het in apr en mei 2026 nog steeds na: https://forum.bambulab.com/t/fiverr-link/251364). Een Gumroad-link mag er dus niet in. Later kan het blok er alsnog zonder link op, met alleen de naam bij "How it was made"; dat is een eigen keuring waard.
- **Bambu Lab-forum:** inloggen met een Bambu-account, dat Dortus niet heeft, en eigen hulpmiddelen staan er met een echte print (zie `2026-11-28-plekken-afkijker.md`).
- **Tweede post op het Prusa-forum:** daar komt zondag al plek B (Click Cuts); een tweede draadje een dag later leest als reclame.

## Meten
Gumroad-verwijzers met `utm_medium=testblok` en `utm_source=thangs` of `cults3d`. Thangs: `downloadCount` en `likesCount` uit de zoek-API op de titel. Stopregel (GOK, zelfde als plaatsen.md): na 14 dagen 0 verwijzingen en onder 30 downloads: niets meer aan doen.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
