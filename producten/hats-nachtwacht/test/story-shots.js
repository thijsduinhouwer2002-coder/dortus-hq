// node test/story-shots.js <uitmap> <naam,naam|alles> [breedte] [taal]: beelden van het verhaal
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), path = require('path'), fs = require('fs')
const V = `H.S.story.village={hats:[],teased:['truus','harm','ben'],pie:true,broken:4};`
const ST = {
  kaart1: `H.story.chapterCard(1); H.step(1)`, kaart4: `Z.go(19); H.story.chapterCard(4); H.step(1)`,
  praat1: `${V} H.story.scene('n1'); H.step(1.5)`, praatgloop: `Z.go(5); H.story.scene('n5'); H.step(1.5); H.story._test.go(); H.step(.6)`, praat23: `Z.go(23); H.story.scene('n23'); H.step(.4)`, verlies: `Z.go(4); H.S.stats.fails=3; H.story.scene('loss'); H.step(2)`,
  pip: `Z.go(7); H.story.scene('?pip'); H.step(1)`, mage: `Z.go(13); H.story.scene('?mage'); H.step(1)`, queen: `Z.go(19); H.story.scene('?queen'); H.step(1)`, ember: `Z.go(25); H.story.scene('?ember'); H.step(1)`, einde: `Z.go(30); H.story.scene('?end'); H.step(1)`,
  kooi: `Z.go(8); H.S.story.flags.pip_jail=1; H.S.story.choices.pip='jail'; H.sim.place(1,'spikes'); H.S.tut=null; H.sim.startNight(); H.step(2)`, tovenaar: `Z.go(14); H.S.story.flags.mage_hired=1; H.S.story.choices.mage='hire'; H.sim.place(1,'spikes'); H.S.tut=null; H.sim.startNight(); H.step(2)`,
  roep: `Z.go(9); ${V} H.S.story.flags.on=1; H.S.story.seen.n9=1; H.sim.place(1,'spikes'); H.sim.startNight(); H.step(1); H.S.tut=null; const h=H.sim._test.spawn('peasant',{x:260,lane:1}); h.name=H.T(...H.CAST[0].name); H.step(1); H.story._test.bark(); H.step(.3)`,
  ...Object.fromEntries(['keep', 'give'].flatMap(k => [0, 1, 2, 3].map(i => [k + i, `Z.go(30); H.S.gloop.hats=H.HATS.slice(0,13); H.S.story.choices.end='${k}'; H.S.phase='win'; H.story.scene('ending'); for(let i=0;i<${i};i++){H.step(.7);H.story._test.go()} H.step(2.4)`]))),
  aftiteling: `Z.go(30); H.S.phase='win'; H.S.story.choices.end='give'; H.story.scene('credits'); H.step(1)`
}
;(async () => {
  const [dir, what = 'alles', w = '1280', taal = 'nl'] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); const html = path.resolve(dir, 'u' + process.pid + '.html')
  execFileSync('python3', [path.join(__dirname, '../build.py'), html]); const b = await chromium.launch(), p = await b.newPage({ viewport: { width: +w, height: Math.round(w * 9 / 16) }, locale: taal })
  p.on('pageerror', e => console.log('PAGEERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('fout', m.text().slice(0, 300)) })
  for (const n of what === 'alles' ? Object.keys(ST) : what.split(',')) {
    await p.goto('file://' + html + '?manual=1'); await p.waitForFunction(() => window.H?.ready, null, { timeout: 20000 })
    await p.evaluate(s => { H.sim.newGame(); H.sim.skipTut(); window.Z = { go(n) { for (let i = 1; i < n; i++) { H.S.phase = 'reward'; H.sim.nextNight() } H.S.gold = 260; for (let i = 0; i < 25; i++) { H.step(.1); document.querySelector('[data-a=news]')?.click() } } }; return new Function(s)() }, ST[n]).catch(e => console.log(n, 'FOUT', e.message.slice(0, 300)))
    await p.waitForTimeout(n === 'aftiteling' ? 4600 : 900); await p.evaluate(() => { H.draw(); for (const a of document.getAnimations()) try { a.finish() } catch {} }); await p.screenshot({ path: path.join(dir, n + '.png') })
  }
  await b.close(); fs.unlinkSync(html)
})()
