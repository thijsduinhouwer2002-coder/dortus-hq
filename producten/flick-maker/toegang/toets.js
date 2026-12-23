// node toets.js        alles met een nagemaakte Gumroad, geen net nodig
// node toets.js --echt ook een vraag aan de echte Gumroad, met een verzonnen code. Koopt niets.
import assert from 'node:assert/strict';
import { maakToegang, leesCode, ontwerpCode } from './toegang.js';
import { INSTELLINGEN } from './instellingen.js';
import { TEKST, LICENTIE } from './teksten.js';
import { maakGumroad, json } from './namaak-gumroad.js';

const UUR = 3600e3, DAG = 24 * UUR;
const P = 'AAAAAAAA-11111111-22222222-33333333', S = 'BBBBBBBB-11111111-22222222-33333333', D = 'CCCCCCCC-11111111-22222222-33333333', X = 'DDDDDDDD-11111111-22222222-33333333';
const EMMA = { shape: 'rose', text: 'Emma', second: '14 Feb', size: 'medium', fit: 'normal' }, KAAL = { shape: 'rose', text: '', second: '' };
const inst = (extra = {}) => ({
  ...INSTELLINGEN, aan: true, wachtMs: 40,
  producten: {
    personal: { id: 'p-id', link: 'https://winkel.example/l/personal', prijs: '[prijs]' },
    seller: { id: 's-id', link: 'https://winkel.example/l/seller', prijs: '[prijs]' },
    design: { id: 'd-id', link: 'https://winkel.example/l/design', prijs: '[prijs]' },
  }, ...extra,
});
const maakKast = () => { const m = new Map(); return { getItem: (k) => m.get(k) ?? null, setItem: (k, v) => void m.set(k, v) }; };
/** Een verse browser. `open()` is de pagina opnieuw openen op hetzelfde apparaat. */
function opzet(extra) {
  const g = maakGumroad(), kast = maakKast(), klok = { nu: Date.UTC(2027, 0, 18) };
  const open = () => maakToegang(inst(extra), { vraag: g.fetch, kast, nu: () => klok.nu });
  return { g, kast, klok, open, t: open(), bewaard: () => kast.getItem(INSTELLINGEN.bewaarnaam) ?? '' };
}
const WEG = () => { throw new TypeError('Failed to fetch'); };
const mag = async (t, o = EMMA, wat = 'ontwerp') => (await t.magDownloaden(wat, o)).mag;

