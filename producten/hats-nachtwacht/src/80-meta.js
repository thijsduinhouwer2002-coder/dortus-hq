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
 flag_spitsticky   Wie door Gloops spuug geraakt wordt, plakt 1,5 s vast (geen effect op bazen).
 flag_slamreload   Na een dreun van Gloop zijn alle vallen in de gang van de hendel (S.route) meteen klaar.
 flag_bitelow      Een hap slikt elke gewone held met minder dan 30% leven in een keer door (geen bazen).
 flag_alarm        Steelt een held (heroSteal), dan zijn alle vallen meteen klaar.
 flag_secondheart  Het eerste hart dat je elke nacht zou verliezen, telt niet.

=== MODS === altijd via H.meta.mod(naam), elke keer vers opvragen: sommige veranderen midden in de nacht.
 Keer (standaard 1): dmgAll (schade van alle vallen), dmg_<val> (extra keer dmgAll), cdAll (wachttijd vallen, lager is sneller), goldMul (goud van gevangen helden),
   biteDmg (schade van hap, spuug EN dreun), biteCd, spitCd, slamCd, slowPow (hoe lang lijm en vertraging duren), burnPow (brandschade), freezeDur, heroSpeed (loopsnelheid),
   comboMul (bonus van combinaties), refund (keer sellValue), price (prijs van vallen en verbeteren).
 Plus (standaard 0): startGold, hearts (extra maxHearts, kan negatief), trapSlots (bij trapLimit), chain (extra sprongen tesla), luckHat (0,1 = 10% extra kans op een hoed),
   rareHero (0,1 = 10% extra kans op een bijzondere held), interest (0,1 = 10% rente over S.gold na een gewonnen nacht, hooguit 40 goud),
   combo_time (extra seconden waarin een combinatie doortelt), combo_gold (goud per combinatie).
 hearts en trapSlots opnieuw uitrekenen bij nightStart, relicPick en skill.

