// DE ACHT NIEUWE BEWONERS, eigen gesprek op dag 1 en dag 2. 25 december, voorstel, nog niet gezien door Thijs. Laden NA engels/dag-3-en.js.
// D.BUUR[wie].dag1 en .dag2: zelfde vorm als D.GESPREK. Eén keer per dag. Daarna op dag 1 D.GROET1[wie], vanaf dag 2 D.PRAAT[wie].
// Ze roepen of wenken niet: de speler loopt er zelf naartoe. Geen uitroepteken, niets in het boekje: niemand hier heeft een aanwijzing. Op dag 1 zegt niemand goedemorgen, want Sal zegt later dat niemand dat deed.
Object.assign(D.NAMEN_EN, { dot: 'Dot', ivo: 'Ivo', cora: 'Cora', nell: 'Nell', otis: 'Otis', lou: 'Lou', hank: 'Hank', vera: 'Vera' });
D.GROET1 = { dot: 'Don\'t touch anything, please. I just lined it all up.', otis: 'Quiet, please. I\'m playing against myself, and I\'m losing.', nell: 'Mind the daisies. They had a rough night too.', ivo: 'I wasn\'t doing anything. I mean, not yet.', cora: 'Bet you a cheese it rains today!', lou: 'Don\'t get used to me. I\'m leaving tomorrow.', hank: 'Mind the crates. I just counted them.', vera: 'Gloomy today. And the weather\'s not great either.' };
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, sjaan: SJ, riek: RI, dot: DO, otis: OT, hank: HA } = D.NAMEN_EN;
D.BUUR = {
  dot: {
    dag1: [['dot', 'You can look, but don\'t touch anything, please. I just lined it all up.'], ['gloop', 'What are you selling?'], ['dot', `Brooms, mostly. Everybody needs one today. ${BO} took three, and he'll pay me later. It's fine.`, [
      ['Does he always pay later?', 1, 'He always says he will. Forget I said that.', 'dot.later'],
      ['Are you afraid of me?', 1, 'A little. Sorry. But you\'ve never owed me money, and I do notice that.', 'dot.bang']]]],
    dag2: [['dot', `${KA} was here this morning, and she paid for everything right away. I never know what to say to her.`], ['gloop', 'Thank you?'], ['dot', 'I said "Are you sure?"'], ['dot', `And ${HA} brought my crates. He's very punctual.`, [
      ['Do you two get along?', 1, 'We used to be married. Now he brings me teapots.', 'dot.hank'],
      [`Did you talk to ${HA}?`, 1, 'I said thank you. Then I moved a teapot a little to the left.', 'dot.praat']]]]
  },
  ivo: {
    dag1: [['ivo', 'I wasn\'t doing anything. I mean, not yet.'], ['gloop', 'What are you going to do?'], ['ivo', 'Fix the lamps in the square. I mean, somebody should.'], ['ivo', 'Did you really wreck the whole square? On your own?', [
      ['No, I was asleep.', 1, 'That\'s what I\'d say too. I mean, I believe you. Probably.', 'ivo.nee'],
      ['Could you do that?', 1, 'Sure. Easy. I mean, one table.', 'ivo.kan']]]],
    dag2: [['ivo', `${MI} bet me I couldn't jump over the pond. I totally can. I mean, most of it.`], ['gloop', 'You\'re wet.'], ['ivo', 'Only my legs. I mean, and my shirt.', [
      [`Does ${MI} always win?`, 1, 'She\'s nine. I let her win. I mean, it\'s happened six times.', 'ivo.wint'],
      ['Do you want a towel?', 1, 'No. If my mom sees a towel, she\'ll start asking questions.', 'ivo.doek']]]]
  },
  otis: {
    dag1: [['otis', 'Quiet, please. I\'m playing checkers against myself.'], ['gloop', 'Who\'s winning?'], ['otis', 'He is.'], ['otis', `I hear ${PR} wants to hold a vote about you. I know all about votes. I used to be the mayor.`, [
      ['What happened?', 1, `I lost to ${PR}, by three votes. That was seven years ago. I still want to know who those three were.`, 'otis.drie'],
      ['Do you have any advice?', 1, 'Take your time. I always lose when I rush. I also lose when I don\'t.', 'otis.raad']]]],
    dag2: [['otis', `${PR} came by for advice about his speech. I told him to cut it in half.`], ['gloop', 'Did he do it?'], ['otis', 'Yes. And now he says it was his own idea.'], ['otis', `On Sundays I walk past ${RI}'s orchard.`], ['gloop', 'To buy apples?'], ['otis', 'No.', [
      [`Do you talk to ${RI}?`, 1, 'Not yet. I\'m still thinking about my first move.', 'otis.zet'],
      [`${RI} hears everything, you know.`, 1, 'Not me. I walk very quietly. It\'s only the cane that taps.', 'otis.stok']]]]
  },
  lou: {
    dag1: [['lou', 'Don\'t get used to me. I\'m leaving tomorrow.'], ['gloop', 'Where are you going?'], ['lou', 'Somewhere better. The last village had a mayor who bit people.'], ['lou', `Yours only talks. And ${SJ} makes good soup, I'll give you that.`, [
      ['How long have you been here?', 1, 'Three years. I came for one night.', 'lou.drie'],
      ['Do you get to vote on me?', 1, 'No, I\'m not from here. In Dunmere I could vote, and look how that village turned out.', 'lou.stem']]]],
    dag2: [['lou', 'I was going to leave this morning, but it looked like rain.'], ['gloop', 'The sun is out.'], ['lou', 'Yes, now it is. Now it\'s too hot to walk.'], ['lou', `Did you know ${BO} can sing? I heard him once, and now I play that song on my accordion every night.`, [
      ['Did you tell him you heard?', 1, 'No. In Harlow Bay, I told a man he whistled well. He never whistled again.', 'lou.fluit'],
      ['He could sing while you play.', 1, 'I\'d have to ask him first. And I\'m leaving tomorrow.', 'lou.samen']]]]
  },
  nell: {
    dag1: [['nell', 'Mind the daisies, please. They had a rough night too.'], ['gloop', 'Did someone walk through your flower bed?'], ['nell', `That's just ${TR}. She takes the shortcut past the graveyard every morning.`], ['gloop', 'Doesn\'t that bother you?'], ['nell', 'The daisies complain. But she\'s the only one who comes by every day.', [
      ['I could come by too.', 1, 'Would you? The ferns would love that. So would I.', 'nell.langs'],
      [`Want me to tell ${TR}?`, 1, 'Oh, please don\'t. She\'d walk around.', 'nell.niet']]]],
    dag2: [['nell', `${RI} was here this morning. We visit her husband's grave together, every week.`], ['nell', `She tells him about ${KA} and ${MI}, and I pull the weeds. Then I tell her which flowers are out.`, [
      ['Which flowers are out?', 1, 'The asters. They\'re late, and they\'re very proud of themselves.', 'nell.asters'],
      ['Does anyone else visit?', 1, 'Not really. People walk faster when they get to the graveyard. You didn\'t.', 'nell.bezoek']]]]
  },
  cora: {
    dag1: [['cora', 'Hey, Gloop! Bet you a cheese it rains today!'], ['gloop', 'The sky is blue.'], ['cora', `Then I'll lose. I've already lost one this morning. My goats ate ${KA}'s cabbages again.`, [
      [`Is ${KA} mad at you?`, 1, 'She counted the leaves, and then she took the cheese. We\'re fine.', 'cora.kool'],
      ['Do you ever win?', 1, `Once. ${SJ} said she'd never fall off her own stool.`, 'cora.wint']]]],
    dag2: [['cora', 'You talk to everybody, Gloop. My son is sixteen. How do I get him to say something?'], ['gloop', 'What does he say now?'], ['cora', '"Fine." The soup is fine. School is fine. He fell in the pond, and that was fine too.', [
      ['Maybe he doesn\'t want you to worry.', 1, 'Too late. I\'ve been worrying for sixteen years.', 'cora.zorg'],
      ['Ask him something else.', 1, 'Like what? I asked him if he wanted to bet on it. He just walked away.', 'cora.vraag']]]]
  },
  hank: {
    dag1: [['hank', `Eleven crates for ${DO}. Or twelve. She looked out the window, and I lost count.`], ['gloop', 'Do you want to start over?'], ['hank', 'No, then she\'ll think I can\'t count.'], ['hank', `Did you hear that ${SJ} is closing the inn?`, [
      ['She closes at ten. Every night.', 1, 'Oh. That makes more sense.', 'hank.tien'],
      ['Who told you that?', 1, `${DO}. Well, I was standing near ${DO}. She was talking to someone else.`, 'hank.wie']]]],
    dag2: [['hank', `I brought ${DO} her teapots this morning.`], ['gloop', 'Was she happy with them?'], ['hank', 'She said thank you. Then she moved one of them a little to the left.'], ['hank', 'When we were married, that was a good sign. I think.', [
      ['You could ask her.', 1, 'Ask her? No, no. I just do the crates.', 'hank.vraag'],
      ['I think it\'s good.', 1, 'Really? Then I\'ll bring more teapots.', 'hank.goed']]]]
  },
  vera: {
    dag1: [['vera', 'Clear sky, no wind. It\'s only the people who are gloomy today.'], ['gloop', 'Did you know there was a storm coming?'], ['vera', `Yes. I told ${PR} two days before the party. He said he'd already hung up the posters.`, [
      ['So you were right.', 1, 'Yes. I would have liked to be wrong.', 'vera.gelijk'],
      ['Do you write everything down?', 1, 'Three times a day. My sister Ada checks the spelling.', 'vera.schrift']]]],
    dag2: [['vera', `${KA} is cloudy today, but she'll clear up by dinner.`], ['gloop', `And ${BO}?`], ['vera', `${BO} is all fog. He said hello to my rain gauge.`], ['vera', 'You\'re still sunny. That\'s unusual, after everything they said about you.', [
      ['Not on the inside.', 1, 'I see. Then I\'ll write down "partly."', 'vera.deels'],
      ['Thank you.', 1, 'Don\'t thank me yet. It changes fast around here.', 'vera.dank']]]]
  }
};
}
