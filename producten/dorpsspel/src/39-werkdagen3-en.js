// Bron: gesprekken/engels/proefdag-en.js
// DE VRIJE PROEFDAG IN HET ENGELS, 25 december. Zelf geschreven in het Engels, geen vertaling. Inhoud, aanwijzingen, namen van de blokjes en sleutels zijn gelijk aan stijlproef/.
// Laden NA stijlproef/plein.js, los.js, vrij.js, ontknoping.js. Dit bestand vervangt alleen de tekst. De Nederlandse bestanden blijven staan.
// NAMEN: één plek. Thijs moet de Engelse namen nog kiezen, dus hier staan nu de Nederlandse. Alleen deze regel aanpassen, de rest volgt.
if (D.TAAL === 'en') {
const N = D.NAMEN_EN; // de namen staan in 03-taal-en.js
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, kip: KI } = N;

D.INTRO_NIEUW = {
  thuis: 'Eight years ago, a monster called Gloop moved to the village.',
  leuk: 'At first, every door was locked. After a year, none were.',
  taart: 'At the village party, he got the first slice of cake.',
  cider: 'And three glasses of cider. That was at least one too many.',
  licht: 'On his way home, he saw a light by the cave.',
  verdwaald: 'He went to see if someone was lost.',
  wacht: 'There was only a candle. He sat down, and fell asleep.'
};

Object.assign(D.RUZIE, {
  iemand: [['prul', 'Someone has to tell Gloop what he did.'], ['prul', `We think ${BO} should do it.`], ['sjaan', 'Who\'s we? You\'re standing there on your own, Mayor.'], ['bol', 'I bake bread. Bad news is the mayor\'s job.'], ['kaat', 'Never mind, I\'ll do it. As usual.'], ['mina', 'Mom, he\'s right behind you.']],
  lampion: [['kaat', `${MI}! Didn't I tell you not to talk to him?`], ['mina', 'I\'m not talking to him! I\'m talking to my lantern!']],
  halverwege: [['bol', 'Gloop put my table back up for me.'], ['kaat', 'I wish he was a jerk. This would be so much easier.']],
  nietbesproken: [['prul', `We never agreed that Gloop could work for ${TR}.`], ['sjaan', 'Then why don\'t you go and tell her, Mayor?'], ['prul', 'We are not that brave.']]
});

