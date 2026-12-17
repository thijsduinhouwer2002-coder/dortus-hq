const {chromium}=require('playwright'),assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox']})
try{let page=await browser.newPage({offline:true})
await page.setContent(require('fs').readFileSync('bind.html','utf8'))
for(let width of [320,390,1280]){
await page.setViewportSize({width,height:800})
console.log(width,await page.evaluate(()=>{
let n=0,c=0;for(let r of rig.options)for(let i of issue.options)for(let m of mesh.options)for(let s of risk.options){
rig.value=r.value;issue.value=i.value;mesh.value=m.value;risk.value=s.value;risk.dispatchEvent(new Event('change',{bubbles:true}))
let ok=r.value==='yes'&&i.value==='fail'&&['avatar','kit','mix'].includes(m.value)&&s.value==='clear'
if(buy.hidden===ok||!result.textContent||result.textContent==='undefined'||more.hidden!==buy.hidden)throw Error('wrong offer')
n++;if(ok)c++}return [n,c]}))
for(let [k,v] of Object.entries({rig:'yes',issue:'fail',mesh:'avatar',risk:'clear'}))await page.selectOption('#'+k,v)
assert(await page.isVisible('#buy'));assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
await page.selectOption('#issue','ok');assert(!await page.isVisible('#buy'))}
}finally{await browser.close()}})()
