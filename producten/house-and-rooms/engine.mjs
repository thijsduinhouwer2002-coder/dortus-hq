// De rekenkern: welke nacht is waar bezet, en wat vertellen we aan welk platform?
//
// Een advertentie (listing) gebruikt een of meer ruimtes. Twee advertenties botsen als ze een ruimte delen.
// "Hele huis" = alle kamers, "Kamer 1" = een kamer. Zo werkt ook "bovenverdieping" of "huis zonder kamer 3".
//
// Het lastige is de echo. Wij zeggen tegen Booking.com "kamer 1 is dicht", en een uur later zegt Booking.com
// tegen ons "kamer 1 is dicht". Tel je dat als boeking, dan gaat de nacht nooit meer open. Daarom onthouden
// we per koppeling welke nachten het platform bij ons heeft OPGEHAALD. Alleen die kunnen een echo zijn.
import { parseIcs, buildIcs, nightsBetween, localDate, addDays } from './ics.mjs';

const HOUR = 3600000;
export const RELEASE_WAIT = 6 * HOUR;    // zo lang mag een platform doen over het weghalen van een echo
export const IMPORT_LATE = 2 * HOUR;     // langer niet kunnen lezen: waarschuwen
export const FETCH_LATE = 24 * HOUR;     // platform haalt onze agenda niet meer op: waarschuwen
export const FRESH = 60000;              // zo vers moet de stand zijn als een platform onze agenda ophaalt
const EMPTY_READS = 3;                   // zo vaak moet een ineens lege agenda leeg blijven

export function createState({ name = 'My house', tz = 'Europe/Amsterdam', spaces = [], listings = [], channels = [] } = {}) {
  return { name, tz, spaces, listings, channels: channels.map(newChannel), manual: [] };
}

export function newChannel(c) {
  return { nights: {}, served: {}, released: {}, unsure: {}, ignored: {}, lastOk: null, lastTry: null, lastErr: null, lastFetch: null, emptyReads: 0, ...c };
}

const channelOf = (state, id) => {
  const c = state.channels.find((x) => x.id === id);
  if (!c) throw new Error('Unknown connection');
  return c;
};
const listingOf = (state, id) => state.listings.find((l) => l.id === id);

export function overlaps(state, aId, bId) {
  if (aId === bId) return true;
  const a = listingOf(state, aId);
  const b = listingOf(state, bId);
  return !!a && !!b && a.spaces.some((s) => b.spaces.includes(s));
}

const isGuest = (platform, summary) => platform === 'airbnb' && /^reserved/i.test(summary);

/** Verwerkt wat een platform nu zegt. Een fout verandert niets aan de bezette nachten. */
export function applyImport(state, channelId, text, now) {
  const ch = channelOf(state, channelId);
  ch.lastTry = now;
  let events;
  try {
    ({ events } = parseIcs(text, state.tz));
  } catch (e) {
    ch.lastErr = e.message;
    return { ok: false, error: e.message };
  }
  const today = localDate(now, state.tz);
  const seen = {};
  for (const ev of events) {
    const guest = isGuest(ch.platform, ev.summary);
    for (const n of nightsBetween(ev.start, ev.end)) if (n >= today) seen[n] = seen[n] || guest;
  }
  const before = Object.keys(ch.nights).filter((n) => n >= today && ch.nights[n].kind === 'own');
  if (!events.length && before.length >= 5 && ch.emptyReads + 1 < EMPTY_READS) {
    ch.emptyReads++;
    ch.lastOk = now;
    ch.lastErr = null;
    return { ok: true, held: true };
  }
  ch.emptyReads = 0;
  const next = {};
  for (const [n, guest] of Object.entries(seen)) {
    const prev = ch.nights[n];
    let kind;
    if (guest) kind = 'own';
    else if (prev) {
      kind = prev.kind;
      // Airbnb noemde dit een gast en nu alleen nog "dicht": de gast is weg, wat overblijft is onze blokkade.
      if (prev.guest && ch.served[n]) kind = 'echo';
      if (kind === 'echo' && ch.released[n] && now - ch.released[n] > RELEASE_WAIT) kind = 'own';
    } else kind = ch.served[n] && !ch.unsure[n] ? 'echo' : 'own';
    next[n] = { kind, guest, since: prev && prev.kind === kind ? prev.since : now };
  }
  ch.nights = next;
  for (const n of Object.keys(ch.released)) if (!next[n]) delete ch.released[n];
  for (const n of Object.keys(ch.ignored)) if (!next[n]) delete ch.ignored[n];
  for (const n of Object.keys(ch.unsure)) if (!next[n]) delete ch.unsure[n]; // gelezen en nog vrij: niets gemist
  ch.lastOk = now;
  ch.lastErr = null;
  return { ok: true };
}

