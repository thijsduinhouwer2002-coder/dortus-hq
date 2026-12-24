// Controleert wat er uit de browser komt. Alles wat niet klopt wordt geweigerd met een uitleg.
export class InputError extends Error { constructor(m) { super(m); this.name = 'InputError'; } }
const need = (ok, msg) => { if (!ok) throw new InputError(msg); };
const text = (v, what) => { need(typeof v === 'string' && v.trim() && v.length <= 80, `${what} needs a name of at most 80 characters.`); return v.trim(); };
const id = (v) => { need(typeof v === 'string' && /^[A-Za-z0-9_-]{1,40}$/.test(v), 'Unknown id.'); return v; };
const PLATFORMS = ['airbnb', 'booking', 'vrbo', 'other'];

function unique(list, what) { need(new Set(list.map((x) => x.id)).size === list.length, `Two ${what} have the same id.`); return list; }

export function cleanSetup(input, old, checkUrl, newToken) {
  need(input && typeof input === 'object', 'Unreadable data.');
  for (const k of ['spaces', 'listings', 'channels']) need(Array.isArray(input[k]) && input[k].length <= 40, `Too many or no ${k}.`);
  const tz = input.tz || 'Europe/Amsterdam';
  try { new Intl.DateTimeFormat('en', { timeZone: tz }); } catch { throw new InputError('Unknown time zone.'); }
  const spaces = unique(input.spaces.map((s) => ({ id: id(s?.id), name: text(s.name, 'Every room') })), 'rooms');
  const listings = unique(input.listings.map((l) => {
    const name = text(l?.name, 'Every listing');
    const own = [...new Set(Array.isArray(l.spaces) ? l.spaces : [])];
    need(own.length && own.every((s) => spaces.some((x) => x.id === s)), `Tick at least one room for "${name}".`);
    return { id: id(l.id), name, spaces: own };
  }), 'listings');
  const channels = unique(input.channels.map((c) => {
    need(listings.some((l) => l.id === c?.listingId), 'A calendar link belongs to no listing.');
    need(PLATFORMS.includes(c.platform), 'Unknown platform.');
    let importUrl;
    try { importUrl = checkUrl(String(c.importUrl || '')).href; } catch (e) { throw new InputError(e.message); }
    const was = old?.channels.find((o) => o.id === c.id);
    return { id: id(c.id), listingId: c.listingId, platform: c.platform, importUrl, token: was?.token || newToken() };
  }), 'calendar links');
  need(new Set(channels.map((c) => c.importUrl)).size === channels.length, 'The same calendar link is used twice.');
  return { name: text(input.name, 'Your house'), tz, spaces, listings, channels };
}

export function cleanManual(input, state) {
  need(input && state.listings.some((l) => l.id === input.listingId), 'Pick a listing.');
  const day = /^\d{4}-\d{2}-\d{2}$/;
  const real = (d) => day.test(d) && !Number.isNaN(Date.parse(d)) && new Date(d).toISOString().slice(0, 10) === d;
  need(real(input.start) && real(input.end) && input.start < input.end, 'The last day must be after the first day.');
  need(Date.parse(input.end) - Date.parse(input.start) <= 1000 * 86400000, 'This period is too long.');
  need(state.manual.length < 500, 'Too many blocked periods.');
  return { listingId: input.listingId, start: input.start, end: input.end };
}

export function cleanMark(input, state) {
  need(input && state.channels.some((c) => c.id === input.channelId), 'Unknown calendar link.');
  need(['guest', 'closed', 'gone'].includes(input.as), 'Unknown answer.');
  need(Array.isArray(input.nights) && input.nights.length <= 1100 && input.nights.every((n) => /^\d{4}-\d{2}-\d{2}$/.test(n)), 'Unknown nights.');
  return { channelId: input.channelId, nights: input.nights, as: input.as };
}