Object.assign(D.GESPREK.w1, {
  plein: [
    ['gloop', 'Good morning, everyone! Did the storm do all this?'],
    ['kaat', 'No, you did. You smashed up the whole square last night.'],
    ['gloop', 'Me? I was asleep in the cave.'],
    ['bol', 'Something big and pink, right in the middle of the square. We all saw it. I mean, who else could it be?'],
    ['gloop', 'Then I don\'t get it. Can I help clean up?'],
    ['prul', 'Please do. After that, the whole village is meeting here to talk about you.']],
  grot: [['gloop', 'The candle burned out. I wonder whose it was.']],
  hond: [['gloop', 'Good morning, Bobble.']],
  rond: {
    bol: [
      ['bol', 'Sorry, could you stay over there for now? I\'m still a bit jumpy after last night.'],
      ['gloop', 'Is that the cake from the party?'],
      ['bol', `Yes. I worked on it for two days, and then ${KA} stepped in it.`],
      ['bol', 'Why did you leave so early, anyway? The party was just getting good.', [
        ['I saw a light by the cave.', 1, 'And you walked toward it? I would have stayed in my chair.', 'bol.licht'],
        ['The cider made me sleepy.', 1, 'Yeah, it\'s strong. I probably should have mentioned there was alcohol in it.', 'bol.cider'],
        ['Are you afraid of me?', 1, 'Yes. One minute we were having a drink together, and an hour later I was running away from you.', 'bol.bang1']]]],
    bolklaar: [['bol', 'Thanks. I couldn\'t have done that on my own.']],
    kaat: [['kaat', 'There were fourteen pumpkins on this cart. Now there are eleven.'], ['gloop', 'Should I look for the other three? I can carry them in my belly.'], ['kaat', 'Please. The storm blew them all over the village. Just don\'t digest them.']],
    kaatklaar: [
      ['kaat', 'Yep, that\'s all fourteen pumpkins. A bit wet, though.'],
      ['kaat', 'Who fixed my roof last spring, for free? You did. So how am I supposed to be mad at you?', [
        [`Is ${MI} okay?`, 1, 'She says she\'s fine. But she slept in my bed last night, with her cold feet in my back.', 'kaat.mina'],
        ['I didn\'t do it.', 1, 'Do I want to believe you? Yes. But I saw you with my own eyes.', 'kaat.niet'],
        ['What can I do?', 1, `Just stay away from ${MI} for a bit, until I know what to make of you.`, 'kaat.doen']]]],
    mina: [['mina', 'I\'m not allowed to talk to you. So I\'m talking to my lantern.'], ['gloop', 'Where is it?'], ['mina', 'It blew across the pond, into the reeds. It says it can\'t swim, and that you should come get it.']],
    minaklaar: [
      ['mina', 'You got it! It\'s only a little wet.'],
      ['mina', 'Did you smash up the square last night? Be honest.', [
        ['No. I was asleep.', 1, 'That\'s what I said. But I\'m a kid, so it doesn\'t count.', 'mina.nee'],
        ['What do you think?', 1, 'I don\'t think you did. But if I say that, it\'s suddenly my bedtime.', 'mina.denk'],
        ['Are you asking your lantern?', 1, 'No, I\'m asking you now. Just don\'t tell anyone.', 'mina.lampion']]]],
    sjaan: [['sjaan', 'Remember this stool?'], ['gloop', 'That\'s mine. I always sit on it, at your inn.'], ['sjaan', 'Not today, hon. The storm blew one of the legs away, toward the square. Can you find it and stick it back on?']],
    sjaanklaar: [
      ['sjaan', 'A little crooked. But who sits up straight at my inn after ten?'],
      ['sjaan', 'And how about you? Are you all right?', [
        ['Nobody said good morning back.', 1, 'No, that wasn\'t very nice of us. I didn\'t say it either, did I?', 'sjaan.groet'],
        ['Can I come and sit with you tonight?', 1, 'When you walk in, everyone else walks out. Do you know what that costs me?', 'sjaan.zitten'],
        ['Not really, no.', 1, 'No. I wouldn\'t be either, if the whole village looked at me like that.', 'sjaan.droef']]]],
    prul: [['prul', 'We are checking if the stage is safe.'], ['gloop', 'You fell through it.'], ['prul', 'Yes, we have noticed. Now pull on our arm, please.']],
    prulklaar: [
      ['prul', 'Thank you. We could not feel our leg anymore.'],
      ['prul', 'We have to give a speech about you in a minute. It is not a nice one.', [
        ['What are you going to say?', 1, 'You will hear it soon enough. We rewrote it four times, and it is still not nice.', 'prul.wat'],
        ['Then don\'t give it.', 1, 'Then they will pick a mayor who does. And he will not be as nice as us.', 'prul.niet'],
        ['Your hat is crooked.', 1, 'Oh, thank you. Otherwise that hat is all they will remember.', 'prul.hoed']]]]
  },
  kring: [
    ['prul', 'Dear friends. Last night Gloop smashed up our square. We were all there.'],
    ['prul', 'The harvest festival is thirty days away. That day, we will vote on whether he can stay.'],
    ['gloop', 'And if you vote no?'],
    ['prul', 'Then you have to leave.'],
    ['bol', `He's lived here for eight years, ${PR}. He fixed every roof in this village.`],
    ['kaat', 'And then last night. My henhouse was closed until the square got wrecked. After that it was open, and I\'m missing three chickens.'],
    ['kaat', `I have a child, ${BO}. What if he does it again?`],
    { als: 'kaat.mina', dan: [['kaat', `He did ask me if ${MI} was okay. He wouldn't do that if he didn't care.`]] },
    ['sjaan', 'Does Gloop get to say something too, or is that a strange idea?', [
      ['I didn\'t do it.', 1, [['prul', 'So you say. But all of us saw you.']], 'kring.niet'],
      ['I get that you\'re scared.', 1, [['kaat', 'That doesn\'t help me. Who\'s going to pay for all this?']], 'kring.snap'],
      ['I\'m sorry about your things.', 1, [['bol', `You hear that, ${KA}? Does that sound like someone who just wrecked a square?`]], 'kring.erg']]],
    ['gloop', 'Then I have thirty days to find out who really did it.'],
    ['truus', 'He can work for me until then. He\'s sticky. I need that.'],
    ['kaat', `That's easy for you to say, ${TR}. You don't have a child at home.`],
    ['truus', 'Come by the forge later, Gloop. There\'s plenty of work.']]
});
Object.assign(D.DOEL.w1, { plein: ['Ask what happened', 'Everyone is in the square.'], rond: ['See who you can help', 'Everybody has something that needs fixing. You choose where to start.'], kring: ['Go to the village meeting', 'It\'s in the square, and it\'s about you.'] });

