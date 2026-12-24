'use strict'
// Lichtlaag: maakt van de kale scene (640x360) en het eigen licht (emi) het eindbeeld.
// Volgorde: relief, licht, samenstellen, gloed, mist, eindbeeld op schermmaat. Zonder WebGL2: terugval met Canvas2D.
// Sfeerknoppen in H.env: ambient, sky, fog, fogAmt, grade en (mag weg) bloom, relief, water, rays, dust, moon{x,y}, sat, contrast, vignette, floor.
;(() => {
  const W = 640, HH = 360, MAX = 72, manual = H.q.has('manual'), force2d = H.q.get('gl') === '2d'
  const DEF = { bloom: 1, relief: 1, water: .55, rays: .5, dust: .6, sat: 1.03, contrast: 1, vignette: .3, floor: .3 }
  let canvas, gl, P, T, F, hdr, vao, quad, inst, noiseTex, lost = false, two = null, ro = null, needSize = true, cssW = 1280, cssH = 720
  const buf = new Float32Array(MAX * 8), info = { mode: '', quality: '', hdr: false, ms: 0, frame: 0 }

  // ---------- schaduwprogramma's (alle beelden staan met y naar beneden, alleen het eindbeeld draait om)
  const HEAD = '#version 300 es\nprecision highp float;precision highp int;\n'
  const VS = HEAD + 'in vec2 q;out vec2 uv;void main(){uv=q;gl_Position=vec4(q*2.-1.,0.,1.);}'
  const RELIEF = `in vec2 uv;out vec4 o;uniform sampler2D scene;
float h(ivec2 p){vec3 c=texelFetch(scene,clamp(p,ivec2(0),ivec2(639,359)),0).rgb;return dot(c,vec3(.35,.5,.15));}
void main(){ivec2 p=ivec2(gl_FragCoord.xy);
float l=h(p-ivec2(1,0)),r=h(p+ivec2(1,0)),u=h(p-ivec2(0,1)),d=h(p+ivec2(0,1)),L=h(p-ivec2(3,0)),R=h(p+ivec2(3,0)),U=h(p-ivec2(0,3)),D=h(p+ivec2(0,3));
vec2 n=vec2(l-r,u-d)*2.4+vec2(L-R,U-D)*1.1;n/=max(1.,length(n));o=vec4(n*.5+.5,0.,1.);}`
  const LVS = HEAD + `in vec2 q;in vec4 a;in vec4 b;out vec2 pos;flat out vec4 A;flat out vec4 B;flat out vec2 band;uniform float grow;
void main(){A=vec4(a.xy,a.z*grow,a.w);B=b;
// steen houdt licht tegen: een fakkel in een gang schijnt maar zwak door naar de gang eronder
band=vec2(-99.,460.);if(a.y<92.)band=vec2(-99.,100.);else if(a.x>=486.)band=vec2(100.,304.);else if(a.x>68.){for(int i=0;i<3;i++){float f=160.+68.*float(i);if(a.y<=f+4.&&a.y>f-56.)band=vec2(f-51.,f+7.);}}
pos=A.xy+(q*2.-1.)*A.z;gl_Position=vec4(pos/vec2(640.,360.)*2.-1.,0.,1.);}`
  const LFS = `in vec2 pos;flat in vec4 A;flat in vec4 B;flat in vec2 band;out vec4 o;uniform sampler2D nrm;uniform float relief,K;
void main(){vec2 d=A.xy-pos;float r=dot(d,d)/(A.z*A.z);if(r>1.)discard;float f=(1.-r);f=f*f/(1.+2.2*r);
float out1=max(band.x-pos.y,pos.y-band.y);f*=mix(1.,.16,smoothstep(0.,16.,out1));
if(relief>0.){vec2 n=texture(nrm,pos/vec2(640.,360.)).xy*2.-1.;float k=dot(n,normalize(d+vec2(.01)))*smoothstep(0.,.02,r);f*=clamp(1.+relief*k*1.5,.3,2.4);}
o=vec4(B.rgb*A.w*f*K,1.);}`
  const COMP = `in vec2 uv;out vec4 o;uniform sampler2D scene,emi,light;uniform vec3 amb,sky,fogc;uniform float t,K,hi,water,dust;uniform vec3 pud[6];
const vec2 S=vec2(640.,360.);
float bayer(ivec2 p){int x=p.x&3,y=p.y&3;int v=((x^y)&1)*8+(y&1)*4+(((x^y)>>1)&1)*2+((y>>1)&1);return (float(v)+.5)/16.;}
float hash(vec2 p){p=fract(p*vec2(.1031,.1130));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
vec3 base(vec2 p){float k=smoothstep(86.,112.,p.y);vec3 c=mix(sky,amb,k);
// maanlicht valt een eind de schacht in
float s=smoothstep(30.,40.,p.x)*(1.-smoothstep(64.,74.,p.x))*(1.-smoothstep(92.,230.,p.y))*k;return c+sky*s*.35;}
vec3 lit(vec2 p,vec2 off){ivec2 i=ivec2(clamp(p,vec2(0.),S-1.));vec3 s=texelFetch(scene,ivec2(clamp(p+off,vec2(0.),S-1.)),0).rgb;
vec3 l=texelFetch(light,i,0).rgb/K;float m=max(l.r,max(l.g,l.b));
if(m>.002){float v=sqrt(m)*7.,qv=floor(v+.5+(bayer(i)-.5)*.75)/7.;l*=mix(1.,qv*qv/m,p.y<90.?.25:.6);}
l/=1.+max(0.,m-.9)*.55;vec3 L=base(p)+l;return s*L+s*s*l*.12;}
void main(){vec2 p=floor(gl_FragCoord.xy);vec2 off=vec2(0.);
if(hi>0.&&p.y>92.){vec3 a=texture(emi,(p+vec2(.5,8.5))/S).rgb+texture(emi,(p+vec2(.5,17.5))/S).rgb*.7;float w=clamp(a.r-a.b*1.4-.45,0.,1.);
off.x=floor(sin(p.y*.55-t*9.+p.x*.08)*w*1.6+.5);}
vec3 c=lit(p,off);vec4 e=texelFetch(emi,ivec2(p),0);
// voorgrond staat als bijna zwart in emi: die spiegelt niet
bool fg=e.a>.99&&max(e.r,max(e.g,e.b))<.045;
if(hi>0.&&p.x<486.&&p.y>=159.&&p.y<302.){for(int i=0;i<6;i++){vec3 q=pud[i];float d=p.y-q.y;if(d<0.||d>4.||q.z<=0.)continue;float w=abs(p.x-q.x)/(q.z-abs(d-2.)*2.5);if(w<1.){
vec2 r=vec2(p.x+floor(sin(d*2.+t*2.+p.x*.3)*.8+.5),q.y-2.-d*4.);vec3 m=lit(r,vec2(0.))+texelFetch(emi,ivec2(r),0).rgb*.9;c=mix(c*.55,m*vec3(.85,.95,1.1)+fogc*.06,.72)+(d<1.?.10:0.)*(fogc+.3);}}}
if(hi>0.&&p.y>306.&&!fg){float d=p.y-306.,rip=sin(p.y*1.1+t*1.7)*.8+sin(p.y*.45-t*2.3+p.x*.02)*1.2;
vec2 r=vec2(p.x+floor(rip*(.6+d*.07)+.5),306.-d*1.5);vec3 m=lit(r,vec2(0.))+texelFetch(emi,ivec2(clamp(r,vec2(0.),S-1.)),0).rgb*.9;
float g=smoothstep(.93,1.,sin(p.x*.11+sin(p.y*.8+t*.9)*2.5+t*.4)*sin(p.y*1.7-t*.8))*(1.-d/60.);
c=mix(c,m*mix(vec3(.75,.85,1.),fogc+.45,.35),water*(1.-d*.009))+(amb+m*.6)*g*.35*water;}
if(dust>0.&&p.y>96.){vec2 q=p+vec2(t*5.+sin(t*.5+p.y*.03)*4.,-t*3.),c0=floor(q/vec2(30.,26.)),f=q-c0*vec2(30.,26.);float a=hash(c0);
vec2 at=floor(vec2(3.+a*24.,3.+hash(c0+7.)*20.));if(all(equal(floor(f),at))){vec3 l=texelFetch(light,ivec2(p),0).rgb/K;c+=(l*.5+fogc*.1)*dust*(.5+.5*sin(t*1.3+a*40.));}}
o=vec4((c+e.rgb)*K,e.a);}`
  const BRIGHT = `in vec2 uv;out vec4 o;uniform sampler2D comp,emi;uniform float K;
void main(){vec2 d=.5/vec2(640.,360.);vec3 e=vec3(0.),c=vec3(0.);for(int i=0;i<4;i++){vec2 u=uv+vec2(i&1,i>>1)*d*2.-d;e+=texture(emi,u).rgb;c+=texture(comp,u).rgb;}
e*=.25;c*=.25/K;float m=max(c.r,max(c.g,c.b));o=vec4((e*.8+c*clamp((m-.95)*1.2,0.,1.)*(uv.y<.255?.18:.5))*K,1.);}`
  const DOWN = `in vec2 uv;out vec4 o;uniform sampler2D src;uniform vec2 px;
void main(){vec3 c=texture(src,uv).rgb*4.;for(int i=0;i<4;i++)c+=texture(src,uv+(vec2(i&1,i>>1)*2.-1.)*px).rgb;o=vec4(c*.125,1.);}`
  const UP = `in vec2 uv;out vec4 o;uniform sampler2D src;uniform vec2 px;uniform float k;
void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++)c+=texture(src,uv+(vec2(i&1,i>>1)*2.-1.)*px*.5).rgb*2.;
c+=texture(src,uv+vec2(px.x,0.)).rgb+texture(src,uv-vec2(px.x,0.)).rgb+texture(src,uv+vec2(0.,px.y)).rgb+texture(src,uv-vec2(0.,px.y)).rgb;o=vec4(c/12.*k,1.);}`
  const MIST = `in vec2 uv;out vec4 o;uniform sampler2D noise,glow;uniform vec3 amb,sky,fogc;uniform vec2 moon;uniform float t,K,amt,rays;
float n(vec2 p){return texture(noise,p).r;}
void main(){vec2 p=uv*vec2(640.,360.);vec3 g=texture(glow,uv).rgb/K;
float a=n(p*vec2(.0021,.0052)+vec2(t*.006,t*.0012)),b=n(p*vec2(.0047,.0102)+vec2(-t*.011,a*.12)),c=n(p*vec2(.0013,.0034)+vec2(-t*.0035,.4)),m=smoothstep(.38,.72,a*.5+b*.3+c*.35);
// koude lucht zakt: per gang dikker boven de vloer, in de schatzaal over de hele hoogte
float lane=mod(p.y-92.,68.)/68.,pool=p.x>486.?smoothstep(200.,300.,p.y):mix(smoothstep(120.,300.,p.y)*.6,lane*lane*(3.-2.*lane),smoothstep(62.,72.,p.x));
float under=smoothstep(92.,116.,p.y),d=(m*(.25+pool)+pool*pool*.18)*under;
float over=(1.-smoothstep(88.,100.,p.y))*smoothstep(58.,88.,p.y)*m*.8;
vec3 f=fogc*(amb+.42)+g*.45;float A=amt/(1.+amt*1.6),al=min(.34,A*(d*1.9+over*1.3));
vec3 col=f*al*1.45+g*(.1+m*1.2)*under*(.03+A*.55);
if(rays>0.){vec2 v=p-moon;float an=atan(v.x,v.y+40.),r=n(vec2(an*.9+t*.004,.13))*.6+n(vec2(an*2.3-t*.007,.71))*.4;r=smoothstep(.45,.75,r)*smoothstep(10.,60.,length(v))*(1.-smoothstep(120.,520.,length(v)));
float air=1.-smoothstep(84.,98.,p.y);
float sh=smoothstep(34.,42.,p.x-(p.y-92.)*.05)*(1.-smoothstep(58.,70.,p.x-(p.y-92.)*.05))*smoothstep(86.,96.,p.y)*(1.-smoothstep(110.,270.,p.y))*(.5+m*.6);
col+=(sky*.6+vec3(.12,.16,.26))*(r*air*.22+sh*.2)*rays;}
o=vec4(col*K,al);}`
  const FINAL = `in vec2 uv;out vec4 o;uniform sampler2D comp,bloomT,mist;uniform vec2 res,shake;uniform vec3 grade,flashC,fogc,wave;uniform float K,bloom,hi,sat,con,vig,flash,t;uniform vec3 cam;
const vec2 S=vec2(640.,360.);
void main(){vec2 u=vec2(uv.x,1.-uv.y);vec2 c0=u-.5;vec2 p=cam.yz+(u*S-cam.yz)/cam.x+shake;
if(wave.z>=0.){vec2 d=p-wave.xy;float l=length(d),r=wave.z*300.,w=1.-smoothstep(0.,26.,abs(l-r));p-=d/max(l,1.)*w*9.*(1.-wave.z)*(1.-wave.z);}
// scherpe pixels met een randje van precies een schermpixel
vec2 s=max(res/S*cam.x,vec2(1.)),i=floor(p-.5),f=clamp((p-.5-i-.5)*s+.5,0.,1.),k=(i+f+.5)/S;
vec4 a=texture(comp,k);vec3 c=a.rgb/K;vec2 pu=p/S;
if(hi>0.){vec4 m=texture(mist,pu);float q=1.-.65*a.a;c=c*(1.-m.a*q)+m.rgb/K*q;}
c+=texture(bloomT,pu).rgb/K*bloom;
// kleur: schaduw koel, licht warm, dan de kleur van het hoofdstuk
float l=dot(c,vec3(.3,.55,.15));c=mix(vec3(l),c,sat);
float sh=1.-smoothstep(0.,.4,l),li=smoothstep(.45,1.1,l);c+=(fogc-dot(fogc,vec3(.333)))*sh*.07+vec3(.015,.012,.03)*sh;c*=mix(vec3(1.),vec3(1.05,1.,.93),li);
c*=grade;c=max(c,0.);c=mix(c,c*c*(3.-2.*min(c,vec3(1.))),.22*con*step(c,vec3(1.)));
c=mix(c,.82+(c-.82)/(1.+(c-.82)/.2),step(.82,c));
float v=dot(c0*vec2(1.,.9),c0*vec2(1.,.9));c*=1.-vig*smoothstep(.12,.5,v);
c+=flashC*flash*.55;
float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));o=vec4(c+(n-.5)/255.,1.);}`

  // ---------- WebGL hulpjes
  const program = (vs, fs) => {
    const p = gl.createProgram()
    for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, HEAD + fs]]) {
      const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x)
      if (!gl.getShaderParameter(x, gl.COMPILE_STATUS) && !gl.isContextLost()) throw Error('shader ' + gl.getShaderInfoLog(x))
      gl.attachShader(p, x)
    }
    gl.bindAttribLocation(p, 0, 'q'); gl.bindAttribLocation(p, 1, 'a'); gl.bindAttribLocation(p, 2, 'b'); gl.linkProgram(p)
    if (!gl.getProgramParameter(p, gl.LINK_STATUS) && !gl.isContextLost()) throw Error('link ' + gl.getProgramInfoLog(p))
    const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS) || 0
    gl.useProgram(p); let unit = 0; const samplers = {}
    for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); if (a.type === gl.SAMPLER_2D) { samplers[a.name] = unit; gl.uniform1i(u[a.name], unit++) } }
    return { p, u, samplers }
  }
  const texture = (w, h, filter, float, wrap) => {
    const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t)
    gl.texStorage2D(gl.TEXTURE_2D, 1, float ? gl.RGBA16F : gl.RGBA8, w, h)
    for (const [k, v] of [['MIN_FILTER', filter], ['MAG_FILTER', filter], ['WRAP_S', wrap || gl.CLAMP_TO_EDGE], ['WRAP_T', wrap || gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, gl['TEXTURE_' + k], v)
    return t
  }
  const target = (w, h, float = hdr) => {
    const t = texture(w, h, gl.LINEAR, float), f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f)
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0)
    return { t, f, w, h, ok: gl.checkFramebufferStatus(gl.FRAMEBUFFER) === gl.FRAMEBUFFER_COMPLETE }
  }
  const makeNoise = () => { // naadloze wolkenruis, een keer gemaakt
    const N = 128, r = H.rng(77), a = new Float32Array(N * N), d = new Uint8Array(N * N * 4)
    let amp = 1, sum = 0
    for (let c = 4; c <= 64; c *= 2, amp *= .55) {
      const g = Float32Array.from({ length: c * c }, r); sum += amp
      for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
        const fx = x / N * c, fy = y / N * c, ix = fx | 0, iy = fy | 0, u = H.ease(fx - ix), v = H.ease(fy - iy), jx = (ix + 1) % c, jy = (iy + 1) % c
        a[y * N + x] += amp * H.lerp(H.lerp(g[iy * c + ix], g[iy * c + jx], u), H.lerp(g[jy * c + ix], g[jy * c + jx], u), v)
      }
    }
    let lo = 9, hi = -9; for (const v of a) { lo = Math.min(lo, v); hi = Math.max(hi, v) }
    a.forEach((v, i) => { d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = (v - lo) / (hi - lo) * 255; d[i * 4 + 3] = 255 })
    const t = texture(N, N, gl.LINEAR, false, gl.REPEAT); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, N, N, gl.RGBA, gl.UNSIGNED_BYTE, d); return t
  }
  const build = () => {
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false)
    hdr = !!(gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'))
    if (hdr && !target(4, 4, true).ok) hdr = false
    info.hdr = hdr
    P = { relief: program(VS, RELIEF), light: program(LVS, LFS), comp: program(VS, COMP), bright: program(VS, BRIGHT), down: program(VS, DOWN), up: program(VS, UP), mist: program(VS, MIST), final: program(VS, FINAL) }
    T = { scene: texture(W, HH, gl.LINEAR), emi: texture(W, HH, gl.LINEAR) }
    F = { nrm: target(W, HH, false), light: target(W, HH), glow: target(160, 90), comp: target(W, HH), mist: target(320, 180), b: [target(320, 180), target(160, 90), target(80, 45), target(40, 23)] }
    noiseTex = makeNoise()
    vao = gl.createVertexArray(); gl.bindVertexArray(vao)
    quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW)
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0)
    inst = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, inst); gl.bufferData(gl.ARRAY_BUFFER, buf.byteLength, gl.DYNAMIC_DRAW)
    for (const i of [1, 2]) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 32, (i - 1) * 16); gl.vertexAttribDivisor(i, 1) }
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.clearColor(0, 0, 0, 1)
  }
  const run = (pr, to, tex, uni, blend, n) => {
    gl.useProgram(pr.p); gl.bindFramebuffer(gl.FRAMEBUFFER, to ? to.f : null); gl.viewport(0, 0, to ? to.w : canvas.width, to ? to.h : canvas.height)
    for (const k in tex) if (k in pr.samplers) { gl.activeTexture(gl.TEXTURE0 + pr.samplers[k]); gl.bindTexture(gl.TEXTURE_2D, tex[k]) }
    for (const k in uni) { const l = pr.u[k], v = uni[k]; if (l) { if (typeof v === 'number') gl.uniform1f(l, v); else if (v.length === 2) gl.uniform2f(l, v[0], v[1]); else if (v.length > 3) gl.uniform3fv(l, v); else gl.uniform3f(l, v[0], v[1], v[2]) } }
    if (blend) { gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE) } else gl.disable(gl.BLEND)
    if (n === undefined) gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); else { gl.clear(gl.COLOR_BUFFER_BIT); if (n) gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, n) }
  }

  // ---------- sfeer: vloeiend van het ene naar het andere hoofdstuk
  const MOON = { crypt: [446, 31], fungal: [236, 22], frost: [566, 20], forge: [440, 30], moon: [404, 50] } // waar 20-sky.js de maan tekent
  const grey = (c, k, m) => { const l = c[0] * .3 + c[1] * .55 + c[2] * .15; return c.map(v => H.lerp(v, l, k) * m) }
  let env = null, envT = 0
  // sfeer per moment: voorbereiden warm en rustig, nacht koeler en donkerder, baasnacht een eigen kleur, twist 'dark' echt donker
  const BOSS = { crypt: [1.08, .97, .90], fungal: [1.05, .91, 1.12], frost: [.90, 1.01, 1.12], forge: [1.13, .93, .86], moon: [1.10, .91, 1.08] }, mood = { night: 0, dark: 0, boss: 0 }, puds = new Float32Array(18)
  const tint = src => {
    const S = H.S, ph = S?.phase, live = ph === 'night', b = H.biome(), warm = ph === 'prep' ? 1 : 0, boss = S && (live || ph === 'prep') && (S.info?.boss || (S.heroes || []).some(h => h.boss)) ? (live ? 1 : .35) : 0
    const k = manual ? 1 : .035; mood.night += ((live ? 1 : 0) - mood.night) * k; mood.dark += ((live && S.info?.twist?.id === 'dark' ? 1 : 0) - mood.dark) * k; mood.boss += (boss - mood.boss) * k
    if (H.wereld) Object.assign(H.wereld.mood, mood)
    if (ph !== 'prep' && ph !== 'night') return
    const n = mood.night, g = BOSS[b], a = src.ambient, q = [1.10 - n * .24, 1.0 - n * .15, .90 + n * .04]
    for (let i = 0; i < 3; i++) { a[i] = a[i] * q[i] * (1 - mood.dark * .80); src.sky[i] = src.sky[i] * (1.03 - n * .13 + (i === 2 ? n * .05 : 0)) * (1 - mood.dark * .35); src.grade = src.grade.slice(); src.grade[i] *= H.lerp(warm ? [1.03, 1, .95][i] : [.985, .995, 1.02][i], g[i], mood.boss) }
    src.floor = (src.floor - .035 * n) * (1 - mood.dark * .82); src.vignette += .10 * n + .10 * mood.boss + mood.dark * .1; src.rays *= 1 + .4 * mood.boss
  }
  const readEnv = () => {
    const e = H.env, k = !env || manual ? 1 : 1 - Math.exp(-Math.min(.2, Math.max(0, H.t - envT)) * 2.5); envT = H.t
    const src = { ambient: grey(e.ambient || [.3, .27, .42], .4, .88), sky: (e.sky || [1, 1, 1]).slice(), fog: grey(e.fog || [.3, .2, .5], .25, .9), grade: e.grade || [1, 1, 1], moon: e.moon ? [e.moon.x, e.moon.y] : MOON[H.biome()] || [500, 30], fogAmt: e.fogAmt ?? .15 }
    for (const n in DEF) src[n] = e[n] ?? DEF[n]
    tint(src)
    // ondergrens: het mag donker zijn, maar je ziet altijd wie er loopt
    const lum = src.ambient[0] * .3 + src.ambient[1] * .55 + src.ambient[2] * .15, up = Math.max(1, src.floor / Math.max(.02, lum)); src.ambient = src.ambient.map(v => v * up)
    if (!env) { env = src; return }
    for (const n in src) { const v = src[n]; if (typeof v === 'number') env[n] = H.lerp(env[n], v, k); else for (let i = 0; i < v.length; i++) env[n][i] = H.lerp(env[n][i], v[i], k) }
  }
  // camera: H.gl.punch(x, y, zoom, duur) zoomt heel even in rond een punt. Wie H.camera.zoom zelf zet krijgt hetzelfde: hij zakt vanzelf terug naar 1
  const eye = { z: 1, x: 320, y: 180, t: 0, d: 1, k: 1, last: 0 }
  const punch = (x, y, k = 1.05, d = .5) => { if (!H.opts.shake || H.S?.phase === 'prep') return; if (eye.t < eye.d && eye.k > k + .01) return; Object.assign(eye, { t: 0, d, k: Math.min(1.08, k) }); H.camera.px = H.clamp(x, 60, 580) - 320; H.camera.py = H.clamp(y, 50, 310) - 180 }
  const look = () => { const c = H.camera, dt = H.clamp(H.t - eye.last, 0, .1); eye.last = H.t; if (eye.t < eye.d) { eye.t += dt; const u = Math.min(1, eye.t / eye.d); c.zoom = 1 + (eye.k - 1) * (u < .18 ? H.ease(u / .18) : 1 - H.ease((u - .18) / .82)) } else if (c.zoom > 1.0005) c.zoom = 1 + (c.zoom - 1) * Math.exp(-dt * 5); else c.zoom = 1; return H.clamp(c.zoom || 1, 1, 1.12) }
  const lights = []
  let own = 0 // vullichtjes tellen niet mee in de mist
  const gather = () => { // eigen lichten plus een zacht vullichtje op elke held en op Gloop
    lights.length = 0; for (const l of H.lights) if (l.r > 0 && l.power > 0) lights.push(l)
    own = lights.length; const S = H.S; if (!S) return lights
    // vullicht alleen waar het echt donker is: naast een fakkel is het niet nodig
    const n = lights.length, fill = (x, y, r, p) => {
      let have = 0; for (let i = 0; i < n; i++) { const l = lights[i], q = ((l.x - x) ** 2 + (l.y - y) ** 2) / (l.r * l.r); if (q < 1) have += l.power * (1 - q) ** 2 / (1 + 2.2 * q) * Math.max(l.col[0], l.col[1], l.col[2]) }
      p *= 1 - H.clamp(have * 1.1, 0, .75); if (lights.length < MAX) lights.push({ x, y, r, col: [1, .9, .76], power: p })
    }
    const dk = mood.dark
    if (S.gloop && S.phase !== 'title') { fill(S.gloop.x, S.gloop.y - 18, 60, .5); if (S.phase === 'prep' || S.phase === 'night') lights.push({ x: S.gloop.x, y: S.gloop.y - 16, r: (S.gloop.home ? 58 : 74) + dk * 34, col: [.42, 1, .62], power: (S.gloop.home ? .16 : .30) + dk * .62 + Math.sin(H.t * 2.2) * .04 }) }
    for (const h of S.heroes || []) if (h.state !== 'eaten' && h.y > 96) fill(h.x, h.y - 13, (h.boss ? 54 : 36) * (1 - dk * .35), h.boss ? 1 : 1 - dk * .62)
    return lights
  }

  // ---------- snelheid bewaken
  let last = 0, sumT = 0, cnt = 0, warm = 0, tiny = false
  const watch = () => {
    if (manual || document.hidden) { last = 0; return }
    const n = performance.now(), d = n - last; last = n
    if (d <= 0 || d > 1000 || d === n) return
    if (warm < 500) { warm += d; return } // opstarten telt niet mee
    sumT += d; cnt++
    if (sumT < 2500) return
    info.ms = sumT / cnt; sumT = cnt = 0
    if (info.ms > 24 && H.opts.quality !== 'low') { H.opts.quality = 'low'; H.opts.qualityAuto = true; warm = 0; needSize = true }
    else if (info.ms > 30 && !tiny) { tiny = true; warm = 0; needSize = true }
  }
  let wasQ = ''
  const size = low => {
    if (!needSize && wasQ === low) return
    needSize = false; wasQ = low; cssW = canvas.clientWidth || 1280; cssH = canvas.clientHeight || 720
    const d = Math.min(devicePixelRatio || 1, 2), cap = tiny ? 640 : low ? 1280 : 2560, k = Math.min(1, cap / (cssW * d))
    const w = Math.max(1, Math.round(cssW * d * k)), h = Math.max(1, Math.round(cssH * d * k))
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h }
  }
  const upload = (t, c) => { gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, W, HH, gl.RGBA, gl.UNSIGNED_BYTE, c) }

  const present3d = (scene, emi) => {
    if (lost || gl.isContextLost()) return
    const low = H.opts.quality === 'low', hi = low ? 0 : 1, K = hdr ? 1 : .45, t = H.t % 3600, cam = H.camera, ls = gather()
    size(low); gl.bindVertexArray(vao)
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); upload(T.scene, scene); upload(T.emi, emi); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false)
    const n = Math.min(MAX, ls.length)
    for (let i = 0; i < n; i++) { const l = ls[i]; buf.set([l.x, l.y, l.r, l.power, l.col[0], l.col[1], l.col[2], 0], i * 8) }
    gl.bindBuffer(gl.ARRAY_BUFFER, inst); if (n) gl.bufferSubData(gl.ARRAY_BUFFER, 0, buf, 0, n * 8)
    puds.fill(0); if (hi && H.env.puddles && H.S && H.S.phase !== 'intro') { const n = (H.S.lanesOpen || 1) * 2; for (let i = 0; i < n; i++) puds.set(H.env.puddles[i], i * 3) }
    if (hi) run(P.relief, F.nrm, { scene: T.scene }, {})
    run(P.light, F.light, { nrm: F.nrm.t }, { relief: hi * env.relief, K, grow: 1 }, true, n)
    if (hi) run(P.light, F.glow, { nrm: F.nrm.t }, { relief: 0, K, grow: 1.15 }, true, Math.min(n, own))
    run(P.comp, F.comp, { scene: T.scene, emi: T.emi, light: F.light.t }, { amb: env.ambient, sky: env.sky, fogc: env.fog, t, K, hi, 'pud[0]': puds, water: env.water, dust: hi * env.dust })
    // gloed: verkleinen en weer opstapelen
    const b = F.b, m = low ? 3 : 4
    run(P.bright, b[0], { comp: F.comp.t, emi: T.emi }, { K })
    for (let i = 1; i < m; i++) run(P.down, b[i], { src: b[i - 1].t }, { px: [1 / b[i - 1].w, 1 / b[i - 1].h] })
    for (let i = m - 1; i > 0; i--) run(P.up, b[i - 1], { src: b[i].t }, { px: [1 / b[i].w, 1 / b[i].h], k: .85 }, true)
    if (hi) run(P.mist, F.mist, { noise: noiseTex, glow: F.glow.t }, { amb: env.ambient, sky: env.sky, fogc: env.fog, moon: env.moon, t, K, amt: env.fogAmt, rays: env.rays })
    const s = H.opts.shake ? cam.shake : 0, w = cam.wave, zm = look()
    run(P.final, null, { comp: F.comp.t, bloomT: b[0].t, mist: F.mist.t }, {
      res: [canvas.width, canvas.height], shake: [Math.sin(H.t * 71) * s * .8, Math.cos(H.t * 57) * s * .7], grade: env.grade, flashC: cam.flashCol || [1, 1, 1], fogc: env.fog,
      wave: w ? [w.x, w.y, Math.min(1, w.t || 0)] : [0, 0, -1], K, bloom: env.bloom * .48, hi, cam: [zm, 320 + (cam.px || 0), 180 + (cam.py || 0)], sat: env.sat, con: env.contrast, vig: env.vignette, flash: Math.min(1, cam.flash || 0), t
    })
  }

  // ---------- terugval zonder WebGL2
  const start2d = () => {
    const c = canvas.cloneNode(false); if (gl || canvas.dataset.used) { canvas.replaceWith(c); canvas = c; H.view = c; ro?.disconnect() } // een canvas met WebGL kan geen 2d meer worden
    gl = null; canvas.width = W; canvas.height = HH; canvas.style.imageRendering = 'pixelated'
    const v = canvas.getContext('2d', { alpha: false }), lm = H.mk(320, 180), bl = H.mk(80, 45), dots = new Map()
    lm.imageSmoothingEnabled = true; bl.imageSmoothingEnabled = true
    const dot = col => {
      const q = col.map(x => Math.round(H.clamp(x, 0, 1) * 7)), k = q.join(); let d = dots.get(k); if (d) return d
      const g = H.mk(64, 64), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32), s = q.map(x => Math.round(x / 7 * 255)).join()
      for (let i = 0; i <= 8; i++) { const r = i / 8, f = (1 - r * r) ** 2 / (1 + 2.2 * r * r); gr.addColorStop(r, `rgba(${s},${f.toFixed(3)})`) }
      g.fillStyle = gr; g.fillRect(0, 0, 64, 64); if (dots.size > 200) dots.clear(); dots.set(k, g.canvas); return g.canvas
    }
    const vig = H.mk(W, HH), vg = vig.createRadialGradient(320, 170, 200, 320, 180, 400); vg.addColorStop(0, 'rgba(6,4,16,0)'); vg.addColorStop(1, 'rgba(6,4,16,.4)'); vig.fillStyle = vg; vig.fillRect(0, 0, W, HH)
    const css = (c, m = 1) => 'rgb(' + c.map(x => Math.round(H.clamp(x * m, 0, 1) * 255)).join() + ')'
    two = (scene, emi) => {
      lm.globalCompositeOperation = 'source-over'; lm.fillStyle = css(env.sky); lm.fillRect(0, 0, 320, 47); lm.fillStyle = css(env.ambient, 1.15); lm.fillRect(0, 54, 320, 126)
      for (let i = 0; i < 7; i++) { lm.fillStyle = css(env.sky.map((s, j) => H.lerp(s, env.ambient[j], (i + 1) / 8))); lm.fillRect(0, 47 + i, 320, 1) }
      lm.globalCompositeOperation = 'lighter'
      for (const l of gather()) { lm.globalAlpha = H.clamp(l.power * 1.2, 0, 1); lm.drawImage(dot(l.col), (l.x - l.r) / 2, (l.y - l.r) / 2, l.r, l.r) }
      lm.globalAlpha = 1
      const s = H.opts.shake ? H.camera.shake : 0, dx = Math.round(Math.sin(H.t * 71) * s * .8), dy = Math.round(Math.cos(H.t * 57) * s * .7)
      v.globalAlpha = 1; v.globalCompositeOperation = 'source-over'; v.imageSmoothingEnabled = false; v.drawImage(scene, dx, dy)
      v.globalCompositeOperation = 'multiply'; v.imageSmoothingEnabled = true; v.drawImage(lm.canvas, dx, dy, W, HH)
      v.globalCompositeOperation = 'lighter'; v.drawImage(emi, dx, dy)
      bl.clearRect(0, 0, 80, 45); bl.drawImage(emi, 0, 0, 80, 45); v.globalAlpha = Math.min(1, .7 * env.bloom); v.drawImage(bl.canvas, dx, dy, W, HH)
      if (H.camera.flash > 0) { v.globalAlpha = Math.min(1, H.camera.flash) * .5; v.fillStyle = css(H.camera.flashCol || [1, 1, 1]); v.fillRect(0, 0, W, HH) }
      v.globalAlpha = 1; v.globalCompositeOperation = 'source-over'; v.drawImage(vig.canvas, 0, 0)
    }
    info.mode = '2d'
  }

  const watchSize = () => { needSize = true; if (window.ResizeObserver) { ro = new ResizeObserver(() => { needSize = true }); ro.observe(canvas) } }
  H.gl = {
    info, punch,
    init(c) {
      Object.assign(H.camera, { zoom: 1, px: 0, py: 0 })
      H.on('bossSpawn', d => punch(d.h?.x ?? 60, (d.h?.y ?? 92) - 24, 1.08, 1.5)); H.on('bossDeath', d => punch(d.h?.x ?? 320, (d.h?.y ?? 200) - 24, 1.08, 1.1))
      H.on('gloopHit', d => punch(d.x ?? H.S?.gloop?.x ?? 320, (d.y ?? 200) - 14, 1.045, .35)); H.on('slam', () => { const g = H.S?.gloop; if (g) punch(g.x, g.y - 14, 1.045, .4) }); H.on('combo', d => { if (d.n >= 5) punch(d.x ?? 320, d.y ?? 180, 1.04, .4) })
      canvas = c; addEventListener('resize', () => { needSize = true })
      if (!force2d) try { gl = canvas.getContext('webgl2', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance', preserveDrawingBuffer: manual }) } catch (e) { gl = null }
      if (!gl) return start2d()
      try { build() } catch (e) { console.error('gl', e); return start2d() }
      info.mode = 'webgl2'; watchSize()
      let timer = 0
      canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); lost = true; clearTimeout(timer); timer = setTimeout(() => { if (lost) start2d() }, 4000) }) // komt hij niet terug, dan de eenvoudige versie
      canvas.addEventListener('webglcontextrestored', () => { clearTimeout(timer); if (!gl) return; try { build(); lost = false; needSize = true; last = 0 } catch (e) { console.error('gl herstel', e); start2d() } })
    },
    present(scene, emi) {
      info.frame++; readEnv(); info.quality = H.opts.quality; watch()
      if (two) two(scene, emi); else present3d(scene, emi)
    }
  }
})()
