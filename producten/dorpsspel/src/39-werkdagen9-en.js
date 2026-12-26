// DAG 3, VRIJ: "Who took my hinge?", 25 december. Direct in het Engels geschreven. Inhoud: inhoud/bouwklaar/VRIJE-DAG-3.md. Stemmen: BEWONERS-20.md.
// Laden NA engels/dag-2-en.js. Nog niet gezien door Thijs. Zelfde vorm als dag 1 en 2.
Object.assign(D.NAMEN_EN, { dot: 'Dot', ivo: 'Ivo', cora: 'Cora', nell: 'Nell', otis: 'Otis', lou: 'Lou', hank: 'Hank', vera: 'Vera' });
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, teun: TE, dot: DO, ivo: IV, cora: CO, hank: HA } = D.NAMEN_EN;
const HINGE = ['gloop', 'Did you take my hinge?'];
const TILDA = [
  ['Is that my fault?', 1, 'I didn\'t say it was your fault. I said eleven nails.', 'nagels.schuld'],
  ['I was only trying to help.', 1, 'I know.', 'nagels.help'],
  ['Do you want me to leave?', 1, 'I want to sell nails.', 'nagels.weg']];

D.GESPREK.vrij3 = {
  // ---- DE OCHTEND
  deur: [['gloop', 'That\'s not how my door is supposed to open.']], // hij ligt in het gras
  deurkijk: [['gloop', 'One of the hinges is gone. There\'s a piece of cheese in its place.'], ['gloop', 'Goat cheese. Is this supposed to be a trade?']],

  // Kate en de deken. Er speelt er één van de drie, zie paragraaf 4 van het plan
  kaatdeken: [['kaat', 'Twelve eggs, one wet blanket. Why is it hanging outside?'], ['gloop', 'It disappeared, and someone brought it back. One corner was still wet.'],
    ['kaat', 'Do you know where your blanket was?', [
      ['It was in the middle of the square.', 1, 'The square? Where we saw you that night? Well. I\'d rather hear it from you than from someone else.', 'deken.eerlijk'],
      ['I don\'t know.', 1, 'All right. Then it\'s just a wet blanket.', 'deken.weetniet']]]],
  kaatdekenwie: [['kaat', 'Who told you it was in the square?', [ // meteen erna, alleen na deken.eerlijk
    ['I can\'t say.', 1, 'So somebody knows, and nobody told me. What else don\'t I know?', 'deken.zwijg'],
    [`${BO} told me.`, 1, `${BO}. Then why didn't he tell me himself?`, 'deken.bol']]]],
  kaatwie: [['kaat', 'Twelve eggs, one wet blanket. Why is it hanging outside?'], ['gloop', 'It disappeared, and someone brought it back.'],
    ['kaat', 'Who did?', [
      [`${TE}.`, 1, 'Him. We haven\'t spoken in three years. And he brings back your blanket.', 'deken.teun'],
      ['I promised not to say.', 1, 'Then don\'t. That\'s one person in this village who keeps a promise.', 'deken.belofte']]]],
  kaatdroog: [['kaat', 'Is that blanket dry yet? You didn\'t sleep without one, did you?'], ['gloop', 'Almost.'], ['kaat', 'Then hang it in the sun, not under the tree. It gets cold at night.']],
  kaatmiddag: [['kaat', `${BO} let it slip. Your blanket was in the middle of the square.`],
    ['kaat', 'I asked you one question this morning, and you said you didn\'t know.', [
      ['I didn\'t want to scare you.', 1, 'It didn\'t work. Now I\'m scared, and I\'m wondering what else you\'re not telling me.', 'middag.bang'],
      ['I\'m sorry.', 1, 'Next time, just say it. Even if it\'s bad.', 'middag.sorry'],
      ['I was afraid of what you\'d think.', 1, 'I think you\'re hiding things from me. I\'d rather think something else.', 'middag.denk']]]],
  bolwieniet: [['bol', `${KA} was just here, and she's upset with me. She says I told you where your blanket was.`],
    ['bol', `But I didn't tell you. I only told ${TR}.`, [
      ['Maybe you forgot.', 1, 'Maybe. I haven\'t been sleeping well. But I don\'t think I did.', 'hoed.vergeten'],
      [`Maybe ${TR} told me.`, 1, `${TR}? She never repeats anything. That's why I tell her things.`, 'hoed.truus'],
      ['(Say nothing.)', 1, 'That\'s strange. I\'m going to go knead something.', 'hoed.niks']]]], // hij kijkt naar jou, en dan naar de weg naar de smederij

  // ---- WAT ER MIST. Gloop zegt wat hij ziet, verder niets
  dot: [['dot', 'You\'re the only one in this village who doesn\'t owe me money, Gloop. Enjoy it.'], ['dot', 'I can\'t weigh anything properly today. My biggest weight is gone, so I\'m using three potatoes.'], ['gloop', 'When did it disappear?'], ['dot', 'This morning. Somebody left me a piece of cheese for it. Like that makes us even.']],
  dotkaas: [['gloop', 'Do you know where this cheese is from?'], ['dot', `That's ${CO}'s goat cheese. Half the time, she pays me in it.`]],
  hek: [['gloop', 'The latch of the graveyard gate is gone. There\'s cheese on the post.'], ['nell', 'Hold on tight, sweetheart. Just until we find that latch.'], ['gloop', 'She\'s talking to the ivy. It\'s holding the gate shut.']],
  bord: [['gloop', 'This sign is crooked. There\'s a link missing from the chain.'], ['gloop', 'And there\'s a piece of cheese on the hook.']],
  hok: [['gloop', 'The padlock is gone. The henhouse is tied shut with rope.'], ['gloop', 'And there\'s a piece of cheese on the roof.']],

  // ---- WAAR HET HEEN GING
  truushamer: [['gloop', 'Did you hear anything strange this morning?'], ['truus', 'Bad hammering, before I was up. It came from the road to the cave.'], ['gloop', 'Didn\'t you go and look?'], ['truus', 'No. Whoever it is can come and ask me for help.']],
  mina: [['mina', 'This morning there was a light in the old wagon shed, on the road to the cave.'], ['gloop', 'Did you look inside?'], ['mina', 'No. I wasn\'t scared. I just thought you\'d want to go first.']],
  spoor: [['gloop', 'A track from one wheel. A wheelbarrow, maybe.'], ['gloop', 'It goes from the scrap heap past the broken carriage.']],
  sjaankaas: [['gloop', 'Do you know where this cheese is from?'], ['sjaan', `That's ${CO}'s goat cheese. Who leaves that lying around, hon?`], ['sjaan', `Good thing ${PR} didn't find it. One bite and he's covered in bumps.`]],

  // ---- DE TWEEDE VERDACHTE: Piffle wil ijzer voor zijn standbeeld
  kistbord: 'Iron for the statue. Please give generously.', // op de kist bij het raadhuis
  kist: [['gloop', 'There\'s one spoon in it.']],
  prulkist: [['gloop', 'Are you collecting iron?'], ['prul', 'For our statue. The village has been very generous.'], ['gloop', 'There\'s one spoon in the box.'], ['prul', 'Yes. That one is ours.']],
  prulkaas: [['gloop', 'Is this your cheese?'], ['prul', 'Is that goat cheese? Please take it away. It gives us bumps. The last time, we gave a speech with one eye shut.']],
  prulkar: [['gloop', `This is ${PR}'s wheelbarrow. It has two wheels.`]],

  // ---- "WAS JIJ HET?" Eén antwoord per mens, nooit een uitroepteken
  vraagtruus: [HINGE, ['truus', 'No. I have a whole box of hinges.']],
  vraagbol: [HINGE, ['bol', 'No! Is your door okay? Well, no. Of course it isn\'t.']],
  vraagkaat: [HINGE, ['kaat', 'No. My henhouse padlock is gone too. Did you lock your door last night? Does it even lock?']],
  vraagmina: [HINGE, ['mina', 'No. I would have traded you something for it. A frog, probably.']],
  vraagprul: [HINGE, ['prul', `Certainly not. We have people for hinges. Well, we have ${TR}.`]],
  vraagsjaan: [HINGE, ['sjaan', 'Do I look like I take doors apart, hon? With these nails?']],
  vraagteun: [HINGE, ['teun', 'A hinge? No. Did you look on your door?']],
  vraagriek: [HINGE, ['riek', 'No, dear. When I drop a needle, it\'s gone for a week. A hinge I\'d never find again.']],
  vraagdot: [HINGE, ['dot', 'No, no. Although, if you ever wanted to buy one... never mind.']],
  vraagivo: [HINGE, ['ivo', 'Me? What would I do with a hinge?']],
  vraaglou: [HINGE, ['lou', 'No. In Dunmere, they stole the whole door. You got off easy.']],
  vraagnell: [HINGE, ['nell', 'No. Do you want some ivy? She\'s doing a great job on my gate.']],
  vraagotis: [HINGE, ['otis', 'No. But that\'s how you lose at checkers. One small piece at a time.']],
  corakaas: [['gloop', 'Is this your cheese?'], ['cora', `Yes, that's mine. ${SJ} buys it, ${DO} takes it instead of money, and my son gets it for breakfast.`], ['cora', 'Did somebody drop it? Bet you a cheese it was somebody in a hurry.']],
  vraagcora: [HINGE, ['cora', 'No. But I lose everything in my own house, so ask me again tomorrow.']],
  vraaghank: [HINGE, ['hank', 'Your hedge? Who would steal a hedge?']],
  vraagvera: [HINGE, ['vera', 'No. And there was no wind last night, so it didn\'t blow away either.']],

  // ---- IVO
  // eerste keer aanspreken: ivoeerst. Tweede keer: ivo
  ivoeerst: [['ivo', 'See that pan? I could fix that. I mean, probably. If I had the right tools.']],
  ivo: [['gloop', 'Did you fix that pan yet?'], ['ivo', 'I still don\'t have the right tools.'], ['gloop', `Doesn't ${TR} have tools?`], ['ivo', 'She has everything. I asked if I could come and work for her, but she says there\'s no work.'], ['ivo', 'I bet she just doesn\'t want me. Which is fine. I\'m really busy.']],
  ivobewijs: [['gloop', 'I saw what\'s in the wagon shed.'], ['ivo', 'So? You still can\'t prove it.']],
  schuur: [['gloop', 'There\'s something behind these crates.']],
  schuurkijk: [['gloop', 'It\'s made of iron. Is it a boot?'], ['gloop', 'Five of these pieces don\'t look like the rest.']],
  // dan D.AANWIJZEN.vaan hieronder. Bij drie goede stukken: bekent, spijkers, scharnier, keuze
  ivobekent: [['ivo', 'Okay, stop. I took your hinge. And the other four pieces.'], ['ivo', 'I left my breakfast every time, so it wasn\'t stealing. My mom makes the cheese.'], ['gloop', 'Were you going to put it all back?'], ['ivo', `Yes. But I want to work for ${TR}, and she says there's no work.`], ['ivo', 'So I made her a rooster, to show her what I can do. I just haven\'t had time to give it to her.']],
  ivospijkers: [['gloop', `Why does ${TR} say there's no work?`], ['ivo', 'Because there isn\'t. She sold eleven nails. That\'s the whole year.'], ['ivo', 'When something breaks, nobody goes to her anymore. They ask you, and you do it for free.'], ['gloop', 'She never told me that.']],
  ivospijkersweet: [['gloop', `Did you know ${TR} only sold eleven nails this year?`], ['ivo', 'Everyone knows. When something breaks, they ask you, and you do it for free.']],
  ivokeuze: [['ivo', 'Here\'s your hinge.'], // de haan zakt scheef
    ['ivo', 'So what happens now?', [
      [`Show it to ${TR}.`, 1, 'Now? Sure. I was going to do that anyway. I mean, next week.', 'vaan.tonen'],
      ['Take it all back first.', 1, 'All of it? That\'s four different places. Fine.', 'vaan.terug'],
      ['I won\'t tell anyone.', 1, 'Really? Thanks. I\'ll put everything back soon. I mean, probably.', 'vaan.zwijg']]]],
  truusvaan: [['truus', 'That\'s the chain link from my sign.'], ['ivo', 'I can explain. I mean, probably.'], ['truus', 'It\'s crooked.'], ['ivo', 'It\'s a rooster.'], ['truus', 'It\'s a crooked rooster.'], // ze kijkt lang
    ['truus', 'Put everything back first. Then come sweep my front step tomorrow. Bring your own lunch.'], ['ivo', 'Is that a yes?'], ['truus', 'It\'s a broom.']],

  // ---- KLUSSEN
  // bij de smederij, het scheve bord
  truusbord: [['gloop', 'Your sign is crooked. I can stick it back for you.'], ['truus', 'No. That\'s the whole problem.'], ['truus', 'You stick everything back together. So nobody needs a blacksmith.'], ['truus', 'I sold eleven nails this year.', TILDA], ['truus', 'There\'s a link gone from the chain. Someone left cheese on the hook.'], ['truus', 'So hold up that sign. I\'m tying it with rope.']],
  truusbordweet: [['gloop', 'Is it true that you only sold eleven nails this year?'], ['truus', 'Yes. People go to you now.', TILDA], ['truus', 'There\'s a link gone from the chain. Someone left cheese on the hook.'], ['truus', 'So hold up that sign. I\'m tying it with rope.']],
  truusbordklaar: [['truus', 'Good. That\'ll hold, and there\'s no slime on it.']],
  // Dot, wegen
  dotwerk: [['dot', 'I need to weigh this sack of sugar, and I\'m short one weight. How heavy are you?'], ['gloop', 'That depends on what I swallow.'], ['dot', 'Perfect. There are stones by the well and by the statue. Swallow some until the scale is level.']],
  dotwerkweet: [['gloop', 'Your weight is coming back.'], ['dot', 'Is it? Who has it?'], ['gloop', 'I can\'t say.'], ['dot', 'Then help me out until it\'s here. How heavy are you? I need to weigh this sack of sugar.'], ['dot', 'There are stones by the well and by the statue. Swallow some until the scale is level.']],
  dotwerkklaar: [['dot', `Perfectly level. This sack is for ${BO}. He hasn't paid for the last six yet. It's fine. Really.`], ['gloop', 'Why don\'t you ask him for the money?'], ['dot', 'What if he can\'t pay? Then he\'d be too embarrassed to come by. And I like it when he comes by.']],

  // ---- DE AVOND
  lou: [['lou', 'I\'m leaving tomorrow.'], ['gloop', 'You say that every day.'], ['lou', 'And every day it\'s true. In Dunmere, they paid me to stop playing. Here, they just close the window.'], ['gloop', 'Someone inside is humming along.'], ['lou', 'I know. Don\'t look. He stops when you look.']],
  minaraam: [['mina', `You can't sneak into the inn as ${TR} tonight. She's wearing her headscarf.`], ['gloop', 'Isn\'t she asleep?'], ['mina', 'No. She\'s sitting outside in the dark. She never does that.']],
  truusblik: [['gloop', `${TR} is putting nails back in a tin. She's counting them.`]],
  // de volgende ochtend, na vaan.zwijg. dotochtendweet: als dotwerkweet gespeeld is
  dotochtendweet: [['dot', 'You said my weight was coming back, Gloop. It isn\'t back.'], ['gloop', 'It\'s taking a little longer.'], ['dot', 'Of course. No rush. You didn\'t swallow it, did you? Sorry. Forget I asked.']],
  dotochtend: [['dot', 'Can I ask you something, Gloop? Do you ever swallow things by accident?'], ['gloop', 'No. Why?'], ['dot', 'Oh, no reason. It\'s just that my weight is still gone, and... no, never mind. Did you?']]
};