D.GESPREK.vrij = {
  truus: [['truus', 'All the lamps came down. I\'m making new hooks. Can you hold them while I hammer?'], ['gloop', 'I don\'t have hands.'], ['truus', 'You\'re sticky. Even better.']],
  truusvuur: [['truus', 'My bellows are broken. Could you blow on the fire for me?']],
  truusvuurklaar: [['gloop', 'You\'re not afraid of me.'], ['truus', 'No.'], ['gloop', 'Why not?'], ['truus', 'Hold this hook. I talk better when I\'m hammering.']],
  truushaak1: [['truus', 'We need two hooks. This is the first one.']],
  truusvader: [['truus', 'You asked why I\'m not afraid of you.'], ['truus', 'This forge was my father\'s. When he died, I didn\'t leave the house for three weeks.'], ['truus', 'Everyone came by once. But you were at my door every single morning, just to say good morning.']],
  truuswaarom: [['gloop', 'I never knew if you could hear me through the door.'], ['truus', 'Every single "good morning." The first week, it drove me up the wall.'], ['gloop', 'And after that?'], ['truus', 'After that, I started waiting for it.']],
  truuswaarom2: [['truus', 'So no, I\'m not afraid of you. That\'s why you can work here.']],
  truusklaar: [['gloop', 'What did you see in the square, the night of the party?'], ['truus', 'The lamps went out. Then lightning. I saw a huge back.'], ['gloop', 'Nothing else?'], ['truus', 'Nope. Then it was dark again, and I ran.'],
    ['truus', 'They\'re going to vote on you. What are you going to do about it?', [
      ['Find out who did it.', 1, 'Ask them one by one. Not in a group.', 'smidse.wie'],
      ['Keep saying good morning.', 1, 'Good. Start early.', 'smidse.groet'],
      ['Make sure I can stay.', 1, 'Fix a roof. That helps.', 'smidse.blijf']]],
    ['truus', 'Don\'t knock after ten. I\'m asleep, and nothing wakes me up.']],
  truuskipweet: [['gloop', `${KA} was late for the party, wasn't she?`], ['truus', 'Yes. She still had the padlock from her henhouse in her hand.']],
  truuskip: [['gloop', 'Were you on time for the party?'], ['truus', `Yes. ${KA} got there last. She still had the padlock from her henhouse in her hand.`]],

  kaat: [
    ['kaat', 'I counted my chickens again, and there are still three missing. Where did you put them?', [
      ['I don\'t have them.', 1, 'That\'s what you said about the square, too.', 'hok.niks'],
      ['Why do you think it was me?', 1, 'You wreck the square, and that same night my henhouse is open. Who else should I think of?', 'hok.waarom'],
      ['Should I look for them?', 1, 'Yes. They\'ve never been out all night. What if a fox gets them?', 'hok.zoek']]],
    ['kaat', `Then find them. Swallow them and spit them out in the henhouse. Carefully, because ${KI} pecks.`]],
  kaatna: [['kaat', 'I\'m still missing three chickens. And now I know whose fault that is.'], ['kaat', `Would you find them for me? Swallow them carefully, because ${KI} pecks.`]],
  kaatklaar: [['kaat', 'Three chickens, and they still have all their feathers. Thank you.'], ['kaat', 'I\'ve got soup. Sit down, if you have time.'],
    ['gloop', 'I saw a candle by the cave, the night of the party. Do you know whose it is?'], ['kaat', `${MI}'s, I think. She plays there sometimes, with candles. She's not supposed to.`], ['gloop', 'At night, too?'], ['kaat', 'I hope not. Don\'t bring it up, or she\'ll go just to spite me.'],
    ['kaat', 'It\'s easier to look after twelve chickens than one daughter.']],

  bol: [['bol', 'I have to bake forty cookies, and I can barely keep my eyes open. Could you make the dough?'], ['gloop', 'How do I do that?'], ['bol', 'Swallow eggs, honey and flour, and then shake. The customers don\'t need to know.']],
  bolbeslagklaar: [['bol', 'That\'s smoother than mine. And I\'ve been doing this for twenty years.']],
  bolplaat1: [['bol', 'Take them out when they\'re golden brown. Nobody buys burnt ones.']],
  bolwachten: [['gloop', 'What did you see in the square, the night of the party?'], ['bol', 'I already told you. There was something else, but I\'d rather not tell you. Sorry.'], ['gloop', 'Who would you tell?'], ['bol', `${TR}. She just listens, and she never passes anything on.`], ['bol', 'Maybe I\'ll see her at the inn tonight.']],
  bolklaar: [['bol', 'That was the last tray. Take one, you\'ve earned it.'],
    ['bol', 'Does it bother you that I don\'t want to talk about it?', [
      ['Yes.', 1, 'I get that. I don\'t think it\'s very nice of me either.', 'bol.ja'],
      ['No, that\'s up to you.', 1, 'Thank you. Then let\'s stick to cookies today.', 'bol.nee'],
      ['I\'ll ask you again later.', 1, 'I thought so. That gives me time to come up with something.', 'bol.later']]]],
  bolkipweet: [['gloop', 'Did you see a chicken at the party too?'], ['bol', 'Yes, under the cake table. The square was still in one piece then. So was my cake.']],
  bolkip: [['gloop', 'Tell me about the party. The part before it all went wrong.'], ['bol', 'There was a chicken under the cake table. The square was still in one piece then. So was my cake.'], ['gloop', `One of ${KA}'s chickens?`], ['bol', 'She\'s the only one who has any. I gave her some crumbs. The chicken, I mean.']],

  // heeft de speler al twee mensen over de kip gehoord, dan zegt de derde alleen dit
  bolkipgenoeg: [['bol', 'The chicken? Yes, I saw her too. She liked my cake more than anyone.']],
  minakipgenoeg: [['mina', `Everyone saw ${KI} at the party. She got more petting than I did.`], ['mina', `Everyone except Mom. When she looked, ${KI} was under the table.`]],
  prulkipgenoeg: [['prul', 'We would rather not talk about that chicken.']],

  minaweet: [['gloop', 'Did you see a chicken at the party too?'], ['mina', `That was ${KI}. She sat on my lap while everyone was still dancing.`], ['mina', `Mom didn't notice. When she looked, ${KI} was under the table.`]],
  mina: [['mina', 'Mom isn\'t looking. Ask me something, quick.'], ['gloop', 'Did you dance at the party?'], ['mina', `No, our chicken ${KI} was sitting on my lap. She wanted my cake.`], ['mina', `Mom didn't notice. When she looked, ${KI} was under the table.`], ['gloop', 'Was the square already broken by then?'], ['mina', 'Nope, everyone was still dancing. Really badly, by the way.'],
    ['mina', 'So what do I get for this information?', [
      ['An apple.', 1, `Two. One for me and one for ${KI}.`, 'mina.appel'],
      ['Nothing.', 1, 'Then you owe me one. I\'ll remember that.', 'mina.niks'],
      ['That depends. Is it true?', 1, `Of course it's true. Just ask ${KI}.`, 'mina.waar']]]],

  prulweet: [['gloop', 'Did you have trouble with a chicken at the party too?'], ['prul', 'Yes, in the middle of our speech. After that, people danced for another hour.']],
  prul: [['gloop', 'How did your speech go at the party?'], ['prul', 'Badly. You missed it, you were over by the cider. A chicken walked across the stage.'], ['gloop', 'Was the square already broken by then?'], ['prul', 'No, people danced for another hour. The chicken got more applause than we did.'], ['prul', `We should have told ${KA} about that chicken. But she was angry enough already.`]],

  sjaanweet: [['gloop', `Was ${KA} late for the party?`], ['sjaan', 'She was the last to arrive. She still had straw from the henhouse on her dress.']],
  sjaan: [['gloop', 'Was everyone on time for the party?'], ['sjaan', `Everyone but ${KA}. She came running in with straw on her dress.`], ['gloop', 'Where was she coming from?'], ['sjaan', 'From her chickens, she said. Who goes to get eggs in a party dress?']],

  hok: [['gloop', `${KA}'s basket is behind the door, full of eggs.`], ['gloop', 'Why did she leave it here?']]
};

