// De proef op de pagina: de echte rekenkern met nagebootste platforms, helemaal in de browser.
import * as E from '../engine.mjs';
import * as S from '../sim.mjs';
import { addDays } from '../ics.mjs';

const PLATFORMS = { airbnb: 'Airbnb', booking: 'Booking.com' };
const LISTINGS = [
  { id: 'house', name: 'Whole house', spaces: ['1', '2', '3'] },
  { id: 'r1', name: 'Room 1', spaces: ['1'] },
  { id: 'r2', name: 'Room 2', spaces: ['2'] },
  { id: 'r3', name: 'Room 3', spaces: ['3'] },
];
const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };

export function mount(root) {
  let state; let sims; let now; let waiting; let first;
  const nights = () => Array.from({ length: 7 }, (_, i) => addDays(first, i));
  const status = el('p', { className: 'hd-status' });
  status.setAttribute('role', 'status');
  const table = el('table', { className: 'hd-grid' });
  const wait = el('button', { type: 'button', className: 'hd-btn hd-main', textContent: 'Let a few hours pass' });
  const again = el('button', { type: 'button', className: 'hd-btn', textContent: 'Start again' });

  function reset() {
    now = Date.now();
    first = addDays(new Date(now).toISOString().slice(0, 10), 7);
    const channels = LISTINGS.flatMap((l) => Object.keys(PLATFORMS).map((platform) => ({ id: `${l.id}-${platform}`, listingId: l.id, platform })));
    state = E.createState({ tz: 'UTC', emptyWait: 0, spaces: ['1', '2', '3'].map((id) => ({ id, name: 'Room ' + id })), listings: LISTINGS, channels });
    sims = Object.fromEntries(channels.map((c) => [c.id, S.createPlatform(c.platform)]));
    waiting = false;
    sync();
    S.book(sims['r1-booking'], nights()[1], nights()[2]);
    sync();
    status.textContent = 'Room 1 is booked on Booking.com. So the whole house is closed that night, and rooms 2 and 3 stay open. Now you: click any open night to book it.';
    draw();
  }
  const read = (id) => E.applyImport(state, id, S.exportIcs(sims[id]), now);
  function sync() {
    for (let round = 0; round < 3; round++) {
      now += 60000; // de klok loopt hier langzaam, anders zijn de nachten op het scherm na wat klikken voorbij
      Object.keys(sims).forEach(read);
      for (const id of Object.keys(sims)) { read(id); S.pull(sims[id], E.serveFeed(state, id, now)); }
    }
  }
  const label = (id) => { const [l, p] = id.split('-'); return `${LISTINGS.find((x) => x.id === l).name} on ${PLATFORMS[p]}`; };
  const pretty = (d) => new Date(d + 'T00:00:00Z').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' });

  function cell(id, n) {
    const p = sims[id];
    const mine = p.bookings.find((b) => b.start === n);
    const clash = E.conflicts(state, now).some((c) => c.start <= n && n < c.end && [c.a.channelId, c.b.channelId].includes(id));
    const s = mine ? (clash ? 'clash' : 'booked') : S.platformBusy(p).has(n) ? 'closed' : 'open';
    const b = el('button', { type: 'button', className: 'hd-cell is-' + s });
    b.dataset.id = id; b.dataset.n = n;
    b.append(el('span', { textContent: { booked: 'Booked', clash: 'Double', closed: 'Closed', open: '' }[s] }));
    b.setAttribute('aria-label', `${label(id)}, ${pretty(n)}: ${{ booked: 'booked, click to cancel', clash: 'double booking, click to cancel', closed: 'closed', open: 'open, click to book' }[s]}`);
    if (s === 'closed') b.setAttribute('aria-disabled', 'true');
    return el('td', {}, b);
  }
  function draw() {
    const active = document.activeElement?.closest?.('.hd-cell')?.dataset;
    const days = nights();
    const corner = el('td', {});
    const head = el('tr', {}, corner, ...days.map((d) => { const [w, num] = pretty(d).replace(',', '').split(' '); const th = el('th', { scope: 'col' }, el('span', { textContent: w }), el('b', { textContent: num })); return th; }));
    const rows = LISTINGS.flatMap((l) => Object.keys(PLATFORMS).map((p, i) => {
      const th = el('th', { scope: 'row' }, el('b', { textContent: l.name }), el('span', { textContent: PLATFORMS[p] }));
      return el('tr', { className: i ? '' : 'hd-first' }, th, ...days.map((n) => cell(`${l.id}-${p}`, n)));
    }));
    table.replaceChildren(el('thead', {}, head), el('tbody', {}, ...rows));
    wait.disabled = !waiting;
    if (active) table.querySelector(`[data-id="${active.id}"][data-n="${active.n}"]`)?.focus();
  }
  table.addEventListener('click', (e) => {
    const b = e.target.closest('.hd-cell');
    if (!b) return;
    const { id, n } = b.dataset;
    const p = sims[id];
    const mine = p.bookings.find((x) => x.start === n);
    if (mine) { S.cancel(p, mine.id); waiting = true; status.textContent = `The guest cancelled ${label(id)}, ${pretty(n)}. The other platforms do not know yet.`; }
    else if (S.book(p, n, addDays(n, 1))) { waiting = true; status.textContent = `Booked: ${label(id)}, ${pretty(n)}. The other platforms do not know yet. You can still book the same night elsewhere, just like in real life.`; }
    else { status.textContent = `${label(id)} is closed on ${pretty(n)}, so a guest cannot book it.`; return; }
    draw();
  });
  wait.addEventListener('click', () => {
    sync();
    // Een opgeloste dubbele boeking: in de demo weten we zelf welke gast weg is, in het echt klikt de verhuurder dat aan.
    for (let i = 0; i < 3; i++) {
      for (const c of E.conflicts(state, now)) for (let n = c.start; n < c.end; n = addDays(n, 1)) for (const x of [c.a, c.b]) {
        if (!sims[x.channelId].bookings.some((b) => b.start === n)) E.mark(state, x.channelId, [n], 'gone', now);
      }
      sync();
    }
    waiting = false;
    const c = E.conflicts(state, now);
    status.textContent = c.length
      ? `Warning: double booking on ${pretty(c[0].start)}, ${label(c[0].a.channelId)} and ${label(c[0].b.channelId)}. Both guests booked before the platforms had picked up the change. Cancel one of them.`
      : Object.values(sims).some((p) => p.bookings.length) ? 'Every platform has picked up the change. Only what really clashes is closed.' : 'Everything is open again.';
    draw();
    wait.disabled = true;
    again.focus({ preventScroll: true });
  });
  again.addEventListener('click', reset);
  root.replaceChildren(status, table, el('div', { className: 'hd-actions' }, wait, again), el('p', { className: 'hd-note', textContent: 'Simulated platforms, real calculation. Real platforms check calendar links by themselves every few hours. After you cancel one of two clashing bookings, the demo clears the other calendar for you. In the real tool you tick which guest is gone.' }));
  reset();
}
const root = document.getElementById('hr-demo');
if (root) mount(root);