// IN DE SCHUUR: een stuk aanwijzen en zeggen van wie het is.
// Knoppen: `van.deur`, elke plek die je gezien hebt, altijd prul en sjaan, en `weetniet`. Goed: Gloop zegt `zeg`, Ivo `goed`, en daarna `tel` (1 of 2). Bij drie: ivobekent.
D.AANWIJZEN = {
  vaan: {
    begin: [['ivo', 'Hey! Don\'t touch that!'], ['gloop', 'What is it?'], ['ivo', 'A weather vane. It\'s a rooster, obviously. I made it myself, out of scrap.']],
    vraag: ['gloop', 'This piece isn\'t scrap. It belongs to...'],
    van: { deur: 'Me.', dot: `${DO}.`, hek: 'The graveyard.', bord: `${TR}.`, hok: `${KA}.`, prul: `${PR}.`, sjaan: `${SJ}.` },
    weetniet: ['I don\'t know yet.', 'See? It\'s scrap.'],
    stuk: {
      scharnier: { van: 'deur', zeg: 'That\'s the hinge from my door.', goed: 'A hinge is a hinge. They all look like that.' },
      gewicht: { van: 'dot', zeg: `That's the weight from ${DO}'s scale.`, goed: 'It\'s just something heavy. I needed something heavy.' },
      klink: { van: 'hek', zeg: 'That\'s the latch from the graveyard gate.', goed: 'I found that. I mean, somewhere.' },
      schakel: { van: 'bord', zeg: `That's a link from the chain on ${TR}'s sign.`, goed: 'That could be from any chain.' },
      hangslot: { van: 'hok', zeg: `That's the padlock from ${KA}'s henhouse.`, goed: 'All padlocks look the same.' }
    },
    fout: { prul: 'The mayor? He\'s never owned anything that useful.', sjaan: `${SJ}? She'd have noticed by now. She notices everything.`, deur: 'Yours? When did you ever have one of those?', anders: 'No. That wouldn\'t even fit there.' },
    tel: { 1: 'And one piece doesn\'t prove anything.', 2: 'That\'s only two. I mean, that\'s... only two.' },
    tekort: [['ivo', 'You can\'t prove anything. I mean, not yet.']] // je weet niet meer dan dit
  }
};