D.ONTKNOPING = {
  kippen: {
    begin: [['kaat', 'So, did you open my henhouse or not?'], ['gloop', 'No. And I think I can prove it.']],
    vragen: [
      { id: 'wanneer', vraag: ['kaat', 'The square got wrecked at night, and in the morning my henhouse was open. So it was you, right?'],
        dus: [['gloop', 'So your chickens were already out when the square was still in one piece.'], ['kaat', 'Then it had nothing to do with the square.']] },
      { id: 'wie', vraag: ['kaat', 'But somebody left that henhouse open. So who was it?'],
        dus: [['gloop', 'You were the last one there. You were in a hurry, and you forgot to close the henhouse.']] }
    ],
    aanwijzing: {
      bol: { past: 'wanneer', knop: `${BO} saw a chicken by the cake`, zeg: `${BO} saw a chicken under the cake table at the party. The square was still in one piece then.`, goed: 'At the party? That early?' },
      mina: { past: 'wanneer', knop: `${KI} was on ${MI}'s lap`, zeg: `${KI} was sitting on ${MI}'s lap at the party. Everyone was still dancing.`, goed: `So you did talk to ${MI}. We'll get back to that.` },
      prul: { past: 'wanneer', knop: `${PR} had a chicken on stage`, zeg: `A chicken walked across the stage while ${PR} was giving his speech.`, goed: `Oh, that's why everyone was laughing. I thought they were laughing at ${PR}.` },
      sjaan: { past: 'wie', knop: `${SJ} saw straw on your dress`, zeg: `${SJ} saw you come in late, with straw on your dress.`, goed: 'That was from the henhouse. I went to get the eggs right before the party, in a hurry.', fout: 'I always have straw on me, Gloop. What does that have to do with the square?', terug: { zeg: 'Then I\'d like to go back to the straw on your dress.', goed: 'I went to get the eggs right before the party. In a hurry.' } },
      truus: { past: 'wie', knop: `${TR} saw you with the padlock`, zeg: `${TR} saw you at the party with the padlock from your henhouse in your hand.`, goed: 'The padlock? I was still holding it when I ran off. I was late already.', fout: 'So I had a padlock in my hand. That doesn\'t tell me when they got out.', terug: { zeg: 'Then I\'d like to go back to that padlock.', goed: 'I was still holding it when I ran off. I was late already.' } },
      hok: { past: 'wie', knop: 'Your basket is in the henhouse', zeg: 'Your basket is still in the henhouse. There are eggs in it.', goed: 'I\'ve been looking for that. I put it there right before the party. I was in a hurry.', fout: 'So that\'s where it is. But it doesn\'t tell me when the henhouse was opened.', /* terug: noemde Gloop het al bij de vorige vraag, dan komt hij er zo op terug */ terug: { zeg: 'Then I\'d like to go back to your basket.', goed: 'I put it down in there right before the party. I was in a hurry.' } },
      rug: { knop: `${TR} saw a huge back`, zeg: `${TR} saw a huge back in the square that night.`, fout: 'I\'m talking about my chickens, Gloop. They have very small backs.' },
      kaars: { knop: 'There was a candle by the cave', zeg: 'There was a candle by the cave.', fout: 'So? My chickens don\'t light candles.' }
    },
    fout: { wanneer: 'That may be true. But it doesn\'t tell me when the henhouse was opened.', wie: 'I believe that now. But a chicken can\'t open a door.' },
    later: ['I\'ll come back later.', 'gloop', 'I\'ll come back later.', 'You do that. I\'m not going anywhere, I\'m still missing chickens.', 'You do that. I\'m not going anywhere.'],
    slot: [
      ['kaat', 'Yes. I left the henhouse open myself, and they walked right out.'],
      ['kaat', 'And then I blamed you, because that was easier.', [
        ['It could happen to anyone.', 1, 'Who checks that door three times a day? I do. And who forgot it? Me.', 'hok.iedereen'],
        ['That wasn\'t fair.', 1, 'No, it wasn\'t. I\'m sorry.', 'hok.eerlijk'],
        ['Thank you for saying so.', 1, 'Don\'t tell anyone. That\'s five people, and I\'ll tell them myself.', 'hok.dank']]],
      ['kaat', 'I was wrong about the chickens. But I really did see you in the square, Gloop.']]
  }
};