export function importFailed(state, channelId, message, now) {
  const ch = channelOf(state, channelId);
  ch.lastTry = now;
  ch.lastErr = message;
}

/**
 * De verhuurder zegt: dit is geen boeking (meer). Nodig na een dubbele boeking die is opgelost. Een platform
 * dat alles "dicht" noemt laat dan niet zien of er nog een gast is, of alleen onze eigen blokkade.
 * Geldt tot het platform de nacht zelf weer vrijgeeft.
 */
export function notABooking(state, channelId, nights) {
  const ch = channelOf(state, channelId);
  for (const n of nights) if (ch.nights[n]) ch.ignored[n] = 1;
}

/** Alle echte bezettingen, zonder echo's: [{night, listingId, source, channelId}] */
export function claims(state, now) {
  const today = localDate(now, state.tz);
  const out = [];
  for (const ch of state.channels) {
    for (const [night, v] of Object.entries(ch.nights)) {
      if (night >= today && v.kind === 'own' && !ch.ignored[night]) out.push({ night, listingId: ch.listingId, channelId: ch.id, source: ch.platform, guest: v.guest, since: v.since });
    }
  }
  for (const m of state.manual) {
    for (const night of nightsBetween(m.start, m.end)) if (night >= today) out.push({ night, listingId: m.listingId, manualId: m.id, source: 'you', guest: false, since: m.since || 0 });
  }
  return out;
}

/** De nachten die dit platform dicht moet zetten. Zijn eigen boekingen sturen we niet terug. */
export function blockedFor(state, channelId, now) {
  const ch = channelOf(state, channelId);
  const set = new Set();
  for (const c of claims(state, now)) if (c.channelId !== ch.id && overlaps(state, c.listingId, ch.listingId)) set.add(c.night);
  return [...set].sort();
}

/**
 * De agenda die het platform ophaalt. Lees dat platform altijd eerst zelf (applyImport): een gast die in de
 * tussentijd boekte is daarna niet meer te onderscheiden van onze eigen blokkade.
 * `byPlatform` is false als een mens de link in de browser opent. */
export function serveFeed(state, channelId, now, byPlatform = true) {
  const ch = channelOf(state, channelId);
  const nights = blockedFor(state, channelId, now);
  if (byPlatform) {
    const next = Object.fromEntries(nights.map((n) => [n, 1]));
    for (const n of Object.keys(ch.served)) if (!next[n] && ch.nights[n]?.kind === 'echo' && !ch.released[n]) ch.released[n] = now;
    for (const n of nights) {
      const names = ch.platform !== 'airbnb'; // alleen Airbnb zegt erbij of het een gast is
      // Net vrijgegeven, nooit vrij gezien, en nu weer dicht: er kan een gast tussen zijn geglipt. Kies veilig.
      if (names && ch.released[n] && ch.nights[n]?.kind === 'echo') ch.nights[n].kind = 'own';
      // Voor het eerst dicht, maar we konden dit platform zojuist niet lezen: een nieuwe gast is dan niet uit te sluiten.
      if (names && !ch.served[n] && !ch.nights[n] && !(ch.lastOk && now - ch.lastOk <= FRESH)) ch.unsure[n] = 1;
      delete ch.released[n];
    }
    for (const n of Object.keys(ch.unsure)) if (!next[n]) delete ch.unsure[n];
    ch.served = next;
    ch.lastFetch = now;
  }
  return buildIcs(nights, `${listingOf(state, ch.listingId)?.name || ''} (${state.name})`, now);
}

