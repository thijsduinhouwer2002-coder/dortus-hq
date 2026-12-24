# Hats of the Fallen, versie 2: afspraken voor de bouwploeg (24 dec 2026)
Lees eerst `AFSPRAKEN.md` (techniek, maten, toestand; blijft gelden) en dan dit. Waar ze botsen wint dit bestand.

## Wat Thijs wil, in eigen woorden
"echt nog veel vetter en echt met een story mode en dat het overzichtelijk is", "dat je het poppetje kan bewegen", "eerst met een intro dat jij een monster bent, en een dorp hebt geterroriseerd en nu terug naar je holletje gaat en dat mensen je willen overvallen, dat je die story mode meevoelt". Eerdere klachten die NOOIT mogen terugkomen: ik snap niet wat ik moet doen, het lagt, te veel of te kleine tekst, het spel speelt zichzelf.

## Wat er nu nieuw in zit (al gebouwd, lees `src/90-sim.js` vanaf "Gloop loopt")
Gloop loopt zelf: A/D of pijlen lopen, W/S door plafond en vloer druipen (0,34 s), spatie happen (bereik 60 px, 2,6 s), E dreun (alles binnen 105 px op zijn vloer vliegt weg en loopt daarna weer door de vallen), klik op held spugen, klik op vloer erheen lopen. Naast een val staan (`gloop.boost` = vak): die herlaadt 2,5x zo snel. Gewapende helden stoppen voor Gloop, halen uit (`h.wind` telt af van `h.windMax`, richting `h.face`) en slaan: Gloop verdoofd (`gloop.stun`), 2 hoeden vallen van zijn toren (`S.drops`), daarna even onkwetsbaar (`gloop.inv`). Hoeden van gevangen helden vallen op de grond (`S.drops` {id,x,y,fy,lane,t,lost}); oprapen laadt de hap op. In de gangen is Gloop kleiner en draagt hij 3 hoeden; de rest van de toren staat op de troon (`gloop.home`).
Velden: `gloop {x,y,lane,dir,vx,mx,walk,ooze:{t,x0,x1,y0,y1,lane}|null,stun,inv,boost,home,to}`.
Nieuwe gebeurtenissen: ooze{x,y,d}, oozed{x,y}, hatGrab{id,x,y}, hatBack{id,x,y}, heroWind{h}, heroSwing{h,hit}, gloopHit{h,n,x,y}, introEnd{village}.
Fases: `title, intro, prep, night, reward, over, win`. `H.sim.newGame({intro:true})` start het dorp, `H.sim.endIntro(village)` eindigt het. Zonder intro:true begint nacht 1 meteen (tests).
`S.story = {village, seen, choices, flags}` gaat mee in de opslag.

## Wat topmakers doen en wij overnemen (aanpak, nooit hun tekeningen, namen, muziek of teksten)
- Orcs Must Die: vallen doen het echte werk, zelf vechten is opruimen. Spelers klagen als de held belangrijker wordt dan de vallen, en over te grote kaarten (gelezen: steamcommunity.com/app/2273980/discussions/0/599643640663411338/). Doel hier: 25 tot 40% van de vangsten door Gloop zelf, de rest door vallen.
- Hades: verliezen geeft ook verhaal, en teksten reageren op wat er net gebeurde ("moments where you feel the game is paying attention", gelezen: gamedeveloper.com, how-supergiant-weaves-narrative-rewards). Dus korte zinnen die kiezen op toestand.
- Untitled Goose Game: een heel gewoon dorp, en alles wat misgaat komt door jou; grappig door hoe mensen reageren, bijna zonder tekst (gelezen: gamedeveloper.com, behind-the-honk).
- Carrion: het monster zijn voelt goed als bewegen zelf al lekker is (gelezen: gamedeveloper.com, Chomicki).
- Spelers van Legend of Keepers klagen vooral dat hun keuzes weinig uitmaken. Dus elke keuze heeft een zichtbaar gevolg.

