// Proefserver: een bestand per huis, geen account. Wie de geheime link heeft, beheert het huis.
import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import * as E from './engine.mjs';
import { fetchCalendar, checkUrl } from './safe-fetch.mjs';
import { cleanSetup, cleanManual, cleanMark } from './input.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FILES = { '/': 'web/index.html', '/app.js': 'web/app.js', '/app.css': 'web/app.css' };
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8' };
const KEY = /^[A-Za-z0-9_-]{32}$/;
const newKey = () => crypto.randomBytes(24).toString('base64url');

export async function startServer({ dir, port = 8080, allowLocal = false, pollMs = 600000, now = Date.now, maxHouses = 200 } = {}) {
  await fs.mkdir(dir, { recursive: true });
  const houses = new Map();
  const feeds = new Map(); // geheime agendalink -> { key, channelId }
  const index = (key, state) => {
    for (const [t, f] of feeds) if (f.key === key) feeds.delete(t);
    for (const c of state.channels) feeds.set(c.token, { key, channelId: c.id });
  };
  for (const f of await fs.readdir(dir)) {
    const key = f.replace(/\.json$/, '');
    if (!f.endsWith('.json') || !KEY.test(key)) continue;
    const state = JSON.parse(await fs.readFile(path.join(dir, f), 'utf8'));
    houses.set(key, state);
    index(key, state);
  }
  // Schrijven gaat per huis achter elkaar, eerst naar een los bestand, zodat een stroomstoring niets half achterlaat.
  const queue = new Map();
  const save = (key) => {
    const job = (queue.get(key) || Promise.resolve()).catch(() => {}).then(async () => {
      const file = path.join(dir, key + '.json');
      await fs.writeFile(file + '.tmp', JSON.stringify(houses.get(key)), { mode: 0o600 });
      await fs.rename(file + '.tmp', file);
    });
    queue.set(key, job);
    return job;
  };

  let reads = 0;
  const applied = new Map(); // welke leesbeurt als laatste is verwerkt, per koppeling
  async function readChannel(key, id, timeout) {
    const url = houses.get(key)?.channels.find((c) => c.id === id)?.importUrl;
    if (!url) return;
    const started = ++reads;
    let text; let error;
    try { text = await fetchCalendar(url, { allowLocal, timeout }); } catch (e) { error = e.message; }
    // Tijdens het ophalen kan de verhuurder iets hebben gewijzigd: alleen verwerken als de link nog dezelfde is.
    const state = houses.get(key);
    if (state?.channels.find((c) => c.id === id)?.importUrl !== url) return;
    // Een trage oude leesbeurt mag een nieuwere niet overschrijven.
    if (started < (applied.get(key + id) || 0)) return;
    applied.set(key + id, started);
    if (error) E.importFailed(state, id, error, now()); else E.applyImport(state, id, text, now());
  }
  async function readHouse(key) {
    await Promise.all(houses.get(key).channels.map((c) => readChannel(key, c.id)));
    await save(key);
  }
  let polling = false;
  const timer = setInterval(async () => {
    if (polling) return;
    polling = true;
    for (const key of houses.keys()) await readHouse(key).catch((e) => console.error('poll', e.message));
    polling = false;
  }, pollMs);

  const publicView = (key, origin) => {
    const s = houses.get(key);
    const t = now();
    return {
      name: s.name, tz: s.tz, spaces: s.spaces, listings: s.listings, manual: s.manual,
      channels: s.channels.map((c) => ({ id: c.id, listingId: c.listingId, platform: c.platform, importUrl: c.importUrl, feedUrl: `${origin}/ical/${c.token}.ics`, lastOk: c.lastOk, lastErr: c.lastErr, lastFetch: c.lastFetch })),
      grid: E.grid(s, t), alerts: E.alerts(s, t), conflicts: E.conflicts(s, t), ask: E.open(s, 'ask'), gone: E.open(s, 'gone'),
    };
  };
  const body = (req) => new Promise((resolve, reject) => {
    let raw = '';
    req.setEncoding('utf8');
    req.on('data', (d) => { raw += d; if (raw.length > 100000) { reject(Object.assign(new Error('Too much data.'), { status: 413 })); req.destroy(); } });
    req.on('end', () => { try { resolve(JSON.parse(raw || '{}')); } catch { reject(Object.assign(new Error('Unreadable data.'), { status: 400 })); } });
    req.on('error', reject);
  });

  const server = http.createServer(async (req, res) => {
    const send = (status, data, type = 'application/json') => {
      res.writeHead(status, { 'content-type': type, 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', 'referrer-policy': 'no-referrer', 'content-security-policy': "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self' data:; base-uri 'none'; form-action 'self'; frame-ancestors 'none'" });
      res.end(type === 'application/json' ? JSON.stringify(data) : data);
    };
    try {
      const url = new URL(req.url, 'http://x');
      const origin = process.env.PUBLIC_ORIGIN || `http://127.0.0.1:${server.address().port}`;
      if (req.method === 'GET' && Object.hasOwn(FILES, url.pathname)) {
        const f = FILES[url.pathname];
        return send(200, await fs.readFile(path.join(HERE, f)), TYPES[path.extname(f)]);
      }
      const feed = /^\/ical\/([A-Za-z0-9_-]{32})\.ics$/.exec(url.pathname);
      if (feed && req.method === 'GET') {
        const f = feeds.get(feed[1]);
        if (!f) return send(404, { error: 'Not found' });
        // Onze eigen link als invoer zou rondjes blijven draaien.
        if ((req.headers['user-agent'] || '').startsWith('house-and-rooms')) return send(400, { error: 'Use the link from the platform, not ours.' });
        // Alleen een browser stuurt dit mee als een mens de link opent. Op Accept is niet te bouwen.
        const human = req.headers['sec-fetch-mode'] === 'navigate';
        // Eerst lezen, dan antwoorden. Zie serveFeed in engine.mjs voor het waarom.
        if (!human) await readChannel(f.key, f.channelId, 5000);
        if (!feeds.has(feed[1])) return send(404, { error: 'Not found' });
        const ics = E.serveFeed(houses.get(f.key), f.channelId, now(), !human);
        await save(f.key);
        return send(200, ics, 'text/calendar; charset=utf-8');
      }
      if (url.pathname === '/api/houses' && req.method === 'POST') {
        if (houses.size >= maxHouses) return send(503, { error: 'The test is full.' });
        const key = newKey();
        const state = E.createState(cleanSetup(await body(req), null, (u) => checkUrl(u, allowLocal), newKey));
        houses.set(key, state);
        index(key, state);
        await readHouse(key);
        return send(201, { key });
      }
      const api = /^\/api\/houses\/([A-Za-z0-9_-]{32})(?:\/(refresh|manual|mark))?$/.exec(url.pathname);
      if (!api || !houses.has(api[1])) return send(404, { error: 'Not found' });
      const [, key, action] = api;
      if (!action && req.method === 'GET') return send(200, publicView(key, origin));
      if (!action && req.method === 'PUT') {
        const input = await body(req);
        const old = houses.get(key);
        const next = cleanSetup(input, old, (u) => checkUrl(u, allowLocal), newKey);
        // Dezelfde koppeling houdt zijn geheugen; een andere link of advertentie begint opnieuw.
        const channels = next.channels.map((c) => {
          const was = old.channels.find((o) => o.id === c.id);
          return was && was.importUrl === c.importUrl && was.listingId === c.listingId && was.platform === c.platform ? was : E.newChannel(c);
        });
        const state = { ...next, channels, manual: old.manual.filter((m) => next.listings.some((l) => l.id === m.listingId)) };
        houses.set(key, state);
        index(key, state);
        await readHouse(key);
        return send(200, publicView(key, origin));
      }
      if (!action && req.method === 'DELETE') {
        houses.delete(key);
        for (const [t, f] of feeds) if (f.key === key) feeds.delete(t);
        await queue.get(key)?.catch(() => {});
        await fs.rm(path.join(dir, key + '.json'), { force: true });
        return send(200, { ok: true });
      }
      if (req.method !== 'POST') return send(405, { error: 'Not allowed' });
      const input = await body(req);
      const state = houses.get(key);
      if (action === 'refresh') await readHouse(key);
      if (action === 'manual') {
        if (input.remove) state.manual = state.manual.filter((m) => m.id !== input.remove);
        else state.manual.push({ id: newKey(), since: now(), ...cleanManual(input, state) });
      }
      if (action === 'mark') { const m = cleanMark(input, state); E.mark(state, m.channelId, m.nights, m.as, now()); }
      await save(key);
      return send(200, publicView(key, origin));
    } catch (e) {
      const known = e.status || e.name === 'InputError';
      if (!known) console.error(e);
      if (!res.headersSent) send(e.status || (known ? 400 : 500), { error: known ? e.message : 'Something went wrong on our side.' });
    }
  });
  await new Promise((r) => server.listen(port, '127.0.0.1', r));
  return { server, port: server.address().port, houses, readHouse, close: async () => { clearInterval(timer); server.closeAllConnections(); await new Promise((r) => server.close(r)); await Promise.allSettled(queue.values()); } };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const s = await startServer({ dir: process.env.DATA_DIR || path.join(HERE, 'data'), port: Number(process.env.PORT || 8080), allowLocal: process.env.ALLOW_LOCAL === '1' });
  console.log(`House & Rooms: http://127.0.0.1:${s.port}/`);
}
