# Hats of the Fallen, Nachtwacht: afspraken voor alle bouwers
Doel: een prachtig browserspel in pixelkunst met veel te doen. Lees ook ONDERZOEK.md. Eerdere versies faalden omdat de speler niet snapte wat hij moest doen, het lagde, en het spel vanzelf speelde. Dus: duidelijk, vlot, en keuzes doen ertoe.

**Spel:** jij bent de baas van een kerker. Slijm Gloop bewaakt de schat. Helden lopen door jouw gangen. Je zet vallen, kiest de gang met een hendel, en Gloop hapt. Gevangen helden laten hun HOED achter; Gloop draagt ze als toren. Wie ontsnapt komt terug met een wrok en weet waar je vallen stonden.
**Verloop:** 30 nachten, 5 hoofdstukken van 6 (crypt, fungal, frost, forge, moon), elke 6e nacht een baas, daarna eindeloos. Fases `S.phase`: title, prep (vallen zetten, je ziet wie er komt), night, reward (kies 1 van 3 relikwieen, winkel), over, win.

## Techniek
- Kale JS, geen bibliotheken, geen bestanden van buiten, alles in een html via build.py. Elk bestand is een klassiek script: `'use strict'; ;(() => { ... H.naam = {...} })()`. Alleen `H` is globaal. Laadvolgorde = bestandsnaam. Lees `src/00-core.js` en `src/99-main.js` eerst.
- Scene is 640x360 pixels, vergroot door de lichtlaag. Teken op hele pixels, geen vage randen, geen `shadowBlur`, geen `filter`, geen `getImageData` per beeld.
- **Snel:** teken alles wat stilstaat een keer in een eigen canvas (`H.mk`) en kopieer dat. Figuren: beelden vooraf renderen en bewaren. Budget JS per beeld: jouw deel hooguit 1 ms (gl: 3 ms) op een gewone laptop. Geen nieuwe canvassen of gradienten per beeld.
- `ctx` = scene (wordt belicht: donker zonder licht). `emi` = wat zelf licht geeft (vuur, ogen, magie, UI-merken): niet verduisterd en krijgt gloed. Meld licht aan met `H.light(x,y,straal,[r,g,b],kracht)` tijdens het tekenen, max 48 samen: spaarzaam.
- Teken met rijke schaduw en highlights in je sprites (3 tot 5 tinten per kleur, tint verschuift naar koel in schaduw en warm in licht), donkere gekleurde omlijning (geen zwart), silhouet leesbaar op ware grootte. Licht komt van boven links als basis; de lichtlaag voegt de rest toe.
- Alles in de tijd via `H.t` (seconden) of dt. Fouten van een ander onderdeel mogen jou niet slopen: gebruik `H.fx?.x()`.
- Teksten altijd `H.T('nederlands','english')`: kort, gewone woorden, droog grappig, geen gedachtestreepjes. Ze zijn concept.
- Alleen jouw eigen bestand(en) schrijven, plus eventueel `test/<jouwnaam>*.js`. Niets committen of pushen: dat doet de hoofdmaker. Geen eigen agents starten. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.
- Testen en kijken: `node tools/shot.js /tmp/<jouwnaam>/a.png "<js>" [breedte]`. In die js kun je `H.S` zelf vullen, `H.step(1)` draait de tijd. **Kijk echt naar je beeld (Read op de png), oordeel streng en verbeter minstens drie keer.** De machine heeft 4 kernen en wordt gedeeld: een browser tegelijk per bouwer, geen lange lussen.

## Maten
Grond y=92. Gangen: vloer y in LANES (160, 228, 296), hoogte 48, x van 68 tot 486. Vijf vakken per gang op COLS (130..418), vak = lane*5+col (0..14), vak is ongeveer 56 breed. Ingang: schacht x 36..68 van y 92 naar beneden (SHAFT_X=52), helden komen boven links binnen. Rechts de schatzaal x 486..640, y 108..296, vloer 296, met ladder op x=492 van gang 0 en 1 naar de vloer. Gloop staat op GLOOP (566,296), schat rond HOARD (612,296). Onder y 304: rots, water; daar ligt de balk van de UI (onderste 52 px).
Helden zijn ongeveer 22 hoog zonder hoed (bazen 38), voeten op (x,y). Hoeden: anker is midden onderkant van de hoed, ongeveer 16 breed (tot 14 hoog).