## Verhaal (concept, vaste ruggengraat)
**Plaats:** het dorp Klagendam (Engels: Moanham), waar elk jaar het Hoedenfeest is. **Gloop**: slijm uit de grot onder de heuvel. Praat niet in zinnen, alleen "Blub", "Blub?" en gebaren; anderen vertalen hem verkeerd. Hij was nooit uitgenodigd.
**Intro (speelbaar, ±60 s):** nacht van het Hoedenfeest. Gloop komt kijken. Iedereen gilt en rent weg. Hij pakt hoeden die blijven liggen, eet de taart van Truus, en pakt als laatste de hoed van Koning Pip (die zichzelf koning noemt, hij is eigenlijk de burgemeester). Fakkels gaan aan, Gloop vlucht met de buit naar zijn hol.
**Vijf dorpelingen die terugkomen** (`H.CAST`, in `src/01-cast.js`, NIET wijzigen): Truus (taart), Harm Kool (kool), Blikken Ben (ridder), Mira (dief), Broeder Bas (priester). Wie je in het dorp pestte, komt eerder en bozer terug.
**Hoofdstukken:** 1 De Crypte: het dorp wil zijn hoeden terug, baas Koning Pip. 2 Het Zwammenbos: Pip huurt de Aartsmagiër in, die de hoeden zelf wil. 3 De Vrieskelder: de IJskoningin, wier hoed ook weg is maar die niet weet dat Pip hem verkocht. 4 De Vulkaan: Baron Ember, die het hele dorp geld leende en nu Gloops goud opeist. 5 De Maan: de Hoedenmaker, die elke hoed maakte en ze allemaal terug wil. **Waarheid:** de Hoedenmaker maakte ooit ook een hoed voor Gloop, en Pip hield de uitnodiging achter.
**Keuzes met gevolg:** na elke baas kiest de speler een van twee dingen (opsluiten en uitbuiten, of laten gaan / aannemen), met een echt voordeel en nadeel dat je de volgende nachten ziet. **Twee eindes:** alle hoeden houden (Koning Gloop) of teruggeven en eindelijk mee mogen doen met het feest.
Toon: droog, kort, hooguit 12 woorden per ballon, nooit meer dan 4 ballonnen achter elkaar, altijd over te slaan. Nederlands en Engels via `H.T`. Geen gedachtestreepjes.

## Nieuwe onderdelen en hun afspraken
- `H.CAST` (01-cast.js, van mij): [{id,type,hat,name:[nl,en]}].
- `H.village` (45-village.js): tekent het dorp. `{ W (wereldbreedte in px, 1600 tot 2200), FLOOR:300, init(), draw(ctx,emi,camX,t,st), drawFront(ctx,emi,camX,t,st), props:[{id,x,y,w,h,kind}] , drawProp(ctx,emi,prop,camX,t) }`. `st` = {alarm:0..1 (fakkels, rode lucht), broken:{propId:t}}. prop.kinds: house, stall, table, pie, barrel, lantern, bunting, well, stage, cart, fence, cabbage, cave. Eigen parallax. Mag H.sky niet nodig hebben.
- `H.intro` (85-intro.js): `{ init(), start(), update(dt), draw(ctx,emi), key(e,down)->bool, skip(), state }`. Tekent met H.village, H.heroart, H.gloopart (zet H.S.gloop.x/y op schermplek), H.hatart. Roept aan het eind `H.sim.endIntro({hats:[ids], teased:[castIds], pie:bool, broken:n})`.
- `H.story` (86-story.js + 52-story.css): `{ init(), update(dt), key(e)->bool, active:bool, drawWorld(ctx,emi), scene(id), chapterCard(n) }`. Zet zelf een laag in #ui. Zolang active staat het spel stil (H.paused) en vangt hij toetsen en klikken.
- `H.bossai` (89-bossai.js): `{ init(), step(h,dt,api)->bool, draw(ctx,emi) }`. Bazen zijn echte gevechten met een zichtbare waarschuwing voor elke aanval, die je kunt ontwijken door te lopen of te druipen. api: S,R,HE,alive,onFloor,hurt,hitGloop({h,dir,hats,stun,push}),spawn,entry,dropHat,combo,mood,gold,hpScale,floors,walk(h,dt),fight(h,dt).
- `mod('gloopSpeed')` (vermenigvuldiger) bestaat in de sim. Nieuwe mods of vlaggen: overleg via de tabel hieronder; de regelbouwer leest ze, de metabouwer verkoopt ze.
  mods: gloopSpeed, boostPow (1: hoe hard een val sneller laadt naast Gloop), oozeCd, slamRange, biteReach, towerPow (sterkte per hoed). vlaggen: flag_oozeblast (druipen geeft klap aan wie dichtbij is), flag_sticktrail (Gloop laat kort plakkend spoor achter), flag_hatheal (elke 10 opgeraapte hoeden een hart), flag_decoy (hoed laten vallen lokt helden), flag_guard (verdoofd raken kost geen hoeden, een keer per nacht), flag_boosttwo (je helpt ook de vallen ernaast).

## Werkregels
Alleen je eigen bestanden schrijven. Niets committen of pushen. Geen eigen agents. Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Geen em dash in teksten. `export NODE_PATH=$(npm root -g)`. De machine heeft 4 kernen en wordt met 11 bouwers gedeeld: een browser tegelijk, opdrachten korter dan een minuut, geen lange lussen. Anderen werken op hetzelfde moment in dezelfde map: gaat er iets stuk buiten jouw bestand, wacht een minuut en probeer opnieuw, repareer het niet zelf. Zelf ECHT kijken naar beelden (Read op de png), minstens drie verbeterrondes. Tests niet aanpassen om te slagen; wel aanpassen als de spelregel bewust veranderde, met reden.
Snelheid: JS per beeld samen onder 5 ms op deze machine. Tekst op scherm minstens 13 px bij 1280 breed, liever 16+.
Melding aan het eind: hooguit 15 regels: wat er is, wat getest is, wat niet werkt, wat een ander moet aansluiten.
