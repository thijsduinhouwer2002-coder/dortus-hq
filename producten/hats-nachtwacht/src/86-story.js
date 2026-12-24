'use strict'
// Het verhaal tussen en tijdens de nachten: hoofdstukkaarten, gesprekken, keuzes na bazen, uitroepen, twee eindes. Alle teksten zijn concept.
// Bewaard in S.story: seen {id:1}, choices {pip,mage,queen,ember,end}, flags {on, pip_jail, ...}. Zie onderaan H.story.
;(() => {
  const T = (a, b) => H.T(a, b), P2 = p => Array.isArray(p) ? T(p[0], p[1]) : p, C = H.clamp, S = () => H.S, sfx = (n, o) => H.audio?.sfx?.(n, o)
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c])
  const safe = (f, d) => { try { return f() ?? d } catch (e) { console.error('story', e); return d } }
  const fl = n => !!S()?.story?.flags?.[n], pick = (a, k) => a[((k % a.length) + a.length) % a.length]

  // ---------- wie praat ----------
  const WHO = {
    pip: ['kingpip', 'h_kingpip', ['Koning Pip', 'King Pip']], mage: ['archmage', 'h_archmage', ['De Aartsmagiër', 'The Archmage']], queen: ['frostqueen', 'h_frostqueen', ['De IJskoningin', 'The Frost Queen']],
    ember: ['baronember', 'h_baronember', ['Baron Ember', 'Baron Ember']], maker: ['hatmaker', 'h_hatmaker', ['De Hoedenmaker', 'The Hatmaker']],
    neef: ['peasant', 'h_peasant', ['Neef Pim', 'Cousin Pim']], bard: ['bard', 'h_bard', ['Luit Lau', 'Lute Lou']], ghost: ['ghost', 'h_ghost', ['Wijlen Willem', 'Late William']], ozo: ['mage', 'h_mage', ['Ozo de Bijna Wijze', 'Ozo the Nearly Wise']],
    dwarf: ['dwarf', 'h_dwarf', ['Hamer Hilde', 'Hammer Hilda']], karin: ['barbarian', null, ['Kalme Karin', 'Calm Karen']], fles: ['alchemist', 'h_alchemist', ['Doctor Dop', 'Doctor Cork']], gerda: ['tourist', 'h_tourist', ['Gerda uit Assen', 'Gerda from Leeds']],
    klank: ['knight', 'h_knight2', ['Vrouwe Klank', 'Dame Clank']], ninja: ['ninja', 'h_ninja', ['Wie?', 'Who?']], gloop: ['gloop', null, ['Gloop', 'Gloop']]
  }
  for (const c of H.CAST || []) WHO[c.id] = [c.type, c.hat, c.name]
  const G = (mood = 'idle', nl = 'Blub.', en = nl) => ['gloop', nl, en, mood]

  // ---------- hoofdstukken ----------
  const CHAP = {
    1: ['De Crypte', 'The Crypt', 'Het dorp wil zijn hoeden terug.', 'The village wants its hats back.', 'pip'],
    2: ['Het Zwammenbos', 'Fungal Hollow', 'Pip huurt een tovenaar. Met jouw goud.', 'Pip hires a wizard. With your gold.', 'mage'],
    3: ['De IJsgrot', 'Frost Cave', 'Iemand mist een kroon en is niet blij.', 'Someone is missing a crown. She is not pleased.', 'queen'],
    4: ['De Smidse', 'The Forge', 'Een feest kost geld. De rekening komt.', 'Parties cost money. Here comes the bill.', 'ember'],
    5: ['De Maantoren', 'Moon Tower', 'Hij maakte elke hoed. Ook die ene.', 'He made every hat. Even that one.', 'maker']
  }

  // ---------- dertig gesprekken: c = wat er gebeurd is ----------
  const NIGHT = {
    1: c => [c.pie ? ['truus', 'Dat was mijn taart. Vier uur in de oven.', 'That was my pie. Four hours in the oven.'] : ['truus', 'Hij liet mijn taart staan. Nu ben ik pas boos.', 'He left my pie untouched. Now I am really angry.'],
      c.t.harm ? ['harm', 'Mijn kool had een naam. Gerrit.', 'My cabbage had a name. Gerald.'] : ['harm', 'Mij liet hij met rust. Ben ik niet goed genoeg?', 'He left me alone. Am I not good enough?'],
      ['pip', 'Iemand moet mijn hoed halen. Iemand anders dan ik.', 'Someone must fetch my hat. Someone who is not me.'], G('idle', 'Blub?')],
    2: c => [c.t.mira ? ['mira', 'Je nam mijn hoed. Ik neem alles. Zo werkt dat.', 'You took my hat. I take everything. Fair is fair.'] : ['mira', 'Er is een tweede deur. Je weet het niet van mij.', 'There is a second door. You did not hear it from me.'], G(), ['mira', 'Dat is dan drie munten.', 'That will be three coins.']],
    3: () => [['neef', 'Pim gaf me een kaart. Er staan kruisjes op.', 'Pim gave me a map. It has little crosses on it.'], ['truus', 'Dat zijn vallen, jongen.', 'Those are traps, dear.'], ['neef', 'O. Ik dacht kusjes.', 'Oh. I thought they were kisses.']],
    4: c => [c.t.ben ? ['ben', 'Er zit een deuk in mijn helm. Hij is slijmvormig.', 'There is a dent in my helmet. It is slime shaped.'] : ['ben', 'Ik draag blik. Mij gebeurt niets.', 'I wear tin. Nothing can happen to me.'], ['ben', 'Stond dat monster eigenlijk niet op de gastenlijst?', 'Was that monster not on the guest list, actually?'], ['pip', 'Niet zo hard, Ben.', 'Not so loud, Ben.']],
    5: () => [['bard', 'Ik schreef een lied over jou. Het heet Blub.', 'I wrote a song about you. It is called Blub.'], G('happy', 'Blub!'), ['bard', 'Ja! Precies zo gaat het refrein.', 'Yes! That is exactly how the chorus goes.']],
    6: () => [['pip', 'Ik kom zelf. Mijn hoofd is koud.', 'I am coming myself. My head is cold.'], G(), ['pip', 'Bood hij nou zijn excuses aan?', 'Did he just apologise?'], ['ben', 'Nee, majesteit. Burgemeester. Meneer Pip.', 'No, your majesty. Mayor. Mister Pip.']],
    7: c => [c.ch.pip === 'jail' ? ['pip', 'Tovenaar! Haal mij uit deze kooi. En de hoeden!', 'Wizard! Get me out of this cage. And the hats!'] : ['pip', 'Dit is geen wraak. Dit is beleid. Met een tovenaar.', 'This is not revenge. This is policy. With a wizard.'], ['mage', 'Ik haal alle hoeden terug. Naar mijn huis.', 'I will bring all the hats home. My home.'], G('shock', 'Blub?')],
    8: () => [['ghost', 'Wij huurden hier vroeger. Toen was er geen slijm.', 'We used to rent here. There was no slime back then.'], G(), ['ghost', 'Goed. Alleen in de badkamer.', 'Fine. Only in the bathroom.']],
    9: c => [c.t.bas ? ['bas', 'Ik vergeef je alles, monster. Behalve mijn hoed.', 'I forgive you everything, monster. Except my hat.'] : ['bas', 'Ik breng alleen pleisters. En ik neem hoeden mee.', 'I only bring plasters. And I take hats.'],
      ...c.ch.pip === 'jail' ? [['pip', 'Bas! Heb je een vijl bij je?', 'Bas! Did you bring a file?'], ['bas', 'Ik heb een pleister.', 'I have a plaster.']] : [['mira', 'Er is nu ook een derde gang. Graag gedaan.', 'There is a third tunnel now. You are welcome.']]],
    10: () => [['ozo', 'Dit is mijn examen. Vuur en vorst ken ik.', 'This is my exam. I studied fire and frost.'], G(), ['ozo', 'Prikkers? Dat hoofdstuk heb ik overgeslagen.', 'Spikes? I skipped that chapter.']],
    11: () => [['harm', 'Alles moet weg! Vooral dat monster.', 'Everything must go! The monster first.'], ['truus', 'Ik kwam voor de korting.', 'I came for the discount.'], G('shock', 'Blub?')],
    12: c => [['mage', 'Ik spaar hoeden. Vierhonderd. Het is geen probleem.', 'I collect hats. Four hundred. It is not a problem.'], G(), ['mage', 'Hij begrijpt mij. Of hij heeft honger.', 'He understands me. Or he is hungry.'], ...c.ch.pip === 'jail' ? [['pip', 'Hoor ik daar mijn redder?', 'Is that my rescuer I hear?']] : []],
    13: () => [['queen', 'Mijn mooiste hoed is weg. Jij bent de dief.', 'My best hat is gone. You are the thief.'], G('shock', 'Blub?'), ['queen', 'De burgemeester zei het. Hij keek heel eerlijk.', 'The mayor told me. He had a very honest face.']],
    14: () => [['dwarf', 'Wie hing deze vallen op? Dit is geen vakwerk.', 'Who put up these traps? This is not proper work.'], G(), ['dwarf', 'Blub is geen maat.', 'Blub is not a measurement.']],
    15: c => [['mira', 'Je hendel klemt. Ik deed er olie in. Of lijm.', 'Your lever sticks. I put oil in it. Or glue.'], c.ch.mage === 'hire' ? ['mage', 'Ik heb hem alleen even toegesproken.', 'I only gave it a talking to.'] : ['mage', 'Dat was ik. Ik verveel me in deze kist.', 'That was me. I am bored in this crate.'], G('sad')],
    16: () => [['karin', 'Ik ben kalm. Heel kalm. WAAR IS MIJN HOED.', 'I am calm. Very calm. WHERE IS MY HAT.'], ['bas', 'Zij heeft nooit een hoed gehad.', 'She never had a hat.'], ['bas', 'Dat maakt het juist erger.', 'That only makes it worse.']],
    17: () => [['fles', 'Gratis proeven! Groen is gezond, geel ook.', 'Free samples! Green is healthy, so is yellow.'], ['harm', 'En blauw?', 'And blue?'], ['fles', 'Blauw was mijn vorige assistent.', 'Blue was my previous assistant.']],
    18: () => [['queen', 'Het wordt kouder. Dat ben ik.', 'It is getting colder. That is me.'], ['mira', 'Pip heeft haar hoed verkocht. Zeg ik het haar?', 'Pip sold her hat. Should I tell her?'], ['truus', 'Na het gevecht. Ze is helemaal komen lopen.', 'After the fight. She walked all this way.']],
    19: () => [['ember', 'Het dorp leende geld voor die hoeden. Van mij.', 'The village borrowed money for those hats. From me.'], ['ember', 'Dus jij hebt eigenlijk mijn hoeden op.', 'So technically you are wearing my hats.'], G()],
    20: () => [['gerda', 'Is dit het monster uit de folder? Lachen!', 'Is this the monster from the leaflet? Smile!'], G('happy', 'Blub!'), ['gerda', 'Hij knipperde. Nog een keer.', 'He blinked. Once more.']],
    21: () => [['ben', 'Mijn blik roest. Jouw vallen ook, hoor ik.', 'My tin is rusting. So are your traps, I hear.'], G(), ['ben', 'We hadden vrienden kunnen zijn. Rustige vrienden.', 'We could have been friends. Quiet friends.']],
    22: () => [['klank', 'Blik was in de aanbieding. Dertig halen, een betalen.', 'Tin was on offer. Take thirty, pay for one.'], ['ben', 'Ik betaalde de volle prijs.', 'I paid full price.']],
    23: () => [['ghost', 'Wij waren ook niet uitgenodigd voor het feest.', 'We were not invited to the party either.'], G('sad'), ['ghost', 'Jij wel. Ik zag de brief. Pip stak hem weg.', 'You were. I saw the letter. Pip hid it.'], G('shock', 'Blub?')],
    24: c => [['ember', 'Ik stuur geen brieven meer. Ik kom het halen.', 'No more letters. I am coming to collect.'], ['truus', 'Hij wil zelfs rente op mijn taart.', 'He even wants interest on my pie.'], ...c.pie ? [['harm', 'Die taart is al op.', 'That pie is long gone.'], G('happy', 'Blub!')] : []],
    25: () => [['maker', 'Ik maakte elke hoed. Eentje is nooit opgehaald.', 'I made every hat. One was never picked up.'], G('idle', 'Blub?'), ['maker', 'Een hele brede. Voor een rond hoofd.', 'A very wide one. For a round head.']],
    26: () => [['mira', 'Het dievengilde komt vannacht. Ik ben lid.', 'The thieves guild is coming tonight. I am a member.'], G('sad'), ['mira', 'Het is niet persoonlijk. Het is contributie.', 'It is not personal. It is membership.']],
    27: c => [c.nem ? [c.nem, 'Wij kennen elkaar nog. Ik heb aantekeningen.', 'We have met before. I took notes.'] : ['ben', 'Er is nooit iemand ontsnapt. Dus wij zijn het maar.', 'Nobody ever escaped. So it is just us.'], ['truus', 'Reünie! Ik heb slingers opgehangen.', 'Reunion! I put up some bunting.'], G('happy', 'Blub!')],
    28: () => [['bard', 'Groot feest bij jou vannacht! Iedereen komt.', 'Big party at your place tonight! Everyone is coming.'], G('happy', 'Blub!'), ['bas', 'Hij denkt dat het een echt feest is.', 'He thinks it is a real party.'], ['truus', 'Zeg jij het hem? Ik niet.', 'You tell him. I will not.']],
    29: c => [['harm', 'Vannacht komen we allemaal. Morgen hij.', 'Tonight we all come. Tomorrow, him.'], c.pie ? ['truus', 'Ik bakte een taart. Deze keer twee.', 'I baked a pie. Two of them, this time.'] : ['truus', 'Ik bakte een taart. Voor erna.', 'I baked a pie. For afterwards.'], G('shock', 'Blub?'), ['harm', 'We komen wel gewoon je hoeden halen, hoor.', 'We are still coming for the hats, mind you.']],
    30: () => [['maker', 'Geef ze terug. Allemaal. Dan krijg jij de jouwe.', 'Give them back. All of them. Then you get yours.'], G('shock', 'Blub?'), ['maker', 'Niemand heeft het je verteld. Natuurlijk niet.', 'Nobody told you. Of course they did not.']]
  }
  const BOSS = {
    boss6: () => [['pip', 'Goed. Je hebt me. En mijn hoed. Alweer.', 'Fine. You have me. And my hat. Again.'], ['pip', 'Ik ben veel waard. Vraag maar aan mij.', 'I am worth a lot. Just ask me.']],
    boss12: c => [['mage', 'Wacht. Ik kan toveren. Dat is een beroep.', 'Wait. I can do magic. That is a profession.'], c.ch.pip === 'jail' ? ['pip', 'Neem hem niet aan. Hij snurkt.', 'Do not hire him. He snores.'] : G()],
    boss18: () => [['mira', 'Majesteit? Pip heeft uw hoed verkocht. Sorry.', 'Your majesty? Pip sold your hat. Sorry.'], ['queen', 'Dan was dit mijn reservehoed. En die heb jij nu.', 'Then this was my spare hat. And now you have it.'], G('sad')],
    boss24: () => [['ember', 'Goed. Praten. Het hele dorp staat bij mij rood.', 'Fine. Let us talk. The whole village owes me.'], ['truus', 'Ik ook. Voor de bloem. Van de taart.', 'Me too. For the flour. For the pie.']]
  }
  const END = c => [['truus', 'Pip. Wat zit er in je binnenzak?', 'Pip. What is that in your pocket?'], ['pip', 'Een uitnodiging. Voor Gloop. Al twaalf jaar.', 'An invitation. For Gloop. Twelve years old.'], ['maker', 'En dit is je hoed. Past hij nog?', 'And this is your hat. Does it still fit?'], G('shock', c.fails > 9 ? 'Blub...' : 'Blub?')]

  // eerste zin over wat er gisteren gebeurde, alleen als er plek is
  const report = (c, n) => {
    const l = c.last; if (!l || l.n !== n - 1) return null
    if (l.fails > 1) return ['mira', `Vorige nacht kostte je ${l.fails + 1} pogingen. Ik telde mee.`, `Last night took you ${l.fails + 1} tries. I kept count.`]
    if (l.esc?.length) return pick([['truus', `${l.esc[0]} is thuis. Met een plattegrond en een houding.`, `${l.esc[0]} got home. With a map and an attitude.`], ['harm', `${l.esc[0]} vertelt het aan iedereen. Al drie keer.`, `${l.esc[0]} is telling everyone. Three times already.`], ['bas', `${l.esc[0]} kwam terug. Zijn hoofd was koud.`, `${l.esc[0]} came back. With a cold head.`]], n)
    if (l.bites > 5) return ['harm', `Hij hapte ${l.bites} keer. Geen servet gezien.`, `He took ${l.bites} bites. Not one napkin.`]
    if (l.stars > 2) return pick([['truus', 'Niemand kwam terug met een hoed. Niemand.', 'Nobody came back with a hat. Nobody.'], ['ben', 'We doen het heel goed. We zijn bijna op.', 'We are doing great. We are nearly out of people.'], ['mira', 'Er is een wachtlijst voor de kapper.', 'There is a waiting list at the barber.']], n)
    if (c.hats > 40 && n % 2) return ['bas', `${c.hats} hoeden weg. De zon brandt op onze hoofden.`, `${c.hats} hats gone. Our heads are getting sunburnt.`]
    return null
  }
  // na verlies: een zin, elke keer een andere
  const LOSS = [
    ['truus', 'Hij huilde. Ik voelde me een beetje schuldig. Even.', 'He cried. I felt a little guilty. Briefly.'], ['mira', 'Je liet de deur open. Ik zeg het maar.', 'You left the door open. Just saying.'], ['harm', 'Dorp een, slijm nul! Nou ja. Vannacht dan.', 'Village one, slime nil! Well. Tonight, anyway.'],
    ['bas', 'Niemand is perfect, monster. Jij al helemaal niet.', 'Nobody is perfect, monster. You least of all.'], ['ben', 'Ik struikelde zo de schat in. Knap van mij.', 'I tripped right into the treasure. Clever me.'], ['bard', 'Ik schreef een droevig lied. Het is een hit.', 'I wrote a sad song. It is a hit.'],
    ['ghost', 'Troost je. Ik ben ook dood gegaan. Went snel.', 'Cheer up. I died once too. You get used to it.'], ['pip', 'Zie je? Gewoon even doorzetten. Zei ik vanuit bed.', 'See? You just have to try. I said, from my bed.'], ['mira', 'Ik nam ook een lepel mee. Sorry.', 'I took a spoon as well. Sorry.'],
    ['dwarf', 'Het lag aan de vallen. Het ligt altijd aan de vallen.', 'It was the traps. It is always the traps.'], ['truus', 'Eet iets. Verliezen kan niet op een lege maag.', 'Eat something. Never lose on an empty stomach.'], G('sad', 'Blub. Blub blub. Blub.')
  ]
  const LOSB = { pip: ['Gewonnen! Schrijf dat op. Met mijn titel erbij.', 'I won! Write that down. With my title.'], mage: ['Zesenveertig hoeden erbij. Het is geen probleem.', 'Forty six more hats. It is not a problem.'], queen: ['Koud gewonnen.', 'A cold, hard victory.'], ember: ['Dit gaat van je schuld af. Een beetje.', 'This comes off your debt. A little.'], maker: ['Mooie stiksels. Van mij, uiteraard.', 'Lovely stitching. Mine, naturally.'] }
  function lossLine(c) {
    const l = c.last || {}, k = c.fails - 1, sp = []
    if (l.boss && LOSB[l.boss]) sp.push([l.boss, ...LOSB[l.boss]])
    if (l.bites === 0) sp.push(['bas', 'Je hebt niet een keer gehapt. Tandpijn?', 'You did not bite once. Toothache?'])
    if (l.traps < 2) sp.push(['dwarf', 'Bijna geen vallen? Dat heet een gang.', 'Hardly any traps? That is called a hallway.'])
    if (l.esc?.length) sp.push(['truus', `${l.esc[0]} trakteert vanavond. Van jouw goud.`, `${l.esc[0]} is buying tonight. With your gold.`])
    if (l.tries > 3) sp.push(['mira', `Poging ${l.tries + 1}. We nemen inmiddels stoelen mee.`, `Attempt ${l.tries + 1}. We bring chairs these days.`])
    const f = S().story.flags, had = Array.isArray(f.lossSaid) ? f.lossSaid : [], free = l => l.filter(x => !had.includes(x[1])), A = free(sp), B = free(LOSS), x = k % 2 === 0 && A.length ? A[0] : B.length ? pick(B, k) : pick(LOSS, k)
    f.lossSaid = [...had, x[1]].slice(-10); return x
  }

  // ---------- keuzes ----------
  // mods: [naam, waarde, van nacht, tot en met nacht]. Vermenigvuldigers en optellers door elkaar, zie ADD.
  const ADD = new Set(['startGold', 'hearts', 'trapSlots', 'chain', 'luckHat', 'rareHero', 'interest', 'hatPow'])
  const till = n => [`Tot en met nacht ${n}`, `Up to night ${n}`], now = ['Nu meteen', 'Right now'], always = ['De rest van het spel', 'For the rest of the game']
  const CH = {
    pip: { who: 'pip', q: ['Wat doe je met Koning Pip?', 'What do you do with King Pip?'], o: [
      { id: 'jail', flag: 'pip_jail', art: 'cage', nm: ['In de kooi', 'Into the cage'], tx: ['Hij hangt boven je schat. Hij klaagt de hele nacht.', 'He hangs above your hoard. He complains all night.'], plus: ['coin', ['+150 goud losgeld', '+150 gold ransom'], now], min: ['skull', ['Twee vrienden komen hem halen, met wrok', 'Two friends come for him, with a grudge'], ['Vanaf nacht 8', 'From night 8']], say: ['pip', 'Een kooi. Zonder kussen. Ik schrijf een klacht.', 'A cage. Without a cushion. I shall file a complaint.'],
        run() { gold(150); grudge('ben', 8); grudge('bas', 8) }, mods: [] },
      { id: 'free', flag: 'pip_free', art: 'pip', nm: ['Laten gaan', 'Let him go'], tx: ['Hij houdt het dorp tegen. Dat zegt hij tenminste.', 'He will hold the village back. So he says.'], plus: ['boot', ['Helden 8% trager, wrok vergeten', 'Heroes 8% slower, grudges forgotten'], till(12)], min: ['coin', ['Kost 60 goud reisgeld', 'Costs 60 gold in travel money'], now], say: ['pip', 'Ik zal dit nooit vergeten. Tot morgen ongeveer.', 'I will never forget this. Until about tomorrow.'],
        run() { gold(-60); forget() }, mods: [['heroSpeed', .92, 7, 12]] }] },
    mage: { who: 'mage', q: ['Wat doe je met de Aartsmagiër?', 'What do you do with the Archmage?'], o: [
      { id: 'hire', flag: 'mage_hired', art: 'mage', nm: ['Aannemen', 'Hire him'], tx: ['Hij betovert je vallen. En hij ruimt graag op.', 'He enchants your traps. He also likes to tidy up.'], plus: ['trap', ['Vallen doen 15% meer schade', 'Traps deal 15% more damage'], till(18)], min: ['swap', ['Elke nacht zet hij een val ergens anders', 'Every night he moves one trap somewhere else'], till(18)], say: ['mage', 'Uitstekend. Ik begin om negen uur. Soms.', 'Excellent. I start at nine. Sometimes.'],
        run() {}, mods: [['dmgAll', 1.15, 13, 18]] },
      { id: 'jail', flag: 'mage_jail', art: 'cage', nm: ['Opsluiten', 'Lock him up'], tx: ['Je houdt zijn staf. De kooi neemt wel plek in.', 'You keep the wand. The cage does take up space.'], plus: ['up', ['Twee vallen gaan een niveau omhoog', 'Two traps go up a level'], now], min: ['trap', ['Je mag 1 val minder zetten', 'You can place 1 trap less'], till(18)], say: ['mage', 'Mijn staf? Wees voorzichtig. Hij bijt.', 'My wand? Be careful. It bites.'],
        run() { upTraps(2) }, mods: [['trapSlots', -1, 13, 18]] }] },
    queen: { who: 'queen', q: ['Geef je haar hoed terug?', 'Do you give her hat back?'], o: [
      { id: 'give', flag: 'queen_friend', art: 'h_frostqueen', nm: ['Teruggeven', 'Give it back'], tx: ['Een hoed minder. Een koningin die iets terugdoet.', 'One hat less. One queen who returns the favour.'], plus: ['heart', ['1 hart extra', '1 extra heart'], till(24)], min: ['bite', ['Gloop hapt 15% zwakker', 'Gloop bites 15% weaker'], till(24)], say: ['queen', 'Je bent beleefder dan de burgemeester. Lage lat.', 'You are more polite than the mayor. Low bar.'],
        run() { const h = S().gloop.hats, i = h.lastIndexOf('h_frostqueen'); if (i >= 0) h.splice(i, 1) }, mods: [['hearts', 1, 19, 24], ['biteDmg', .85, 19, 24]] },
      { id: 'keep', flag: 'queen_foe', art: 'gloopcrown', nm: ['Houden', 'Keep it'], tx: ['Hij staat je geweldig. Er komt wel een koude tocht.', 'It looks great on you. A cold draught comes with it.'], plus: ['bite', ['Gloop hapt 30% harder', 'Gloop bites 30% harder'], till(24)], min: ['clock', ['Vallen herladen 10% trager', 'Traps reload 10% slower'], till(24)], say: ['queen', 'Goed. Dan laat ik de deur open. Voor altijd.', 'Fine. Then I will leave the door open. Forever.'],
        run() {}, mods: [['biteDmg', 1.3, 19, 24], ['cdAll', 1.1, 19, 24]] }] },
    ember: { who: 'ember', q: ['Wat doe je met de schuld van het dorp?', 'What do you do with the village debt?'], o: [
      { id: 'pay', flag: 'ember_paid', art: 'pie', nm: ['Betalen', 'Pay it off'], tx: ['Het dorp is vrij. Niemand snapt waarom. Jij ook niet.', 'The village is free. Nobody knows why. Nor do you.'], plus: ['boot', ['Helden 10% trager van dankbaarheid', 'Heroes 10% slower out of gratitude'], till(30)], min: ['coin', ['Kost 200 goud', 'Costs 200 gold'], now], say: ['truus', 'Heeft hij mijn bloem betaald? Verdorie. Nu voel ik iets.', 'He paid for my flour? Blast. Now I feel something.'],
        run() { gold(-200) }, mods: [['heroSpeed', .9, 25, 30]] },
      { id: 'own', flag: 'ember_owner', art: 'ember', nm: ['Overnemen', 'Take it over'], tx: ['Vanaf nu betaalt het dorp aan jou. Met tegenzin.', 'From now on the village pays you. Grudgingly.'], plus: ['coin', ['20% meer goud per held', '20% more gold per hero'], till(30)], min: ['skull', ['Ben, Mira en Harm komen met wrok', 'Ben, Mira and Bill come with a grudge'], ['Vanaf nacht 26', 'From night 26']], say: ['ember', 'Een slijm met een kasboek. Ik ben ontroerd.', 'A slime with a ledger. I am moved.'],
        run() { grudge('ben', 26); grudge('mira', 26); grudge('harm', 26) }, mods: [['goldMul', 1.2, 25, 30]] }] },
    end: { who: 'maker', q: ['Wat doe je met de hoeden?', 'What do you do with the hats?'], o: [
      { id: 'keep', flag: 'end_keep', art: 'gloopcrown', nm: ['Houden', 'Keep them'], tx: ['Koning Gloop. Alle hoeden. De hele berg.', 'King Gloop. All the hats. The whole hill.'], plus: ['trap', ['Vallen doen 10% meer schade', 'Traps deal 10% more damage'], ['In eindeloos', 'In endless']], min: ['boot', ['Helden 5% sneller', 'Heroes 5% faster'], ['In eindeloos', 'In endless']], run() {}, mods: [['dmgAll', 1.1, 31, 1e9], ['heroSpeed', 1.05, 31, 1e9]] },
      { id: 'give', flag: 'end_give', art: 'ownhat', nm: ['Teruggeven', 'Give them back'], tx: ['Alle hoeden, behalve die ene. Die is van jou.', 'All the hats, except that one. That one is yours.'], plus: ['heart', ['1 hart extra', '1 extra heart'], ['In eindeloos', 'In endless']], min: ['coin', ['15% minder goud per held', '15% less gold per hero'], ['In eindeloos', 'In endless']], run() {}, mods: [['hearts', 1, 31, 1e9], ['goldMul', .85, 31, 1e9]] }] }
  }
  const gold = n => { const s = S(); s.gold = Math.max(0, s.gold + n); if (n > 0) H.fx?.coins?.(H.HOARD.x, H.HOARD.y - 20, 12) }
  const best = n => S().traps.filter(Boolean).sort((a, b) => (b.hits || 0) - (a.hits || 0) || a.slot - b.slot).slice(0, n)
  function forget() { const s = S(); for (const n of s.nemeses) { n.memory = []; n.memT = {} } for (const p of s.preview) if (p.visits && p.memory) p.memory.length = 0 }
  function grudge(id, back) { // komt terug via dezelfde lijst als wie echt ontsnapte
    const s = S(), c = H.CAST.find(x => x.id === id), m = best(2), memT = {}; if (!c) return; for (const t of m) memT[t.slot] = t.type
    s.nemeses.push({ id: s.nemSeq++, type: c.type, name: T(...c.name), title: title(id, back), hat: c.hat, visits: 1, memory: m.map(t => t.slot), memT, back }); while (s.nemeses.length > 12) s.nemeses.shift()
  }
  function upTraps(n) { let k = 0; for (const t of best(15)) if (k < n && t.lvl < 3) { t.lvl++; k++; H.emit('trapUpgrade', { tr: t }) } if (k < n) gold(60 * (n - k)) }
  function mageMove() { // de aangenomen tovenaar verzet elke nacht een val
    const s = S(), f = s.story.flags; if (!f.mage_hired || s.night < 13 || s.night > 18 || f.mageN === s.night || s.phase !== 'prep') return; f.mageN = s.night
    const r = H.rng(s.seed + s.night * 71), a = s.traps.filter(Boolean), e = []; for (let i = 0; i < s.lanesOpen * 5; i++) if (!s.traps[i]) e.push(i); if (!a.length || !e.length) return
    const t = a[Math.floor(r() * a.length)], to = e[Math.floor(r() * e.length)], nm = safe(() => H.sim.info(t.type).name, t.type); if (safe(() => H.sim.move(t.slot, to), false)) H.ui?.toast?.(`<div class="hd">${esc(T('Opgeruimd!', 'All tidy!'))}</div><small>${esc(T('De Aartsmagiër verzette: ' + nm, 'The Archmage moved: ' + nm))}</small>`, face('mage')); H.sim.save()
  }
  function mod(name) { const s = S(), add = ADD.has(name) || /^(flag_|combo_)/.test(name); let v = add ? 0 : 1; const ch = s?.story?.choices; if (!ch) return v
    for (const k in CH) { if (!ch[k]) continue; const o = CH[k].o.find(o => o.id === ch[k]); if (o) for (const [n, x, a, b] of o.mods) if (n === name && s.night >= a && s.night <= b) v = add ? v + x : v * x } return v }

  // ---------- vaste gasten: wie doet deze nacht mee onder eigen naam ----------
  const PLAN = { truus: [[2, 5, 9, 14, 29], [3, 7, 11]], harm: [[4, 6, 11, 15, 27], [2, 8, 12]], ben: [[4, 10, 15, 22, 28], [6, 14, 25]], mira: [[2, 7, 13, 21, 26], [5, 11, 17]], bas: [[9, 16, 22, 28, 30], [10, 19, 24]] }
  const TT = { truus: [['zonder Taart', 'the Pieless'], ['met Deegroller', 'with Rolling Pin']], harm: [['zonder Kool', 'the Cabbageless'], ['met Riek', 'with Pitchfork']], ben: [['met de Deuk', 'the Dented'], ['de Roestige', 'the Rusty']], mira: [['zonder Hoed', 'the Hatless'], ['met Loper', 'with Lockpick']], bas: [['met Kaal Hoofd', 'the Bald'], ['de Vergevende', 'the Forgiving']] }
  const title = (id, n) => T(...TT[id][n > 12 ? 1 : 0])
  const teased = id => !!S()?.story?.village?.teased?.includes?.(id)
  const cast = (n = S().night) => (H.CAST || []).filter(c => PLAN[c.id]?.[0].includes(n) || teased(c.id) && PLAN[c.id]?.[1].includes(n)).map(c => ({ id: c.id, type: c.type, hat: c.hat, name: T(...c.name), title: title(c.id, n) }))

  // ---------- uitroepen boven helden ----------
  const SHOUT = {
    truus: [() => S().story.village.pie && ['Dat was mijn taart!', 'That was my pie!'], ['Vier uur in de oven!', 'Four hours in the oven!'], ['Veeg je voeten!', 'Wipe your feet!'], () => fl('ember_paid') && ['Dank je. Ik ben nog boos.', 'Thank you. Still angry.']],
    harm: [() => teased('harm') && ['Voor Gerrit!', 'For Gerald!'], ['Blijf van mijn kool af!', 'Hands off my cabbage!'], ['Ik mis de tuin nu al.', 'I miss the garden already.']],
    ben: [() => teased('ben') && ['Deze deuk is van jou!', 'This dent is yours!'], ['Ik zie niks in deze helm.', 'I cannot see in this helmet.'], () => fl('pip_jail') && S().night < 13 && ['Ik kom u halen, majesteit!', 'I am coming, your majesty!']],
    mira: [() => teased('mira') && ['Mijn hoed. Mijn regels.', 'My hat. My rules.'], ['Ik was hier nooit.', 'I was never here.'], ['Leuk huis. Slechte sloten.', 'Nice house. Bad locks.']],
    bas: [() => teased('bas') && ['Ik vergeef je! Bijna!', 'I forgive you! Almost!'], ['Vrede! En snel!', 'Peace! And quickly!'], ['Wie heeft er een pleister nodig?', 'Who needs a plaster?']],
    peasant: [['Is dit de rij?', 'Is this the queue?'], ['Mijn hoofd is koud!', 'My head is cold!'], ['Er zou goud liggen.', 'I was told there was gold.']], thief: [['Doe alsof ik er niet ben.', 'Pretend I am not here.'], ['Kijken met de vingers.', 'I look with my fingers.']], knight: [['Klang. Klang. Klang.', 'Clank. Clank. Clank.'], ['Het jeukt daarbinnen.', 'It itches in here.']],
    mage: [['Ik ken een spreuk. Een.', 'I know a spell. One.'], ['Dit staat niet in het boek.', 'This is not in the book.']], bard: [['Iedereen! Refrein!', 'Everybody! Chorus!'], ['Blub, blub, blub!', 'Blub, blub, blub!']], priest: [['Even diep ademen.', 'Deep breaths, everyone.'], ['Dat ziet er pijnlijk uit.', 'That looks painful.']],
    dwarf: [['Wie bouwde dit?', 'Who built this?'], ['Scheef. Alles is scheef.', 'Crooked. All of it.']], ranger: [['Ik ruik slijm.', 'I smell slime.'], ['Niet daar lopen.', 'Do not step there.']], barbarian: [['IK BEN KALM!', 'I AM CALM!'], ['Deur? Welke deur?', 'Door? What door?']],
    ghost: [['Mijn oude kamer!', 'My old room!'], ['Wie heeft dit geverfd?', 'Who painted this?']], pirate: [['Waar is de zee?', 'Where is the sea?'], ['Dubbel, alstublieft.', 'Double, please.']], alchemist: [['Niet schudden!', 'Do not shake me!'], ['Proost!', 'Cheers!']],
    ninja: [['...', '...'], ['Je zag niks.', 'You saw nothing.']], tourist: [['Is hier een winkeltje?', 'Is there a gift shop?'], ['Lachen allemaal!', 'Everybody smile!']],
    kingpip: [['Mijn hoed! Mijn hoofd!', 'My hat! My head!'], ['Buig! Of buk!', 'Bow! Or duck!']], archmage: [['Mooie collectie.', 'Nice collection.'], ['Vierhonderdeen!', 'Four hundred and one!']], frostqueen: [['Trek iets warms aan.', 'Put on something warm.'], ['Dief met een koud hart!', 'Cold hearted thief!']],
    baronember: [['Rente! Rente!', 'Interest! Interest!'], ['Dit komt op de rekening.', 'This goes on the bill.']], hatmaker: [['Voorzichtig met die rand!', 'Mind the brim!'], ['Die is van zijde!', 'That one is silk!']]
  }
  const TRN = { spikes: ['prikkers', 'spikes'], spring: ['veer', 'spring'], glue: ['lijm', 'glue'], fire: ['vuur', 'fire'], frost: ['ijs', 'frost'], axe: ['bijl', 'axe'], mimic: ['bijtkist', 'mimic'], tesla: ['bliksem', 'lightning'], portal: ['poort', 'portal'], magnet: ['magneet', 'magnet'] }
  const castId = h => h.cast || (H.CAST || []).find(c => c.type === h.type && c.name.includes(h.name))?.id
  const alive = h => h.state !== 'dying' && h.state !== 'eaten' && !h.gone
  const said = new Set(); let bark = null, barkT = 3
  function shoutOf(h) {
    const s = S(), l = [], tr = slot => { const t = h.memT?.[slot] || s.traps[slot]?.type; return t && TRN[t] }
    if (h.visits > 0) for (const m of h.memory || []) { const n = tr(m); if (!n) continue; l.push(s.traps[m] ? [`Ik weet waar je ${n[0]} zit!`, `I know where your ${n[1]} is!`] : [`Hé. Hier zat eerst ${n[0]}.`, `Hey. There was ${n[1]} here.`]); break }
    const id = castId(h); for (const x of (id && SHOUT[id]) || []) { const v = typeof x === 'function' ? x() : x; if (v) l.push(v) }
    if (h.visits > 0 && !id) l.push(['Daar ben ik weer.', 'Me again.']); if (!id) l.push(...SHOUT[h.type] || [])
    return l.find(x => !said.has(x[0]))
  }
  const canBark = h => alive(h) && (h.state === 'lane' || h.state === 'hall') && h.x > 100 && h.x < 590 && !(h.wind > 0) && !(h.st?.fly > 0)
  function barkStep(dt) {
    const s = S(), ok = s?.phase === 'night' && !active && !s.tut && fl('on')
    if (!ok) { if (bark) hideBark(); if (s?.phase !== 'night') { barkT = 3; said.clear() } return }
    if (H.paused) return
    if (bark) { bark.t += dt; if (bark.t > 2.6 || !alive(bark.h) || !s.heroes.includes(bark.h)) hideBark(); else placeBark(); return }
    if ((barkT -= dt) > 0) return
    let b = null, bs = -1, bl = null; const g = s.gloop
    for (const h of s.heroes) { if (!canBark(h) || Math.abs(h.x - g.x) < 55 && Math.abs(h.y - g.y) < 40 || h.x < 170 && h.lane === 0 && s.combo?.n > 1) continue; const l = shoutOf(h); if (!l) continue; const v = (h.visits ? 3 : 0) + (castId(h) ? 4 : 0) + (h.boss ? 2 : 0) + Math.random(); if (v > bs) { bs = v; b = h; bl = l } }
    if (!b) { barkT = .5; return }
    said.add(bl[0]); bark = { h: b, t: 0 }; barkT = 6 + Math.random() * 4; E.bark.firstElementChild.textContent = P2(bl); E.bark.className = 'st-bark' + (b.visits || castId(b) ? ' hot' : ''); E.bark.style.display = ''; bark.w = E.bark.offsetWidth / Math.max(1, root.offsetWidth) * 640; placeBark()
  }
  const placeBark = () => { const h = bark.h, w = bark.w / 2 + 4, x = C(h.x, w, 640 - w), y = h.y - (h.boss ? 66 : 46); E.bark.style.transform = `translate(${(x / 6.4).toFixed(2)}cqw,${(y / 6.4).toFixed(2)}cqw)`; E.bark.style.setProperty('--tx', ((h.x - x) / 6.4).toFixed(2) + 'cqw') }
  const hideBark = () => { bark = null; E.bark.style.display = 'none' }

  // ---------- plaatjes ----------
  const cache = {}, url = c => c.toDataURL()
  const crop = (src, w, h) => { const d = src.getImageData(0, 0, w, h).data; let x0 = w, y0 = h, x1 = -1, y1 = -1; for (let i = 3; i < d.length; i += 4) if (d[i] > 90) { const x = (i >> 2) % w, y = (i >> 2) / w | 0; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y) } return x1 < 0 ? null : { x: x0, y: y0, w: x1 - x0 + 1, h: y1 - y0 + 1 } }
  function gloopPic(mood, hats = [], bg = true) { // Gloop staat los van het spel: even tekenen op een eigen doek
    const a = H.mk(80, 80), b = H.mk(80, 80), n = H.lights.length; a.translate(-526, -222); b.translate(-526, -222)
    H.gloopart.draw(a, b, { x: 566, y: 296, level: 2, mood, moodT: mood === 'happy' ? .5 : .35, biteCd: 0, spitCd: 0, slamCd: 0, hats: [] }); H.lights.length = Math.min(n, H.lights.length)
    a.setTransform(1, 0, 0, 1, 0, 0); const r = crop(a, 80, 80), o = H.mk(64, 64)
    if (bg) for (let y = 0; y < 64; y += 2) for (let x = 0; x < 64; x += 2) { const d = Math.hypot(x - 26, y - 22) + ((x + y) >> 1 & 1) * 3; o.fillStyle = d < 24 ? '#7a4a96' : d < 38 ? '#5d3478' : '#43245c'; o.fillRect(x, y, 2, 2) }
    if (r) { const x = 32 - (r.w >> 1), y = 62 - r.h; a.globalAlpha = .45; a.globalCompositeOperation = 'lighter'; a.drawImage(b.canvas, 0, 0); o.drawImage(a.canvas, r.x, r.y, r.w, r.h, x, y, r.w, r.h); let ty = y + 4; for (const id of hats) { if (id === 'own') o.drawImage(ownHat(), 32 - 19, ty - 15); else H.hatart.draw(o, id, 32, ty, {}); ty -= id === 'own' ? 12 : H.hatart.size(id).sit } }
    return o.canvas
  }
  let own; function ownHat() { // de hoed die nooit werd opgehaald: heel breed, groen vilt, rood lint
    if (own) return own; const g = H.mk(38, 17), r = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h) }
    r(2, 11, 34, 4, '#1d3a36'); r(0, 12, 38, 2, '#1d3a36'); r(10, 2, 18, 11, '#1d3a36'); r(12, 1, 14, 2, '#1d3a36')
    r(1, 12, 36, 1, '#5fb274'); r(3, 13, 32, 1, '#3b8560'); r(11, 3, 16, 9, '#3b8560'); r(13, 2, 12, 1, '#5fb274'); r(11, 3, 4, 7, '#5fb274'); r(12, 3, 2, 4, '#9be08a'); r(23, 3, 4, 9, '#2a6452'); r(4, 11, 10, 1, '#9be08a')
    r(11, 8, 16, 3, '#d9455f'); r(11, 8, 5, 1, '#ff8a86'); r(23, 8, 4, 3, '#a32f4c'); r(17, 7, 4, 5, '#ffd65a'); r(18, 8, 2, 3, '#a35a1e')
    r(27, 1, 2, 8, '#fff4dc'); r(29, 0, 2, 5, '#fff4dc'); r(28, 5, 1, 4, '#d9c2a8'); r(31, 0, 1, 2, '#d9c2a8'); return own = g.canvas
  }
  function face(id, mood = 'idle') { const L = Array.isArray(id) ? id : WHO[id], k = 'f' + (Array.isArray(id) ? id.join() : id) + mood; if (cache[k]) return cache[k]
    const c = safe(() => L[0] === 'gloop' ? gloopPic(mood) : (H.heroart.bust || ((t, h) => H.heroart.portrait(t, h)))(L[0], L[1], { cast: H.CAST?.some(c => c.id === id) ? id : undefined, mood: mood === 'idle' ? undefined : mood })); return cache[k] = c ? url(c) : '' }
  const ICON = { // 16x16, kleine merken bij voordeel en nadeel
    boot: ['................', '....kkkkkk......', '....kbbbbk......', '....kbBbbk......', '....kbBbbk......', '....kbBbbk......', '....kbBbbk......', '....kbBbbkkk....', '....kbBbbbbbkk..', '....kbbbbbbbbbk.', '....kbbbbbbbbbk.', '....kddddddddddk', '....kkkkkkkkkkk.', '................', '................', '................'],
    swap: ['................', '................', '.......kk.......', '.kkkkkkkgk......', '.kggggggGgk.....', '.kggggggggk.....', '.kkkkkkkgk......', '.......kk.......', '........kk......', '.......kgkkkkkkk', '......kgggggggdk', '......kgGgggggdk', '.......kgkkkkkkk', '........kk......', '................', '................'],
    clock: ['................', '....kkkkkkk.....', '...kggggggdk....', '..kgwwwwwwwdk...', '.kgwwwwkwwwwdk..', '.kgwwwwkwwwwdk..', '.kgwwwwkwwwwdk..', '.kgwwwwkkkwwdk..', '.kgwwwwwwwwwdk..', '.kgwwwwwwwwwdk..', '..kgwwwwwwwdk...', '...kgdddddddk...', '....kkkkkkk.....', '................', '................', '................'],
    skull: ['................', '....kkkkkkk.....', '...kwwwwwwwk....', '..kwwwwwwwwsk...', '..kwwwwwwwwsk...', '..kwkkwwkkwsk...', '..kwkkwwkkwsk...', '..kwwwkkwwwsk...', '...kwwwwwwsk....', '....kwkwkwk.....', '....kwkwksk.....', '.....kkkkk......', '................', '................', '................', '................'],
    bite: ['................', '..kkkkkkkkkkkk..', '.krrrrrrrrrrrdk.', '.krwwrwwrwwrwdk.', '.krwwrwwrwwrwdk.', '.kmmwmmwmmwmmmk.', '.kmmmmmmmmmmmmk.', '.kmmmmmmmmmmmmk.', '.kmmwmmwmmwmmmk.', '.krwwrwwrwwrwdk.', '.krrrrrrrrrrddk.', '..kkkkkkkkkkkk..', '................', '................', '................', '................'],
    up: ['................', '.......kk.......', '......kGgk......', '.....kGgggk.....', '....kGggggdk....', '...kGggggggdk...', '...kkkkggdkkk...', '......kggdk.....', '......kggdk.....', '......kggdk.....', '......kggdk.....', '......kkkkk.....', '................', '................', '................', '................'],
    coin: ['................', '.....kkkkkk.....', '....kgggggdk....', '...kgGggggddk...', '..kgGggkkggddk..', '..kgGgkggggddk..', '..kgGgkggggddk..', '..kgGggkkggddk..', '..kgGggggggddk..', '...kggggggddk...', '....kddddddk....', '.....kkkkkk.....', '................', '................', '................', '................'],
    heart: ['................', '...kkk...kkk....', '..krrrk.krrrk...', '.krwrrrkrrrrdk..', '.krwrrrrrrrrdk..', '.krrrrrrrrrrdk..', '..krrrrrrrrdk...', '...krrrrrrdk....', '....krrrrdk.....', '.....krrdk......', '......kdk.......', '.......k........', '................', '................', '................', '................'],
    trap: ['................', '...k....k....k..', '...k....k....k..', '..kwk..kwk..kwk.', '..kwk..kwk..kwk.', '..kwk..kwk..kwk.', '.kwwsk.kwsk.kwsk', '.kwwsk.kwsk.kwsk', '.kwwskkwwskkwwsk', 'kkkkkkkkkkkkkkkk', 'kbbbbbbbbbbbbbbk', 'kddddddddddddddk', 'kkkkkkkkkkkkkkkk', '................', '................', '................']
  }
  const PAL = { boot: { b: '#b0693c', B: '#dc9a5c', d: '#6e3a2c' }, swap: { g: '#c06ae0', G: '#f0b8ff', d: '#7a3aa8' }, clock: { g: '#ffd65a', w: '#fff4dc', d: '#c98a2c' }, skull: { w: '#fff4dc', s: '#cbb3c0' }, bite: { r: '#e0565a', d: '#a32f45', w: '#fffaf0', m: '#5a1226' }, up: { g: '#7bd04e', G: '#d6ff9a', d: '#3f8f3f' }, coin: { g: '#ffd257', G: '#fff3b0', d: '#c9872c' }, heart: { r: '#ff5a5f', w: '#ffd0c8', d: '#b02a48' }, trap: { w: '#eef1ff', s: '#9aa3c8', b: '#9a5f3a', d: '#5f3428' } }
  const icon = id => { const k = 'i' + id; if (cache[k]) return cache[k]; const g = H.mk(16, 16); ICON[id].forEach((r, y) => [...r].forEach((c, x) => { if (c !== '.') { g.fillStyle = c === 'k' ? '#3a1f33' : PAL[id][c] || '#f0f'; g.fillRect(x, y, 1, 1) } })); return cache[k] = url(g.canvas) }
  function cageArt(g, x, y, w, h, front) { // x,y = links boven
    const r = (a, b, c, d, k) => { g.fillStyle = k; g.fillRect(x + a, y + b, c, d) }
    if (!front) { g.globalAlpha = .55; r(1, 5, w - 2, h - 8, '#1c1030'); g.globalAlpha = 1; return }
    for (let i = 1; i < w - 1; i += 7) { r(i, 4, 2, h - 6, '#2a1c3c'); r(i, 5, 1, h - 8, '#a9b8d2') }
    r(0, 3, w, 4, '#2a1c3c'); r(1, 4, w - 2, 1, '#dfe8f8'); r(1, 5, w - 2, 1, '#7c89ac'); r(0, h - 5, w, 5, '#2a1c3c'); r(1, h - 4, w - 2, 1, '#dfe8f8'); r(1, h - 3, w - 2, 2, '#7c89ac'); const m = w >> 1; r(m - 6, 1, 12, 3, '#2a1c3c'); r(m - 5, 2, 10, 1, '#a9b8d2'); r(m - 2, -2, 4, 4, '#2a1c3c')
  }
  const PIE = ['.......kkkkkkkkkk.......', '....kkkyyyyyyyyyykkk....', '..kkyyrrooyrryoorryykk..', '.kyyorrooyyrryyoorroyyk.', 'kyoyoyoyoyoyoyoyoyoyoyok', 'kooooooooooooooooooooodk', '.kwkwkwkwkwkwkwkwkwkwkk.', '.kdododododododododoodk.', '..kdododododododododdk..', '...kkkkkkkkkkkkkkkkkk...'], PIEC = { k: '#5a2c24', y: '#ffd98a', o: '#e0a04e', d: '#a8612f', r: '#d2404a', w: '#fff0c8' }
  let pieC; function pieArt(g, x, y) { if (!pieC) { const o = H.mk(24, 10); PIE.forEach((r, b) => [...r].forEach((c, a) => { if (c !== '.') { o.fillStyle = PIEC[c]; o.fillRect(a, b, 1, 1) } })); pieC = o.canvas } g.drawImage(pieC, x, y + 1) }
  function art(id, who) { const k = 'a' + id + who; if (cache[k]) return cache[k]
    const c = safe(() => { const g = H.mk(64, 64), W = WHO[who]
      if (id === 'gloopcrown') return gloopPic('happy', [who === 'queen' ? 'h_frostqueen' : 'h_kingpip'], false); if (id === 'ownhat') return gloopPic('happy', ['own'], false)
      if (id === 'pie') { g.imageSmoothingEnabled = false; const p = H.mk(24, 12); pieArt(p, 0, 0); g.drawImage(p.canvas, 8, 32, 48, 24); return g.canvas }
      if (id.startsWith('h_')) { const p = H.mk(32, 32); H.hatart.draw(p, id, 16, 24, {}); g.drawImage(p.canvas, 0, 6, 64, 64); return g.canvas }
      const w = 96, big = H.mk(w, w), e = H.mk(w, w), n = H.lights.length, cage = id === 'cage', h = { uid: 1, type: W[0], boss: true, hat: W[1], x: 48, y: cage ? 90 : 84, lane: 0, state: 'lane', dir: 1, hp: 1, maxHp: 1, walk: 0, st: {}, visits: 0, shield: 0, hit: -9 }
      if (cage) { cageArt(big, 24, 31, 48, 56); clipIn(big, 26, 36, 44, 47); clipIn(e, 26, 36, 44, 47) }
      H.heroart.draw(big, e, h); H.lights.length = Math.min(n, H.lights.length); big.globalAlpha = .4; big.globalCompositeOperation = 'lighter'; big.drawImage(e.canvas, 0, 0); if (cage) big.restore(); big.globalAlpha = 1; big.globalCompositeOperation = 'source-over'
      if (cage) cageArt(big, 24, 31, 48, 56, true); return big.canvas }); if (!c) return cache[k] = ''
    const g = c.getContext('2d'), q = crop(g, c.width, c.height), o = H.mk(76, 66); if (q) o.drawImage(c, q.x, q.y, q.w, q.h, 38 - (q.w >> 1), q.h < 40 ? 33 - (q.h >> 1) : 65 - q.h, q.w, q.h); return cache[k] = url(o.canvas) }
  const clipIn = (g, x, y, w, h) => { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip() }

  // ---------- volgorde ----------
  let root, E, active = false, queue = [], cur = null, wasPaused = false, S0 = null, phase0 = '', test = false, night = null
  const ctxNow = () => { const s = S(), v = s.story.village || {}, l = s.story.flags.last, t = {}; for (const id of v.teased || []) t[id] = true
    const nm = s.nemeses?.find(n => n.back <= s.night) || s.nemeses?.[0]; return { t, pie: !!v.pie, broken: v.broken || 0, ch: s.story.choices, last: l, fails: s.stats?.fails || 0, hats: Object.values(s.owned || {}).reduce((a, b) => a + b, 0), nem: nm && [nm.type, nm.hat, [nm.name, nm.name]] } }
  const CHO = { 7: ['boss6', 'pip'], 13: ['boss12', 'mage'], 19: ['boss18', 'queen'], 25: ['boss24', 'ember'] }
  const plan = s => { const n = s.night, l = []; if (s.phase === 'win') return n === 30 ? ['endtalk', '?end', 'ending', 'credits'] : l; if (s.phase !== 'prep' || n > 30) return l
    if (CHO[n]) l.push(CHO[n][0], '?' + CHO[n][1]); if (n % 6 === 1) l.push('c' + ((n - 1) / 6 + 1)); if (s.tries > 0 && s.story.flags.lossAt !== s.stats.fails) l.push('loss'); l.push('n' + n); return l }
  const todo = s => fl('on') ? plan(s).filter(id => id === 'loss' || !s.story.seen[id]) : []
  function linesOf(id) {
    const c = ctxNow(); if (id === 'loss') return [lossLine(c)]; if (id === 'endtalk') return END(c); if (id.startsWith('@')) { const [, k, o] = id.split(/[@:]/); return [CH[k].o.find(x => x.id === o).say] }
    if (BOSS[id]) return BOSS[id](c); const n = +id.slice(1), f = NIGHT[n]; if (!f) return []; const l = f(c), r = l.length < 4 && n % 6 !== 1 && !S().tries ? report(c, n) : null; return r ? [r, ...l] : l
  }
  function begin(ids, isTest) { if (!ids.length) return false; mount(); if (active) finish(); queue = ids.slice(); test = !!isTest; active = true; wasPaused = H.paused; H.paused = true; S0 = S(); phase0 = S0.phase; if (bark) hideBark(); root.classList.add('st-on'); next(); return true }
  function mark(id) { const s = S(); if (test && !id.startsWith('?')) return; if (id === 'loss') s.story.flags.lossAt = s.stats.fails; else s.story.seen[id] = 1 }
  function next() {
    if (cur) { mark(cur.id); if (cur.id === 'ending') endStop() }
    const id = queue.shift(); if (!id) return finish(true); cur = { id, t: 0, i: 0, n: 0 }
    if (/^c\d$/.test(id)) { cur.k = 'card'; showCard(+id[1]) } else if (id[0] === '?') { cur.k = 'choice'; cur.ch = id.slice(1); cur.sel = -1; showChoice(cur.ch) }
    else if (id === 'ending') { cur.k = 'end'; cur.kind = S().story.choices.end || 'keep'; endStart() } else if (id === 'credits') { cur.k = 'credits'; showCredits() }
    else { cur.k = 'talk'; cur.lines = linesOf(id); if (!cur.lines.length) return next(); showTalk() }
  }
  function finish(done) { if (cur?.id === 'ending') endStop(); cur = null; queue = []; active = false; H.paused = wasPaused && !!document.querySelector('#mods .modal'); root.classList.remove('st-on'); E.box.innerHTML = ''; E.box.className = 'st-box'; H.gloopart && (S0 = null); H.ui?.refresh?.(); if (done) safe(() => H.sim.save()) }
  function skip() { if (!cur || cur.k === 'choice') return; sfx('ui'); if (cur.k === 'end' || cur.k === 'credits') return next(); mark(cur.id); while (queue.length && queue[0][0] !== '?' && !/^(ending|credits)$/.test(queue[0])) mark(queue.shift()); cur = null; next() }
  function go() { // klik of spatie
    if (!cur) return; if (cur.k === 'talk') { if (cur.n < cur.text.length) { cur.n = cur.text.length; return typed() } if (++cur.i >= cur.lines.length) return next(); return talkLine() }
    if (cur.k === 'card') { if (cur.t > .25) next() } else if (cur.k === 'end') { if (cur.t > .5) panel(cur.i + 1) } else if (cur.k === 'credits') { if (cur.t > .8) next() }
  }

  // ---------- schermen ----------
  const keyHint = () => `<kbd>${T('spatie', 'space')}</kbd>`, skipBtn = () => `<button class="btn st-skip" data-st="skip">${T('Overslaan', 'Skip')} <kbd>Esc</kbd></button>`
  function showCard(n) { const c = CHAP[n]; E.box.className = 'st-box st-card b' + (n - 1); E.box.innerHTML = `<div class="st-band"><img class="st-shade" src="${art(c[4], c[4])}" alt=""><small>${T('Hoofdstuk', 'Chapter')} ${n}</small><h1 class="ol">${esc(T(c[0], c[1]))}</h1><p>${esc(T(c[2], c[3]))}</p></div>`; sfx(n > 1 ? 'boss' : 'night') }
  function showTalk() { const side = l => l[0] === 'gloop' ? 1 : 0, first = [0, 1].map(k => cur.lines.find(l => side(l) === k)); cur.at = [first[0]?.[0] || null, 'gloop']
    E.box.className = 'st-box st-talk'; E.box.innerHTML = `<div class="st-row"><div class="st-p l">${first[0] ? '<img alt="">' : ''}</div><div class="st-say f-parch"><b class="st-nm"></b><p><span></span><i></i></p><div class="st-dots"></div><div class="st-go">${keyHint()}<s></s></div></div><div class="st-p r"><img alt=""></div></div>${skipBtn()}`
    E.p = [...E.box.querySelectorAll('.st-p')]; E.nm = E.box.querySelector('.st-nm'); E.tx = E.box.querySelector('p').children; E.say = E.box.querySelector('.st-say'); E.dots = E.box.querySelector('.st-dots'); talkLine() }
  const nameOf = w => T(...(Array.isArray(w) ? w : WHO[w])[2])
  function talkLine() { const l = cur.lines[cur.i], r = l[0] === 'gloop' ? 1 : 0; cur.text = T(l[1], l[2]); cur.n = 0; if (!r) cur.at[0] = l[0]
    const L = E.p[0].firstElementChild; if (L) L.src = face(cur.at[0], r ? 'idle' : l[3]); E.p[1].firstElementChild.src = face('gloop', r ? l[3] : 'idle'); E.p.forEach((p, k) => { p.classList.remove('on'); void p.offsetWidth; p.classList.toggle('on', k === r) })
    E.nm.textContent = nameOf(l[0]); E.say.className = 'st-say f-parch ' + (r ? 'r' : 'l'); E.dots.innerHTML = cur.lines.length > 1 ? cur.lines.map((_, i) => `<b class="${i <= cur.i ? 'on' : ''}"></b>`).join('') : ''; sfx(r ? 'glue' : 'ui', { vol: .6 }); typed() }
  function typed() { const n = Math.floor(cur.n); E.tx[0].textContent = cur.text.slice(0, n); E.tx[1].textContent = cur.text.slice(n); E.say.classList.toggle('done', n >= cur.text.length) }
  function showChoice(id) { const c = CH[id], row = (k, r) => `<div class="st-e ${k}"><img src="${icon(r[0])}" alt="${k === 'plus' ? T('voordeel', 'upside') : T('nadeel', 'downside')}"><div><b>${esc(P2(r[1]))}</b><small>${esc(P2(r[2]))}</small></div></div>`
    E.box.className = 'st-box st-choice'; E.box.innerHTML = `<h1 class="ol">${esc(P2(c.q))}</h1><div class="st-opts">${c.o.map((o, i) => `<button class="st-opt f-parch" data-st="pick:${i}" style="animation-delay:${i * .12}s"><span class="st-art"><img src="${art(o.art, c.who)}" alt=""></span><h2>${esc(P2(o.nm))}</h2><p>${esc(P2(o.tx))}</p>${row('plus', o.plus)}${row('min', o.min)}<kbd class="st-num">${i + 1}</kbd></button>`).join('')}</div>`; sfx('relic') }
  function choose(i) { if (cur?.k !== 'choice' || cur.t < .45 || cur.done) return; const id = cur.ch, o = CH[id].o[i], s = S(); if (!o) return; cur.done = o; cur.t = 1; s.story.choices[id] = o.id; for (const x of CH[id].o) delete s.story.flags[x.flag]; s.story.flags[o.flag] = 1; safe(o.run); H.emit('storyChoice', { id, pick: o.id }); mark(cur.id); safe(() => s.phase !== 'win' && H.sim.save())
    if (o.say) queue.unshift('@' + id + ':' + o.id); E.box.classList.add('done'); E.box.querySelectorAll('.st-opt').forEach((b, k) => b.classList.toggle('pick', k === i)); sfx('upgrade') }
  function selOpt(i) { cur.sel = i; E.box.querySelectorAll('.st-opt').forEach((b, k) => b.classList.toggle('sel', k === i)); sfx('hover') }
  function showCredits() { const s = S(), k = s.story.choices.end === 'give', n = (s.stars || []).reduce((a, b) => a + (b || 0), 0); const l = [[T('Hats of the Fallen', 'Hats of the Fallen'), 'h'], [k ? T('Einde: eindelijk uitgenodigd', 'Ending: finally invited') : T('Einde: Koning Gloop', 'Ending: King Gloop'), 's'],
    [T('Een spel van Dortus', 'A game by Dortus'), ''], [T('Blub geschreven door Gloop', 'Blub written by Gloop'), ''], [T('Taart: Truus. Bloem: betwist.', 'Pie: Gertie. Flour: disputed.'), ''], [T(`${s.stats?.kills || 0} bezoekers, ${n} sterren, ${s.stats?.fails || 0} keer gehuild`, `${s.stats?.kills || 0} visitors, ${n} stars, cried ${s.stats?.fails || 0} times`), ''], [T('Er zijn geen hoeden zoekgeraakt. Alleen verplaatst.', 'No hats were lost. Only moved.'), ''], [T('De lampen gaan uit. De deur blijft open.', 'The lights go out. The door stays open.'), 's']]
    E.box.className = 'st-box st-credits'; E.box.innerHTML = `<img src="${art(k ? 'ownhat' : 'gloopcrown', 'pip')}" alt="">${l.map(([t, c], i) => `<p class="${c}" style="animation-delay:${.3 + i * .45}s">${esc(t)}</p>`).join('')}<button class="btn go big" data-st="go" style="animation-delay:${.3 + l.length * .45}s">${T('Verder', 'Continue')}</button>`; sfx('win') }

  // ---------- de twee eindes, getekend in de scene zelf ----------
  const ENDT = { keep: [['Gloop houdt ze allemaal. Eindelijk iemand die luistert.', 'Gloop keeps them all. At last, a crowd that listens.'], ['Klagendam viert het Hoedenfeest. Zonder hoeden.', 'Moanham celebrates the Hat Festival. Without hats.'], ['Dan klopt er iemand. Truus. Met taart.', 'Then somebody knocks. Gertie. With pie.'], ['"Mag ik mijn hoed even passen? Alleen passen."', '"May I try my hat on? Just try it."']],
    give: [['Een hoed. Nog een hoed. Het duurt de hele nacht.', 'One hat. Another hat. It takes all night.'], ['Twaalf jaar te laat, maar hij past.', 'Twelve years late, but it fits.'], ['Truus bakt een taart. Gloop eet ook het bord.', 'Gertie bakes a pie. Gloop eats the plate too.'], ['Pip doet de afwas. Tot volgend jaar.', 'Pip does the dishes. Until next year.']] }
  let snap = null, act = [], buf = null, buf2 = null, fly = []
  const VIL = ['truus', 'harm', 'ben', 'mira', 'bas'], CAM = 1110
  const actor = (id, x, o = {}) => { const w = WHO[id]; return { uid: x, type: w[0], boss: /kingpip|hatmaker/.test(w[0]), name: '', title: '', vill: VIL.includes(id) ? id : undefined, hat: w[1], wears: w[1], x, y: 300, lane: 2, state: 'lane', dir: 1, hp: 1, maxHp: 1, walk: 0, st: {}, visits: 0, memory: [], shield: 0, hit: -9, ...o } }
  function endStart() { const s = S(), g = s.gloop; snap = { g, copy: { ...g, hats: g.hats.slice() } }; E.box.className = 'st-box st-end'; E.box.innerHTML = `<div class="st-bar t"></div><div class="st-bar"><p></p><div class="st-go">${keyHint()}<s></s></div></div>${skipBtn()}`; E.cap = E.box.querySelector('p'); panel(0) }
  function endStop() { if (!snap) return; for (const k of Object.keys(snap.g)) if (!(k in snap.copy)) delete snap.g[k]; Object.assign(snap.g, snap.copy); snap = null; act = []; fly = []; light0() }
  function panel(i) {
    const t = ENDT[cur.kind]; if (i >= t.length) return next(); cur.i = i; cur.t = 0; cur.pt = 0; E.cap.textContent = T(...t[i]); E.cap.parentNode.classList.remove('in'); void E.cap.offsetWidth; E.cap.parentNode.classList.add('in')
    const g = S().gloop, base = snap.copy.hats; Object.assign(g, { ...snap.copy, hats: base.slice(), mood: 'idle', moodT: 0, ooze: null, stun: 0, inv: 0, dir: -1, level: Math.max(2, snap.copy.level) }); act = []; fly = []; sfx(i ? 'hat' : 'relic')
    if (cur.kind === 'keep') { if (i === 1) { act = [actor('harm', 120, { hat: null }), actor('ben', 190, { hat: null }), actor('truus', 262, { hat: null }), actor('mira', 390, { hat: null }), actor('bas', 455, { hat: null }), actor('bard', 330, { hat: null, dir: -1 }), actor('pip', 540, { hat: null, dir: -1 })]; g.x = -400 } else { g.hats = [...base.filter(h => h !== 'h_kingpip').slice(-9), 'h_kingpip']; g.mood = i === 0 ? 'happy' : i === 2 ? 'shock' : 'happy'; if (i > 1) act = [actor('truus', i === 2 ? 350 : 480, { hat: null, y: 296, pie: true })] } }
    else { g.y = 300; g.home = true; g.hats = []; g.mood = 'happy'
      if (i === 0) { g.x = 205; g.hats = ['h_peasant', 'h_knight', 'h_thief', 'h_priest', 'h_bard', 'h_kingpip']; act = ['truus', 'ben', 'mira', 'bas', 'bard', 'pip'].map((id, k) => actor(id, 262 + k * 38, { hat: null, dir: -1, want: WHO[id][1] })) }
      else if (i === 1) { g.x = 320; act = [actor('harm', 192, { act: 'dance' }), actor('truus', 228, { act: 'cheer' }), actor('maker', 270), actor('ben', 370, { dir: -1, act: 'dance' }), actor('mira', 402, { dir: -1, act: 'cheer' }), actor('bas', 434, { dir: -1, act: 'dance' }), actor('bard', 466, { dir: -1, act: 'dance' })] }
      else if (i === 2) { g.x = 320; act = [actor('harm', 206, { act: 'cheer' }), actor('truus', 262, { pie: true }), actor('ben', 384, { dir: -1, act: 'wave' }), actor('bas', 422, { dir: -1, act: 'cheer' })] }
      else { g.x = 250; act = [actor('harm', 96, { act: 'dance' }), actor('truus', 150, { act: 'dance' }), actor('bard', 196, { act: 'dance' }), actor('maker', 318), actor('pip', 424, { hat: null, wash: true }), actor('ben', 520, { dir: -1, act: 'wave' }), actor('mira', 556, { dir: -1, act: 'dance' }), actor('bas', 592, { dir: -1, act: 'dance' })] } }
    if (cur.kind === 'keep' && i !== 1) light0()
  }
  const light0 = () => { for (const m of ['sky', 'dungeon']) safe(() => H[m]?.setBiome?.(H.biome())) } // het dorp zet H.env, dit zet hem terug
  function endStep(dt) {
    const g = S().gloop; g.moodT += dt; const t = cur.t
    if (cur.kind === 'give' && cur.i === 0) for (let k = 0; k < act.length; k++) { const a = act[k], at = .8 + k * .65; if (a.want && t > at) { fly.push({ id: a.want, x0: g.x, y0: 262 - 5 * (6 - k), a, t: 0 }); a.want = null; g.hats = g.hats.slice(0, -1); sfx('hat') } }
    for (const f of fly) if (!f.done && (f.t += dt * 1.6) >= 1) { f.done = true; f.a.hat = f.a.wears = f.id; f.a.jump = H.t; f.a.act = 'cheer'; sfx('hatland') }
    if (cur.kind === 'keep' && cur.i === 2) { const a = act[0]; if (a.x < 470) { a.x += dt * 34; a.walk += dt * 34 } if (t > 1.4 && g.mood !== 'happy') { g.mood = 'happy'; g.moodT = 0 } }
    if (g.mood === 'happy' && g.moodT > 1.9) g.moodT = 0
    if (t > 7) panel(cur.i + 1)
  }
  let asVillage = ''; const unVillage = () => { if (asVillage && S().phase === 'intro') S().phase = asVillage; asVillage = '' }
  function drawEnd(ctx, emi) {
    const g = S().gloop, hall = cur.kind === 'keep' && cur.i !== 1, dance = cur.kind === 'give' && cur.i > 0
    const people = () => { for (const a of act) { const j = a.jump ? H.t - a.jump : 9, b = { ...a }; if (j < .5) b.y -= Math.round(Math.sin(j * 2 * Math.PI) * 8)
      a.o ||= a; Object.assign(tmp(a), b); H.heroart.draw(ctx, emi, tmp(a)); if (a.pie) pieArt(ctx, Math.round(a.x + a.dir * 13) - 12, Math.round(a.y) - 20); if (a.wash) bucket(ctx, emi, a.x + 22, a.y) } }
    if (hall) { // de echte schatzaal van dit beeld, twee keer zo dichtbij
      if (cur.i > 1) people(); return zoom(ctx, emi, 320, 152)
    }
    asVillage = S().phase; S().phase = 'intro'; queueMicrotask(unVillage) // de lichtlaag moet dit beeld als het dorp zien, niet als de kerker
    H.lights.length = 0; emi.clearRect(0, 0, 640, 360); const st = { alarm: 0, broken: {} }; H.village.draw(ctx, emi, CAM, H.t, st); people(); if (g.x > 0) { H.gloopart.draw(ctx, emi, g); if (dance) { const p = Math.round(Math.abs(Math.sin(H.t * 4)) * 2), y = topOf(g) - 13 - p; ctx.drawImage(ownHat(), Math.round(g.x) - 19, y) } }
    for (const f of fly) if (!f.done) { const k = H.ease(f.t), x = H.lerp(f.x0, f.a.x, k), y = H.lerp(f.y0, f.a.y - 24, k) - Math.sin(k * Math.PI) * 46; H.hatart.draw(ctx, f.id, Math.round(x), Math.round(y), { emi, rot: Math.sin(k * Math.PI) * .8 }) }
    safe(() => H.village.drawFront(ctx, emi, CAM, H.t, st)); if (cur.kind === 'give' && cur.i < 3) zoom(ctx, emi, cur.i ? 160 : 168, 150)
    if (dance) for (let i = 0; i < 40; i++) { const u = (H.t * (.05 + H.hash(i) * .05) + H.hash(i + 60)) % 1, x = Math.round(H.hash(i + 20) * 640 + Math.sin(H.t * 2 + i) * 8), y = Math.round(u * 300), c = ['#ffd257', '#ff7a66', '#8fe06a', '#63d3e8', '#d0aaff'][i % 5]; ctx.fillStyle = c; ctx.fillRect(x, y, 2, 2 - (i & 1)); emi.globalAlpha = .35; emi.fillStyle = c; emi.fillRect(x, y, 2, 2 - (i & 1)); emi.globalAlpha = 1 }
  }
  function zoom(ctx, emi, x0, y0) { // twee keer zo dichtbij
    buf ||= H.mk(320, 180); buf2 ||= H.mk(320, 180); buf.clearRect(0, 0, 320, 180); buf2.clearRect(0, 0, 320, 180); buf.drawImage(ctx.canvas, x0, y0, 320, 180, 0, 0, 320, 180); buf2.drawImage(emi.canvas, x0, y0, 320, 180, 0, 0, 320, 180)
    ctx.globalAlpha = emi.globalAlpha = 1; emi.clearRect(0, 0, 640, 360); ctx.drawImage(buf.canvas, 0, 0, 640, 360); emi.drawImage(buf2.canvas, 0, 0, 640, 360); for (const l of H.lights) { l.x = (l.x - x0) * 2; l.y = (l.y - y0) * 2; l.r *= 2 }
  }
  const tmps = new Map(), tmp = a => { let t = tmps.get(a.o); if (!t) { if (tmps.size > 40) tmps.clear(); tmps.set(a.o, t = {}) } return t }
  const topOf = g => { const s = 30 + (C(g.level || 1, 1, 10) - 1) * 22 / 9; return Math.round(g.y - s * .78) }
  function bucket(ctx, emi, x, y) { x = Math.round(x); const r = (a, b, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(x + a, y + b, w, h) }; r(-12, -14, 24, 14, '#3a1f33'); r(-11, -13, 22, 12, '#a4693f'); r(-11, -13, 6, 12, '#cf935a'); r(6, -13, 5, 12, '#74452f'); r(-11, -10, 22, 1, '#c9d2e6'); r(-11, -4, 22, 1, '#c9d2e6'); for (let i = 0; i < 6; i++) { const b = Math.round(Math.sin(H.t * 2 + i * 2) * 1.5); r(-11 + i * 4, -17 + b, 4, 4, i % 2 ? '#ffffff' : '#d8eeff') } for (let i = 0; i < 6; i++) { r(18, -2 - i * 3, 16, 2, '#fff4dc'); r(20, -i * 3, 12, 1, '#b9a3b4') } }

  // ---------- in de wereld: wie je opsloot of aannam, zie je hangen ----------
  const G2 = new Map(), guest = (id, x, y) => { let h = G2.get(id); if (!h) G2.set(id, h = actor(id, x, { boss: true })); h.x = x; h.y = y; h.dir = Math.sin(H.t * .4 + x) > 0 ? 1 : -1; return h }
  function hang(ctx, emi, id, x, cage) { const sw = Math.round(Math.sin(H.t * .9 + x) * 1.4), X = x + sw, top = 116, h = 56, w = 44; for (let y = 108; y < top; y += 3) { ctx.fillStyle = y & 1 ? '#7c89ac' : '#2a1c3c'; ctx.fillRect(x + Math.round(sw * (y - 108) / 12) - 1, y, 2, 2) }
    if (cage) { cageArt(ctx, X - 22, top, w, h); clipIn(ctx, X - 20, top + 2, 40, h - 6); clipIn(emi, X - 20, top + 2, 40, h - 6) } else { ctx.fillStyle = '#3a1f33'; ctx.fillRect(X - 22, top + h - 5, 44, 5); ctx.fillStyle = '#b0693c'; ctx.fillRect(X - 21, top + h - 4, 42, 2); ctx.fillStyle = '#d9a05c'; for (const q of [-20, 19]) for (let y = 0; y < h - 5; y += 3) ctx.fillRect(X + Math.round(q * y / (h - 5)), top + y, 1, 2) }
    H.heroart.draw(ctx, emi, guest(id, X, top + h - 5)); if (cage) { ctx.restore(); emi.restore(); emi.globalCompositeOperation = 'destination-out'; cageArt(emi, X - 22, top, w, h, true); emi.globalCompositeOperation = 'source-over'; cageArt(ctx, X - 22, top, w, h, true) } H.light(X, top + 24, 54, [1, .85, .65], .5) }
  function drawWorld(ctx, emi) {
    const s = S(); if (!s) return; if (cur?.k === 'end' || cur?.k === 'credits' && snap) return safe(() => drawEnd(ctx, emi))
    if (!/prep|night|reward|over|win/.test(s.phase) || !s.story?.flags) return; const f = s.story.flags, n = s.night
    if (n < 13 && f.pip_jail) hang(ctx, emi, 'pip', 522, true); if (n >= 13 && n < 19) { if (f.mage_jail) hang(ctx, emi, 'mage', 522, true); if (f.mage_hired) hang(ctx, emi, 'mage', 522, false) }
  }

  // ---------- lopen ----------
  function update(dt) {
    const s = S(); if (!s || !root) return; mount(); if (asVillage) unVillage()
    if (active) {
      if (s !== S0 || s.phase !== phase0) { finish(); return }
      H.paused = true; cur.t += dt
      if (cur.k === 'talk' && cur.n < cur.text.length) { cur.n = Math.min(cur.text.length, cur.n + dt * 55); typed() } else if (cur.k === 'card' && cur.t > 2.5) next(); else if (cur.k === 'end') endStep(dt); else if (cur.k === 'choice' && cur.done && cur.t > 1.75) next()
      return
    }
    barkStep(dt); if (s.phase !== 'prep' && s.phase !== 'win' || !fl('on')) return
    const l = todo(s); if (l.length) { const m = document.querySelector('#mods .modal'); if (!m || m.querySelector('[data-a=news]')) begin(l); return }
    if (s.phase === 'prep') mageMove()
  }
  function key(e) {
    if (!active) return false; if (e.ctrlKey || e.metaKey || e.altKey || /^F\d+$/.test(e.key)) return false; const k = e.key.toLowerCase(); if (k === 'tab') return true; e.preventDefault(); if (e.repeat) return true
    const on = document.activeElement?.closest?.('[data-st]')
    if (cur?.k === 'choice') { if (k === '1' || k === '2') { selOpt(k - 1); choose(k - 1) } else if (/^(arrowleft|a|q)$/.test(k)) selOpt(0); else if (/^(arrowright|d)$/.test(k)) selOpt(1); else if (k === ' ' || k === 'enter') { if (on) act_(on.dataset.st); else if (cur.sel >= 0) choose(cur.sel); else selOpt(0) } return true }
    if (k === 'escape') skip(); else if (k === ' ' || k === 'enter' || k === 'arrowright') { if (on) act_(on.dataset.st); else go() } return true
  }
  const mount = () => { if (!E.d.isConnected) root.append(E.d) } // de UI vult #ui pas na ons
  const act_ = a => { if (a === 'skip') skip(); else if (a === 'go') go(); else if (a.startsWith('pick:')) choose(+a.slice(5)) }
  function init() {
    root = document.getElementById('ui'); const d = document.createElement('div'); d.id = 'story'; d.innerHTML = '<div class="st-bark" style="display:none"><span></span></div><div class="st-box" role="dialog" aria-live="polite"></div>'; E = { d, bark: d.children[0], box: d.children[1] }
    for (const t of ['pointerdown', 'pointerup', 'contextmenu']) E.box.addEventListener(t, e => { e.stopPropagation(); if (t === 'contextmenu') e.preventDefault() })
    E.box.addEventListener('click', e => { e.stopPropagation(); if (!active) return; const b = e.target.closest('[data-st]'); if (b) act_(b.dataset.st); else go() })
    H.on('introEnd', () => { S().story.flags.on = 1 })
    H.on('nightStart', () => { if (active) finish(); night = { esc: [], bites: 0, boss: null }; said.clear(); barkT = 3 })
    H.on('heroEscape', ({ h }) => { if (night && h && !h.boss && !h.summoned) night.esc.push(h.name) }); H.on('bite', ({ hit, auto }) => { if (night && hit && !auto) night.bites++ })
    H.on('bossSpawn', ({ h }) => { if (night) night.boss = Object.keys(WHO).find(k => WHO[k][0] === h.type) || null })
    H.on('nightEnd', ({ win, stars }) => { const s = S(), old = s.story.flags.last, f = win ? old?.n === s.night ? old.fails || 0 : 0 : (old?.n === s.night ? old.fails || 0 : 0) + 1; s.story.flags.last = { n: s.night, win: !!win, stars: stars || 0, fails: f, tries: s.tries, esc: night?.esc.slice(-3) || [], bites: night?.bites || 0, boss: night?.boss || null, traps: s.traps.filter(Boolean).length }; night = null; safe(() => H.sim.save()) })
  }

  // scene(id): 'n7', 'c2', 'boss6', '?pip', 'loss', 'endtalk', 'ending', 'credits', of 'slot' voor het hele einde. Speelt altijd, ook als hij al gezien is.
  H.story = { init, update, key, drawWorld, mod, cast, skip, get active() { return active }, get now() { return cur && { id: cur.id, k: cur.k, i: cur.i } }, scene: id => begin(id === 'slot' ? ['endtalk', '?end', 'ending', 'credits'] : [].concat(id), true), chapterCard: n => begin(['c' + n], true),
    _test: { NIGHT, BOSS, CH, CHAP, LOSS, ENDT, SHOUT, END, PLAN, todo: () => todo(S()), lines: linesOf, choose, go, bark: () => { barkT = 0 } } }
})()
