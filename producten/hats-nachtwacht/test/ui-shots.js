// node test/ui-shots.js <uitmap> <stap,stap|alles> [breedte] [hoogte] [taal]: beelden van de UI-schermen in een browser
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
const ST = {
  titel: `H.step(1)`,
  uitleg: `H.sim.newGame(); H.step(1.5)`,
  uitleg2: `H.sim.newGame(); H.step(.5); document.querySelector('[data-trap=spikes]').click(); H.step(.6)`,
  lopen: `H.sim.newGame(); H.step(.3); H.sim.place(1,'spikes'); H.sim.startNight(); H.step(1.5)`,
  sleep2: `Z.nacht(2); H.S.tut=null; H.step(.4); document.querySelector('[data-trap=glue]').click(); Z.muis(274,150); H.step(.5)`,
  n2: `Z.nacht(2); H.sim.place(1,'spikes'); H.sim.place(6,'glue'); H.sim.startNight(); H.S.tutDone.walk=true; H.step(7)`,
  n3: `Z.nacht(3); H.sim.skipTut(); H.sim.place(1,'spikes'); H.sim.place(6,'glue'); H.sim.startNight(); H.step(1)`,
  n4: `Z.nacht(4); H.sim.place(1,'spikes'); H.sim.place(6,'glue'); H.step(1.5)`,
  lade: `Z.nacht(4); H.sim.place(1,'spikes'); H.sim.startNight(); H.step(6); Z.act('traps'); H.step(.3)`,
  grijp: `Z.nacht(3); H.sim.place(1,'spikes'); H.sim.startNight(); H.S.tutDone.walk=true; H.sim.goTo(300,0); H.step(4); Z.tut('grab','Pak die hoed! Daar gaat je hap sneller van.')`,
  naast: `Z.nacht(3); H.sim.place(1,'spikes'); H.sim.startNight(); H.S.tutDone.walk=true; H.step(1); Z.tut('boost','Ga naast een val staan. Hij laadt dan sneller.',1)`,
  groot: `H.opts.big = true; document.getElementById('ui').classList.add('big'); Z.go(9); H.sim.place(1,'spikes'); H.step(1)`,
  lade10: `Z.go(24); H.sim.place(1,'spikes'); H.sim.startNight(); H.step(3); Z.act('traps'); H.step(.3)`,
  veel: `Z.nacht(5); for (const t of ['frost','magnet','axe']) H.emit('unlock',{type:t}); H.step(.5)`,
  hulp: `Z.go(3); H.ui.open('help'); H.step(.5)`,
  verhaal: `H.sim.newGame({ intro: true }); H.step(1); H.intro.skip(); H.step(3)`,
  dorp: `H.sim.newGame({ intro: true }); H.step(4)`,
  hap: `H.sim.newGame(); H.step(.3); H.sim.place(1,'spikes'); H.sim.startNight(); for (let i=0;i<900&&H.S.tut?.id!=='bite';i++) H.step(.1); H.step(.6)`,
  hendel: `H.sim.newGame(); H.S.phase='reward'; H.sim.nextNight(); H.step(.3); for(let i=0;i<4;i++){document.querySelector('[data-a=news]')?.click();H.step(.2)} H.S.gold=200; H.sim.place(1,'spikes'); H.sim.place(6,'spikes'); H.sim.startNight(); for (let i=0;i<900&&H.S.tut?.id!=='lever';i++) H.step(.1); H.step(.6)`,
  sleep: `H.sim.newGame(); for(let i=0;i<2;i++){H.S.phase='reward';H.sim.nextNight()} H.S.gold=200; H.sim.place(1,'spikes'); H.sim.place(6,'glue'); H.S.phase='reward'; H.S.night=2; H.sim.nextNight(); for(let i=0;i<8;i++){H.step(.2);document.querySelector('[data-a=news]')?.click()} H.step(.5)`,
  prep: `Z.go(9); H.sim.place(1,'spikes'); H.sim.place(7,'fire'); H.sim.place(8,'glue'); H.S.preview[0].visits=2; H.S.preview[0].name='Koen'; H.S.preview[0].title='de Boze'; H.S.preview[0].memory=[1,8]; H.S.preview=[...H.S.preview]; H.step(1.5)`,
  kies: `Z.go(9); H.sim.place(1,'spikes'); H.sim.place(7,'fire'); H.step(.3); document.querySelector('[data-trap=frost],[data-trap=fire]').click(); Z.muis(274,280); H.step(.5)`,
  ring: `Z.go(9); H.sim.place(7,'fire'); H.step(.3); Z.klik(274,210); H.step(.5)`,
  nieuw: `Z.go(3); H.emit('unlock',{type:'glue'}); H.step(.5)`,
  nacht: `Z.go(9); H.sim.place(1,'spikes'); H.sim.place(2,'glue'); H.sim.place(7,'fire'); H.sim.startNight(); H.step(9); H.sim.spit(200,150); H.step(1); H.emit('combo',{n:5,x:200,y:150,name:'BARBECUE'}); H.step(.4)`,
  baas: `Z.go(6); H.sim.place(1,'spikes'); H.sim.startNight(); H.step(3); H.sim._test.spawn('kingpip'); H.step(2)`,
  lava: `Z.go(20); H.sim.place(1,'spikes'); H.sim.startNight(); H.step(9)`,
  beloning: `Z.go(4); H.sim.startNight(); H.step(.5); for (const h of ['h_knight','h_thief','h_thief','h_mage2']) H.emit('hatGet',{id:h,x:300,y:100,fresh:!H.S.owned[h]}); Z.win(); H.step(3)`,
  keuze: `Z.go(4); H.sim.startNight(); H.step(.5); Z.win(); H.step(.5); Z.act('next'); H.step(1)`,
  kaart: `Z.go(4); H.S.stars[0]=3;H.S.stars[1]=2;H.S.stars[2]=1; H.sim.startNight(); H.step(.5); Z.win(); H.step(.5); Z.act('next'); Z.act('relic:'+H.S.offer.relics[0])`,
  over: `Z.go(5); H.S.nemeses=[{type:'knight',name:'Bram',hat:'h_knight',visits:1,memory:[1]}]; H.sim.startNight(); H.step(.5); H.S.hearts=0; H.S.result={comfort:31}; H.S.phase='over'; H.S.gloop.mood='sad'; H.step(1)`,
  win: `Z.go(30); H.S.phase='win'; H.step(1)`,
  hoeden: `Z.go(9); Z.rijk(); H.ui.open('book'); H.step(.5)`,
  kunstjes: `Z.go(9); Z.rijk(); H.ui.open('book'); Z.act('tab:skills'); H.step(.5)`,
  klusjes: `Z.go(9); Z.rijk(); H.ui.open('book'); Z.act('tab:quests'); H.step(.5)`,
  prijzen: `Z.go(9); Z.rijk(); H.ui.open('book'); Z.act('tab:cups'); H.step(.5)`,
  helden: `Z.go(9); Z.rijk(); H.ui.open('book'); Z.act('tab:heroes'); H.step(.5)`,
  opties: `Z.go(3); H.ui.open('settings'); H.step(.5)`,
  pauze: `Z.go(3); H.sim.place(1,'spikes'); H.S.tut=null; H.sim.startNight(); H.step(4); H.ui.open('pause'); H.step(.5)`,
  vraag: `Z.go(3); H.ui.open('settings'); Z.act('wipe'); H.step(.5)`
}
;(async () => {
  const [dir, what = 'alles', w = '1280', h = Math.round(w * 9 / 16), taal = 'nl'] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); const html = path.resolve(dir, 'u' + process.pid + '.html')
  execFileSync('python3', [path.join(__dirname, '../build.py'), html]); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: +w, height: +h }, locale: taal, hasTouch: w < 900 })
  p.on('pageerror', e => console.log('PAGEERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('fout', m.text()) })
  for (const n of what === 'alles' ? Object.keys(ST) : what.split(',')) {
    await p.goto('file://' + html + '?manual=1'); await p.evaluate(() => localStorage.clear()); await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready, null, { timeout: 20000 })
    await p.evaluate(s => {  const v = H.view, st = document.getElementById('stage'), ev = (t, x, y) => { const r = st.getBoundingClientRect(); v.dispatchEvent(new (t === 'click' ? MouseEvent : PointerEvent)(t, { bubbles: true, clientX: r.left + x / 640 * r.width, clientY: r.top + y / 640 * r.width })) }
      window.Z = { nacht(n) { H.sim.newGame(); for (let i = 1; i < n; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.gold = 160; for (let i = 0; i < 2 || document.querySelector('[data-a=news]'); i++) { H.step(.2); document.querySelector('[data-a=news]')?.click() } }, tut(id, text, slot = -1) { const u = H.sim.update; H.sim.update = d => { u(d); if (H.S.phase === 'night') H.S.tut = { id, slot, freeze: false, must: true, text } }; H.step(.4) }, go(n) { H.sim.newGame(); H.sim.skipTut(); for (let i = 1; i < n; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.gold = 260; for (let i = 0; i < 40 && i < 2 || document.querySelector('[data-a=news]'); i++) { H.step(.2); document.querySelector('[data-a=news]')?.click() } }, muis: (x, y) => ev('pointermove', x, y), klik: (x, y) => { ev('pointerdown', x, y); ev('pointerup', x, y); ev('click', x, y) }, act: a => document.querySelector('[data-a="' + a + '"]').click(), win() { H.sim._test.clearQueue(); H.S.heroes.length = 0; H.step(.5) }, rijk() { for (const h of H.HATS.slice(0, 22)) H.emit('hatGet', { id: h, x: 0, y: 0, fresh: false }); H.emit('hatGet', { id: 'h_thief' }); H.meta.essence = 40; H.meta.equip('h_knight', 0); H.meta.equip('h_mage2', 1); H.meta.buySkill(H.meta.skills[0].id) } }
      H.step = (q, dt = 1 / 30) => { for (let i = 0; i < q / dt; i++) { H.update(dt); if (!/verhaal/.test(s)) for (let k = 0; k < 9 && H.story?.active; k++) H.story.skip() } } // snel: pas tekenen aan het eind
      return new Function(s)() }, ST[n]).catch(e => console.log(n, 'FOUT', e.message.slice(0, 300)))
    await p.waitForTimeout(n === 'beloning' ? 2200 : 800); await p.evaluate(() => H.draw()); await p.screenshot({ path: path.join(dir, n + '.png') })
  }
  await b.close(); fs.unlinkSync(html)
})()
