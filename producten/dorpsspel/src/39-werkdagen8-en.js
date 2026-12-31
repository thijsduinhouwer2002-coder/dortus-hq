// DAG 2, VRIJ: "Who brought my blanket back?", 25 december. Direct in het Engels geschreven, er is geen Nederlandse versie. Inhoud: inhoud/bouwklaar/VRIJE-DAG-2.md.
// Laden NA engels/proefdag-en.js. Namen komen uit D.NAMEN_EN, Teun en Riek komen er hier bij. Nog niet goedgekeurd door Thijs.
// Vorm als dag 1: [wie, zin, [[knop, 1 of 0, antwoord, vlag], ...]]. Een 0 is een antwoord dat Truus nooit zou geven. `...weet` speelt als je het andere spoor van dat paar al hebt.
// Een "rode" kat heet in het Engels orange. Teken hem gerust zoals hij is.
// De namen van Teun en Riek staan in 03-taal-en.js.
if (D.TAAL === 'en')
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, riek: RI } = D.NAMEN_EN;

D.GESPREK.vrij2 = {
  // ---- DE OCHTEND. Gloop alleen
  wakker: [['gloop', 'It\'s cold. Where\'s my blanket?']],
  deken: [['gloop', 'There it is. It\'s folded, with a string around it.']],
  // van dichtbij, elk los aan te wijzen
  dekenmeel: [['gloop', 'There\'s white powder in the folds. It feels rough.']],
  dekenharen: [['gloop', 'Orange hairs. I don\'t have any hair.']],
  dekenknoop: [['gloop', 'What a strange knot. The string goes around three times.']],
  dekenhoek: [['gloop', 'This corner is wet, and it\'s torn.']],
  dekenmee: [['gloop', 'I\'ll take it with me. Someone must know something.']],

  // ---- DE SPOREN
  bolmeel: [['gloop', 'Do you know what this powder is?'], ['bol', 'That\'s flour. But it\'s not from my kitchen, it\'s much too coarse.'], ['bol', 'I sift everything. If I baked with that, you\'d break a tooth.']],
  bolmeelweet: [['gloop', 'Is that your flour, by the back door?'], ['bol', 'It\'s too coarse to be mine. I sift everything before I bake with it.']],
  meelspoor: [['gloop', 'This is the same rough powder that\'s on my blanket.'], ['gloop', `It goes from ${BO}'s back door to the path to the fields.`]],
  meelspoorweet: [['gloop', 'There\'s that coarse flour again.'], ['gloop', `It goes from ${BO}'s back door to the path to the fields.`]],
  kat: [['gloop', 'An orange cat, asleep on an empty cart.'], ['gloop', 'Those are the hairs on my blanket.']], // de kat slaapt door, op de kar bij het begin van de akkers
  mina: [['gloop', 'Do you know whose orange hairs these are?'], ['mina', 'The orange cat\'s. There\'s only one.'], ['mina', 'He never walks here. He rides in on a cart, and then he looks at you like he walked.'], ['gloop', 'Whose cart?'], ['mina', 'No idea. He\'s always here before I\'m awake.']],
  minaweet: [['gloop', 'Does that orange cat ever come to the village?'], ['mina', 'Yes, but he never walks. He rides in on a cart, like a king.']],
  // Riek. riekhallo komt altijd eerst, één keer, wat je haar ook vraagt
  riekhallo: [['riek', 'Is somebody there?'], ['gloop', 'It\'s me, Gloop.'], ['riek', 'So that\'s what I heard. My eyes are bad, but nobody else squelches like that.'], ['riek', `Does my daughter know you're here? ${KA} worries about everything.`]],
  riek: [['gloop', 'Can you tell me anything about this knot?'], ['riek', 'Let me feel it. Three times around, and pulled very tight.'], ['riek', 'I know hands like that. They got tired of heavy sacks popping open halfway up the stairs.'], ['gloop', 'Do you know who tied it?'], ['riek', 'Someone with strong hands. But my daughter has those too, so that doesn\'t help you much.']],
  riekweet: [['gloop', `${SJ} has a sack with this same knot.`], ['riek', 'Let me feel that string, dear. Yes. Nobody ties it this tight for fun. That\'s from heavy sacks, day in, day out.']],
  zak: [['gloop', 'This sack has the same knot as the string on my blanket.'], ['sjaan', 'Do you know how to open it, hon? I always end up cutting it.']],
  zakweet: [['gloop', `That's the knot ${RI} told me about. The one for heavy sacks.`], ['sjaan', 'Is that what it\'s for? And I\'ve been cutting it open all this time?']],

  // ---- TEUN. `teun` komt altijd eerst, ook als je alle sporen al hebt. Hij slaapt staand tegen zijn molen
  teun: [['teun', 'Huh? What? I\'m awake!'], ['gloop', `${TE}, you were asleep. Standing up.`], ['teun', 'Oh, it\'s you, Gloop. Is your blanket dry yet?'], ['gloop', 'Almost. One corner is still wet.'], ['teun', 'Good. That\'s good.'], ['gloop', 'Do you know who brought it back?'], ['teun', 'Brought what back? Sorry, I\'m still half asleep...']],
  // nog geen twee sporen
  teunnog: [['gloop', 'Are you sure you don\'t know who brought my blanket back?'], ['teun', 'No, no. I mean, yes. I\'m sure.']],

  // ---- "WAS JIJ HET?" Gloop vraagt steeds hetzelfde. Eén antwoord per mens
  vraagtruus: [['gloop', 'Did you bring my blanket back?'], ['truus', 'Nope. Not me.']],
  vraagbol: [['gloop', 'Did you bring my blanket back?'], ['bol', 'Me? No. And I\'m not allowed to say who did.'], ['gloop', 'So you know who it was?'], ['bol', 'I have to go check on my oven.']],
  vraagkaat: [['gloop', 'Did you bring my blanket back?'], ['kaat', 'No. But if I\'d found it, I would have. I\'m not a monster.'], ['kaat', 'That came out wrong.']],
  vraagmina: [['gloop', 'Did you bring my blanket back?'], ['mina', 'No. I would have kept it. You could make a really good tent out of that.']],
  vraagprul: [['gloop', 'Did you bring my blanket back?'], ['prul', 'That depends. Will there be a thank-you speech?'], ['gloop', 'No.'], ['prul', 'Then it was not us.']],
  vraagsjaan: [['gloop', 'Did you bring my blanket back?'], ['sjaan', 'No, hon. If I had, I\'d have put it on your tab.']],
  vraagriek: [['gloop', 'Did you bring my blanket back?'], ['riek', 'No, dear. I would have checked it for holes first.']],

  // ---- BOL ZEGT HET NIET TEGEN GLOOP. boldicht: Teun heeft het toegegeven. boldichtlos: nog niet
  boldicht: [['gloop', `Where was my blanket? ${TE} says you know.`], ['bol', 'I do. But I\'m not telling you. You\'d only worry.'], ['gloop', 'I\'m worried now.'], ['bol', `Sorry. I'd tell ${TR}, because she never passes anything on. Maybe I'll see her at the inn tonight.`]],
  boldichtlos: [['gloop', 'Do you know anything about my blanket?'], ['bol', 'Yes. But I\'d rather not tell you. Sorry.'], ['gloop', 'Who would you tell?'], ['bol', `${TR}. She never passes anything on. Maybe I'll see her at the inn tonight.`]],

  // ---- KLUSSEN
  // Kaat, kolen. kaathok ervoor als het hok is uitgelegd (kippen.verteld)
  kaathok: [['kaat', `I told ${MI} about the henhouse. She laughed for five minutes.`]],
  kaat: [['kaat', 'My cabbages need water, and I\'ve been walking to the well since six. What if it doesn\'t rain this week?'], ['gloop', 'I can drink the water there and spit it out here.'], ['kaat', 'Fine. But if anyone asks, we used a bucket.']],
  minaput: [['mina', 'I can walk all the way around the edge. Don\'t tell Mom.']],
  minaputklaar: [['mina', 'I did that on purpose.']], // nadat Gloop haar opving
  kaatvijver: [
    ['kaat', 'What were you doing by the well?', [
      [`${MI} was walking on the edge.`, 1, 'And you stood there to catch her.', 'put.rand'],
      ['Making sure nobody got hurt.', 1, 'Nobody. You mean my daughter.', 'put.mis'],
      [`You should ask ${MI}.`, 1, 'So she was up on the edge again.', 'put.vraag']]],
    ['kaat', `Once was enough. That day ${MI} fell in the pond, I had my back to the water. You heard her. I didn't.`],
    ['kaat', 'You saved her life. And then I see you smash up the square. How can that be the same Gloop?']],
  kaatklaar: [['kaat', 'Every single cabbage is wet. That\'s the best news I\'ve had all week.']],
  // Bol, bakkerij. Alleen als je op dag 1 al bij hem bakte. Anders speelt `bol` van dag 1
  bolwerk: [['bol', 'The cookies are all gone. Could you help me bake more?'], ['gloop', 'What do I do?'], ['bol', 'Swallow everything, and shake. I\'ll stand by the window, in case someone looks in.']],
  bolwerkklaar: [['bol', `I'm going to the inn tonight. I hope ${TR} is there, because I need to talk to someone.`], ['gloop', 'You can talk to me.'], ['bol', 'Not about this. It\'s about you.']],
  // Riek, boomgaard
  riekappels: [['riek', 'Could you give that tree a push? I can smell the apples, but I can\'t see where they land.']],
  riekappelsklaar: [['riek', `That's plenty of apples. ${KA} will say it's too many, but she'll eat them.`], ['gloop', 'Aren\'t you afraid of me?'], ['riek', 'Why would I be? To me, you\'re a pink blur that says good morning. The other blurs just walk by.']],

  // ---- DE AVOND
  sjaandeur: [['sjaan', 'Not tonight, hon. If you come in, they all go home.'], ['gloop', `Is ${BO} in there?`], ['sjaan', `In the corner. He's hoping ${TR} comes by, but it's late for her.`]],
  sjaanna: [['sjaan', `Not tonight, hon. But you just missed ${TR}.`], ['gloop', `Did she talk to ${BO}?`], ['sjaan', 'He did the talking. He looks a lot better now.']], // je zat al als Truus bij Bol, en klopt daarna als jezelf aan
  minaraam: [['mina', `Psst! ${SJ} won't let you in, will she?`], ['gloop', 'No.'], ['mina', `She'd let ${TR} in. ${TR}'s headscarf is on a hook at the forge.`], ['mina', `If you put that on, they'll think you're ${TR}. Nobody in there looks very closely.`], ['gloop', 'Isn\'t that stealing?'], ['mina', `It's borrowing, if you put it back. And ${TR} is always asleep by ten.`]],
  doek: [['gloop', `${TR}'s headscarf. I'll put it back tonight.`]],
  doekom: [['gloop', `${TR} doesn't say much. So I shouldn't either.`]],
  // buiten, vóór de herberg. Hier kan niets misgaan, ook niet met het rare antwoord
  prulbuiten: [['prul', `Good evening, ${TR}. You are up late.`, [
    ['Yep.', 1, 'Always nice talking to you.', 'pb.ja'],
    ['(Say nothing.)', 1, 'We will take that as a good evening.', 'pb.niks'],
    [`Good evening, ${PR}!`, 1, 'You said it back. We are going to write that down.', 'pb.groet']]]],
  // binnen. Kaat is er niet
  stamtafel: [
    ['sjaan', `${TR}! Sit down. Warm milk, as always.`],
    ['sjaan', 'Not on that stool, though. I\'m keeping it for Gloop.', [
      ['He\'s not allowed in.', 1, 'I know. I\'m the one who has to tell him.', 'st.binnen'],
      ['It\'s just a stool.', 1, 'It\'s his stool. He\'s been sitting on it for eight years.', 'st.kruk'],
      ['(Say nothing.)', 1, 'Don\'t look at me like that. I\'m not happy about it either.', 'st.niks']]],
    ['prul', 'It is quiet here without him. He always laughed at our jokes.'],
    ['sjaan', 'He told me he was just being polite.'],
    ['prul', 'Oh.'],
    ['prul', 'We still miss it.', [
      ['Then tell him.', 1, 'We are the mayor. We cannot miss someone we might vote out.', 'st.zeg'],
      ['Hm.', 1, `Thank you, ${TR}. That helps.`, 'st.hm'],
      ['He misses you too.', 1, 'Did he say that? No, do not tell us. We still have to run that vote.', 'st.hij']]],
    ['sjaan', `${BO}'s in the corner. Go sit with him, he's been watching the door all night.`]],

  // NACHT 1 in het Engels, tegen "Truus". Vervangt voor de vrije versie w3.nacht en raar. Na drie keer 0: nachtbuiten
  nacht: [
    ['bol', `${TR}! I was hoping you'd come. I kept a chair for you.`, [
      ['Hm.', 1, 'I\'m glad to see you too.', 'n.hm'],
      ['How sweet of you!', 0, `Sweet? Are you feeling all right, ${TR}?`],
      ['I can see that.', 1, 'Yes. Well. It\'s a good chair.', 'n.stoel']]],
    ['bol', 'I haven\'t forgotten about that oven door. I still owe you.', [
      ['You sure do.', 1, 'I\'ll pay you tomorrow. Or the day after.', 'n.schuld'],
      ['Oh, forget about it.', 0, 'Forget about it? You wrote it on the wall of your forge.'],
      ['You know how much.', 1, 'Four coins, yes. I was hoping you\'d forgotten.', 'n.vier']]],
    { als: 'bol.bang1', dan: [['bol', 'Gloop asked me if I was afraid of him. I said yes, right to his face.']] },
    { als: 'bol.gebakken', dan: [['bol', 'He helped me in the bakery. For a while, it was just like before.']] },
    ['bol', 'I have to tell someone. It\'s about Gloop\'s blanket, and about the night of the party.']],
  // twee knoppen, in elke volgorde. Na de eerste staat alleen de andere er nog
  nachtkeuze: { deken: 'Start with the blanket.', feest: 'Start with the party.', dekenna: 'What is it?', feestna: 'What is it?' },
  nachtdeken: [
    ['bol', `${TE} found Gloop's blanket this morning, when he was bringing me flour. It was in the middle of the square.`],
    ['bol', 'He took it to Gloop\'s door before anyone could see it.'],
    ['bol', `Please don't tell ${KA}. She'll think Gloop was out there again, and she'll never sleep.`, [
      ['I don\'t gossip.', 1, 'I know. That\'s why I\'m telling you.', 'n.zwijg'],
      ['Hm.', 1, 'Thank you.', 'n.zwijg2'],
      ['Ooh, wait till she hears!', 0, `${TR}! You've never gossiped in your life!`]]]],
  nachtfeest: [
    ['bol', 'Can I tell you something strange about that night?', [
      ['No.', 1, 'Well, I\'m going to anyway.', 'n.nee'],
      ['(Say nothing.)', 1, 'I\'ll take that as a yes.', 'n.stil'],
      ['Yes, please! I love stories!', 0, 'You do? Since when?']]],
    ['bol', 'Gloop didn\'t say good evening.'],
    ['bol', 'He says it to everyone. Even to the ducks. And that night, not a word.'],
    ['bol', 'My uncle used to sleepwalk. He\'d look right through us. I hope it was something like that.']],
  nachtslot: [['bol', `Thanks, ${TR}. You hardly say a thing, and I always feel better.`]],
  nachtbuiten: [['bol', `You're not yourself tonight, ${TR}. Go home and get some sleep.`]],
  // GEDACHTEN van Gloop, niemand hoort ze. Toon ze anders dan gewone zinnen
  fout1: [['gloop', `Would ${TR} say that? I don't think so.`]], fout2: [['gloop', `Shorter. ${TR} always keeps it short.`]],
  buiten: [['gloop', 'I still don\'t know where it was.'], ['gloop', 'I could go back in, and say less this time.']],
  buitenweet: [['gloop', `I was talking too much for ${TR}.`], ['gloop', 'I could go back in, and say less this time.']], // als je het van de deken al weet
  doekterug: [['gloop', 'Back on its hook. So it was borrowing.']],
  slapen: [['gloop', `Good night, ${BO}.`]] // zacht, vanuit zijn hol onder de herberg
};

