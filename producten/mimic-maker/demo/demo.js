import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const $=q=>document.querySelector(q), P=window.PROPS;
const r=new T.WebGLRenderer({canvas:$('canvas'),antialias:true}); r.setPixelRatio(Math.min(devicePixelRatio,2)); r.shadowMap.enabled=true; r.shadowMap.type=T.PCFSoftShadowMap; r.toneMapping=T.ACESFilmicToneMapping; r.toneMappingExposure=1.0;
const s=new T.Scene(); s.background=new T.Color(0x1b1826); s.fog=new T.Fog(0x1b1826,9,20);
const pm=new T.PMREMGenerator(r); s.environment=pm.fromScene(new RoomEnvironment(),.04).texture; s.environmentIntensity=.45;
const key=new T.DirectionalLight(0xffe2bd,3.2); key.position.set(-3,6,5); key.castShadow=true; key.shadow.mapSize.set(2048,2048); key.shadow.radius=6; Object.assign(key.shadow.camera,{left:-4,right:4,top:4,bottom:-4}); key.shadow.bias=-.0005; key.shadow.normalBias=.02; s.add(key);
const rim=new T.DirectionalLight(0x7b8cff,2.2); rim.position.set(4,3,-5); s.add(rim);
const fl=new T.Mesh(new T.CircleGeometry(30,64),new T.MeshStandardMaterial({color:0x3a3350,roughness:.9})); fl.rotation.x=-Math.PI/2; fl.receiveShadow=true; s.add(fl);
const cam=new T.PerspectiveCamera(32,1,.1,60); const oc=new OrbitControls(cam,r.domElement); oc.enablePan=false; oc.enableZoom=false; oc.minPolarAngle=.9; oc.maxPolarAngle=1.5; oc.target.set(0,.72,0); oc.enableDamping=true; cam.position.set(-1.6,2.0,8);
const LOOP={Idle:1,Hop:1,Disguise:1}; let cur=null, all={}, idle=0, token=0;
function size(){const w=innerWidth,h=innerHeight; r.setSize(w,h,false); cam.aspect=w/h; cam.fov=w<h?46:32; cam.updateProjectionMatrix()} addEventListener('resize',size); size();
async function get(n){ if(all[n])return all[n]; const b=Uint8Array.from(atob(P[n].glb),c=>c.charCodeAt(0)).buffer; const g=await new GLTFLoader().parseAsync(b,''); g.scene.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true;o.frustumCulled=false}});
 const m=new T.AnimationMixer(g.scene),a={}; g.animations.forEach(c=>{const x=m.clipAction(c); if(!LOOP[c.name]){x.setLoop(T.LoopOnce);x.clampWhenFinished=true} a[c.name]=x}); a.Disguise.play(); m.update(0); g.scene.updateMatrixWorld(true);
 const bx=new T.Box3().setFromObject(g.scene,true),q=bx.getSize(new T.Vector3()),k=2.0/Math.max(q.x,q.y,q.z*.9); const w=new T.Group(); g.scene.scale.setScalar(k); w.add(g.scene);
 const o={w,m,a,now:'Disguise',awake:false}; m.addEventListener('finished',e=>{const n=e.action.getClip().name; if(n=='Hide'){o.awake=false;to(o,'Disguise',0)} else if(n!='Death') to(o,'Idle',.12); ui()}); return all[n]=o}
function to(o,n,f=.12){ if(o.now==n&&LOOP[n])return; const a=o.a[o.now],b=o.a[n]; b.reset().play(); if(a!==b) f?b.crossFadeFrom(a,f,false):a.stop(); o.now=n; if(n!='Disguise'&&n!='Hide')o.awake=true; idle=0; ui()}
function ui(){ if(!cur)return; $('#tip').textContent=cur.awake?'It is awake. Click it again':'Looks normal. Click it'; document.querySelectorAll('#clips button').forEach(b=>b.classList.toggle('on',b.dataset.c==cur.now)) }
async function pick(n){ const t=++token; const o=await get(n); if(t!=token)return; if(cur)s.remove(cur.w); cur=o; s.add(o.w); Object.values(o.a).forEach(a=>a.stop()); o.a.Disguise.reset().play(); o.now='Disguise'; o.awake=false; document.querySelectorAll('#props button').forEach(b=>b.classList.toggle('on',b.dataset.p==n)); ui() }
function poke(){ if(!cur)return; to(cur,cur.now=='Disguise'?'Wake':cur.now=='Death'?'Wake':'Chomp') }
let dn=null; r.domElement.addEventListener('pointerdown',e=>dn=[e.clientX,e.clientY]); r.domElement.addEventListener('pointerup',e=>{ if(dn&&Math.hypot(e.clientX-dn[0],e.clientY-dn[1])<8)poke(); dn=null });
for(const n in P){const b=document.createElement('button'); b.textContent=P[n].label; b.dataset.p=n; b.onclick=()=>pick(n); $('#props').append(b)}
for(const c of ['Disguise','Wake','Idle','Hop','Chomp','Hurt','Hide','Death']){const b=document.createElement('button'); b.textContent=c; b.dataset.c=c; b.onclick=()=>to(cur,c); $('#clips').append(b)}
const ck=new T.Clock(); function frame(){const d=Math.min(ck.getDelta(),.05); if(cur)cur.m.update(d); oc.update(); r.render(s,cam); requestAnimationFrame(frame)}
pick(Object.keys(P)[0]).then(()=>{window.ready=1;$('#load').remove()}); frame(); window.poke=poke; window.pick=pick;
