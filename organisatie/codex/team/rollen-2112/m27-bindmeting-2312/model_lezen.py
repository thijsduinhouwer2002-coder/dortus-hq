"""Leest botnamen, objecten en puntentellingen uit .glb, .vrm en .blend zonder Blender (alleen voor de test)."""
import sys, struct, json, gzip, io
def glb(p):
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n])
    N=j['nodes']; sk=j.get('skins',[])
    pts=0;ms=[]
    for i,x in enumerate(N):
        if 'mesh' in x:
            c=sum(j['accessors'][pr['attributes']['POSITION']]['count'] for pr in j['meshes'][x['mesh']]['primitives'])
            ms.append((x.get('name'),c,'skin' in x))
    js=[N[i].get('name') for s_ in sk for i in s_['joints']]
    return dict(skins=len(sk),bones=len(js),meshes=ms,namen=js)
def blend(p):
    b=open(p,'rb').read()
    if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    elif b[:4]==b'\x28\xb5\x2f\xfd':
        import zstandard
        b=zstandard.ZstdDecompressor().stream_reader(io.BytesIO(b),read_across_frames=True).read()
    if b[:7]!=b'BLENDER': return 'geen blend'
    nieuw=b[7:9]==b'17'
    ps=8
    if nieuw: ver=b[13:17]; pos=17
    else:
        ps=8 if b[7:8]==b'-' else 4; ver=b[9:12]; pos=12
    e='<' if nieuw or b[8:9]==b'v' else '>'
    bl=[]
    while True:
        code=b[pos:pos+4]
        if nieuw: sd,old,ln,cnt=struct.unpack('<iqqq',b[pos+4:pos+32]); h=32
        else:
            f=e+('iQii' if ps==8 else 'iIii'); h=4+struct.calcsize(f); ln,old,sd,cnt=struct.unpack(f,b[pos+4:pos+h])
        if code==b'ENDB': break
        bl.append((code.strip(b'\0').decode(),pos+h,ln,sd,cnt,old)); 
        if code==b'DNA1': dna=b[pos+h:pos+h+ln]
        pos+=h+ln
    q=0
    def lst(tag):
        nonlocal q
        q=dna.index(tag,q)+4; n=struct.unpack(e+'i',dna[q:q+4])[0]; q+=4; r=[]
        for _ in range(n):
            z=dna.index(b'\0',q); r.append(dna[q:z].decode()); q=z+1
        return r
    names=lst(b'NAME'); types=lst(b'TYPE')
    q=dna.index(b'TLEN',q)+4; tl=struct.unpack(e+f'{len(types)}h',dna[q:q+2*len(types)]); q+=2*len(types)
    q=dna.index(b'STRC',q)+4; n=struct.unpack(e+'i',dna[q:q+4])[0]; q+=4; st=[]
    for _ in range(n):
        t,c=struct.unpack(e+'hh',dna[q:q+4]); q+=4; fl=[]
        for _ in range(c): fl.append(struct.unpack(e+'hh',dna[q:q+4])); q+=4
        st.append((types[t],fl))
    def off(sn):
        fl=next(f for t,f in st if t==sn); o=0; r={}
        for t,nm in fl:
            N=names[nm]; m=1
            import re
            for x in re.findall(r'\[(\d+)\]',N): m*=int(x)
            s=(ps if N[0] in '*(' else tl[t])*m
            r[N]=(o,s); o+=s
        return r
    B=off('Bone'); OB=off('Object'); ME=off('Mesh')
    nk=next(k for k in B if k.startswith('name[')); 
    data={old:(p0,sd) for c,p0,ln,sd,cnt,old in bl}
    def ptr(o,p0): 
        return struct.unpack(e+('Q' if ps==8 else 'I'),b[p0+o:p0+o+ps])[0]
    bones={}; 
    for c,p0,ln,sd,cnt,old in bl:
        if st[sd][0]=='Bone' and c=='DATA':
            sz=ln//cnt
            for i in range(cnt):
                o,s=B[nk]; nm=b[p0+i*sz+o:p0+i*sz+o+s].split(b'\0')[0].decode('utf8','replace')
                fl=struct.unpack(e+'i',b[p0+i*sz+B['flag'][0]:p0+i*sz+B['flag'][0]+4])[0]
                hd=struct.unpack(e+'3f',b[p0+i*sz+B['arm_head[3]'][0]:][:12])
                bones[old+i*sz]=(nm,ptr(B['*parent'][0]+i*sz,p0),not fl&(1<<12),[round(x,2) for x in hd])
    obs=[]
    for c,p0,ln,sd,cnt,old in bl:
        if c=='OB':
            nm=b[p0+ps*(4 if any(k=='*lib' for k in off('ID')) else 3):][:0]
            I=off('ID'); ik=next(k for k in I if k.startswith('name[')); nm=b[p0+I[ik][0]:p0+I[ik][0]+I[ik][1]].split(b'\0')[0].decode('utf8','replace')
            ty=struct.unpack(e+'h',b[p0+OB['type'][0]:][:2])[0]
            d=ptr(OB['*data'][0],p0); v=None;dv=None
            if ty==1 and d in data:
                m0=data[d][0]; tk='totvert' if 'totvert' in ME else 'verts_num'; v=struct.unpack(e+'i',b[m0+ME[tk][0]:][:4])[0]
            obs.append((nm,ty,v))
    mods=[st[sd][0] for c,p0,ln,sd,cnt,old in bl if st[sd][0].endswith('ModifierData') and c=='DATA']
    from collections import Counter
    return dict(ver=ver,obs=[(n,v) for n,t,v in obs if t==1],arm=[n for n,t,v in obs if t==25],mods=dict(Counter(mods)),dvert=sum(cnt for c,p0,ln,sd,cnt,old in bl if st[sd][0]=='MDeformVert'),bones=[(n,bones[p][0] if p in bones else None,d,h) for n,p,d,h in bones.values()])
