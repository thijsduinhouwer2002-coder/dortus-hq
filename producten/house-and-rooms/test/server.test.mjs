import test from 'node:test';
import assert from 'node:assert/strict';
import http from 'node:http';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { startServer } from '../server.mjs';
import { checkUrl, isPublic, fetchCalendar } from '../safe-fetch.mjs';
import * as S from '../sim.mjs';
import { addDays } from '../ics.mjs';

const D = addDays(new Date().toISOString().slice(0, 10), 10);

async function world() {
  const sims = { h: S.createPlatform('airbnb'), r1: S.createPlatform('booking'), r2: S.createPlatform('booking') };
  const down = new Set(); const slow = new Set();
  const fake = http.createServer((q, r) => { const id = q.url.slice(1, -4); if (down.has(id)) { r.writeHead(500); return r.end(); } const text = S.exportIcs(sims[id]); setTimeout(() => r.end(text), slow.has(id) ? 300 : 0); });
  await new Promise((r) => fake.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${fake.address().port}`;
  const dir = await fs.mkdtemp(path.join(os.tmpdir(), 'hr-'));
  const clock = { t: Date.now() };
  const opts = { dir, port: 0, allowLocal: true, pollMs: 1e9, now: () => clock.t };
  let app = await startServer(opts);
  const call = async (p, method = 'GET', data) => { const r = await fetch(`http://127.0.0.1:${app.port}${p}`, { method, body: data && JSON.stringify(data) }); return { status: r.status, body: await r.json() }; };
  const setup = { name: 'Test', tz: 'UTC', spaces: [{ id: '1', name: 'Room 1' }, { id: '2', name: 'Room 2' }], listings: [{ id: 'h', name: 'House', spaces: ['1', '2'] }, { id: 'r1', name: 'Room 1', spaces: ['1'] }, { id: 'r2', name: 'Room 2', spaces: ['2'] }], channels: ['h', 'r1', 'r2'].map((id) => ({ id, listingId: id, platform: sims[id].kind, importUrl: `${base}/${id}.ics` })) };
  const pull = async (key, id) => { const c = (await call('/api/houses/' + key)).body.channels.find((x) => x.id === id); const r = await fetch(c.feedUrl.replace(/:\d+/, ':' + app.port)); S.pull(sims[id], await r.text()); };
  return { sims, down, slow, call, setup, pull, clock, dir, restart: async () => { await app.close(); app = await startServer(opts); }, close: async () => { await app.close(); fake.closeAllConnections(); fake.close(); await fs.rm(dir, { recursive: true }); } };
}

test('van boeking tot dichte kamer, over echt netwerkverkeer en na een herstart', async () => {
  const w = await world();
  try {
    S.book(w.sims.r1, D, addDays(D, 2));
    const { status, body } = await w.call('/api/houses', 'POST', w.setup);
    assert.equal(status, 201);
    for (const id of ['h', 'r2', 'r1']) await w.pull(body.key, id);
    assert.ok(S.platformBusy(w.sims.h).has(D));
    assert.ok(!S.platformBusy(w.sims.r2).has(D));
    await w.restart();
    await w.call(`/api/houses/${body.key}/refresh`, 'POST', {});
    for (const id of ['h', 'r2', 'r1']) await w.pull(body.key, id);
    const v = (await w.call('/api/houses/' + body.key)).body;
    assert.equal(v.conflicts.length, 0, 'echo overleeft de herstart');
    assert.deepEqual(v.alerts.map((a) => a.type), ['ask'], 'de boeking stond er al bij het begin');
    const { body: told } = await w.call(`/api/houses/${body.key}/mark`, 'POST', { ...v.ask[0], nights: [D, addDays(D, 1)], as: 'guest' });
    assert.equal(told.alerts.length, 0);
    for (const m of [null, { channelId: 'x' }, { channelId: 'r1', as: 'weg', nights: [] }, { channelId: 'r1', as: 'gone', nights: ['__proto__'] }]) assert.equal((await w.call(`/api/houses/${body.key}/mark`, 'POST', m)).status, 400);
    // Wijzig de naam: geheugen en agendalinks blijven.
    const links = v.channels.map((c) => c.feedUrl.split('/ical/')[1]);
    const put = await w.call('/api/houses/' + body.key, 'PUT', { ...w.setup, name: 'Nieuw' });
    assert.deepEqual(put.body.channels.map((c) => c.feedUrl.split('/ical/')[1]), links);
    assert.equal(put.body.conflicts.length, 0);
    // Verwijderen: links werken meteen niet meer en er blijft geen bestand achter.
    await w.call('/api/houses/' + body.key, 'DELETE');
    assert.equal((await w.call('/ical/' + links[0])).status, 404);
    assert.deepEqual(await fs.readdir(w.dir), []);
  } finally { await w.close(); }
});
test('gast boekt net voor het ophalen: server ziet het en waarschuwt', async () => {
  const w = await world();
  try {
    S.book(w.sims.h, D, addDays(D, 1));
    const { body } = await w.call('/api/houses', 'POST', w.setup);
    S.book(w.sims.r1, D, addDays(D, 1));
    await w.pull(body.key, 'r1');
    const v = (await w.call('/api/houses/' + body.key)).body;
    assert.equal(v.conflicts.length, 1);
    assert.equal(v.grid.rows[0].cells[10].s, 'conflict');
  } finally { await w.close(); }
});
test('platform met storing: nachten blijven dicht, daarna een waarschuwing', async () => {
  const w = await world();
  try {
    S.book(w.sims.h, D, addDays(D, 1));
    const { body } = await w.call('/api/houses', 'POST', w.setup);
    w.down.add('h');
    w.clock.t += 3 * 3600000;
    const v = (await w.call(`/api/houses/${body.key}/refresh`, 'POST', {})).body;
    assert.equal(v.grid.rows[1].cells[10].s, 'blocked');
    assert.ok(v.alerts.some((a) => a.type === 'import' && /error 500/.test(a.text)));
  } finally { await w.close(); }
});
test('trage oude leesbeurt overschrijft een nieuwere niet', async () => {
  const w = await world();
  try {
    const { body } = await w.call('/api/houses', 'POST', w.setup);
    w.slow.add('r1'); // dit antwoord wordt nu gemaakt (nog leeg) en komt pas later aan
    const old = w.call(`/api/houses/${body.key}/refresh`, 'POST', {});
    await new Promise((r) => setTimeout(r, 60));
    w.slow.delete('r1');
    S.book(w.sims.r1, D, addDays(D, 1));
    await w.call(`/api/houses/${body.key}/refresh`, 'POST', {});
    await old;
    assert.equal((await w.call('/api/houses/' + body.key)).body.grid.rows[1].cells[10].s, 'booked');
  } finally { await w.close(); }
});
test('onze eigen link als invoer draait geen rondjes, en Accept maakt van een platform geen mens', async () => {
  const w = await world();
  try {
    const { body } = await w.call('/api/houses', 'POST', w.setup);
    const c = (await w.call('/api/houses/' + body.key)).body.channels[0];
    assert.equal((await fetch(c.feedUrl, { headers: { 'user-agent': 'house-and-rooms/0.1' } })).status, 400);
    assert.equal((await w.call('/api/houses/' + body.key)).body.channels[0].lastFetch, null);
    await fetch(c.feedUrl, { headers: { accept: 'text/html, */*' } });
    assert.ok((await w.call('/api/houses/' + body.key)).body.channels[0].lastFetch);
  } finally { await w.close(); }
});
test('foute invoer wordt netjes geweigerd', async () => {
  const w = await world();
  try {
    const bad = [{}, { ...w.setup, tz: 'Mars' }, { ...w.setup, name: '' }, { ...w.setup, listings: [{ id: 'h', name: 'x', spaces: [] }] }, { ...w.setup, channels: [{ id: 'a', listingId: 'h', platform: 'airbnb', importUrl: 'file:///etc/passwd' }] }, { ...w.setup, channels: [w.setup.channels[0], { ...w.setup.channels[0], id: 'twee' }] }, { ...w.setup, spaces: [null] }];
    for (const b of bad) assert.equal((await w.call('/api/houses', 'POST', b)).status, 400, JSON.stringify(b).slice(0, 80));
    const { body } = await w.call('/api/houses', 'POST', w.setup);
    for (const m of [{ listingId: 'h', start: D, end: D }, { listingId: 'nee', start: D, end: addDays(D, 1) }, { listingId: 'h', start: '2027-02-30', end: '2027-03-04' }]) assert.equal((await w.call(`/api/houses/${body.key}/manual`, 'POST', m)).status, 400);
    assert.equal((await w.call('/api/houses/' + 'a'.repeat(32))).status, 404);
  } finally { await w.close(); }
});
test('links naar binnen worden geweigerd', async () => {
  for (const u of ['http://example.com/a.ics', 'https://127.0.0.1/a', 'https://10.1.2.3/', 'https://169.254.169.254/latest', 'https://[::1]/', 'https://[::ffff:127.0.0.1]/', 'https://[fd00::1]/', 'https://2130706433/', 'https://u:p@example.com/', 'https://example.com:8443/', 'ftp://example.com', 'x']) assert.throws(() => checkUrl(u), undefined, u);
  assert.equal(checkUrl('https://www.airbnb.com/calendar/ical/1.ics?s=2').hostname, 'www.airbnb.com');
  assert.equal(isPublic('8.8.8.8'), true);
  assert.equal(isPublic('::ffff:10.0.0.1'), false);
  assert.equal(isPublic('64:ff9b::a00:1'), false);
  assert.equal(isPublic('2002:a00:1::'), false);
  // Een naam die naar binnen wijst komt er ook niet door.
  await assert.rejects(fetchCalendar('https://localhost/a.ics'), /not allowed/);
});
