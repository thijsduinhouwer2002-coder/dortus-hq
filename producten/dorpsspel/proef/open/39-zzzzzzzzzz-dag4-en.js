// Versie D, dag 4: vragen, briefjes, hints en klussen in de vorm van dag 2 en 3. De verhaallijn zelf staat in src/39-werkdagen9c-en.js (D.GESPREK.vrij4).
// Alles hieronder is VOORLOPIG, nog niet langs de schrijver. Nergens zegt iemand uit zichzelf wat Bun 's nachts doet. De vergissing van Piffle ("At four") is expres
if (D.GESPREK.vrij4) {
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, dot: DO, hank: HA, otis: OT } = D.NAMEN_EN, V = D.GESPREK.vrij4, Y = D.DAG23_EN;
const MOE = `Why is ${BO} so tired?`;
D.DAG4_EN = {
  // iedereen kun je naar Bun vragen. Wat ze zeggen is een vermoeden, een uitvlucht of een verwijzing
  zeg: {
    vraagkaat: [['kaat', 'Maybe he took a second job. How should I know what he does at night?'], ['kaat', 'Maybe he should go to bed.']],
    vraagmina: [['mina', 'I\'m not supposed to...'], ['mina', 'I mean, I don\'t know.']],
    vraagprul: [['prul', 'How would we know? At four in the morning, we are asleep.'], ['gloop', 'I didn\'t say anything about four.'], ['prul', 'Nobody did. Good day.']],
    vraagtruus: [['truus', 'He bought oil. Said something was squeaking.'], ['gloop', 'What was squeaking?'], ['truus', 'He didn\'t say. He was asleep.']],
    vraagsjaan: [['sjaan', `I don't know, hon. I sleep like a barrel. ${OT} is the one who sits out there all night, playing himself.`]],
    vraagotis: [['otis', 'He forgot his own hat this morning. It was on his head.']],
    vraaghank: [['hank', 'Retired? He\'s much too young for that.']],
    vraagdot: [['dot', 'He pays me with very small coins lately. A whole bowl of them.'], ['dot', 'I didn\'t ask. I just counted them. Twice.']],
    vraagivo: [['ivo', 'How would I know who\'s out at night? I mean, I\'m in bed.']],
    vraagnell: [['nell', 'He fell asleep against the graveyard wall yesterday. I put a daisy on him. Just in case.']],
    vraagcora: [['cora', 'My goats sleep four hours a night. Bet he sleeps less.'], ['cora', 'He brought them a whole bag of crusts yesterday. Wouldn\'t take a penny for it.']],
    vraaglou: [['lou', 'When I stop playing, it never gets really quiet. Somebody\'s always walking around.'], ['lou', 'I don\'t look. It\'s not polite.']],
    vraagvera: [['vera', 'It was a clear night. So we had dew this morning.'], ['vera', 'It was so pretty. And then half the village walked through it, behind the bakery.']],
    vraagteun: [['teun', 'Is he? I hadn\'t noticed. I was resting my eyes...']],
    vraagriek: [['riek', 'He was already yawning when he was six, dear. But not like this.']],
    bolvroeg: [['bol', 'At four. No, later. I meant later.']],
    kaatbol: [['kaat', 'We bake our own. Can\'t you smell it?']],
    sjaanoven: [['sjaan', 'It\'s delicious, hon. And there\'s never any smoke coming from her chimney. Isn\'t that clever?']],
    teunslaapt: [['teun', 'I never sleep on the job.'], ['gloop', 'Your eyes are closed.'], ['teun', 'That\'s how I listen to the mill.']],
    prulontbijt: [['prul', 'No. A mayor never eats yesterday\'s bread.']],
    truuskalender: [['truus', 'I circle a lot of days.'], ['gloop', 'It\'s the only one.'], ['truus', 'Then I\'m not done yet.']]
  },
  knop: { vraag4: MOE, bol: 'Why are you so tired?', bolzak: 'Who are the paper bags for?', bolvroeg4: 'What time do you get up?', otis: 'How did you sleep?', otisfeest: 'What did you see the night of the party?', hank: 'What are you carrying?', prulontbijt: 'Is that your breakfast?', kaatbol: `Do you buy your bread from ${BO}?`, sjaanoven: `How do you like ${KA}'s bread?`, teunslaapt: 'Are you asleep?', truus: 'Anything special today?', mina4: 'What\'s that on your sleeve?',
    denk: 'I think I know why you\'re so tired.' },
  // betrapt met een briefje. Dezelfde zinnen als in het oude gesprek
  betrapt: { prul: [['gloop', 'There\'s an old crust on your papers.'], ...V.prul.slice(2)], kaat: V.kaat, teun: V.teun.slice(3), bol: [['gloop', 'Then who are these paper bags for?'], ...D.RAAR.zakken.na.bol.slice(1)], truus: [['gloop', 'You circled today on your calendar.']] },
  // wat Gloop ziet als je ergens naar kijkt, en wat er op het briefje komt
  zie: { wekker: V.wekker, luik: V.luik, prul: [['gloop', `There's an old crust on ${PR}'s papers. It's lying on a paper bag.`]], kaat: [['gloop', 'There\'s a chicken in this oven. It looks comfortable.'], ['gloop', 'And there\'s a paper bag on the table.']], tafel: [['gloop', 'There\'s a paper bag on the table.'], ['gloop', 'And a chicken in the oven behind it. It looks comfortable.']], teun: [['gloop', 'There\'s a paper bag in his pocket, with mocha crumbs on it.']], kalender: V.truuskalender },
  ding: { wekker: `${BO}'s alarm clock is set for 3:55.`, luik: 'A little hatch behind the bakery. There\'s a bowl of coins next to it.', prulkorst: `An old crust on ${PR}'s desk, on a paper bag.`, kaatoven: `A chicken in ${KA}'s oven, and a paper bag on her table.`, teunzak: `A paper bag in ${TE}'s pocket, with mocha crumbs.`, kalender: `${TR} circled today on her calendar.`, hand: 'A left hand that smells of smoke: "If Gloop leaves, I\'d have work again."' },
  kijk: { prul: 'look at the desk', kaat: 'look in the window', tafel: 'look at the paper bag', teun: 'look at the paper bag', wekker: 'look in the window', luik: 'look at the hatch', kalender: 'look at the calendar' },
  vraag: `Why can't ${BO} stay awake?`, antwoord: 'The hatch, at four in the morning', open: `I still don't know why ${BO} is so tired.`,
  begin: `He fell asleep standing up. Why is ${BO} so tired? Somebody must have noticed something.`, // Gloop, als Bun met zijn broodjes weg is: dit is de vraag van vandaag
  ochtend0: `There are rolls all over the square. I should help ${BO} first.`, // je zag hem nog niet
  ochtend: `${BO} fell asleep standing up. I should help him first.`,
  // hints: wat Gloop denkt
  hint: { ruik: 'It smells like bread out there.', wek: `${BO} is asleep in the middle of the square.`, rapen: `${BO}'s rolls are all over the square.`, geef: `${BO} would like his rolls back.`,
    vier: `Why is ${BO} so tired? I could look in the bakery window.`, otis: `Why is ${BO} so tired? ${OT} was up all night. He might have heard something.`, stilte: 'Somebody here has one of those paper bags. I should look around.', stil: { prul: `Somebody's keeping ${BO} up at night. I haven't looked at ${PR}'s desk yet.`, kaat: `Somebody's keeping ${BO} up at night. I haven't looked in ${KA}'s kitchen yet.`, teun: `Somebody's keeping ${BO} up at night. ${TE}, maybe? He's at the mill.` }, luik: 'There\'s a little hatch behind the bakery.', verder: `That wasn't it. I should find out a little more first.`, zeg: `I know enough. I should tell ${BO} what I think.`,
    raam: 'There\'s still a light on in the bakery.', deur: 'I could slip under the bakery door.', klok: 'That alarm clock would wake him up. It has to go in my belly.', muts: `They only come for ${BO}. His hat and mitts are on the hook.`, gat: 'It\'s almost four. I should open the hatch.', hang: 'His hat and mitts go back on the hook.', zet: 'His alarm clock goes back where it was.', eruit: 'It\'s almost morning. I should go.', binnenuit: 'I should go back outside.' },
  praat: { bol: ['I put salt in the cookies yesterday.', 'Mind the flour. It gets everywhere.'] }, // als er niets nieuws meer is
  nogl: 'There\'s still a light on in the bakery. I\'d like to know why first.', // bij het bed, als je er nog niet was
  noglweet: `There's still a light on in the bakery. Maybe I can let ${BO} sleep for once.`, // hetzelfde, maar Bun vertelde het je al
  // wat je overdag uitzocht heb je 's avonds nodig
  weinig: `If ${BO} wakes up and finds me in his bakery tonight, what do I say? I should find out more first.`, nietin: `If ${BO} wakes up and finds me in there, what do I say? I don't know enough yet.`,
  terug: { knop: 'Go back to this afternoon, and look around.', slaap: 'Go to sleep.', vraag: `I still don't know why ${BO} is so tired.`, dag: 'It\'s still light out. I should look around some more.' },
  avond: 'There\'s still a light on in the bakery.', om: `As long as all they see is a mitt, I'm ${BO}.`, hand: 'You wrote down what that hand said.',
  slot: { klaar: `You know why ${BO} can't stay awake.`, open: `You still don't know why ${BO} is so tired.` }
};
Object.assign(Y.knop, { vraag4: MOE, deeg: 'Do you need help in the bakery?', papier: 'Can I carry those for you?', bolzak: D.DAG4_EN.knop.bolzak });
Object.assign(Y.later, { deeg: 'That\'s okay. I\'ll ask again if I wake up.', papier: 'Fine. I\'ll just stand here with them.' }); Object.assign(Y.nogeens, { deeg: 'I still need that flour. Would you get it after all?', papier: 'Still dry. For now. Will you take them?' }); Object.assign(D.OPEN_EN.nogeens, Y.nogeens);
Object.assign(Y.stuurt, { deeg: [['sjaan', `${BO} fell asleep on his flour, hon. I think he needs some help.`], ['kaat', `${BO}'s out of flour. He told me twice. He'd forgotten the first time.`]], papier: [['dot', `${HA} is standing in the harbor with a lot of paper bags. Next to all that water. It makes me nervous.`]] });
Y.vraag[4] = D.DAG4_EN.vraag;
Object.assign(Y.opnieuw, { prulontbijt: 'A mayor never eats yesterday\'s bread.', kaatbol: 'We bake our own.', teunslaapt: 'I never sleep on the job.', bolmand: 'Nobody needs a bag. Everybody has a basket.', truusdag: 'No. Ordinary day.' });
}
