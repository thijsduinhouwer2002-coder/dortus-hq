// Versie 18: wat er bij kwam na de eerste volledige speelbeurt (28 december). Wat Gloop zegt is VOORLOPIG, nog niet langs de schrijver
{
const { truus: TR, sjaan: SJ } = D.NAMEN_EN;
D.RONDE18_EN = {
  // het dagboek: waar je ja op zei
  klus: { kop: 'I said I\'d help', klaar: n => `Tell ${n} it's done`, toets: 'show a job on screen', toetsweg: 'hide the job' },
  // de naam onder het stuk dat je aanwijst, bij het ijzer in de wagenschuur
  stuk: { scharnier: 'A hinge', gewicht: 'A weight', klink: 'A latch', schakel: 'A chain link', hangslot: 'A padlock' },
  // vermommen
  sjaal: 'Everybody knows her by that headscarf.', haakknop: 'look at the hook', haak: [['gloop', `An empty hook. ${TR}'s headscarf hangs here at night.`], ['gloop', `With that on, would people think I'm ${TR}?`]],
  om: `People will think you're ${TR} now. Hang it back to be Gloop again.`, pet: 'With somebody else\'s hat on, people think you\'re them.',
  // Mina bij haar raam, als je nog niet bij de herberg aanklopte
  mina: [['mina', `Psst! Are you going to the inn? ${SJ} won't let you in.`], ['gloop', 'Why not?'], ['mina', 'Because you\'re you.']],
  plafond: ['gloop', 'Voices again. They\'re right above my ceiling.'],
  // op het bankje, als er nog iets openstaat wat je beloofde. Morgen kan dat niet meer
  nogbeloofd: ['gloop', 'I still promised somebody some help. By tomorrow it\'ll be too late.'],
  kiesgezicht: 'Pick a face first, with A and D.'
};
D.VERDACHT_EN.deken[1][1] = 'It was on my bed when I fell asleep. Whoever brought it back knows where it went.';
}
