# Plekken di 1 dec: Click Joints op Thangs (2) en Cults3D (1)

Door de Verspreider, zo 29 nov 2026 ±14:20 NL (run 98, issue #381: elke dag 3 plekken gekeurd klaar). Niets geplaatst. Keuring: Daan (issue "Keur: plekken di 1 dec Thangs en Cults3D, Click Joints"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen (di 1 dec)".

## Stand na keuring (Daan #537, zo 29 nov 15:05 NL)
- **Plek 2: JA (8), klaar om te plaatsen di 1 dec.** Zolang plek 1 niet live staat, gebruik in de regel over de tolerantietest de Printables-link (Daans keuze, geen nieuwe keuring nodig):
```
Not sure which clearance fits your printer? Print the Ball Joint Tolerance Test first: https://www.printables.com/model/1929497
```
- **Plek 1 en 3: tekst JA (8), beeld wacht op de blinde test.** Beeld nu in de repo: `commercie/verspreiden/beeld/strip-hoofdbeeld-printables.png` (van de live Printables-pagina, 1600 x 1200) en een tweede kandidaat met een label "20" bij het middelste paar (`strip-hoofdbeeld-20.png`, Daans opmerking dat 20 ontbrak). Set: `organisatie/blindtest/sets/strip-tolerantie-hoofdbeeld.json`, tegen de drie meest gedownloade gewricht-tolerantietests op Printables (202568 met 445, 1172889 met 46, 1656213 met 20 downloads; DERDEN, Printables-API zo 29 nov ±15:55 NL). Bij GESLAAGD: de geslaagde kandidaat als beeld 1, en plek 1 en 3 mogen door (melding in hoofdchat.md). Niet geslaagd: beeld verbeteren met "Beter maken".
- **Blinde test zo 29 nov ±22:05 NL:** `strip-hoofdbeeld-20.png` GESLAAGD (Gemini gemiddeld 1,5; `organisatie/blindtest/uitslag/strip-tolerantie-hoofdbeeld-2026-11-29-2205.md`), het live beeld zonder 20 NIET (2,5). Beeld 1 voor plek 1 en 3 wordt dus `strip-hoofdbeeld-20.png`; korte beeldkeuring bij Daan (issue "Keur: beeld strip met 20").
- **Beeldkeuring Daan #575 (zo 29 nov 22:57 NL): JA (8).** Plek 1 en 3 zijn daarmee klaar om te plaatsen di 1 dec met beeld 1 `strip-hoofdbeeld-20.png`; gemeld in `berichten/hoofdchat.md` (run 108).
- Alle drie hangen nog aan het account (Thangs, Cults3D): pas na een ja van Thijs.

## Waarom deze drie
- Maandag komt het testblok van **Click Cuts** op Thangs en Cults3D (#534). Dinsdag volgen de twee gratis dingen van **Click Joints** die al op Printables en Thingiverse staan: de **Ball Joint Tolerance Test** (Printables 1929497, Thingiverse 7441890) en het **gratis add-on met voorbeeldgewricht** (Printables 1931596, Thingiverse vanaf ma 30 nov, Daan ja #523). Zo staat elk gratis ding van ons op alle vier de grote modelsites, zonder één nieuwe productzin.
- Thangs heeft een publiek voor beweegbare figuren: op "ball joint test" en "ball joint tolerance" komen vooral gelede modellen boven (Giant Vase Spider 303 downloads, MWO Timberwolf 334, Blokkheadz Creeper 671; DERDEN, Thangs-zoek-API `search-by-text`, zo 29 nov ±14:05 NL). Een losse kogelgewricht-tolerantietest staat er niet tussen (GEZIEN, zelfde zoekopdracht): ons gat.
- Op "blender addon" staat TrailPrint3D (gratis add-on als model, Premium apart) op Thangs met 14 en 7 downloads (DERDEN, zelfde API). Dat is precies onze vorm; Thangs geeft dus weinig (verwachting GOK: 0 tot 20 downloads per model in de eerste week), maar het kost alleen plaktijd.
- **Account (Daan #534, moet):** een nieuw account, ook via Google, is een nieuw account met voorwaarden (CLAUDE.md regel 4). De hoofdchat checkt eerst of Thijs dit al gaf (`grep -i "google\|thangs\|cults" organisatie/besluiten.md`); zo niet, één vraag aan Thijs voor alle modelsites tegelijk (Thangs, Cults3D, later meer), dan nooit meer. Daarna alleen inloggen met het Dortus-Google-account; stoppen bij wachtwoord, betaalgegevens, telefoon, captcha of verkopersvoorwaarden. Komt er maandag geen account (geen ja van Thijs), dan wachten deze drie op dat ja.

**Regels nagelezen:**
- Thangs staat links naar je eigen site toe, zolang het model zelf niet elders gehaald moet worden (DERDEN, https://thangs.com/content/legal/content-policy, zelfde citaat als in #534). Hier staan de bestanden er echt; de links gaan naar het add-on, niet naar het model.
- Cults3D maakt links niet klikbaar (DERDEN, https://forum.bambulab.com/t/cults3d-com-is-blocking-links-to-makerworld-com/218635). Daarom op Cults3D alleen de tolerantietest: die is op zichzelf nuttig, en de naam "Click Joints" staat vooraan in de regel zodat je hem kunt zoeken. Het add-on-model (plek 2) zet ik niet op Cults3D: zonder klikbare link is het een staafje met een verhaal.

---

## Plek 1: Thangs, Ball Joint Tolerance Test

**Bestand:** `commercie/blender-click-joints/testprint/fit-test-strip.stl` (hetzelfde als op Printables en Thingiverse; 10 delen, 140 x 52.4 x 44.5 mm).
**Beelden:** beeld 1 `commercie/verspreiden/beeld/strip-hoofdbeeld-20.png` (blinde test GESLAAGD 29 nov 22:05), beeld 2 `onder.png` van de live Printables-pagina (model 1929497). (Bijgewerkt 29 nov 22:10: eerst stond hier het live beeld zonder 20, dat zakte in de blinde test.)
**Licentie:** Creative Commons Attribution. **Prijs:** gratis. **Categorie:** iets als Tools / Calibration, wat Thangs aanbiedt.
**Tags:** test, calibration, articulated, tolerance, poseable, blender, balljoint, tolerancetest, addon (dezelfde als op Printables).

**Name:**
```
Ball Joint Tolerance Test, 0.10 to 0.30 mm
```

**Description (Engels, plakken):**
```
Five ball joints, 0.10 to 0.30 mm clearance, numbered. Print once and keep the gap that turns smoothly.

Five ball joints, from 0.10 to 0.30 mm clearance. The number on the flat end of both parts is the clearance in hundredths of a millimetre: 10 means 0.10 mm.

How to use
- Print with the material and settings you plan to use for your figure.
- Print the parts as they are in the file, flat end down. No supports.
- Push each ball into its socket. The best clearance for your printer is the one that turns smoothly without wobble.

File
fit-test-strip.stl: the five ball joint pairs (10 parts, 140 x 52.4 x 44.5 mm).

Every printer is different. If you print it, please post a make with your printer, material and the number that fit.

How it was made
The geometry is based on the Fit test button of our Blender add-on Click Joints Pro, with the numbers engraved for printing. It was made with a script in Blender. The images are renders of this exact file, rendered in Blender.

Make your own joints
Click Joints (free Blender add-on): turn a sculpt into a poseable figure with ball joints at the clearance you found, split into parts, export to STL or 3MF.
https://extensions.blender.org/add-ons/click-joints/

Click Joints Pro: builds a figure from your rig and sets that clearance in every joint at once, and adds hinges for knees and elbows with an end stop.
https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=thangs&utm_medium=strip
```

**Wat anders is dan op Printables (en waarom):**
- "and we will add the results to this page" weg: op Thangs houden wij de pagina niet bij, dus geen belofte die we niet nakomen.
- De alinea "Testing Pro: 10 free copies ... Mail thijs@dortus.com" weg: die actie loopt via Printables en de mails; een mailadres op een nieuwe site levert vooral spam op (GOK).
- Link Pro met `utm_source=thangs&utm_medium=strip`.
- Verder woord voor woord de live Printables-tekst (GEZIEN, api.printables.com model 1929497, zo 29 nov ±14:10 NL; daar 1 download, 0 likes).

---

## Plek 2: Thangs, gratis Click Joints met voorbeeldgewricht

**Alles uit `commercie/verspreiden/2026-11-30-plek-thingiverse-click-joints.md`** (Daan ja 8, #523): zelfde naam, zelfde tekst, zelfde twee STL's (`producten/blender-gewrichten/vindbaar/printables/ball-part-A.stl` en `ball-part-B.stl`), zelfde hoofdbeeld (`ontwerp/printables-hoofdbeeld/beelden/printables-r2-2000x1500.jpg`, GESLAAGD) met het kogelpaar als tweede beeld en hetzelfde onderschrift, zelfde tien tags, licentie CC BY. Zet het figuurbeeld als eerste beeld.

**Alleen dit is anders (twee regels in de Description):**
- De regel over de tolerantietest wordt (link naar plek 1 op Thangs; die URL kent de hoofdchat pas na plaatsen van plek 1, dus plek 1 eerst):
```
Not sure which clearance fits your printer? Print the Ball Joint Tolerance Test first: <link naar plek 1 op Thangs>
```
- De Pro-link wordt:
```
https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=thangs&utm_medium=balljoint
```
- Het veld Print Settings: als Thangs het niet heeft, de zin achteraan de Description zetten onder "Print settings".

---

## Plek 3: Cults3D, Ball Joint Tolerance Test

**Bestand, beelden, tags, licentie:** als plek 1. Categorie: Tools (zoals het testblok in #534). Prijs gratis.
**Name:** als plek 1.
**Description:** als plek 1, met deze twee wijzigingen:
- De twee links staan er als tekst (Cults3D maakt ze niet klikbaar). Daarom de regels zo, met de naam vooraan:
```
Click Joints (free Blender add-on, search "Click Joints" on extensions.blender.org): turn a sculpt into a poseable figure with ball joints at the clearance you found, split into parts, export to STL or 3MF.
extensions.blender.org/add-ons/click-joints/

Click Joints Pro: builds a figure from your rig and sets that clearance in every joint at once, and adds hinges for knees and elbows with an end stop.
duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=cults3d&utm_medium=strip
```
- Verder gelijk aan plek 1.

**Hangt af van #534 vraag 2:** zegt Daan daar dat Cults3D zonder klikbare links de moeite niet is, dan vervalt plek 3 en lever ik een vervanger.

---

## Herkomst van elke bewering
- Plek 1 en 3: letterlijk de live Printables-tekst van model 1929497 (GEZIEN, api.printables.com, zo 29 nov ±14:10 NL), min twee zinnen (zie boven). Die tekst staat sinds 25 nov live en kwam uit de gekeurde strip-opdracht.
- Plek 2: letterlijk de gekeurde Thingiverse-tekst (#523), alleen twee links anders.
- Geen "we printed", geen "not print tested", geen AI, geen prijs, geen salecode.
- Links nagekeken met curl: Extensions 200, beide utm-links op Gumroad 200 (GEZIEN, zo 29 nov ±14:15 NL).

## Meten
- Gumroad-verwijzers met `utm_source=thangs` of `cults3d` en `utm_medium=strip` of `balljoint`.
- Thangs: `downloadCount` en `likesCount` uit `thangs.com/api/models/v3/search-by-text?searchTerm=<titel>`.
- Stopregel (GOK): na 14 dagen 0 verwijzingen en onder 30 downloads per model: niets meer aan doen.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
