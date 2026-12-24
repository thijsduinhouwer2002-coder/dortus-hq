'use strict'
// Bakt alle vijf werelden en alle valtekeningen op een eigen draad, vlak na het laden. Zo hapert een nachtwissel nooit.
// Lukt dat niet (oude browser, strenge pagina), dan wordt er gewoon gebakken op het moment dat het nodig is.
;(() => {
  const store = { sky: {}, dungeon: {}, trap: {} }, info = { worker: false, klaar: 0, ms: 0, sync: [] }
  const make = { sky: b => H.sky.bake(b), dungeon: b => H.dungeon.bake(b), trap: k => H.trapart.bake(k) }
  H.bakker = {
    info, has: (k, n) => !!store[k][n],
    get (k, n) { if (!store[k][n]) { const t = performance.now(); store[k][n] = make[k](n); info.sync.push(k + ' ' + n + ' ' + Math.round(performance.now() - t)) } return store[k][n] }
  }
  // in de draad: beelden inpakken als ImageBitmap, functies weglaten
  const HEAD = "var window=self,document={createElement:()=>new OffscreenCanvas(1,1)};self.location||(self.location={search:''});\n"
  const TAIL = `;(()=>{const pack=(v,seen,out)=>{if(typeof v==='function')return undefined;if(!v||typeof v!=='object')return v;if(seen.has(v))return seen.get(v);
if(v instanceof OffscreenCanvas){const b=v.transferToImageBitmap();seen.set(v,b);out.push(b);return b}if(ArrayBuffer.isView(v))return v;const r=Array.isArray(v)?[]:{};seen.set(v,r);for(const k in v){const q=pack(v[k],seen,out);if(q!==undefined)r[k]=q}return r};
onmessage=e=>{for(const [k,n] of e.data){try{const o=k==='trap'?H.trapart.bake(n):H[k].bake(n);if(o.b)o.b=null;const t=[];const p=pack(o,new Map(),t);postMessage({k,n,p},t)}catch(x){postMessage({k,n,fout:String(x&&x.stack||x)})}}postMessage({klaar:1})}})()`
  const start = () => {
    if (H.q.has('manual') && !H.q.has('worker') || typeof Worker === 'undefined' || typeof OffscreenCanvas === 'undefined' || !OffscreenCanvas.prototype.transferToImageBitmap) return
    const src = [...document.scripts].map(s => s.textContent).filter(t => /const H = window\.H = \{/.test(t.slice(0, 400)) || t.slice(0, 60).includes('/*WER' + 'KER*/'))
    if (src.length < 4) return
    try {
      const url = URL.createObjectURL(new Blob([HEAD, ...src.map(t => t + '\n;'), TAIL], { type: 'text/javascript' })), w = new Worker(url), t0 = performance.now(), jobs = []
      const stop = () => { info.bezig = false; w.terminate(); URL.revokeObjectURL(url) }
      w.onerror = e => { info.fout = e.message; e.preventDefault?.(); stop() }
      w.onmessage = ({ data: d }) => { if (d.klaar) { info.ms = Math.round(performance.now() - t0); return stop() } if (d.fout) { info.fout = d.fout; return } info.klaar++; store[d.k][d.n] ||= d.p }
      const b0 = H.BIOMES.indexOf(H.biome()); for (let i = 0; i < 5; i++) { if (i < 3) for (const t of H.TRAPS) jobs.push(['trap', t + (i + 1)]); jobs.push(['sky', H.BIOMES[(b0 + i + 1) % 5]], ['dungeon', H.BIOMES[(b0 + i + 1) % 5]]) }
      info.worker = info.bezig = true; w.postMessage(jobs.filter(([k, n]) => !store[k][n]))
    } catch (e) { info.fout = String(e) }
  }
  addEventListener('load', () => setTimeout(start, 60))
})()
