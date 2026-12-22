// Vervangt beelden en kleurwaarden in een VRM/GLB. Alle andere bufferViews blijven byte voor byte gelijk.
import fs from 'node:fs'; import crypto from 'node:crypto';
export function lees(b){ if(b.toString('latin1',0,4)!=='glTF')throw Error('geen GLB'); let o=12,json,bin,rest=[];
  while(o<b.length){const n=b.readUInt32LE(o),t=b.readUInt32LE(o+4),d=b.subarray(o+8,o+8+n); if(t===0x4E4F534A)json=JSON.parse(d.toString('utf8')); else if(t===0x004E4942&&!bin)bin=d; else rest.push([t,d]); o+=8+n;} return{json,bin,rest}; }
export const blok=(g,i)=>{const v=g.json.bufferViews[i];return g.bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength)};
export function schrijf(g,nieuw,pas){ const j=structuredClone(g.json); const delen=[]; let o=0;
  const volg=j.bufferViews.map((v,i)=>i).sort((a,b)=>(g.json.bufferViews[a].byteOffset||0)-(g.json.bufferViews[b].byteOffset||0));
  for(let k=1;k<volg.length;k++){const a=g.json.bufferViews[volg[k-1]],b=g.json.bufferViews[volg[k]]; if((a.byteOffset||0)+a.byteLength>(b.byteOffset||0))throw Error('overlappende blokken: weigeren');}
  for(const i of volg){const d=nieuw.get(i)??blok(g,i),pad=(4-o%4)%4; delen.push(Buffer.alloc(pad),d); o+=pad; j.bufferViews[i].byteOffset=o; j.bufferViews[i].byteLength=d.length; o+=d.length;}
  const eind=(4-o%4)%4; delen.push(Buffer.alloc(eind)); o+=eind; j.buffers[0].byteLength=o; pas?.(j);
  let js=Buffer.from(JSON.stringify(j)); js=Buffer.concat([js,Buffer.alloc((4-js.length%4)%4,32)]);
  const kop=(n,t)=>{const h=Buffer.alloc(8);h.writeUInt32LE(n,0);h.writeUInt32LE(t,4);return h}; const extra=g.rest.flatMap(([t,d])=>[kop(d.length,t),d]);
  const body=Buffer.concat([kop(js.length,0x4E4F534A),js,kop(o,0x004E4942),...delen,...extra]); const h=Buffer.alloc(12);h.write('glTF',0,'latin1');h.writeUInt32LE(2,4);h.writeUInt32LE(body.length+12,8); return Buffer.concat([h,body]); }
const sha=d=>crypto.createHash('sha256').update(d).digest('hex');
if(process.argv[2]){ const [,,inn,uit,...wissels]=process.argv; const oud=lees(fs.readFileSync(inn)); const nieuw=new Map(); const beeld=[];
  for(const w of wissels){const[i,p]=w.split('=');const bv=oud.json.images[+i].bufferView; nieuw.set(bv,fs.readFileSync(p)); beeld.push(bv);}
  // proef: haarkleur staat in _Color en baseColorFactor; zet die op wit zodat de nieuwe textuur de kleur bepaalt
  fs.writeFileSync(uit,schrijf(oud,nieuw,j=>{for(const m of [14,15]){j.materials[m].pbrMetallicRoughness.baseColorFactor=[1,1,1,1]; const v=j.extensions.VRM.materialProperties[m].vectorProperties; v._Color=[1,1,1,1]; v._ShadeColor=[.85,.7,.78,1];}}));
  const n=lees(fs.readFileSync(uit)); let gelijk=0,anders=[]; oud.json.bufferViews.forEach((_,i)=>sha(blok(oud,i))===sha(blok(n,i))?gelijk++:anders.push(i));
  console.log('blokken',oud.json.bufferViews.length,'gelijk',gelijk,'anders',anders,'bedoeld',beeld);
  const paden=[]; (function v(a,b,p){ if(a&&typeof a==='object'){for(const k of new Set([...Object.keys(a),...Object.keys(b??{})]))v(a[k],b?.[k],p+'/'+k)} else if(a!==b)paden.push(p)})(oud.json,n.json,'');
  console.log('JSON-verschillen buiten bufferViews en buffers:',paden.filter(p=>!/^\/(bufferViews|buffers)\//.test(p)));
  const V=g=>g.json.extensions.VRM; for(const k of ['humanoid','blendShapeMaster','secondaryAnimation','meta','firstPerson'])console.log(k,JSON.stringify(V(oud)[k])===JSON.stringify(V(n)[k])?'gelijk':'ANDERS');
  console.log('skins',JSON.stringify(oud.json.skins)===JSON.stringify(n.json.skins),'nodes',JSON.stringify(oud.json.nodes)===JSON.stringify(n.json.nodes),'meshes',JSON.stringify(oud.json.meshes)===JSON.stringify(n.json.meshes)); }