D.BOEK.vrij3 = {
  vraag: { scharnier: 'Who took my hinge?', truus: `Does ${TR} want me to leave?` },
  weet: {
    scharnier: { deur: 'My hinge is gone. There was cheese in its place.', dot: `${DO}'s biggest weight is gone. Cheese.`, hek: 'The latch of the graveyard gate is gone. Cheese.', bord: `A link from ${TR}'s sign is gone. Cheese.`, hok: `The padlock from ${KA}'s henhouse is gone. Cheese.`, kaas: `The cheese is ${CO}'s.`, corakaas: `${CO} gives her cheese to ${SJ}, ${DO} and her son.`,
      hamer: `${TR} heard bad hammering, on the road to the cave.`, licht: `${MI} saw a light in the old wagon shed.`, kist: `${PR} is collecting iron for his statue. He has one spoon.`, bultjes: `Goat cheese gives ${PR} bumps.`, kar: `${PR}'s wheelbarrow has two wheels.`, spoor: 'A track from one wheel, from the scrap heap past the broken carriage.', ivo: `${IV} wants to work for ${TR}. She says there's no work.`, schuur: 'Five pieces of iron. One is mine.', opgelost: `${IV} took it, to show ${TR} what he can make.` },
    truus: { nagels: `${TR} sold eleven nails this year. People ask me instead.`, blik: 'She sat outside in the dark, counting nails.' }
  },
  ouder: 'Older',
  hulp: { dot: `${DO} is missing a weight. At her shop, on the square.`, truus: `${TR}'s sign is crooked. At the forge.` }
};

