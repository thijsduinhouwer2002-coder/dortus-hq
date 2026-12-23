// Loopt het scherm van Spin Name langs als gebruiker, zonder internet.
// Gebruik: node scherm.cjs <pad naar spin-name.html> <map voor plaatjes en STL's>
const path=require('path');
const [html,uit]=process.argv.slice(2).map(p=>path.resolve(p));
require('fs').mkdirSync(uit,{recursive:true});process.chdir(uit);
const {chromium,devices}=require('playwright');
const F='file://'+html;
(async()=>{
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const jobs={
 async desk(){const c=await b.newContext({viewport:{width:1280,height:800},offline:true,acceptDownloads:true});const p=await c.newPage();
  const log=[];p.on('console',m=>['error','warning'].includes(m.type())&&log.push(m.text().slice(0,150)));p.on('pageerror',e=>log.push('PE '+e));p.on('request',r=>!r.url().startsWith('file')&&!r.url().startsWith('blob')&&!r.url().startsWith('data')&&log.push('NET '+r.url()));
  await p.goto(F);await p.waitForTimeout(2500);await p.screenshot({path:'d0.png'});
  console.log(await p.evaluate(()=>document.body.innerText.slice(0,400)));
  const inp=p.locator('.field input').first();
  await p.locator('summary').first().click();await p.waitForTimeout(300);await p.screenshot({path:'d1.png'});
  const N={empty:'',spaces:'   ',long:'BARTHOLOMEUSVANDERBERG',acc:'Zoë-José',emoji:'😀🐉',arab:'محمد',cjk:'美咲',one:'I',ij:"O'Neil 3",html:'<b>x</b>',ss:'Strauß',two:'Anna Lee',twaalf:'Bartholomeus',emma:'Emma',rond:'OHNOXS'};
  for(const[k,v]of Object.entries(N)){await inp.fill(v);await p.waitForTimeout(900);
   await p.waitForFunction(()=>!/Making|Loading/.test(document.querySelector('.size').textContent),null,{timeout:20000});
   const dl=p.locator('.download');const dis=await dl.isDisabled();let sz='';
   if(!dis){const [d]=await Promise.all([p.waitForEvent('download',{timeout:8000}).catch(e=>null),dl.click()]);if(d){await d.saveAs('stl_'+k+'.stl');sz=d.suggestedFilename()}}
   await p.screenshot({path:'n_'+k+'.png'});
   console.log(k,'| val=',await inp.inputValue(),'| dis',dis,'|',sz,'|',await p.evaluate(()=>[...document.querySelectorAll('.note,.size,.message')].map(e=>e.className+':'+e.textContent).join(' ; ')));}
  console.log('LOG',log);await c.close();},
 async maten(){// Alle schuiven en printbedden op hun uitersten.
  const c=await b.newContext({acceptDownloads:true});const p=await c.newPage();await p.goto(F);await p.locator('.slider input').first().waitFor({state:'attached'});
  await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
  const maak=async(k,v,bed,letter,gap)=>{await p.locator('#name').fill(v);await p.locator('.beds label').nth(bed).click();
   const r=p.locator('.slider input');for(const [i,w] of [[0,letter],[1,gap]]){const g=await r.nth(i).evaluate((e)=>[e.min,e.max]);await r.nth(i).fill(w==='min'?g[0]:w==='max'?g[1]:w);}
   await p.waitForTimeout(400);await p.waitForFunction(()=>!document.querySelector('.download').disabled,null,{timeout:20000});
   const [d]=await Promise.all([p.waitForEvent('download'),p.locator('.download').click()]);await d.saveAs('stl_'+k+'.stl');console.log(k,'|',await p.locator('.size').textContent(),'|',await p.locator('.field .note').textContent());};
  await maak('v_klein180','Bartholomeus',0,'14','min');await maak('v_groot','Emma',1,'max','min');await maak('v_ruim','Emma',1,'14','max');
  await maak('v_krap','Sophie',0,'min','min');await maak('v_twaalfruim','Bartholomeus',1,'max','max');await maak('v_kleinst','Emma',0,'min','max');await maak('v_wilhelmina','Wilhelminawm',1,'14','min');await c.close();},
 async phone(){for(const [n,d] of [['iPhone SE',devices['iPhone SE']],['iPhone 14',devices['iPhone 14']],['land',devices['iPhone 14 landscape']]]){const{defaultBrowserType,...o}=d;const c=await b.newContext({...o,deviceScaleFactor:1,offline:true});const p=await c.newPage();await p.goto(F);await p.waitForTimeout(2500);const s=n.replace(' ','');await p.screenshot({path:`p_${s}.png`});await p.screenshot({path:`p_${s}_full.png`,fullPage:true});
  console.log(n,await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,sh:document.documentElement.scrollHeight,ih:innerHeight,btn:[...document.querySelectorAll('button,input,summary')].map(e=>{const r=e.getBoundingClientRect();return (e.textContent||e.type).trim().slice(0,14)+' '+[r.x,r.y,r.width,r.height].map(Math.round)})})));await c.close();}}
};
await Promise.all(Object.values(jobs).map(f=>f()));await b.close();})();