// VERTELLEN AAN TEUN. Zelfde vorm als D.ONTKNOPING.kippen. Kan na `teun` en twee van de drie sporen.
// Vraag 1 heeft altijd minstens één goede knop: met twee sporen heb je haren of knoop. `droog` heeft iedereen.
D.ONTKNOPING.deken = {
  begin: [['gloop', `${TE}, I think you brought my blanket back.`]],
  vragen: [
    { id: 'wie', vraag: ['teun', 'Me? What makes you think that?'], dus: [['teun', 'All right. Maybe it was on my cart. And maybe that\'s my string.']] },
    { id: 'wist', vraag: ['teun', 'But anyone can borrow my string. Who says I knew anything about your blanket?'], dus: [] }
  ],
  aanwijzing: {
    kat: { past: 'wie', knop: 'The orange cat sleeps on a cart', zeg: 'There were orange hairs on my blanket. And there\'s an orange cat asleep on the cart by the fields.', goed: 'That\'s my cart. And he does shed a lot...' },
    mina: { past: 'wie', knop: `${MI} told me about the orange cat`, zeg: 'There were orange hairs on my blanket. The orange cat only comes to the village on a cart.', goed: 'On my cart, yes. He won\'t walk...' },
    riek: { past: 'wie', knop: `${RI} recognized the knot`, zeg: `${RI} felt the knot. It was tied by someone who lifts heavy sacks all day.`, goed: 'She could tell that from a piece of string? I should have used a bow...' },
    zak: { past: 'wie', knop: `${SJ} has a sack with this knot`, zeg: `There's a sack with the same knot behind the inn. ${SJ} always cuts it open.`, goed: 'She cuts it? But that\'s good string...' },
    bolmeel: { knop: 'There was coarse flour on it', zeg: `There was flour on my blanket. ${BO} says it's too coarse to be his.`, fout: 'It\'s coarse when it leaves my mill, yes. But after that, it goes all over the village...' },
    meelspoor: { knop: 'I found a trail of flour', zeg: `There's a trail of rough white powder from ${BO}'s back door to the fields.`, fout: 'There\'s a hole in one of my sacks. That doesn\'t mean I had your blanket...' },
    hoek: { knop: 'One corner is torn', zeg: 'One corner of my blanket is wet and torn.', fout: 'I don\'t know how that happened. Really...' },
    droog: { past: 'wist', knop: 'You asked if it was dry yet', zeg: 'You asked me if my blanket was dry yet. I hadn\'t said anything about a blanket.', goed: 'Oh... I did ask that, didn\'t I?', fout: 'Did I ask that? Let\'s come back to that in a minute. What else do you have?' }
  },
  fout: { wist: 'Yes, you said that. But maybe I never noticed your blanket...' },
  later: ['I\'ll come back later.', 'gloop', 'I\'ll come back later.', 'Good. I\'ll be here... Probably asleep.', 'Good. I\'ll be here... Probably asleep.'],
  slot: [
    ['teun', 'Yes, it was me. I thought you\'d be cold without it.', [
      ['Thank you.', 1, 'You\'re welcome. Now let\'s not talk about it anymore...', 'teun.dank'],
      ['Why didn\'t you knock?', 1, 'It was early. I\'d never wake anyone up for a blanket.', 'teun.klop'],
      ['Why didn\'t you just say so?', 1, 'Because then you\'d ask me where I found it...', 'teun.zeg']]],
    ['gloop', 'Where did you find it?'],
    ['teun', 'No. You\'d lose sleep over it, and I wouldn\'t wish that on anyone.'],
    ['teun', `I told ${BO}, and even that was too much. Please don't tell anyone it was me.`]] // hij zakt weg en slaapt
};