## Toestand (sim is de baas, anderen lezen alleen)
```
H.S = { phase, night, t, gold, hearts, maxHearts, lanesOpen:1..3, route:lane, trapLimit,
  traps:[15x null of {slot,type,lvl:1..3,cd,cdMax,fired:H.t van laatste keer of -9,spin}],
  heroes:[{uid,type,boss:bool,name,title,x,y,lane,state:'enter'|'shaft'|'lane'|'ladder'|'hall'|'steal'|'flee'|'dying'|'eaten',
     dir:1|-1,hp,maxHp,walk (afgelegde px, voor loopbeeld),st:{slow,burn,freeze,stun,fly} (resterende sec),
     hat (hoed-id),visits,memory:[vakken],loot:bool,hit (H.t laatste klap),dieT (sec sinds dood),dieBy (valtype|'bite'|'slam'|'spit'),shield,phase:bool (geest)}],
  gloop:{x,y,level,mood:'idle'|'bite'|'spit'|'slam'|'happy'|'sad'|'sleep'|'shock',moodT (sec sinds start),biteCd,spitCd,slamCd,biteMax,spitMax,slamMax,hats:[ids, onder naar boven]},
  preview:[{type,hat,visits,name,title,memory,boss}], queueLeft, waveTotal, combo:{n,t}, hazard:{kind,slot?,lane?,t,warn}|null,
  relics:[ids], owned:{hatId:aantal}, unlocked:[valtypes], nemeses:[...], stats:{...}, stars:[per nacht 0..3], tut:stap|null, offer:{relics:[3 ids]}|null, endless:bool }
```
**H.sim** (90-sim.js): init, update(dt), hasSave(), newGame(), load(), save(), startNight(), retry(), nextNight(), place(slot,type), upgrade(slot), sell(slot), move(a,b), cost(type), upCost(slot), sellValue(slot), canPlace(slot,type)->null|reden, setRoute(lane), bite(), spit(x,y), slam(), pickRelic(id), info(type) voor val en held -> {name,desc,icon?,weak:[valtypes],strong:[valtypes]}.
**H.meta** (80-meta.js): init, mod(naam)->getal, relic(id)->{name,desc,rarity,icon}, rollRelics(n), skills:[{id,name,desc,max,cost(lvl),x,y,needs}], skillLvl(id), buySkill(id), essence (munt voor skills), quests:[{id,text,n,goal,reward,done}] (3 tegelijk), hat(id)->{name,desc,rarity,bonus:{mod:waarde}}, equipped:[3], equip(id,plek), hatLevel(id) (dubbele hoeden), achievements, serialize()/restore(o), reset().
mod-namen: vermenigvuldigers standaard 1: dmgAll, dmg_<val>, cdAll, goldMul, biteDmg, biteCd, spitCd, slamCd, slowPow, burnPow, freezeDur, heroSpeed, comboMul, refund, price. Optellers standaard 0: startGold, hearts, trapSlots, chain, luckHat, rareHero, interest, combo_*.
**Tekenen:** H.sky{init,setBiome(b),draw(ctx,emi)}; H.dungeon{init,setBiome,drawBack(ctx,emi),drawFront}; H.trapart{init,draw(ctx,emi,trap),drawFront,icon(type,lvl)->canvas 24x24}; H.heroart{init,draw(ctx,emi,hero),portrait(type,hat)->canvas 32x32}; H.hatart{init,draw(ctx,id,x,y,opt{flip,rot}),icon(id)->canvas 24x24}; H.gloopart{init,update,draw(ctx,emi,gloop)}; H.fx{init,update,draw,burst(kind,x,y,opt),text(x,y,str,kleur,groot),coins(x,y,n)}; H.gl{init(canvas),present(scene,emi)}; H.audio{init,setBiome,sfx(naam),music(bool)}; H.ui{init,update(dt),drawWorld(ctx,emi)}.
**Gebeurtenissen** (H.on/H.emit): heroSpawn{h}, heroHit{h,dmg,by,crit}, heroDeath{h,by,gold}, heroDodge{h,slot}, heroEscape{h}, heroSteal{h}, trapFire{tr,h}, trapPlace{tr}, trapUpgrade{tr}, trapSell{slot,type}, gold{x,y,n}, bite{hit}, spit{x,y}, slam{}, nightStart{night}, nightEnd{win,stars}, bossSpawn{h}, bossDeath{h}, hatGet{id,x,y,fresh}, relicPick{id}, unlock{type}, route{lane}, combo{n,x,y,name}, hazard{kind,...}, quest{q}, skill{id}, ui{name}, over{}, win{}.

## Regels van het spel
Vallen: spikes (schade), spring (gooit held terug naar vorig vak), glue (houdt 2 s vast; brandt met vuur), fire (brandschade over tijd), frost (bevriest; volgende klap dubbel), axe (zware zwaai over iedereen in het vak, traag), mimic (kist, hapt zwakke held en pakt gierige), tesla (springt over op 3 helden, extra op bevroren), portal (naar begin van gang), magnet (rukt metaal en hoed af: held zonder pantser). Combinaties hebben een naam en geven bonus.
Helden: peasant (gewoon), thief (snel, springt over spikes), knight (pantser, metaal), mage (schild tegen vuur en vorst, teleporteert een keer), bard (maakt groep sneller), priest (geneest), dwarf (maakt een val even stuk), ranger (ontwijkt spring en glue), barbarian (veel leven, sneller als gewond), ghost (alleen vuur, vorst, tesla, Gloop), pirate (steelt dubbel), alchemist (immuun glue, drankje), ninja (ontwijkt eerste klap), tourist (veel goud, maakt foto's). Bazen: kingpip, frostqueen, baronember, archmage, hatmaker, elk met eigen truc.
Nieuwe regel per hoofdstuk: crypt basis en hendel; fungal: springpaddenstoelen (hazard spore: klik om slaapwolk los te laten); frost: ijsvloer, helden glijden sneller maar vallen knallen harder; forge: lavagolf die jij kunt laten komen; moon: maan wisselt gangen om.
