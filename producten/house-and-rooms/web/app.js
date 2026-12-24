// Het beheerscherm. De geheime sleutel staat achter het hekje in de link en gaat dus niet mee in serverlogboeken van anderen.
const app = document.getElementById('app');
const PLATFORMS = { airbnb: 'Airbnb', booking: 'Booking.com', vrbo: 'Vrbo', other: 'Other' };
const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids.filter((k) => k != null)); return n; };
const newId = () => crypto.randomUUID().slice(0, 13);
const key = () => location.hash.slice(1);
const ago = (t) => { if (!t) return 'never'; const m = Math.round((Date.now() - t) / 60000); return m < 1 ? 'just now' : m < 90 ? `${m} min ago` : `${Math.round(m / 60)} hours ago`; };

const nightsOf = (r) => { const out = []; for (let d = r.start; d < r.end; d = new Date(Date.parse(d) + 864e5).toISOString().slice(0, 10)) out.push(d); return out; };

async function api(path, method = 'GET', data) {
  const r = await fetch('/api/houses' + path, { method, headers: { 'content-type': 'application/json' }, body: data && JSON.stringify(data) });
  const out = await r.json();
  if (!r.ok) throw new Error(out.error || 'Something went wrong.');
  return out;
}
const problem = el('p', { className: 'problem', hidden: true });
problem.setAttribute('role', 'alert');
async function run(button, fn) {
  button.disabled = true;
  problem.hidden = true;
  try { await fn(); } catch (e) { problem.textContent = e.message; problem.hidden = false; button.after(problem); } finally { button.disabled = false; }
}

const starter = () => {
  const spaces = ['Room 1', 'Room 2'].map((name) => ({ id: newId(), name }));
  return { name: 'My house', tz: Intl.DateTimeFormat().resolvedOptions().timeZone, spaces, channels: [], listings: [{ id: newId(), name: 'Whole house', spaces: spaces.map((s) => s.id) }, ...spaces.map((s) => ({ id: newId(), name: s.name, spaces: [s.id] }))] };
};

function setup(draft) {
  const field = (label, value, set) => { const i = el('input', { value, maxLength: 80, ariaLabel: label }); i.addEventListener('input', () => set(i.value)); return i; };
  const remove = (what, fn) => { const b = el('button', { type: 'button', className: 'plain', textContent: 'Remove', ariaLabel: `Remove ${what}` }); b.onclick = () => { fn(); setup(draft); }; return b; };
  const add = (textContent, fn) => { const b = el('button', { type: 'button', className: 'add', textContent }); b.onclick = () => { fn(); setup(draft); }; return b; };

  const zones = [...new Set([draft.tz, ...Intl.supportedValuesOf('timeZone')])];
  const zone = el('select', {}, ...zones.map((z) => el('option', { value: z, textContent: z.replaceAll('_', ' '), selected: z === draft.tz })));
  zone.onchange = () => { draft.tz = zone.value; };
  const place = el('section', {}, el('h2', { textContent: 'Your house' }), el('div', { className: 'line' }, field('Name of the house', draft.name, (v) => { draft.name = v; }), el('label', {}, 'Time zone of the house ', zone)));
  const rooms = el('section', {}, el('h2', { textContent: '1. Your rooms' }), ...draft.spaces.map((s) => el('div', { className: 'line' }, field('Room name', s.name, (v) => { s.name = v; }), draft.spaces.length > 1 ? remove(s.name, () => {
    draft.spaces = draft.spaces.filter((x) => x !== s);
    draft.listings.forEach((l) => { l.spaces = l.spaces.filter((x) => x !== s.id); });
  }) : null)), add('Add a room', () => { const s = { id: newId(), name: `Room ${draft.spaces.length + 1}` }; draft.spaces.push(s); }));

  const listings = el('section', {}, el('h2', { textContent: '2. What do you rent out?' }), el('p', { textContent: 'One block for each listing. Tick the rooms the guest gets.' }), ...draft.listings.map((l) => el('fieldset', {},
    el('legend', { textContent: l.name || 'Listing' }),
    el('div', { className: 'line' }, field('Listing name', l.name, (v) => { l.name = v; }), draft.listings.length > 1 ? remove(l.name, () => { draft.listings = draft.listings.filter((x) => x !== l); draft.channels = draft.channels.filter((c) => c.listingId !== l.id); }) : null),
    el('div', { className: 'ticks' }, ...draft.spaces.map((s) => { const i = el('input', { type: 'checkbox', checked: l.spaces.includes(s.id) }); i.onchange = () => { l.spaces = i.checked ? [...l.spaces, s.id] : l.spaces.filter((x) => x !== s.id); }; return el('label', {}, i, s.name); })),
    ...draft.channels.filter((c) => c.listingId === l.id).map((c) => {
      const pick = el('select', { ariaLabel: `Platform for ${l.name}` }, ...Object.entries(PLATFORMS).map(([value, textContent]) => el('option', { value, textContent, selected: value === c.platform })));
      pick.onchange = () => { c.platform = pick.value; };
      const link = el('input', { type: 'url', value: c.importUrl, placeholder: 'https://… .ics', ariaLabel: `Calendar link of ${l.name}` });
      link.oninput = () => { c.importUrl = link.value.trim(); };
      return el('div', { className: 'line' }, pick, link, remove('calendar link', () => { draft.channels = draft.channels.filter((x) => x !== c); }));
    }),
    add('Add a calendar link', () => draft.channels.push({ id: newId(), listingId: l.id, platform: 'airbnb', importUrl: '' })),
  )), add('Add a listing', () => draft.listings.push({ id: newId(), name: 'New listing', spaces: [] })));

  const save = el('button', { type: 'button', className: 'main', textContent: 'Save and check the calendars' });
  save.onclick = () => run(save, async () => {
    if (key()) show(await api('/' + key(), 'PUT', draft));
    else { const made = await api('', 'POST', draft); history.replaceState(null, '', '#' + made.key); show(await api('/' + made.key)); }
  });
  app.replaceChildren(el('h1', { textContent: 'Set up your house' }), el('p', { textContent: 'Do your platforms already share calendars with each other? Remove those links first, otherwise one booking can look like two.' }), place, rooms, listings, el('section', {}, save));
}