// GROETEN OP DAG 1, één per nieuwe bewoner. Niemand zegt goedemorgen terug, want daar gaat dag 1 over
D.GROET1 = { dot: 'Don\'t touch anything, please. I just lined it all up.', otis: 'Quiet, please. I\'m playing against myself, and I\'m losing.', nell: 'Mind the daisies. They had a rough night too.', ivo: 'I wasn\'t doing anything. I mean, not yet.', cora: 'Bet you a cheese it rains today!', lou: 'Don\'t get used to me. I\'m leaving tomorrow.', hank: 'Mind the crates. I just counted them.', vera: 'Gloomy today. And the weather\'s not great either.' };
// praatjes vanaf dag 2
Object.assign(D.PRAAT, {
  dot: [`${KA} always pays right away. I don't know how to talk to her.`, 'He still owes me for three brooms. Not that I\'m counting.', 'I sell everything. Except what people ask for.'],
  otis: ['I lost by three votes. Three! I\'d still like to know whose.', 'Bad move. No, not you. Well, that too.', `${PR} left his back row open again.`],
  nell: ['Don\'t mind the rosebush, she\'s in a mood.', 'People always walk fast here. The asters take it personally.', `${TR} walks through my flower bed every day. At least she visits.`],
  ivo: ['I can bend that. I mean, it\'s already bent. But I could bend it more.', 'If my mom asks, I had breakfast.', 'I\'m not looking in her window. I\'m looking at my reflection.'],
  cora: ['Bet you a cheese you can\'t catch a goat.', 'My son used to tell me everything. Now I get one word a day.', `My goats ate ${KA}'s cabbages again. I'd better go say sorry.`],
  lou: ['In Harlow Bay, the mayor bit people. Yours just talks.', 'My suitcase is packed. It\'s been packed for three years.', `${SJ} never asks me for the rent. It's making me nervous.`],
  hank: [`${BO} fell in the oven. Or a bun fell in the oven. One of the two.`, 'I\'m not sitting. I\'m checking if the crate holds.', `I just bring ${DO} her crates. That's all. She looks well, though.`],
  vera: [`${KA}'s cloudy today. Clearing up by dinner.`, 'Two drops of rain at noon. I wrote them both down.', 'I like being wrong. It means it stayed dry.']
});
// gesprekjes tussen anderen, in de vorm van D.OPVANG
D.OPVANG3 = [
  { id: 'kratten', wie: ['dot', 'hank'], g: [['hank', 'Two crates. Sign here.'], ['dot', `I know where to sign, ${HA}.`], ['hank', 'Nice weather for it.'], ['dot', 'For what?'], ['hank', 'For crates.']] },
  { id: 'toespraak', wie: ['otis', 'prul'], g: [['otis', 'Too long. You lost them after "Dear friends."'], ['prul', 'We thought that was the strong part.']] },
  { id: 'achtentwintig', wie: ['otis', 'prul'], g: [['otis', 'Twenty-eight days. What will you vote?'], ['prul', 'We have not decided. All of us.'], ['otis', 'There\'s only one of you.']] }
];
}
