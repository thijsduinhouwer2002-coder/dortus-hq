// Regelt wie wat mag downloaden, met een licentiecode van Gumroad. Zonder eigen server en zonder pakketten.
// Ontwerpen blijft altijd vrij: dit bestand gaat alleen over het moment van downloaden. Uitleg: LEESMIJ.md.
import { TEKST, LICENTIE } from './teksten.js';

const VRAAG = 'https://api.gumroad.com/v2/licenses/verify';
const UUR = 3600e3, DAG = 24 * UUR;

/**
 * @typedef {'geen' | 'design' | 'personal' | 'seller'} Recht
 * @typedef {'personal' | 'seller' | 'design'} Soort
 * @typedef {{ id: string, link: string, prijs: string }} Product
 * @typedef {Record<string, unknown>} Ontwerp  de keuzes op het scherm
 * @typedef {'passtuk' | 'ontwerp' | 'lijst'} Wat  passtukje, een ontwerp, of een lijst namen in een keer
 * @typedef {{ soort: Soort, tekst: string, link: string }} Knop
 * @typedef {{ mag: true, recht: Recht, tekst: string, licentie: string }
 *   | { mag: false, reden: 'betaald' | 'verkooprecht' | 'nakijken', tekst: string, knoppen: Knop[] }} Antwoord
 * @typedef {{ goed: boolean, reden: string, recht: Recht, tekst: string }} Uitslag
 * @typedef {{ aan: boolean, producten: Record<Soort, Product>, ontwerpVeld: string, ontwerpKeuzes: string[],
 *   gratis: { shapes: string[], teksten: string[] }, bewaarnaam: string, utm: string,
 *   opnieuwNaUren: number, zonderNetDagen: number, noodUren: number, wachtMs: number }} Instellingen
 * @typedef {{ code: string, soort: Soort | null, ontwerp?: string, gezien: number }} Bewaard
 *   soort null: Gumroad was weg, deze code is nog nooit nagekeken
 * @typedef {{ codes: Bewaard[], noodOp: boolean }} Stand
 */

/** Haalt de code uit wat iemand plakt: spaties, kleine letters, een ander streepje of "License key:" ervoor mag. */
export function leesCode(/** @type {unknown} */ invoer) {
  const tekst = String(invoer ?? '').toUpperCase().replace(/[\s\u00AD\u200B-\u200D\uFEFF]+/g, ' ');
  const vier = /(?:^|[^0-9A-Z])([0-9A-F]{8})[ \-\u2010-\u2015]*([0-9A-F]{8})[ \-\u2010-\u2015]*([0-9A-F]{8})[ \-\u2010-\u2015]*([0-9A-F]{8})(?![0-9A-Z])/.exec(tekst);
  return vier ? vier.slice(1).join('-') : null;
}

const gewoon = (/** @type {unknown} */ x) => String(x ?? '').normalize('NFKC').trim().replace(/\s+/g, ' ').toLowerCase();
const kaal = (/** @type {unknown} */ x) => String(x ?? '').toUpperCase().replace(/[^0-9A-Z]/g, '');

/** Korte afdruk van een ontwerp, zoals ROSE-3K9QX-T07BMA. Zelfde keuzes geven altijd dezelfde afdruk. */
export function ontwerpCode(/** @type {Ontwerp} */ ontwerp, /** @type {string[]} */ keuzes) {
  const tekst = JSON.stringify(keuzes.map((k) => gewoon(ontwerp[k])));
  let a = 0xdeadbeef, b = 0x41c6ce57; // cyrb53: 53 bits, genoeg om nooit per ongeluk gelijk te zijn
  for (let i = 0; i < tekst.length; i++) {
    const c = tekst.charCodeAt(i);
    a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677);
  }
  a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909);
  b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909);
  let rest = 4294967296 * (2097151 & b) + (a >>> 0), uit = '';
  for (let i = 0; i < 11; i++) { uit = '0123456789ABCDEFGHJKMNPQRSTVWXYZ'[rest % 32] + uit; rest = Math.floor(rest / 32); }
  return `${kaal(ontwerp.shape).slice(0, 8) || 'DESIGN'}-${uit.slice(0, 5)}-${uit.slice(5)}`;
}

/** Leest het tekstveld uit het antwoord. Gumroad geeft ["Naam: waarde"], elders in hun API is het { Naam: waarde }. */
function leesVeld(/** @type {any} */ velden, /** @type {string} */ naam) {
  const paren = Array.isArray(velden)
    ? velden.map((v) => { const s = String(v), i = s.indexOf(':'); return [s.slice(0, i), s.slice(i + 1)]; })
    : Object.entries(velden ?? {});
  return String(paren.find(([k]) => gewoon(k) === gewoon(naam))?.[1] ?? '').trim();
}

