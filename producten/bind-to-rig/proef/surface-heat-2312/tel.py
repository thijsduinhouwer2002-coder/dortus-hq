import json,statistics as st,sys
sys.path.insert(0,'/tmp/w/run'); import maat
F=json.load(open('/tmp/w/run/figuren.json')); U={f['id']:json.load(open(f'/tmp/w/uit/{f["id"]}.json')) for f in F}
R=['automatisch','splitsen','voxelkopie','surface_heat','surface_heat_zonder_hulpbotten','click_bind']
print('status',{k:u.get('reden') for k,u in U.items() if u['status']!='KLAAR'})
print('id punten soort | fout/rek/pp/tijd per manier: AW split voxel SHD SHDz CB | tegen SHD, SHDz, voxel, beste')
T={}
def besteg(r,n):
    b=n[0]
    for x in n[1:]:
        if maat.vergelijk(r[x],r[b])>0:b=x
    return b
def oord(r,x):
    v=maat.vergelijk(r['click_bind'],r[x])
    if v>0 and not maat.bruikbaar(r['click_bind']): v=0
    return {1:'WINST',0:'gelijk',-1:'VERLIES'}[v]
for f in F:
    u=U[f['id']]
    if u['status']!='KLAAR': continue
    r=u['routes']
    c=lambda x:x['geweigerd'][:40] if 'geweigerd' in x else f"{'LEEG ' if maat.mislukt(x) else ''}{x['fout_pct']:.0f}/{x['rek_extra_pct']:.0f}/{x['pp']:.0f}/{x['tijd_s']:.1f}"
    b3=besteg(r,['automatisch','splitsen','surface_heat']); b4=besteg(r,['automatisch','splitsen','surface_heat','voxelkopie'])
    o=dict(shd=oord(r,'surface_heat'),shdz=oord(r,'surface_heat_zonder_hulpbotten'),voxel=oord(r,'voxelkopie'),best3=oord(r,b3),best4=oord(r,b4),aw=oord(r,'automatisch'))
    T[f['id']]=(f,o,r)
    print(f['id'],u['punten'],f['soort'],'|',' '.join(c(r[x]) for x in R),'|',*o.values(),b4)
for k in ('shd','shdz','voxel','best3','best4','aw'):
    for nm,sel in (('alles',lambda f:1),('bekend',lambda f:f['groep']=='bekend'),('nieuw',lambda f:f['groep']=='nieuw')):
        o=[t[1][k] for t in T.values() if sel(t[0])]; print(k,nm,{x:o.count(x) for x in('WINST','gelijk','VERLIES')},end=' ')
    print()
def tab(ids,naam):
    print(naam,len(ids))
    for x in R:
        rr=[T[i][2][x] for i in ids]; ok=[r for r in rr if 'geweigerd' not in r]
        g=lambda k:(round(st.mean([r.get(k,0) if 'geweigerd' not in r else 0 for r in rr]),1),round(st.median([r[k] for r in ok]),2))
        print('  ',x.ljust(32),'mislukt',sum(maat.mislukt(r) for r in rr),'bruikbaar',sum(maat.bruikbaar(r) for r in rr),'pp',g('pp'),'tv',g('tv'),'fout',g('fout_pct'),'rek',g('rek_extra_pct'),'tijd',g('tijd_s'))
tab(list(T),'ALLES')
for s in sorted({f['soort'] for f in F}): tab([i for i in T if T[i][0]['soort']==s],s)
mx=[i for i in T if 'Mixamo' in T[i][0]['maker'] or 'mremireh' in T[i][0]['maker']]
tab(mx,'Mixamo'); tab([i for i in T if i not in mx],'zonder Mixamo')
import random; random.seed(1)
d=[T[i][2]['click_bind']['pp']-T[i][2]['surface_heat']['pp'] for i in T]
bs=sorted(st.mean(random.choices(d,k=len(d))) for _ in range(5000)); print('pp CB-SHD',round(st.mean(d),1),bs[125],bs[4875],'hoger',sum(x>0 for x in d),len(d))
d=[T[i][2]['click_bind']['pp']-T[i][2]['surface_heat_zonder_hulpbotten']['pp'] for i in T]; print('pp CB-SHDz',round(st.mean(d),1),sum(x>0 for x in d))
