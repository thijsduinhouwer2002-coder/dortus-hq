import json,os,sys,collections
sys.path.insert(0,'/tmp/w/run');import maat
A=json.load(open('figuren.json'));B=json.load(open('/tmp/w/agent-fig3/figuren3.json'));C=json.load(open('/tmp/w/agent-fig4/figuren4.json'))
S=[('30 eerste',A,'/tmp/w/uit'),('34 tweede',B,'/tmp/w/uitX'),('34 laatste',C,'/tmp/w/uitZ')]
def laad(d,i):
    r=json.load(open(f'{d}/{i}.json'))['routes']
    if d.endswith('/uit'):
        r['click_bind_024']=r.pop('click_bind'); j=json.load(open(f'/tmp/w/uit64/{i}.json'))['routes'];r['click_bind_025']=j['auto'];n=json.load(open(f'/tmp/w/uit64n/{i}.json'))['routes'];r['nieuw']=n['auto']
    elif d.endswith('X'):
        r['click_bind_025']=r.pop('click_bind');r['nieuw']=json.load(open(f'/tmp/w/uit64n/{i}.json'))['routes']['auto']
    else: r['nieuw']=r.pop('click_bind')
    return r
G=[(nm,f,laad(d,f['id'])) for nm,F,d in S for f in F]
def scheef(a,b):
    v=maat.vergelijk(a,b);return 0 if v>0 and not maat.bruikbaar(a) else v
def zelfde(a,b):
    v=maat.vergelijk(a,b)
    return 0 if (v>0 and not maat.bruikbaar(a)) or (v<0 and not maat.bruikbaar(b)) else v
kaal=maat.vergelijk
def t(L,a,b,r): return '%d/%d/%d'%tuple(sum(r(x[a],x[b])==v for x in L) for v in(1,0,-1))
if __name__=='__main__':
    groepen=[(nm,[x for n,f,x in G if n==nm]) for nm,_,_ in S]
    groepen+=[('64',[x for n,f,x in G if n!='34 laatste']),('98',[x for n,f,x in G]),('laatste stijf',[x for n,f,x in G if n=='34 laatste' and f['stijf']]),('laatste ander',[x for n,f,x in G if n=='34 laatste' and not f['stijf']])]
    for nm,L in groepen:
        print('\n##',nm,len(L),'bruikbaar',{m:sum(maat.bruikbaar(x[m]) for x in L) for m in('automatisch','splitsen','voxelkopie','surface_heat','click_bind_024','click_bind_025','nieuw')})
        for c in('click_bind_024','click_bind_025','nieuw'):
            for b in('surface_heat','automatisch','voxelkopie','splitsen'): print('  ',c,'tegen',b.ljust(13),'oud(scheef)',t(L,c,b,scheef),'| zelfde regel',t(L,c,b,zelfde),'| zonder regel',t(L,c,b,kaal))