/** Zonder localStorage (dichtgezet, of prive) onthouden we het alleen zolang de pagina open is. */
function maakGeheugen(/** @type {Pick<Storage, 'getItem' | 'setItem'> | undefined} */ kast, /** @type {string} */ naam) {
  /** @type {Stand | null} */
  let los = null;
  return {
    /** @returns {Stand} */
    lees() {
      if (los) return los;
      try {
        const x = JSON.parse(kast?.getItem(naam) ?? 'null');
        const codes = (Array.isArray(x?.codes) ? x.codes : []).filter((/** @type {any} */ c) => leesCode(c?.code) && Number.isFinite(c.gezien));
        return { codes, noodOp: x?.noodOp === true };
      } catch { return { codes: [], noodOp: false }; }
    },
    /** @returns {boolean} blijft het bewaard als de pagina dichtgaat? */
    schrijf(/** @type {Stand} */ stand) {
      try {
        if (!kast) throw 0;
        kast.setItem(naam, JSON.stringify(stand));
        los = null;
        return true;
      } catch { los = stand; return false; }
    },
  };
}

function browserKast() { try { return globalThis.localStorage; } catch { return undefined; } }

/**
 * @param {Instellingen} inst
 * @param {{ vraag?: typeof fetch, kast?: Pick<Storage, 'getItem' | 'setItem'>, nu?: () => number }} [proef] alleen voor de toets
 */