D.BOEK.vrij2 = {
  vraag: { deken: 'Who brought my blanket back?', plek: 'Where was my blanket?' }, // plek komt als Teun het heeft toegegeven
  weet: {
    deken: { meel: 'There was white powder in the folds. It feels rough.', haren: 'There were orange hairs on it.', knoop: 'The string had a strange knot in it.',
      bolmeel: `${BO}: it's flour, but too coarse to be his.`, meelspoor: `A trail of the same powder, from ${BO}'s back door to the fields.`, kat: 'An orange cat sleeps on a cart by the fields. The hairs match.', mina: `${MI}: the orange cat only comes to the village on a cart.`, riek: `${RI}: the knot is from someone who lifts heavy sacks all day.`, zak: `${SJ} has a sack with the same knot.`,
      teun: `${TE} asked if my blanket was dry yet.`, bolweet: `${BO} knows who it was. He's not allowed to say.`, vragen: 'I could ask someone about this.', opgelost: `${TE}, the miller, brought it back. He doesn't want people to know.` },
    plek: { teun: `${TE} won't tell me. ${BO} knows.`, bol: `${BO} will only tell ${TR}.`, gevonden: 'This morning it was in the middle of the square. But I was asleep.' },
    plein: { groet: `${BO}: he didn't say good evening.` } // bij de grote vraag van dag 1
  },
  hulp: { kaat: `${KA} is watering her cabbages. In the fields.`, bol: `${BO} is baking again. At the bakery.`, riek: `${RI} is picking apples. In the orchard.` }
};

