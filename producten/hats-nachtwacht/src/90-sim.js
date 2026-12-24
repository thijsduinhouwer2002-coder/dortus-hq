'use strict'
// De spelregels. Alles wat beslist, staat hier; tekenen en geluid lezen alleen H.S en luisteren naar gebeurtenissen.
;(() => {
  const T = H.T, C = H.clamp, KEY = 'hats-nachtwacht-1', VERSION = 1, SLOT_W = 72, MAX_ALIVE = 10
  // standaard 1 = vermenigvuldiger, standaard 0 = opteller. H.story mag meedoen met de gevolgen van een keuze.
  const mod = (n, d = 1) => { let v = H.meta?.mod?.(n), s; if (!Number.isFinite(v)) v = d; try { s = H.story?.mod?.(n) } catch { s = NaN } return !Number.isFinite(s) ? v : d === 0 ? v + s : s > 0 ? v * s : v }
  const flag = n => mod('flag_' + n, 0) > 0

  // ---------- vallen ----------
  // cost, schade per niveau, herladen per niveau, bereik in px, duur van het effect per niveau
  const TR = {
    spikes: { cost: 20, dmg: [10, 16, 25], cd: [2.4, 2.2, 2], r: 24, nm: ['Prikkers', 'Spikes'], ds: ['Prikt iedereen in het vak. Dieven springen eroverheen.', 'Pokes everyone on the tile. Thieves jump over it.'] },
    spring: { cost: 25, dmg: [7, 11, 17], cd: [4.4, 4, 3.6], r: 14, nm: ['Springveer', 'Spring'], ds: ['Gooit een held een vak terug. Leuker als daar ook iets staat.', 'Throws a hero back one tile. Better if something is waiting there.'] },
    glue: { cost: 22, dmg: [6, 10, 16], cd: [4.8, 4.4, 4], r: 28, dur: [2, 2.6, 3.2], nm: ['Lijm', 'Glue'], ds: ['Houdt vast en blijft plakken. Plakkerige helden branden dubbel.', 'Holds heroes and stays sticky. Sticky heroes burn twice as hard.'] },
    fire: { cost: 30, dmg: [3.6, 5.8, 9], cd: [3.8, 3.5, 3.2], r: 26, dur: [3.4, 3.4, 3.4], nm: ['Vuurmond', 'Fire vent'], ds: ['Zet helden in brand. Werkt ook op spoken.', 'Sets heroes on fire. Works on ghosts too.'] },
    frost: { cost: 32, dmg: [6, 10, 16], cd: [5.6, 5.2, 4.8], r: 26, dur: [1.4, 1.8, 2.2], nm: ['Vrieskist', 'Frost vent'], ds: ['Bevriest. De volgende klap telt dubbel.', 'Freezes. The next hit counts double.'] },
    axe: { cost: 40, dmg: [24, 38, 58], cd: [6.4, 6, 5.6], r: 32, nm: ['Slingerbijl', 'Swinging axe'], ds: ['Zware zwaai door het hele vak. Daarna lang uitslingeren.', 'One heavy swing through the whole tile. Slow to reset.'] },
    mimic: { cost: 38, dmg: [15, 24, 37], cd: [7.5, 7, 6.5], r: 15, nm: ['Bijtkist', 'Mimic'], ds: ['Slokt zwakke helden op. Gierige helden stappen zelf in.', 'Swallows weak heroes whole. Greedy ones climb in themselves.'] },
    tesla: { cost: 50, dmg: [9, 14, 22], cd: [3.9, 3.6, 3.3], r: 22, nm: ['Bliksemspoel', 'Tesla coil'], ds: ['Springt over op drie helden. Dol op metaal en ijs.', 'Jumps between three heroes. Loves metal and ice.'] },
    portal: { cost: 34, dmg: [4, 7, 11], cd: [7.5, 6.5, 5.5], r: 14, nm: ['Terugpoort', 'Portal'], ds: ['Terug naar het begin van de gang. Alles nog een keer.', 'Back to the start of the tunnel. Everything again.'] },
    magnet: { cost: 30, dmg: [6, 10, 16], cd: [4.6, 4.3, 4], r: 30, nm: ['Magneet', 'Magnet'], ds: ['Rukt pantser en hoed af. De hoed is meteen van jou.', 'Rips off armour and hat. You keep the hat right away.'] }
  }
  // ---------- helden ----------
  const HE = {
    peasant: { hp: 21, sp: 30, gold: 5, weak: [], strong: [], nm: ['Boer', 'Peasant'], ds: ['Heeft gehoord dat er goud ligt. Heeft verder niets gehoord.', 'Heard there is gold. Heard nothing else.'], who: [['Pim', 'Pim'], ['Harm Kool', 'Bill Cabbage'], ['Truus', 'Gertie'], ['Bram Biet', 'Bob Beet'], ['Jip', 'Jip'], ['Neef Kees', 'Cousin Ken']] },
    thief: { hp: 17, sp: 42, gold: 6, weak: ['glue', 'mimic'], strong: ['spikes'], nm: ['Dief', 'Thief'], ds: ['Snel. Springt over prikkers. Blijft wel plakken.', 'Quick. Jumps over spikes. Does get stuck in glue.'], who: [['Mira', 'Mira'], ['Stille Sjaak', 'Silent Jack'], ['Vingers', 'Fingers'], ['Lichte Loes', 'Light Lou'], ['Niemand', 'Nobody']] },
    knight: { hp: 34, sp: 24, gold: 8, metal: true, weak: ['tesla', 'magnet'], strong: ['spikes', 'axe', 'mimic'], nm: ['Ridder', 'Knight'], ds: ['Pantser houdt prikkers en bijlen tegen. Bliksem niet.', 'Armour stops spikes and axes. Not lightning.'], who: [['Heer Otis', 'Sir Otis'], ['Blikken Ben', 'Tin Ben'], ['Vrouwe Klank', 'Dame Clank'], ['Heer Roest', 'Sir Rust']] },
    mage: { hp: 26, sp: 28, gold: 8, weak: ['spikes', 'axe'], strong: ['fire', 'frost'], nm: ['Tovenaar', 'Mage'], ds: ['Schild tegen vuur en vorst. Flitst weg na de eerste klap.', 'Shielded from fire and frost. Blinks away after the first hit.'], who: [['Nox', 'Nox'], ['Meester Pluis', 'Master Fluff'], ['Ozo de Bijna Wijze', 'Ozo the Nearly Wise'], ['Wanda', 'Wanda']] },
    bard: { hp: 24, sp: 29, gold: 7, weak: ['spring', 'spikes'], strong: [], nm: ['Bard', 'Bard'], ds: ['Speelt een deuntje. De groep gaat er harder van lopen.', 'Plays a tune. The group walks faster to get away.'], who: [['Luit Lau', 'Lute Lou'], ['Valse Fie', 'Flat Fay'], ['Refrein', 'Chorus'], ['Tamboer Ton', 'Tambour Tom']] },
    priest: { hp: 27, sp: 27, gold: 8, weak: ['axe', 'fire'], strong: [], nm: ['Priester', 'Priest'], ds: ['Geneest iedereen om zich heen. Pak hem eerst.', 'Heals everyone nearby. Get this one first.'], who: [['Broeder Bas', 'Brother Bas'], ['Zuster Zalf', 'Sister Salve'], ['Pater Pleister', 'Father Plaster'], ['Moeder Mild', 'Mother Mild']] },
    dwarf: { hp: 34, sp: 26, gold: 8, weak: ['frost', 'spring'], strong: [], nm: ['Dwerg', 'Dwarf'], ds: ['Zet de eerste twee vallen even buiten gebruik. Vakman.', 'Switches off the first two traps for a while. A professional.'], who: [['Gimpel', 'Gimpel'], ['Bout Moer', 'Nutty Bolt'], ['Korte Klaas', 'Short Klaus'], ['Hamer Hilde', 'Hammer Hilda']] },
    ranger: { hp: 28, sp: 33, gold: 8, weak: ['fire', 'tesla'], strong: ['spring', 'glue'], nm: ['Jager', 'Ranger'], ds: ['Ziet veren en lijm van ver. Vuur minder.', 'Spots springs and glue from afar. Fire, less so.'], who: [['Wilg', 'Willow'], ['Spoor Sam', 'Tracker Sam'], ['Eik', 'Oak'], ['Stappenteller Stan', 'Ten Mile Stan']] },
    barbarian: { hp: 62, sp: 24, gold: 11, weak: ['glue', 'frost'], strong: ['spikes'], nm: ['Barbaar', 'Barbarian'], ds: ['Veel leven. Hoe bozer, hoe sneller.', 'Lots of health. The angrier, the faster.'], who: [['Brul', 'Roar'], ['Kalme Karin', 'Calm Karen'], ['Grom', 'Grom'], ['Bjorn Zonder Hemd', 'Bjorn No Shirt']] },
    ghost: { hp: 25, sp: 27, gold: 9, weak: ['fire', 'frost', 'tesla'], strong: ['spikes', 'spring', 'glue', 'axe', 'mimic', 'portal', 'magnet'], nm: ['Spook', 'Ghost'], ds: ['Loopt overal doorheen. Alleen vuur, vorst, bliksem en Gloop raken hem.', 'Walks through everything. Only fire, frost, lightning and Gloop can touch it.'], who: [['Wijlen Willem', 'Late William'], ['Oma Boe', 'Granny Boo'], ['Vorige Huurder', 'Previous Tenant'], ['Bleke Bea', 'Pale Bea']] },
    pirate: { hp: 34, sp: 29, gold: 12, metal: true, weak: ['mimic', 'magnet'], strong: [], nm: ['Piraat', 'Pirate'], ds: ['Neemt dubbel mee: kost twee harten. Kan geen kist weerstaan.', 'Takes double: costs two hearts. Cannot resist a chest.'], who: [['Kapitein Lek', 'Captain Leak'], ['Eénoog Eef', 'One Eye Eve'], ['Natte Nel', 'Wet Nell'], ['Papegaai', 'The Parrot']] },
    alchemist: { hp: 31, sp: 28, gold: 9, weak: ['fire', 'axe'], strong: ['glue'], nm: ['Alchemist', 'Alchemist'], ds: ['Lijm glijdt eraf. Drinkt een drankje als het tegenzit.', 'Glue slides right off. Drinks a potion when things go badly.'], who: [['Bubbel', 'Bubble'], ['Doctor Dop', 'Doctor Cork'], ['Fles', 'Flask'], ['Prof. Proef', 'Prof. Sip']] },
    ninja: { hp: 26, sp: 40, gold: 10, weak: ['glue', 'tesla'], strong: ['spikes'], nm: ['Ninja', 'Ninja'], ds: ['Ontwijkt de eerste val volledig. De tweede niet meer.', 'Dodges the first trap completely. Not the second.'], who: [['...', '...'], ['Schaduw Sjon', 'Shadow Shaun'], ['Zacht Zusje', 'Soft Sister'], ['Wie?', 'Who?']] },
    tourist: { hp: 28, sp: 21, gold: 20, weak: ['mimic', 'spring'], strong: [], nm: ['Toerist', 'Tourist'], ds: ['Blijft staan voor foto\'s. Heeft veel contant geld bij zich.', 'Stops to take photos. Carries a lot of cash.'], who: [['Gerda uit Assen', 'Gerda from Leeds'], ['Ron en Rugzak', 'Ron and Backpack'], ['Familie Smit', 'The Smiths'], ['Groepsleider', 'Tour Guide']] },
    kingpip: { boss: true, hp: 130, sp: 16, gold: 45, weak: ['mimic', 'axe'], strong: ['spring'], nm: ['Koning Pip', 'King Pip'], ds: ['Roept twee keer lakeien. Zolang die leven, vangen zij de klappen op.', 'Calls servants twice. While they live, they soak up his hits.'] },
    archmage: { boss: true, hp: 140, sp: 17, gold: 60, weak: ['spikes', 'tesla'], strong: ['fire', 'frost'], nm: ['De Aartsmagiër', 'The Archmage'], ds: ['Flitst naar een andere gang. Schild vangt drie klappen en komt terug.', 'Blinks to another tunnel. The shield takes three hits, then returns.'] },
    frostqueen: { boss: true, hp: 170, sp: 16, gold: 75, weak: ['fire', 'axe'], strong: ['frost'], nm: ['De IJskoningin', 'The Frost Queen'], ds: ['Bevriest je volgende val. Heeft een hekel aan vuur.', 'Freezes your next trap. Hates fire.'] },
    baronember: { boss: true, hp: 190, sp: 16, gold: 90, weak: ['frost', 'tesla'], strong: ['fire'], nm: ['Baron Ember', 'Baron Ember'], ds: ['Gebruikte vallen raken oververhit. Halverwege wordt hij boos en snel.', 'Traps that hit him overheat. At half health he gets angry and fast.'] },
    hatmaker: { boss: true, hp: 230, sp: 16, gold: 150, weak: ['magnet', 'tesla'], strong: [], nm: ['De Hoedenmaker', 'The Hatmaker'], ds: ['Wisselt van hoed, en elke hoed heeft een eigen truc. Hij wil ze allemaal terug.', 'Changes hats, and every hat has its own trick. Wants them all back.'] }
  }
  const TITLES = [['de Wrokkige', 'the Grudging'], ['de Volhouder', 'the Stubborn'], ['Alweer', 'Again'], ['de Voorbereide', 'the Prepared'], ['die Alles Opschreef', 'Who Took Notes'], ['de Onuitstaanbare', 'the Insufferable']]
  const CODE = { p: 'peasant', t: 'thief', k: 'knight', m: 'mage', b: 'bard', h: 'priest', d: 'dwarf', a: 'ranger', B: 'barbarian', g: 'ghost', P: 'pirate', c: 'alchemist', n: 'ninja', T: 'tourist', 1: 'kingpip', 2: 'archmage', 3: 'frostqueen', 4: 'baronember', 5: 'hatmaker' }

  // ---------- combinaties ----------
  const CO = {
    shatter: ['Scherven', 'Shatter'], barbecue: ['Barbecue', 'Barbecue'], pinball: ['Flipperkast', 'Pinball'], conductor: ['Goede geleider', 'Conductor'],
    boomerang: ['Boemerang', 'Boomerang'], buffet: ['Onbeperkt eten', 'All You Can Eat'], thermo: ['Temperatuurschok', 'Thermal Shock'], flambe: ['Flambé', 'Flambé'],
    grandslam: ['Volle zaal', 'Full House'], hattrick: ['Hoedtrick', 'Hat Trick'], undressed: ['Uit de kleren', 'Undressed'], deposit: ['Statiegeld', 'Deposit Return'], fondue: ['Fondue', 'Fondue'], stuck: ['Bezorgd aan huis', 'Home Delivery']
  }
  const COMBO_HOW = {
    shatter: ['bijl op een bevroren held', 'axe on a frozen hero'], barbecue: ['eerst lijm, dan vuur', 'glue first, then fire'], pinball: ['veer gooit een held in een andere val', 'spring throws a hero into another trap'], conductor: ['bliksem op metaal of ijs', 'lightning on metal or ice'],
    boomerang: ['poort, en dan dezelfde val nog eens', 'portal, then the same trap again'], buffet: ['drie rake happen op rij', 'three bites in a row that hit'], thermo: ['vuur op een bevroren held', 'fire on a frozen hero'], flambe: ['spuug op een brandende held', 'spit on a burning hero'],
    grandslam: ['drie helden met een dreun', 'three heroes in one slam'], hattrick: ['drie helden binnen vier seconden', 'three heroes within four seconds'], undressed: ['bijl of prikkers op een ridder zonder pantser', 'axe or spikes on a knight without armour'], deposit: ['pak een held met buit', 'catch a hero carrying loot'], fondue: ['bijtkist eet een brandende held', 'mimic eats a burning hero'], stuck: ['hap een verdoofde held', 'bite a stunned hero']
  }

  // ---------- de dertig nachten: golf = "wachttijd:helden", ln = open gangen, lim = aantal vallen ----------
  const G = (id, n) => ({ id, n })
  const NI = [
    { nm: ['Eerste dienst', 'First Shift'], w: '0:p 7:t 11:p 8:pp 9:p', ln: 1, lim: 2, goal: G('time', 70), tx: ['Pim komt om je goud. Zet iets scherps neer.', 'Pim is after your gold. Put down something sharp.'] },
    { nm: ['Een tweede deur', 'A Second Door'], w: '0:p 5:p 7:t 8:pp 8:tp 7:p', ln: 2, lim: 3, un: ['spring', 'glue'], goal: G('nosteal', 1), tx: ['Er is een tweede gang. De hendel bepaalt wie waarheen gaat.', 'There is a second tunnel. The lever decides who goes where.'] },
    { nm: ['Familie op bezoek', 'Family Visit'], w: '0:p 6:N 8:tp 7:pp 8:tt 7:ppp', ln: 2, lim: 4, un: ['fire'], goal: G('barbecue', 1), tx: ['De neef van Pim heeft een plattegrond gekregen. Verplaats je val.', 'Pim\'s cousin was given a map. Move your trap.'] },
    { nm: ['Blik op benen', 'Tin on Legs'], w: '0:k 8:pp 8:kt 9:k 8:ptp 8:kk', ln: 2, lim: 5, un: ['magnet'], goal: G('undressed', 1), tx: ['Ridders dragen pantser. Vuur en magneten trekken zich daar niets van aan.', 'Knights wear armour. Fire and magnets do not care.'] },
    { nm: ['Meezinger', 'Sing Along'], w: '0:bpp 11:tt 8:bkp 10:pt 8:bppt 10:kb', ln: 2, lim: 5, un: ['frost'], goal: G('hattrick', 1), tx: ['De bard maakt iedereen sneller. Haal hem uit de groep.', 'The bard speeds everyone up. Get him out of the group.'] },
    { nm: ['Koning Pip', 'King Pip'], w: '0:pp 8:kt 10:1 16:pt 9:kp', ln: 2, lim: 6, un: ['axe'], goal: G('shatter', 1), tx: ['Koning Pip komt zelf. Hij heeft personeel meegenomen.', 'King Pip comes in person. He brought staff.'] },
    { nm: ['Paddenstoelentijd', 'Mushroom Season'], w: '0:a 7:pa 9:kt 9:aab 10:tp 8:kaa', ln: 2, lim: 6, goal: G('nosteal', 1), tx: ['Jagers zien veren en lijm. Klik op een rijpe paddenstoel voor slaapgas.', 'Rangers spot springs and glue. Click a ripe mushroom for sleeping gas.'] },
    { nm: ['Vorige huurders', 'Previous Tenants'], w: '0:g 8:gp 9:tg 9:gg 9:akg 10:gbg 9:gg', tw: 'dark', ln: 2, lim: 7, un: ['tesla'], goal: G('buffet', 1), tx: ['Spoken lopen door prikkers en lijm. Vuur, vorst en bliksem raken wel.', 'Ghosts walk through spikes and glue. Fire, frost and lightning still hit.'] },
    { nm: ['Eerste hulp', 'First Aid'], w: '0:hk 10:pph 10:gt 9:kk 11:ath 10:kpb 10:hg', ln: 3, lim: 7, goal: G('conductor', 3), tx: ['Priesters genezen de groep. En er is een derde gang gevonden.', 'Priests heal the group. Also, a third tunnel turned up.'] },
    { nm: ['Examen toveren', 'Magic Exam'], w: '0:m 8:mt 9:hmk 10:gg 9:mam 10:kbt 9:mmh', ln: 3, lim: 8, un: ['mimic'], goal: G('pinball', 2), tx: ['Tovenaars lachen om vuur en vorst. Om prikkers een stuk minder.', 'Mages laugh at fire and frost. At spikes, much less.'] },
    { nm: ['Koopavond', 'Late Shopping'], w: '0:ppp 6:ppt 7:ptp 7:pppt 7:ttp 7:ppb 6:ptpp 7:pptt', ln: 3, lim: 8, tw: 'swarm', goal: G('hattrick', 3), tx: ['Heel veel bezoekers, weinig leven. Vallen moeten snel herladen.', 'Lots of visitors, little health. Traps need to reload fast.'] },
    { nm: ['De Aartsmagiër', 'The Archmage'], w: '0:mp 8:gk 10:2 15:mt 10:ha 10:gm', ln: 3, lim: 9, goal: G('conductor', 3), tx: ['Hij flitst van gang naar gang. Zet niet alles op een plek.', 'He blinks between tunnels. Do not put everything in one place.'] },
    { nm: ['Gladde planken', 'Slippery Planks'], w: '0:P 9:kP 9:tth 9:PP 10:gam 9:kbP 9:Pt', ln: 3, lim: 9, un: ['portal'], goal: G('boomerang', 1), tx: ['IJs: helden glijden sneller, maar vallen harder. Piraten kosten twee harten.', 'Ice: heroes slide faster but fall harder. Pirates cost two hearts.'] },
    { nm: ['Vakmensen', 'Professionals'], w: '0:d 7:dk 9:dhp 9:gd 9:dma 10:Pdk 9:ddb', tw: 'double', ln: 3, lim: 9, goal: G('nosteal', 1), tx: ['Dwergen zetten je eerste vallen uit. Offer iets goedkoops op.', 'Dwarfs switch off your first traps. Sacrifice something cheap.'] },
    { nm: ['De hendel klemt', 'The Lever Sticks'], w: '0:kt 8:pam 9:dg 9:hkP 10:tta 9:mgb 9:kkd', ln: 3, lim: 10, tw: 'jam', goal: G('pinball', 3), tx: ['De hendel schiet steeds zelf om. Bewaak alle gangen.', 'The lever keeps flipping itself. Guard every tunnel.'] },
    { nm: ['Slecht geslapen', 'Slept Badly'], w: '0:B 9:Bt 10:hB 10:gk 9:BB 11:Pad 9:Bbm', ln: 3, lim: 10, goal: G('barbecue', 2), tx: ['Barbaren worden sneller als je ze raakt. Hou ze vast.', 'Barbarians speed up when hurt. Hold them in place.'] },
    { nm: ['Proefdrankjes', 'Free Samples'], w: '0:c 8:ck 9:cBh 11:gcm 10:tPc 9:dcc 10:Bca', tw: 'crown', ln: 3, lim: 10, goal: G('shatter', 3), tx: ['Alchemisten drinken zich beter. Sla in een keer hard toe.', 'Alchemists drink themselves better. Hit hard, once.'] },
    { nm: ['De IJskoningin', 'The Frost Queen'], w: '0:kc 9:gP 9:3 16:Bh 11:dt 10:mca', ln: 3, lim: 11, goal: G('barbecue', 2), tx: ['Zij bevriest je vallen voor ze er is. Neem vuur mee.', 'She freezes your traps before she arrives. Bring fire.'] },
    { nm: ['Zachte schoenen', 'Soft Shoes'], w: '0:n 7:nk 9:nnt 9:hBn 10:gnP 9:cdn 9:nnn', ln: 3, lim: 11, goal: G('lava', 2), tx: ['Ninja\'s ontwijken de eerste val. En er zit nu lava achter de muur. Klik erop.', 'Ninjas dodge the first trap. Also there is lava behind the wall now. Click it.'] },
    { nm: ['Schoolreisje', 'School Trip'], w: '0:T 7:TT 9:Tb 9:TnT 9:kTh 10:TTT 9:PTB', tw: 'double', ln: 3, lim: 11, goal: G('fondue', 1), tx: ['Toeristen. Traag, rijk, en overal foto\'s van.', 'Tourists. Slow, rich, and photographing everything.'] },
    { nm: ['Roest', 'Rust'], w: '0:kn 8:gB 10:chP 9:tnt 9:dkm 10:Bga 10:Pbk', ln: 3, lim: 11, tw: 'rust', goal: G('nosteal', 1), tx: ['Vallen herladen trager vannacht. Wel de helft meer goud.', 'Traps reload slower tonight. Half more gold, though.'] },
    { nm: ['Blikken leger', 'Tin Army'], w: '0:kk 8:kkh 10:kbk 10:kPk 10:dkk 10:khk 10:kkBk', tw: 'crown', ln: 3, lim: 12, goal: G('conductor', 6), tx: ['Bijna alleen ridders. Iemand heeft korting gekregen.', 'Almost only knights. Somebody got a discount.'] },
    { nm: ['Spookuur', 'Witching Hour'], w: '0:gg 8:mgg 9:gnm 9:ggh 10:mmg 9:gggc 10:gmgg', tw: 'dark', ln: 3, lim: 12, goal: G('buffet', 1), tx: ['Spoken en tovenaars. Je lijm heeft vrij vannacht.', 'Ghosts and mages. Your glue gets the night off.'] },
    { nm: ['Baron Ember', 'Baron Ember'], w: '0:Bk 9:ncg 10:4 17:Ph 10:mdk 10:gnB', ln: 3, lim: 12, goal: G('shatter', 2), tx: ['Vuur vindt hij prettig. Kou niet.', 'He enjoys fire. Not the cold.'] },
    { nm: ['Volle maan', 'Full Moon'], w: '0:tn 8:kgk 9:Bh 9:mcP 10:nan 9:gBb 10:dkP', ln: 3, lim: 12, goal: G('nosteal', 1), tx: ['De maan wisselt helden van gang. Let op het licht.', 'The moon swaps heroes between tunnels. Watch the light.'] },
    { nm: ['Dievengilde', 'Thieves\' Guild'], w: '0:tt 6:tnP 8:PtP 8:nnt 8:bPnt 9:PPn 8:tntn', ln: 3, lim: 13, tw: 'hurry', goal: G('deposit', 2), tx: ['Alles is snel en alles heeft lange vingers.', 'Everyone is fast and everyone has sticky fingers.'] },
    { nm: ['Reünie', 'Reunion'], w: '0:Np 8:kN 9:NB 9:gNm 10:cNh 9:NnN', ln: 3, lim: 13, goal: G('nosteal', 1), tx: ['Wie ooit ontsnapte, is uitgenodigd. Ze kennen je vallen.', 'Everyone who ever escaped is invited. They know your traps.'] },
    { nm: ['Het Grote Feest', 'The Big Party'], w: '0:bB 9:bkt 10:hBB 10:bnTn 10:bPB 10:cBb', tw: 'crown', ln: 3, lim: 13, goal: G('grandslam', 1), tx: ['Bards en barbaren. De buren hebben al geklaagd.', 'Bards and barbarians. The neighbours have complained.'] },
    { nm: ['Iedereen', 'Everybody'], w: '0:ptk 8:mbh 9:daB 9:gPc 9:nTn 9:kBg 8:hPm', tw: 'double', ln: 3, lim: 13, goal: G('hattrick', 3), tx: ['Alle soorten in een nacht. Gebruik wat je geleerd hebt.', 'Every kind in one night. Use what you learned.'] },
    { nm: ['De Hoedenmaker', 'The Hatmaker'], w: '0:kgn 11:mBh 13:5 19:cPt 12:gkd 11:nBb', ln: 3, lim: 14, goal: G('combos', 12), tx: ['Hij maakte ze allemaal. Nu wil hij ze terug.', 'He made them all. Now he wants them back.'] }
  ]
  const GOALS = {
    time: ['Klaar binnen {n} seconden', 'Finish within {n} seconds'], nosteal: ['Niemand raakt de schat aan', 'Nobody touches the treasure'], lava: ['Raak {n} helden met lava', 'Hit {n} heroes with lava'], combos: ['Maak {n} combinaties', 'Make {n} combos']
  }
  const goalText = g => { const e = GOALS[g.id]; return e ? T(e[0], e[1]).replace('{n}', g.n) : (g.n > 1 ? g.n + 'x ' : '') + T(...CO[g.id]) + ': ' + T(...COMBO_HOW[g.id]) }
  const TWIST = { swarm: ['Veel bezoek, weinig leven', 'Big crowd, little health'], jam: ['De hendel schiet zelf om', 'The lever flips itself'], rust: ['Trage vallen, meer goud', 'Slow traps, more gold'], hurry: ['Iedereen loopt sneller', 'Everyone walks faster'],
    dark: ['Licht uit: niemand ziet je vallen', 'Lights out: nobody sees your traps'], double: ['Tweede goudhoop in de bovenste gang', 'Second gold pile in the top tunnel'], crown: ['Een dief rent weg met jouw kroon', 'A thief runs off with your crown'] }

  // ---------- toestand ----------
  let S, R = H.rng(1), uid = 1, queue = [], groupGap = 0, shot = null, heroMul = 1, hazT = 0, jamT = 0, autoCd = 0, aimT = 0, poked = false, hintT = 0, hintGap = 0, buffet = 0, lastSaved = '', calls = 0
  const killT = [-99, -99, -99]
  const freshRun = () => ({ combos: {}, comboN: 0, steals: 0, escapes: 0, bites: 0, kills: 0, heartsLost: 0, lava: 0, gold: 0, saved: 0, biteHits: 0 })
  const fresh = () => ({
    phase: 'title', night: 1, t: 0, gold: 45, hearts: 3, maxHearts: 3, lanesOpen: 1, route: 0, trapLimit: 2,
    traps: Array(15).fill(null), heroes: [],
    drops: [], shots: [], trail: [], hoard2: null, // hoeden op de grond, schoten naar Gloop {x,y,vx,lane,kind}, slijmspoor {x,y,lane,t}, tweede goudhoop {x,y,lane,left,max}
    gloop: { x: H.GLOOP.x, y: H.GLOOP.y, lane: 2, dir: -1, vx: 0, mx: 0, walk: 0, ooze: null, stun: 0, inv: 0, boost: -1, home: true, to: null, oozeCd: 0, worn: 0, level: 1, mood: 'idle', moodT: 0, biteCd: 0, spitCd: 0, slamCd: 0, biteMax: 2.6, spitMax: 10, slamMax: 18, hats: [], shot: null },
    story: { village: {}, seen: {}, choices: {}, flags: {} }, // H.intro en H.story schrijven hierin, gaat mee in de opslag
    preview: [], queueLeft: 0, waveTotal: 0, combo: { n: 0, t: 0 }, hazard: null, relics: [], owned: {}, unlocked: ['spikes'], nemeses: [],
    stats: { kills: 0, bites: 0, eaten: 0, escapes: 0, dodges: 0, fails: 0, bossKills: 0, goldTotal: 0, nemesisKills: 0, grabs: 0, best: 1, combos: {}, byTrap: {}, byHero: {}, playT: 0 },
    stars: Array(30).fill(0), tut: null, tutDone: {}, offer: null, endless: false, hazCtl: null, startPaid: 0, hatN: 0, boost: {}, run: freshRun(), goal: null, info: null, tries: 0, seed: 1 + Math.floor(Math.random() * 1e9), nemSeq: 1, result: null
  })

  // ---------- nachtgegevens ----------
  const ENDLESS_POOL = 'ptkmbhdaBgPcnT', TWIDS = ['', 'swarm', 'jam', 'rust', 'hurry', 'dark', 'double', 'crown', '']
  function nightDef(n) {
    if (n <= 30) return NI[n - 1]
    const r = H.rng(S.seed ^ n * 7919), e = n - 30, boss = n % 6 === 0; let w = ''
    const groups = Math.min(8, 6 + Math.floor(e / 8))
    for (let i = 0; i < groups; i++) {
      w += (i ? ' ' : '') + (i ? Math.max(8, 10 - Math.floor(e / 8)) : 0) + ':'
      if (boss && i === 2) { w += 1 + Math.floor(n / 6 + 4) % 5; continue }
      const m = 2 + (r() < .75 ? 1 : 0) + (r() < e * .03 ? 1 : 0)
      for (let j = 0; j < m; j++) w += ENDLESS_POOL[Math.floor(r() * ENDLESS_POOL.length)]
    }
    const goals = ['nosteal', 'hattrick', 'shatter', 'barbecue', 'conductor', 'pinball']
    const g = goals[Math.floor(r() * goals.length)]
    return { nm: ['Overuren ' + e, 'Overtime ' + e], w, ln: 3, lim: 14, tw: TWIDS[Math.floor(r() * TWIDS.length)], goal: G(g, g === 'nosteal' ? 1 : 2), tx: ['Geen einde in zicht. Zij komen, jij blijft.', 'No end in sight. They come, you stay.'], }
  }
  const nightInfo = (n = S.night) => { const d = nightDef(n), b = d.w.match(/[1-5](?= |$)/g)?.find(c => new RegExp(':' + c + '( |$)').test(d.w)); return { night: n, name: T(...d.nm), text: T(...d.tx), twist: d.tw ? { id: d.tw, text: T(...TWIST[d.tw]) } : null, goal: { ...d.goal, text: goalText(d.goal) }, boss: b ? CODE[b] : null, unlock: d.un || [], lanes: d.ln, limit: d.lim } }
  // draaiknoppen voor de moeilijkheid; test/sim.js kan ze met een proef anders zetten
  const K = { hp1: .26, hp2: .009, hpMul: 1, boss: 1, gap: .72, bite: 1.7, biteLvl: .3, bitePow: .15, goldDrop: .28, combo: .5, comboMax: 12, up2: 2, up3: 8, tries: .84, bossTries: .7, fame: 7, grab: .7, swallow: .12, soft: .3, biteMin: 2, biteCd: 2.8, mimic: .35 }
  // per nacht bijgesteld naar wat de robots halen (nieuwe helden tellen zwaarder dan hun leven alleen); 6, 12, ... is het leven van de baas
  const DIFF = [1, 1, 1, 1.05, 1.1, 1.3, 1.2, 1.12, .82, .88, 1.1, 1.1, .92, .8, .76, .72, .7, .74, 1, 1.02, 1, 1.06, 1.05, 2.3, .93, 1.02, .93, .88, .9, 1.8]
  const diff = (n, boss) => n > 30 ? 1 : boss || n % 6 ? DIFF[n - 1] : 1
  const hpScale = n => n === 1 ? .45 : n === 2 ? .8 : K.hpMul * (n <= 30 ? 1 + K.hp1 * (n - 2) + K.hp2 * (n - 2) * (n - 2) : (1 + K.hp1 * 28 + K.hp2 * 784) * Math.pow(1.1, n - 30))

  function entry(type, r) {
    const d = HE[type], who = d.who ? d.who[Math.floor(r() * d.who.length)] : d.nm
    const rare = !d.boss && r() < .035 * (1 + mod('luckHat', 0)) + mod('rareHero', 0)
    return { type, hat: 'h_' + type + (rare ? '2' : ''), visits: 0, name: T(...who), title: '', memory: [], memT: {}, boss: !!d.boss }
  }
  function knownSlots(r, n) { // bestaande vallen om te onthouden
    const a = []; for (let i = 0; i < 15; i++) if (S.traps[i]) a.push(i)
    a.sort((x, y) => (S.traps[y].hits || 0) - (S.traps[x].hits || 0) || x - y)
    return a.slice(0, n)
  }
  function asNemesis(e, memory, titleIdx) { e.visits = 1; e.title = T(...TITLES[titleIdx % TITLES.length]); e.memory = memory; e.memT = {}; for (const s of memory) e.memT[s] = S.traps[s]?.type; return e }
  // wie vannacht komt heeft gehoord welke vallen vorige nacht het meest deden en nog op hetzelfde vak staan
  const famous = n => S.traps.filter(t => t && t.still > 0 && t.last > 0).sort((a, b) => b.last - a.last || a.slot - b.slot).slice(0, n).map(t => t.slot)
  function buildWave() {
    const d = nightDef(S.night), r = H.rng(S.seed + S.night * 1013 + S.tries * 77), due = S.nemeses.filter(n => n.back <= S.night), cap = S.night === 27 ? 7 : 2
    queue = []; let left = due.slice(0, cap)
    const nem = n => { const e = entry(n.type, r); Object.assign(e, { hat: n.hat, visits: n.visits, name: n.name, title: n.title, memory: n.memory.slice(), memT: { ...n.memT }, nid: n.id, cast: n.cast }); return e }
    const gs = d.w.split(' ')
    gs.forEach((g, gi) => {
      const [gap, who] = g.split(':'); let first = true
      const add = e => { e.gap = first ? +gap * (S.night > 15 ? K.gap : S.night > 6 ? .94 : 1) : .9; first = false; e.grp = gi; queue.push(e) }
      for (const c of who) {
        if (c === 'N') {
          if (left.length && S.night !== 3) add(nem(left.shift()))
          else { const e = entry(S.night === 3 ? 'peasant' : 'kntPBca'.includes(who[0]) ? CODE[who[0]] : CODE['ktBnP'[Math.floor(r() * 5)]], r); if (S.night === 3) { e.name = T('Neef Pim', 'Cousin Pim'); e.hat = 'h_peasant' } e.kin = true; add(asNemesis(e, knownSlots(r, S.night === 3 ? 1 : 2), 3)) }
        } else add(entry(CODE[c], r))
      }
      if (left.length && gi >= 1 && !/N/.test(d.w) && gi % 2) add(nem(left.shift()))
    })
    const plain = e => !e.boss && !e.nid && !e.kin && !e.cast
    if (S.night >= K.fame && !/N/.test(d.w)) { // een paar voorbereide helden: verplaats je beste vallen, of kijk hoe ze eroverheen stappen
      const known = famous(S.night < 13 ? 3 : 4), k = S.night < 10 ? 1 : S.night < 13 ? 2 : S.night < 16 ? 3 : 4
      if (known.length) for (let i = 0, g = 1; i < k; i++, g += 2) { const e = queue.find(q => q.grp === g % gs.length && plain(q)); if (e) { e.kin = true; asNemesis(e, known.slice(), 3) } }
    }
    let cast = null; try { cast = H.story?.cast?.(S.night) } catch (e) { console.error('cast', e) }
    if (Array.isArray(cast)) for (const c of cast) { // bekenden uit het dorp nemen de plek in van een naamloze
      if (!c || queue.some(e => e.cast === c.id)) continue
      const e = queue.find(q => q.type === c.type && plain(q)), nm = v => Array.isArray(v) ? T(...v) : v; if (!e) continue
      e.cast = c.id; if (nm(c.name)) e.name = String(nm(c.name)); if (nm(c.title)) e.title = String(nm(c.title)); if (H.HATS.includes(c.hat)) e.hat = c.hat
    }
    if (d.tw === 'crown') { const e = entry('thief', r), i = Math.max(1, queue.findIndex(q => q.grp === gs.length >> 1)); queue.splice(i, 0, Object.assign(e, { crown: true, hat: 'h_kingpip', name: T('De Kroondief', 'The Crown Thief'), gap: 5, grp: 99 })) }
    share()
    S.preview = queue.map(e => { const p = { type: e.type, hat: e.hat, visits: e.visits, name: e.name, title: e.title, memory: e.memory, boss: e.boss }; if (e.cast) p.cast = e.cast; if (e.crown) p.crown = true; return p })
    S.waveTotal = S.queueLeft = queue.length
  }
  function share() { // wie je vallen kent, waarschuwt zijn groepje
    for (const e of queue) if (e.memory.length) for (const o of queue) if (o !== e && o.grp === e.grp && !o.boss && !o.memory.length) { o.memT = { ...o.memT, ...e.memT }; o.told = true }
  }
  const help = () => Math.min(4, S.tries, 2 * new Set(S.traps.map(t => t?.type).filter(Boolean)).size) // na verlies wordt het zachter en krijg je harten, maar niet voor wie niets of steeds hetzelfde neerzet
  function limits() { // relikwieen, hoeden en vaardigheden kunnen dit in de voorbereiding veranderen
    const d = S.info?.night === S.night ? S.info : nightInfo(); S.trapLimit = C(d.limit + mod('trapSlots', 0), 1, 15); S.maxHearts = Math.max(1, 3 + mod('hearts', 0) + (S.boost.heart || 0) + Math.max(0, help() - 1)); if (S.phase !== 'night') S.hearts = S.maxHearts
    const g = Math.round(mod('startGold', 0)); if (g > S.startPaid) { S.gold += g - S.startPaid; S.startPaid = g }
  }
  function setNight(first) {
    const d = nightDef(S.night)
    S.lanesOpen = d.ln; S.phase = 'prep'; S.info = nightInfo(); limits()
    S.t = 0; S.heroes.length = 0; S.offer = null; S.result = null; S.hazard = null; S.combo.n = S.combo.t = 0; S.run = freshRun()
    S.goal = { ...S.info.goal, have: 0, done: false }
    S.endless = S.night > 30; S.stats.best = Math.max(S.stats.best, S.night)
    for (const tr of S.traps) if (tr) { tr.cd = 0; tr.fresh = false }
    Object.assign(S.gloop, { biteCd: 0, spitCd: 0, slamCd: 0, shot: null }); shot = null; goHome(); S.drops.length = S.shots.length = S.trail.length = 0; mood('idle')
    S.hoard2 = d.tw === 'double' ? { x: 456, y: H.LANES[0], lane: 0, left: 3, max: 3 } : null
    if (first) for (const u of d.un || []) if (!S.unlocked.includes(u)) { S.unlocked.push(u); H.emit('unlock', { type: u }) }
    buildWave(); setHazard(); tut(); save()
  }

  // ---------- uitleg ----------
  const TT = {
    place: ['Zet prikkers op het gemarkeerde vak.', 'Put spikes on the marked tile.'], start: ['Klaar? Start de nacht.', 'Ready? Start the night.'],
    bite: ['Dieven springen over prikkers. Laat Gloop happen!', 'Thieves jump over spikes. Make Gloop bite!'], place2: ['Zet ook een val in de tweede gang.', 'Put a trap in the second tunnel too.'],
    lever: ['De bovenste val herlaadt nog. Zet de hendel om.', 'That trap is still reloading. Flip the lever.'], walk: ['Loop met A en D. Ga door plafond en vloer met W en S.', 'Walk with A and D. Slip through ceiling and floor with W and S.'], move: ['{n} kent deze val. Sleep hem naar een ander vak.', '{n} knows this trap. Drag it to another tile.'],
    grab: ['Een hoed! Loop eroverheen. Dan hapt Gloop sneller weer.', 'A hat! Walk over it. Gloop can bite again sooner.'], boost: ['Ga bij deze val staan. Dan is hij veel sneller klaar.', 'Stand by this trap. It gets ready much faster.'],
    dodge: ['Hij haalt uit! Loop weg, of zak door de vloer met S.', 'He swings! Walk away, or drop through the floor with S.']
  }
  const setTut = (id, slot = -1, freeze = false) => { if (!id) { S.tut = null; return } if (S.tut?.id === id && S.tut.slot === slot) return; S.tut = { id, slot, freeze, must: !/^(start|walk|grab|boost|dodge)$/.test(id), t: 0, text: T(...TT[id]) } }
  function tut() {
    if (S.phase === 'night' && !S.tutDone.skip && S.tut?.id === 'dodge') return
    if (S.night > 3 && S.phase !== 'night' || S.tutDone.skip) { S.tut = null; return }
    const D = S.tutDone
    if (S.phase === 'prep') {
      const has = S.traps.some(Boolean)
      if (!has && canPlace(1, 'spikes') === null) return setTut('place', 1)
      if (S.night === 2 && !S.traps.some((t, i) => t && i >= 5 && i < 10) && canPlace(6, 'spikes') === null) return setTut('place2', 6)
      if (S.night === 3) { const e = queue.find(q => q.memory.length && S.traps[q.memory[0]]?.type === q.memT[q.memory[0]]); if (e) { setTut('move', e.memory[0]); S.tut.text = T(...TT.move).replace('{n}', e.name); return } }
      return setTut('start')
    }
    if (S.phase === 'night') {
      if (S.night === 1 && !D.bite && S.gloop.biteCd <= 0) { for (const h of S.heroes) if (h.type === 'thief' && target(h, 52)) return setTut('bite', -1, true) }
      if (S.night === 2 && !D.lever) {
        const other = 1 - S.route, ok = S.traps.some((t, i) => t && Math.floor(i / 5) === other)
        if (ok && S.waveTotal - queue.length >= 2) for (const h of S.heroes) if (h.state === 'enter' && h.x > 24) return setTut('lever', -1, true)
      }
      return hint()
    }
    S.tut = null
  }
  // losse tips tijdens de nacht: een tegelijk, elk een keer, de tijd loopt door
  const hintsLeft = () => { const D = S.tutDone; return !D.skip && !(D.walk && D.grab && D.boost) }
  function hint() {
    const D = S.tutDone, g = S.gloop, id = S.tut?.id, f = floors(), end = k => { D[k] = true; hintGap = S.t + 2.5; setTut(null) }
    if (!D.walk) return setTut('walk')
    if (id === 'walk') { hintGap = S.t + 1.5; return setTut(null) }
    if (id === 'grab') { const d = S.drops.find(d => d === S.tut.drop); if (D.grab || S.t - hintT > 9) return end('grab'); return d ? undefined : setTut(null) }
    if (id === 'boost') { if (g.boost === S.tut.slot || D.boost || S.t - hintT > 9) return end('boost'); return S.traps[S.tut.slot] ? undefined : setTut(null) }
    if (id) setTut(null)
    if (S.t < hintGap) return
    if (!D.grab) { const d = S.drops.find(d => !d.lost && d.y >= d.fy && d.t > .4 && d.t < 6 && f.includes(d.lane)); if (d) { hintT = S.t; setTut('grab'); Object.assign(S.tut, { drop: d, x: d.x, y: d.fy }); return } }
    if (!D.boost && D.grab) { const t = S.traps.find(t => t && t.cd > 1.4 && f.includes(Math.floor(t.slot / 5)) && g.boost !== t.slot); if (t) { hintT = S.t; setTut('boost', t.slot) } }
  }

  // ---------- kopen en zetten ----------
  const active = () => S.phase === 'prep' || S.phase === 'night'
  const cost = type => Math.max(1, Math.round((TR[type]?.cost || 0) * mod('price')))
  const count = () => { let n = 0; for (const t of S.traps) if (t) n++; return n }
  const upCost = slot => { const t = S.traps[slot]; return !t || t.lvl >= 3 ? null : Math.round(cost(t.type) * (t.lvl === 1 ? K.up2 : K.up3)) }
  const sellValue = slot => { const t = S.traps[slot]; return !t ? 0 : t.fresh && S.phase === 'prep' ? t.paid : Math.min(t.paid, Math.round(t.paid * .7 * mod('refund'))) }
  function canPlace(slot, type) {
    if (!active()) return T('Nu even niet.', 'Not right now.')
    if (!(slot >= 0 && slot < 15) || !TR[type]) return T('Dat kan niet.', 'That does not work.')
    if (!S.unlocked.includes(type)) return T('Die val heb je nog niet.', 'You do not have that trap yet.')
    if (Math.floor(slot / 5) >= S.lanesOpen) return T('Deze gang is nog dicht.', 'This tunnel is still closed.')
    const old = S.traps[slot]
    if (old?.type === type) return T('Die staat hier al.', 'Already here.')
    if (!old && count() >= S.trapLimit) return T('Je mag er ' + S.trapLimit + ' zetten.', 'You can place ' + S.trapLimit + '.')
    if (S.gold + (old ? sellValue(slot) : 0) < cost(type)) return T('Te weinig goud.', 'Not enough gold.')
    return null
  }
  const changed = () => { tut(); if (S.phase === 'prep') save() }
  function place(slot, type) {
    if (canPlace(slot, type) !== null) return false
    if (S.traps[slot]) { S.gold += sellValue(slot); H.emit('trapSell', { slot, type: S.traps[slot].type }) }
    const c = cost(type), arm = S.phase === 'night' ? 1.5 : 0; S.gold -= c
    const tr = S.traps[slot] = { slot, type, lvl: 1, cd: arm, cdMax: arm || TR[type].cd[0], fired: -9, spin: 0, paid: c, fresh: S.phase === 'prep', hits: 0, still: 0, last: 0 }
    H.emit('trapPlace', { tr }); changed(); return true
  }
  function upgrade(slot) {
    const c = upCost(slot), t = S.traps[slot]; if (!active() || c === null || S.gold < c) return false
    S.gold -= c; t.paid += c; t.lvl++; H.emit('trapUpgrade', { tr: t }); changed(); return true
  }
  function sell(slot) {
    const t = S.traps[slot]; if (!t || !active()) return false
    S.gold += sellValue(slot); S.traps[slot] = null; H.emit('trapSell', { slot, type: t.type }); changed(); return true
  }
  function move(a, b) {
    const x = S.traps[a], y = S.traps[b]
    if (!x || a === b || !active() || !(b >= 0 && b < 15) || Math.floor(b / 5) >= S.lanesOpen) return false
    S.traps[b] = x; S.traps[a] = y; x.slot = b; x.still = 0; if (y) { y.slot = a; y.still = 0 }
    if (S.phase === 'night') for (const t of [x, y]) if (t) { t.cd = Math.max(t.cd, 1); t.cdMax = Math.max(t.cd, t.cdMax === 0 ? 1 : t.cdMax) }
    H.emit('trapPlace', { tr: x, moved: true, from: a }); changed(); return true
  }
  function setRoute(l) {
    if (!(l >= 0 && l < S.lanesOpen) || l === S.route) return false
    S.route = l; if (S.phase === 'night') S.tutDone.lever = true; H.emit('route', { lane: l }); tut(); return true
  }

  // ---------- helden ----------
  function spawn(e, atX, seg, lane) {
    const d = HE[e.type], n = S.night, tw = S.info.twist?.id
    const hp = Math.round(d.hp * hpScale(n) * diff(n, d.boss) * (d.boss ? K.boss / (n > 30 ? 4 : 1) : 1) * (1 + .3 * e.visits) * Math.pow(d.boss ? K.bossTries : K.tries, help()) * (tw === 'swarm' ? .6 : tw === 'dark' ? 1.1 : 1) * (e.crown ? 3 : 1))
    const h = {
      uid: uid++, type: e.type, boss: !!d.boss, name: e.name, title: e.title, x: atX ?? -12, y: H.GROUND, lane: lane ?? 0, state: 'enter', seg: seg || 'ground', dir: 1, hp, maxHp: hp, walk: 0,
      st: { slow: 0, burn: 0, freeze: 0, stun: 0, fly: 0, glue: 0, sticky: 0, brittle: 0 }, hat: e.hat, wears: e.hat, visits: e.visits, memory: e.memory, memT: e.memT, nid: e.nid, loot: false, hit: -9, dieT: 0, dieBy: '', shield: e.type === 'mage' ? 2 : e.type === 'archmage' ? 3 : 0, phase: e.type === 'ghost',
      armor: e.type === 'knight', bare: false, burnDps: 0, skip: -1, last: -1, seen: {}, sprung: 0, ported: 0, portT: 0, lane0: {}, trick: e.type === 'dwarf' ? 2 : e.type === 'kingpip' ? 2 : 1, tm: e.type === 'archmage' ? 6 : 3, wait: 0, fx0: 0, fx1: 0, flyT: 0, flyD: 0, mem2: [], summoned: false, stage: 0, enraged: false
    }
    if (seg === 'lane') { h.state = 'lane'; h.y = H.LANES[lane] }
    if (e.cast) h.cast = e.cast
    if (S.hoard2 && !d.boss && (/^(thief|pirate|tourist)$/.test(e.type) || h.uid % 3 === 0)) h.greedy = true
    if (e.crown) { Object.assign(h, { crown: true, loot: true, state: 'flee', seg: 'hall', x: H.HOARD.x - 6, y: 296, dir: -1, lane: S.route }); H.emit('crownThief', { h }) }
    S.heroes.push(h); H.emit('heroSpawn', { h }); if (d.boss) H.emit('bossSpawn', { h }); return h
  }
  const alive = h => h.state !== 'dying' && h.state !== 'eaten'
  const onFloor = h => h.seg === 'lane' && h.st.fly <= 0
  const inHall = h => h.seg === 'ladder' || h.seg === 'hall' || h.x >= 490
  const gold = (x, y, n) => { n = Math.max(1, Math.round(n)); S.gold += n; S.run.gold += n; S.stats.goldTotal += n; H.emit('gold', { x, y, n }); return n }
  function mood(m) { S.gloop.mood = m; S.gloop.moodT = 0 }

  function combo(id, h, x = h?.x, y = h ? h.y - 26 : 0) {
    if (h) { const k = h.cs ||= {}; if (k[id]) return; k[id] = 1 } // elke combinatie telt een keer per held; de extra schade blijft
    S.combo.n = S.combo.t > 0 ? S.combo.n + 1 : 1; S.combo.t = 4 + mod('combo_time', 0)
    S.run.combos[id] = (S.run.combos[id] || 0) + 1; S.run.comboN++; S.stats.combos[id] = (S.stats.combos[id] || 0) + 1
    H.emit('combo', { n: S.combo.n, x, y, name: T(...CO[id]), id })
    if (S.run.comboN <= K.comboMax) gold(x, y, (1 + Math.min(4, S.combo.n)) * K.combo * mod('comboMul') * goldMul() + mod('combo_gold', 0))
    secret()
  }
  const goldMul = () => mod('goldMul') / (1 + K.goldDrop * Math.max(0, S.night - 3)) * (S.info?.twist?.id === 'rust' ? 1.5 : 1)
  const comboPow = id => mod('comboMul') * (1 + mod('combo_' + id, 0))

  // een hoed valt eerst op de grond; Gloop kan hem pakken, anders komt hij na een tijdje vanzelf
  function dropHat(id, x, y, lane) {
    if (S.phase !== 'night') return getHat(id, x, y)
    S.drops.push({ id, x: C(x, 74, 628), y, fy: lane === undefined ? H.GROUND : H.LANES[lane], lane: lane ?? -1, vy: -90, t: 0, lost: false })
  }
  function dropsStep(dt) {
    const g = S.gloop
    for (const d of S.drops) {
      d.t += dt; if (d.y < d.fy || d.vy < 0) { d.vy += 420 * dt; d.y += d.vy * dt; if (d.y >= d.fy) { d.y = d.fy; d.vy = d.vy > 60 ? d.vy * -.35 : 0 } }
      const near = !g.ooze && g.lane === d.lane && Math.abs(g.x - d.x) < 20 && d.t > .25
      if (near || d.t > 9) { d.gone = true; if (d.lost) { S.gloop.hats.push(d.id); if (S.gloop.hats.length > 14) S.gloop.hats.shift(); H.emit('hatBack', { id: d.id, x: d.x, y: d.y - 8 }) } else getHat(d.id, d.x, d.y - 8); if (near) { g.biteCd *= K.grab; S.tutDone.grab = true; if (!d.lost) gold(d.x, d.y - 14, 2); if (++S.stats.grabs % 10 === 0 && flag('hatheal') && S.hearts < S.maxHearts) { S.hearts++; H.emit('heartBack', { x: d.x, y: d.y - 20 }) } H.emit('hatGrab', { id: d.id, x: d.x, y: d.y }) } }
    }
    if (S.drops.some(d => d.gone)) S.drops = S.drops.filter(d => !d.gone)
  }
  function getHat(id, x, y) {
    const isNew = !S.owned[id]; if (!H.meta) S.owned[id] = (S.owned[id] || 0) + 1 // met H.meta telt die zelf
    const a = S.gloop.hats; a.push(id); if (a.length > 14) a.shift()
    const n = ++S.hatN; S.gloop.level = n >= 260 ? 5 : n >= 130 ? 4 : n >= 50 ? 3 : n >= 12 ? 2 : 1
    H.emit('hatGet', { id, x, y, fresh: isNew })
  }
  function secret() { // geheime hoeden; H.meta doet dit met prestaties
    if (H.meta) return
    const c = S.stats.combos, give = (id, ok) => { if (ok && !S.owned[id]) getHat(id, S.gloop.x, S.gloop.y - 40) }
    give('chef', c.barbecue >= 25); give('propeller', c.pinball >= 20); give('party', c.hattrick >= 15); give('cone', S.stats.dodges >= 60); give('sombrero', (S.stats.byHero.tourist || 0) >= 20)
    give('halo', S.stars.filter(s => s === 3).length >= 12); give('moonhat', S.night >= 30 && S.phase === 'win')
  }

  function die(h, by) {
    h.hp = 0; const eaten = by === 'bite' || by === 'mimic'
    if (h.loot) combo('deposit', h); if (h.pile && S.hoard2) S.hoard2.left++; if (h.crown) gold(h.x, h.y - 30, 25 + S.night)
    if (by === 'mimic' && h.st.burn > 0) combo('fondue', h)
    h.state = eaten ? 'eaten' : 'dying'; h.dieT = 0; h.dieBy = by
    const g = gold(h.x, h.y - 12, HE[h.type].gold * (1 + .5 * h.visits) * goldMul() * (h.summoned ? .4 : 1) * (S.info.twist?.id === 'swarm' ? .7 : 1))
    const st = S.stats; st.kills++; S.run.kills++; st.byHero[h.type] = (st.byHero[h.type] || 0) + 1; st.byTrap[by] = (st.byTrap[by] || 0) + 1; if (eaten) st.eaten++
    if ((h.st.freeze > 0 || h.st.brittle > 0) && flag('frostshatter')) for (const o of S.heroes) if (o !== h && alive(o) && o.lane === h.lane && onFloor(o) && Math.abs(o.x - h.x) < 60) o.st.freeze = Math.max(o.st.freeze, 1)
    if (h.nid) { const i = S.nemeses.findIndex(n => n.id === h.nid); if (i >= 0) S.nemeses.splice(i, 1) }
    if (h.visits) st.nemesisKills++
    let hat = h.hat; if (hat && h.visits && !h.boss && !hat.endsWith('2') && R() < .14 * (1 + mod('luckHat', 0))) hat = 'h_' + h.type + '2'
    H.emit('heroDeath', { h, by, gold: g })
    if (h.boss) { st.bossKills++; H.emit('bossDeath', { h }) }
    if (h.wears && !(h.summoned && R() < .5)) { const id = h.boss ? 'h_' + h.type : hat; const fl = h.seg === 'lane' ? h.lane : h.seg === 'ladder' || h.seg === 'hall' ? 2 : undefined; dropHat(id, h.x, h.y - 22, fl); if (!h.boss && R() < mod('luckHat', 0)) dropHat(id, h.x + 12, h.y - 30, fl) }
    killT[0] = killT[1]; killT[1] = killT[2]; killT[2] = S.t
    if (killT[2] - killT[0] <= 4) { killT[0] = killT[1] = killT[2] = -99; combo('hattrick', h) }
    if (S.gloop.mood === 'idle' && h.boss) mood('happy')
    secret()
  }

  // alle schade loopt hierdoor; geeft de echte schade terug
  function hurt(h, dmg, by, crit = false) {
    if (!alive(h) || h.hp <= 0) return 0
    const trap = TR[by], d = HE[h.type]
    if (trap) {
      dmg *= mod('dmgAll') * mod('dmg_' + by) * (1 + .2 * (S.boost.whet || 0))
      if (d.weak.includes(by)) dmg *= 1.6
      else if (h.armor || !(h.type === 'knight')) { if (d.strong.includes(by)) dmg *= .4 }
      if (h.type === 'hatmaker') { if (h.wears === 'h_knight' && by !== 'tesla' && by !== 'magnet') dmg *= .5; if (h.wears === 'h_mage' && (by === 'fire' || by === 'frost')) dmg *= .15 }
      const s = h.seen[by] || 0; if (by !== 'fire') { dmg *= h.boss ? [1, .8, .6, .45][Math.min(3, s)] : [1, .66, .46, .32][Math.min(3, s)]; h.seen[by] = s + 1 } // al eens gezien: minder effect
    }
    if (by === 'spikes' && h.hp < h.maxHp * .5 && flag('spikefinish')) dmg *= 2
    if (by === 'bite' && !h.boss && h.hp < h.maxHp * K.swallow && flag('bitelow')) dmg = Math.max(dmg, h.hp + 1)
    if (h.bare) dmg *= 1.25
    if (h.st.brittle > 0 && by !== 'frost' && by !== 'fire') { dmg *= 2; h.st.brittle = 0; h.st.freeze = 0; crit = true }
    if (h.type === 'kingpip') for (const o of S.heroes) if (o.summoned && alive(o)) { dmg *= .45; break }
    h.hp -= dmg; h.hit = H.t; H.emit('heroHit', { h, dmg, by, crit })
    if (h.hp <= 0) { die(h, by); return dmg }
    reactTo(h); return dmg
  }
  function reactTo(h) {
    if (h.type === 'mage' && h.trick > 0 && onFloor(h)) { h.trick = 0; h.x = C(h.x + 60 * h.dir, 76, 480); h.last = -1; clear(h); H.emit('heroBlink', { h }) }
    if (h.type === 'alchemist' && h.trick > 0 && h.hp < h.maxHp * .4) { h.trick = 0; h.hp = Math.min(h.maxHp, h.hp + h.maxHp * .5); h.st.burn = 0; H.emit('heroHeal', { h, by: h }) }
    if (h.type === 'kingpip' && h.trick > 0 && h.hp < h.maxHp * (h.trick === 2 ? .7 : .35)) {
      h.trick--; const lane = h.lane, seg = h.seg === 'lane' ? 'lane' : 'ground', r = R
      for (let i = 0; i < 2; i++) { const e = entry('peasant', r); e.hat = 'h_peasant'; e.name = T('Lakei', 'Servant'); const o = spawn(e, seg === 'lane' ? C(h.x - h.dir * (18 + i * 16), 70, 480) : -12 - i * 14, seg, lane); o.summoned = true }
      H.emit('bossTrick', { h, kind: 'summon' })
    }
    if (h.type === 'baronember' && !h.enraged && h.hp < h.maxHp * .5) { h.enraged = true; H.emit('bossTrick', { h, kind: 'rage' }) }
    if (h.type === 'hatmaker') {
      const st = Math.min(4, Math.floor((1 - h.hp / h.maxHp) * 5))
      if (st > h.stage) { h.stage = st; wear(h, [null, 'knight', 'ninja', 'ghost', 'mage'][st]) }
    }
  }
  function wear(h, k) { h.wears = h.hat = 'h_' + k; h.phase = k === 'ghost'; h.trick = 1; h.tm = 9; h.seen = {}; H.emit('bossTrick', { h, kind: 'hat', hat: h.hat }) }
  const clear = h => { h.st.glue = h.st.freeze = h.st.stun = 0 }
  const ctl = (h, by) => { const d = HE[h.type], n = h.seen['c' + by] = (h.seen['c' + by] || 0) + 1; return (d.boss ? .5 : 1) * (d.weak.includes(by) ? 1.4 : d.strong.includes(by) ? .5 : 1) * (n === 1 ? 1 : n === 2 ? .6 : .35) }

  const isDark = () => S.info?.twist?.id === 'dark'
  // 0 = raakt, 1 = negeert stil, 2 = springt eroverheen (zichtbaar)
  function avoid(h, type, slot) {
    const dark = isDark()
    if (!dark && h.memT && h.memT[slot] === type) return 2
    if (h.type === 'thief' && type === 'spikes' && !dark) return 2
    if (h.type === 'ranger' && !dark && (type === 'spring' || type === 'glue')) return 2
    if (h.phase && type !== 'fire' && type !== 'frost' && type !== 'tesla') return 1
    if (h.type === 'alchemist' && type === 'glue') return 1
    if (h.type === 'frostqueen' && type === 'frost' || h.type === 'baronember' && type === 'fire') return 1
    if (type === 'spring' && h.sprung >= (h.boss ? 1 : 2)) return 1
    if (type === 'portal' && h.ported >= (h.boss ? 1 : 2)) return 1
    return 0
  }
  function dodge(h, slot, kind = 'jump') {
    h.skip = slot; h.hop = .42; S.stats.dodges++
    H.emit('heroDodge', { h, slot, kind }); if (S.stats.dodges === 60) secret()
  }
  function affect(tr, h, main, free) { // wat een val met een held doet
    const type = tr.type, def = TR[type], L = tr.lvl - 1, st = h.st; let dmg = def.dmg[L], crit = false
    if (h.shield > 0 && (h.type === 'archmage' || type === 'fire' || type === 'frost')) { h.shield--; h.hit = H.t; if (h.type === 'archmage' && !h.shield) h.tm2 = 12; H.emit('heroBlock', { h, slot: tr.slot }); return }
    if (free) { dmg *= 1 + .5 * comboPow('pinball'); crit = true }
    if (h.portT > 0 && h.lane0[tr.slot]) { h.portT = 0; h.seen = {}; dmg *= 1 + .5 * comboPow('boomerang'); crit = true; combo('boomerang', h) }
    if (h.lane0[tr.slot] === undefined && !h.boss) h.mem2.push(tr.slot)
    h.lane0[tr.slot] = 1; h.last = tr.slot; tr.hits = (tr.hits || 0) + 1
    if (type === 'axe' && (st.freeze > 0 || st.brittle > 0)) { combo('shatter', h); dmg *= 1 + .4 * comboPow('shatter') }
    if ((type === 'axe' || type === 'spikes') && h.type === 'knight' && !h.armor) { combo('undressed', h); dmg *= 1.3 * comboPow('undressed'); crit = true }
    if (type === 'spring') {
      const ice = H.biome() === 'frost' ? 1.7 : 1; h.sprung++
      if (h.boss) { st.stun = Math.max(st.stun, .8); hurt(h, dmg * ice, type); return }
      hurt(h, dmg * ice, type, crit); if (!alive(h)) return
      clear(h); h.fx0 = h.x; h.fx1 = C(tr.x0 - h.dir * SLOT_W, 76, 480); h.flyD = st.fly = .55; h.dest = tr.slot - h.dir
      if (flag('springdomino')) { const a = Math.min(h.fx0, h.fx1) - 6, b = Math.max(h.fx0, h.fx1) + 6; for (const o of S.heroes) if (o !== h && alive(o) && onFloor(o) && o.lane === h.lane && o.x > a && o.x < b) { o.st.stun = Math.max(o.st.stun, .5); hurt(o, 8 * mod('dmgAll'), 'domino') } }
      return
    }
    if (type === 'glue') { const k = def.dur[L] * mod('slowPow') * ctl(h, type); st.glue = Math.max(st.glue, k); st.slow = Math.max(st.slow, k + 1); st.sticky = k + 4; if (flag('gluegold')) gold(h.x, h.y - 10, 2); hurt(h, dmg, type, crit); return }
    if (type === 'fire') {
      let p = dmg * mod('burnPow') * mod('dmgAll') * mod('dmg_fire') * (1 + .2 * (S.boost.whet || 0)) * [1, .7, .5, .4][Math.min(3, h.seen.fire || 0)]; h.seen.fire = (h.seen.fire || 0) + 1
      if (HE[h.type].weak.includes('fire')) p *= 1.5
      if (h.type === 'hatmaker' && h.wears === 'h_mage') p *= .15
      if (st.brittle > 0 || st.freeze > 0) { combo('thermo', h); st.freeze = st.brittle = 0; hurt(h, dmg * 4 * comboPow('thermo'), type, true); if (!alive(h)) return }
      if (st.sticky > 0) { combo('barbecue', h); p *= 1 + comboPow('barbecue'); st.sticky = 0; crit = true }
      st.burn = def.dur[L]; h.burnDps = Math.max(p, h.burnDps * (st.burn > 0 ? 1 : 0)); h.hit = H.t; H.emit('heroHit', { h, dmg: p, by: type, crit }); return
    }
    if (type === 'frost') { const k = def.dur[L] * mod('freezeDur') * ctl(h, type); st.burn = 0; hurt(h, dmg, type, crit); if (alive(h)) { st.freeze = Math.max(st.freeze, k); st.brittle = k + 5 } return }
    if (type === 'mimic') {
      const greedy = h.type === 'thief' || h.type === 'pirate' || h.type === 'tourist'
      const lim = [24, 38, 58][L] * mod('dmgAll') * mod('dmg_mimic') * (greedy ? 2 : 1)
      if (!h.boss && (h.type !== 'knight' || !h.armor) && h.hp <= Math.max(lim, h.maxHp * K.mimic)) { h.hit = H.t; H.emit('heroHit', { h, dmg: h.hp, by: type, crit: true }); h.hp = 0; die(h, 'mimic'); if (flag('mimichungry')) tr.cd = 0; return }
      hurt(h, dmg, type, crit); return
    }
    if (type === 'tesla') {
      if (st.freeze > 0 || st.brittle > 0 || HE[h.type].metal && !h.bare) { if (main) combo('conductor', h); dmg *= 1 + .5 * comboPow('conductor'); crit = true }
      st.stun = Math.max(st.stun, h.boss ? .15 : .35); hurt(h, dmg, type, crit); return
    }
    if (type === 'portal') { h.ported++; h.portT = 14; hurt(h, dmg, type, crit); if (!alive(h)) return; clear(h); if (flag('portalforget')) { h.memory = []; h.memT = {}; st.slow = Math.max(st.slow, 3) } H.emit('portal', { x: h.x, y: h.y, h }); h.x = h.dir > 0 ? 80 : 478; h.last = -1; h.skip = -1; return }
    if (type === 'magnet') {
      st.slow = Math.max(st.slow, 2.5); if (flag('magnetgold')) gold(h.x, h.y - 10, 3)
      if (h.armor) { h.armor = false; h.trick = 0; H.emit('armorOff', { h }) }
      if (!h.boss && h.wears) { const id = h.hat; h.bare = true; h.wears = null; h.hat = null; h.stolenHat = id; dropHat(id, h.x, h.y - 22, h.lane) } else if (h.type === 'hatmaker' && h.wears !== 'h_hatmaker') { h.phase = false; h.trick = 0; h.wears = h.hat = 'h_hatmaker'; H.emit('bossTrick', { h, kind: 'hatoff' }) }
      hurt(h, dmg, type, crit); return
    }
    hurt(h, dmg, type, crit)
  }
  function setCd(tr, k = 1) { tr.cdMax = tr.cd = TR[tr.type].cd[tr.lvl - 1] * mod('cdAll') * k * (S.info.twist?.id === 'rust' ? 1.3 : 1) }
  function fire(tr, h, free) {
    const def = TR[tr.type], lane = Math.floor(tr.slot / 5), x0 = tr.x0 = H.COLS[tr.slot % 5]
    if (!free) setCd(tr); tr.fired = H.t
    H.emit('trapFire', { tr, h, free: !!free })
    if (tr.type === 'tesla') {
      let left = 3 + mod('chain', 0), prev = h, links = [h.x, h.y - 10]; h.zap = tr.fired + calls; affect(tr, h, true, free); left--
      while (left-- > 0) {
        let best = null, bd = 110
        for (const o of S.heroes) if (alive(o) && o.zap !== tr.fired + calls && Math.abs(o.y - prev.y) < 14 && Math.abs(o.x - prev.x) < bd && !(o.memT?.[tr.slot] === 'tesla')) { bd = Math.abs(o.x - prev.x); best = o }
        if (!best) break
        best.zap = tr.fired + calls; links.push(best.x, best.y - 10); affect(tr, best, false, false); prev = best
      }
      tr.links = links; calls++
      if (flag('teslacharge')) for (const s of [tr.slot - 1, tr.slot + 1]) if (Math.floor(s / 5) === lane && S.traps[s]) S.traps[s].cd = Math.max(0, S.traps[s].cd - 1)
    } else {
      const list = S.heroes, n = list.length
      for (let i = 0; i < n; i++) { const o = list[i]; if (o !== h && alive(o) && o.lane === lane && onFloor(o) && Math.abs(o.x - x0) <= def.r && o.skip !== tr.slot && o.last !== tr.slot && !avoid(o, tr.type, tr.slot)) { if (o.trick > 0 && isNinja(o)) { o.trick = 0; dodge(o, tr.slot, 'ninja') } else affect(tr, o, false, free) } }
      affect(tr, h, true, free)
      if (tr.type === 'axe' && flag('axewide')) for (let i = 0; i < n; i++) { const o = list[i], d = Math.abs(o.x - x0); if (alive(o) && o.lane === lane && onFloor(o) && d > def.r && d <= 104 && !avoid(o, 'axe', tr.slot)) hurt(o, def.dmg[tr.lvl - 1] * .5, 'axe') }
      if (tr.type === 'fire' && flag('firespread')) { const x1 = H.COLS[tr.slot % 5 === 4 ? 3 : tr.slot % 5 + 1]; for (let i = 0; i < n; i++) { const o = list[i]; if (alive(o) && o.lane === lane && onFloor(o) && Math.abs(o.x - x1) <= 36 && !avoid(o, 'fire', -1)) { o.st.burn = def.dur[tr.lvl - 1]; o.burnDps = Math.max(o.burnDps, def.dmg[tr.lvl - 1] * mod('burnPow') * mod('dmgAll') * mod('dmg_fire')) } } }
    }
    for (const o of S.heroes) if (o.type === 'baronember' && o.lane === lane && Math.abs(o.x - x0) < 40) { tr.cd = tr.cdMax = tr.cd + 3 }
  }
  const isNinja = h => h.type === 'ninja' && !isDark() || h.wears === 'h_ninja' && h.type === 'hatmaker'
  const boosted = s => { const b = S.gloop.boost; return b >= 0 && (b === s || Math.abs(b - s) === 1 && Math.floor(b / 5) === Math.floor(s / 5) && flag('boosttwo')) }
  function trapsStep(dt) {
    for (const tr of S.traps) {
      if (!tr) continue
      if (tr.cd > 0) tr.cd = Math.max(0, tr.cd - dt * (boosted(tr.slot) ? 1 + 1.5 * mod('boostPow') : 1))
      tr.spin += dt
      const lane = Math.floor(tr.slot / 5), x0 = H.COLS[tr.slot % 5], list = S.heroes
      for (let i = 0; i < list.length; i++) {
        const h = list[i]; if (!alive(h) || h.lane !== lane || h.seg !== 'lane') continue
        const dx = Math.abs(h.x - x0)
        if (dx > 34) { if (h.skip === tr.slot) h.skip = -1; if (h.last === tr.slot) h.last = -1; continue }
        if (!onFloor(h) || h.skip === tr.slot || h.last === tr.slot) continue
        const av = avoid(h, tr.type, tr.slot)
        if (av === 2) { if (dx < 24) dodge(h, tr.slot); continue }
        if (av || dx > 9 || tr.cd > 0) continue
        if (h.type === 'dwarf' && h.trick > 0) { h.trick--; tr.cd = tr.cdMax = 5; h.wait = .5; tr.broken = H.t; dodge(h, tr.slot, 'break'); h.hop = 0; continue }
        if (h.trick > 0 && isNinja(h)) { h.trick = 0; setCd(tr); tr.fired = H.t; H.emit('trapFire', { tr, h, miss: true }); dodge(h, tr.slot, 'ninja'); continue }
        if (h.type === 'tourist' && h.trick > 0) { h.trick = 0; h.wait = 1.6; H.emit('photo', { h }) }
        fire(tr, h); if (tr.cd > 0) break
      }
    }
  }

  // ---------- lopen ----------
  const LAD = 492, STEAL_X = 602
  function walkTo(h, x, d) { const s = Math.sign(x - h.x); h.dir = s || h.dir; if (Math.abs(x - h.x) <= d) { h.x = x; return true } h.x += s * d; return false }
  function speedOf(h) {
    const d = HE[h.type], st = h.st
    if (st.freeze > 0 || st.stun > 0 || st.glue > 0 || h.wait > 0 || h.wind > 0) return 0
    let v = d.sp * heroMul * (h.loot ? 1.55 : 1)
    if (st.slow > 0) v *= .55
    if (h.type === 'barbarian') v *= 1 + .8 * (1 - h.hp / h.maxHp)
    if (h.enraged) v *= 1.45
    if (S.info.twist?.id === 'hurry') v *= 1.18
    if (h.crown) v *= .55
    if (h.seg === 'lane' && H.biome() === 'frost') v *= 1.15
    if (h.type !== 'bard') for (const o of S.heroes) if (o.type === 'bard' && alive(o) && Math.abs(o.x - h.x) < 80 && Math.abs(o.y - h.y) < 30) { v *= 1.3; break }
    return v
  }
  function moveHero(h, dt) {
    const st = h.st
    if (h.wait > 0) h.wait -= dt
    if (h.portT > 0) h.portT -= dt
    if (st.fly > 0) {
      st.fly = Math.max(0, st.fly - dt); const k = 1 - st.fly / h.flyD
      h.x = H.lerp(h.fx0, h.fx1, k); h.y = H.LANES[h.lane] - Math.sin(k * Math.PI) * 24
      if (st.fly <= 0) { h.y = H.LANES[h.lane]; h.skip = h.last = -1; st.stun = Math.max(st.stun, .35); const tr = h.dest >= h.lane * 5 && h.dest < h.lane * 5 + 5 ? S.traps[h.dest] : null; if (tr && tr.type !== 'spring' && !avoid(h, tr.type, tr.slot)) { combo('pinball', h); fire(tr, h, true) } }
      return
    }
    const v = speedOf(h) * dt; if (v > 0) h.walk += v
    const flee = h.loot
    if (h.seg === 'ground') {
      h.y = H.GROUND
      if (!flee) { if (walkTo(h, H.SHAFT_X, v * 1.25)) { h.seg = 'shaft'; h.state = 'shaft' } }
      else if (walkTo(h, -14, v)) escape(h)
    } else if (h.seg === 'shaft') {
      const d = v * 1.7
      if (!flee) {
        const y1 = h.y + d
        for (let l = 0; l < S.lanesOpen; l++) if (h.y < H.LANES[l] && y1 >= H.LANES[l] && (l === (h.greedy && S.hoard2?.left ? S.hoard2.lane : S.route) || l === S.lanesOpen - 1)) { h.y = H.LANES[l]; h.lane = l; h.seg = 'lane'; h.state = 'lane'; h.dir = 1; return }
        h.y = y1
      } else if ((h.y -= d) <= H.GROUND) { h.y = H.GROUND; h.seg = 'ground' }
    } else if (h.seg === 'lane') {
      h.y = H.LANES[h.lane]; if (h.hop > 0) { h.hop -= dt; h.y -= Math.sin(C(h.hop / .42, 0, 1) * Math.PI) * 14 }
      if (h.state === 'steal') { h.wait2 -= dt; if (h.wait2 <= 0) { if (S.hoard2?.left > 0) { S.hoard2.left--; h.pile = true; h.last = h.skip = -1; steal(h) } else h.state = 'lane' } return }
      const p = S.hoard2; if (p && !flee && p.left > 0 && !h.boss && h.lane === p.lane && h.x < p.x && h.x + v >= p.x && v > 0) { h.x = p.x; h.state = 'steal'; h.wait2 = 1; return }
      if (!flee) { if (h.lane === 2 ? walkTo(h, 496, v) : walkTo(h, LAD, v)) { h.hop = 0; h.seg = h.lane === 2 ? 'hall' : 'ladder'; h.state = h.seg } }
      else if (walkTo(h, H.SHAFT_X, v)) { h.seg = 'shaft' }
    } else if (h.seg === 'ladder') {
      const d = v * 1.3
      if (!flee) { if ((h.y += d) >= 296) { h.y = 296; h.seg = h.state = 'hall' } }
      else if ((h.y -= d) <= H.LANES[h.lane]) { h.y = H.LANES[h.lane]; h.seg = 'lane'; h.skip = h.last = -1; h.dir = -1 }
    } else if (h.seg === 'hall') {
      h.y = 296
      if (h.state === 'steal') { h.wait2 -= dt; if (h.wait2 <= 0) steal(h) }
      else if (!flee) { if (walkTo(h, STEAL_X, v)) { h.state = 'steal'; h.wait2 = h.boss ? 1.6 : 1.1 } }
      else if (walkTo(h, h.lane === 2 ? 484 : LAD, v)) { h.seg = h.lane === 2 ? 'lane' : 'ladder' }
    }
  }
  function steal(h) {
    h.loot = true; h.state = 'flee'; h.dir = -1; S.run.steals++; H.emit('heroSteal', { h }); if (flag('alarm')) for (const t of S.traps) if (t) t.cd = 0
    if (autoCd <= 0 && S.gloop.home && h.seg === 'hall') { autoCd = 9; mood('bite'); H.emit('bite', { hit: true, auto: true }); hurt(h, biteDmg() * .4, 'bite') } else if (S.gloop.mood === 'idle') mood('shock')
  }
  function escape(h) {
    let c = h.boss ? 3 : h.type === 'pirate' || h.crown ? 2 : 1; h.gone = true; if (!S.run.saved && flag('secondheart')) { S.run.saved = 1; c-- }
    S.hearts = Math.max(S.night < 3 ? 1 : 0, S.hearts - c); S.run.heartsLost += c; S.run.escapes++; S.stats.escapes++; mood('sad')
    if (!h.boss && !h.summoned && !h.crown) {
      const mem = [], memT = {}
      for (const s of [...h.mem2.slice(-3), ...h.memory]) if (!mem.includes(s) && mem.length < 4 && S.traps[s]) { mem.push(s); memT[s] = S.traps[s].type }
      let n = S.nemeses.find(x => x.id === h.nid)
      if (!n) { n = { id: S.nemSeq++, type: h.type, name: h.name, visits: 0 }; S.nemeses.push(n) }
      if (h.cast) n.cast = h.cast
      Object.assign(n, { hat: h.hat || h.stolenHat || 'h_' + h.type, visits: Math.min(5, n.visits + 1), memory: mem, memT, back: S.night + 1 + (n.id % 2) })
      n.title = T(...TITLES[(n.visits - 1 + n.id - 1) % TITLES.length])
      if (S.nemeses.length > 12) S.nemeses.shift()
    }
    H.emit('heroEscape', { h, hearts: c })
    if (S.hearts <= 0) finish(false)
  }
  function heroStep(h, dt) {
    if (!alive(h)) { h.dieT += dt; if (h.dieT > (h.boss ? 1.6 : .9)) h.gone = true; return }
    const st = h.st
    if (st.burn > 0) {
      st.burn -= dt; h.hp -= h.burnDps * dt; h.burnAcc = (h.burnAcc || 0) + h.burnDps * dt; h.burnTick = (h.burnTick || 0) + dt
      if (h.hp <= 0) { die(h, 'fire'); return }
      if (h.burnTick > .6) { H.emit('heroHit', { h, dmg: h.burnAcc, by: 'burn', crit: false }); h.burnTick = h.burnAcc = 0; reactTo(h) }
      if (st.burn <= 0) h.burnDps = 0
    }
    for (const k of ['slow', 'freeze', 'stun', 'glue', 'sticky', 'brittle']) if (st[k] > 0) st[k] = Math.max(0, st[k] - dt)
    if (h.type === 'priest' && (h.tm -= dt) <= 0 && st.freeze <= 0 && st.stun <= 0) {
      h.tm = 2.4; for (const o of S.heroes) if (alive(o) && o.hp < o.maxHp && Math.abs(o.x - h.x) < 90 && Math.abs(o.y - h.y) < 40) { o.hp = Math.min(o.maxHp, o.hp + Math.min(o.maxHp * .1, 4 * hpScale(S.night))); H.emit('heroHeal', { h: o, by: h }) }
    }
    if (h.type === 'frostqueen' && (h.tm -= dt) <= 0) {
      h.tm = 5; let best = null; if (onFloor(h)) for (const tr of S.traps) if (tr && Math.floor(tr.slot / 5) === h.lane && (H.COLS[tr.slot % 5] - h.x) * h.dir > 10 && (!best || Math.abs(H.COLS[tr.slot % 5] - h.x) < Math.abs(H.COLS[best.slot % 5] - h.x))) best = tr
      if (best && best.type !== 'fire') { best.cd = best.cdMax = Math.max(best.cd, 5); best.frozen = H.t; H.emit('bossTrick', { h, kind: 'freeze', slot: best.slot }) }
    }
    if (h.type === 'archmage') {
      if (h.shield <= 0 && (h.tm2 -= dt) <= 0) { h.shield = 3; H.emit('bossTrick', { h, kind: 'shield' }) }
      if ((h.tm -= dt) <= 0 && onFloor(h) && S.lanesOpen > 1) { h.tm = 8; h.lane = (h.lane + 1 + Math.floor(R() * (S.lanesOpen - 1))) % S.lanesOpen; h.y = H.LANES[h.lane]; h.skip = h.last = -1; clear(h); H.emit('bossTrick', { h, kind: 'blink' }); H.emit('heroBlink', { h }) }
    }
    if (h.boss && H.bossai) { let own = false; try { own = H.bossai.step(h, dt, api) } catch (e) { console.error('bossai', e) } if (!alive(h)) return; if (own) return } else fight(h, dt)
    if (h.charge > 0 && chargeStep(h, dt)) return
    if (S.trail.length && h.seg === 'lane' && !h.boss) for (const p of S.trail) if (p.lane === h.lane && Math.abs(p.x - h.x) < 12) { st.slow = Math.max(st.slow, .7); break }
    if (h.seg === 'lane' && !h.boss && S.drops.length && flag('decoy')) for (const d of S.drops) if (d.lane === h.lane && d.y >= d.fy && h.lure !== d && Math.abs(d.x - h.x) < 30) { h.lure = d; h.wait = Math.max(h.wait, 1.4); H.emit('heroLured', { h }); break }
    moveHero(h, dt)
  }

  // wat H.bossai mag gebruiken; step geeft true terug als de baas zelf beweegt of stilstaat
  const api = { shoot, get S() { return S }, get R() { return R }, HE, alive, onFloor, hurt, hitGloop, spawn, entry, dropHat, combo, mood, gold, hpScale, floors: () => floors(), walk: (h, dt) => moveHero(h, dt), fight: (h, dt) => fight(h, dt) }

  // ---------- Gloop ----------
  // Gloop mag sterk worden, maar vallen blijven het echte werk doen: boven +40% telt een bonus nog maar deels
  const soft = v => v <= 1.4 ? v : 1.4 + (v - 1.4) * K.soft
  const biteDmg = () => (K.bite + K.biteLvl * (S.gloop.level - 1)) * (1 + .03 * mod('towerPow') * Math.min(10, S.gloop.hats.length)) * Math.pow(Math.max(1, hpScale(S.night)), K.bitePow) * soft(mod('biteDmg'))
  // ---------- Gloop loopt ----------
  const PACIFIST = /^(thief|ghost|bard|priest|tourist)$/, SPEED = 132, OOZE = .34, OOZE_CD = .5
  const floors = () => { const a = []; for (let l = 0; l < Math.min(2, S.lanesOpen); l++) a.push(l); a.push(2); return a }
  const minX = l => l === 2 && S.lanesOpen < 3 ? 502 : 76
  const goHome = () => { const g = S.gloop; Object.assign(g, { x: H.GLOOP.x, y: H.GLOOP.y, lane: 2, dir: -1, vx: 0, mx: 0, ooze: null, stun: 0, inv: 0, boost: -1, home: true, to: null, oozeCd: 0, oozeQ: 0 }) }
  const free = () => S.phase === 'night' && !S.gloop.ooze && S.gloop.stun <= 0
  function steer(mx) { const g = S.gloop; g.mx = mx; if (mx) { g.to = null; poked = true } }
  function ooze(d) { // door de vloer of het plafond druipen
    const g = S.gloop, f = floors(), i = f.indexOf(g.lane), l = f[i + d]; poked = true; if (S.phase === 'night' && (g.ooze || g.oozeCd > 0) && g.stun <= 0) { g.oozeQ = d; return false } if (!free() || l === undefined) return false
    blast()
    const x = l === 2 ? Math.max(g.x, minX(2)) : Math.min(g.x, 478); g.ooze = { t: 0, x0: g.x, x1: x, y0: g.y, y1: H.LANES[l], lane: l }; g.oozeQ = 0; S.tutDone.ooze = true; H.emit('ooze', { x: g.x, y: g.y, d }); return true
  }
  function blast() { // vlag oozeblast: de klap van het druipen
    if (!flag('oozeblast')) return; const g = S.gloop, len = S.heroes.length
    for (let i = 0; i < len; i++) { const h = S.heroes[i]; if (!target(h, 46)) continue; h.st.stun = Math.max(h.st.stun, h.boss ? .2 : .6); h.wind = 0; hurt(h, biteDmg() * .5, 'slam') }
  }
  function goTo(x, lane) { if (S.phase !== 'night') return false; poked = true; const f = floors(); if (!f.includes(lane)) lane = 2; S.gloop.to = { x: C(x, minX(lane), lane === 2 ? 628 : 478), lane }; return true }
  function gloopStep(dt) {
    const g = S.gloop; g.inv = Math.max(0, g.inv - dt); g.oozeCd = Math.max(0, g.oozeCd - dt)
    for (const p of S.trail) p.t -= dt; if (S.trail.length && S.trail[0].t <= 0) S.trail.shift()
    if (g.stun > 0) { g.oozeQ = 0; g.stun = Math.max(0, g.stun - dt); g.x = C(g.x + g.vx * dt, minX(g.lane), g.lane === 2 ? 628 : 480); g.vx *= Math.pow(.02, dt); return }
    if (g.ooze) { const o = g.ooze; o.t += dt; if (o.t >= OOZE / 2) { g.x = o.x1; g.y = o.y1; g.lane = o.lane } if (o.t >= OOZE) { g.ooze = null; g.oozeCd = OOZE_CD * mod('oozeCd'); H.emit('oozed', { x: g.x, y: g.y }); blast() } }
    else {
      if (g.oozeQ && g.oozeCd <= 0) { const q = g.oozeQ; g.oozeQ = 0; if (ooze(q)) return }
      let m = g.mx; const to = g.to
      if (!m && to) { if (to.lane !== g.lane) { if (g.oozeCd <= 0 && !ooze(floors().indexOf(to.lane) > floors().indexOf(g.lane) ? 1 : -1)) g.to = null } else if (Math.abs(to.x - g.x) < 5) g.to = null; else m = Math.sign(to.x - g.x) }
      g.vx += (m * SPEED * mod('gloopSpeed') - g.vx) * Math.min(1, dt * 14); if (m) g.dir = m
      const x = g.x + g.vx * dt; g.x = C(x, minX(g.lane), g.lane === 2 ? 628 : 486); g.walk += Math.abs(g.vx) * dt; if (g.walk > 60) S.tutDone.walk = true
      if (g.lane < 3 && g.x < 486 && Math.abs(g.vx) > 40 && flag('sticktrail')) { const l = S.trail.at(-1); if (!l || l.lane !== g.lane || Math.abs(l.x - g.x) > 20) S.trail.push({ x: g.x, y: g.y, lane: g.lane, t: 3 }) }
      if (g.lane < 2 && g.x >= 485 && !g.ooze) { g.ooze = { t: 0, x0: g.x, x1: 506, y0: g.y, y1: 296, lane: 2 }; H.emit('ooze', { x: g.x, y: g.y, d: 1 }) } // over de rand: naar de schatzaal
    }
    g.home = g.lane === 2 && g.x > 496; g.boost = -1
    if (!g.ooze && g.x < 486) { const c = Math.round((g.x - H.COLS[0]) / SLOT_W), k = g.lane * 5 + c; if (c >= 0 && c < 5 && Math.abs(g.x - H.COLS[c]) < 32 && S.traps[k]) g.boost = k }
  }
  // helden met een wapen halen uit naar Gloop: eerst een waarschuwing, dan de klap
  const inReach = (h, d) => { const g = S.gloop; return !g.ooze && g.y === (h.seg === 'lane' ? H.LANES[h.lane] : 296) && Math.abs(h.y - g.y) < 6 && Math.abs(g.x - h.x) < d }
  // eigen aanval per soort: vanaf welke nacht, afstand, waarschuwing, wachttijd. Er mikt er altijd maar een tegelijk.
  const ATK = {
    ranger: { kind: 'arrow', from: 7, min: 70, max: 290, wind: 1, cd: 9, vx: 250, hats: 1, stun: .5, push: 90 }, mage: { kind: 'ball', from: 10, min: 60, max: 230, wind: .9, cd: 8, vx: 125, hats: 2, stun: .8, push: 150 },
    barbarian: { kind: 'charge', from: 16, min: 44, max: 190, wind: .9, cd: 8, hats: 2, stun: 1, push: 260 }, ninja: { kind: 'dagger', from: 1, min: 0, max: 26, wind: .4, cd: 4.5, hats: 1, stun: .45, push: 60 }
  }
  function fight(h, dt) {
    const g = S.gloop; h.sword = Math.max(0, (h.sword || 0) - dt)
    if (h.st.stun > 0 || h.st.freeze > 0 || h.st.fly > 0) { h.wind = 0; return }
    if (h.wind > 0) { h.wind -= dt; if (h.wind <= 0) strike(h); return }
    if (h.loot || h.sword > 0 || h.charge > 0 || PACIFIST.test(h.type) || g.inv > 0 || g.stun > 0 || !(h.seg === 'lane' || h.seg === 'hall') || h.state === 'steal' || S.night < 2) return
    const a = ATK[h.type], far = a && a.max > 40
    if (a && S.night >= a.from && (!far || aimT <= 0 && !isDark() && !(h.hop > 0) && (h.seg === 'lane' || a.kind !== 'charge')) && inReach(h, a.max) && Math.abs(g.x - h.x) >= a.min) { if (far) aimT = 4; return aim(h, a.kind, a.wind) }
    if (inReach(h, h.boss ? 46 : 30)) aim(h, 'swing', h.boss ? .8 : S.night < 4 ? .85 : .65)
  }
  function aim(h, atk, t) {
    h.atk = atk; h.face = Math.sign(S.gloop.x - h.x) || h.dir; h.wind = h.windMax = t; H.emit('heroWind', { h })
    if (!S.tutDone.dodge && !S.tutDone.skip && !S.tut?.freeze) { poked = false; setTut('dodge', -1, true); Object.assign(S.tut, { x: S.gloop.x, y: S.gloop.y }) }
  }
  function strike(h) {
    const g = S.gloop, a = ATK[h.type], k = h.atk; h.wind = 0; h.swing = H.t
    if (k === 'arrow' || k === 'ball') { h.sword = a.cd; shoot({ x: h.x + h.face * 10, vx: h.face * a.vx, lane: h.seg === 'lane' ? h.lane : 2, kind: k, hats: a.hats, stun: a.stun, push: a.push }, h); return }
    if (k === 'charge') { h.sword = a.cd; h.charge = 1; H.emit('heroCharge', { h }); return }
    const d = k === 'dagger'; h.sword = d ? a.cd : h.boss ? 2.6 : 3.4
    const hit = g.inv <= 0 && inReach(h, h.boss ? 58 : 42) && (g.x - h.x) * h.face > -10; H.emit('heroSwing', { h, hit }); if (hit) d ? hitGloop({ h, dir: h.face, hats: a.hats, stun: a.stun, push: a.push }) : smack(h)
  }
  function shoot(o, h = null) { // iets vliegt over de vloer naar Gloop; ook voor H.bossai
    const s = { kind: 'ball', lane: 2, vx: 120, hats: 1, stun: .6, push: 120, r: 11, t: 0, ...o }; s.y ??= H.LANES[s.lane] - 9; S.shots.push(s); H.emit('heroShot', { s, h }); return s
  }
  function shotsStep(dt) {
    aimT = Math.max(0, aimT - dt); if (!S.shots.length) return; const g = S.gloop
    for (const s of S.shots) {
      s.t += dt; s.x += s.vx * dt
      if (!g.ooze && g.inv <= 0 && g.lane === s.lane && Math.abs(g.x - s.x) < s.r + 6 && hitGloop({ dir: Math.sign(s.vx), hats: s.hats, stun: s.stun, push: s.push, by: s.kind })) { s.gone = true; H.emit('shotEnd', { s, hit: true }) }
      else if (s.x < 70 || s.x > (s.lane === 2 ? 632 : 486)) { s.gone = true; H.emit('shotEnd', { s, hit: false }) }
    }
    if (S.shots.some(s => s.gone)) S.shots = S.shots.filter(s => !s.gone)
  }
  function chargeStep(h, dt) { // stormloop: raakt hij niets, dan staat hij te duizelen
    if (h.seg !== 'lane' || h.st.stun > 0 || h.st.freeze > 0 || h.st.glue > 0 || h.st.fly > 0) { h.charge = 0; return false }
    h.charge -= dt; h.dir = h.face; h.walk += 190 * dt; const x = h.x + h.face * 190 * dt; h.x = C(x, 76, 482)
    if (S.gloop.inv <= 0 && inReach(h, 18) && hitGloop({ h, dir: h.face, hats: 2, stun: 1, push: 260 })) { h.charge = 0; return true }
    if (h.charge <= 0 || h.x !== x) { h.charge = 0; h.st.stun = Math.max(h.st.stun, 1.2); H.emit('heroDizzy', { h }) }
    return true
  }
  const smack = h => hitGloop({ h, dir: h.face, hats: h.boss ? 3 : 2, stun: h.boss ? 1.1 : .8 })
  function hitGloop({ h = null, dir = 1, hats = 2, stun = .8, push = 170, by = '' }) { // ook voor bazen en gevaren
    const g = S.gloop; if (S.phase !== 'night' || g.inv > 0 || g.ooze) return false
    if (hats > 0 && g.hats.length && !S.run.guard && flag('guard')) { S.run.guard = 1; hats = 0; H.emit('guard', { x: g.x, y: g.y }) }
    const n = Math.min(hats, g.hats.length); g.stun = stun; g.inv = 2.4; g.vx = dir * push; g.to = null; mood('shock'); S.run.smacks = (S.run.smacks || 0) + 1
    for (let i = 0; i < n; i++) S.drops.push({ id: g.hats.pop(), x: C(g.x + dir * (10 + i * 22), 76, 628), y: g.y - 30, fy: g.y, lane: g.lane, vy: -120 - i * 30, t: 0, lost: true })
    H.emit('gloopHit', { h, n, x: g.x, y: g.y, by }); return true
  }

  const target = (h, r) => { const g = S.gloop, fy = h.seg === 'lane' ? H.LANES[h.lane] : h.y; return alive(h) && h.seg !== 'ground' && h.seg !== 'shaft' && Math.abs(fy - g.y) < 22 && Math.abs(h.x - g.x) <= r }
  function bite() {
    const g = S.gloop; if (!free() || g.biteCd > 0) return false
    const reach = 60 * mod('biteReach'), len = S.heroes.length, maxN = g.level >= 4 ? 3 : 2, ahead = (h, d) => (h.x - g.x) * d > -12
    if (!S.heroes.some(h => target(h, reach) && ahead(h, g.dir)) && S.heroes.some(h => target(h, reach) && ahead(h, -g.dir))) g.dir = -g.dir
    let n = 0; calls++; const d = biteDmg()
    for (; n < maxN;) { // wie buit draagt eerst, dan wie het dichtst bij is
      let h = null, bs = 1e9; for (let i = 0; i < len; i++) { const o = S.heroes[i]; if (o.bitten === calls || !target(o, reach) || !ahead(o, g.dir)) continue; const q = Math.abs(o.x - g.x) - (o.loot ? 200 : 0); if (q < bs) { bs = q; h = o } }
      if (!h) break
      h.bitten = calls; n++; let p = n > 1 ? d * .6 : d; const p0 = p; if (h.st.stun > 0 || h.st.freeze > 0 || h.st.glue > 0) { combo('stuck', h); p *= 1 + .35 * soft(comboPow('stuck')) } hurt(h, p, 'bite', p > p0); h.wind = 0 }
    g.biteMax = Math.max(K.biteMin, K.biteCd * mod('biteCd')); g.biteCd = n ? g.biteMax : Math.min(.7, g.biteMax); if (!n) g.biteMax = g.biteCd
    mood('bite'); S.stats.bites++; S.run.bites++; H.emit('bite', { hit: n > 0 }); if (n) { S.tutDone.bite = true; if (++S.run.biteHits % 3 === 0 && flag('freebite')) g.biteCd = 0 }
    if (n) { if (++buffet >= 5) { buffet = 0; combo('buffet', null, g.x, g.y - 40); g.biteCd = Math.min(g.biteCd, .5) } } else buffet = 0
    tut(); return n > 0
  }
  function spit(x, y) {
    const g = S.gloop; if (!free() || g.spitCd > 0 || !Number.isFinite(x + y)) return false
    g.spitMax = g.spitCd = 10 * mod('spitCd'); 
    g.dir = x < g.x ? -1 : 1; shot = g.shot = { x0: g.x + 14 * g.dir, y0: g.y - 20, x, y, t: 0, dur: .22 }
    mood('spit'); H.emit('spit', { x, y }); return true
  }
  function spitLand() {
    const { x, y } = shot; shot = S.gloop.shot = null; let n = 0; const len = S.heroes.length
    for (let i = 0; i < len; i++) { const h = S.heroes[i]; if (!alive(h) || Math.abs(h.x - x) > 34 || Math.abs(h.y - 10 - y) > 30) continue; n++; let d = biteDmg() * .45; if (!h.boss && flag('spitsticky')) h.st.glue = Math.max(h.st.glue, 1.5); if (h.st.burn > 0) { combo('flambe', h); d += 5 * hpScale(S.night) * comboPow('flambe') } h.st.stun = Math.max(h.st.stun, h.boss ? .9 : 1.9); h.st.sticky = Math.max(h.st.sticky, 3); hurt(h, d, 'spit') }
    H.emit('spitHit', { x, y, n })
  }
  function slam() { // dreun: iedereen op deze vloer dichtbij vliegt van Gloop weg, en loopt daarna weer door je vallen
    const g = S.gloop; if (!free() || g.slamCd > 0) return false
    g.slamMax = g.slamCd = 18 * mod('slamCd'); mood('slam'); H.emit('slam', {}); H.shake(6); let n = 0; const len = S.heroes.length
    for (let i = 0; i < len; i++) {
      const h = S.heroes[i]; if (!target(h, 105 * mod('slamRange'))) continue; n++; h.wind = 0
      hurt(h, biteDmg() * .8, 'slam'); if (!alive(h)) continue
      h.st.stun = Math.max(h.st.stun, h.boss ? .5 : 1.1); if (h.seg === 'lane' && !h.boss) { const d = Math.sign(h.x - g.x) || -1; h.x = C(h.x + d * 62, 76, 480); h.last = h.skip = -1 }
    }
    if (flag('slamreload')) for (const t of S.traps) if (t && t.slot / 5 >= 0 && Math.floor(t.slot / 5) === g.lane) t.cd = 0
    if (n >= 3) combo('grandslam', null, g.x, g.y - 50); return true
  }

  // ---------- gevaren per hoofdstuk ----------
  // S.hazard = alleen wat nu te zien is; S.hazCtl = de knop erbij {kind, ready, cd, cdMax, lane, click, text}
  const HZ = { spore: ['Klik op een rijpe paddenstoel: slaapgas.', 'Click a ripe mushroom: sleeping gas.'], ice: ['IJs: sneller lopen, harder vallen.', 'Ice: faster walking, harder falls.'], lava: ['Klik: lavagolf door de gang van de hendel.', 'Click: lava wave through the lever tunnel.'], moon: ['De maan wisselt twee gangen om.', 'The moon swaps two tunnels.'] }
  function setHazard() {
    const k = { fungal: 'spore', frost: 'ice', forge: 'lava', moon: 'moon' }[H.biome()]; S.hazard = null; hazT = k === 'moon' ? 12 : 6; jamT = 11
    S.hazCtl = k ? { kind: k, click: k === 'spore' || k === 'lava', ready: false, cd: hazT, cdMax: k === 'spore' ? 15 : k === 'lava' ? 26 : 17, lane: 0, text: T(...HZ[k]) } : null
  }
  function hazardStep(dt) {
    if (S.info.twist?.id === 'jam' && (jamT -= dt) <= 0) { jamT = 11; S.route = (S.route + 1) % S.lanesOpen; H.emit('route', { lane: S.route, auto: true }) }
    const c = S.hazCtl; if (!c) return
    const z = S.hazard; if (z) z.t += dt
    if (c.kind === 'ice') return
    if (!c.ready) hazT = Math.max(0, hazT - dt); c.cd = hazT
    if (c.kind === 'spore' && !c.ready && hazT <= 0) { c.ready = true; c.lane = Math.floor(R() * S.lanesOpen); const slot = c.lane * 5 + 1 + Math.floor(R() * 4); S.hazard = { kind: 'spore', slot, lane: c.lane, t: 0, warn: false }; H.emit('hazard', { kind: 'spore', phase: 'ready', slot, lane: c.lane, warn: 1 }) }
    if (c.kind === 'lava') {
      if (!c.ready && hazT <= 0) c.ready = true
      if (z?.warn && z.t >= 1) {
        z.warn = false; z.t = 0; for (const h of S.heroes) h.lava = false; H.emit('hazard', { kind: 'lava', phase: 'hit', lane: z.lane })
        for (const tr of S.traps) if (tr && Math.floor(tr.slot / 5) === z.lane && tr.type !== 'fire') { tr.cd = tr.cdMax = Math.max(tr.cd, 3) }
      } else if (z && !z.warn) {
        const x1 = 68 + z.t * 210, len = S.heroes.length
        for (let i = 0; i < len; i++) { const h = S.heroes[i]; if (h.lava || !alive(h) || h.seg !== 'lane' || h.lane !== z.lane || h.x > x1 || h.x < x1 - 60 || h.type === 'baronember') continue; h.lava = true; S.run.lava++; hurt(h, 13 * hpScale(S.night), 'lava'); if (alive(h)) { h.st.burn = 2.5; h.burnDps = Math.max(h.burnDps, 2 * hpScale(S.night)) } }
        if (z.t > 2.7) S.hazard = null
      }
    }
    if (c.kind === 'moon') {
      if (!z && hazT <= 3) { const a = Math.floor(R() * 3), b = (a + 1 + Math.floor(R() * 2)) % 3; S.hazard = { kind: 'moon', lane: a, lane2: b, t: 0, warn: true }; H.emit('hazard', { kind: 'moon', phase: 'warn', lane: a, lane2: b, warn: 1 }) }
      else if (z?.warn && hazT <= 0) {
        z.warn = false; z.t = 0; hazT = 17; H.emit('hazard', { kind: 'moon', phase: 'hit', lane: z.lane, lane2: z.lane2 })
        for (const h of S.heroes) if (alive(h) && onFloor(h)) { const l = h.lane === z.lane ? z.lane2 : h.lane === z.lane2 ? z.lane : -1; if (l >= 0) { h.lane = l; h.y = H.LANES[l]; h.skip = h.last = -1 } }
      } else if (z && !z.warn && z.t > .8) S.hazard = null
    }
  }
  function useHazard(lane) { // klik op de paddenstoel of de lavaknop
    const c = S.hazCtl; if (!c?.click || S.phase !== 'night' || !c.ready) return false
    c.ready = false; hazT = c.cd = c.cdMax
    if (c.kind === 'spore') {
      const z = S.hazard, p = H.slotPos(z.slot); S.hazard = null; H.emit('hazard', { kind: 'spore', phase: 'hit', slot: z.slot, lane: z.lane })
      for (const h of S.heroes) if (alive(h) && h.seg === 'lane' && h.lane === z.lane && Math.abs(h.x - p.x) < 64) { h.st.stun = Math.max(h.st.stun, h.boss ? 1.2 : 2.6); h.st.brittle = Math.max(h.st.brittle, 3) }
      return true
    }
    c.lane = lane >= 0 && lane < S.lanesOpen ? lane : S.route; S.hazard = { kind: 'lava', lane: c.lane, t: 0, warn: true }; H.emit('hazard', { kind: 'lava', phase: 'warn', lane: c.lane, warn: 1 }); return true
  }

  // ---------- verloop van de nacht ----------
  function startNight() {
    if (S.phase !== 'prep') return false
    limits()
    if (S.tut?.must) { H.emit('ui', { name: 'nope' }); return false }
    save(); R = H.rng(S.seed ^ S.night * 131 + S.tries * 17); S.phase = 'night'; S.t = 0; groupGap = .3; autoCd = aimT = buffet = hintGap = 0; S.run = freshRun(); killT.fill(-99); setHazard()
    for (const t of S.traps) if (t) { t.cd = 0; t.fresh = false; t.fired = -9; t.hits0 = t.hits || 0 }
    H.emit('nightStart', { night: S.night }); tut(); return true
  }
  function goalHave() { const g = S.goal, r = S.run; return g.id === 'time' ? Math.floor(S.t) : g.id === 'nosteal' ? (r.steals ? 0 : 1) : g.id === 'lava' ? r.lava : g.id === 'combos' ? r.comboN : r.combos[g.id] || 0 }
  function goalStep() { const g = S.goal; g.have = goalHave(); g.done = g.id === 'time' ? S.phase !== 'night' && S.t <= g.n : g.id === 'nosteal' ? !S.run.steals && S.phase !== 'night' : g.have >= g.n; g.failed = g.id === 'time' ? S.t > g.n : g.id === 'nosteal' ? S.run.steals > 0 : false }
  function finish(win) {
    if (S.phase !== 'night') return
    S.hazard = S.hazCtl = null; shot = S.gloop.shot = null; S.tut = null; S.shots.length = S.trail.length = 0
    for (const t of S.traps) if (t) { t.still = (t.still || 0) + 1; t.last = Math.max(0, (t.hits || 0) - (t.hits0 || 0)) }
    for (const d of S.drops.splice(0)) if (d.lost) { S.gloop.hats.push(d.id); if (S.gloop.hats.length > 14) S.gloop.hats.shift() } else getHat(d.id, d.x, d.y - 8); goHome()
    if (!win) {
      S.phase = 'over'; S.tries++; S.stats.fails++; goalStep(); const comfort = Math.round((18 + 4 * S.night) * Math.min(1.8, 1 + .2 * S.tries)); S.gold += comfort
      S.result = { win: false, stars: 0, comfort, kills: S.run.kills, gold: S.run.gold, t: S.t }; mood('sad'); save(); H.emit('nightEnd', { win: false, stars: 0 }); H.emit('over', {}); return
    }
    S.phase = S.night === 30 ? 'win' : 'reward'; goalStep()
    const stars = 1 + (S.run.heartsLost ? 0 : 1) + (S.goal.done ? 1 : 0), i = S.night - 1; S.stars[i] = Math.max(S.stars[i] || 0, stars); S.tries = 0; S.boost = {}
    const bonus = Math.round((16 + S.night) * goldMul()) + (stars - 1) * 6 + (S.hoard2 ? S.hoard2.left * 14 : 0), interest = Math.min(40, Math.floor(S.gold * mod('interest', 0))); S.gold += bonus + interest
    const ids = H.meta?.rollRelics?.(3); S.offer = ids?.length ? { relics: ids.slice(0, 3).map(r => r.id || r) } : null
    S.result = { win: true, stars, bonus, interest, kills: S.run.kills, gold: S.run.gold, t: S.t, noHeart: !S.run.heartsLost, goal: S.goal.done }; mood('happy'); secret()
    H.emit('nightEnd', { win: true, stars }); if (S.phase === 'win') H.emit('win', {}); save()
  }
  function retry() { if (S.phase !== 'over') return false; setNight(false); return true }
  function nextNight() {
    if (S.phase !== 'reward' && S.phase !== 'win') return false
    S.night++; setNight(true); return true
  }
  function pickRelic(id) { if (!S.offer?.relics.includes(id)) return false; S.relics.push(id); S.offer = null; H.emit('relicPick', { id }); save(); return true }

  // winkel tussen de nachten: iets te doen met goud als alles al staat
  const SHOP = {
    whet: [['Slijpsteen', 'Whetstone'], ['Komende nacht 20% meer schade van vallen. Kan drie keer.', 'Next night: 20% more trap damage. Up to three times.'], n => 45 + 11 * n],
    heart: [['Pleister', 'Plaster'], ['Komende nacht een extra hart.', 'Next night: one extra heart.'], n => 50 + 12 * n],
    amnesia: [['Vergeetthee', 'Forgetting Tea'], ['Alle ontsnapte helden vergeten waar je vallen staan.', 'All escaped heroes forget where your traps are.'], n => 25 + 6 * n],
    reroll: [['Andere relikwieën', 'Other Relics'], ['Haal drie nieuwe uit de kast.', 'Fetch three new ones from the cupboard.'], n => 20 + 5 * n]
  }
  const shop = () => Object.keys(SHOP).map(id => { const [nm, ds, c] = SHOP[id], used = S.boost[id] || 0, cost = Math.round(c(S.night) * mod('price') * (1 + used)); return { id, name: T(...nm), desc: T(...ds), cost, used, ok: ['reward', 'prep'].includes(S.phase) && S.gold >= cost && (id === 'reroll' ? !!S.offer : id === 'amnesia' ? S.nemeses.some(n => n.memory.length) || queue.some(e => e.memory.length) : used < (id === 'whet' ? 3 : 1)) } })
  function buy(id) {
    const it = shop().find(x => x.id === id); if (!it?.ok) return false
    S.gold -= it.cost
    if (id === 'reroll') { const ids = H.meta?.rollRelics?.(3); if (ids?.length) S.offer = { relics: ids.map(r => r.id || r) }; S.boost.reroll = it.used + 1 } else if (id === 'amnesia') { for (const n of S.nemeses) { n.memory = []; n.memT = {} } for (const e of queue) { e.memory.length = 0; e.memT = {} } } else S.boost[id] = it.used + 1
    if (S.phase === 'prep') limits(); H.emit('buy', { id }); save(); return true
  }

  function step(dt) {
    S.t += dt; S.stats.playT += dt; heroMul = mod('heroSpeed') * (S.t > 100 ? Math.min(2, 1 + (S.t - 100) * .015) : 1) // na 100 s wordt het bijna licht: iedereen krijgt haast
    const g = S.gloop, list = S.heroes
    g.biteCd = Math.max(0, g.biteCd - dt); g.spitCd = Math.max(0, g.spitCd - dt); g.slamCd = Math.max(0, g.slamCd - dt); autoCd -= dt
    if (S.combo.t > 0 && (S.combo.t -= dt) <= 0) S.combo.n = 0
    if (queue.length) {
      let n = 0; for (const h of list) if (alive(h)) n++
      groupGap -= dt; if (!n && groupGap > 2) groupGap = 2
      if (groupGap <= 0 && n < MAX_ALIVE) { spawn(queue.shift()); S.queueLeft = queue.length; groupGap = queue.length ? queue[0].gap : 0 }
    }
    if (shot && (shot.t += dt) >= shot.dur) spitLand()
    hazardStep(dt); gloopStep(dt); dropsStep(dt); shotsStep(dt)
    for (let i = 0; i < list.length && S.phase === 'night'; i++) heroStep(list[i], dt)
    if (S.phase !== 'night') return
    trapsStep(dt)
    let j = 0; for (let i = 0; i < list.length; i++) if (!list[i].gone) list[j++] = list[i]; list.length = j
    goalStep()
    if (!queue.length && !j && !shot) finish(true); else if (S.night < 3 || S.tut || hintsLeft()) tut()
  }
  function update(dt) {
    const g = S.gloop; g.moodT += dt; if (S.phase === 'prep') limits()
    if (g.mood !== 'idle' && g.moodT > (g.mood === 'happy' || g.mood === 'sad' ? 2 : .7) && S.phase === 'night') mood('idle')
    if (S.phase === 'over') { for (const h of S.heroes) if (!alive(h)) h.dieT += dt; return }
    if (S.phase === 'night' && S.tut?.id === 'dodge') { S.tut.t += dt; if (S.tut.t > 2.6 || S.tut.t > .5 && poked) { S.tutDone.dodge = true; hintGap = S.t + 2; S.tut = null; for (const h of S.heroes) if (h.wind > 0) h.wind = Math.max(h.wind, .55) } }
    if (S.phase !== 'night' || S.tut?.freeze) return
    step(dt)
  }

  // ---------- opslaan ----------
  const KEEP = ['night', 'gold', 'route', 'traps', 'relics', 'owned', 'unlocked', 'nemeses', 'stats', 'stars', 'tutDone', 'tries', 'seed', 'nemSeq', 'startPaid', 'hatN', 'boost', 'offer', 'result', 'phase', 'story']
  const store = { get(k) { try { return localStorage.getItem(k) } catch { return null } }, set(k, v) { try { localStorage.setItem(k, v); return true } catch { return false } } }
  function save() {
    if (!S || S.phase === 'title' || S.phase === 'night' || S.phase === 'intro') return false
    const o = {}; for (const k of KEEP) o[k] = S[k]
    o.hats = S.gloop.hats; o.level = S.gloop.level
    let meta = null; try { meta = H.meta?.serialize?.() ?? null } catch (e) { console.error('meta', e) }
    const s = JSON.stringify({ v: VERSION, at: Date.now(), S: o, meta })
    const old = store.get(KEY); if (old && parse(old)) store.set(KEY + '-b', old)
    return store.set(KEY, s)
  }
  const num = (v, d, a = 0, b = 1e9) => Number.isFinite(v) ? C(v, a, b) : d
  function parse(raw) {
    try { const o = JSON.parse(raw); return o && o.v >= 1 && o.v <= VERSION && o.S && Number.isInteger(o.S.night) && o.S.night >= 1 && Array.isArray(o.S.traps) ? o : null } catch { return null }
  }
  const read = () => parse(store.get(KEY)) || parse(store.get(KEY + '-b'))
  const hasSave = () => !!read()
  const plain = o => o && typeof o === 'object' && !Array.isArray(o) ? o : {}
  const counts = o => { const r = {}; for (const [k, v] of Object.entries(plain(o))) if (Number.isFinite(v)) r[k] = v; return r }
  function load() {
    const raw = store.get(KEY), o = read(); if (raw && !parse(raw)) store.set(KEY + '-kapot', raw)
    if (!o) return false
    const s = o.S, n = fresh()
    n.night = num(s.night, 1, 1, 9999); n.gold = Math.round(num(s.gold, 45)); n.tries = num(s.tries, 0, 0, 99); n.seed = num(s.seed, n.seed, 1); n.nemSeq = num(s.nemSeq, 1, 1); n.startPaid = num(s.startPaid, 0); n.hatN = num(s.hatN, 0); n.boost = counts(s.boost)
    n.traps = Array.from({ length: 15 }, (_, i) => { const t = s.traps[i]; return t && TR[t.type] ? { slot: i, type: t.type, lvl: Math.round(num(t.lvl, 1, 1, 3)), cd: 0, cdMax: TR[t.type].cd[0], fired: -9, spin: 0, paid: num(t.paid, TR[t.type].cost), fresh: false, hits: num(t.hits, 0), still: num(t.still, 0), last: num(t.last, 0) } : null })
    if (Array.isArray(s.unlocked)) n.unlocked = [...new Set(['spikes', ...s.unlocked.filter(x => TR[x])])]
    for (let i = 0; i < Math.min(30, n.night); i++) for (const u of NI[i].un || []) if (!n.unlocked.includes(u)) n.unlocked.push(u)
    if (Array.isArray(s.relics)) n.relics = s.relics.filter(x => typeof x === 'string'); n.owned = counts(s.owned)
    if (Array.isArray(s.stars)) s.stars.forEach((v, i) => { n.stars[i] = num(v, 0, 0, 3) })
    if (Array.isArray(s.nemeses)) n.nemeses = s.nemeses.filter(x => x && HE[x.type] && !HE[x.type].boss && Array.isArray(x.memory)).map(x => ({ id: num(x.id, 0), type: x.type, name: String(x.name), title: String(x.title), hat: H.HATS.includes(x.hat) ? x.hat : 'h_' + x.type, visits: num(x.visits, 1, 1, 5), memory: x.memory.filter(q => q >= 0 && q < 15), memT: plain(x.memT), back: num(x.back, n.night), ...(typeof x.cast === 'string' ? { cast: x.cast } : {}) }))
    const st = plain(s.stats); for (const k in n.stats) if (typeof n.stats[k] === 'number') n.stats[k] = num(st[k], n.stats[k]); else n.stats[k] = counts(st[k])
    n.tutDone = plain(s.tutDone); const sy = plain(s.story); n.story = { village: plain(sy.village), seen: plain(sy.seen), choices: plain(sy.choices), flags: plain(sy.flags) }; if (Array.isArray(s.hats)) n.gloop.hats = s.hats.filter(x => H.HATS.includes(x)).slice(-14); n.gloop.level = num(s.level, 1, 1, 5)
    H.S = S = n; restoreMeta(o); const r0 = ['reward', 'win'].includes(s.phase), offer = s.offer; setNight(false)
    if (r0) { S.phase = s.phase; S.tut = null; S.hazard = S.hazCtl = null; S.offer = Array.isArray(offer?.relics) ? { relics: offer.relics } : null; S.result = s.result || null; S.waveTotal = S.queueLeft = 0; S.preview = []; save() }
    return true
  }
  function restoreMeta(o) { if (o?.meta) try { H.meta?.restore?.(o.meta) } catch (e) { console.error('meta', e) } }
  function newGame({ intro = false } = {}) { // intro: eerst spelen in het dorp (H.intro), die roept endIntro aan
    H.S = S = fresh(); uid = 1; if (H.meta?.daily?.seed) S.seed = H.meta.daily.seed // hoeden en vaardigheden (H.meta) blijven
    if (intro && H.intro) { S.phase = 'intro'; H.intro.start(); return true }
    setNight(true); return true
  }
  function endIntro(village = {}) { if (S.phase !== 'intro') return false; S.story.village = village; for (const id of village.hats || []) if (H.HATS.includes(id)) getHat(id, S.gloop.x, S.gloop.y - 40); S.phase = 'title'; setNight(true); H.emit('introEnd', { village }); return true }
  function skipTut() { S.tutDone.skip = true; S.tut = null; save() }

  function info(type) {
    if (TR[type]) {
      const d = TR[type], good = [], bad = []; for (const k in HE) { if (HE[k].weak.includes(type)) good.push(k); if (HE[k].strong.includes(type)) bad.push(k) }
      return { name: T(...d.nm), desc: T(...d.ds), weak: [], strong: [], good, bad, cost: cost(type), dmg: d.dmg, cd: d.cd }
    }
    const h = HE[type]; if (h) return { name: T(...h.nm), desc: T(...h.ds), weak: h.weak.slice(), strong: h.strong.slice(), hp: h.hp, speed: h.sp, gold: h.gold, boss: !!h.boss }
    if (CO[type]) return { name: T(...CO[type]), desc: T(...COMBO_HOW[type]), weak: [], strong: [] }
    return { name: String(type), desc: '', weak: [], strong: [] }
  }
  function init() {
    H.S = S = fresh(); S.info = nightInfo(1); S.goal = { ...S.info.goal, have: 0, done: false }
    restoreMeta(read()) // hoeden en vaardigheden zijn er ook als je een nieuw spel begint
    for (const e of ['skill', 'quest', 'achieve']) H.on(e, () => { if (S.phase !== 'night') save() })
  }
  H.sim = { init, update, hasSave, newGame, endIntro, load, save, startNight, steer, ooze, goTo, retry, nextNight, place, upgrade, sell, move, cost, upCost, sellValue, canPlace, setRoute, bite, spit, slam, pickRelic, info, nightInfo, useHazard, skipTut, shop, buy, comboList: () => Object.keys(CO), get biteDmg() { return biteDmg() },
    _test: { K, DIFF, spawn: (type, o = {}) => { const e = Object.assign(entry(type, () => .5), o); if (e.memory.length && !o.memT) for (const s of e.memory) e.memT[s] = S.traps[s]?.type; return spawn(e, o.x, o.lane === undefined ? undefined : 'lane', o.lane) }, clearQueue: () => { queue.length = 0; S.queueLeft = 0 }, setNight: n => { S.night = n; setNight(true) }, finish, queue: () => queue } }
})()
