// DAG 18, VRIJ: "Five minutes, then wake me up", en NACHT 9, DRIE DEUREN, 26 december. Inhoud: inhoud/bouwklaar/VRIJE-DAG-18.md, versie 2, en N9.md. Laden NA engels/dag-17-en.js. Nog niet gezien door Thijs.
// Nacht 9 heet hier n9_EN: zelfde sleutels als D.GESPREK.n9 in 39-nacht-09.js. Wat daar bij de ochtend erna hoorde staat in dag-19-en.js.
//
// EEN VLAM WIJST ALLEEN AAN WAAR DE LUCHT HEEN GAAT. Niemand mag zeggen dat je er slechte lucht mee vindt.
// Vierde deel van een keuze is wat het spel onthoudt, precies als in het Nederlands: nee, slapen, drinken, nietweten.
// Riek zegt de hele nacht "Doctor" en nooit "dear". Alleen aan de lijn, in haar laatste zin, wel. Dat is de Engelse versie van haar "je" in plaats van "u". Niet uitleggen.
// Niet noemen: wie de man was, het bos, kamfer buiten de la, dat Piffle van zijn stoel viel.
{
const { truus: TR, bol: BO, kaat: KA, mina: MI, prul: PR, teun: TE, riek: RI, fenna: FE, wim: WI, joop: JO, gloop: GL, gerrit: GE, vera: VE, ada: AD } = D.NAMEN_EN;

D.GESPREK.vrij18 = {
  // ---- DE OCHTEND: de elfde leerling. Hij zit al op een te klein stoeltje, buiten
  klas: [['ada', 'Ten, eleven. Good. Everybody\'s here.'], ['mina', 'There are only ten of us, Miss Ada.'], ['ada', 'Today, there are eleven.'], ['gloop', 'Why are the chairs...'], ['ada', '...outside? Inside, they\'ve got headaches. Outside, they run. At first I thought they were pulling my...'], ['gloop', '...leg?'], ['ada', 'Yes. But now my head hurts, too.'], ['gloop', 'Should I take a look...'], ['ada', '...inside? Please. Take the candle, it\'s dark in there. And no running in the hallway.']],

  // ---- DE VLAM. Per plek één zin
  vlam: { kachel: 'It leans away from the stove. Into the classroom.', raam: 'Here it leans outside.', deur: 'It goes past me, into the hallway.', kaart: 'It stands up straight here. The map doesn\'t.', lopen: 'It flaps when I walk.' },
  wijs: { raam: [['ada', 'The window? It\'s closed. Fine, I\'ll open it.'], ['ada', 'Better. But the stove\'s still...']], deur: [['ada', 'The door? I\'ll close it, then.'], ['mina', '(cough)'], ['ada', 'And I\'ll open it again.']], kaart: [['ada', 'That\'s the river, Gloop. It\'s been there for years.']] },
  // je wees de kachel aan. Ze klopt langs de pijp omhoog. Bovenaan klinkt het anders. Meteen gaat het vuur uit en alles open
  kachel: [['ada', 'The stove? But I cleaned it on...'], ['gloop', 'It sounds different up there.'], ['ada', 'It\'s blocked.'], ['ada', 'Out. Both of you. You too, Gloop. Now.']],
  buiten: [['ada', 'The fire\'s out. All the windows are open. And nobody goes back in until I say so.'], ['gloop', 'Inside, the walls were crooked. Out here, they\'re not.'], ['ada', 'Then you sit down in the grass, too. Next to me.'], ['mina', 'So do we get the day off?'], ['ada', 'No.']],

  // ---- JIJ BENT DE PIJP. De klas blijft buiten
  kap: [['truus', 'The cap\'s bent. I\'ll hammer it straight downstairs.'], ['gloop', 'What about the smoke?'], ['truus', 'What\'s left in there goes through you.'], ['gloop', 'Through me?', [['How long will that take?', 1, 'Until it\'s straight.'], ['What does it taste like?', 1, 'You tell me.'], ['(Open your mouth.)', 1, 'Wider.']]], ['truus', 'Blow with the wind. The kids are sitting over there.']],
  kaprecht: [['truus', 'There.'], ['gloop', 'I\'m still full of smoke.'], ['truus', 'Then stay a while. It suits you.']],
  zwaai: [['ada', 'He usually waves. With his cup. He hasn\'t for three days now.'], ['gloop', `${WI}? Maybe he's busy.`], ['ada', 'He\'s always busy. He used to wave anyway, and spill.'], ['gloop', 'Should I go and...'], ['ada', '...check? Yes. Tell him it\'s about chalk. No, don\'t tell him anything. Just look.']],

  // ---- DE WACHTKAMER. Twee dingen die je vannacht nodig hebt
  kaatpols: [['wim', `Sit, ${KA}. Now stand up slowly. I'm counting to ten, and you're not saying anything.`], ['wim', 'There. What have you had to drink today?'], ['kaat', 'Nothing. I filled eighteen glasses. For other people.'], ['wim', 'Then the next one\'s for you. Here, where I can see it.'], ['kaat', `I've got chickens to feed, ${WI}.`], ['wim', 'And did they get a drink?']],
  joophoofd: [['joop', 'Your floor\'s rocking.'], ['wim', 'Let go of the wall. Give me your head.'], ['wim', 'Now we wait for your eyes to stop. Don\'t talk. Not that you were going to.'], ['joop', 'It stopped.']],
  wachtstoel: { bol: `There's nothing wrong with me, actually. I just wanted somebody to check.`, prul: 'This chair belongs to the council. We fit in it just fine.', sjaan: 'I\'m only here to bring back his pan.', kind: 'My knee\'s better already. I\'m waiting for the bandage.' },
  vijfmin: [['gloop', 'It says "dizzy" three times on your board.'], ['wim', 'Dizzy isn\'t an illness, it\'s a word. When does it come? And when does it go? Then you usually know.'], ['gloop', 'And how are you?'], ['wim', 'Fine. I\'m the doctor.', [['Then why are you sitting here?', 1, 'There was an empty chair. That hardly ever happens.'], ['Ada misses you waving.', 1, 'Did she wave? Oh. Then I\'ll wave twice tomorrow.'], ['Your eyes are closed.', 1, 'I listen with my ears.']]], ['wim', 'I still have to see all three of them tonight.'], ['wim', 'Five minutes, Gloop. Then wake me up.'], ['gloop', 'How do I know when it\'s been five minutes?']], // geen antwoord, zijn kin zakt

  // ---- KLUSSEN
  verawerk: [['vera', 'My weather vane\'s been crooked since you blew all that smoke into the wind.'], ['gloop', 'What does it say now?'], ['vera', 'Up.'], ['gloop', 'Is that bad?'], ['vera', 'I can\'t tell people the wind\'s coming from below.']],
  veraklaar: [['vera', 'Straight again. Let go now, or I\'ll be predicting you.']],
  d19vera: [['vera', 'It points at you. I\'ve been watching it all morning.'], ['gloop', 'What if I go over there?'], ['vera', 'Then the wind changes.']],
  adawerk: [['ada', 'Seven of them are up on the roof. They climbed up after you, and now they\'re...'], ['gloop', '...stuck?'], ['ada', 'They call it looking around. One at a time, please. The smallest one first.']],
  adaminadak: [['mina', 'I\'m not stuck. I\'m last. That\'s different.']],
  adaklaar: [['ada', 'Eight, nine, ten. And you. Thank you, Gloop.'], ['ada', 'Next time, please go up when they\'re not...'], ['gloop', '...looking?'], ['ada', 'Exactly.']],
  d19ada: [['ada', 'They drew you on the board. I haven\'t had the heart to wipe it off.'], ['gloop', 'Is that my mouth?'], ['ada', 'That\'s the chimney. Your mouth\'s over there.']],

  // ---- DE AVOND. Nacht overgeslagen: Wim zit er morgen nog, met één oog open
  slapenniet: [['gloop', 'It\'s been more than five minutes.']],
  stoel: [['wim', 'I wasn\'t asleep. This one was open.'], ['gloop', 'There\'s another name on your board.'], ['wim', 'That\'s what you get for closing the other one.']]
};

// ---- NACHT 9: je bent Wim. Zelfde sleutels als D.GESPREK.n9
D.GESPREK.n9_EN = {
  lenen: [['gloop', `It's dark out, ${WI}. That's more than five minutes.`], ['gloop', 'Stay there. I\'ll go.']],

  riek: {
    begin: [['riek', `Doctor. Wet shoes, I hear. Don't bother wiping them, ${KA} mops anyway.`], ['riek', 'The room keeps going away for a moment. And then it comes back, with everything still in it.', [['Since when?', 1, `Sometime this week. I told ${KA} it was the soup.`], ['You\'ll be fine.', 0, 'I\'ll be fine? Now I\'m scared. You never talk like that.'], ['(Give her your hand.)', 1, `Cold hands. ${GE} had those, too. Where are we going?`]]]],
    glas: [['riek', 'Just put it down. I already had a cup of tea this afternoon.'], ['riek', 'Any more and I\'ll have to go out back.']],
    vraag: [['riek', 'Well? What have I got, Doctor?', [['You need sleep.', 1, 'One of those powders? Then I won\'t hear a thing all night. Well, if you say so.', 'slapen'], ['You need to drink more.', 1, `Yes, yes. That's what ${KA} says, too.`, 'drinken'], ['I don\'t know yet.', 1, 'Then keep looking. I\'ve got time.', 'nietweten']]]],
    lijn: [['riek', 'Is that a new rope, Doctor? It\'s warm.', [['For now.', 1, 'Then I\'ll walk for now.'], ['(Say nothing.)', 1, '']]], ['riek', 'I won\'t ask. As long as you hold on, dear.']], // het enige "dear" van de hele nacht
    touw: [['riek', 'Oh. There\'s something to hold on to again.'], ['riek', 'Will you wait here? I\'ll be right back. I used to be faster.']],
    terug: [['riek', 'Ah, that\'s good. That pitcher\'s been sitting there since Monday.'], ['riek', `${GE} always walked out there with me at night, with the lamp. As if a lamp did me any good.`], ['riek', `${KA} has so much on her list already. So I didn't say anything.`, [['Tell her. Tomorrow.', 1, 'Yes, Doctor. I\'ll see what kind of mood she comes in with.'], ['(Pour her another glass.)', 1, 'Another one? Then we\'ll be walking out there again soon.']]]],
    deur: [['riek', 'And you? Have you slept?', [['Later.', 1, 'You said that in the spring, too.'], ['No.', 0, 'You never say that. Are your feet warm, at least?', 'nee']]]],
    mina: [['mina', 'Hi, Gloop. This one\'s free.']] },

  teun: {
    begin: [['teun', 'I wasn\'t asleep. You can write that down...'], ['teun', 'Nice and warm, huh? Last week my feet were cold. Now I sleep three nights in a row, and I just don\'t get...', [['Get what?', 1, 'Up. I just don\'t get up.'], ['Stand up for me.', 1, 'Okay. If the floor will wait a second...'], ['Hello, cat.', 1, 'She\'s not answering. Usually, you get at least a...']]]],
    vraag: [['teun', 'What have I got, Doctor? Or am I just...', [['You need sleep.', 1, 'I\'m already so good at that...', 'slapen'], ['You need to drink more.', 1, 'Small sips, then. Otherwise it comes...', 'drinken'], ['I don\'t know yet.', 1, 'No. I\'m not that easy to...', 'nietweten']]]],
    sterren: [['teun', 'There are so many stars tonight.'], ['teun', 'You can let go now, Doctor. I\'m standing.']], // twee zinnen helemaal af
    lui: [['teun', 'So I wasn\'t being lazy.', [['Not this time.', 1, ''], ['You\'ll be fine.', 0, 'Oh. That\'s what the old doctor told my father, too.']]], ['teun', 'What about all the other times?', [['I don\'t know.', 1, 'Never mind. Just write this one down.']]], ['teun', 'That pipe\'s been hanging like that for a week. I kept thinking, tomorrow...']],
    deur: [['teun', 'And you? Did you eat anything?', [['Later.', 1, 'You have to be careful with that. With me, later always turns into...'], ['No.', 0, 'You never say that. There\'s some soup left. From Tuesday, I think...', 'nee']]]] },

  fenna: {
    begin: [['fenna', 'Come on in, Doctor. I\'m staying down, or I\'ll fall out. Have you slept?', [['Later.', 1, 'That\'s what they say on the ferry, too, when I ask for the fare.'], ['No.', 0, 'You never say that. How do you take your coffee?', 'nee']]], ['fenna', 'I\'m fine on the ferry. But put me in a bed, and I go overboard.', [['Since when?', 1, 'Monday. I\'ve already bolted the bed to the floor.'], ['You\'ll be fine.', 0, 'I\'ll be fine? Should I leave somebody the key to the ferry?'], ['Look at the candle.', 1, 'Which one? Oh, there\'s only one. That\'s a relief.']]]],
    vraag: [['fenna', 'Let\'s hear it. What have I got, Doctor?', [['You need sleep.', 1, 'Then I\'ll sleep on the ferry. At least that bed holds still.', 'slapen'], ['You need to drink more.', 1, 'Water? I\'m on it all day long. Fine, give it here.', 'drinken'], ['I don\'t know yet.', 1, 'I like that better than "you\'ll be fine". Keep looking.', 'nietweten']]]],
    stil: [['fenna', 'Wait. Stay there a second.'], ['fenna', 'It stopped.'], ['fenna', 'You weren\'t in a hurry. Last visit, you kept your coat on.']],
    // DE ENIGE AANWIJZING. Komt altijd, als je bij de deur staat. Gloop zegt er niets over
    enkel: [['fenna', 'How\'s that ankle doing, by the way?', [['I can\'t talk about that.', 1, 'Good. That\'s how it should be.'], ['(Say nothing.)', 1, 'Very proper.'], ['What ankle?', 0, 'Come on. How many ankles do you get in one night?']]], ['fenna', 'But you were under my window, the night of the party. I hear everything there.'], ['fenna', '"Don\'t stand on the left one, man." Three times you said it.', [['Did you see him?', 1, 'It was pouring. All I saw was your hat.'], ['Good night.', 1, 'You made it here. Now you just have to get back, Doctor.']]]] },

  // ONDERWEG: alleen het gevolg van nacht 8, één blik
  bol: [['bol', 'Doctor? Could you check if I\'m still here? I\'m tied to the bed, but still.', [['You\'re still here.', 1, 'Oh, good. I thought so, too, actually.'], [`Go to sleep, ${BO}.`, 1, 'That\'s just what I\'m scared of. That\'s why I\'m sitting up.']]]],
  joop: [['joop', 'Sleeps badly, land.', [['Since when?', 1, 'Since that chain.'], ['(Nod.)', 1, 'Night, Doctor.']]]],

  // VOLGENDE. Vijf uur, geen muziek. Hij doet zijn ogen niet open
  volgende: [['wim', 'Tell me.', [['Nobody believes me.', 1, 'Since when?'], ['At night, I\'m somebody else.', 1, 'Since when?'], ['I\'m okay.', 1, 'Everybody who sits there says that. Since when?']]], ['gloop', 'Since the party.'], ['wim', 'And when does it go away?', [['When I help somebody.', 1, 'Mm.'], ['When I\'m wearing a hat.', 1, 'Mm.'], ['I don\'t know.', 1, 'Mm.']]]],
  hart: [['wim', 'Something\'s stuck. Paper, or a fishbone. It\'ll come out by itself.'], ['wim', 'Sixty-eight. Nice and calm. Stay there a while.']], // het is zijn eigen hart. Niemand zegt dat
  terug: [['gloop', 'I was going to wake you up. I don\'t think I will.']]
};
D.LOS.n9_EN = {
  hoest: 'cough', tegen: 'Gloop? The other way, please.', vol: 'It got us again!', dwars: 'Next.',
  som: 'Three plus four.', nul: 'Five minus five!', goed: 'Good. Finally, somebody who doesn\'t shout the answer.', bijna: 'Almost. You sit in the back row, too.', duizend: 'A thousand plus a thousand!', nee: `No, ${MI}. We'd still be here tomorrow.`, opgeblazen: 'Can I poke him? Very softly?',
  lei: [`${RI}, dizzy.`, `${FE}, dizzy.`, `${TE}, dizzy.`],
  wek: ['Big breath in.', 'Sixty-eight.', 'Next.'], greep: { kip: 'Breathe slowly, ma\'am.', laars: 'That\'s pretty swollen.', kussen: 'Mm.', anders: 'Hold on tight.' },
  papiertje: '"Party night. Look into this."',
  terug: { riek: 'Did you forget something?', teun: 'Oh. Did you leave already...', fenna: 'The way back costs the same, Doctor.' },
  moe: { riek: 'Go on home, Doctor. You\'re tired.', teun: 'Go on home, Doctor. You look the way I...', fenna: 'Go home, Doctor. You\'re tired. I can see that lying down.' },
  los: 'Doctor?', varen: 'glug glug glug', teunglas: 'No, thanks. It makes me feel sick...', tochtzak: 'It was lying there so nicely...', kat: 'Put her back. She\'s dreaming about something...', pats: 'whap', overboord: 'Overboard!',
  rinkel: 'jingle', volgende: 'Next.', tik: 'tick',
  kast: {
    enkels: ['Man. Party night, by the river. Sprained, left.', 'Pine needles in his soles.', 'Smelled of camphor. Not from my ointment.', 'Name: doesn\'t belong here.'],
    handen: [`${TR}. Right hand. Five more years at the forge.`, 'She didn\'t ask.'],
    buik: ['Gloop. Something hard. Been in there for years.', 'Didn\'t tell him.'],
    slaap: [`${WI}. Since when:`] },
  deur: 'DOCTOR ASLEEP. Don\'t knock. Not even quietly.', stoep: { riek: 'From Grandma. The left one is longer.', teun: 'It was a whole loaf. I had to wait a while, and then...', fenna: 'For later.' },
  op: 'I\'m not screaming. See? I\'m not screaming.', rij: 'My turn. My turn.', landt: 'It\'s in the grass. I can\'t reach it.', tok: 'tock', snurk: 'zzz', hoera: 'hooray', neer: 'She waved. I have to wave back.'
};
D.DOEL.n9_EN = {
  les: ['Go to school', 'The little chairs are outside.'], kaars: ['Take a look inside', 'Walk, and the flame flaps. Stand still for a moment.'], wijs: ['Show Ada where it comes from', 'Go and stand there, then point at it.'],
  rook: ['Be the chimney', 'Blow with the wind. The weather vane turns before the wind does.'], kringen: ['Blow smoke rings', 'Hold Space for a moment, then let go.'], wim: [`Stop by ${WI}'s`, 'He isn\'t waving back.'],
  n9Wek: [`Wake up ${WI}`, 'He said five minutes.'], n9Tas: ['Take the bag', 'He won\'t let go of the handle. Give him something else to hold.'], n9Bezoek: ['See all three of them', `${RI}, ${TE}, and ${FE}. Give a hand, walk along, and take your time.`], n9Nog: ['See all three of them', 'When does it come? When does it go?'],
  n9Terug: ['Bring back the bag', `Put it down next to ${WI}.`], n9Zit: ['Stay where you are', 'Do nothing for a while.'], n9Hoed: ['Give back the hat', 'The little key belongs in the lining.'],
  touw: ['Put up the rope behind the house', `You do the posts, ${RI} does the knots.`], vlieger: ['Fly the kite', 'Grass goes flat: give it line. Kite drops: pull. And keep quiet.'], raam: ['Go to the inn', 'There\'s a table by the window.']
};

Object.assign(D.DOEL.n9_EN, { uit: ['Go back outside', 'The floor\'s rocking. Miss Ada\'s by the little chairs.'], ada: ['Talk to Miss Ada', 'She\'s by the little chairs in the grass.'], kap: [`Talk to ${TR}`, 'She\'s putting a ladder against the school.'], dak: ['Climb back onto the roof', `${TR}'s ladder is against the school.`], kaat: [`Go see ${KA}`, `She stood up too fast. ${WI}'s holding her wrist.`], joop: [`Talk to ${JO}`, 'He\'s holding on to the wall.'], tel: ['Stand still', `${WI}'s counting to ten.`], vraag: [`Talk to ${WI}`, 'He\'s sitting on a chair himself.'], hoed: ['Pick up the hat', `It fell off ${WI}'s lap.`], zit: [`Sit down next to ${WI}`, 'There\'s a free stool. He said five minutes.'], slaap: ['Stay where you are', 'He said five minutes.'], n9Uit: ['Slip out quietly', `${WI}'s asleep. It's getting light outside.`] });
D.LOS.n9_EN.deurdenk = ['Five minutes, he said. That was a while ago.', `First ${WI}. Then the door.`];

// WAT ER VERDER IN BEELD STAAT, uit 59-dokter.js. De gesprekken komen uit n9_EN, dus D.DOKTER_EN is compleet
D.DOKTER_EN = Object.assign({}, D.GESPREK.n9_EN, {
  los: D.LOS.n9_EN, kast: D.LOS.n9_EN.kast,
  naam: { riek: RI, teun: TE, fenna: FE, wim: WI, gloop: GL, mina: MI, bol: BO, joop: JO },
  nacht: 'Tonight', doel: { wek: `Wake up ${WI}`, tas: 'Take the bag', langs: 'See all three of them', lei: 'Who\'s first?', leinu: 'Who\'s next?', pad: 'Walk on to the next one', weg: 'Go back outside', terug: 'Bring back the bag', zit: 'Stay where you are', kast: 'Give back the hat',
    riek: `Why is ${RI} dizzy?`, teun: `Why is ${TE} dizzy?`, fenna: `Why is ${FE} dizzy?`, teunraam: `Now open ${TE}'s window`, teunkat: 'Bring the cat outside too', teunneer: 'Put the cat down outside', teunweg: 'Get going again' }, ruilvraag: 'Give him something else to hold',
  nog: { even: 'One moment.', niet: 'Not right now.', kies: 'Pick an answer first.', lei: 'Pick somebody first.', hier: 'There\'s nothing here.' },
  ruil: [['A chicken.', 'kip'], ['A boot.', 'laars'], ['A pillow.', 'kussen']],
  leikop: 'Dizzy', leiklaar: `Back to ${WI}`, nogeens: 'try again', leigoed: 'better', leifout: 'still dizzy',
  knop: ['Hand', 'Candle', 'Wrist', 'Glass', 'Head', 'Lie flat'], laatlos: 'Let go',
  ding: { weg: 'Leave', achter: 'Stretch', touwpak: 'Take the rope', touwspan: 'Pull the rope tight', touwvast: 'Tie the rope', roep: `Get ${RI}`, deur: 'Push the door open', raam: 'Open the window', kat: 'Pick up the cat', katneer: 'Put down the cat', kar: `Let ${TE} sit down`, wek: 'Wake up', zit: 'Sit down', hand: 'Give a hand', praat: 'Talk' },
  kateerst: 'Put the cat down first. Outside.',
  bezig: { riek: 'Well? Are you finished, Doctor?', teun: 'Are you done already, or is there still...', fenna: 'Well? Are we there yet, Doctor?' },
  bezigkeus: [['Wait. I\'m still working.', 1, '', 'nogbezig'], ['That\'s all I can do.', 1, '', 'half']],
  tip: { riek: { hand: 'Give her a hand and walk with her a little.', handnog: 'Give her a hand, then stand still for a moment.', plat: 'Try looking under the back door, flat on the floor.', leun: 'There\'s rope on the hook. Or stretch out yourself, at the back door.', rek: 'Stretch at the back door and hold on.', touw1: 'Put up the rope by the back door.', touw2: 'Tie the rope to the outhouse.', touw3: `Get ${RI}. The rope's up.` },
    teun: { buiten: 'Give him a hand. How does he stand outside?', raam: 'Inside, the window\'s still closed.', kat: 'The cat\'s still inside.', teun: `${TE}'s still inside himself.`, draagt: 'Put the cat down outside.' },
    fenna: { kaars: 'Move the candle in front of her eyes, then hold it still.', hoofd: 'Tilt her head slowly, and wait.', anders: 'Now tilt her head the other way, and wait again.' } },
  hulp: { loop: 'Walk: A and D, or hold the mouse button.', hand: 'Walk along slowly.', handnog: 'Walk along slowly. Or stand still for a moment.', kaars: 'Move the candle: A and D, or the mouse. Done: E', pols: 'Just feel.', hoofd: 'Tilt slowly: A and D, or drag. Done: E', plat: 'Next: Space', rek: 'Hold D or the mouse button.', vast: 'HOLD ON: Space or mouse', wacht: 'Keep holding.', stil: 'Do nothing.' },
  zie: { drinkt: `${FE} drinks the whole glass.`, dichtgestopt: 'The gap\'s closed off. There\'s a sack in front of it.', opzij: 'There\'s a sack of flour next to the door.', niets: 'A dark floor.', stop: 'She stops at the doorpost.', teunop: `${TE} is standing still.` },
  goed: { riek: `Good. ${RI}'s drinking again.`, teun: `Good. ${TE}'s awake.`, fenna: 'Good. Her bed is holding still.' },
  fout: { riek: 'Wrong. She pours it into the fern.', teun: 'Wrong. The cat screams until he goes outside.', fenna: 'Wrong. Her bed\'s still spinning.' },
  half: { riek: 'Wrong. She still has to go out there alone.', teun: `Wrong. ${TE}'s still wobbling.`, teunbuiten: 'Wrong. He\'s fine outside. Inside, he isn\'t.', fenna: 'Wrong. Her bed\'s still spinning.' },
  foutslaap: 'Wrong. Powder doesn\'t help here.',
  laden: [['Ankles', 'enkels'], ['Hands', 'handen'], ['Belly', 'buik'], ['Sleep', 'slaap']], la: 'Open a drawer:', sleutel: 'Put the little key back in the hat.', kastvraag: 'There\'s a little key stuck to you.', slot: 'You put the hat down next to him.', verder: 'Space'
});
// uit 59-rook.js
D.ROOK_EN = { doel: [`A smoke ring for ${WI}`], tien: 'Five plus five!', nul: 'I got zero, too.', wim: 'Now send one to the doctor! Then he\'ll wave.', eend: 'A duck!', boot: 'A boat!', huis: 'That\'s our house!', kip: 'A chicken!' };

D.BOEK.vrij18 = {
  vraag: { hoofdpijn: 'Why does the whole class have a headache?' },
  weet: { hoofdpijn: { buiten: `${AD}: "Inside, they've got headaches. Outside, they run."`, kachel: 'The flame leans away from the stove. Into the classroom.', raam: 'By the window, the flame leans outside.', pijp: 'The pipe sounds different at the top.' } },
  hulp: { vera: `${VE}'s weather vane is crooked. Next to the school.`, ada: 'There are seven children on the roof of the school.' }
};
D.BOEK.n9_EN = { vraag: `${WI}: "When does it come? And when does it go?"`, links: `${FE}: "Don't stand on the left one, man."`, naalden: '"Party night. Look into this." A slip of paper around a bandage.' };
// Pas de ochtend na nacht 9. De speler zoekt zelf het beeld erbij, uit vier plaatjes zonder naam. Hij denkt dan aan Piffle, en niemand zegt dat
Object.assign(D.RAAR, {
  links: { dag: 19, plaatje: 1, kies: { lint: '', klompen: 'That\'s wet. Not sore.', stoel: 'That\'s dizzy.', touw: 'That\'s rope.', laarzen: 'That\'s crooked. Not sore.' }, goed: 'lint', a: `${FE}: "Don't stand on the left one, man."`, b: 'Three pine needles in a bandage. "Party night. Look into this."', vraag: 'Who hurt his left foot that night?' }
});
}