Object.assign(D.PRAAT, {
  truus: ['If you\'re going to stand there, you might as well hold something.', `${BO} sings when he makes dough. That's when I close my window.`, `${PR} wants a statue. I told him I'm out of iron.`],
  bol: ['I\'m not scared. I just like standing near a door.', 'I haven\'t slept since the party. I put salt in the cookies.', 'I used to save the broken rolls for you. Now I eat them myself.', `${KA} laughed at my joke today. Or at my hat.`],
  kaat: ['Am I angry? No, I\'m tired. This is just my face.', 'Slugs in my cabbages again. What do I sell if they eat them all?', 'Up at five. Eggs, water, weeds, laundry. And then it\'s only nine.', `${MI} stays by the fence. I sleep badly enough as it is.`],
  mina: ['I\'m not allowed to talk to you. So this isn\'t talking.', 'Our dog buried four bones. I\'ll tell you where for a cookie.', 'Mom checks every night if I\'m asleep. I\'m really good at faking it.', 'Grown-ups whisper so loudly that I can hear everything.'],
  prul: ['A man wants money for a dent in his cart. It is from last year.', 'Everyone wants to vote. Nobody wants to put out the chairs.', 'We have everything under control. Have you seen our glasses?', 'Seven years as mayor. We thought we would cut more ribbons.'],
  sjaan: ['Have you eaten yet, or do you live on other people\'s pumpkins?', 'Nobody dares to walk home in the dark. Good for business, isn\'t it?', 'You know what they say about you in here? Do you want to know, hon?', `Did you know ${BO} hasn't paid his tab since summer?`]
});
D.PRAAT.teun = ['I\'m not asleep. I\'m just resting my hat.', 'No sleep, no flour. No flour, no... what was I saying?', 'They say I\'m always asleep. I think I dreamed that.', 'Are you Gloop? I thought you were... no. That was a pillow.'];
for (const [id, g] of Object.entries({
  nek: [['bol', `Sorry I hid behind you after the party, ${KA}.`], ['kaat', `You're two heads taller than me, ${BO}. He could still see you.`], ['bol', 'You were angry. I was just scared.']],
  achter: [['mina', `${BO}, if Gloop wrecks everything again, can I hide behind you?`], ['bol', 'If Gloop wrecks everything again, I\'ll be hiding behind your mom.'], ['mina', `Then I'll hide behind ${TR}. At least she has a hammer.`]],
  stem: [['prul', `${TR}, will you vote for or against Gloop?`], ['truus', 'That\'s secret. It says so on your own poster.'], ['prul', 'Yes. We regret that now.']]
})) { const o = D.OPVANG.find(o => o.id === id); if (o) o.g = g; }

