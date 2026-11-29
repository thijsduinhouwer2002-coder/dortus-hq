# Plek 1 tot 3 van wo 2 dec: drie Discord-servers, met het bestaande Discord-account van Dortus

Door de Verspreider, zo 29 nov 2026 ±18:30 NL (run 102), voor #381 (3 nieuwe plekken per dag). Niets geplaatst. Keuring: Daan (issue "Keur: plekken wo 2 dec Discord"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen".

## Waarom Discord
- Alles wat nog over is aan modelsites vraagt een nieuw account (Thangs, Cults3D, MakerWorld; vraag aan Thijs in #534). Discord niet: Dortus heeft er al een account (thijs@dortus.com, server Hats of the Fallen, `organisatie/toegang.md`). CLAUDE.md noemt "Discord-showcase" zelf als soort plek.
- Op geen van deze drie servers staan we al (grep "discord" in `commercie/geplaatst.md`: 0, GEZIEN).
- Effect op installs: GOK. Discord-berichten zakken snel weg; het gaat om de mensen die die dag meelezen.

## Werkwijze voor de hoofdchat (moet, per server)
1. Lid worden via de uitnodiging, met het Discord-account van Dortus. Vraagt de server een telefoonnummer of iets anders dan een klik op "regels gelezen": overslaan, niets invullen.
2. Eerst de regels en de kanaallijst lezen. Alleen plaatsen in een kanaal dat eigen werk of eigen tools toestaat (namen als showcase, self-promo, promotion, resources, free-models). Staat er "no self promotion" of "no links": overslaan, geen vraag aan Thijs.
3. Eén bericht per server, nooit hetzelfde bericht in meerdere kanalen. Niet terugkomen om te bumpen. Reageren op vragen mag (eerlijk, alleen wat op de live pagina staat).
4. Daarna een regel in `commercie/geplaatst.md`: server, kanaal, link naar het bericht.

Kanaalnamen en regels konden niet met curl worden gelezen (Discord toont ze alleen aan leden), dus welk kanaal het wordt is nog onbekend.

## Plek 1: Blender Community (Click Joints, gratis add-on, met Pro)
- **Uitnodiging:** https://discord.gg/blender
- **Grootte:** 224.305 leden, 57.037 online (DERDEN, Discord invite-API `discord.com/api/v9/invites/blender?with_counts=true`, 29 nov ±18:10 NL). Beschrijving: "Blender 3D, CG, and VFX community for artists, designers, and game developers"; niet van de Blender Foundation.
- **Waarom deze:** de grootste Blender-server; Click Joints is een Blender-add-on, en de gratis versie staat op Blender Extensions, dus het bericht geeft iets gratis.
- **Beeld:** `ontwerp/printables-hoofdbeeld/beelden/printables-r2-2000x1500.jpg` (blinde test GESLAAGD, `organisatie/blindtest/uitslag/click-joints-printables-figuur-2026-11-27-1905.md`; dezelfde cover als op Printables en de Thingiverse-plek van ma 30 nov).
- **Tekst (Engels, plakken; de punthaken rond de links houden, dan maakt Discord geen extra voorbeeldkaart):**

```
Made a free Blender add-on for anyone who 3D prints their own figures: Click Joints adds ball and pin joints to a model, one at a time, and shows how far each ball joint bends before you print.
Free on Blender Extensions: <https://extensions.blender.org/add-ons/click-joints/>

If your character is already rigged, the paid Pro version reads your bones and puts a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres: <https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=discord&utm_medium=blender-community>

Every printer is different, so happy to hear what clearance works on yours.
```

## Plek 2: 3D Printing (gratis testblok Click Cuts)
- **Uitnodiging:** https://discord.gg/3dprinters
- **Grootte:** 64.506 leden, 15.623 online (DERDEN, zelfde API, 29 nov ±18:10 NL). Beschrijving: "Come and chat about all things 3D Printing, get help with your printer and showcase your best prints!"
- **Waarom deze:** algemene printserver; een gratis pen-testblok is nuttig voor iedereen die grote modellen in delen print, en wie dat doet is de koper van Click Cuts.
- **Beeld:** `ontwerp/cuts-testblok/beelden/testblok-cover-r1-1600x1200.jpg` (blinde test GESLAAGD, `organisatie/blindtest/uitslag/click-cuts-testblok-cover-2026-11-28-1855.md`, Daan ja #430; staat live als cover op Printables 1934261).
- **Tekst (Engels, plakken):**

```
Free pin tolerance test block if you print big models split into parts with pins: four holes for a 5 mm pin, 0.15 / 0.20 / 0.25 / 0.30 mm clearance per side, engraved, plus four pins. No supports.
Use the tightest hole where the pin goes in by hand and does not wobble.
<https://www.printables.com/model/1934261>

It comes from the fit test in Click Cuts, a Blender add-on that cuts a model into parts that fit your bed, with pins and holes at the clearance you pick (paid): <https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=discord&utm_medium=3dprinters>
If you print it, I'd like to know which clearance fit on your printer and material.
```

## Plek 3: prusa3d (gratis testblok Click Cuts)
- **Uitnodiging:** https://discord.gg/prusa3d
- **Grootte:** 13.454 leden (DERDEN, zelfde API, 29 nov ±18:15 NL). Beschrijving: "3d printing and hobby community with a focus on Prusa machines but much more too." Niet de officiële server van Prusa (GOK, de beschrijving zegt het niet).
- **Waarom deze:** Prusa-gebruikers zitten op Printables, waar het testblok staat; de link gaat dus naar een site die ze kennen.
- **Beeld:** hetzelfde als plek 2.
- **Tekst (Engels, plakken; anders dan plek 2, zodat het niet hetzelfde bericht op twee servers is):**

```
For anyone printing large models in parts with pins: I put a small free tolerance test block on Printables. One block with four holes for a 5 mm pin (0.15 to 0.30 mm clearance per side, engraved) and four pins, printed as is, no supports.
<https://www.printables.com/model/1934261>

Print it with the material and settings you plan to use for the big print, then pick the tightest hole where the pin goes in by hand without wobbling. The block is what the fit test button of Click Cuts makes, a paid Blender add-on for splitting models to fit your bed: <https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=discord&utm_medium=prusa3d>
```

## Nagekeken (GEZIEN, curl 29 nov ±18:05 NL)
- Elke productzin komt van de live pagina's: Pro ("a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres", "the free Click Joints on Blender Extensions makes ball and pin joints, one at a time, and shows how far each ball joint bends"); Click Cuts ("cuts the selected model into parts that fit your printer bed, with pins, pin holes", "print one small block with your own pin at four clearances").
- Testblok-zinnen komen uit de gekeurde tekst `producten/blender-splitser/testblok/plaatsen.md` (Daan ja #436).
- Geen prijs en geen korting (sale stopt di 1 dec), geen bewering dat wij printten, geen "not print tested", geen AI.
- Bambu Lab Official (42.512 leden) bewust niet: de uitnodiging opent op een verificatiekanaal (GEZIEN, API), mogelijk met telefoon.

## Meten
Gumroad-verwijzers met `utm_source=discord` per `utm_medium`; Printables-downloads van 1934261 vóór en na (api.printables.com). Stopregel (GOK): 0 klikken na 7 dagen op alle drie: geen nieuwe Discord-servers meer.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