const toetsen = {
  'zonder code: passtuk en proefroos vrij, de rest niet': async () => {
    const { t, g } = opzet();
    assert.ok(await mag(t, EMMA, 'passtuk')); assert.ok(await mag(t, KAAL)); assert.ok(await mag(t, { ...KAAL, text: ' hello ' }));
    for (const o of [EMMA, { ...KAAL, second: 'x' }, { ...KAAL, shape: 'wand' }, {}]) assert.equal(await mag(t, o), false);
    const a = await t.magDownloaden('ontwerp', EMMA);
    assert.equal(a.reden, 'betaald'); assert.deepEqual(a.knoppen.map((k) => k.soort), ['design', 'personal', 'seller']);
    assert.equal(g.vragen.length, 0, 'zonder code hoeft Gumroad niets te weten');
  },
  'persoonlijke code: alle ontwerpen, geen lijst namen; code blijft bewaard': async () => {
    const { t, g, open } = opzet(); g.verkoop('p-id', P);
    const u = await t.invullen(P, EMMA);
    assert.deepEqual([u.goed, u.recht, u.tekst], [true, 'personal', TEKST.goedPersonal]);
    const later = open(); assert.ok(await mag(later));
    const lijst = await later.magDownloaden('lijst', EMMA);
    assert.deepEqual([lijst.mag, lijst.reden, lijst.knoppen.map((k) => k.soort)], [false, 'verkooprecht', ['seller']]);
    assert.equal((await later.magDownloaden('ontwerp', EMMA)).licentie, LICENTIE.personal);
  },
  'verkoopcode: ook de lijst; verkoop gaat voor persoonlijk': async () => {
    const { t, g } = opzet(); g.verkoop('p-id', P); g.verkoop('s-id', S);
    await t.invullen(S); await t.invullen(P);
    assert.equal(t.stand().recht, 'seller'); assert.ok(await mag(t, EMMA, 'lijst'));
    assert.equal((await t.magDownloaden('ontwerp', KAAL)).licentie, LICENTIE.seller, 'ook de proefroos mag dan verkocht worden');
  },
  'los ontwerp: alleen dat ontwerp, wel met andere maat of speling': async () => {
    const { t, g, open } = opzet();
    const veld = new URL(t.koopLink('design', EMMA)).searchParams.get('Design code');
    g.verkoop('d-id', D, { custom_fields: [`Design code: ${veld}`] });
    assert.equal((await t.invullen(D, EMMA)).tekst, TEKST.goedDesign);
    const l = open();
    assert.ok(await mag(l, { ...EMMA, size: 'large', fit: 'loose', gap: 0.5 })); assert.ok(await mag(l, { ...EMMA, text: ' EMMA ' }));
    assert.equal(await mag(l, { ...EMMA, text: 'Noor' }), false); assert.equal(await mag(l, { ...EMMA, shape: 'wand' }), false); assert.equal(await mag(l, EMMA, 'lijst'), false);
  },
  'los ontwerp: ander ontwerp op het scherm, leeg veld, meer codes in een veld': async () => {
    const { t, g } = opzet(), c = (o) => ontwerpCode(o, INSTELLINGEN.ontwerpKeuzes), NOOR = { ...EMMA, text: 'Noor' };
    g.verkoop('d-id', D, { custom_fields: [`Design code: ${c(EMMA)}`] });
    const u = await t.invullen(D, NOOR);
    assert.equal(u.reden, 'ander-ontwerp'); assert.ok(u.tekst.includes(c(EMMA))); assert.ok(await mag(t, EMMA)); assert.equal(await mag(t, NOOR), false);
    g.verkoop('d-id', X); assert.equal((await t.invullen(X, EMMA)).reden, 'zonder-ontwerp');
    g.verkoop('d-id', S, { custom_fields: { 'design code': `${c(NOOR)} ${c(KAAL)}` } }); await t.invullen(S, NOOR); assert.equal(await mag(t, NOOR), false);
  },
  'verkeerde invoer krijgt uitleg en gaat niet naar Gumroad': async () => {
    const { t, g } = opzet();
    for (const [i, r] of [['', 'leeg'], ['  ', 'leeg'], [undefined, 'leeg'], ['koper@example.com', 'vorm'], ['524459935', 'vorm'], [P.slice(0, -1), 'vorm'], [`${P}A`, 'vorm']]) assert.equal((await t.invullen(i)).reden, r, String(i));
    assert.equal(g.vragen.length, 0);
    assert.equal((await t.invullen(P)).reden, 'onbekend'); assert.equal(t.stand().recht, 'geen');
  },
  'geplakte code mag slordig zijn': () => {
    for (const x of [` ${P.toLowerCase()}\n`, `License key: ${P}`, P.replaceAll('-', ''), P.replaceAll('-', ' - '), P.replaceAll('-', '\u2013'), `"${P}".`]) assert.equal(leesCode(x), P, x);
  },
  'terugbetaald, teruggeboekt, uitgezet: stopt; geschil gewonnen of deel terug: blijft': async () => {
    for (const [extra, goed] of [[{ refunded: true }, false], [{ chargebacked: true, disputed: true }, false], [{ disputed: true }, false], [{ disputed: true, dispute_won: true }, true], [{ partially_refunded: true }, true]]) {
      const { t, g } = opzet(); g.verkoop('p-id', P, extra);
      const u = await t.invullen(P); assert.equal(u.goed, goed, JSON.stringify(extra)); if (!goed) assert.equal(u.tekst, TEKST.gestopt);
    }
    const { t, g } = opzet(); g.verkoop('p-id', P); g.zetUit('p-id', P); assert.equal((await t.invullen(P)).reden, 'gestopt');
  },
  'later terugbetaald: na een dag nagekeken en weg': async () => {
    const { t, g, klok, open } = opzet(); g.verkoop('p-id', P); await t.invullen(P); g.verkoop('p-id', P, { refunded: true });
    const n = g.vragen.length; assert.equal(await open().start(), false); assert.equal(g.vragen.length, n, 'binnen een dag niet opnieuw vragen');
    klok.nu += 25 * UUR; const l = open(); assert.equal(await l.start(), true); assert.equal(await mag(l), false);
  },
  'Gumroad weg: goedgekeurde code werkt 30 dagen door, daarna een nette vraag, en hij herstelt zelf': async () => {
    const { t, g, klok, open } = opzet(); g.verkoop('p-id', P); await t.invullen(P); g.storing = WEG;
    klok.nu += 29 * DAG; let l = open(); assert.equal(await l.start(), false); assert.ok(await mag(l));
    klok.nu += 2 * DAG; l = open(); await l.start(); const a = await l.magDownloaden('ontwerp', EMMA);
    assert.deepEqual([a.mag, a.reden, a.knoppen], [false, 'nakijken', []], 'niet nog eens laten betalen');
    assert.equal((await l.magDownloaden('lijst', EMMA)).reden, 'verkooprecht', 'een persoonlijke code geeft ook straks geen lijst');
    assert.ok(await mag(l, KAAL)); g.storing = null; assert.ok(await mag(l), 'zodra Gumroad er weer is, gaat het vanzelf');
  },
  'elke soort storing telt als weg, nooit als foute code': async () => {
    const traag = (o) => new Promise((ja, nee) => { setTimeout(() => ja(json(404, { success: false })), 300); o.signal?.addEventListener('abort', () => nee(new Error('te traag'))); });
    for (const s of [WEG, traag, () => json(500, { success: false }), () => json(429, { success: false }), () => new Response('<html>', { status: 404 }), () => new Response('<html>'), () => json(200, null)]) {
      const { t, g } = opzet({ noodUren: 0 }); g.verkoop('p-id', P); g.storing = s; const u = await t.invullen(P); assert.equal(u.reden, 'weg', String(s)); assert.equal(u.tekst, TEKST.onbereikbaar);
    }
  },
  'nieuwe koper terwijl Gumroad weg is: een keer 24 uur open, daarna eerst nakijken': async () => {
    const { t, g, klok, open } = opzet(); g.storing = WEG;
    const u = await t.invullen(P); assert.deepEqual([u.goed, u.reden], [true, 'voorlopig']); assert.ok(await mag(t)); assert.equal(await mag(t, EMMA, 'lijst'), false);
    assert.equal((await t.invullen(X)).reden, 'weg', 'geen tweede keer met een andere code'); t.vergeten(); assert.equal((await t.invullen(X)).reden, 'weg', 'ook niet na vergeten');
    const b = opzet(); b.g.storing = WEG; await b.t.invullen(P); b.klok.nu += 25 * UUR; assert.equal((await b.t.magDownloaden('ontwerp', EMMA)).reden, 'nakijken');
    b.g.storing = null; assert.equal((await b.t.magDownloaden('ontwerp', EMMA)).reden, 'betaald', 'code bleek niet te bestaan');
    const c = opzet(); c.g.storing = WEG; await c.t.invullen(S); c.g.storing = null; c.g.verkoop('s-id', S); assert.equal(await c.open().start(), true); assert.equal(c.open().stand().recht, 'seller');
  },
  'naar Gumroad gaat alleen product en code; op het apparaat geen naam of mailadres': async () => {
    const { t, g, bewaard } = opzet(); g.verkoop('p-id', P, { full_name: 'Verzonnen Koper' }); await t.invullen(P, EMMA);
    for (const { url, opties, q } of g.vragen) {
      assert.equal(url, 'https://api.gumroad.com/v2/licenses/verify'); assert.deepEqual(Object.keys(q).sort(), ['increment_uses_count', 'license_key', 'product_id']);
      assert.equal(q.increment_uses_count, 'false'); assert.equal(opties.headers, undefined, 'eigen headers zouden de browser een extra toestemming laten vragen');
    }
    assert.ok(!/example\.com|Verzonnen|Emma/.test(bewaard()), bewaard());
  },
  'geheugen dicht of kapot: programma blijft werken': async () => {
    const g = maakGumroad(); g.verkoop('p-id', P); const dicht = { getItem() { throw 1; }, setItem() { throw 1; } };
    for (const kast of [undefined, dicht]) { const t = maakToegang(inst(), { vraag: g.fetch, kast }); const u = await t.invullen(P); assert.ok(u.tekst.endsWith(TEKST.nietOnthouden)); assert.ok(await mag(t)); }
    for (const rommel of ['{', '[]', '{"codes":[{"code":5}]}', '{"codes":7}']) { const k = maakKast(); k.setItem(INSTELLINGEN.bewaarnaam, rommel); assert.equal(await mag(maakToegang(inst(), { vraag: g.fetch, kast: k })), false); }
  },
  'vergeten tijdens het nakijken zet de code niet terug': async () => {
    const { t, g, klok } = opzet(); g.verkoop('p-id', P); await t.invullen(P); klok.nu += 2 * DAG; const b = t.start(); t.vergeten(); await b; assert.equal(t.stand().recht, 'geen');
  },
  'links: eigen utm, ontwerp in de link, geen knop zonder product': async () => {
    const { t } = opzet(); const l = t.koopLink('design', EMMA);
    assert.ok(l.includes('utm_source=')); assert.ok(l.includes('&Design%20code=ROSE-')); assert.ok(!l.includes('Emma'));
    const zonder = inst(); zonder.producten = { ...zonder.producten, design: { id: '', link: '', prijs: '' } };
    assert.deepEqual((await maakToegang(zonder, { vraag: WEG, kast: maakKast() }).magDownloaden('ontwerp', EMMA)).knoppen.map((k) => k.soort), ['personal', 'seller']);
  },
  'ontwerpcode: vaste waarde, en geen dubbele in 100.000 namen': () => {
    const k = INSTELLINGEN.ontwerpKeuzes, set = new Set(); for (let i = 0; i < 1e5; i++) set.add(ontwerpCode({ shape: 'rose', text: `naam${i}` }, k)); assert.equal(set.size, 1e5);
    assert.match(ontwerpCode(EMMA, k), /^ROSE-[0-9A-Z]{5}-[0-9A-Z]{6}$/);
    // Verandert deze, dan werken ontwerpen die al verkocht zijn niet meer. Nooit aanpassen na de eerste verkoop.
    assert.equal(ontwerpCode(EMMA, ['shape', 'text', 'second']), 'ROSE-335D7-K1KJ3R');
    assert.notEqual(ontwerpCode({ shape: 'rose', text: 'a', second: 'b' }, k), ontwerpCode({ shape: 'rose', text: 'ab', second: '' }, k));
  },
  'uit = alles open; aan zonder product-ID = meteen een fout': async () => {
    const t = maakToegang(inst({ aan: false }), { vraag: WEG, kast: maakKast() }); assert.ok(await mag(t, EMMA, 'lijst'));
    const leeg = { id: '', link: '', prijs: '' };
    assert.throws(() => maakToegang(inst({ producten: { personal: leeg, seller: leeg, design: leeg } }), { kast: maakKast() }), /plakblad/);
    maakToegang(INSTELLINGEN, { kast: maakKast() }); // de echte instellingen kloppen, uit of aan
  },
  'teksten: geen lange streepjes, geen beloftes': () => {
    const alles = JSON.stringify([TEKST, LICENTIE, TEKST.anderOntwerp('X')]);
    assert.ok(!/[\u2013\u2014]|guarantee|tested|\bAI\b|Etsy/i.test(alles));
  },
};

if (process.argv.includes('--echt')) toetsen['echte Gumroad: verzonnen code is netjes onbekend, en de browser mag vragen'] = async () => {
  /** @type {Response | undefined} */ let r;
  const i = inst({ wachtMs: 8000 }); i.producten = { ...i.producten, design: { id: '', link: '', prijs: '' } }; i.producten.personal = { ...i.producten.personal, id: 'dC6UzZYlut4xUr394TB1PQ==' }; // Split Pro, staat al openbaar op de site
  const t = maakToegang(i, { kast: maakKast(), vraag: async (u, o) => (r = await fetch(u, { ...o, headers: { Origin: 'https://dortus.com' } })) });
  assert.equal((await t.invullen('00000000-00000000-00000000-00000000')).reden, 'onbekend'); assert.equal(r?.headers.get('access-control-allow-origin'), '*');
};

let fout = 0;
for (const [naam, f] of Object.entries(toetsen)) {
  try { await f(); console.log('goed ', naam); } catch (e) { fout++; console.log('FOUT ', naam, '\n     ', e.message); }
}
console.log(`${Object.keys(toetsen).length - fout} van ${Object.keys(toetsen).length} goed`);
process.exit(fout ? 1 : 0);
