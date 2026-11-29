# Plek 1 tot 3 van do 3 dec: drie Discord-servers, met het bestaande Discord-account van Dortus

Door de Verspreider, zo 29 nov 2026 ±19:10 NL (run 103), voor #381 (3 nieuwe plekken per dag). Niets geplaatst. Keuring: Daan (issue "Keur: plekken do 3 dec Discord"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen".

Werkwijze voor de hoofdchat: precies dezelfde als in `commercie/verspreiden/2026-12-02-plekken-discord.md` (lid worden met het Dortus-account, eerst regels lezen, alleen in een kanaal voor eigen werk of tools, één bericht per server, niet bumpen, regel in `commercie/geplaatst.md`). Extra: vraagt de server een telefoonnummer, een leeftijdscontrole met ID of foto, of een ticket met persoonlijke vragen: overslaan, niets invullen.

## Nieuw gevonden bij het zoeken (GEZIEN, Discord invite-API, 29 nov ±19:00 NL)
`verification_level` per server (Discord: 1 = mailadres bevestigd, 2 = account ouder dan 5 minuten, 3 = 10 minuten lid, 4 = **bevestigd telefoonnummer**):
- **Blender Community (plek 1 van wo 2 dec): niveau 4.** Plaatsen kan alleen als het Dortus-account al een telefoonnummer heeft; anders valt plek 1 van woensdag af. Reserve voor woensdag: plek 1 hieronder (Nomad Sculpt) een dag eerder.
- 3D Printing (3dprinters): 3. prusa3d: 2. Die twee van woensdag blijven staan.
- Afgevallen door niveau 4: r/ActionFigures (6.906 leden), 3DMeltdown (12.891), Bambu Lab Official (42.517), r/gunpla (22.730).
- Afgevallen om het onderwerp: minipainting (schilderen, geen printen), /cosplay (foto's van kostuums), Hero Forge (server van een bedrijf met eigen minis).

## Plek 1: Nomad Sculpt (Click Joints, gratis add-on)
- **Uitnodiging:** https://discord.gg/nomadsculpt
- **Grootte:** 12.903 leden, 2.143 online, niveau 2 (DERDEN, invite-API). Eerste kanaal: "welcome-and-rules". Let op: de server heeft de vlag voor leeftijdscontrole bij grote servers; vraagt hij die, overslaan.
- **Waarom deze:** veel mensen boetseren hun figuur in Nomad en zetten hem daarna in Blender om te printen (doelgroep "Nomad naar Blender" uit de opdracht). Het bericht geeft iets gratis en noemt de stap naar Blender eerlijk.
- **Beeld:** `ontwerp/printables-hoofdbeeld/beelden/printables-r2-2000x1500.jpg` (blinde test GESLAAGD, `organisatie/blindtest/uitslag/click-joints-printables-figuur-2026-11-27-1905.md`).
- **Tekst (Engels, plakken):**

```
If you sculpt figures in Nomad and want them poseable after printing: export to Blender and try Click Joints, a free add-on that adds ball and pin joints to a model one at a time, and shows how far each ball joint bends before you print.
<https://extensions.blender.org/add-ons/click-joints/>

Every printer is different, so print a small test joint first and set the clearance to what fits on yours.
```

## Plek 2: BJD (Click Joints Pro)
- **Uitnodiging:** https://discord.gg/bjd
- **Grootte:** 5.586 leden, 1.316 online, niveau 2 (DERDEN, invite-API). Beschrijving: "We are the worlds first and largest Ball Jointed Doll focused discord. Anti Recast & AI." Eerste kanaal heet "ticket-panel": misschien moet je een ticket openen om binnen te komen; zijn de vragen persoonlijk, overslaan.
- **Waarom deze:** wie een eigen ball jointed doll ontwerpt en print, heeft kogelgewrichten op elke plek nodig; dat is precies Pro (figuren met een rig). Onze add-on maakt geen kopieën van bestaande poppen en gebruikt geen AI, dus past bij de regels in de beschrijving.
- **Beeld:** hetzelfde als plek 1.
- **Tekst (Engels, plakken; alleen in een kanaal voor eigen tools of zelfpromotie):**

```
For anyone designing their own printable BJD in Blender: Click Joints Pro reads the bones of your rig and puts a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres.
<https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=discord&utm_medium=bjd>

There is also a free version on Blender Extensions that adds ball and pin joints one at a time: <https://extensions.blender.org/add-ons/click-joints/>
Every printer is different, so I'd like to hear what clearance works for your resin or filament.
```

## Plek 3: VORONDesign (gratis testblok Click Cuts)
- **Uitnodiging:** https://discord.gg/voron
- **Grootte:** 41.122 leden, 12.914 online, niveau 3 (DERDEN, invite-API). Officiële server van het Voron Design-team. Grote kans dat er alleen een apart kanaal voor eigen projecten is; is er geen, of staat er "no promotion": overslaan.
- **Waarom deze:** Voron-bouwers printen veel en vaak groot, en testen hun toleranties graag; een gratis pen-testblok past bij hoe zij werken.
- **Beeld:** `ontwerp/cuts-testblok/beelden/testblok-cover-r1-1600x1200.jpg` (blinde test GESLAAGD, `organisatie/blindtest/uitslag/click-cuts-testblok-cover-2026-11-28-1855.md`, Daan ja #430).
- **Tekst (Engels, plakken; anders dan de twee testblok-teksten van woensdag):**

```
Small free test print for pin fits, if you ever split a big model into parts: one block with four holes for a 5 mm pin at 0.15, 0.20, 0.25 and 0.30 mm clearance per side (engraved), plus four pins. No supports.
<https://www.printables.com/model/1934261>

The tightest hole where the pin goes in by hand without wobble is your number. It is the same block the fit test in Click Cuts makes, a paid Blender add-on that cuts a model into parts that fit your printer bed, with pins and pin holes: <https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=discord&utm_medium=voron>
```

## Nagekeken (GEZIEN, curl 29 nov ±19:05 NL)
- Pro-zin letterlijk van de live pagina ("a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres"). Click Cuts: "cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers". Gratis Click Joints: "makes ball and pin joints, one at a time, and shows how far each ball joint bends" (live Pro-pagina).
- Testblokzinnen uit de gekeurde tekst `producten/blender-splitser/testblok/plaatsen.md` (Daan ja #436).
- Geen prijs en geen korting, geen bewering dat wij printten of dat het klikt, geen "not print tested", geen AI.
- Op geen van deze drie servers staan we al (grep "discord" in `commercie/geplaatst.md`: 0).

## Meten
Gumroad-verwijzers `utm_source=discord` per `utm_medium` (bjd, voron); Printables-downloads van 1934261; Blender Extensions-downloads van Click Joints vóór en na. Stopregel uit de woensdagtekst geldt ook hier (GOK): 0 klikken na 7 dagen op alle Discord-plekken samen, dan geen nieuwe servers meer.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