/** Groepeert losse nachten tot reeksen: [{start, end}] met end = dag van vertrek. */
export function ranges(nights) {
  const out = [];
  for (const n of [...new Set(nights)].sort()) {
    const last = out[out.length - 1];
    if (last && last.end === n) last.end = addDays(n, 1);
    else out.push({ start: n, end: addDays(n, 1) });
  }
  return out;
}

/** Nachten waarop twee advertenties met een gedeelde ruimte allebei bezet zijn. */
export function conflicts(state, now) {
  const all = claims(state, now);
  const byNight = {};
  for (const c of all) (byNight[c.night] ||= []).push(c);
  const pairs = {};
  for (const [night, list] of Object.entries(byNight)) {
    for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {
      const [a, b] = [list[i], list[j]];
      if (!overlaps(state, a.listingId, b.listingId)) continue;
      const key = [a.channelId || a.manualId, b.channelId || b.manualId].join('|');
      (pairs[key] ||= { a, b, nights: [], certain: false }).nights.push(night);
      if (a.guest && b.guest) pairs[key].certain = true;
    }
  }
  return Object.values(pairs).flatMap((p) => ranges(p.nights).map((r) => ({ ...r, a: p.a, b: p.b, certain: p.certain })));
}

export function alerts(state, now) {
  const out = [];
  const label = (c) => `${listingOf(state, c.listingId)?.name} (${c.source})`;
  for (const c of conflicts(state, now)) {
    out.push({ level: 'red', type: 'conflict', text: `${c.certain ? 'Double booking' : 'Possible double booking'}, ${c.start} to ${c.end}: ${label(c.a)} and ${label(c.b)}.` });
  }
  for (const ch of state.channels) {
    const who = `${listingOf(state, ch.listingId)?.name} on ${ch.platform}`;
    if (ch.emptyReads) out.push({ level: 'orange', type: 'empty', channelId: ch.id, text: `${who} suddenly sent an empty calendar. We keep the old bookings until we are sure.` });
    if (ch.lastErr && (!ch.lastOk || now - ch.lastOk > IMPORT_LATE)) out.push({ level: 'red', type: 'import', channelId: ch.id, text: `We cannot read ${who}: ${ch.lastErr} The last known bookings stay blocked.` });
    else if (ch.lastOk && now - ch.lastOk > IMPORT_LATE) out.push({ level: 'red', type: 'import', channelId: ch.id, text: `${who} has not been checked since ${new Date(ch.lastOk).toISOString().slice(0, 16).replace('T', ' ')} UTC.` });
    if (ch.lastFetch && now - ch.lastFetch > FETCH_LATE) out.push({ level: 'red', type: 'fetch', channelId: ch.id, text: `${who} stopped collecting our calendar. New bookings elsewhere will not block it.` });
    if (!ch.lastFetch) out.push({ level: 'orange', type: 'never', channelId: ch.id, text: `${who} has not collected our calendar yet. Paste our link there.` });
  }
  return out;
}

/** Voor het scherm: per advertentie per nacht 'free', 'booked', 'blocked' of 'conflict'. */
export function grid(state, now, days = 42) {
  const today = localDate(now, state.tz);
  const all = claims(state, now);
  const clash = new Set();
  for (const c of conflicts(state, now)) for (const n of nightsBetween(c.start, c.end)) { clash.add(c.a.listingId + n); clash.add(c.b.listingId + n); }
  const nights = Array.from({ length: days }, (_, i) => addDays(today, i));
  return {
    nights,
    rows: state.listings.map((l) => ({
      id: l.id, name: l.name,
      cells: nights.map((n) => {
        const own = all.find((c) => c.night === n && c.listingId === l.id);
        const other = own || all.find((c) => c.night === n && overlaps(state, c.listingId, l.id));
        if (clash.has(l.id + n)) return { s: 'conflict', by: own?.source };
        if (own) return { s: 'booked', by: own.source };
        return other ? { s: 'blocked', by: listingOf(state, other.listingId).name } : { s: 'free' };
      }),
    })),
  };
}