function show(h) {
  const k = '/' + key();
  const redo = (b, path, data) => run(b, async () => show(await api(k + path, 'POST', data)));
  const nameOf = (id) => h.listings.find((l) => l.id === id)?.name;
  const button = (textContent, fn, className = 'add') => { const b = el('button', { type: 'button', textContent, className }); b.onclick = () => fn(b); return b; };

  const warnings = el('section', { className: 'warnings' }, ...h.alerts.filter((a) => !['conflict', 'ask'].includes(a.type)).map((a) => el('p', { className: a.level, textContent: a.text })), ...h.conflicts.map((c) => {
    const side = (x) => x.channelId ? button(`${nameOf(x.listingId)} on ${PLATFORMS[x.source]} is gone`, (b) => redo(b, '/mark', { channelId: x.channelId, nights: nightsOf(c), as: 'gone' })) : null;
    return el('div', { className: 'red' }, el('p', { textContent: `${c.certain ? 'Double booking' : 'Possible double booking'}: ${nameOf(c.a.listingId)} and ${nameOf(c.b.listingId)}, ${c.start} to ${c.end}. Check both platforms. Cancelled one already? Tell us which one is gone.` }), side(c.a), side(c.b));
  }));
  const where = (id) => { const c = h.channels.find((x) => x.id === id); return `${nameOf(c.listingId)} on ${PLATFORMS[c.platform]}`; };
  if (h.ask.length) warnings.append(el('div', { className: 'orange' }, el('p', { textContent: 'These nights were already closed when you connected the calendar. Is a guest staying, or did you close them by hand? Until you answer, everything that clashes stays closed, and we cannot check these nights for double bookings.' }), ...h.ask.map((r) => el('div', { className: 'line' }, el('span', { textContent: `${where(r.channelId)}, ${r.start} to ${r.end}` }), button('A guest', (b) => redo(b, '/mark', { channelId: r.channelId, nights: nightsOf(r), as: 'guest' })), button('Closed by hand', (b) => redo(b, '/mark', { channelId: r.channelId, nights: nightsOf(r), as: 'closed' }))))));
  if (h.gone.length) warnings.append(el('div', { className: 'note' }, el('p', { textContent: 'You told us these guests are gone:' }), ...h.gone.map((r) => el('div', { className: 'line' }, el('span', { textContent: `${where(r.channelId)}, ${r.start} to ${r.end}` }), button('Undo, there is a guest', (b) => redo(b, '/mark', { channelId: r.channelId, nights: nightsOf(r), as: 'guest' }))))));
  if (!h.alerts.length) warnings.prepend(el('p', { className: 'green', textContent: 'No warnings. Every calendar was read and collected.' }));

  const word = { free: 'open', booked: 'booked', blocked: 'closed', conflict: 'double booking' };
  const table = el('table', {}, el('thead', {}, el('tr', {}, el('td'), ...h.grid.nights.map((n) => el('th', { scope: 'col', textContent: `${Number(n.slice(8))}/${Number(n.slice(5, 7))}` })))), el('tbody', {}, ...h.grid.rows.map((r) => el('tr', {}, el('th', { scope: 'row', textContent: r.name }), ...r.cells.map((c, i) => {
    const td = el('td', { className: c.s, title: `${h.grid.nights[i]}: ${word[c.s]}${c.by ? ` (${PLATFORMS[c.by] || c.by})` : ''}` });
    td.append(el('span', { textContent: word[c.s] }));
    return td;
  })))));
  const scroll = el('div', { className: 'scroll', tabIndex: 0, ariaLabel: 'Next 42 nights' }, table);
  scroll.setAttribute('role', 'region');

  const links = el('section', {}, el('h2', { textContent: 'Put these links back' }), el('p', { textContent: 'Add each link as an imported calendar on the platform and listing it is meant for. A link in the wrong place breaks the calculation.' }), ...h.channels.map((c) => {
    const copy = button('Copy', async (b) => { await navigator.clipboard.writeText(c.feedUrl); b.textContent = 'Copied'; });
    return el('div', { className: 'link' }, el('b', { textContent: `${nameOf(c.listingId)}, for ${PLATFORMS[c.platform]}` }), el('code', { textContent: c.feedUrl }), copy, el('small', { textContent: `We read ${PLATFORMS[c.platform]}: ${ago(c.lastOk)}. ${PLATFORMS[c.platform]} collected ours: ${ago(c.lastFetch)}.` }));
  }));

  const who = el('select', { ariaLabel: 'Listing' }, ...h.listings.map((l) => el('option', { value: l.id, textContent: l.name })));
  const from = el('input', { type: 'date', ariaLabel: 'First night' });
  const to = el('input', { type: 'date', ariaLabel: 'Day of departure' });
  const block = el('section', {}, el('h2', { textContent: 'Close dates yourself' }), el('p', { textContent: 'For your own stay, or a guest who booked with you directly.' }), el('div', { className: 'line' }, who, from, to, button('Close', (b) => redo(b, '/manual', { listingId: who.value, start: from.value, end: to.value }))), ...h.manual.map((m) => el('div', { className: 'line' }, el('span', { textContent: `${nameOf(m.listingId)}, ${m.start} to ${m.end}` }), button('Open again', (b) => redo(b, '/manual', { remove: m.id })))));

  app.replaceChildren(el('h1', { textContent: h.name }), el('p', { textContent: 'Keep the address of this page. Anyone who has it can manage this house.' }), warnings, el('section', {}, el('h2', { textContent: 'The next 42 nights' }), scroll, el('p', { className: 'legend' }, el('i', { className: 'booked' }), 'Booked here ', el('i', { className: 'blocked' }), 'Closed because of another listing ', el('i', { className: 'conflict' }), 'Double booking')), links, block, el('section', { className: 'line' }, button('Check now', (b) => redo(b, '/refresh', {}), 'main'), button('Change setup', () => setup({ ...h, channels: h.channels.map(({ id, listingId, platform, importUrl }) => ({ id, listingId, platform, importUrl })) }))));
}

async function start() {
  if (!key()) return setup(starter());
  try { show(await api('/' + key())); } catch (e) { app.replaceChildren(el('h1', { textContent: 'We cannot open this house' }), el('p', { textContent: e.message }), el('a', { href: '/', textContent: 'Set up a new house' })); }
}
addEventListener('hashchange', start);
start();
