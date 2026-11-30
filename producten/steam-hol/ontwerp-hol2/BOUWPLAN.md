# Bouwplan Hol 2.0: van proef naar echt spel (Sanne, 30 nov, issue #686)

Thijs 30 nov 19:40: "gewoon een echt spel echt maken". Ja op Hol 2.0 (#497). Het ontwerpblad (`LEESMIJ.md` hiernaast, punt 1 tot 8b) blijft gelden voor maat, besturen en de kernlus. Dit plan zegt wat erbij moet zodat een nieuwe speler na 30 minuten zelf wil doorspelen, en wie wat wanneer bouwt tot de demo van 18 dec.

**Meetlat (uit #686):** Iris speelt de eerste versie als nieuwe speler en geeft leuk een 8. Daarnaast meten we met de headless koper (zoals `platformen/steam/data/hol2-kernlus/`), want Iris' 8 op 28 nov voorspelde niet dat Thijs het niet snapte.

## 1. Wat de proef nu heeft en wat mist (GEZIEN, tak `hol2-proef` ed2e2437)

Heeft: tuin en verdiepingen, vallen bouwen (luik 20, stekels 35), tuinbed 25, hoeden oogsten, samensmelten, opwaarderen, Gloop groeien (45, 65, 85), verdieping 3 bij 38 hoeden en 4 bij 80, eerste minuut in 3 stappen, 25 min zonder gat van meer dan 180 s (`lus.gd`, #499). Acht kamerthema's met leven (Mila #688).

Mist, en daarom is het nog geen spel:
1. **Geen doel per sessie.** Het enige doel is "meer hoeden voor de volgende verdieping": een teller, geen moment.
2. **Helden zijn allemaal gelijk.** Zeven soorten in `hol2.gd` r. 25, maar alleen het plaatje verschilt (`held2.gd`: één snelheid, één kans). Thijs 24 nov: "ze zijn niet bijzonder".
3. **Na ±12 min niets nieuws.** Na verdieping 3 komt alleen nog een duurder getal (opwaarderen, groeien).
4. **Geen reden om terug te komen.** De proef bewaart niets (geen save in `hol2/`).

## 2. Wat de top doet en wat wij nemen

| | Rusty's Retirement (2666510) | Deskrawl (4623570) | Wat wij nemen |
|---|---|---|---|
| Kern | planten, oogsten, biobrandstof verkopen, boerderij uitbreiden (DERDEN, winkeltekst) | held loopt door levels, loot, vijanden vangen "even Bosses", die werken voor je (DERDEN, winkeltekst) | blijft: vallen, hoeden, oogsten (punt 8) |
| Nieuws onderweg | "Unlock new crops as you progress" (DERDEN) | "a roster of heroes, each with their own playstyle"; "Town Progression ... Unlock new NPCs and services" (DERDEN) | elke soort held een eigen streek, elke verdieping iets nieuws om te bouwen (punt 3 en 4) |
| Het spel speelt mee | robots die planten, water geven en oogsten (DERDEN) | gevangen vijanden "haul the loot cart ... grant passive buffs" (DERDEN) | **gevangen helden worden knechten van Gloop** (punt 4, stap 3) |
| Grootste klacht | "completely done after 3 days ... nothing to do with all your money" (99 uur); "the game plays itself. The progression is very linear, not really interesting choices"; "12 minute cooldown ... check on the game every 12 minutes" (DERDEN, negatieve reviews, met curl gelezen 30 nov) | "until you reach the endgame, where none of the rarest items seem to drop"; "doesn't value your time or your wallet" (DERDEN, idem) | geen afkoelklok die je dwingt te kijken, geen muur aan het eind, elke verdieping een keuze uit twee (punt 5) |
| Lof | "a nice little dopamine hit between tasks"; "u will end up staring at it for 2 hours" (DERDEN, positieve reviews) | "Diablo 2 for busy people" (DERDEN) | rustig, nooit in de weg (blijft zoals de proef) |

## 3. Het spel in één zin, en drie lussen

**Helden met hoeden willen de schat van Gloop. Jij bouwt het hol vol vallen, vangt ze een voor een, en elke verdieping eindigt met een baas die je moet vangen om dieper te mogen.**

- **Minuut (wat je elke 1 tot 3 min doet):** bouwen, vangen, hoed planten, oogsten. Bestaat (punt 8).
- **Sessie (het doel van vanavond): een baas per verdieping.** Op het bord staat altijd het volgende doel, en het grote doel is de baas: "Catch Sir Bram: 14/20 hats" (concept, tekst is van Thijs). Bij de drempel komt de baas met aankondiging 45 s vooraf (één grote regel, de baas loopt al zichtbaar in de tuin heen en weer). Een baas is 24 spelpx hoog, heeft 3 hartjes boven zijn hoed en verliest er één per val waar hij doorheen loopt, zonder te vallen. Valt hij bij het derde hartje: verdieping open, zijn grote hoed bovenop de toren, een kleine regen van goud. Haalt hij de schat: hij pakt 10% van je goud, vlucht, en komt na 3 min terug met een rode hoed en één hartje meer (wrok). Geen verlies van wat je bouwde. Dit vervangt de stille teller "38 hoeden".
- **Terugkomen:** zie punt 6.

## 4. Ritme: iets nieuws elke 1 tot 3 minuten (eerste 30 min, GOK, Olaf zet de tijden vast met de koper)

| tijd | nieuw | wat het doet | bestaat al? |
|---|---|---|---|
| 0:00 | eerste val (luik) | les stap 1 | ja |
| ±1:00 | eerste hoed in de tuin | les stap 2 | ja |
| ±2:00 | eerste oogst, stekelput te koop | les stap 3 | ja |
| ±3:00 | **dief** | snel, springt over een luik van niveau 1 (stekels pakken hem wel): reden voor de stekelput | nieuw |
| ±4:30 | eerste samensmelting | brede val | ja |
| ±6:00 | Gloop groeien 1 | | ja |
| ±7:00 | **ridder** | langzaam, zwaar: een luik van niveau 1 houdt hem niet (hij zakt niet door), stekels wel; laat 18 goud vallen: reden om op te waarderen | nieuw |
| ±8:30 | **baas 1 aangekondigd**, ±9:30 baas 1 | sessiedoel 1 | nieuw |
| na baas 1 | verdieping 3 open en **keuze uit twee** (punt 5): kooi of ketel | | deels |
| ±11:00 | opwaarderen | | ja |
| ±12:00 | **bard** | zingt; tot 3 helden lopen in een rij achter hem aan. Een val pakt ze snel na elkaar: een feestmoment met dubbel goud voor de rij | nieuw |
| ±14:00 | **heks** | vliegt over de tuin en tovert één val 20 s dicht (paars wolkje). Klik op haar: ze schrikt, valt, 15 goud. Eén klik, nooit verplicht | nieuw |
| ±15:30 | **gebeurtenis** (één van drie, om de 6 tot 9 min): regen (hoeden groeien 60 s lang 2x zo snel), goudkoorts (45 s lang twee keer zoveel helden), verdwaalde hoed (een glimmende hoed ligt ergens in het hol tot je klikt, les Kittens Game) | iets om naar te kijken zonder dat je iets moet | nieuw |
| ±17:00 | **eerste knecht** (alleen als je de kooi koos; anders de ketel) | punt 4 hieronder | nieuw |
| ±19:00 | baas 2 | verdieping 4 en tweede keuze uit twee | nieuw |
| ±22:00 | gebeurtenis 2 | | nieuw |
| ±24:00 | knecht 2 of ketel niveau 2 | | nieuw |
| ±27:00 | **een held met wrok komt terug** | de eerste held die ooit de schat haalde, nu met naam in het rood en zijn zinnetje ("You again, slime!" concept) | nieuw |
| ±30:00 | baas 3 aangekondigd | het doel staat al klaar als je stopt | nieuw |

**De twee nieuwe bouwsels (verdieping 3 en 4, kies er telkens één, de andere komt een verdieping later):**
- **Kooi** (kamer, 60 goud): een held die erin valt gaat niet dood maar zit gevangen; na 30 s wordt hij een **knecht** met zijn hoed nog op. Een knecht loopt zelf naar rijpe hoeden en oogst ze (zoals de robots van Rusty en de gevangen vijanden van Deskrawl). Hoogstens 1 knecht per kooi, hoogstens 3 kooien in de demo. De knecht verdient niets als je er niet bent, behalve wat punt 6 zegt.
- **Ketel** (kamer, 60 goud): kookt de hoed van een gevangen held meteen tot 8 goud in plaats van planten en wachten. Voor wie liever bouwt dan oogst.

## 5. Keuzes, geen rechte lijn (tegen de klacht over Rusty)

Bij elke nieuwe verdieping kies je één van twee nieuwe dingen (kooi of ketel nu; in een later stuk ook: draaideur die helden terugstuurt, of een slijmval die ze vasthoudt voor de val ernaast). Er is nooit één beste: kooi werkt beter als je weg bent, ketel als je speelt. Geen klok die je laat wachten of terugroept, zoals de afkoeling van 12 min waar Rusty-spelers over klagen.

## 6. Reden om terug te komen (zonder je te dwingen)

1. **Het hol bewaart alles** (save zoals main na #194: tijdelijk bestand, vorige goede save bewaren, nooit een kapot bestand overschrijven).
2. **Terwijl je weg was:** de vallen vangen door, op een kwart van het tempo, hoogstens 8 uur. Bij terugkomst één bordje: "While you were away: 23 heroes fell, 9 hats are ripe." (concept) met de rijpe hoeden echt in de tuin om te oogsten. Geen straf voor weg zijn, geen verlies.
3. **Een onaf doel staat klaar:** de volgende baas op het bord met de teller, en de helden met wrok die terugkomen (punt 3 en 4).
4. **Na baas 3 in de demo:** één regel dat het volle spel dieper gaat (concept). De demo stopt niet hard; je kunt doorspelen op verdieping 5 met wat je hebt.

## 7. Eisen (meten, niet raden)

Headless koper (de bestaande volgorde uit 8b plus: kooi of ketel om en om per zaad, klik op de heks binnen 10 s, verdwaalde hoed binnen 30 s), 30 min, minstens 12 zaden, mediaan en slechtste opschrijven:
- **Nieuws:** elk ding in de tabel van punt 4 met "nieuw" staat in het log als eerste keer met tijd; het langste stuk zonder iets nieuws of een koop is mediaan onder 120 s, slechtste onder 180 s.
- **Bazen:** baas 1 tussen minuut 7 en 11, baas 2 tussen 16 en 22, baas 3 aangekondigd tussen 27 en 34.
- **Geld heeft altijd een doel:** goud aan het eind mediaan onder 150 (zoals 8b).
- **Elke heldensoort doet iets anders:** in de log per soort de kans op vallen per val; dief tegen luik 1 en ridder tegen luik 1 hoogstens 10%, tegen stekels minstens 60%.
- **Rust:** geen toets nodig, de heks en de verdwaalde hoed zijn nooit verplicht en gaan nooit voorbij; geen venster dat de focus pakt (zoals de proef).
- **CPU** niet meer dan de proef nu, binnen één run tegen een placebo (zoals #663).
- **Spel:** Iris speelt als nieuwe speler 30 min op 120 en 216 px en geeft leuk minstens 8 en duidelijk minstens 8.

## 8. Planning tot de demo van 18 dec (GOK)

| wanneer | wat | wie | klaar als |
|---|---|---|---|
| nu tot ±2 dec | groter op het scherm (#687), kamers met flair (#688) | Olaf, Mila | lopen al |
| ±2 tot 6 dec | **stap 1 "een avond lang":** 4 heldensoorten met eigen streek (dief, ridder, bard, heks), baas per verdieping met hartjes en wrok, sessiedoel op het bord, gebeurtenissen, ritme van punt 4 tot minuut 20 | Olaf (#issue stap 1), Mila (bazen en soorten op 16 en 24 px) | eisen punt 7 voor minuut 0 tot 20; Daan keurt |
| ±6 dec | **Iris speelt stap 1 als nieuwe speler** | Iris | leuk 8: dan is #686 dicht |
| ±7 tot 11 dec | **stap 2 "terugkomen":** kooi en knechten, ketel, keuze uit twee, save, "terwijl je weg was", held met wrok, ritme tot minuut 30 | Olaf, Mila (knecht, kooi, ketel) | eisen punt 7 volledig; Iris speelt 30 min |
| ±12 tot 14 dec | **mooi en af:** geluid per soort en baas, eerste minuut opnieuw nagelopen, blinde test van het speelscherm en de omslag | Mila, Olaf, Sanne | blinde test GESLAAGD |
| ±15 tot 17 dec | keuringen, Windows-build, demo-pagina | Olaf, Daan, Sanne | gekeurde build, klaar om te plakken |
| 18 dec | demo uit | hoofdchat | |

Krap, maar haalbaar omdat de kernlus, de kunst in kleine maat en de kamers er al zijn. Lukt stap 2 niet op tijd, dan gaat de demo uit met stap 1 (30 min met drie bazen is al een avond) en komt stap 2 vóór het fest in januari. Main blijft tot dan uitbrengbaar.

## 9. Niet in de demo

Handelsmarkt of iets met echt geld (de grootste klacht over Deskrawl), afkoelklokken, rampen die naar de buren lopen, meer dan 2 nieuwe bouwsels, meer dan 5 verdiepingen.

---
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
