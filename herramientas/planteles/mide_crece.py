# Seis temporadas con un club sin fichar: cuánto crece el plantel, los demás y el mundo. python3 mide_crece.py [index.html] [veces] [club]
import sys,asyncio,json;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';N=int(sys.argv[2]) if len(sys.argv)>2 else 6;CL=sys.argv[3] if len(sys.argv)>3 else 'Montevideo Wanderers'
async def m():
    html=open(F).read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,844,390)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=mj]');await pg.wait_for_selector('.bv-pk[data-v=sudamerica]');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mj-cr',timeout=60000)
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        await ev("cl=>{Object.assign(S.mjN,{n:'M S',p:'URU',pu:9,nu:9});mjPrimeras();const t=Object.keys(S.teams).find(t=>S.teams[t].n===cl),of=S.mjN.of[0];of.t=t;mjArranca(of);S.jug[t]=S.jug[t].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2099;canIni();mcMejores();window.G0=JSON.stringify(S);}",CL)
        R=[]
        for _ in range(N):
            R.append(await ev("""()=>{S=JSON.parse(G0);PLANT.clear();S.mc.can=null;canIni();const t=S.mc.club,o={f:[],lg:[],mu:[],top:[],no:[],js:{},ini:Object.fromEntries(S.jug[t].map(j=>[jk(j),[j[5],j[6]]]))},med=a=>a.reduce((x,y)=>x+y,0)/a.length;
              const saca=()=>{o.f.push(+fuerzaJ(S.jug[t]).toFixed(1));const l=mcLiga();o.lg.push(+med(l.teams.filter(x=>x!==t).map(x=>fuerzaJ(S.jug[x]))).toFixed(1));const T=Object.keys(S.jug).filter(x=>S.teams[x]);o.mu.push(+med(T.map(x=>fuerzaJ(S.jug[x]))).toFixed(1));const A=T.flatMap(x=>S.jug[x].map(j=>j[5])).sort((a,b)=>b-a);o.top.push(+med(A.slice(0,50)).toFixed(1));for(const j of S.jug[t])(o.js[jk(j)]=o.js[jk(j)]||[]).push([edadJ(j),j[5],j[6]]);};saca();
              const y0=S.year;let n=0;while(S.year<y0+6&&n++<900){if(S.mc.dec)decElige('mala');if(S.se.fin){const p=S.mc.nt;if(p)for(const k in p)if(p[k][1]>14)o.no.push(+(p[k][0]/p[k][1]).toFixed(2));S.mc.hasta=2099;nuevaTemporada();saca();}else{mcMejores();jugarFecha();}ui.rev=null;}
              return o}"""))
        print('inicio',R[0]['ini'].get('Luciano Cosentino|2001'),R[0]['ini'].get('Esteban Crucci|2006'));await b.close()
    med=lambda k:[round(sum(r[k][i] for r in R)/N,1) for i in range(7)]
    for k in('f','lg','mu','top'):print({'f':'mi club','lg':'la liga','mu':'el mundo','top':'los 50 mejores'}[k],med(k))
    print('mi club, cada vez, al final',sorted(r['f'][-1] for r in R))
    no=sorted(x for r in R for x in r['no'])
    if no:print('notas por temporada: p10 %.2f p50 %.2f p90 %.2f'%tuple(no[int(len(no)*q)] for q in(.1,.5,.9)))
    for q in('Cosentino','Crucci','Alberti','Govea'):
        for r in R[:4]:
            for k,v in r['js'].items():
                if q in k:print(k,v)
    sub={}
    for r in R:
        for k,v in r['js'].items():
            for a,c in zip(v,v[1:]):
                g='≤20' if a[0]<=20 else '21-23' if a[0]<=23 else '24-26' if a[0]<=26 else '27-31' if a[0]<=31 else '32+';sub.setdefault(g,[]).append(c[1]-a[1])
    for g,v in sorted(sub.items()):print(g,'por año',round(sum(v)/len(v),2),'suben 3+',round(100*sum(x>=3 for x in v)/len(v),1),'%')
    print('errores',err[:3])
asyncio.run(m())
