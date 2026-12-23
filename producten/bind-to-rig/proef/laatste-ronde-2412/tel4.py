"""Past GRENS.md toe op de uitslagen. python3 tel4.py <map met uitslagen> <figuren4.json>"""
import collections,json,os,statistics as st,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import maat
D,FF=sys.argv[1:3];F=json.load(open(FF));T=[];weg=[]
for f in F:
    p=os.path.join(D,f['id']+'.json')
    u=json.load(open(p)) if os.path.exists(p) else {}
    (T if u.get('status')=='KLAAR' else weg).append((f,u.get('routes',{})) if u.get('status')=='KLAAR' else (f['id'],u.get('status'),u.get('reden')))
def oord(r,a,b):
    v=maat.vergelijk(r[a],r[b])
    return 0 if v>0 and not maat.bruikbaar(r[a]) else v
def cel(x): return 'geweigerd' if 'geweigerd' in x else f"{'LEEG ' if maat.mislukt(x) else ''}{x['fout_pct']:.0f}/{x['rek_extra_pct']:.0f}"
W={1:'WINST',0:'gelijk',-1:'VERLIES'}
R=['automatisch','splitsen','voxelkopie','surface_heat','surface_heat_zonder_hulpbotten','click_bind_024','click_bind_025','click_bind']
print('geldig',len(T),'ongeldig',weg)
print('| figuur | maker | stijf |',' | '.join(R),'| nieuw tegen Surface Heat | herkend |')
for f,r in sorted(T,key=lambda t:(not t[0]['stijf'],t[0]['maker'])):
    print('|',f['id'],'|',f['maker'],'|','ja' if f['stijf'] else 'nee','|',' | '.join(cel(r[x]) for x in R),'|',W[oord(r,'click_bind','surface_heat')],'|',(r['click_bind'].get('delen_info') or {}).get('stijf'),'ja' if r['click_bind'].get('stijve_stukken') else 'nee','|')
S=[t for t in T if t[0]['stijf']];N=[t for t in T if not t[0]['stijf']]
c=lambda t,a,b:tuple(sum(oord(r,a,b)==v for _,r in t) for v in(1,0,-1))
for nm,t in(('stijf',S),('ander',N)):
    print('\n',nm,len(t),'winst/gelijk/verlies')
    for b in R[:5]: print('   tegen',b,*[f"{a}: {c(t,a,b)}" for a in R[5:]])
    print('   nieuw tegen 0.2.5',tuple(sum(maat.vergelijk(r['click_bind'],r['click_bind_025'])==v for _,r in t) for v in(1,0,-1)))
    for a in R:
        q=[r[a] for _,r in t if 'geweigerd' not in r[a]]
        if q: print('     ',a.ljust(31),'mislukt',sum(maat.mislukt(r[a]) for _,r in t),'bruikbaar',sum(maat.bruikbaar(r[a]) for _,r in t),'fout mid %.1f rek mid %.1f tijd mid %.2f max %.1f'%tuple([st.median(x['fout_pct'] for x in q),st.median(x['rek_extra_pct'] for x in q),st.median(x['tijd_s'] for x in q),max(x['tijd_s'] for x in q)]))
w,g,v=c(S,'click_bind','surface_heat');M=collections.defaultdict(int)
for f,r in S: M[f['maker']]+=oord(r,'click_bind','surface_heat')
mw=sum(x>0 for x in M.values());sl=sum(maat.vergelijk(r['click_bind'],r['click_bind_025'])<0 for _,r in N);n=len(S)
print('\nGRENS'); print('0 genoeg:',n>=16 and len(M)>=6,n,len(M));print('1 winst >=60%%: %s (%d van %d)'%(w>=.6*n,w,n));print('2 verlies <=15%%: %s (%d van %d)'%(v<=.15*n,v,n));print('3 makers >=2/3:',mw*3>=2*len(M),dict(M));print('4 slechter op ander <=1:',sl<=1 and len(N)>=8,sl,'van',len(N))
print('OORDEEL','DOORGAAN' if n>=16 and len(M)>=6 and w>=.6*n and v<=.15*n and mw*3>=2*len(M) and sl<=1 and len(N)>=8 else 'STOPPEN')