export function maakToegang(inst, proef = {}) {
  const vraag = proef.vraag ?? ((...a) => fetch(...a)), nu = proef.nu ?? Date.now;
  const geheugen = maakGeheugen('kast' in proef ? proef.kast : browserKast(), inst.bewaarnaam);
  const soorten = /** @type {Soort[]} */ (['seller', 'personal', 'design']).filter((s) => inst.producten[s].id);
  if (inst.aan) for (const s of /** @type {Soort[]} */ (['personal', 'seller', 'design'])) {
    const { id, link } = inst.producten[s];
    if (!!id !== !!link || (s !== 'design' && !id)) throw new Error(`Toegang staat aan, maar bij "${s}" ontbreekt het product-ID of de link. Zie plakblad.md.`);
  }

  /** Een vraag aan Gumroad over een product. "weg" betekent: geen bruikbaar antwoord, zegt dus niets over de code. */
  async function vraagEen(/** @type {string} */ code, /** @type {Soort} */ soort) {
    const klok = new AbortController(), wekker = setTimeout(() => klok.abort(), inst.wachtMs);
    try {
      const body = new URLSearchParams({ product_id: inst.producten[soort].id, license_key: code, increment_uses_count: 'false' });
      const r = await vraag(VRAAG, { method: 'POST', body, signal: klok.signal, credentials: 'omit', referrerPolicy: 'no-referrer' });
      const j = await r.json();
      if (j?.success === true) {
        const p = j.purchase ?? {};
        // `disputed` blijft ook waar als wij het geschil winnen, daarom telt dispute_won mee
        const terug = p.refunded || p.chargebacked || (p.disputed && !p.dispute_won);
        return { uit: terug ? 'gestopt' : 'goed', soort, ontwerp: soort === 'design' ? leesVeld(p.custom_fields, inst.ontwerpVeld) : undefined };
      }
      // Alleen een echt "nee" telt: 404 met success false. Te druk (429) of storing (500) is geen nee.
      if (r.status === 404 && j?.success === false) return { uit: /disabled|expired/i.test(j.message ?? '') ? 'gestopt' : 'onbekend', soort };
    } catch { /* geen net, te traag, geblokkeerd of geen JSON */ } finally { clearTimeout(wekker); }
    return { uit: 'weg', soort };
  }

  /** Kijkt bij alle producten of de code ergens past. */
  async function kijkNa(/** @type {string} */ code, /** @type {Soort | null} */ soort = null) {
    const alle = await Promise.all((soort && inst.producten[soort].id ? [soort] : soorten).map((s) => vraagEen(code, s)));
    for (const uit of ['goed', 'gestopt', 'weg']) { const a = alle.find((x) => x.uit === uit); if (a) return a; }
    return { uit: 'onbekend', soort: null, ontwerp: undefined };
  }

  const geldig = (/** @type {Bewaard} */ c) => nu() - c.gezien < (c.soort ? inst.zonderNetDagen * DAG : inst.noodUren * UUR);
  const oud = (/** @type {Bewaard} */ c) => !c.soort || Math.abs(nu() - c.gezien) >= inst.opnieuwNaUren * UUR;

  /** Zet een code in het geheugen, of haalt hem weg. Leest eerst opnieuw: er kan nog een tabblad open staan. */
  function onthoud(/** @type {string} */ code, /** @type {Bewaard | null} */ nieuw, noodOp = geheugen.lees().noodOp) {
    const codes = geheugen.lees().codes.filter((c) => c.code !== code);
    return geheugen.schrijf({ codes: nieuw ? [...codes, nieuw] : codes, noodOp });
  }

  /** @type {Promise<boolean> | null} */
  let bezig = null;
  /** Kijkt oude codes opnieuw na. Geeft true als er iets veranderde. Gumroad weg: dan blijft alles zoals het is. */
  function verversen() {
    return (bezig ??= (async () => {
      let anders = false;
      for (const c of inst.aan ? geheugen.lees().codes.filter(oud) : []) {
        const a = await kijkNa(c.code, c.soort);
        // Intussen op "vergeten" gedrukt? Dan niet terugzetten.
        if (a.uit === 'weg' || !geheugen.lees().codes.some((x) => x.code === c.code)) continue;
        const goed = a.uit === 'goed';
        onthoud(c.code, goed ? { code: c.code, soort: a.soort, ontwerp: a.ontwerp, gezien: nu() } : null, goed ? false : undefined);
        anders ||= !goed || c.soort !== a.soort;
      }
      return anders;
    })().finally(() => { bezig = null; }));
  }

  const isGratis = (/** @type {Ontwerp} */ o) => inst.gratis.shapes.includes(String(o.shape))
    && ['', ...inst.gratis.teksten].some((t) => gewoon(t) === gewoon(o.text)) && gewoon(o.second) === '';
  const codeVan = (/** @type {Ontwerp} */ o) => ontwerpCode(o, inst.ontwerpKeuzes);

  /** Het beste recht dat nu geldt. Met een ontwerp erbij tellen ook los gekochte ontwerpen mee. */
  function recht(/** @type {Ontwerp | undefined} */ ontwerp) {
    const codes = geheugen.lees().codes.filter(geldig);
    const heeft = (/** @type {Soort | null} */ s) => codes.some((c) => c.soort === s);
    if (heeft('seller')) return { recht: /** @type {Recht} */ ('seller'), voorlopig: false };
    if (heeft('personal')) return { recht: /** @type {Recht} */ ('personal'), voorlopig: false };
    if (ontwerp && codes.some((c) => c.soort === 'design' && kaal(c.ontwerp) === kaal(codeVan(ontwerp)))) return { recht: /** @type {Recht} */ ('design'), voorlopig: false };
    return heeft(null) ? { recht: /** @type {Recht} */ ('personal'), voorlopig: true } : { recht: /** @type {Recht} */ ('geen'), voorlopig: false };
  }

  /** De link naar de winkel. Bij een los ontwerp staat de afdruk alvast in het veld op de productpagina. */
  function koopLink(/** @type {Soort} */ soort, /** @type {Ontwerp | undefined} */ ontwerp) {
    const { link } = inst.producten[soort];
    const extra = soort === 'design' && ontwerp ? `&${encodeURIComponent(inst.ontwerpVeld)}=${encodeURIComponent(codeVan(ontwerp))}` : '';
    return `${link}${link.includes('?') ? '&' : '?'}${inst.utm}${extra}`;
  }

  /** @returns {Knop[]} */
  function knoppen(/** @type {Soort[]} */ welke, /** @type {Ontwerp} */ ontwerp) {
    const naam = { personal: TEKST.koopPersonal, seller: TEKST.koopSeller, design: TEKST.koopDesign };
    return welke.filter((s) => inst.producten[s].id).map((s) => ({
      soort: s, tekst: [naam[s], inst.producten[s].prijs].filter(Boolean).join(' '), link: koopLink(s, ontwerp),
    }));
  }

  /** @returns {Antwoord} */
  function oordeel(/** @type {Wat} */ wat, /** @type {Ontwerp} */ ontwerp) {
    const ja = (/** @type {Recht} */ r, tekst = '') => /** @type {Antwoord} */ ({ mag: true, recht: r, tekst, licentie: LICENTIE[r] });
    if (!inst.aan) return ja('geen');
    const r = recht(ontwerp);
    if (r.recht === 'seller') return ja('seller', TEKST.seller);
    if (wat === 'passtuk' || (wat === 'ontwerp' && r.recht === 'geen' && isGratis(ontwerp))) return ja(r.recht);
    if (wat === 'ontwerp' && r.recht !== 'geen') return ja(r.recht, r.voorlopig ? TEKST.voorlopig : r.recht === 'design' ? TEKST.design : TEKST.personal);
    // Er is wel een code, maar die is te lang niet nagekeken: eerst dat zeggen, niet opnieuw laten kopen.
    const slaapt = geheugen.lees().codes.some((c) => !geldig(c) && (wat === 'lijst' ? c.soort === 'seller' : c.soort !== 'design' || kaal(c.ontwerp) === kaal(codeVan(ontwerp))));
    if (slaapt) return { mag: false, reden: 'nakijken', tekst: TEKST.nakijken, knoppen: [] };
    if (wat === 'lijst') return { mag: false, reden: 'verkooprecht', tekst: TEKST.verkooprecht, knoppen: knoppen(['seller'], ontwerp) };
    return { mag: false, reden: 'betaald', tekst: TEKST.betaald, knoppen: knoppen(['design', 'personal', 'seller'], ontwerp) };
  }

  return {
    /** Bij het openen van de pagina. Niet op wachten: het scherm mag meteen aan. */
    start: verversen,

    /** Wat staat er naast de knop Download? Rekent niets na bij Gumroad, dus ook goed bij elke toetsaanslag. */
    stand(/** @type {Ontwerp | undefined} */ ontwerp) {
      if (!inst.aan) return { recht: /** @type {Recht} */ ('geen'), tekst: '' };
      const r = recht(ontwerp);
      return { recht: r.recht, tekst: r.voorlopig ? TEKST.voorlopig : TEKST[r.recht] };
    },

    /** Vlak voor een download. Is een bewaarde code verlopen, dan kijkt hij die eerst nog een keer na. */
    async magDownloaden(/** @type {Wat} */ wat, /** @type {Ontwerp} */ ontwerp = {}) {
      const eerst = oordeel(wat, ontwerp);
      if (eerst.mag || eerst.reden !== 'nakijken') return eerst;
      await verversen();
      return oordeel(wat, ontwerp);
    },

    /**
     * De klant plakt een code en drukt op Unlock.
     * @returns {Promise<Uitslag>}
     */
    async invullen(/** @type {string} */ invoer, /** @type {Ontwerp | undefined} */ ontwerp) {
      const nee = (/** @type {string} */ reden, /** @type {string} */ tekst) => ({ goed: false, reden, recht: recht(ontwerp).recht, tekst });
      if (!String(invoer ?? '').trim()) return nee('leeg', TEKST.leeg);
      const code = leesCode(invoer);
      if (!code) return nee('vorm', TEKST.vorm);
      const a = await kijkNa(code);
      if (a.uit === 'weg') {
        const { codes, noodOp } = geheugen.lees(), al = codes.find((c) => c.code === code);
        if (al && geldig(al)) return { goed: true, reden: 'bewaard', recht: recht(ontwerp).recht, tekst: al.soort ? TEKST[al.soort] : TEKST.voorlopig };
        if (al || noodOp || !inst.noodUren) return nee('weg', TEKST.onbereikbaar);
        onthoud(code, { code, soort: null, gezien: nu() }, true);
        return { goed: true, reden: 'voorlopig', recht: recht(ontwerp).recht, tekst: TEKST.voorlopig };
      }
      if (a.uit !== 'goed') { onthoud(code, null); return a.uit === 'gestopt' ? nee('gestopt', TEKST.gestopt) : nee('onbekend', TEKST.onbekend); }
      if (a.soort === 'design' && !a.ontwerp) return nee('zonder-ontwerp', TEKST.zonderOntwerp);
      const staart = onthoud(code, { code, soort: a.soort, ontwerp: a.ontwerp, gezien: nu() }, false) ? '' : TEKST.nietOnthouden;
      if (a.soort === 'design' && !(ontwerp && kaal(a.ontwerp) === kaal(codeVan(ontwerp)))) {
        return { goed: true, reden: 'ander-ontwerp', recht: recht(ontwerp).recht, tekst: TEKST.anderOntwerp(String(a.ontwerp).slice(0, 40)) + staart };
      }
      const dank = { personal: TEKST.goedPersonal, seller: TEKST.goedSeller, design: TEKST.goedDesign };
      return { goed: true, reden: 'goed', recht: recht(ontwerp).recht, tekst: dank[/** @type {Soort} */ (a.soort)] + staart };
    },

    koopLink,

    /** Knop "Remove my code from this device", voor een geleende computer. */
    vergeten() { geheugen.schrijf({ codes: [], noodOp: geheugen.lees().noodOp }); },
  };
}