D.BOEK.vrij = {
  vraag: { plein: 'Who was in the square?', kippen: `Who let ${KA}'s chickens out?`, kaars: 'Whose candle was by the cave?' },
  weet: {
    plein: { bol: `${BO}: something big and pink.`, truus: `${TR}: a huge back. She saw nothing else.`, bolzwijgt: `${BO} saw something else. He'll only tell ${TR}.` },
    kippen: { kaat: `${KA} thinks it was me.`, bol: `${BO}: there was a chicken under the cake table.`, mina: `${MI}: ${KI} sat on her lap at the party.`, prul: `${PR}: a chicken walked across the stage.`, truus: `${TR}: ${KA} had the henhouse padlock with her.`, sjaan: `${SJ}: ${KA} was late, with straw on her dress.`, hok: `${KA}'s basket is still in the henhouse, full of eggs.`,
      opgelost: `I think I can explain to ${KA} what happened.`, verteld: `${KA} left the henhouse open herself. She admitted it.` },
    kaars: { kaat: `${KA}: maybe ${MI}'s. I'm not supposed to bring it up.` }
  },
  hulp: { truus: `${TR} is making hooks. At the forge.`, kaat: `${KA} is missing three chickens. At her house, left of the square.`, bol: `${BO} is baking cookies. At the bakery.` }
};
D.DOEL.vrij = { groot: ['Find out who was in the square.', '{n} days left.'] };
// korte zinnen bij de vijf klusjes, zie stijlproef/kort.js
D.KORT_EN = { bol: 'I can take it from here.', kaat: 'Hang on, I\'m counting the pumpkins again.', mina: 'Shh. I\'m not supposed to talk to you.', sjaan: 'Isn\'t there someone else who needs your help?', prul: 'Not now, we are memorizing our speech.' };
D.NOG_EN = { bol: 'Can you lift that side? I\'ll stay over here.', kaat: n => n === 1 ? 'There\'s one pumpkin still missing.' : `There are ${n === 2 ? 'two' : 'three'} pumpkins still missing.`, mina: 'It\'s across the pond, in the reeds.', sjaan: () => D.w1rond.r().poot ? 'Can you stick that leg on, with your slime?' : 'That leg must still be in the square.', prul: 'Pull on our arm, Gloop.' };
if (D.LOS?.w1) D.LOS.w1.roet = ['truus', 'Great. Now we\'re both covered in soot.'];
}