// ---- losse regels van de bouwer: knoppen, het bord, het boekje, en wat er op de schermen van het dak, de hoed en de wachtkamer staat
{
const { truus: TR, kaat: KA, vera: VE, ada: AD, wim: WI, joop: JO, mina: MI } = D.NAMEN_EN, V = D.GESPREK.vrij18, B = D.BOEK.vrij18, N9 = D.DOEL.n9_EN;
Object.assign(V, { te_vroeg: ['It\'s still light out. I could wait on the bench.'], eerst: `Miss Ada still needs me, up on the hill.`, eerstwim: `${WI} hasn't waved in three days. I should take a look.`, dakmis: 'Not there!' });
D.KNOP18 = { wijs: { kachel: 'point at the stove', raam: 'point at the window', deur: 'point at the door', kaart: 'point at the map' }, tilda: 'climb the ladder', hang: 'hang on it', trek: 'pull', vang: 'catch', wek: `wake up ${WI}` };
D.DOEL.vrij18_EN = Object.assign({}, N9, {
  zwaai: [`Talk to ${AD}`, 'She keeps looking at the house across the yard.'], vrij: ['Sit down next to the doctor', 'Five minutes, he said. Or look around a little longer first.'], bed: ['Go to sleep', `${WI}'s still in his chair, up on the hill.`], wek: [`Wake up ${WI}`, 'He said five minutes. That was a while ago.'],
  hang: ['Pull the weather vane straight', 'Hang on it, and pull when you swing out to the right.'], dak: ['Get the children off the roof', 'Stand right under one, and catch.'] });
B.regel = { kap: `${TR} wants to fix the chimney. Her ladder's against the school.`, vera: `Pull ${VE}'s weather vane straight. Next to the school.`, dak: 'Catch the children. They\'re on the roof of the school.' };
B.vraag.duizelig = D.BOEK.n9_EN.vraag; B.weet.duizelig = { links: D.BOEK.n9_EN.links, naalden: D.BOEK.n9_EN.naalden };
D.SLOT18 = ['The doctor\'s asleep. Not in his chair, but against you.', 'All three of them were dizzy, and it was something different every time.', 'That\'s the end of day 18. There\'s no day 19 yet.'];
D.SLOT18_NIET = [`Up on the hill, ${WI}'s still sitting in his chair.`, 'There are three names on his board.', D.SLOT18[2]];
D.OPVANG18 = [];
Object.assign(D.PRENT5 ||= {}, { 'hoed kantelen': 'tilt the hat', terugleggen: 'put it back', 'mond draaien, met de wind mee': 'turn your mouth, with the wind', 'vasthouden en los: een volle wolk': 'hold, then let go: a full cloud', richten: 'aim', 'vasthouden tot goud, en los': 'hold until it\'s gold, then let go', 'kort: een plofje': 'short: a puff', 'vasthouden tot goud: een kring, een nul': 'hold until it\'s gold: a ring, a zero', Spatie: 'Space' });
Object.assign(D.TALEN.en.zinnen, { 'Er stond al iets. Nu niet meer.': 'There was already something there. Not anymore.', 'Dit is een vier. Denk ik.': 'This is a four. I think.', 'Dat ben ik. Ongeveer.': 'That\'s me. More or less.', 'Vol.': 'Full.', 'Naar beneden': 'Climb down', 'bij Kaat blijven': `stay with ${KA}`, 'praten met Joop': `talk to ${JO}`, 'praten met Wim': `talk to ${WI}`, 'hoed oprapen': 'pick up the hat', 'Wim wakker maken': `wake up ${WI}`, 'wakker maken': 'wake up', 'opklimmen': 'climb up' });
void MI;
}

// Teun bij de kar, in nacht 9
D.DOKTER_EN.los = Object.assign({}, D.DOKTER_EN.los, { kar: 'Can I sit on the cart for a bit? Then I don\'t have to keep...', karna: 'There. Now I don\'t have to do anything for a while...' });
