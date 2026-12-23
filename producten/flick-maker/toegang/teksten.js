// Alles wat de klant leest. CONCEPT: laten keuren voordat het live gaat.
const LOOKUP = 'https://gumroad.com/license-key-lookup';

export const TEKST = {
  // stand
  geen: 'Design anything for free. You only pay when you download.',
  personal: 'Personal license active on this device.',
  seller: 'Seller license active on this device.',
  design: 'You own this design.',
  voorlopig: 'Your download is open for now. We will check your code as soon as we can reach Gumroad.',

  // waarom een download niet vrij is
  betaald: 'This one needs a license. The print-fit test and the free sample are yours to try first.',
  verkooprecht: 'Making a whole list of names comes with the Seller license.',
  nakijken: 'We have not been able to check your code for a while. Go online and press Download again. Using an ad blocker? Allow api.gumroad.com.',

  // na het invullen van een code
  leeg: 'Paste your code first. It is in the receipt Gumroad emailed you.',
  vorm: 'That does not look like a full code. It has four groups of eight letters and numbers, like 1A2B3C4D-1A2B3C4D-1A2B3C4D-1A2B3C4D.',
  onbekend: 'Gumroad does not know this code for this tool. Copy the whole code from your receipt and try again.',
  gestopt: 'This code no longer works, because the purchase was refunded or the code was turned off. Think that is wrong? Reply to your Gumroad receipt and we will help.',
  onbereikbaar: 'We cannot reach Gumroad right now, so we cannot check your code. Your code may be fine. Try again in a few minutes. Using an ad blocker? Allow api.gumroad.com.',
  goedPersonal: 'Thank you! Personal license active. Print for yourself and as gifts.',
  goedSeller: 'Thank you! Seller license active. You can sell the prints you make.',
  goedDesign: 'Thank you! This design is yours. Print it for yourself and as a gift.',
  anderOntwerp: (/** @type {string} */ code) => `Your code works, but it belongs to design ${code}. Choose the same toy and type the same words, and the download opens.`,
  zonderOntwerp: 'This code is real, but no design was saved with the order. Reply to your Gumroad receipt and we will fix it.',
  nietOnthouden: ' Your browser does not let us remember the code, so keep it for next time.',

  // knoppen
  koopPersonal: 'Get Personal',
  koopSeller: 'Get Seller',
  koopDesign: 'Just this design',
  kwijt: { tekst: 'Lost your code?', link: LOOKUP },
};

/** Komt als LICENSE.txt bij elke download. Geen jurist gezien. */
export const LICENTIE = {
  geen: 'Free sample. Print it for yourself and as gifts. Please do not sell prints or share the files.',
  personal: 'Personal license. Print for yourself and as gifts. Selling prints needs a Seller license. Please do not sell or share the files.',
  design: 'Single design, personal use. Print it for yourself and as gifts. Selling prints needs a Seller license. Please do not sell or share the files.',
  seller: 'Seller license. One person or one shop may sell physical prints made with this tool, as many as you like. Do not sell, share or give away the files or your code. Use only names, words and artwork you have the right to use. You are the seller: product safety, taxes, refunds and marketplace rules are yours to follow.',
};
