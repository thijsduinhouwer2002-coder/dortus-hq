// WIE ZOU HET ZIJN? De grote vraag van dag 1 tot en met 3 (inhoud/bouwklaar/VERDENKEN-DAG-1-3.md, zinnen nagelezen op 27 december). Laden NA 39-zz1-dag-1-kaars-en.js
// De redenen zeggen mensen over zichzelf of over een ander. Niemand beschuldigt iemand, en niets wijst naar iemand van buiten
{
const { truus: TR, kaat: KA, prul: PR, sjaan: SJ, ivo: IV } = D.NAMEN_EN;
D.VERDACHT_EN = {
  // DE VERGADERING. begin vervangt Piffles eerste zin, niet zijn antwoord op "I didn't do it."
  begin: 'Dear friends. You all know why we are here.', niet: 'So you say. We will write it down.',
  // net voor "Then I have thirty days to find out who really did it."
  kaars: [['gloop', 'There was a candle in the cave last night. Who wasn\'t here when the lamps were lit?'],
    ['prul', 'Two of you were late. We do not name names.'],
    ['kaat', 'I was in the square. Where else would I be?'],
    ['sjaan', 'Don\'t look at me, hon. I never left my barrel.'],
    ['otis', 'I went to get some cider. There was nobody at the barrel.'], ['otis', 'Or I was asleep.'],
    ['prul', 'Thank you, Otis.'],
    ['truus', '...']],
  // helemaal aan het eind, als iedereen wegloopt
  reden: [['sjaan', 'Come and eat, everybody. Half the village was too scared to walk home last night. My inn hasn\'t been this full in years.'], ['prul', 'Did you notice? Everybody listened to our whole speech. That is new.']],

  // HET DAGBOEK, elke dag, naast de kaars
  kaars2: 'Who lit the candle in the cave?', // vanaf dag 2 korter, anders blijft er geen plek voor je eigen notities
  boek: 'Who wouldn\'t mind if I had to leave?',
  // HET STEENTJE bij je bed, op dag 2 en 3
  gisteren: n => `Yesterday I thought it was ${n}.`, gisterkaars: n => `Yesterday I thought ${n} lit the candle.`, // op dag 1 ging de vraag over de kaars
  ik: 'me',

  // DAG 2
  deken: [['gloop', 'I\'ll take it with me.'], ['gloop', 'It was gone all night. Whoever brought it back knows where it was.']],
  kaatlaat: [['kaat', `Before you hear it from somebody else: I was late to the party. But ${TR} came in right behind me.`]], // zelfde zin als dag2.kaatlaat, zonder "And"

  // DAG 3, 's avonds. nagels alleen als je het overdag nog niet hoorde
  nagels: [['gloop', 'Are you counting nails?'], ['truus', 'Yes. There are too many left.'], ['truus', 'You stick everything back together. So nobody needs a blacksmith.']],
  lou: [['lou', `${SJ} used to close at ten. Now there aren't enough chairs. She hums when she counts the money.`]],
  slot: { ivo: `${IV} took your hinge.`, nagels: `${TR} sold eleven nails this year. Because of you.` }
};
}