=== WIE DOET WAT ===
 META is de baas over H.S.owned: sim telt NIET op, maar stuurt hatGet{id,x,y,fresh}; H.S.owned is een kopie die META ververst. fresh = !H.S.owned[id] voor het sturen.
 META geeft zelf essence (vangst 1, baas 10, sterren, opdrachten, prestaties). Sim hoeft bij 'quest' niets te doen.
 Sim is de baas over S.relics (pickRelic zet id erin en stuurt relicPick). Sim.save bewaart H.meta.serialize(), sim.load roept H.meta.restore(o).
 newGame roept NIET reset() aan: hoeden, vaardigheden en prestaties blijven, daarom speel je nog een keer. reset() wist echt alles.
 rollRelics(n) kan in de eindeloze modus minder dan n geven als alles op is: sla de keuze dan over.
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
  const MUL = { dmgAll: [.4, 3.5], cdAll: [.4, 1.8], goldMul: [.4, 3], biteDmg: [.4, 4], biteCd: [.3, 2.2], spitCd: [.3, 2.2], slamCd: [.3, 2.2], slowPow: [.5, 2.5], burnPow: [.4, 3], freezeDur: [.5, 2.5], heroSpeed: [.5, 1.5], comboMul: [.5, 3.5], refund: [.5, 1.6], price: [.5, 1.6] }
  for (const t of H.TRAPS) MUL['dmg_' + t] = [.5, 3]
  const TN = { spikes: ['prikkers', 'spikes'], spring: ['springveer', 'spring'], glue: ['lijm', 'glue'], fire: ['vuurval', 'fire trap'], frost: ['vorstval', 'frost trap'], axe: ['bijl', 'axe'], mimic: ['kist', 'mimic'], tesla: ['tesla', 'tesla'], portal: ['poort', 'portal'], magnet: ['magneet', 'magnet'] }
  const TXT = {
    dmgAll: ['schade van vallen', 'trap damage'], cdAll: ['wachttijd van vallen', 'trap cooldown'], goldMul: ['goud van helden', 'gold from heroes'],
    biteDmg: ['schade van Gloop', 'Gloop damage'], biteCd: ['wachttijd van happen', 'bite cooldown'], spitCd: ['wachttijd van spugen', 'spit cooldown'], slamCd: ['wachttijd van de dreun', 'slam cooldown'],
    slowPow: ['plaktijd', 'sticky time'], burnPow: ['brandschade', 'burn damage'], freezeDur: ['vriestijd', 'freeze time'], heroSpeed: ['snelheid van helden', 'hero speed'],
    comboMul: ['bonus van combinaties', 'combo bonus'], refund: ['goud bij verkopen', 'gold when selling'], price: ['prijs van vallen', 'trap prices'],
    startGold: ['goud bij de start', 'starting gold'], hearts: ['hart', 'heart'], trapSlots: ['plek voor een val', 'trap slot'], chain: ['sprong van de tesla', 'tesla jump'],
    luckHat: ['kans op een hoed', 'hat chance'], rareHero: ['kans op een bijzondere held', 'rare hero chance'], interest: ['rente na elke gewonnen nacht', 'interest after each won night'],
    combo_time: ['s tijd voor combinaties', 's combo time'], combo_gold: ['goud per combinatie', 'gold per combo'], hatPow: ['kracht van je hoeden', 'hat bonus power']
  }
  for (const t in TN) TXT['dmg_' + t] = ['schade van de ' + TN[t][0], TN[t][1] + ' damage']
  const MANY = { hearts: ['harten', 'hearts'], trapSlots: ['plekken voor een val', 'trap slots'], chain: ['sprongen van de tesla', 'tesla jumps'] }
  const PCT = { luckHat: 1, rareHero: 1, interest: 1, hatPow: 1 }
  const sg = v => (v < 0 ? '-' : '+') + Math.abs(v)
  const describe = m => Object.keys(m).map(k => {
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
  // [id, zeldzaamheid 0..2, icoon, val die je nodig hebt, naam, tekst, {mods}, {mod: functie}]
  const R = [
    // spelregels (vlaggen)
    ['firespread', 1, 'fire', 'fire', ['Brandstapel', 'Spreading Embers'], ['Je vuurval steekt ook het volgende vak aan. Delen is lief.', 'Your fire trap also burns the next tile. Sharing is caring.'], { flag_firespread: 1 }],
    ['freebite', 2, 'bite', null, ['Derde Kies', 'Third Molar'], ['Elke derde hap die raakt heeft geen wachttijd. Tellen is ook sport.', 'Every third bite that hits has no cooldown. Counting is a sport too.'], { flag_freebite: 1 }],
    ['gluegold', 0, 'glue', 'glue', ['Plakgeld', 'Sticky Cash'], ['Wie in je lijm plakt, verliest 2 goud. En een schoen.', 'Heroes stuck in glue drop 2 gold. And a shoe.'], { flag_gluegold: 1 }],
    ['axewide', 1, 'axe', 'axe', ['Te Lange Steel', 'Overlong Handle'], ['Je bijl raakt ook de vakken ernaast, voor de helft van de schade.', 'Your axe also hits the tiles beside it, for half damage.'], { flag_axewide: 1 }],
    ['frostshatter', 1, 'frost', 'frost', ['Splintervorst', 'Shatterfrost'], ['Vang je een bevroren held, dan bevriest wie vlakbij staat ook even.', 'Catch a frozen hero and those close by freeze for a moment.'], { flag_frostshatter: 1 }],
    ['springdomino', 1, 'spring', 'spring', ['Dominoveer', 'Domino Spring'], ['Wie wegvliegt van je springveer, raakt iedereen onderweg.', 'Heroes thrown by your spring hit everyone on the way.'], { flag_springdomino: 1 }],
    ['spikefinish', 0, 'spikes', 'spikes', ['Laatste Punt', 'Final Point'], ['Prikkers doen dubbele schade op helden met minder dan half leven.', 'Spikes deal double damage to heroes below half life.'], { flag_spikefinish: 1 }],
    ['mimichungry', 2, 'mimic', 'mimic', ['Nooit Vol', 'Never Full'], ['Vangt je kist een held, dan kan hij meteen weer happen.', 'When your mimic catches a hero, it can snap again at once.'], { flag_mimichungry: 1 }],
    ['teslacharge', 1, 'tesla', 'tesla', ['Oplader', 'Charger'], ['Schiet je tesla, dan wachten de vallen ernaast 1 seconde minder.', 'When your tesla fires, the traps beside it wait 1 second less.'], { flag_teslacharge: 1 }],
    ['portalforget', 1, 'portal', 'portal', ['Gat in het Geheugen', 'Memory Hole'], ['Wie door je poort gaat, vergeet al je vallen en loopt even langzaam.', 'Heroes sent through your portal forget all your traps and walk slowly for a bit.'], { flag_portalforget: 1 }],
    ['magnetgold', 0, 'magnet', 'magnet', ['Zakkenroller', 'Pickpocket'], ['Je magneet trekt ook 3 goud uit elke held. Goud is niet magnetisch. Niet zeggen.', 'Your magnet also pulls 3 gold from each hero. Gold is not magnetic. Hush.'], { flag_magnetgold: 1 }],
    ['spitsticky', 1, 'spit', null, ['Plakspuug', 'Sticky Spit'], ['Wie spuug van Gloop krijgt, plakt even vast. Bazen niet.', 'Heroes hit by Gloop spit stick for a moment. Bosses do not.'], { flag_spitsticky: 1 }],
    ['slamreload', 2, 'slam', null, ['Uit en Weer Aan', 'Off and On Again'], ['Na een dreun zijn alle vallen in de gang van je hendel meteen klaar.', 'After a slam, all traps in the lane of your lever are ready at once.'], { flag_slamreload: 1 }],
    ['bitelow', 1, 'bite', null, ['Restjes', 'Leftovers'], ['Gloop slikt een held met minder dan 30% leven in een hap door. Bazen niet.', 'Gloop swallows heroes below 30% life in one bite. Not bosses.'], { flag_bitelow: 1 }],
    ['alarm', 1, 'clock', null, ['Alarmbel', 'Alarm Bell'], ['Steelt een held, dan zijn al je vallen meteen klaar.', 'When a hero steals, all your traps are ready at once.'], { flag_alarm: 1 }],
    ['secondheart', 2, 'heart', null, ['Reservehart', 'Spare Heart'], ['Het eerste hart dat je elke nacht verliest, telt niet.', 'The first heart you lose each night does not count.'], { flag_secondheart: 1 }],
    // meebewegend
    ['emptiness', 1, 'slot', null, ['Minder is Meer', 'Less is More'], ['Elk leeg vak in een open gang: +4% schade van vallen.', 'Each empty tile in an open lane: +4% trap damage.'], {}, { dmgAll: () => 1 + .04 * Math.max(0, openLanes() * 5 - nTraps()) }],
    ['solitude', 2, 'star', null, ['Vier Vrienden', 'Four Friends'], ['Staan er hooguit 4 vallen, dan doen ze +80% schade.', 'With 4 traps or fewer, they deal +80% damage.'], {}, { dmgAll: () => nTraps() <= 4 ? 1.8 : 1 }],
    ['laststand', 1, 'heart', null, ['Koud Zweet', 'Cold Sweat'], ['Met nog 1 hart: +60% schade van vallen en van Gloop.', 'At 1 heart: +60% trap damage and Gloop damage.'], {}, { dmgAll: () => H.S?.hearts === 1 ? 1.6 : 1, biteDmg: () => H.S?.hearts === 1 ? 1.6 : 1 }],
    ['towerpride', 1, 'hat', null, ['Hoge Toren', 'Tall Tower'], ['Elke hoed op Gloop: +4% schade van Gloop, tot +60%.', 'Each hat on Gloop: +4% Gloop damage, up to +60%.'], {}, { biteDmg: () => 1 + Math.min(.6, .04 * (H.S?.gloop?.hats?.length || 0)) }],
    ['hoarder', 1, 'coin', null, ['Slapend Geld', 'Sleeping Money'], ['Elke 50 goud die je bewaart: +4% schade van vallen, tot +40%.', 'Each 50 gold you keep: +4% trap damage, up to +40%.'], {}, { dmgAll: () => 1 + Math.min(.4, .04 * Math.floor(Math.max(0, +H.S?.gold || 0) / 50)) }],
    ['earlybird', 0, 'clock', null, ['Goed Begin', 'Good Start'], ['De eerste 15 seconden van de nacht: -40% wachttijd van vallen.', 'The first 15 seconds of the night: -40% trap cooldown.'], {}, { cdAll: () => within('night', 15) ? .6 : 1 }],
    ['aftertaste', 1, 'bite', null, ['Nasmaak', 'Aftertaste'], ['Na een hap die raakt: 4 seconden -35% wachttijd van vallen.', 'After a bite that hits: 4 seconds of -35% trap cooldown.'], {}, { cdAll: () => within('bite', 4) ? .65 : 1 }],
    ['aftershock', 0, 'slam', null, ['Naschok', 'Aftershock'], ['Na een dreun lopen helden 5 seconden 30% langzamer.', 'After a slam, heroes walk 30% slower for 5 seconds.'], {}, { heroSpeed: () => within('slam', 5) ? .7 : 1 }],
    ['snowball', 1, 'combo', null, ['Sneeuwbal', 'Snowball'], ['Na een combinatie: 3 seconden +50% schade van vallen.', 'After a combo: 3 seconds of +50% trap damage.'], {}, { dmgAll: () => within('combo', 3) ? 1.5 : 1 }],
    ['variety', 1, 'dice', null, ['Gemengde Schaal', 'Mixed Platter'], ['Elke soort val die staat: +4% schade van vallen.', 'Each kind of trap you have placed: +4% trap damage.'], {}, { dmgAll: () => 1 + .04 * nKinds() }],
    ['specialist', 1, 'star', null, ['Vakidioot', 'One Trick'], ['Staan er hooguit 2 soorten vallen, dan -30% wachttijd van vallen.', 'With 2 kinds of trap or fewer: -30% trap cooldown.'], {}, { cdAll: () => nKinds() <= 2 ? .7 : 1 }],
    ['grudge', 0, 'bite', null, ['Lange Tenen', 'Sore Loser'], ['Is er deze nacht gestolen, dan -50% wachttijd van happen.', 'If a hero stole this night: -50% bite cooldown.'], {}, { biteCd: () => within('steal', 1e6) ? .5 : 1 }],
    ['railway', 1, 'boot', null, ['Wisselstoring', 'Signal Failure'], ['Haal je de hendel over, dan lopen helden 4 seconden 35% langzamer.', 'Pull the lever and heroes walk 35% slower for 4 seconds.'], {}, { heroSpeed: () => within('route', 4) ? .65 : 1 }],
    ['fullhouse', 0, 'slot', null, ['Vol Huis', 'Full House'], ['Staan er 8 of meer vallen, dan -15% wachttijd van vallen.', 'With 8 traps or more: -15% trap cooldown.'], {}, { cdAll: () => nTraps() >= 8 ? .85 : 1 }],
    ['tasting', 0, 'spit', null, ['Voorproefje', 'Appetizer'], ['Na spugen: 4 seconden +50% schade van Gloop.', 'After spitting: 4 seconds of +50% Gloop damage.'], {}, { biteDmg: () => within('spit', 4) ? 1.5 : 1 }],
    // ruil: iets erbij, iets eraf (tekst met getallen komt uit de mods zelf)
    ['glassteeth', 2, 'heart', null, ['Glazen Gebit', 'Glass Teeth'], ['Mooi, maar niet laten vallen.', 'Pretty. Do not drop.'], { dmgAll: 1.5, biteDmg: 1.5, hearts: -1 }],
    ['slowcook', 1, 'fire', 'fire', ['Sudderpan', 'Slow Cooker'], ['Laag vuur, lange avond.', 'Low heat, long evening.'], { burnPow: 1.7, dmg_spikes: .8 }],
    ['heavyaxe', 1, 'axe', 'axe', ['Te Zware Bijl', 'Too Heavy Axe'], ['Hij gaat maar een kant op: omlaag.', 'It only goes one way: down.'], { dmg_axe: 1.8, cdAll: 1.08 }],
    ['bigbelly', 1, 'bite', null, ['Grote Hap', 'Big Bite'], ['Kauwen kost tijd.', 'Chewing takes time.'], { biteDmg: 2, biteCd: 1.5 }],
    ['nibbler', 0, 'bite', null, ['Knabbelaar', 'Nibbler'], ['Kleine hapjes, geen pauze.', 'Tiny bites, no breaks.'], { biteCd: .5, biteDmg: .7 }],
    ['redcarpet', 1, 'coin', null, ['Rode Loper', 'Red Carpet'], ['Rijke gasten. Ze hebben haast.', 'Rich guests. They are in a hurry.'], { rareHero: .15, goldMul: 1.25, heroSpeed: 1.1 }],
    ['bargainbin', 0, 'coin', null, ['Koopjesbak', 'Bargain Bin'], ['Licht beschadigd. Net als de helden straks.', 'Slightly damaged. Like the heroes soon.'], { price: .7, dmgAll: .92 }],
    ['piggybank', 1, 'coin', null, ['Spaarvarken', 'Piggy Bank'], ['Het knort als je iets koopt.', 'It grunts when you buy things.'], { interest: .1, goldMul: .85 }],
    ['returns', 0, 'coin', null, ['Bonnetje Bewaard', 'Kept the Receipt'], ['Verbouwen mag. Elke nacht weer.', 'Rebuild all you like. Every night.'], { refund: 1.4, price: .95 }],
    ['cramped', 1, 'slot', null, ['Volgestouwd', 'Crammed'], ['Er past altijd nog iets bij.', 'There is always room for one more.'], { trapSlots: 2, dmgAll: .92 }],
    ['syrup', 0, 'glue', 'glue', ['Stroopvat', 'Barrel of Syrup'], ['Ruikt naar pannenkoek. Voelt als maandag.', 'Smells like pancakes. Feels like Monday.'], { slowPow: 1.4 }],
    ['freezer', 0, 'frost', 'frost', ['Vrieskist', 'Chest Freezer'], ['Achter de erwten, naast een ridder.', 'Behind the peas, next to a knight.'], { freezeDur: 1.45 }],
    ['extension', 1, 'tesla', 'tesla', ['Verlengsnoer', 'Extension Cord'], ['Niet goedgekeurd. Wel lang.', 'Not approved. Very long.'], { chain: 2, dmg_tesla: .85 }],
    ['neighbours', 1, 'combo', null, ['Goede Buren', 'Good Neighbours'], ['Alleen zijn ze niks. Samen ook niet, maar harder.', 'Alone they are nothing. Together too, but louder.'], { comboMul: 1.6, dmgAll: .92 }],
    ['hatrod', 0, 'hat', null, ['Hoedenhengel', 'Hat Rod'], ['Je vangt er alles mee, behalve vis.', 'Catches everything but fish.'], { luckHat: .12 }],
    ['metronome', 0, 'combo', null, ['Metronoom', 'Metronome'], ['Tik. Tak. Au.', 'Tick. Tock. Ouch.'], { combo_time: 1.5, combo_gold: 3 }],
    ['spareslime', 0, 'heart', null, ['Potje Slijm', 'Jar of Slime'], ['Voor noodgevallen. Of op brood.', 'For emergencies. Or on toast.'], { hearts: 1, goldMul: .92 }],
    ['heavybottom', 1, 'slam', null, ['Zware Kont', 'Heavy Bottom'], ['Zitten is ook aanvallen.', 'Sitting is also attacking.'], { slamCd: .5, biteCd: 1.2 }],
    ['cherrypits', 0, 'spit', null, ['Kersenpitten', 'Cherry Pits'], ['Gloop won ooit een wedstrijd. Er deed niemand mee.', 'Gloop once won a contest. Nobody else came.'], { spitCd: .5, biteDmg: .88 }]
  ]
  const RAR = ['common', 'rare', 'legendary']
  const relics = map()
  const flagText = m => Object.keys(m).every(k => k.startsWith('flag_'))
  for (const [id, rar, icon, trap, name, desc, mods, dyn] of R) relics[id] = {
    id, rarity: RAR[rar], rar, icon, trap, mods, dyn: dyn || null,
    get name() { return T(name) }, get desc() { return T(desc) + (flagText(mods) ? '' : ' ' + describe(mods) + '.') }
  }

  // ---------- vaardigheden ----------
  // [id, naam, grap, max, prijs, kolom 0..2 van de tak, rij 0..4, needs, {mod per niveau}, {dyn}]
  const TREE = {
    hunger: [
      ['jaws', ['Stevige Kaken', 'Strong Jaws'], ['Gloop heeft geen kaken. Toch.', 'Gloop has no jaws. Still.'], 3, 4, 1, 0, [], { biteDmg: .1 }],
      ['gulp', ['Snelle Slok', 'Quick Gulp'], ['Kauwen is voor mensen.', 'Chewing is for people.'], 3, 6, 0, 1, ['jaws'], { biteCd: -.07 }],
      ['drool', ['Speekselklier', 'Drool Gland'], ['Een heel orgaan, alleen voor jou.', 'A whole organ, just for you.'], 3, 6, 2, 1, ['jaws'], { spitCd: -.08 }],
      ['dessert', ['Toetje', 'Dessert'], null, 2, 10, 0, 2, ['gulp'], {}, { cdAll: l => within('bite', 3) ? 1 - .1 * l : 1 }, l => [`Na een hap die raakt: 3 seconden -${10 * l}% wachttijd van vallen.`, `After a bite that hits: 3 seconds of -${10 * l}% trap cooldown.`]],
      ['gluespit', ['Kleefspuug', 'Tacky Spit'], null, 1, 24, 2, 2, ['drool'], { flag_spitsticky: 1 }, null, () => relicText('spitsticky')],
      ['scraps', ['Bord Leeg', 'Clean Plate'], null, 1, 28, 0, 3, ['dessert'], { flag_bitelow: 1 }, null, () => relicText('bitelow')],
      ['belly', ['Buikdreun', 'Belly Slam'], ['Techniek: vallen.', 'Technique: falling.'], 3, 8, 2, 3, ['gluespit'], { slamCd: -.08 }],
      ['molar', ['Eeuwige Honger', 'Endless Hunger'], null, 1, 60, 1, 4, ['scraps', 'belly'], { flag_freebite: 1 }, null, () => relicText('freebite')]
    ],
    traps: [
      ['tools', ['Scherp Gereedschap', 'Sharp Tools'], ['Eindelijk iemand die slijpt.', 'Finally, someone sharpens.'], 3, 4, 1, 0, [], { dmgAll: .06 }],
      ['grease', ['Vet op de Veren', 'Greased Springs'], ['Piept niet meer. Jammer.', 'No more squeaking. Pity.'], 3, 7, 0, 1, ['tools'], { cdAll: -.05 }],
      ['chainlove', ['Teamwerk', 'Teamwork'], ['Vallen gaan samen op cursus.', 'The traps went on a course together.'], 3, 6, 2, 1, ['tools'], { comboMul: .12 }],
      ['room', ['Ruimte Zat', 'Plenty of Room'], ['Het is een kerker, geen museum.', 'It is a dungeon, not a museum.'], 2, 18, 0, 2, ['grease'], { trapSlots: 1 }],
      ['patience', ['Nog Even', 'Hold On'], ['Wacht. Wacht. Nu.', 'Wait. Wait. Now.'], 3, 7, 2, 2, ['chainlove'], { combo_time: .4 }],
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
      get desc() { const l = Math.min(max, Math.max(1, (lvls[id] || 0) + (lvls[id] < max || !lvls[id] ? 1 : 0))); return text ? T(text(l)) : T(joke) + ' ' + describe(perLvl(mods, l)) + '.' }, // toont wat het volgende niveau in totaal geeft
      cost: l => Math.round(base * (1 + .75 * Math.max(0, l | 0))) }
    skills.push(k); skillBy[id] = k
  }

  // ---------- hoeden ----------
  // [id, zeldzaamheid, naam, beschrijving, bonus op niveau 1]
  const HATS = [
    ['h_peasant', 0, ['Strohoed', 'Straw Hat'], ['Met een beetje boer er nog aan.', 'Still has some farmer on it.'], { startGold: 10 }],
    ['h_thief', 0, ['Dievenkap', 'Thief Hood'], ['Gestolen. Dus nu dubbel gestolen.', 'Stolen. So now twice stolen.'], { goldMul: 1.06 }],
    ['h_knight', 0, ['Blikken Helm', 'Tin Helmet'], ['Ruikt naar moed en soep.', 'Smells of courage and soup.'], { dmg_axe: 1.12 }],
    ['h_mage', 0, ['Puntmuts', 'Pointy Hat'], ['De punt doet niets. Niet verklappen.', 'The point does nothing. Tell no one.'], { spitCd: .93 }],
    ['h_bard', 0, ['Zangershoed', 'Singer Hat'], ['Neuriet nog. Zet hem af om te slapen.', 'Still humming. Remove before sleep.'], { combo_time: .4 }],
    ['h_priest', 0, ['Mijter', 'Mitre'], ['Gezegend. Helpt niet tegen slijm.', 'Blessed. Useless against slime.'], { freezeDur: 1.1 }],
    ['h_dwarf', 0, ['Mijnhelm', 'Mining Helmet'], ['Maat: extra breed.', 'Size: extra wide.'], { price: .95 }],
    ['h_ranger', 0, ['Jagershoed', 'Ranger Hat'], ['Zag alles aankomen. Bijna alles.', 'Saw everything coming. Almost.'], { dmg_spikes: 1.1 }],
    ['h_barbarian', 0, ['Vechthelm', 'Battle Helmet'], ['Van binnen verrassend zacht.', 'Surprisingly soft inside.'], { biteDmg: 1.1 }],
    ['h_ghost', 1, ['Spookhoed', 'Ghost Hat'], ['Weegt niets. Kijkt terug.', 'Weighs nothing. Looks back.'], { heroSpeed: .96 }],
    ['h_pirate', 1, ['Kapiteinshoed', 'Captain Hat'], ['Er zit een kaart in. Van een pizzeria.', 'There is a map inside. To a pizzeria.'], { goldMul: 1.05, startGold: 10 }],
    ['h_alchemist', 0, ['Labhoed', 'Lab Hat'], ['Borrelt als je knikt.', 'Bubbles when you nod.'], { burnPow: 1.1 }],
    ['h_ninja', 1, ['Ninjakap', 'Ninja Hood'], ['Zie je hem? Nee? Dan werkt hij.', 'Can you see it? No? Then it works.'], { cdAll: .96 }],
    ['h_tourist', 0, ['Vakantiehoed', 'Holiday Hat'], ['Factor 50 zit er nog op.', 'Still has sunscreen on it.'], { rareHero: .03 }],
    ['h_peasant2', 1, ['Zondagse Strohoed', 'Sunday Straw Hat'], ['Voor naar de kerk. Of de kerker.', 'For church. Or a dungeon.'], { startGold: 20 }],
    ['h_thief2', 1, ['Meesterdievenkap', 'Master Thief Hood'], ['De eigenaar mist hem. Wij niet.', 'The owner misses it. We do not.'], { goldMul: 1.1 }],
    ['h_knight2', 1, ['Paradehelm', 'Parade Helmet'], ['Nog nooit in een gevecht geweest. Tot gisteren.', 'Never saw battle. Until yesterday.'], { dmg_axe: 1.2, price: .97 }],
    ['h_mage2', 1, ['Extra Puntmuts', 'Pointier Hat'], ['Meer punt. Nog steeds geen doel.', 'More point. Still no purpose.'], { spitCd: .88 }],
    ['h_bard2', 1, ['Sterrenhoed', 'Headliner Hat'], ['Hij kende drie akkoorden.', 'He knew three chords.'], { comboMul: 1.12 }],
    ['h_priest2', 1, ['Hoge Mijter', 'High Mitre'], ['Dichter bij de hemel. Drie centimeter.', 'Closer to heaven. By an inch.'], { freezeDur: 1.18 }],
    ['h_dwarf2', 1, ['Voormanshelm', 'Foreman Helmet'], ['Veiligheid eerst. Dat was het plan.', 'Safety first. That was the plan.'], { price: .92 }],
    ['h_ranger2', 1, ['Boswachtershoed', 'Warden Hat'], ['De bomen vonden hem aardig.', 'The trees liked him.'], { dmg_spikes: 1.15, slowPow: 1.08 }],
    ['h_barbarian2', 1, ['Hoofdmanshelm', 'Chieftain Helmet'], ['Hoe groter de helm, hoe kleiner het plan.', 'The bigger the helmet, the smaller the plan.'], { biteDmg: 1.18 }],
    ['h_ghost2', 2, ['Poltergeisthoed', 'Poltergeist Hat'], ['Ligt elke ochtend ergens anders.', 'Somewhere else every morning.'], { heroSpeed: .93 }],
    ['h_pirate2', 1, ['Admiraalshoed', 'Admiral Hat'], ['Het schip is weg. De hoed bleef drijven.', 'The ship is gone. The hat floated.'], { goldMul: 1.08, startGold: 15 }],
    ['h_alchemist2', 1, ['Professorhoed', 'Professor Hat'], ['Niet schudden. Echt niet.', 'Do not shake. Really.'], { burnPow: 1.18 }],
    ['h_ninja2', 2, ['Schaduwkap', 'Shadow Hood'], ['We hebben hem. Denken we.', 'We have it. We think.'], { cdAll: .93 }],
    ['h_tourist2', 1, ['Souvenirhoed', 'Souvenir Hat'], ['Ik was in de kerker en kreeg alleen deze hoed.', 'I went to a dungeon and all I got was this hat.'], { rareHero: .06 }],
    ['h_kingpip', 2, ['Kroon van Koning Pip', 'Crown of King Pip'], ['Te klein voor zijn ego. Past jou precies.', 'Too small for his ego. Fits you fine.'], { hearts: 1 }],
    ['h_frostqueen', 2, ['IJskroon', 'Ice Crown'], ['Hoofdpijn inbegrepen.', 'Headache included.'], { freezeDur: 1.25, dmg_frost: 1.2 }],
    ['h_baronember', 2, ['Gloeiende Helm', 'Glowing Helmet'], ['Niet bij gordijnen dragen.', 'Do not wear near curtains.'], { burnPow: 1.25, dmg_fire: 1.2 }],
    ['h_archmage', 2, ['Hoed van de Aartsmagier', 'Archmage Hat'], ['Weet alles. Zegt niets. Zucht wel.', 'Knows all. Says nothing. Sighs a lot.'], { cdAll: .92, chain: 1 }],
    ['h_hatmaker', 2, ['Hoed der Hoeden', 'Hat of Hats'], ['Een hoed met een hoed. Hij was de beste.', 'A hat with a hat. He was the best.'], { luckHat: .06, trapSlots: 1 }],
    ['party', 1, ['Feesthoed', 'Party Hat'], ['Er was taart. Was.', 'There was cake. Was.'], { combo_gold: 1 }],
    ['sombrero', 1, ['Sombrero', 'Sombrero'], ['Schaduw voor de hele familie.', 'Shade for the whole family.'], { goldMul: 1.08 }],
    ['chef', 1, ['Koksmuts', 'Chef Hat'], ['Gloop kookt niet. Gloop proeft.', 'Gloop does not cook. Gloop tastes.'], { biteCd: .9 }],
    ['propeller', 1, ['Propellerpet', 'Propeller Cap'], ['Vliegt niet. We hebben het geprobeerd.', 'Does not fly. We tried.'], { slamCd: .88 }],
    ['cone', 1, ['Pion', 'Traffic Cone'], ['Hier wordt gewerkt.', 'Work in progress.'], { heroSpeed: .95 }],
    ['halo', 2, ['Aureool', 'Halo'], ['Gevonden. Echt waar. Gevonden.', 'Found it. Honestly. Found it.'], { hearts: 1, goldMul: .95 }],
    ['moonhat', 2, ['Maanhoed', 'Moon Hat'], ['Het licht aan. Altijd. Irritant.', 'It glows. Always. Annoying.'], { slowPow: 1.15, heroSpeed: .95 }]
  ]
  const hats = map(), owned = map(); for (const [id, rar, name, desc, base] of HATS) hats[id] = { id, rar, rarity: RAR[rar], name, desc, base }
  const NEED = [0, 1, 2, 4, 7, 12] // aantal hoeden voor niveau 1..5
  const hatLevel = id => { const n = owned[id] || 0; let l = 0; while (l < 5 && n >= NEED[l + 1]) l++; return l }
  const WHOLE = { hearts: 1, trapSlots: 1, chain: 1, startGold: 1, combo_gold: 1 }
  const hatBonus = (id, l, pow = 0) => {
    const o = {}, f = (1 + .25 * (Math.max(1, l) - 1)) * (1 + pow), b = hats[id].base
    for (const k in b) { const good = (b[k] - (has(ADD, k) ? 0 : 1)); const down = k === 'goldMul' && good < 0; const v = down ? good : good * f; o[k] = has(ADD, k) ? (WHOLE[k] ? Math.floor(v + 1e-9) : v) : 1 + v }
    return o
  }
  const hatOut = map() // bewaar antwoord tot taal, niveau of kracht verandert
  const hat = id => {
    const h = hats[id]; if (!h) return null
    const l = hatLevel(id), pow = clean('hatPow', cur.hatPow || 0), key = H.lang + l + '|' + pow, c = hatOut[id]
    if (c && c.key === key) return c
    const bonus = hatBonus(id, l, pow), n = owned[id] || 0
    return hatOut[id] = { key, id, name: T(h.name), joke: T(h.desc), desc: T(h.desc) + ' ' + describe(bonus) + '.', bonusText: describe(bonus), rarity: h.rarity, bonus, level: l, nextAt: l < 5 ? NEED[l + 1] : null }
  }
  // sets: worn = alle drie dragen (gewone of zeldzame versie telt allebei), anders = allemaal bezitten
  const base2 = id => id.endsWith('2') ? id.slice(0, -1) : id
  const SETS = [
    ['guild', 1, ['Het Gilde', 'The Guild'], ['h_thief', 'h_ninja', 'h_pirate'], { goldMul: 1.15, price: .92 }],
    ['kitchen', 1, ['Keukenploeg', 'Kitchen Crew'], ['h_peasant', 'h_alchemist', 'chef'], { burnPow: 1.3, biteCd: .9 }],
    ['tincans', 1, ['Oud IJzer', 'Scrap Metal'], ['h_knight', 'h_dwarf', 'h_barbarian'], { dmgAll: 1.12 }],
    ['silence', 1, ['Stiltegroep', 'Quiet Club'], ['h_mage', 'h_priest', 'h_ghost'], { cdAll: .92, freezeDur: 1.1 }],
    ['holiday', 1, ['Groepsreis', 'Package Tour'], ['h_tourist', 'h_bard', 'sombrero'], { rareHero: .08, comboMul: 1.15 }],
    ['roadworks', 1, ['Wegwerkzaamheden', 'Roadworks'], ['cone', 'propeller', 'h_ranger'], { heroSpeed: .92, slamCd: .9 }],
    ['regulars', 0, ['Vaste Klanten', 'The Regulars'], H.HEROES.map(h => 'h_' + h), { startGold: 30, luckHat: .04 }],
    ['sunday', 0, ['Zondagse Kast', 'Sunday Best'], H.HEROES.map(h => 'h_' + h + '2'), { trapSlots: 1, goldMul: 1.1 }],
    ['bosses', 0, ['Bazenplank', 'Boss Shelf'], H.BOSSES.map(b => 'h_' + b), { biteDmg: 1.25, slamCd: .85 }],
    ['oddities', 0, ['Rariteitenkast', 'Cabinet of Oddities'], [...H.SECRET_HATS], { hearts: 1, combo_gold: 2 }]
  ].map(([id, worn, name, list, bonus]) => ({
    id, worn: !!worn, hats: list, bonus, need: list.length, get name() { return T(name) },
    get desc() { return (worn ? H.T('Draag alle 3: ', 'Wear all 3: ') : H.T(`Verzamel alle ${list.length}: `, `Collect all ${list.length}: `)) + describe(bonus) + '.' },
    get have() { let n = 0; for (const h of list) if (worn ? equipped.some(e => e && base2(e) === h) : owned[h]) n++; return n },
    get active() { return this.have === list.length }
  }))

  // ---------- dagelijkse uitdaging ----------
  const MUT = [
    ['goldrush', ['Goudkoorts', 'Gold Rush'], ['Veel goud, veel haast.', 'More gold, more hurry.'], { goldMul: 1.6, heroSpeed: 1.2 }],
    ['glass', ['Glazen Kerker', 'Glass Dungeon'], ['Alles breekt. Ook jij.', 'Everything breaks. You too.'], { dmgAll: 1.7, biteDmg: 1.7, hearts: -2 }],
    ['coldsnap', ['Koudegolf', 'Cold Snap'], ['De verwarming is stuk.', 'The heating is broken.'], { freezeDur: 1.6, burnPow: .5, heroSpeed: .92 }],
    ['diet', ['Gloop op Dieet', 'Gloop on a Diet'], ['Gloop hapt minder. De vallen werken over.', 'Gloop bites less. The traps work late.'], { biteCd: 1.7, cdAll: .75 }],
    ['fashion', ['Modeweek', 'Fashion Week'], ['Iedereen draagt iets moois. Alles is duur.', 'Everyone looks great. Everything is pricey.'], { luckHat: .2, rareHero: .15, price: 1.3 }]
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
    ['fireGhost', 't_fire_ghost', 2, 'all', 12, { trap: 'fire', hero: 'ghost' }, ['Vang {n} geesten die in het vuur liepen', 'Catch {n} ghosts that walked through fire']],
    ['axe', 'by_axe', 8, 'all', 9, { trap: 'axe' }, ['Vang {n} helden met de bijl', 'Catch {n} heroes with the axe']],
    ['axeBarb', 't_axe_barbarian', 2, 'all', 12, { trap: 'axe', hero: 'barbarian' }, ['Vang {n} barbaren die door de bijl zijn geraakt', 'Catch {n} barbarians hit by the axe']],
    ['mimic', 'by_mimic', 5, 'all', 9, { trap: 'mimic' }, ['Laat de kist {n} helden vangen', 'Let the mimic catch {n} heroes']],
    ['tesla', 'by_tesla', 6, 'all', 10, { trap: 'tesla' }, ['Vang {n} helden met de tesla', 'Catch {n} heroes with the tesla']],
    ['frost', 't_frost', 10, 'all', 9, { trap: 'frost' }, ['Vang {n} helden die bevroren zijn geweest', 'Catch {n} heroes that were frozen']],
    ['spikeMage', 't_spikes_mage', 3, 'all', 10, { trap: 'spikes', hero: 'mage' }, ['Vang {n} magiërs die op prikkers stapten', 'Catch {n} mages that stepped on spikes']],
    ['magnetKnight', 't_magnet_knight', 3, 'all', 11, { trap: 'magnet', hero: 'knight' }, ['Vang {n} ridders na een ruk van de magneet', 'Catch {n} knights pulled by the magnet']],
    ['springs', 'fire_spring', 10, 'all', 6, { trap: 'spring' }, ['Gooi {n} keer een held terug met de springveer', 'Throw heroes back {n} times with the spring']],
    ['springNight', 'fire_spring', 5, 'night', 8, { trap: 'spring' }, ['Gooi in een nacht {n} keer een held terug met de springveer', 'Throw heroes back {n} times with the spring in one night']],
    ['portal', 'fire_portal', 8, 'all', 8, { trap: 'portal' }, ['Stuur {n} keer een held door de poort', 'Send heroes through the portal {n} times']],
    ['bite', 'by_bite', 5, 'all', 7, {}, ['Laat Gloop {n} helden opeten', 'Let Gloop eat {n} heroes']],
    ['biteNight', 'by_bite', 3, 'night', 9, { night: 3 }, ['Laat Gloop in een nacht {n} helden opeten', 'Let Gloop eat {n} heroes in one night']],
    ['biteThief', 'by_bite_thief', 2, 'all', 9, { hero: 'thief' }, ['Laat Gloop {n} dieven opeten', 'Let Gloop eat {n} thieves']],
    ['biteTourist', 'by_bite_tourist', 1, 'all', 9, { hero: 'tourist' }, ['Laat Gloop een toerist opeten', 'Let Gloop eat a tourist']],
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
    ['spit', 'spit', 8, 'all', 5, { night: 2 }, ['Laat Gloop {n} keer spugen', 'Let Gloop spit {n} times']],
    ['slam', 'slam', 4, 'all', 6, { night: 4 }, ['Laat Gloop {n} keer dreunen', 'Let Gloop slam {n} times']],
    ['double', 'double', 3, 'all', 9, { night: 2 }, ['Vang {n} keer 2 helden binnen 1 seconde', 'Catch 2 heroes within 1 second, {n} times']],
    ['grudge', 'again', 2, 'all', 10, { again: 1 }, ['Vang {n} helden die eerder ontsnapten', 'Catch {n} heroes that escaped before']],
    ['loot', 'loot', 1, 'all', 9, { night: 2 }, ['Vang een held die al goud op zak heeft', 'Catch a hero who already carries your gold']],
    ['hats', 'hat', 5, 'all', 7, {}, ['Raap {n} hoeden op', 'Collect {n} hats']],
    ['newHats', 'hatnew', 2, 'all', 9, { newHats: 6 }, ['Vind {n} hoeden die je nog niet hebt', 'Find {n} hats you do not own yet']],
    ['many', 'catch', 25, 'all', 9, {}, ['Vang {n} helden', 'Catch {n} heroes']],
    ['knights', 'c_knight', 5, 'all', 9, { hero: 'knight' }, ['Vang {n} ridders', 'Catch {n} knights']],
    ['priests', 'c_priest', 3, 'all', 9, { hero: 'priest' }, ['Vang {n} priesters', 'Catch {n} priests']],
    ['pirates', 'c_pirate', 3, 'all', 10, { hero: 'pirate' }, ['Vang {n} piraten', 'Catch {n} pirates']],
    ['ninjas', 'c_ninja', 3, 'all', 11, { hero: 'ninja' }, ['Vang {n} ninja\'s', 'Catch {n} ninjas']],
    ['bards', 'c_bard', 3, 'all', 9, { hero: 'bard' }, ['Vang {n} barden. Graag snel', 'Catch {n} bards. Quickly, please']]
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
    ['bite50', 'by_bite', 50, 15, ['Fijnproever', 'Gourmet'], ['Laat Gloop 50 helden opeten', 'Let Gloop eat 50 heroes'], 'chef'],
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
    ['perfect', 'm_perfect', 5, 20, ['Niets aan de Hand', 'Nothing to See'], ['Win 5 nachten achter elkaar zonder een hart te verliezen', 'Win 5 nights in a row without losing a heart'], 'halo'],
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
    ['endless', 'nm_night', 40, 50, ['Nog Eentje Dan', 'Just One More'], ['Win nacht 40', 'Win night 40']]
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
    dirty = false; cur = map(); dyn = map()
    for (const k of skills) { const l = lvls[k.id] || 0; if (l) { put(perLvl(k.mods, l)); if (k.dyn) putDyn(k.dyn, l) } }
    const rel = H.S?.relics; if (Array.isArray(rel)) for (const id of new Set(rel)) { const r = relics[id]; if (r) { put(r.mods); if (r.dyn) putDyn(r.dyn, 1) } }
    const pow = clean('hatPow', cur.hatPow || 0)
    for (const id of equipped) if (id) put(hatBonus(id, hatLevel(id), pow))
    for (const s of SETS) if (s.active) put(s.bonus)
    if (daily) put(daily.mutator.mods)
  }
  const publish = () => { if (H.S) H.S.owned = { ...owned }; dirty = true }
  const sync = () => {
    const S = H.S
    if (S !== lastS) { lastS = S; if (S) { publish(); streak = clean3 = 0; startHearts = null; for (const k in at) delete at[k]; fillQuests() } dirty = true }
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
    const S = H.S, have = new Set(S?.relics || []), un = S?.unlocked || [], placed = new Set((S?.traps || []).filter(Boolean).map(t => t.type))
    if (!rnd) rnd = daily ? H.rng(daily.seed * 31 + (S?.night || 1) * 7 + have.size) : Math.random
    const free = Object.values(relics).filter(r => !have.has(r.id) && !Object.keys(r.mods).some(k => k.startsWith('flag_') && cur[k]))
    const ok = free.filter(r => !r.trap || un.includes(r.trap)), out = []
    const leg = .05 + Math.min(.07, (S?.night || 1) * .003), W = [.95 - leg - .27, .27 + .05, leg]
    const draw = pool => { // eerst de zeldzaamheid loten, dan eerlijk daarbinnen
      const by = [0, 1, 2].map(i => pool.filter(r => r.rar === i && !out.includes(r.id))), tot = by.reduce((s, b, i) => s + (b.length ? W[i] : 0), 0)
      if (!tot) return false
      let x = rnd() * tot, g = -1; for (let i = 0; i < 3; i++) if (by[i].length) { g = i; if ((x -= W[i]) < 0) break }
      out.push(by[g][Math.min(by[g].length - 1, Math.floor(rnd() * by[g].length))].id); return true
    }
    if (n > 0) draw(ok.filter(r => placed.has(r.trap))) || draw(ok.filter(r => r.trap)) || draw(ok)
    while (out.length < n) if (!draw(ok) && !draw(free)) break
    for (let i = out.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)) % (i + 1);[out[i], out[j]] = [out[j], out[i]] }
    return out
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
  let wired = false
  const wire = () => {
    if (wired) return; wired = true
    const on = (n, f) => H.on(n, d => { sync(); f(d || {}) })
    on('nightStart', d => {
      for (const k in night) delete night[k]; for (const k in at) delete at[k]
      at.night = now(); startHearts = H.S?.hearts ?? null; skipped = false; touched = new WeakMap(); dead = new WeakSet(); last = [-99, -99]
      for (const q of quests) if (qdef[q.id][3] === 'night') q.n = 0
      fillQuests()
    })
    on('heroSpawn', ({ h }) => { if (h?.type && (H.HEROES.includes(h.type))) { const n = H.S?.night || 1; if (!(seen[h.type] <= n)) seen[h.type] = n } })
    on('heroHit', d => touch(d.h, by(d)))
    on('trapFire', ({ tr, h, miss }) => { if (!tr?.type || miss) return; bump('fire_' + tr.type); touch(h, tr.type) })
    on('heroDeath', d => {
      const h = d.h; if (!h || dead.has(h)) return; dead.add(h)
      const b = by(d), ty = h.type; touch(h, b); essence += 1
      bump('catch'); if (b) { bump('by_' + b); bump('by_' + b + '_' + ty) } bump('c_' + ty)
      for (const t of touched.get(h) || []) { bump('t_' + t); bump('t_' + t + '_' + ty) }
      if (h.visits > 0) bump('again'); if (h.loot) bump('loot')
      const n = now(); if (n - last[1] <= 1 && n >= last[1]) bump('double'); if (n - last[0] <= 1 && n >= last[0]) bump('triple'); last = [last[1], n]
    })
    on('bossDeath', ({ h }) => { essence += 10; bump('boss'); if (h?.type) bump('boss_' + h.type) })
    on('heroSteal', () => { at.steal = now(); bump('steal') })
    on('gold', ({ n }) => bump('gold', +n))
    on('bite', ({ hit, auto }) => { if (auto) return; bump('bite'); if (hit) { at.bite = now(); bump('bitehit'); setMax('m_streak', ++streak) } else streak = 0 })
    on('spit', () => { at.spit = now(); bump('spit') })
    on('slam', () => { at.slam = now(); bump('slam') })
    on('route', () => { at.route = now(); bump('route') })
    on('combo', () => { at.combo = now(); bump('combo'); setMax('nm_combo', night.combo) })
    on('trapPlace', () => bump('place')); on('trapUpgrade', () => bump('upgrade'))
    on('relicPick', () => { dirty = true; bump('relic') })
    on('hatGet', ({ id }) => {
      if (!hats[id]) return
      const fresh = !owned[id]; owned[id] = Math.min(999, (owned[id] || 0) + 1); publish(); bump('hat'); if (fresh) bump('hatnew')
      setMax('nm_hats', Object.keys(owned).length)
    })
    on('nightEnd', ({ win, stars: st }) => {
      const S = H.S || {}, n = S.night || 1
      if (!win) { clean3 = 0; return }
      st = H.clamp(st | 0, 0, 3); const more = Math.max(0, st - (stars[n] || 0)); if (more) { stars[n] = st; essence += 2 * more; bump('starsum', more) }
      essence += 1; bump('nightwin'); setMax('nm_night', n); if (st === 3) bump('star3')
      if (startHearts == null || S.hearts >= startHearts) { bump('perfect'); setMax('m_perfect', ++clean3) } else clean3 = 0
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
    mod, describe, relic: id => relics[id] || null, relicIds: Object.keys(relics), rollRelics,
    skills, branches: Object.keys(BR).map(id => ({ id, x: BR[id][0], get name() { return T(BR[id][1]) } })), skillLvl: id => lvls[id] || 0, canBuy, buySkill,
    get essence() { return essence }, set essence(v) { if (Number.isFinite(v)) essence = Math.max(0, Math.floor(v)) },
    get quests() { return quests },
    skipQuest(i) { if (skipped || !quests[i]) return false; skipped = true; recent.push(quests[i].id); if (recent.length > 8) recent.shift(); quests.splice(i, 1); quests.splice(i, 0, pickQuest()); return true }, // 1 keer per nacht
    hat(id) { sync(); return hat(id) }, hatLevel, equip, sets: SETS, get equipped() { return equipped }, get owned() { return { ...owned } },
    achievements, get totals() { return { ...totals } },
    mutators: MUT, dailySeed, dailyMutator, get daily() { return daily }, get dailyBest() { return { ...dailyBest } },
    startDaily() { daily = mkDaily(dailySeed()); dirty = true; return daily }, endDaily() { daily = null; dirty = true },
    serialize, restore, reset, _defs: { R, Q, A, HATS, SETS, ADD, MUL } // alleen voor test/meta.js
  }
})()