Object.assign(D.PRAAT, {
  riek: ['Say something, dear. I don\'t want to wave at a bush again.', 'I know everyone by their shoes. You don\'t have any.', `${KA} says I should rest. She should try it herself.`, 'I sewed half the clothes in this village. I just can\'t see them now.'],
});
}

// de klusjes van dag 2: water geven, beslag maken en bakken
Object.assign(D.TALEN.en.zinnen, { drinken: 'drink', appel: 'apple', Glad: 'Smooth', 'Vol.': 'Full.', Appel: 'Apple', Beslag: 'Dough', spatie: 'space', loslaten: 'let go', nu: 'now', 'eruit halen': 'take them out', 'te lang, laat eerder los': 'too long, let go sooner', 'vasthouden tot hij bol staat': 'hold until he puffs up', 'nog eens: vasthouden en loslaten': 'again: hold, then let go', 'vasthouden, en loslaten als hij bol staat': 'hold, and let go when he puffs up',
  'Spatie vasthouden, en op tijd loslaten': 'Hold space, and let go in time', 'Eruit als hij goudbruin is': "Take them out when they're golden", 'Goudbruin.': 'Golden brown.', 'Nog bleek. Terug ermee.': 'Still pale. Back they go.', 'Te donker. Er is nog deeg.': 'Too dark. There is more dough.', 'Zwart. Er is nog deeg.': 'Burnt. There is more dough.' });
