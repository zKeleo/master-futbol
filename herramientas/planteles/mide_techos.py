# Nivel y techo de los jugadores del mundo, temporada por temporada: python3 mide_techos.py salida.json [temporadas] [paquete] [index.html]
import os,sys,asyncio,json,time;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
O=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 3;PK=sys.argv[3] if len(sys.argv)>3 else 'mundo';F=sys.argv[4] if len(sys.argv)>4 else '/home/claude/master-futbol/index.html'
FOTO=r"""()=>{const T=Object.keys(S.jug).filter(t=>S.teams[t]),A=T.flatMap(t=>S.jug[t].map(j=>[j[5],j[6],edadJ(j),+puDe(j)[0],REA.has(j[0]+'|'+j[4])?1:0,t]));
 const c=f=>A.filter(f).length,med=a=>a.length?+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(2):0,ni=A.map(x=>x[0]).sort((a,b)=>b-a),J=A.filter(x=>x[2]<=22),tj=J.map(x=>x[1]).sort((a,b)=>b-a),cl=T.map(t=>fuerzaJ(S.jug[t])).sort((a,b)=>b-a),G=f=>A.filter(f).map(x=>x[1]);
 window.V90=window.V90||new Set();const nu=[0,0];for(const t of T)for(const j of S.jug[t])if(j[5]>=90){const k=j[0]+'|'+j[4];if(!V90.has(k)){V90.add(k);nu[0]++;if(+puDe(j)[0]===8)nu[1]++;}}
 const LI=p=>{const o=T.map(t=>[S.jug[t],fuerzaJ(S.jug[t])]).sort((a,b)=>b[1]-a[1]).slice(0,60);return med(o.map(([L,f])=>{const x=L.filter(j=>j[2]===p).map(j=>j[5]).sort((a,b)=>b-a).slice(0,ONCE[p]);return x.reduce((a,b)=>a+b,0)/x.length-f}))};
 return{nu,lin:['P','D','M','A'].map(LI),max:ni[0],n94:c(x=>x[0]>=94),list:[c(x=>x[2]>=20&&x[2]<=23&&x[1]>=88),c(x=>x[2]>=20&&x[2]<=23&&x[1]>=88&&x[0]>=78),c(x=>x[3]===8&&x[2]>=20&&x[2]<=23&&x[1]>=88&&x[0]>=78)],hy:[7,8,9,0].map(p=>c(x=>x[3]===p&&x[0]>=88)),y:S.year,n:A.length,real:+(100*c(x=>x[4])/A.length).toFixed(1),r80:+(100*c(x=>x[4]&&x[0]>=80)/Math.max(1,c(x=>x[0]>=80))).toFixed(0),n92:c(x=>x[0]>=92),n90:c(x=>x[0]>=90),n88:c(x=>x[0]>=88),n85:c(x=>x[0]>=85),n80:c(x=>x[0]>=80),n70:c(x=>x[0]>=70),med:med(ni),t50:med(ni.slice(0,50)),t500:med(ni.slice(0,500)),
  j95:c(x=>x[2]<=22&&x[1]>=95),j92:c(x=>x[2]<=22&&x[1]>=92),j90:c(x=>x[2]<=22&&x[1]>=90),j88:c(x=>x[2]<=22&&x[1]>=88),j85:c(x=>x[2]<=22&&x[1]>=85),j80:c(x=>x[2]<=22&&x[1]>=80),jt50:med(tj.slice(0,50)),jmed:med(tj),jn:J.length,
  ei:[c(x=>x[3]===8&&x[0]>=88),c(x=>x[3]===8&&x[2]<=22&&x[1]>=88),c(x=>x[3]===8&&x[2]<=22&&x[1]>=90)],pu:[0,1,2,3,4,5,6,7,8,9].map(p=>c(x=>x[3]===p&&x[0]>=85)),cl20:med(cl.slice(0,20)),cl100:med(cl.slice(0,100)),clm:med(cl),
  jp:[0,1,2,3,4,5,6,7,8,9].map(p=>{const Q=A.filter(x=>x[3]===p&&x[2]>=20&&x[2]<=23).sort((a,b)=>b[1]-a[1]).slice(0,10);return[med(Q.map(x=>x[1])),med(Q.map(x=>x[0])),Q[0][1]]}),h:[85,86,87,88,89,90,91,92,93,94,95,96,97].map(k=>c(x=>x[2]>=20&&x[2]<=23&&x[1]===k)),dist:[...Array(98).keys()].map(k=>c(x=>x[0]===k)),e88:med(A.filter(x=>x[0]>=88).map(x=>x[2])),ed:[c(x=>x[2]<=20&&x[0]>=80),c(x=>x[2]>20&&x[2]<=23&&x[0]>=80),c(x=>x[2]>23&&x[2]<=27&&x[0]>=80),c(x=>x[2]>27&&x[2]<=31&&x[0]>=80),c(x=>x[2]>31&&x[0]>=80)],top:A.sort((a,b)=>b[0]-a[0]).slice(0,5).map(x=>x.slice(0,5).join('/'))}}"""
async def m():
    html=open(F).read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,844,390)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector(f'.bv-pk[data-v={PK}]');await pg.click(f'.bv-pk[data-v={PK}]');await pg.click('[data-act=bvBajar]')
        ok=False
        for _ in range(120):
            await pg.wait_for_timeout(500)
            ok=await pg.evaluate("()=>{try{return __t('!!(S&&S.jug&&Object.keys(S.jug).length>600&&S.se)')}catch(e){return false}}")
            if ok:break
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/mt.png')
        print(ok,await ev("()=>[S.year,S.miPais,!!S.mc,Object.keys(S.jug).length,Object.keys(S.teams).length,S.d26,S.cre,S.sinElegir,S.config.evolucion]"))
        await ev("async()=>{await datosPone()}");print('datos',await ev("()=>S.d26"))
        await ev("()=>{window.ACA=%d;window.REA=new Set(Object.values(S.jug).flat().map(j=>j[0]+'|'+j[4]))}"%int(os.environ.get('ACA','0')))
        R=[await ev(FOTO)];print(R[0],flush=True);t0=time.time()
        for i in range(N):
            await ev("()=>{let n=0;while(!S.se.fin&&n++<400)jugarFecha();nuevaTemporada();if(ACA&&S.year>=2031)for(const t in S.jug)S.jug[t]=S.jug[t].filter(j=>j[5]<90);window.SEG=window.SEG||new Map();for(const t in S.jug)for(const j of S.jug[t]){const e=edadJ(j),k=j[0]+'|'+j[4];let x=SEG.get(k);if(!x&&e===21&&j[6]>=80)SEG.set(k,x=[S.year,j[6],j[5],j[5],e,REA.has(k)?1:0]);if(x&&j[5]>x[3]){x[3]=j[5];x[4]=e;}}}")
            R.append(await ev(FOTO));json.dump(R,open(O,'w'))
            print(i,round(time.time()-t0),R[-1]['y'],R[-1]['n90'],R[-1]['j88'],flush=True)
        json.dump({'R':R,'seg':await ev('()=>[...SEG.values()]')},open(O,'w'))
        print('errores',err[:4]);await b.close()
asyncio.run(m())
