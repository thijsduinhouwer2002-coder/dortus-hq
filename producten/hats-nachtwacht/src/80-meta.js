'use strict'
/* H.meta: relikwieen, vaardigheden, hoeden, opdrachten, prestaties, dagelijkse uitdaging.

=== VLAGGEN === H.meta.mod('flag_xxx') geeft 0 of 1. De spelregels (90-sim.js) voeren ze uit.
 flag_firespread   Raakt een vuurval een held, dan branden ook alle helden in het volgende vak (col+1, zelfde gang; laatste vak: het vorige).
 flag_freebite     Elke 3e hap van Gloop die raakt, kost geen wachttijd (biteCd blijft 0).
 flag_gluegold     Elke held die in de lijm vastplakt, laat meteen 2 goud vallen (hooguit 1 keer per held per lijmval).
 flag_axewide      De bijl raakt ook helden in de vakken links en rechts, voor de helft van de schade.
 flag_frostshatter Wordt een bevroren held gevangen, dan bevriezen helden binnen 60 pixels in dezelfde gang 1 s.
 flag_springdomino Een held die door de springveer wordt teruggegooid, geeft elke held waar hij overheen vliegt 8 schade en 0,5 s verdoving.
 flag_spikefinish  Prikkers doen dubbele schade op helden met minder dan de helft van hun leven.
 flag_mimichungry  De kist heeft geen wachttijd na een hap die een held vangt.
 flag_teslacharge  Schiet de tesla, dan gaat er 1 s wachttijd af van de vallen in de vakken links en rechts.
 flag_portalforget Een held die door de poort gaat, vergeet al je vallen (memory = []) en gaat 3 s half zo snel.
 flag_magnetgold   De magneet trekt 3 goud uit elke held die hij raakt (hooguit 1 keer per held per magneet).
 flag_spitsticky   Wie door Gloops spuug geraakt wordt, plakt vast (geen effect op bazen). Moet langer duren dan de verdoving van spuug zelf (1,9 s), anders merk je er niets van.
 flag_slamreload   Na een dreun van Gloop zijn alle vallen in de gang waar Gloop staat meteen klaar.
 flag_bitelow      Een hap slikt elke gewone held met minder dan 12% leven (K.swallow in de sim) in een keer door (geen bazen).
 flag_alarm        Steelt een held (heroSteal), dan zijn alle vallen meteen klaar.
 flag_secondheart  Het eerste hart dat je elke nacht zou verliezen, telt niet.
 flag_oozeblast    Komt Gloop uit een vloer of plafond, dan krijgt wie dichtbij staat een klap en 0,6 s verdoving.
 flag_sticktrail   Gloop laat in de gangen 3 s slijm achter; helden lopen daar trager.
 flag_hatheal      Elke 10e hoed die Gloop zelf opraapt geeft een hart terug.
 flag_decoy        Helden blijven 1,4 s staan bij een hoed op de grond.
 flag_guard        De eerste klap die Gloop per nacht krijgt, kost geen hoeden.
 flag_boosttwo     Naast een val staan helpt ook de vallen links en rechts ervan.

=== MODS === altijd via H.meta.mod(naam), elke keer vers opvragen: sommige veranderen midden in de nacht.
 Keer (standaard 1): dmgAll (schade van alle vallen), dmg_<val> (extra keer dmgAll), cdAll (wachttijd vallen, lager is sneller), goldMul (goud van gevangen helden),
   biteDmg (schade van hap, spuug EN dreun), biteCd, spitCd, slamCd, slowPow (hoe lang lijm en vertraging duren), burnPow (brandschade), freezeDur, heroSpeed (loopsnelheid),
   comboMul (bonus van combinaties), refund (keer sellValue), price (prijs van vallen en verbeteren),
   gloopSpeed (loopsnelheid), boostPow (hoeveel sneller een val laadt waar Gloop naast staat), oozeCd (rust tussen twee keer druipen), slamRange, biteReach (bereik), towerPow (extra schade per hoed in de toren).
 Plus (standaard 0): startGold, hearts (extra maxHearts, kan negatief), trapSlots (bij trapLimit), chain (extra sprongen tesla), luckHat (0,1 = 10% extra kans op een hoed),
   rareHero (0,1 = 10% extra kans op een bijzondere held), interest (0,1 = 10% rente over S.gold na een gewonnen nacht, hooguit 40 goud),
   combo_time (extra seconden waarin een combinatie doortelt), combo_gold (goud per combinatie).
 hearts en trapSlots opnieuw uitrekenen bij nightStart, relicPick en skill.

=== WIE DOET WAT ===
 META is de baas over H.S.owned: sim telt NIET op, maar stuurt hatGet{id,x,y,fresh}; H.S.owned is een kopie die META ververst. fresh = !H.S.owned[id] voor het sturen.
 META geeft zelf essence (vangst 1, baas 10, sterren, opdrachten, prestaties). Sim hoeft bij 'quest' niets te doen.
 Sim is de baas over S.relics (pickRelic zet id erin en stuurt relicPick). Sim.save bewaart H.meta.serialize(), sim.load roept H.meta.restore(o).
 newGame roept NIET reset() aan: hoeden, vaardigheden en prestaties blijven, daarom speel je nog een keer. reset() wist echt alles.
 rollRelics(n) kan minder dan n geven als er weinig bruikbaars over is (zonder vallen, of ver in de eindeloze modus): leeg = sla de keuze over.
 Stijlen: relic.style = trap|fight|hat|gamble, H.meta.styles = [{id,name,n,active,desc}], H.meta.style = grootste stijl. Vanaf 3 relikwieen van je grootste stijl telt een bonus mee.
 Sets en hoeden met een vlag: set.flagText is de zin erbij (describe() slaat vlaggen over).
 Extra tellers komen uit ooze, heroSwing{hit:false}, gloopHit, hatGrab, hatBack, introEnd{village:{teased,pie,broken}}, storyChoice{id,pick}, combo{id}, S.gloop.walk en S.story.choices.
 Dagelijkse uitdaging: H.meta.startDaily() voor sim.newGame(), H.meta.endDaily() bij terug naar titel of gewoon spel. H.meta.daily = {seed,mutator,...}|null. H.meta.dailySeed() is het zaad.
 skills: cost(lvl) = prijs om van lvl naar lvl+1 te gaan; needs = ids die allemaal minstens niveau 1 moeten zijn.
 bite{hit,auto:true} (Gloop hapt vanzelf) en trapFire{miss:true} tellen niet mee.
 Extra gebeurtenis van META: achieve{a} bij een prestatie. relic.icon is een woord: een valtype of bite spit slam coin heart hat clock slot dice boot star combo.
*/
;(() => {
  const T = p => H.T(p[0], p[1]), has = (o, k) => Object.prototype.hasOwnProperty.call(o, k)
  const map = () => Object.create(null)

  // ---------- mods ----------
  const ADD = { startGold: [0, 400], hearts: [-2, 6], trapSlots: [-2, 7], chain: [0, 6], luckHat: [0, .6], rareHero: [0, .5], interest: [0, .25], combo_time: [0, 6], combo_gold: [0, 20], hatPow: [0, 1] }
  const MUL = { dmgAll: [.4, 3.5], cdAll: [.4, 1.8], goldMul: [.4, 3], biteDmg: [.4, 4], biteCd: [.3, 2.2], spitCd: [.3, 2.2], slamCd: [.3, 2.2], slowPow: [.5, 2.5], burnPow: [.4, 3], freezeDur: [.5, 2.5], heroSpeed: [.5, 1.5], comboMul: [.5, 3.5], refund: [.5, 1.6], price: [.5, 1.6], gloopSpeed: [.6, 1.8], boostPow: [.5, 3], oozeCd: [.3, 2], slamRange: [.6, 2], biteReach: [.7, 1.8], towerPow: [0, 5] }
  for (const t of H.TRAPS) MUL['dmg_' + t] = [.5, 3]
  const TN = { spikes: ['prikkers', 'spikes'], spring: ['springveer', 'spring'], glue: ['lijm', 'glue'], fire: ['vuurmond', 'fire vent'], frost: ['vrieskist', 'frost vent'], axe: ['bijl', 'axe'], mimic: ['bijtkist', 'mimic'], tesla: ['bliksemspoel', 'tesla coil'], portal: ['poort', 'portal'], magnet: ['magneet', 'magnet'] }
  const TXT = {
    dmgAll: ['schade van vallen', 'trap damage'], cdAll: ['wachttijd van vallen', 'trap cooldown'], goldMul: ['goud', 'gold'],
    biteDmg: ['schade van Gloop', 'Gloop damage'], biteCd: ['wachttijd van happen', 'bite cooldown'], spitCd: ['wachttijd van spugen', 'spit cooldown'], slamCd: ['wachttijd van dreunen', 'slam cooldown'],
    slowPow: ['plaktijd', 'sticky time'], burnPow: ['brandschade', 'burn damage'], freezeDur: ['vriestijd', 'freeze time'], heroSpeed: ['snelheid van helden', 'hero speed'],
    comboMul: ['bonus van combinaties', 'combo bonus'], refund: ['goud bij verkopen', 'gold when selling'], price: ['prijs van vallen', 'trap prices'],
    startGold: ['goud bij de start', 'starting gold'], hearts: ['hart', 'heart'], trapSlots: ['plek voor een val', 'trap slot'], chain: ['sprong van de bliksem', 'tesla jump'],
    luckHat: ['hoedenkans', 'hat chance'], rareHero: ['zeldzame helden', 'rare heroes'], interest: ['rente na elke gewonnen nacht', 'interest after each won night'],
    combo_time: ['s tijd voor combinaties', 's combo time'], combo_gold: ['goud per combinatie', 'gold per combo'], hatPow: ['kracht van je hoeden', 'hat bonus power'],
    gloopSpeed: ['loopsnelheid', 'walking speed'], boostPow: ['laadhulp van Gloop', 'Gloop reload help'], oozeCd: ['wachttijd van druipen', 'ooze cooldown'], slamRange: ['dreunbereik', 'slam range'], biteReach: ['hapbereik', 'bite reach'], towerPow: ['schade per hoed', 'damage per hat']
  }
  for (const t in TN) TXT['dmg_' + t] = ['schade van de ' + TN[t][0], TN[t][1] + ' damage']
  const MANY = { hearts: ['harten', 'hearts'], trapSlots: ['plekken voor een val', 'trap slots'], chain: ['sprongen van de bliksem', 'tesla jumps'] }
  const PCT = { luckHat: 1, rareHero: 1, interest: 1, hatPow: 1 }
  const sg = v => (v < 0 ? '-' : '+') + Math.abs(v)
  const describe = m => Object.keys(m).filter(k => !k.startsWith('flag_')).map(k => {
    const v = m[k], w = T(MANY[k] && Math.abs(v) !== 1 ? MANY[k] : TXT[k])
    return has(ADD, k) ? (PCT[k] ? sg(Math.round(v * 100)) + '% ' : sg(Math.round(v * 10) / 10).replace('.', H.T(',', '.')) + ' ') + w : sg(Math.round((v - 1) * 100)) + '% ' + w
  }).join(', ')

  // ---------- omstandigheden voor relikwieen die meebewegen ----------
  const at = map(), now = () => Number.isFinite(H.S?.t) ? H.S.t : H.t
  const within = (k, s) => { const d = now() - (at[k] ?? -999); return d >= 0 && d < s && H.S?.phase === 'night' }
  const nTraps = () => { let n = 0; for (const t of H.S?.traps || []) if (t) n++; return n }
  const nKinds = () => { let b = 0, n = 0; for (const t of H.S?.traps || []) if (t) { const i = 1 << H.TRAPS.indexOf(t.type); if (!(b & i)) { b |= i; n++ } } return n }
  const openLanes = () => H.clamp(H.S?.lanesOpen || 1, 1, 3)

  // ---------- relikwieen ----------
  // [id, zeldzaamheid 0..2, icoon, val die er moet staan, naam, tekst, {mods}, {mod: functie}]. Hele omschrijving hooguit 14 woorden (test telt mee).
  const gl = () => H.S?.gloop || {}, tower = () => gl().hats?.length || 0, kindsOwned = () => ownedN
  const looted = () => { for (const h of H.S?.heroes || []) if (h.loot && h.hp > 0) return true; return false }
  const coin = () => H.hash((+H.S?.seed || 0) % 9973 + (H.S?.night || 1) * 17 + (H.S?.tries || 0) * 5) < .5 // vast per nacht, dus ook na opslaan hetzelfde
  const R = [
    // spelregels (vlaggen)
    ['firespread', 1, 'fire', 'fire', ['Brandstapel', 'Spreading Embers'], ['Je vuurmond steekt ook het volgende vak aan. Delen is lief.', 'Your fire vent also burns the next tile. Sharing is caring.'], { flag_firespread: 1 }],
    ['freebite', 2, 'bite', null, ['Derde Kies', 'Third Molar'], ['Elke derde rake hap heeft geen wachttijd. Tellen is ook sport.', 'Every third bite that hits has no cooldown. Counting is a sport.'], { flag_freebite: 1 }],
    ['gluegold', 0, 'glue', 'glue', ['Plakgeld', 'Sticky Cash'], ['Wie in je lijm plakt, verliest 2 goud. En een schoen.', 'Heroes stuck in glue drop 2 gold. And a shoe.'], { flag_gluegold: 1 }],
    ['axewide', 1, 'axe', 'axe', ['Te Lange Steel', 'Overlong Handle'], ['Je bijl raakt ook de vakken ernaast, voor 50% van de schade.', 'Your axe also hits the tiles beside it, for 50% damage.'], { flag_axewide: 1 }],
    ['frostshatter', 1, 'frost', 'frost', ['Splintervorst', 'Shatterfrost'], ['Vang je een bevroren held, dan bevriest wie vlakbij staat 1 seconde.', 'Catch a frozen hero and those close by freeze for 1 second.'], { flag_frostshatter: 1 }],
    ['springdomino', 1, 'spring', 'spring', ['Dominoveer', 'Domino Spring'], ['Wie wegvliegt van je springveer, raakt en verdooft iedereen onderweg.', 'Heroes thrown by your spring hit and stun everyone on the way.'], { flag_springdomino: 1 }],
    ['spikefinish', 0, 'spikes', 'spikes', ['Laatste Punt', 'Final Point'], ['Prikkers doen dubbele schade op helden met minder dan half leven.', 'Spikes deal double damage to heroes below half life.'], { flag_spikefinish: 1 }],
    ['mimichungry', 2, 'mimic', 'mimic', ['Nooit Vol', 'Never Full'], ['Slikt je bijtkist een held door, dan kan hij meteen weer happen.', 'When your mimic swallows a hero, it can snap again at once.'], { flag_mimichungry: 1 }],
    ['teslacharge', 1, 'tesla', 'tesla', ['Oplader', 'Charger'], ['Schiet je bliksemspoel, dan wachten de vallen ernaast 1 seconde minder.', 'When your tesla fires, the traps beside it wait 1 second less.'], { flag_teslacharge: 1 }],
    ['portalforget', 1, 'portal', 'portal', ['Gat in het Geheugen', 'Memory Hole'], ['Wie door je poort gaat, vergeet je vallen en loopt 3 seconden traag.', 'Your portal makes heroes forget your traps and walk slowly for 3 seconds.'], { flag_portalforget: 1 }],
    ['magnetgold', 0, 'magnet', 'magnet', ['Zakkenroller', 'Pickpocket'], ['Je magneet trekt 3 goud uit elke held. Goud is niet magnetisch. Sst.', 'Your magnet pulls 3 gold from each hero. Gold is not magnetic. Hush.'], { flag_magnetgold: 1 }],
    ['spitsticky', 1, 'spit', null, ['Plakspuug', 'Sticky Spit'], ['Spuug plakt helden vast. Bazen niet.', 'Spit glues heroes down. Not bosses.'], { flag_spitsticky: 1, spitCd: .8 }],
    ['slamreload', 2, 'slam', null, ['Uit en Weer Aan', 'Off and On Again'], ['Na een dreun zijn alle vallen in de gang van Gloop meteen klaar.', 'After a slam, all traps in the tunnel Gloop is in are ready.'], { flag_slamreload: 1 }],
    ['bitelow', 1, 'bite', null, ['Restjes', 'Leftovers'], ['Een hap slikt helden met minder dan 12% leven door. Bazen niet.', 'A bite swallows heroes below 12% life whole. Not bosses.'], { flag_bitelow: 1 }],
    ['alarm', 1, 'clock', null, ['Alarmbel', 'Alarm Bell'], ['Steelt een held, dan zijn al je vallen meteen klaar.', 'When a hero steals, all your traps are ready at once.'], { flag_alarm: 1 }],
    ['secondheart', 2, 'heart', null, ['Reservehart', 'Spare Heart'], ['Het eerste hart dat je elke nacht verliest, telt niet.', 'The first heart you lose each night does not count.'], { flag_secondheart: 1 }],
    ['oozeblast', 2, 'slam', null, ['Natte Landing', 'Wet Landing'], ['Druipen geeft wie dichtbij staat een klap en 0,6 seconde verdoving.', 'Oozing hits everyone close by and stuns them for 0.6 seconds.'], { flag_oozeblast: 1 }],
    ['sticktrail', 1, 'glue', null, ['Slijmspoor', 'Slime Trail'], ['Gloop laat 3 seconden slijm achter. Helden lopen daar 45% langzamer.', 'Gloop leaves slime for 3 seconds. Heroes walk 45% slower on it.'], { flag_sticktrail: 1 }],
    ['hatheal', 2, 'heart', null, ['Hoed op je Hart', 'Hats and Hearts'], ['Elke 10 hoeden die je zelf opraapt, geven 1 hart terug.', 'Every 10 hats you pick up yourself give back 1 heart.'], { flag_hatheal: 1 }],
    ['decoy', 1, 'hat', null, ['Lokhoed', 'Bait Hat'], ['Helden blijven 1,4 seconden staan kijken bij een hoed op de grond.', 'Heroes stop for 1.4 seconds to look at a hat on the floor.'], { flag_decoy: 1 }],
    ['guard', 1, 'hat', null, ['Kinband', 'Chin Strap'], ['De eerste klap die Gloop elke nacht krijgt, kost geen hoeden.', 'The first hit Gloop takes each night costs no hats.'], { flag_guard: 1 }],
    ['boosttwo', 2, 'clock', null, ['Lange Armen', 'Long Arms'], ['Sta je bij een val, dan laden ook de vallen ernaast sneller.', 'Stand by a trap and the traps beside it reload faster too.'], { flag_boosttwo: 1 }],
    // meebewegend: vallen
    ['emptiness', 1, 'slot', null, ['Minder is Meer', 'Less is More'], ['Elk leeg vak in een open gang: +4% schade van vallen.', 'Each empty tile in an open tunnel: +4% trap damage.'], {}, { dmgAll: () => 1 + .04 * Math.max(0, openLanes() * 5 - nTraps()) }],
    ['solitude', 2, 'star', null, ['Vier Vrienden', 'Four Friends'], ['Staan er hooguit 4 vallen, dan doen ze +80% schade.', 'With 4 traps or fewer, they deal +80% damage.'], {}, { dmgAll: () => nTraps() <= 4 ? 1.8 : 1 }],
    ['earlybird', 0, 'clock', null, ['Goed Begin', 'Good Start'], ['De eerste 15 seconden van de nacht: -40% wachttijd van vallen.', 'The first 15 seconds of the night: -40% trap cooldown.'], {}, { cdAll: () => within('night', 15) ? .6 : 1 }],
    ['snowball', 1, 'combo', null, ['Sneeuwbal', 'Snowball'], ['Na een combinatie: 3 seconden +50% schade van vallen.', 'After a combo: 3 seconds of +50% trap damage.'], {}, { dmgAll: () => within('combo', 3) ? 1.5 : 1 }],
    ['variety', 1, 'dice', null, ['Gemengde Schaal', 'Mixed Platter'], ['Elke soort val die staat: +4% schade van vallen.', 'Each kind of trap you have placed: +4% trap damage.'], {}, { dmgAll: () => 1 + .04 * nKinds() }],
    ['specialist', 1, 'star', null, ['Vakidioot', 'One Trick'], ['Staan er hooguit 2 soorten vallen, dan -30% wachttijd van vallen.', 'With 2 kinds of trap or fewer: -30% trap cooldown.'], {}, { cdAll: () => nKinds() <= 2 ? .7 : 1 }],
    ['fullhouse', 0, 'slot', null, ['Vol Huis', 'Full House'], ['Staan er 8 of meer vallen, dan -15% wachttijd van vallen.', 'With 8 traps or more: -15% trap cooldown.'], {}, { cdAll: () => nTraps() >= 8 ? .85 : 1 }],
    ['railway', 1, 'boot', null, ['Wisselstoring', 'Signal Failure'], ['Haal je de hendel over, dan lopen helden 4 seconden 35% langzamer.', 'Pull the lever and heroes walk 35% slower for 4 seconds.'], {}, { heroSpeed: () => within('route', 4) ? .65 : 1 }],
    ['nextdoor', 1, 'star', null, ['Toezicht', 'Supervision'], ['Staat Gloop naast een val, dan doen alle vallen +30% schade.', 'While Gloop stands by a trap, all traps deal +30% damage.'], {}, { dmgAll: () => gl().boost >= 0 ? 1.3 : 1 }],
    ['fasting', 1, 'clock', null, ['Nuchter', 'Empty Stomach'], ['Heeft Gloop 6 seconden niets gehapt, dan +35% schade van vallen.', 'After 6 seconds without a bite that hits: +35% trap damage.'], {}, { dmgAll: () => within('bite', 6) ? 1 : 1.35 }],
    // meebewegend: Gloop
    ['aftertaste', 1, 'bite', null, ['Nasmaak', 'Aftertaste'], ['Na een rake hap: 4 seconden -35% wachttijd van vallen.', 'After a bite that hits: 4 seconds of -35% trap cooldown.'], {}, { cdAll: () => within('bite', 4) ? .65 : 1 }],
    ['aftershock', 0, 'slam', null, ['Naschok', 'Aftershock'], ['Na een dreun lopen alle helden 5 seconden 30% langzamer.', 'After a slam, all heroes walk 30% slower for 5 seconds.'], {}, { heroSpeed: () => within('slam', 5) ? .7 : 1 }],
    ['tasting', 0, 'spit', null, ['Voorproefje', 'Appetizer'], ['Na spugen: 4 seconden +40% schade van Gloop.', 'After spitting: 4 seconds of +40% Gloop damage.'], {}, { biteDmg: () => within('spit', 4) ? 1.4 : 1 }],
    ['divebite', 1, 'bite', null, ['Duikhap', 'Dive Bite'], ['Na druipen: 3 seconden +40% schade van Gloop.', 'After oozing: 3 seconds of +40% Gloop damage.'], {}, { biteDmg: () => within('ooze', 3) ? 1.4 : 1 }],
    ['counter', 1, 'boot', null, ['Mis Poes', 'Swing and a Miss'], ['Ontwijk een klap: 4 seconden halve wachttijd van happen, +25% snelheid.', 'Dodge a hit: 4 seconds of half bite cooldown and +25% speed.'], {}, { biteCd: () => within('dodge', 4) ? .5 : 1, gloopSpeed: () => within('dodge', 4) ? 1.25 : 1 }],
    ['sorelump', 0, 'bite', null, ['Boze Bult', 'Angry Bump'], ['Word je geraakt, dan 6 seconden +40% schade van Gloop.', 'After you get hit: 6 seconds of +40% Gloop damage.'], {}, { biteDmg: () => within('smack', 6) ? 1.4 : 1 }],
    ['grudge', 0, 'bite', null, ['Lange Tenen', 'Sore Loser'], ['Is er deze nacht gestolen, dan -40% wachttijd van happen.', 'If a hero stole this night: -40% bite cooldown.'], {}, { biteCd: () => within('steal', 1e6) ? .6 : 1 }],
    // meebewegend: hoeden
    ['towerpride', 1, 'hat', null, ['Hoge Toren', 'Tall Tower'], ['Elke hoed in je toren: +3% schade van Gloop, tot +40%.', 'Each hat in your tower: +3% Gloop damage, up to +40%.'], {}, { biteDmg: () => 1 + Math.min(.4, .03 * tower()) }],
    ['doublebrim', 1, 'hat', null, ['Dubbele Rand', 'Double Brim'], ['Elke hoed in je toren: +3% schade van vallen, tot +40%.', 'Each hat in your tower: +3% trap damage, up to +40%.'], {}, { dmgAll: () => 1 + Math.min(.4, .03 * tower()) }],
    ['magpie', 0, 'hat', null, ['Ekster', 'Magpie'], ['Na oprapen: 5 seconden +30% snelheid van Gloop, -30% wachttijd van vallen.', 'After grabbing a hat: 5 seconds of +30% speed, -30% trap cooldown.'], {}, { gloopSpeed: () => within('grab', 5) ? 1.3 : 1, cdAll: () => within('grab', 5) ? .7 : 1 }],
    ['collector', 0, 'coin', null, ['Hoedenbeurs', 'Hat Fair'], ['Elke 4 soorten hoeden in je kast: +5% goud van helden.', 'Each 4 kinds of hat you own: +5% gold from heroes.'], {}, { goldMul: () => 1 + .05 * Math.floor(kindsOwned() / 4) }],
    ['hatstand', 1, 'hat', null, ['Kapstok', 'Hat Stand'], ['Elke hoed die je Gloop opzet in de kast: +9% schade van vallen.', 'Each hat Gloop wears from your collection: +9% trap damage.'], {}, { dmgAll: () => 1 + .09 * equipped.filter(Boolean).length }],
    // meebewegend: gokken
    ['laststand', 1, 'heart', null, ['Koud Zweet', 'Cold Sweat'], ['Met nog 1 hart: +40% schade van vallen en van Gloop.', 'At 1 heart: +40% trap damage and Gloop damage.'], {}, { dmgAll: () => H.S?.hearts === 1 ? 1.4 : 1, biteDmg: () => H.S?.hearts === 1 ? 1.4 : 1 }],
    ['hoarder', 1, 'coin', null, ['Slapend Geld', 'Sleeping Money'], ['Elke 50 goud die je bewaart: +4% schade van vallen, tot +40%.', 'Each 50 gold you keep: +4% trap damage, up to +40%.'], {}, { dmgAll: () => 1 + Math.min(.4, .04 * Math.floor(Math.max(0, +H.S?.gold || 0) / 50)) }],
    ['lastcoin', 1, 'coin', null, ['Blut', 'Flat Broke'], ['Heb je minder dan 40 goud, dan -30% wachttijd van vallen.', 'With less than 40 gold: -30% trap cooldown.'], {}, { cdAll: () => (+H.S?.gold || 0) < 40 ? .7 : 1 }],
    ['coinflip', 1, 'dice', null, ['Kop of Munt', 'Heads or Tails'], ['Elke nacht een muntje: +70% of -20% schade van vallen.', 'A coin toss each night: +70% or -20% trap damage.'], {}, { dmgAll: () => coin() ? 1.7 : .8 }],
    ['thrill', 1, 'dice', null, ['Houd de Dief', 'Stop, Thief'], ['Loopt er iemand met je goud: +40% schade en +40% snelheid voor Gloop.', 'While someone carries your gold: Gloop gets +40% damage and +40% speed.'], {}, { biteDmg: () => looted() ? 1.4 : 1, gloopSpeed: () => looted() ? 1.4 : 1 }],
    // ruil: iets erbij, iets eraf (tekst met getallen komt uit de mods zelf)
    ['glassteeth', 2, 'heart', null, ['Glazen Gebit', 'Glass Teeth'], ['Niet laten vallen.', 'Do not drop.'], { dmgAll: 1.5, biteDmg: 1.4, hearts: -1 }],
    ['thinwalls', 2, 'clock', null, ['Kaartenhuis', 'House of Cards'], ['Niet niezen.', 'Do not sneeze.'], { cdAll: .65, hearts: -1 }],
    ['doublenothing', 1, 'dice', null, ['Dubbel of Niets', 'Double or Nothing'], ['Gloop kan niet tellen, wel gokken.', 'Gloop cannot count, but it can gamble.'], { goldMul: 1.7, hearts: -1 }],
    ['mortgage', 1, 'coin', null, ['Hypotheek', 'Mortgage'], ['Lees de kleine letters.', 'Read the small print.'], { startGold: 150, price: 1.25 }],
    ['soloact', 1, 'bite', null, ['Zelf Doen', 'Do It Yourself'], ['Personeel is duur.', 'Staff is expensive.'], { biteDmg: 1.4, gloopSpeed: 1.25, dmgAll: .8 }],
    ['foreman', 2, 'clock', null, ['Opzichter', 'Overseer'], ['Wijst graag.', 'Likes pointing.'], { boostPow: 1.9, dmgAll: 1.25, biteDmg: .6 }],
    ['oilcan', 0, 'clock', null, ['Oliekan', 'Oil Can'], ['Alles loopt gesmeerd.', 'A smooth operation.'], { boostPow: 1.5 }],
    ['slippery', 0, 'boot', null, ['Ingezeept', 'Soaped Up'], ['Gloop glijdt. Met opzet.', 'Gloop slides. On purpose.'], { gloopSpeed: 1.25 }],
    ['drainpipe', 0, 'boot', null, ['Regenpijp', 'Drainpipe'], ['Naar beneden gaat vanzelf.', 'Down is the easy part.'], { oozeCd: .5, biteDmg: 1.1 }],
    ['longneck', 0, 'bite', null, ['Rekbaar', 'Stretchy'], ['Hij komt overal bij.', 'It can reach anything.'], { biteReach: 1.35 }],
    ['bellyflop', 1, 'slam', null, ['Bommetje', 'Cannonball'], ['Niet rennen bij het bad.', 'No running by the pool.'], { slamRange: 1.5, slamCd: 1.15 }],
    ['heavyfeet', 1, 'boot', null, ['Betonnen Bodem', 'Concrete Bottom'], ['Zwaar.', 'Heavy.'], { biteDmg: 1.35, slamRange: 1.4, gloopSpeed: .8 }],
    ['starch', 0, 'hat', null, ['Stijfsel', 'Starch'], ['Nu staan ze rechtop.', 'Now they stand up straight.'], { towerPow: 1.7 }],
    ['topheavy', 1, 'hat', null, ['Topzwaar', 'Top Heavy'], ['Bukken bij de deur.', 'Mind the door.'], { towerPow: 2.8, gloopSpeed: .85 }],
    ['auction', 0, 'coin', null, ['Veiling', 'Auction'], ['Eenmaal, andermaal, blub.', 'Going once, going twice, blub.'], { goldMul: 1.15, luckHat: .08 }],
    ['fashion', 1, 'hat', null, ['Modeshow', 'Fashion Show'], ['Mooi is duur.', 'Beauty costs.'], { luckHat: .15, rareHero: .15, price: 1.12 }],
    ['slowcook', 1, 'fire', 'fire', ['Sudderpan', 'Slow Cooker'], ['Laag vuur, lange avond.', 'Low heat, long evening.'], { burnPow: 1.7, dmg_spikes: .8 }],
    ['heavyaxe', 1, 'axe', 'axe', ['Te Zware Bijl', 'Too Heavy Axe'], ['Gaat maar een kant op.', 'Only goes one way.'], { dmg_axe: 1.8, cdAll: 1.08 }],
    ['bigbelly', 1, 'bite', null, ['Grote Hap', 'Big Bite'], ['Eerst kauwen.', 'Chew first.'], { biteDmg: 1.4, biteReach: 1.25, biteCd: 1.2 }],
    ['nibbler', 0, 'bite', null, ['Knabbelaar', 'Nibbler'], ['Kleine hapjes, geen pauze.', 'Tiny bites, no breaks.'], { biteCd: .55, biteDmg: .7 }],
    ['redcarpet', 1, 'coin', null, ['Rode Loper', 'Red Carpet'], ['Rijke gasten.', 'Rich guests.'], { rareHero: .15, goldMul: 1.25, heroSpeed: 1.1 }],
    ['bargainbin', 0, 'coin', null, ['Koopjesbak', 'Bargain Bin'], ['Licht beschadigd.', 'Slightly damaged.'], { price: .7, dmgAll: .92 }],
    ['piggybank', 1, 'coin', null, ['Spaarvarken', 'Piggy Bank'], ['Oink.', 'Oink oink.'], { interest: .1, goldMul: .85 }],
    ['returns', 0, 'coin', null, ['Bonnetje Bewaard', 'Kept the Receipt'], ['Verbouwen mag. Elke nacht.', 'Rebuild all you like.'], { refund: 1.4, price: .95 }],
    ['cramped', 1, 'slot', null, ['Volgestouwd', 'Crammed'], ['Past nog wel.', 'It still fits.'], { trapSlots: 2, dmgAll: .92 }],
    ['syrup', 0, 'glue', 'glue', ['Stroopvat', 'Barrel of Syrup'], ['Ruikt naar pannenkoek. Voelt als maandag.', 'Smells like pancakes. Feels like Monday.'], { slowPow: 1.4 }],
    ['freezer', 0, 'frost', 'frost', ['IJslolly', 'Ice Lolly'], ['Smaak: ridder.', 'Flavour: knight.'], { freezeDur: 1.45 }],
    ['extension', 1, 'tesla', 'tesla', ['Verlengsnoer', 'Extension Cord'], ['Niet goedgekeurd.', 'Not approved.'], { chain: 2, dmg_tesla: .85 }],
    ['neighbours', 1, 'combo', null, ['Goede Buren', 'Good Neighbours'], ['Samen sterk, alleen niks.', 'Strong together, nothing alone.'], { comboMul: 1.6, dmgAll: .92 }],
    ['hatrod', 0, 'hat', null, ['Hoedenhengel', 'Hat Rod'], ['Je vangt er alles mee, behalve vis.', 'Catches everything but fish.'], { luckHat: .15 }],
    ['metronome', 0, 'combo', null, ['Metronoom', 'Metronome'], ['Tik. Tak. Au.', 'Tick. Tock. Ouch.'], { combo_time: 1.5, combo_gold: 3 }],
    ['spareslime', 0, 'heart', null, ['Potje Slijm', 'Jar of Slime'], ['Voor noodgevallen. Of op brood.', 'For emergencies. Or on toast.'], { hearts: 1, goldMul: .92 }],
    ['heavybottom', 1, 'slam', null, ['Zware Kont', 'Heavy Bottom'], ['Zitten is ook aanvallen.', 'Sitting is also attacking.'], { slamCd: .5, biteCd: 1.2 }],
    ['cherrypits', 0, 'spit', null, ['Kersenpitten', 'Cherry Pits'], ['Gloop won ooit een wedstrijd.', 'Gloop once won a contest.'], { spitCd: .5, biteDmg: .88 }]
  ]
  // speelstijlen: elk relikwie hoort bij een stijl; vanaf 3 van je grootste stijl telt een bonus per relikwie mee (tot 10)
  const STYLE = {
    trap: 'firespread gluegold axewide frostshatter springdomino spikefinish mimichungry teslacharge portalforget magnetgold sticktrail boosttwo emptiness solitude earlybird snowball variety specialist fullhouse railway nextdoor fasting foreman oilcan slowcook heavyaxe cramped syrup freezer extension neighbours metronome alarm',
    fight: 'freebite spitsticky slamreload bitelow oozeblast aftertaste aftershock tasting divebite counter sorelump grudge drainpipe soloact slippery longneck bellyflop heavyfeet bigbelly nibbler heavybottom cherrypits',
    hat: 'hatheal decoy guard towerpride doublebrim magpie collector starch topheavy hatrod hatstand auction fashion',
    gamble: 'secondheart laststand hoarder lastcoin coinflip thrill glassteeth thinwalls doublenothing mortgage redcarpet bargainbin piggybank returns spareslime'
  }
  const styleOf = map(); for (const s in STYLE) for (const id of STYLE[s].split(' ')) styleOf[id] = s
  const STY = {
    trap: [['Vallenbaas', 'Trap Boss'], n => ({ dmgAll: 1 + .03 * n })], fight: [['Vechter', 'Brawler'], n => ({ biteDmg: 1 + .02 * n, gloopSpeed: 1 + .015 * n })],
    hat: [['Hoedenverzamelaar', 'Hat Collector'], n => ({ towerPow: 1 + .1 * n, luckHat: .015 * n })], gamble: [['Gokker', 'Gambler'], n => ({ goldMul: 1 + .04 * n })]
  }
  const styleCount = () => { const c = { trap: 0, fight: 0, hat: 0, gamble: 0 }; let lead = null; for (const id of new Set(Array.isArray(H.S?.relics) ? H.S.relics : [])) { const s = styleOf[id]; if (s && (++c[s], !lead || c[s] >= c[lead])) lead = s } return { c, lead } } // gelijk: de laatst gekozen stijl wint
  // aanbod: zonder dit heeft een relikwie nu niets te doen (naast "de val moet er staan")
  const NEEDS = {
    solitude: () => nTraps() <= 5, fullhouse: () => nTraps() >= 6, specialist: () => nKinds() <= 3, variety: () => nKinds() >= 2, emptiness: () => openLanes() * 5 - nTraps() >= 4, cramped: S => (S.trapLimit || 0) < 14,
    railway: () => openLanes() > 1, boosttwo: () => nTraps() >= 3, neighbours: () => nKinds() >= 2, metronome: () => nKinds() >= 2, snowball: () => nKinds() >= 2, laststand: S => (S.maxHearts ?? 3) <= 5,
    hatstand: () => equipped.some(Boolean), collector: () => kindsOwned() >= 4, hoarder: S => (S.night || 1) >= 3, lastcoin: S => (+S.gold || 0) < 250, piggybank: S => (S.night || 1) <= 24, mortgage: S => (S.night || 1) <= 20
  }
  const LESS = new Set(['cdAll', 'biteCd', 'spitCd', 'slamCd', 'oozeCd', 'heroSpeed', 'price'])
  const useful = r => { // hier staat ook: nooit een hart kwijt als je er maar een hebt, en nooit iets dat al op zijn grens zit
    const S = H.S || {}; if (r.mods.hearts < 0 && (S.maxHearts ?? 3) < 2) return false
    if (NEEDS[r.id] && !NEEDS[r.id](S)) return false
    const m = Object.keys(r.mods); if (!m.length || m.some(k => k.startsWith('flag_'))) return true
    return m.some(k => { const a = has(ADD, k), up = a ? r.mods[k] > 0 : LESS.has(k) ? r.mods[k] < 1 : r.mods[k] > 1, c = cur[k] ?? (a ? 0 : 1); return up && Math.abs(clean(k, a ? c + r.mods[k] : c * r.mods[k]) - clean(k, c)) > .01 })
  }
  const RAR = ['common', 'rare', 'legendary']
  const relics = map()
  for (const [id, rar, icon, trap, name, desc, mods, dyn] of R) relics[id] = {
    id, rarity: RAR[rar], rar, icon, trap, mods, dyn: dyn || null, style: styleOf[id],
    get name() { return T(name) }, get desc() { const t = describe(mods); return T(desc) + (t ? ' ' + t + '.' : '') }, get styleName() { return T(STY[styleOf[id]][0]) }
  }
  const styles = Object.keys(STY).map(id => ({
    id, get name() { return T(STY[id][0]) }, get n() { return styleCount().c[id] }, get active() { const s = styleCount(); return s.lead === id && s.c[id] >= 3 },
    get bonus() { return STY[id][1](H.clamp(this.n, 3, 10)) }, get desc() { return H.T('Vanaf 3 relikwieën: ', 'From 3 relics: ') + describe(this.bonus) + '.' }
  }))

  // ---------- vaardigheden ----------
  // [id, naam, grap, max, prijs, kolom 0..2 van de tak, rij 0..4, needs, {mod per niveau}, {dyn}]
  const TREE = {
    hunger: [
      ['jaws', ['Stevige Kaken', 'Strong Jaws'], ['Gloop heeft geen kaken. Toch.', 'Gloop has no jaws. Still.'], 3, 4, 1, 0, [], { biteDmg: .1 }],
      ['gulp', ['Snelle Slok', 'Quick Gulp'], ['Kauwen is voor mensen.', 'Chewing is for people.'], 3, 6, 0, 1, ['jaws'], { biteCd: -.07 }],
      ['drool', ['Speekselklier', 'Drool Gland'], ['Ook goed als glijmiddel.', 'Also good for sliding.'], 3, 6, 2, 1, ['jaws'], { spitCd: -.08, gloopSpeed: .05 }],
      ['dessert', ['Toetje', 'Dessert'], null, 2, 10, 0, 2, ['gulp'], {}, { cdAll: l => within('bite', 3) ? 1 - .1 * l : 1 }, l => [`Na een rake hap: 3 seconden -${10 * l}% wachttijd van vallen.`, `After a bite that hits: 3 seconds of -${10 * l}% trap cooldown.`]],
      ['gluespit', ['Kleefspuug', 'Tacky Spit'], null, 1, 24, 2, 2, ['drool'], { flag_spitsticky: 1, spitCd: -.1 }, null, () => relicText('spitsticky')],
      ['scraps', ['Bord Leeg', 'Clean Plate'], null, 1, 28, 0, 3, ['dessert'], { flag_bitelow: 1 }, null, () => relicText('bitelow')],
      ['belly', ['Buikdreun', 'Belly Slam'], ['Techniek: vallen.', 'Technique: falling.'], 3, 8, 2, 3, ['gluespit'], { slamCd: -.08, slamRange: .07 }],
      ['molar', ['Eeuwige Honger', 'Endless Hunger'], null, 1, 60, 1, 4, ['scraps', 'belly'], { flag_freebite: 1 }, null, () => relicText('freebite')]
    ],
    traps: [
      ['tools', ['Scherp Gereedschap', 'Sharp Tools'], ['Eindelijk iemand die slijpt.', 'Finally, someone sharpens.'], 3, 4, 1, 0, [], { dmgAll: .06 }],
      ['grease', ['Vet op de Veren', 'Greased Springs'], ['Piept niet meer. Jammer.', 'No more squeaking. Pity.'], 3, 7, 0, 1, ['tools'], { cdAll: -.05 }],
      ['chainlove', ['Teamwerk', 'Teamwork'], ['Vallen gaan samen op cursus.', 'The traps went on a course together.'], 3, 6, 2, 1, ['tools'], { comboMul: .12 }],
      ['room', ['Ruimte Zat', 'Plenty of Room'], ['Het is een kerker, geen museum.', 'It is a dungeon, not a museum.'], 2, 18, 0, 2, ['grease'], { trapSlots: 1 }],
      ['patience', ['Handje Helpen', 'Helping Hand'], ['Gloop duwt even mee.', 'Gloop gives a push.'], 3, 7, 2, 2, ['chainlove'], { boostPow: .12, combo_time: .4 }],
      ['elements', ['Warm en Koud', 'Hot and Cold'], ['Helden klagen altijd over de temperatuur.', 'Heroes always complain about the temperature.'], 3, 9, 0, 3, ['room'], { burnPow: .1, freezeDur: .1 }],
      ['bonus', ['Fooienpot', 'Tip Jar'], ['Goed werk mag beloond worden.', 'Good work deserves a tip.'], 3, 8, 2, 3, ['patience'], { combo_gold: 1 }],
      ['reboot', ['Meesterdreun', 'Master Slam'], null, 1, 60, 1, 4, ['elements', 'bonus'], { flag_slamreload: 1 }, null, () => relicText('slamreload')]
    ],
    greed: [
      ['change', ['Kleingeld', 'Loose Change'], ['Uit de bank. De zitbank.', 'From the couch.'], 3, 4, 1, 0, [], { startGold: 15 }],
      ['purse', ['Dikke Portemonnee', 'Fat Purse'], ['Niet die van jou. Nu wel.', 'Not yours. Now it is.'], 3, 7, 0, 1, ['change'], { goldMul: .06 }],
      ['hatnose', ['Hoedenneus', 'Hat Nose'], ['Ruikt vilt op honderd meter.', 'Smells felt from a mile away.'], 3, 7, 2, 1, ['change'], { luckHat: .03 }],
      ['haggle', ['Afdingen', 'Haggle'], ['Gloop staart tot de prijs zakt.', 'Gloop stares until the price drops.'], 3, 9, 0, 2, ['purse'], { price: -.05 }],
      ['vip', ['Gastenlijst', 'Guest List'], ['Alleen rijke mensen mogen beroofd worden.', 'Only rich people may be robbed.'], 2, 12, 2, 2, ['hatnose'], { rareHero: .05 }],
      ['interest', ['Rente', 'Interest'], ['Geld dat groeit. Net als schimmel.', 'Money that grows. Like mould.'], 2, 14, 0, 3, ['haggle'], { interest: .04 }],
      ['padding', ['Dikke Huid', 'Thick Skin'], ['Zacht, maar er is veel van.', 'Soft, but there is a lot of it.'], 2, 20, 2, 3, ['vip'], { hearts: 1 }],
      ['model', ['Topmodel', 'Top Model'], ['Het is niet de hoed. Het is de houding.', 'It is not the hat. It is the attitude.'], 2, 30, 1, 4, ['interest', 'padding'], { hatPow: .25 }]
    ]
  }
  const relicText = id => { const r = R.find(x => x[0] === id); return r[5] }
  const BR = { hunger: [.18, ['Honger', 'Hunger']], traps: [.5, ['Vallen', 'Traps']], greed: [.82, ['Hebzucht', 'Greed']] }
  const skills = [], skillBy = map(), lvls = map()
  const perLvl = (m, l) => { const o = {}; for (const k in m) o[k] = k.startsWith('flag_') ? 1 : has(ADD, k) ? m[k] * l : 1 + m[k] * l; return o }
  for (const b in TREE) for (const [id, name, joke, max, base, col, row, needs, mods, dyn, text] of TREE[b]) {
    const k = { id, branch: b, max, x: +(BR[b][0] + (col - 1) * .09).toFixed(3), y: [.08, .29, .5, .71, .92][row], needs, mods, dyn: dyn || null,
      get name() { return T(name) },
      get desc() { const l = Math.min(max, Math.max(1, (lvls[id] || 0) + (lvls[id] < max || !lvls[id] ? 1 : 0))); const d = describe(perLvl(mods, l)); return (text ? T(text(l)) : T(joke)) + (d ? ' ' + d + '.' : '') }, // toont wat het volgende niveau in totaal geeft
      cost: l => Math.round(base * (1 + .75 * Math.max(0, l | 0))) }
    skills.push(k); skillBy[id] = k
  }

  // ---------- hoeden ----------
  // [id, zeldzaamheid, naam, beschrijving, bonus op niveau 1]. Drie hoeden op moet je voelen: een gewone hoed is 15 tot 25% van iets, niet 5.
  const FLAGTXT = {
    flag_guard: ['Eerste klap per nacht kost geen hoeden.', 'First hit each night costs no hats.'], flag_oozeblast: ['Druipen geeft een klap.', 'Oozing deals a hit.'], flag_sticktrail: ['Gloop laat traag slijm achter.', 'Gloop leaves slowing slime.'],
    flag_hatheal: ['Elke 10 opgeraapte hoeden: 1 hart.', 'Every 10 grabbed hats: 1 heart.'], flag_decoy: ['Hoeden op de grond lokken helden.', 'Hats on the floor lure heroes.'], flag_boosttwo: ['Gloop helpt ook de vallen ernaast.', 'Gloop also helps the traps beside it.']
  }
  const flagLine = m => { let s = ''; for (const k in m) if (FLAGTXT[k]) s += (s ? ' ' : '') + T(FLAGTXT[k]); return s }
  const HATS = [
    ['h_peasant', 0, ['Strohoed', 'Straw Hat'], ['Er zit nog boer aan.', 'Still has some farmer on it.'], { goldMul: 1.12, startGold: 10 }],
    ['h_thief', 0, ['Dievenkap', 'Thief Hood'], ['Gestolen. Dus nu dubbel gestolen.', 'Stolen. So now twice stolen.'], { gloopSpeed: 1.15 }],
    ['h_knight', 0, ['Blikken Helm', 'Tin Helmet'], ['Ruikt naar soep.', 'Smells of soup.'], { dmg_spikes: 1.2, dmg_axe: 1.2 }],
    ['h_mage', 0, ['Puntmuts', 'Pointy Hat'], ['De punt doet niets.', 'The point does nothing.'], { spitCd: .8 }],
    ['h_bard', 0, ['Zangershoed', 'Singer Hat'], ['Neuriet nog.', 'Still humming.'], { combo_time: 1, combo_gold: 1 }],
    ['h_priest', 0, ['Mijter', 'Mitre'], ['Gezegend. Hielp niet.', 'Blessed. Did not help.'], { freezeDur: 1.2, slowPow: 1.12 }],
    ['h_dwarf', 0, ['Mijnhelm', 'Mining Helmet'], ['Maat: extra breed.', 'Size: extra wide.'], { boostPow: 1.3 }],
    ['h_ranger', 0, ['Jagershoed', 'Ranger Hat'], ['Zag alles aankomen. Bijna alles.', 'Saw everything coming. Almost.'], { biteReach: 1.2 }],
    ['h_barbarian', 0, ['Vechthelm', 'Battle Helmet'], ['Van binnen verrassend zacht.', 'Surprisingly soft inside.'], { biteDmg: 1.18 }],
    ['h_ghost', 1, ['Spookhoed', 'Ghost Hat'], ['Weegt niets.', 'Weighs nothing.'], { oozeCd: .7, heroSpeed: .94 }],
    ['h_pirate', 1, ['Kapiteinshoed', 'Captain Hat'], ['Met schatkaart. Van een pizzeria.', 'With a map. To a pizzeria.'], { goldMul: 1.15, startGold: 20 }],
    ['h_alchemist', 0, ['Labhoed', 'Lab Hat'], ['Borrelt als je knikt.', 'Bubbles when you nod.'], { burnPow: 1.25 }],
    ['h_ninja', 1, ['Ninjakap', 'Ninja Hood'], ['Zie je hem? Nee? Mooi.', 'Can you see it? No? Good.'], { cdAll: .92 }],
    ['h_tourist', 0, ['Vakantiehoed', 'Holiday Hat'], ['Factor 50 zit er nog op.', 'Still has sunscreen on it.'], { rareHero: .06 }],
    ['h_peasant2', 1, ['Zondagse Strohoed', 'Sunday Straw Hat'], ['Voor naar de kerk.', 'For church.'], { goldMul: 1.18, startGold: 20 }],
    ['h_thief2', 1, ['Meesterdievenkap', 'Master Thief Hood'], ['De eigenaar mist hem.', 'The owner misses it.'], { gloopSpeed: 1.2, goldMul: 1.1 }],
    ['h_knight2', 1, ['Paradehelm', 'Parade Helmet'], ['Nooit gebruikt.', 'Never used.'], { dmg_axe: 1.2, flag_guard: 1 }],
    ['h_mage2', 1, ['Extra Puntmuts', 'Pointier Hat'], ['Meer punt. Nog steeds geen doel.', 'More point. Still no purpose.'], { spitCd: .7 }],
    ['h_bard2', 1, ['Sterrenhoed', 'Headliner Hat'], ['Hij kende drie akkoorden.', 'He knew three chords.'], { comboMul: 1.3, combo_time: 1 }],
    ['h_priest2', 1, ['Hoge Mijter', 'High Mitre'], ['Dichter bij de hemel.', 'Closer to heaven.'], { freezeDur: 1.35, slowPow: 1.2 }],
    ['h_dwarf2', 1, ['Voormanshelm', 'Foreman Helmet'], ['Veiligheid eerst.', 'Safety first.'], { boostPow: 1.35, price: .93 }],
    ['h_ranger2', 1, ['Boswachtershoed', 'Warden Hat'], ['De bomen vonden hem aardig.', 'The trees liked him.'], { biteReach: 1.25, gloopSpeed: 1.08 }],
    ['h_barbarian2', 1, ['Hoofdmanshelm', 'Chieftain Helmet'], ['Grote helm, klein plan.', 'Big helmet, small plan.'], { biteDmg: 1.22, slamRange: 1.15 }],
    ['h_ghost2', 2, ['Poltergeisthoed', 'Poltergeist Hat'], ['Zwerft rond.', 'Wanders off.'], { heroSpeed: .92, flag_oozeblast: 1 }],
    ['h_pirate2', 1, ['Admiraalshoed', 'Admiral Hat'], ['De hoed bleef drijven.', 'The hat floated.'], { goldMul: 1.22, startGold: 30 }],
    ['h_alchemist2', 1, ['Professorhoed', 'Professor Hat'], ['Niet schudden. Echt niet.', 'Do not shake. Really.'], { burnPow: 1.35, dmg_fire: 1.1 }],
    ['h_ninja2', 2, ['Schaduwkap', 'Shadow Hood'], ['We hebben hem. Denken we.', 'We have it. We think.'], { cdAll: .88, gloopSpeed: 1.08 }],
    ['h_tourist2', 1, ['Souvenirhoed', 'Souvenir Hat'], ['Gekocht bij de uitgang.', 'Bought at the exit.'], { rareHero: .1, goldMul: 1.08 }],
    ['h_kingpip', 2, ['Kroon van Koning Pip', 'Crown of King Pip'], ['Te klein voor zijn ego.', 'Too small for his ego.'], { hearts: 1, towerPow: 1.3 }],
    ['h_frostqueen', 2, ['IJskroon', 'Ice Crown'], ['Hoofdpijn inbegrepen.', 'Headache included.'], { freezeDur: 1.4, dmg_frost: 1.3 }],
    ['h_baronember', 2, ['Gloeiende Helm', 'Glowing Helmet'], ['Pas op met gordijnen.', 'Careful near curtains.'], { burnPow: 1.35, dmg_fire: 1.25 }],
    ['h_archmage', 2, ['Hoed van de Aartsmagier', 'Archmage Hat'], ['Weet alles. Zucht veel.', 'Knows all. Sighs a lot.'], { cdAll: .88, chain: 1 }],
    ['h_hatmaker', 2, ['Hoed der Hoeden', 'Hat of Hats'], ['Een hoed met een hoed.', 'A hat with a hat.'], { luckHat: .1, trapSlots: 1 }],
    ['party', 1, ['Feesthoed', 'Party Hat'], ['Er was taart. Was.', 'There was cake. Was.'], { combo_gold: 2 }],
    ['sombrero', 1, ['Sombrero', 'Sombrero'], ['Schaduw voor de hele familie.', 'Shade for the whole family.'], { goldMul: 1.2 }],
    ['chef', 1, ['Koksmuts', 'Chef Hat'], ['Gloop kookt niet. Gloop proeft.', 'Gloop does not cook. Gloop tastes.'], { biteCd: .82 }],
    ['propeller', 1, ['Propellerpet', 'Propeller Cap'], ['Vliegt niet. We hebben het geprobeerd.', 'Does not fly. We tried.'], { slamCd: .8, gloopSpeed: 1.06 }],
    ['cone', 1, ['Pion', 'Traffic Cone'], ['Hier wordt gewerkt.', 'Work in progress.'], { heroSpeed: .91 }],
    ['halo', 2, ['Aureool', 'Halo'], ['Gevonden. Echt waar.', 'Found it. Honestly.'], { hearts: 1, goldMul: .95 }],
    ['moonhat', 2, ['Maanhoed', 'Moon Hat'], ['Het licht aan. Altijd.', 'It glows. Always.'], { slowPow: 1.3, heroSpeed: .9 }]
  ]
  let ownedN = 0 // aantal verschillende hoeden, ververst in compile()
  const hats = map(), owned = map(); for (const [id, rar, name, desc, base] of HATS) hats[id] = { id, rar, rarity: RAR[rar], name, desc, base }
  const NEED = [0, 1, 2, 4, 7, 12] // aantal hoeden voor niveau 1..5
  const hatLevel = id => { const n = owned[id] || 0; let l = 0; while (l < 5 && n >= NEED[l + 1]) l++; return l }
  const WHOLE = { hearts: 1, trapSlots: 1, chain: 1, startGold: 1, combo_gold: 1 }
  const hatBonus = (id, l, pow = 0) => {
    const o = {}, f = (1 + .25 * (Math.max(1, l) - 1)) * (1 + pow), b = hats[id].base
    for (const k in b) { if (k.startsWith('flag_')) { o[k] = 1; continue } const good = (b[k] - (has(ADD, k) ? 0 : 1)); const down = k === 'goldMul' && good < 0; const v = down ? good : good * f; o[k] = has(ADD, k) ? (WHOLE[k] ? Math.floor(v + 1e-9) : v) : 1 + v }
    return o
  }
  const hatOut = map() // bewaar antwoord tot taal, niveau of kracht verandert
  const hat = id => {
    const h = hats[id]; if (!h) return null
    const l = hatLevel(id), pow = clean('hatPow', cur.hatPow || 0), key = H.lang + l + '|' + pow, c = hatOut[id]
    if (c && c.key === key) return c
    const bonus = hatBonus(id, l, pow), n = owned[id] || 0, joke = [T(h.desc), flagLine(bonus)].filter(Boolean).join(' ') // de kaart in 95-ui.js toont joke en de getallen los
    return hatOut[id] = { key, id, name: T(h.name), joke, desc: joke + ' ' + describe(bonus) + '.', bonusText: describe(bonus), rarity: h.rarity, bonus, level: l, nextAt: l < 5 ? NEED[l + 1] : null }
  }
  // sets: worn = alle drie dragen (gewone of zeldzame versie telt allebei), anders = allemaal bezitten
  const base2 = id => id.endsWith('2') ? id.slice(0, -1) : id
  const SETS = [
    ['guild', 1, ['Het Gilde', 'The Guild'], ['h_thief', 'h_ninja', 'h_pirate'], { gloopSpeed: 1.15, flag_decoy: 1 }],
    ['kitchen', 1, ['Keukenploeg', 'Kitchen Crew'], ['h_peasant', 'h_alchemist', 'chef'], { burnPow: 1.4, flag_sticktrail: 1 }],
    ['tincans', 1, ['Oud IJzer', 'Scrap Metal'], ['h_knight', 'h_dwarf', 'h_barbarian'], { dmgAll: 1.15, flag_guard: 1 }],
    ['silence', 1, ['Stiltegroep', 'Quiet Club'], ['h_mage', 'h_priest', 'h_ghost'], { cdAll: .9, flag_oozeblast: 1 }],
    ['holiday', 1, ['Groepsreis', 'Package Tour'], ['h_tourist', 'h_bard', 'sombrero'], { rareHero: .1, comboMul: 1.4, heroSpeed: .95 }],
    ['roadworks', 1, ['Wegwerkzaamheden', 'Roadworks'], ['cone', 'propeller', 'h_ranger'], { heroSpeed: .9, flag_boosttwo: 1 }],
    ['birthday', 1, ['Verjaardag', 'Birthday'], ['party', 'halo', 'moonhat'], { towerPow: 1.5, flag_hatheal: 1 }],
    ['royals', 1, ['Adel', 'Nobility'], ['h_kingpip', 'h_frostqueen', 'h_baronember'], { towerPow: 1.8, goldMul: 1.15 }],
    ['regulars', 0, ['Vaste Klanten', 'The Regulars'], H.HEROES.map(h => 'h_' + h), { startGold: 30, luckHat: .06 }],
    ['sunday', 0, ['Zondagse Kast', 'Sunday Best'], H.HEROES.map(h => 'h_' + h + '2'), { trapSlots: 1, goldMul: 1.1 }],
    ['bosses', 0, ['Bazenplank', 'Boss Shelf'], H.BOSSES.map(b => 'h_' + b), { biteDmg: 1.25, slamCd: .85 }],
    ['oddities', 0, ['Rariteitenkast', 'Cabinet of Oddities'], [...H.SECRET_HATS], { hearts: 1, combo_gold: 2 }]
  ].map(([id, worn, name, list, bonus]) => ({
    id, worn: !!worn, hats: list, bonus, need: list.length, get name() { return T(name) },
    get desc() { return (worn ? H.T('Draag alle 3: ', 'Wear all 3: ') : H.T(`Verzamel alle ${list.length}: `, `Collect all ${list.length}: `)) + describe(bonus) + '.' + (flagLine(bonus) ? ' ' + flagLine(bonus) : '') }, get flagText() { return flagLine(bonus) },
    get have() { let n = 0; for (const h of list) if (worn ? equipped.some(e => e && base2(e) === h) : owned[h]) n++; return n },
    get active() { return this.have === list.length }
  }))

  // ---------- dagelijkse uitdaging ----------
  const MUT = [
    ['goldrush', ['Goudkoorts', 'Gold Rush'], ['Veel goud, veel haast.', 'More gold, more hurry.'], { goldMul: 1.6, heroSpeed: 1.2 }],
    ['glass', ['Glazen Kerker', 'Glass Dungeon'], ['Alles breekt. Ook jij.', 'Everything breaks. You too.'], { dmgAll: 1.7, biteDmg: 1.7, hearts: -2 }],
    ['coldsnap', ['Koudegolf', 'Cold Snap'], ['De verwarming is stuk.', 'The heating is broken.'], { freezeDur: 1.6, burnPow: .5, heroSpeed: .92 }],
    ['diet', ['Gloop op Dieet', 'Gloop on a Diet'], ['De vallen werken over.', 'The traps work late.'], { biteCd: 1.7, cdAll: .75 }],
    ['fashion', ['Modeweek', 'Fashion Week'], ['Mooi, maar duur.', 'Pretty, but pricey.'], { luckHat: .2, rareHero: .15, price: 1.3 }]
  ].map(([id, name, joke, mods]) => ({ id, mods, get name() { return T(name) }, get desc() { return T(joke) + ' ' + describe(mods) + '.' } }))
  const dailySeed = (d = new Date()) => d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate()
  const dailyMutator = (seed = dailySeed()) => { const r = H.rng(seed | 0); r(); return MUT[Math.min(4, Math.floor(r() * 5))] }
  let daily = null, dailyPaid = 0, dailyBest = { seed: 0, night: 0 }

  // ---------- opdrachten ----------
  // [id, teller, doel, bereik ('all' over nachten, 'night' in een nacht, 'max' hoogste waarde), essence, voorwaarden, tekst]. {n} = doel
  const Q = [
    ['glueThief', 't_glue_thief', 3, 'all', 10, { trap: 'glue', hero: 'thief' }, ['Vang {n} dieven die in de lijm plakten', 'Catch {n} thieves that got stuck in glue']],
    ['glueAny', 't_glue', 12, 'all', 8, { trap: 'glue' }, ['Vang {n} helden die in de lijm plakten', 'Catch {n} heroes that got stuck in glue']],
    ['spikes', 'by_spikes', 8, 'all', 7, { trap: 'spikes' }, ['Vang {n} helden met prikkers', 'Catch {n} heroes with spikes']],
    ['fire', 'by_fire', 8, 'all', 8, { trap: 'fire' }, ['Vang {n} helden met vuur', 'Catch {n} heroes with fire']],
    ['fireGhost', 't_fire_ghost', 2, 'all', 12, { trap: 'fire', hero: 'ghost' }, ['Vang {n} spoken die in het vuur liepen', 'Catch {n} ghosts that walked through fire']],
    ['axe', 'by_axe', 8, 'all', 9, { trap: 'axe' }, ['Vang {n} helden met de bijl', 'Catch {n} heroes with the axe']],
    ['axeBarb', 't_axe_barbarian', 2, 'all', 12, { trap: 'axe', hero: 'barbarian' }, ['Vang {n} barbaren die door de bijl zijn geraakt', 'Catch {n} barbarians hit by the axe']],
    ['mimic', 'by_mimic', 5, 'all', 9, { trap: 'mimic' }, ['Laat de bijtkist {n} helden vangen', 'Let the mimic catch {n} heroes']],
    ['tesla', 'by_tesla', 6, 'all', 10, { trap: 'tesla' }, ['Vang {n} helden met de bliksemspoel', 'Catch {n} heroes with the tesla']],
    ['frost', 't_frost', 10, 'all', 9, { trap: 'frost' }, ['Vang {n} helden die bevroren zijn geweest', 'Catch {n} heroes that were frozen']],
    ['spikeMage', 't_spikes_mage', 3, 'all', 10, { trap: 'spikes', hero: 'mage' }, ['Vang {n} tovenaars die op prikkers stapten', 'Catch {n} mages that stepped on spikes']],
    ['magnetKnight', 't_magnet_knight', 3, 'all', 11, { trap: 'magnet', hero: 'knight' }, ['Vang {n} ridders na een ruk van de magneet', 'Catch {n} knights pulled by the magnet']],
    ['springs', 'fire_spring', 10, 'all', 6, { trap: 'spring' }, ['Gooi {n} keer een held terug met de springveer', 'Throw heroes back {n} times with the spring']],
    ['springNight', 'fire_spring', 5, 'night', 8, { trap: 'spring' }, ['Gooi {n} helden terug met de springveer in een nacht', 'Throw heroes back {n} times with the spring in one night']],
    ['portal', 'fire_portal', 8, 'all', 8, { trap: 'portal' }, ['Stuur {n} keer een held door de poort', 'Send heroes through the portal {n} times']],
    ['bite', 'by_bite', 5, 'all', 7, {}, ['Eet {n} helden op', 'Eat {n} heroes']],
    ['biteNight', 'by_bite', 3, 'night', 9, { night: 3 }, ['Eet {n} helden op in een nacht', 'Eat {n} heroes in one night']],
    ['biteThief', 'by_bite_thief', 2, 'all', 9, { hero: 'thief' }, ['Eet {n} dieven op', 'Eat {n} thieves']],
    ['biteTourist', 'by_bite_tourist', 1, 'all', 9, { hero: 'tourist' }, ['Eet een toerist op', 'Eat a tourist']],
    ['biteHits', 'bitehit', 10, 'all', 6, {}, ['Raak {n} keer met een hap', 'Hit with {n} bites']],
    ['biteStreak', 'm_streak', 4, 'max', 10, {}, ['Raak {n} keer achter elkaar met een hap', 'Hit with {n} bites in a row']],
    ['combo', 'combo', 6, 'all', 7, { night: 2, traps: 2 }, ['Maak {n} combinaties', 'Make {n} combos']],
    ['comboNight', 'combo', 3, 'night', 9, { night: 3, traps: 2 }, ['Maak {n} combinaties in een nacht', 'Make {n} combos in one night']],
    ['comboLots', 'combo', 8, 'night', 16, { night: 12, traps: 4 }, ['Maak {n} combinaties in een nacht', 'Make {n} combos in one night']],
    ['perfect', 'perfect', 1, 'all', 8, {}, ['Win een nacht zonder een hart te verliezen', 'Win a night without losing a heart']],
    ['perfect3', 'm_perfect', 3, 'max', 16, { night: 3 }, ['Win {n} nachten achter elkaar zonder een hart te verliezen', 'Win {n} nights in a row without losing a heart']],
    ['stars', 'star3', 2, 'all', 12, {}, ['Haal {n} keer 3 sterren', 'Get 3 stars {n} times']],
    ['noSteal', 'nosteal', 2, 'all', 10, {}, ['Win {n} nachten waarin niemand steelt', 'Win {n} nights where nobody steals']],
    ['few', 'few', 1, 'all', 12, { night: 3, until: 12 }, ['Win een nacht met hooguit 4 vallen', 'Win a night with 4 traps or fewer']],
    ['kinds', 'kinds', 1, 'all', 10, { night: 5, traps: 5 }, ['Win een nacht met 5 soorten vallen', 'Win a night with 5 kinds of trap']],
    ['twoKinds', 'twokinds', 1, 'all', 12, { night: 6, until: 18, traps: 3 }, ['Win een nacht met hooguit 2 soorten vallen', 'Win a night with 2 kinds of trap or fewer']],
    ['noBite', 'nobite', 1, 'all', 11, { night: 2, until: 15 }, ['Win een nacht zonder te happen', 'Win a night without biting']],
    ['rich', 'rich', 1, 'all', 9, { night: 4 }, ['Win een nacht met 150 goud over', 'Win a night with 150 gold left']],
    ['gold', 'gold', 300, 'all', 8, {}, ['Verdien {n} goud', 'Earn {n} gold']],
    ['goldBig', 'gold', 1000, 'all', 16, { night: 10 }, ['Verdien {n} goud', 'Earn {n} gold']],
    ['upgrade', 'upgrade', 3, 'all', 7, { night: 2 }, ['Verbeter {n} keer een val', 'Upgrade a trap {n} times']],
    ['place', 'place', 5, 'all', 5, {}, ['Zet {n} vallen neer', 'Place {n} traps']],
    ['lever', 'route', 6, 'all', 6, { lanes: 2 }, ['Haal {n} keer de hendel over', 'Pull the lever {n} times']],
    ['spit', 'spit', 8, 'all', 5, { night: 2 }, ['Spuug {n} keer', 'Spit {n} times']],
    ['slam', 'slam', 4, 'all', 6, { night: 3 }, ['Geef {n} dreunen', 'Slam {n} times']],
    ['double', 'double', 3, 'all', 9, { night: 2 }, ['Vang {n} keer 2 helden binnen 1 seconde', 'Catch 2 heroes within 1 second, {n} times']],
    ['grudge', 'again', 2, 'all', 10, { again: 1 }, ['Vang {n} helden die eerder ontsnapten', 'Catch {n} heroes that escaped before']],
    ['loot', 'loot', 1, 'all', 9, { night: 2 }, ['Vang een held die al goud op zak heeft', 'Catch a hero who already carries your gold']],
    ['hats', 'grab', 6, 'all', 7, {}, ['Raap zelf {n} hoeden op', 'Pick up {n} hats yourself']],
    ['newHats', 'hatnew', 2, 'all', 9, { newHats: 6 }, ['Vind {n} hoeden die je nog niet hebt', 'Find {n} hats you do not own yet']],
    ['many', 'catch', 25, 'all', 9, {}, ['Vang {n} helden', 'Catch {n} heroes']],
    ['knights', 'c_knight', 5, 'all', 9, { hero: 'knight' }, ['Vang {n} ridders', 'Catch {n} knights']],
    ['priests', 'c_priest', 3, 'all', 9, { hero: 'priest' }, ['Vang {n} priesters', 'Catch {n} priests']],
    ['pirates', 'c_pirate', 3, 'all', 10, { hero: 'pirate' }, ['Vang {n} piraten', 'Catch {n} pirates']],
    ['ninjas', 'c_ninja', 3, 'all', 11, { hero: 'ninja' }, ['Vang {n} ninja\'s', 'Catch {n} ninjas']],
    ['bards', 'c_bard', 3, 'all', 9, { hero: 'bard' }, ['Vang {n} barden. Graag snel', 'Catch {n} bards. Quickly, please']],
    // lopen, druipen, ontwijken, oprapen
    ['walk', 'walk', 400, 'all', 7, {}, ['Loop {n} meter met Gloop', 'Walk {n} meters with Gloop']],
    ['ooze', 'ooze', 15, 'all', 7, {}, ['Druip {n} keer door een vloer of plafond', 'Ooze through a floor or ceiling {n} times']],
    ['oozeBite', 'divebite', 3, 'all', 11, {}, ['Hap {n} keer raak binnen 2 seconden na druipen', 'Land {n} bites within 2 seconds after oozing']],
    ['dodge', 'dodge', 3, 'all', 9, {}, ['Ontwijk {n} klappen van helden', 'Dodge {n} hits from heroes']],
    ['dodgeNight', 'dodge', 4, 'night', 13, { night: 6 }, ['Ontwijk {n} klappen in een nacht', 'Dodge {n} hits in one night']],
    ['counter', 'counter', 2, 'all', 12, { night: 3 }, ['Ontwijk {n} klappen en hap daarna binnen 2 seconden raak', 'Dodge {n} hits and land a bite within 2 seconds']],
    ['grabNight', 'grab', 5, 'night', 9, { night: 3 }, ['Raap zelf {n} hoeden op in een nacht', 'Pick up {n} hats yourself in one night']],
    ['grabBack', 'back', 2, 'all', 9, { night: 3 }, ['Pak {n} hoeden terug die uit je toren vielen', 'Grab back {n} hats knocked off your tower']],
    ['untouched', 'untouched', 1, 'all', 10, { night: 3 }, ['Win een nacht zonder dat iemand Gloop raakt', 'Win a night without anyone hitting Gloop']],
    ['bossClean', 'bossclean', 1, 'all', 25, { night: 5 }, ['Versla een baas zonder dat hij of een ander Gloop raakt', 'Beat a boss in a night where nobody hits Gloop']],
    ['slamThree', 'co_grandslam', 1, 'all', 12, { night: 5 }, ['Raak 3 helden met een dreun', 'Hit 3 heroes with one slam']],
    // het dorp en het verhaal
    ['villagers', 'villager', 3, 'all', 9, {}, ['Vang {n} keer iemand uit het dorp', 'Catch someone from the village {n} times']],
    ['teased', 'teased', 1, 'all', 11, { teased: 1 }, ['Vang iemand die je in het dorp pestte', 'Catch someone you teased in the village']],
    ['promise', 'choice', 1, 'all', 10, { night: 5, until: 27 }, ['Versla een baas en maak daarna een keuze', 'Beat a boss, then make a choice']]
  ]
  const qdef = map(); for (const q of Q) qdef[q[0]] = q
  const REWARD = q => q[4]
  let quests = [], recent = [], skipped = false
  const seen = map() // heldtype -> vroegste nacht waarin hij kwam
  const avail = q => {
    const S = H.S, w = q[5], un = S?.unlocked || ['spikes'], night = S?.night || 1
    if (w.trap && !un.includes(w.trap)) return false
    if (w.traps && un.length < w.traps) return false
    if (w.hero && !(seen[w.hero] <= night)) return false
    if (w.night && night < w.night) return false
    if (w.until && night > w.until) return false
    if (w.lanes && (S?.lanesOpen || 1) < w.lanes) return false
    if (w.again && !(S?.nemeses?.length > 0)) return false
    if (w.teased && !(S?.story?.village?.teased?.length > 0)) return false
    if (w.newHats && H.HATS.filter(h => !owned[h]).length < w.newHats) return false
    return true
  }
  const mkQuest = (id, n = 0) => {
    const q = qdef[id]
    return { id, n, goal: q[2], done: false, reward: { essence: REWARD(q) }, get text() { return T(q[6]).replace('{n}', q[2]) }, get rewardText() { return '+' + REWARD(q) + ' ' + H.T('essence', 'essence') } }
  }
  const pickQuest = () => {
    const keys = quests.map(q => qdef[q.id][1])
    let c = Q.filter(q => avail(q) && !quests.some(x => x.id === q[0]) && !keys.includes(q[1]))
    const fresh = c.filter(q => !recent.includes(q[0])); if (fresh.length) c = fresh
    if (!c.length) c = Q.filter(q => !quests.some(x => x.id === q[0]) && avail(q))
    return mkQuest(c[Math.floor(Math.random() * c.length)][0])
  }
  const fillQuests = () => { quests = quests.filter(q => avail(qdef[q.id])); while (quests.length < 3) quests.push(pickQuest()); quests.length = 3 }
  const questDone = q => {
    q.done = true; q.n = q.goal; const i = quests.indexOf(q)
    recent.push(q.id); if (recent.length > 8) recent.shift()
    essence += q.reward.essence; quests.splice(i, 1); quests.splice(i, 0, pickQuest())
    H.emit('quest', { q }); bump('quest')
  }

  // ---------- prestaties ----------
  // [id, teller, doel, essence, naam, tekst, hoed?]
  const A = [
    ['first', 'catch', 1, 3, ['Welkom', 'Welcome'], ['Vang je eerste held', 'Catch your first hero']],
    ['c100', 'catch', 100, 10, ['Gastvrij', 'Hospitable'], ['Vang 100 helden', 'Catch 100 heroes'], 'party'],
    ['c500', 'catch', 500, 30, ['Vol Hotel', 'No Vacancy'], ['Vang 500 helden', 'Catch 500 heroes']],
    ['c2000', 'catch', 2000, 60, ['Er Zijn er Nog', 'They Keep Coming'], ['Vang 2000 helden', 'Catch 2000 heroes']],
    ['bite50', 'by_bite', 50, 15, ['Fijnproever', 'Gourmet'], ['Eet 50 helden op', 'Eat 50 heroes'], 'chef'],
    ['streak', 'm_streak', 8, 15, ['Gebit van Staal', 'Steel Teeth'], ['Raak 8 keer achter elkaar met een hap', 'Hit with 8 bites in a row']],
    ['spit', 'by_spit', 15, 12, ['Scherpschutter', 'Sharpshooter'], ['Vang 15 helden met spuug', 'Catch 15 heroes with spit']],
    ['slam', 'by_slam', 25, 15, ['Zit!', 'Sit!'], ['Vang 25 helden met een dreun', 'Catch 25 heroes with a slam'], 'propeller'],
    ['combo1', 'combo', 1, 3, ['Hé, dat Werkt', 'Hey, That Works'], ['Maak een combinatie', 'Make a combo']],
    ['combo100', 'combo', 100, 20, ['Samenspel', 'Good Together'], ['Maak 100 combinaties', 'Make 100 combos']],
    ['comboN', 'nm_combo', 10, 20, ['Alles Tegelijk', 'All at Once'], ['Maak 10 combinaties in een nacht', 'Make 10 combos in one night']],
    ['trio', 'triple', 1, 12, ['Drie op een Rij', 'Three in a Row'], ['Vang 3 helden binnen 1 seconde', 'Catch 3 heroes within 1 second']],
    ['pip', 'boss_kingpip', 1, 10, ['Abdicatie', 'Abdication'], ['Versla Koning Pip', 'Beat King Pip']],
    ['queen', 'boss_frostqueen', 1, 12, ['Dooi', 'Thaw'], ['Versla de IJskoningin', 'Beat the Frost Queen']],
    ['baron', 'boss_baronember', 1, 15, ['Uitgeblust', 'Burnt Out'], ['Versla Baron Ember', 'Beat Baron Ember']],
    ['archmage', 'boss_archmage', 1, 18, ['Uitgestudeerd', 'Class Dismissed'], ['Versla de Aartsmagier', 'Beat the Archmage']],
    ['hatmaker', 'boss_hatmaker', 1, 30, ['Hoedje Af', 'Hats Off'], ['Versla de Hoedenmaker', 'Beat the Hatmaker'], 'moonhat'],
    ['perfect', 'm_perfect', 5, 20, ['Niets aan de Hand', 'Nothing to See'], ['Win 5 nachten op rij zonder een hart te verliezen', 'Win 5 nights in a row without losing a heart'], 'halo'],
    ['stars30', 'starsum', 30, 15, ['Sterrenkijker', 'Stargazer'], ['Verzamel 30 sterren', 'Collect 30 stars']],
    ['stars90', 'starsum', 90, 60, ['Heldere Nachten', 'Clear Skies'], ['Verzamel 90 sterren', 'Collect 90 stars']],
    ['gold5k', 'gold', 5000, 15, ['Goed Boeren', 'Good Business'], ['Verdien 5000 goud', 'Earn 5000 gold'], 'sombrero'],
    ['lever', 'route', 100, 12, ['Verkeersregelaar', 'Traffic Control'], ['Haal 100 keer de hendel over', 'Pull the lever 100 times'], 'cone'],
    ['few', 'few', 5, 15, ['Weinig Nodig', 'Low Budget'], ['Win 5 nachten met hooguit 4 vallen', 'Win 5 nights with 4 traps or fewer']],
    ['pacifist', 'nobite', 5, 15, ['Op Dieet', 'On a Diet'], ['Win 5 nachten zonder te happen', 'Win 5 nights without biting']],
    ['grudge', 'again', 15, 15, ['Weerzien', 'Reunion'], ['Vang 15 helden die eerder ontsnapten', 'Catch 15 heroes that escaped before']],
    ['tourist', 'c_tourist', 10, 10, ['Geen Foto\'s', 'No Photos'], ['Vang 10 toeristen', 'Catch 10 tourists']],
    ['hats20', 'nm_hats', 20, 20, ['Hoedenplank', 'Hat Rack'], ['Bezit 20 verschillende hoeden', 'Own 20 different hats']],
    ['hats40', 'nm_hats', 40, 80, ['Kast Vol', 'Full Closet'], ['Bezit alle 40 hoeden', 'Own all 40 hats']],
    ['quests', 'quest', 25, 20, ['Klusjesslijm', 'Odd Job Slime'], ['Rond 25 opdrachten af', 'Finish 25 quests']],
    ['endless', 'nm_night', 40, 50, ['Nog Eentje Dan', 'Just One More'], ['Win nacht 40', 'Win night 40']],
    ['walk5', 'walk', 5000, 15, ['Wandelclub', 'Walking Club'], ['Loop 5000 meter met Gloop', 'Walk 5000 meters with Gloop']],
    ['ooze200', 'ooze', 200, 15, ['Lekkage', 'Leak'], ['Druip 200 keer door een vloer of plafond', 'Ooze through a floor or ceiling 200 times']],
    ['dodge25', 'dodge', 25, 15, ['Was Dat Alles?', 'Is That All?'], ['Ontwijk 25 klappen van helden', 'Dodge 25 hits from heroes']],
    ['counter10', 'counter', 10, 18, ['Eigen Schuld', 'Served Cold'], ['Ontwijk 10 klappen en hap daarna binnen 2 seconden raak', 'Dodge 10 hits and land a bite within 2 seconds']],
    ['grab100', 'grab', 100, 15, ['Opraapdienst', 'Lost and Found'], ['Raap zelf 100 hoeden op', 'Pick up 100 hats yourself']],
    ['back20', 'back', 20, 12, ['Dat is Mijn Hoed', 'That Is My Hat'], ['Pak 20 hoeden terug die uit je toren vielen', 'Grab back 20 hats knocked off your tower']],
    ['untouched5', 'untouched', 5, 20, ['Glad Aaltje', 'Slippery Customer'], ['Win 5 nachten zonder dat iemand Gloop raakt', 'Win 5 nights without anyone hitting Gloop']],
    ['bossclean', 'bossclean', 1, 25, ['Zonder een Kras', 'Not a Scratch'], ['Versla een baas in een nacht zonder geraakt te worden', 'Beat a boss in a night without getting hit']],
    ['bossclean3', 'bossclean', 3, 50, ['Danspasjes', 'Fancy Footwork'], ['Versla 3 bazen in nachten zonder geraakt te worden', 'Beat 3 bosses in nights without getting hit']],
    ['pie', 'v_pie', 1, 5, ['Sorry, Truus', 'Sorry, Gertie'], ['Eet de taart van Truus op in het dorp', 'Eat the pie that Gertie made for the village']],
    ['tease5', 'm_teased', 5, 15, ['Voor Iedereen Wat', 'Something for Everyone'], ['Pest alle 5 de bekende dorpelingen in een bezoek', 'Tease all 5 known villagers in one visit']],
    ['broken10', 'v_broken', 10, 10, ['Slechte Gast', 'Bad Guest'], ['Maak 10 dingen stuk in het dorp', 'Break 10 things in the village']],
    ['cast5', 'm_cast', 5, 20, ['Buurtfeest', 'Block Party'], ['Vang alle 5 de bekende dorpelingen minstens een keer', 'Catch all 5 known villagers at least once']],
    ['choice1', 'choice', 1, 5, ['Diplomaat', 'Diplomat'], ['Maak een keuze na een baas', 'Make a choice after a boss']],
    ['choices5', 'm_choice', 5, 25, ['Geen Weg Terug', 'No Way Back'], ['Maak 5 keuzes in een verhaal', 'Make 5 choices in one story']],
    ['pipfree', 'ch_pip_free', 1, 8, ['Zand Erover', 'Water Under the Bridge'], ['Laat Koning Pip gaan', 'Let King Pip go']],
    ['endkeep', 'ch_end_keep', 1, 30, ['Koning Gloop', 'King Gloop'], ['Houd alle hoeden aan het einde', 'Keep all the hats at the end']],
    ['endgive', 'ch_end_give', 1, 30, ['Eindelijk Uitgenodigd', 'Finally Invited'], ['Geef alle hoeden terug aan het einde', 'Give all the hats back at the end']]
  ]
  const totals = map(), night = map(), got = map(), stars = map()
  const achievements = A.map(([id, key, goal, ess, name, desc, h]) => ({
    id, goal, reward: { essence: ess, ...(h ? { hat: h } : {}) }, get name() { return T(name) }, get desc() { return T(desc) },
    get n() { return got[id] ? goal : Math.min(goal, totals[key] || 0) }, get done() { return !!got[id] }
  }))
  const achKeys = map(); A.forEach((a, i) => (achKeys[a[1]] ||= []).push(i))
  const checkAch = key => { for (const i of achKeys[key] || []) { const a = A[i]; if (!got[a[0]] && totals[key] >= a[2]) { got[a[0]] = 1; essence += a[3]; H.emit('achieve', { a: achievements[i] }); if (a[6]) H.emit('hatGet', { id: a[6], x: H.GLOOP.x, y: H.GLOOP.y - 20, fresh: !owned[a[6]] }) } } }
  // een teller omhoog: dit voedt opdrachten en prestaties
  const bump = (key, n = 1) => {
    if (!(n > 0) || !Number.isFinite(n)) return
    totals[key] = (totals[key] || 0) + n; night[key] = (night[key] || 0) + n
    for (const q of [...quests]) { const d = qdef[q.id]; if (d[1] === key && d[3] !== 'max' && !q.done && (q.n = Math.min(q.goal, q.n + n)) >= q.goal) questDone(q) }
    checkAch(key)
  }
  const setMax = (key, v) => {
    if (v > (totals[key] || 0)) totals[key] = v
    for (const q of [...quests]) { const d = qdef[q.id]; if (d[1] === key && d[3] === 'max' && !q.done && (q.n = Math.min(q.goal, v)) >= q.goal) questDone(q) }
    checkAch(key)
  }

  // ---------- profiel ----------
  let essence = 0, equipped = [null, null, null], dirty = true, lastS = null, lastRel = null, lastLen = -1, cur = map(), dyn = map()
  let streak = 0, clean3 = 0, startHearts = null, touched = new WeakMap(), dead = new WeakSet(), last = [-99, -99]
  const clean = (k, v) => { const l = ADD[k] || MUL[k]; return !Number.isFinite(v) ? (ADD[k] ? 0 : 1) : l ? (v < l[0] ? l[0] : v > l[1] ? l[1] : v) : v }
  const put = (m) => { for (const k in m) { if (k.startsWith('flag_')) cur[k] = 1; else if (has(ADD, k)) cur[k] = (cur[k] || 0) + m[k]; else cur[k] = (cur[k] ?? 1) * m[k] } }
  const putDyn = (d, l) => { for (const k in d) (dyn[k] ||= []).push([d[k], l]) }
  const compile = () => {
    dirty = false; cur = map(); dyn = map(); ownedN = Object.keys(owned).length
    for (const k of skills) { const l = lvls[k.id] || 0; if (l) { put(perLvl(k.mods, l)); if (k.dyn) putDyn(k.dyn, l) } }
    const rel = H.S?.relics; if (Array.isArray(rel)) for (const id of new Set(rel)) { const r = relics[id]; if (r) { put(r.mods); if (r.dyn) putDyn(r.dyn, 1) } }
    const st = styleCount(); if (st.lead && st.c[st.lead] >= 3) put(STY[st.lead][1](Math.min(10, st.c[st.lead])))
    const pow = clean('hatPow', cur.hatPow || 0)
    for (const id of equipped) if (id) put(hatBonus(id, hatLevel(id), pow))
    for (const s of SETS) if (s.active) put(s.bonus)
    if (daily) put(daily.mutator.mods)
  }
  const publish = () => { if (H.S) H.S.owned = { ...owned }; dirty = true }
  const sync = () => {
    const S = H.S
    if (S !== lastS) { lastS = S; if (S) { publish(); streak = clean3 = 0; startHearts = null; choicesN = Object.keys(S.story?.choices || {}).length; walk0 = 0; for (const k in at) delete at[k]; fillQuests() } dirty = true }
    const r = S?.relics; if (r !== lastRel || (r?.length ?? -1) !== lastLen) { lastRel = r; lastLen = r?.length ?? -1; dirty = true }
    if (dirty) compile()
  }
  const mod = name => {
    sync()
    if (name.startsWith('flag_')) return cur[name] ? 1 : 0
    const add = has(ADD, name) || name.startsWith('combo_'); let v = cur[name] ?? (add ? 0 : 1)
    const d = dyn[name]; if (d) for (const [f, l] of d) v = add ? v + f(l) : v * f(l)
    return clean(name, v)
  }
  const rollRelics = (n = 3, rnd) => {
    sync()
    const S = H.S, have = new Set(S?.relics || []), placed = new Set((S?.traps || []).filter(Boolean).map(t => t.type)), old = S?.offer?.relics || []
    if (!rnd) rnd = daily ? H.rng(daily.seed * 31 + (S?.night || 1) * 7 + have.size + (old.length ? 1009 * (1 + (S?.boost?.reroll || 0)) : 0)) : Math.random
    // alleen wat nu iets doet: de val moet er staan, de vlag mag je nog niet hebben (kunstje, hoed of set)
    let ok = Object.values(relics).filter(r => !have.has(r.id) && !Object.keys(r.mods).some(k => k.startsWith('flag_') && cur[k]) && (!r.trap || placed.has(r.trap)) && useful(r))
    const anders = ok.filter(r => !old.includes(r.id)); if (anders.length >= n) ok = anders // opnieuw trekken geeft echt iets anders
    const out = [], { lead } = styleCount(), leg = .05 + Math.min(.07, (S?.night || 1) * .003), W = [.68 - leg, .32, leg]
    const draw = pool => { // eerst de zeldzaamheid loten, dan eerlijk daarbinnen
      const by = [0, 1, 2].map(i => pool.filter(r => r.rar === i && !out.includes(r))), tot = by.reduce((s, b, i) => s + (b.length ? W[i] : 0), 0)
      if (!tot) return false
      let x = rnd() * tot, g = -1; for (let i = 0; i < 3; i++) if (by[i].length) { g = i; if ((x -= W[i]) < 0) break }
      out.push(by[g][Math.min(by[g].length - 1, Math.floor(rnd() * by[g].length))]); return true
    }
    const pick = f => draw(ok.filter(f)), other = () => { // een stijl loten, niet een relikwie: anders wint steeds de grootste stapel
      const l = Object.keys(STY).filter(s => s !== lead && !out.some(r => r.style === s) && ok.some(r => r.style === s)); if (!l.length) return false; const s = l[Math.min(l.length - 1, Math.floor(rnd() * l.length))]; return pick(r => r.style === s)
    }
    if (n > 0) lead && rnd() < .75 && pick(r => r.style === lead) || other() // meestal iets dat past bij wat je hebt
    if (n > 1) other() || draw(ok) // een andere kant op
    while (out.length < n) if (!(lead && rnd() < .3 && pick(r => r.style === lead)) && !other() && !draw(ok)) break
    const ids = out.map(r => r.id); for (let i = ids.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)) % (i + 1);[ids[i], ids[j]] = [ids[j], ids[i]] }
    return ids
  }

  const canBuy = id => { const k = skillBy[id]; return !!k && (lvls[id] || 0) < k.max && k.needs.every(n => lvls[n] > 0) && essence >= k.cost(lvls[id] || 0) }
  const buySkill = id => { if (!canBuy(id)) return false; const k = skillBy[id], l = lvls[id] || 0; essence -= k.cost(l); lvls[id] = l + 1; dirty = true; bump('skill'); H.emit('skill', { id }); return true }
  const equip = (id, plek = 0) => {
    plek |= 0; if (plek < 0 || plek > 2) return false
    if (id == null) { equipped[plek] = null; dirty = true; return true }
    if (!hats[id] || !owned[id]) return false
    const old = equipped.indexOf(id); if (old >= 0) equipped[old] = equipped[plek]
    equipped[plek] = id; dirty = true; return true
  }

  const by = d => { let b = d.by && typeof d.by === 'object' ? d.by.type : d.by; b = String(b || d.h?.dieBy || ''); return b === 'burn' ? 'fire' : b === 'freeze' ? 'frost' : b }
  const touch = (h, t) => { if (h && typeof h === 'object' && H.TRAPS.includes(t)) { let s = touched.get(h); if (!s) touched.set(h, s = new Set()); s.add(t) } }
  // iemand uit H.CAST: de sim mag h.cast zetten, anders op naam en soort
  const castOf = h => (H.CAST || []).find(c => h.cast ? h.cast === c.id : h.type === c.type && c.name.includes(h.name))?.id
  const countChoices = () => { const n = Object.keys(H.S?.story?.choices || {}).length; if (n > choicesN) { bump('choice', n - choicesN); setMax('m_choice', n) } choicesN = n }
  const walked = () => { const w = +H.S?.gloop?.walk || 0, m = Math.floor((w - walk0) / 40); if (m > 0) bump('walk', m); if (m > 0 || w < walk0) walk0 = w } // 40 pixels is een meter
  let backAt = '', choicesN = 0, walk0 = 0, bossDown = 0
  let wired = false
  const wire = () => {
    if (wired) return; wired = true
    const on = (n, f) => H.on(n, d => { sync(); f(d || {}) })
    on('nightStart', d => {
      for (const k in night) delete night[k]; for (const k in at) delete at[k]
      at.night = now(); walk0 = +H.S?.gloop?.walk || 0; backAt = ''; bossDown = 0; countChoices(); startHearts = H.S?.hearts ?? null; skipped = false; touched = new WeakMap(); dead = new WeakSet(); last = [-99, -99]
      for (const q of quests) if (qdef[q.id][3] === 'night') q.n = 0
      fillQuests()
      if (H.S?.relics?.includes('coinflip')) H.fx?.text?.(320, 130, coin() ? H.T('Munt: +70% schade van vallen', 'Coin: +70% trap damage') : H.T('Munt: -20% schade van vallen', 'Coin: -20% trap damage'), coin() ? 'gold' : 'grey', true)
    })
    on('heroSpawn', ({ h }) => { if (h?.type && (H.HEROES.includes(h.type))) { const n = H.S?.night || 1; if (!(seen[h.type] <= n)) seen[h.type] = n } })
    on('heroHit', d => touch(d.h, by(d)))
    on('trapFire', ({ tr, h, miss }) => { if (!tr?.type || miss) return; bump('fire_' + tr.type); touch(h, tr.type) })
    on('heroDeath', d => {
      const h = d.h; if (!h || dead.has(h)) return; dead.add(h)
      const b = by(d), ty = h.type; touch(h, b); essence += 1
      bump('catch'); if (b) { bump('by_' + b); bump('by_' + b + '_' + ty) } bump('c_' + ty)
      for (const t of touched.get(h) || []) { bump('t_' + t); bump('t_' + t + '_' + ty) }
      const who = castOf(h); if (who) { bump('villager'); bump('vc_' + who); if (H.S?.story?.village?.teased?.includes?.(who)) bump('teased'); setMax('m_cast', H.CAST.filter(c => totals['vc_' + c.id]).length) }
      if (h.visits > 0) bump('again'); if (h.loot) bump('loot')
      const n = now(); if (n - last[1] <= 1 && n >= last[1]) bump('double'); if (n - last[0] <= 1 && n >= last[0]) bump('triple'); last = [last[1], n]
    })
    on('bossDeath', ({ h }) => { essence += 10; bump('boss'); bossDown++; if (h?.type) bump('boss_' + h.type) })
    on('ooze', () => { at.ooze = now(); bump('ooze') })
    on('heroSwing', ({ hit }) => { if (hit === false && !(H.S?.gloop?.inv > 0)) { at.dodge = at.dodgeOpen = now(); bump('dodge') } }) // onkwetsbaar na een klap telt niet als ontwijken
    on('gloopHit', () => { at.smack = now(); bump('smack') })
    on('hatBack', ({ id, x }) => { backAt = id + '|' + x + '|' + now() }) // meteen gevolgd door hatGrab als Gloop hem zelf pakt
    on('hatGrab', ({ id, x }) => { at.grab = now(); bump(backAt === id + '|' + x + '|' + now() ? 'back' : 'grab'); backAt = '' })
    on('storyChoice', ({ id, pick }) => { countChoices(); if (typeof id === 'string' && typeof pick === 'string') bump('ch_' + id + '_' + pick) })
    on('introEnd', ({ village: v }) => { v = v || {}; const te = Array.isArray(v.teased) ? new Set(v.teased).size : 0; if (v.pie) bump('v_pie'); bump('v_broken', +v.broken || 0); bump('v_teased', te); if (te) setMax('m_teased', te) })
    on('heroSteal', () => { at.steal = now(); bump('steal') })
    on('gold', ({ n }) => bump('gold', +n))
    on('bite', ({ hit, auto }) => { if (auto) return; bump('bite'); if (hit) { if (within('ooze', 2)) bump('divebite'); if (within('dodgeOpen', 2)) { bump('counter'); delete at.dodgeOpen } at.bite = now(); bump('bitehit'); setMax('m_streak', ++streak) } else streak = 0 })
    on('spit', () => { at.spit = now(); bump('spit') })
    on('slam', () => { at.slam = now(); bump('slam') })
    on('route', () => { at.route = now(); bump('route') })
    on('combo', ({ id }) => { at.combo = now(); bump('combo'); if (typeof id === 'string') bump('co_' + id); setMax('nm_combo', night.combo) })
    on('trapPlace', () => bump('place')); on('trapUpgrade', () => bump('upgrade'))
    on('relicPick', () => { dirty = true; bump('relic'); countChoices() })
    on('hatGet', ({ id }) => {
      if (!hats[id]) return
      const fresh = !owned[id]; owned[id] = Math.min(999, (owned[id] || 0) + 1); publish(); bump('hat'); if (fresh) bump('hatnew')
      setMax('nm_hats', Object.keys(owned).length)
    })
    on('nightEnd', ({ win, stars: st }) => {
      const S = H.S || {}, n = S.night || 1; walked(); countChoices()
      if (!win) { clean3 = 0; return }
      st = H.clamp(st | 0, 0, 3); const more = Math.max(0, st - (stars[n] || 0)); if (more) { stars[n] = st; essence += 2 * more; bump('starsum', more) }
      essence += 1; bump('nightwin'); setMax('nm_night', n); if (st === 3) bump('star3')
      if (startHearts == null || S.hearts >= startHearts) { bump('perfect'); setMax('m_perfect', ++clean3) } else clean3 = 0
      if (!night.smack) { bump('untouched'); if (bossDown) bump('bossclean') }
      if (!night.steal) bump('nosteal'); if (!night.bite) bump('nobite')
      const tr = nTraps(), ki = nKinds(); if (tr <= 4) bump('few'); if (ki >= 5) bump('kinds'); if (ki <= 2) bump('twokinds')
      if (S.gold >= 150) bump('rich')
      if (daily) { if (daily.seed !== dailyBest.seed || n > dailyBest.night) dailyBest = { seed: daily.seed, night: n }; if (dailyPaid !== daily.seed) { dailyPaid = daily.seed; essence += 15 } }
    })
  }

  // ---------- bewaren ----------
  const wipe = o => { for (const k in o) delete o[k] }
  const reset = () => {
    essence = 0; equipped = [null, null, null]; quests = []; recent = []; daily = null; dailyPaid = 0; dailyBest = { seed: 0, night: 0 }; streak = clean3 = 0
    for (const o of [lvls, owned, totals, night, got, stars, seen, at, hatOut]) wipe(o)
    publish(); fillQuests()
  }
  const serialize = () => ({ v: 1, essence, skills: { ...lvls }, owned: { ...owned }, equipped: [...equipped], quests: quests.map(q => ({ id: q.id, n: q.n })), recent: [...recent], done: Object.keys(got), totals: { ...totals }, stars: { ...stars }, seen: { ...seen }, daily: daily?.seed || 0, dailyPaid, dailyBest: { ...dailyBest } })
  const int = (v, a, b) => typeof v === 'number' && Number.isFinite(v) ? H.clamp(Math.floor(v), a, b) : a
  const obj = v => v && typeof v === 'object' && !Array.isArray(v) ? v : {}, arr = v => Array.isArray(v) ? v : []
  const restore = o => {
    if (typeof o === 'string') try { o = JSON.parse(o) } catch (e) { o = null }
    const good = !!o && typeof o === 'object' && !Array.isArray(o); o = obj(o)
    reset(); essence = int(o.essence, 0, 1e6)
    const sk = obj(o.skills); for (const k of skills) if (has(sk, k.id)) { const l = int(sk[k.id], 0, k.max); if (l && k.needs.every(n => lvls[n])) lvls[k.id] = l } // rijen staan op volgorde
    const ow = obj(o.owned); for (const id of H.HATS) if (has(ow, id)) { const n = int(ow[id], 0, 999); if (n) owned[id] = n }
    arr(o.equipped).slice(0, 3).forEach((id, i) => { if (typeof id === 'string' && owned[id] && !equipped.includes(id)) equipped[i] = id })
    const to = obj(o.totals); let c = 0; for (const k of Object.keys(to)) if (/^[a-z][a-z0-9_]{0,40}$/i.test(k) && c++ < 1500) { const n = int(to[k], 0, 1e9); if (n) totals[k] = n }
    for (const id of arr(o.done)) if (A.some(a => a[0] === id)) got[id] = 1
    const st = obj(o.stars); for (const k of Object.keys(st).slice(0, 2000)) if (/^\d{1,5}$/.test(k)) { const n = int(st[k], 0, 3); if (n) stars[k] = n }
    const se = obj(o.seen); for (const h of H.HEROES) if (has(se, h)) { const n = int(se[h], 0, 9999); if (n) seen[h] = n }
    recent = arr(o.recent).filter(x => typeof x === 'string' && qdef[x]).slice(-8)
    quests = []; for (const q of arr(o.quests)) if (q && typeof q.id === 'string' && qdef[q.id] && quests.length < 3 && !quests.some(x => x.id === q.id)) quests.push(mkQuest(q.id, int(q.n, 0, qdef[q.id][2] - 1)))
    const ds = int(o.daily, 0, 99999999); if (ds) daily = mkDaily(ds)
    dailyPaid = int(o.dailyPaid, 0, 99999999); const db = obj(o.dailyBest); dailyBest = { seed: int(db.seed, 0, 99999999), night: int(db.night, 0, 9999) }
    // of ze nog kunnen, kijken we pas bij een nieuwe H.S of nightStart: hier kan H.S nog het oude spel zijn
    while (quests.length < 3) quests.push(pickQuest())
    publish(); return good
  }
  const mkDaily = seed => ({ seed, mutator: dailyMutator(seed) })

  H.meta = {
    init() { wire(); if (quests.length < 3) fillQuests() },
    mod, describe, relic: id => relics[id] || null, relicIds: Object.keys(relics), rollRelics, styles, get style() { return styleCount().lead },
    skills, branches: Object.keys(BR).map(id => ({ id, x: BR[id][0], get name() { return T(BR[id][1]) } })), skillLvl: id => lvls[id] || 0, canBuy, buySkill,
    get essence() { return essence }, set essence(v) { if (Number.isFinite(v)) essence = Math.max(0, Math.floor(v)) },
    get quests() { return quests },
    skipQuest(i) { if (skipped || !quests[i]) return false; skipped = true; recent.push(quests[i].id); if (recent.length > 8) recent.shift(); quests.splice(i, 1); quests.splice(i, 0, pickQuest()); return true }, // 1 keer per nacht
    hat(id) { sync(); return hat(id) }, hatLevel, equip, sets: SETS, get equipped() { return equipped }, get owned() { return { ...owned } },
    achievements, get totals() { return { ...totals } },
    mutators: MUT, dailySeed, dailyMutator, get daily() { return daily }, get dailyBest() { return { ...dailyBest } },
    startDaily() { daily = mkDaily(dailySeed()); dirty = true; return daily }, endDaily() { daily = null; dirty = true },
    serialize, restore, reset, _defs: { NEEDS, LESS, FLAGTXT, R, Q, A, HATS, SETS, ADD, MUL } // alleen voor test/meta.js
  }
})()
