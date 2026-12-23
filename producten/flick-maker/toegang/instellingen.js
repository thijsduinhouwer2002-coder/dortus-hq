// Alles wat de winkel bepaalt, staat hier. Hoe je aan de nummers komt: plakblad.md.
// Dit bestand gaat mee naar de browser: zet er nooit een Gumroad-sleutel (access token) in.
// Het product-ID mag wel openbaar zijn.

/** @type {import('./toegang.js').Instellingen} */
export const INSTELLINGEN = {
  // false = alles is vrij te downloaden, zoals nu. Pas op true als de twee ID's hieronder zijn ingevuld.
  aan: false,

  producten: {
    // Gumroad: product > Content > License key-blok > product ID
    personal: { id: '', link: '', prijs: '' }, // link: https://duinhouwer8.gumroad.com/l/...   prijs: '$..' (Thijs beslist)
    seller: { id: '', link: '', prijs: '' },
    // Los kopen van een ontwerp. Leeg laten = die knop bestaat niet.
    design: { id: '', link: '', prijs: '' },
  },
  // Zo heet het verplichte tekstveld bij het losse ontwerp in Gumroad, letter voor letter.
  ontwerpVeld: 'Design code',
  // Deze keuzes horen bij een los gekocht ontwerp. Maat, hand en speling staan er met opzet niet bij:
  // wie na het passtukje een andere speling nodig heeft, moet zijn ontwerp opnieuw kunnen downloaden.
  ontwerpKeuzes: ['shape', 'text', 'second'],

  // De gratis proef: het passtukje is altijd vrij, en deze vormen zonder tekst of met een van deze teksten.
  gratis: { shapes: ['rose'], teksten: ['HELLO'] },

  bewaarnaam: 'dortus-flick-toegang',
  utm: 'utm_source=flickmaker&utm_medium=programma&utm_campaign=toegang',

  opnieuwNaUren: 24,  // zo vaak kijken we een bewaarde code na
  zonderNetDagen: 30, // zo lang werkt een goedgekeurde code door als Gumroad niet bereikbaar is
  noodUren: 24,       // nieuwe code terwijl Gumroad weg is: zo lang alvast open, een keer. 0 = niet doen
  wachtMs: 8000,      // langer wachten we niet op Gumroad
};
