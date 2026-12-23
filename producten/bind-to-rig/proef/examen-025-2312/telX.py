import json,statistics as st,sys,random,os
sys.path.insert(0,'/tmp/w/run'); import maat
F=json.load(open('/tmp/w/agent-fig3/figuren3.json'));D='/tmp/w/uitX/'
U={f['id']:json.load(open(D+f['id']+'.json')) for f in F if os.path.exists(D+f['id']+'.json')}
R=['automatisch','splitsen','voxelkopie','surface_heat','surface_heat_zonder_hulpbotten','click_bind_024','click_bind']
T=[(f,U[f['id']]['routes'],U[f['id']]) for f in F if f['id'] in U and U[f['id']]['status']=='KLAAR' and all(r in U[f['id']]['routes'] for r in R)]
print('geldig',len(T),'niet',[(f['id'],U.get(f['id'],{}).get('reden')) for f in F if f['id'] not in {t[0]['id'] for t in T}])
def oord(r,a,b):
    v=maat.vergelijk(r[a],r[b])
    if v>0 and not maat.bruikbaar(r[a]): v=0
    return v
def cel(x): return 'geweigerd '+x['geweigerd'][:60] if 'geweigerd' in x else f"{'LEEG ' if maat.mislukt(x) else ''}{x['fout_pct']:.0f}/{x['rek_extra_pct']:.0f}/{x['pp']:.0f}/{x['tijd_s']:.1f}"
W={1:'WINST',0:'gelijk',-1:'VERLIES'}
print('id | soort | fout/rek/goede bot/tijd:',' | '.join(R),'| 0.2.4 tegen SHD | 0.2.5 tegen SHD | 0.2.5 tegen 0.2.4 | pogingen')
for f,r,u in T: print(f['id'],'|',f['soort'],'|',' | '.join(cel(r[x]) for x in R),'|',W[oord(r,'click_bind_024','surface_heat')],'|',W[oord(r,'click_bind','surface_heat')],'|',W[maat.vergelijk(r['click_bind'],r['click_bind_024'])],'|',r['click_bind'].get('huid_pogingen'))
hard=lambda f:f['soort'] in('robot','losse stijve delen')
for nm,s in (('ALLES',lambda f:1),('HARD',hard),('ANDERS',lambda f:not hard(f)),*[(k,lambda f,k=k:f['soort']==k) for k in sorted({f['soort'] for f in F})]):
    t=[x for x in T if s(x[0])]
    if not t: continue
    c=lambda a,b:tuple(sum(oord(r,a,b)==v for _,r,_ in t) for v in(1,0,-1))
    print('\n'+nm,len(t),'winst/gelijk/verlies')
    for b in ('surface_heat','surface_heat_zonder_hulpbotten','voxelkopie','splitsen','automatisch'): print('   tegen',b,'0.2.4',c('click_bind_024',b),'0.2.5',c('click_bind',b))
    print('   0.2.5 tegen 0.2.4',tuple(sum(maat.vergelijk(r['click_bind'],r['click_bind_024'])==v for _,r,_ in t) for v in(1,0,-1)))
    for a in R:
        q=[r[a] for _,r,_ in t if 'geweigerd' not in r[a]]
        print('     ',a.ljust(31),'mislukt',sum(maat.mislukt(r[a]) for _,r,_ in t),'bruikbaar',sum(maat.bruikbaar(r[a]) for _,r,_ in t),'goede bot %.1f fout mid %.1f rek mid %.1f tijd mid %.2f'%(st.mean(x['pp'] for x in q),st.median(x['fout_pct'] for x in q),st.median(x['rek_extra_pct'] for x in q),st.median(x['tijd_s'] for x in q)))
