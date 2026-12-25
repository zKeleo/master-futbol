# La plata de un club con el técnico comprando de verdad, año por año. python3 mide_plata.py salida.json "Manchester City" ENG 24 nada|compra [index]
import sys,asyncio,json,time;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
O,CL,PA=sys.argv[1:4];N=int(sys.argv[4]);MO=sys.argv[5];F=sys.argv[6] if len(sys.argv)>6 else '/home/claude/master-futbol/index.html'
PRECIOS=r"""()=>Object.keys(S.jug).filter(t=>S.teams[t]).flatMap(t=>S.jug[t].map(j=>[j[0],S.teams[t].n,edadJ(j),j[5],j[6],Math.round(valorJ(j,t)/1e5)/10,(x=>x?Math.round(x.si/1e5)/10:0)(j[5]>=86&&t!==S.mc.club?mrcInfo(t,j):null)])).sort((a,b)=>b[5]-a[5]).slice(0,40)"""
MERC=r"""()=>{const M=S.mc,R=[],r=mrcEstado();if(!mrcVentana().ab)return R;
 const vende=j=>{const o=mrcOferta(jk(j),true);if(o){mrcMover(j,M.club,o.t,o.m);R.push(['v',j[0],j[5],edadJ(j),o.m]);}};
 for(const j of mcL().slice()){const pos=mcL().filter(x=>x[2]===j[2]&&x[5]>j[5]).length;if((edadJ(j)>=32||pos>=ONCE[j[2]]*2)&&mcL().length>20)vende(j);}
 const C=[];for(const t in S.jug){if(!S.teams[t]||t===M.club)continue;for(const j of S.jug[t]){if(j[5]<84&&!(j[6]>=90&&j[5]>=79)||edadJ(j)>29)continue;C.push([j,t,j[5]+(j[6]-j[5])*.5]);}}C.sort((a,b)=>b[2]-a[2]);let n=0;
 for(const[j,t]of C.slice(0,150)){if(n>=6)break;if(!S.jug[t].includes(j))continue;const mejores=mcL().filter(x=>x[2]===j[2]&&x[5]+(x[6]-x[5])*.5>=j[5]+(j[6]-j[5])*.5-.5).length;if(mejores>=ONCE[j[2]]+(j[2]==='P'?0:1))continue;
  if(mcL().length>=29){const p=mcL().filter(x=>x[11]!==S.year).sort((a,b)=>a[5]-b[5])[0];if(p)vende(p);if(mcL().length>=30)break;}
  const I=mrcInfo(t,j);if(I.no2)continue;const m=mrcRed(I.si);if(m>M.plata)continue;if(fpHay()&&fpCuenta(m,valorDe(j[5],j[5],27,S.teams[M.club])).p>FP_TOPE)continue;
  if(typeof suAbre==='function'){ui.mrcO={t,k:jk(j),m};suAbre(ui.mrcO,j,m);const O=ui.mrcO,ok=!fpHay()||fpCuenta(m,suV(j,M.club),O.s-suRef(j)).p<=FP_TOPE;if(ok){for(let q=0;q<3&&suEs();q++)suCierra();if(O.r.t==='si'){n++;R.push(['c',j[0],j[5],edadJ(j),m,Math.round(O.s/1e5)/10]);}}ui.mrcO=null;continue;}
  if(Math.random()<I.q(m).p){mrcMover(j,t,M.club,m);n++;R.push(['c',j[0],j[5],edadJ(j),m]);}}
 return R}"""
async def m():
    html=open(F).read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,844,390)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.bv-pk[data-v=mundo]');await pg.click('.bv-pk[data-v=mundo]');await pg.click('[data-act=bvBajar]')
        for _ in range(120):
            await pg.wait_for_timeout(500)
            if await pg.evaluate("()=>{try{return __t('!!(S&&S.jug&&Object.keys(S.jug).length>600&&S.se)')}catch(e){return false}}"):break
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        await pg.wait_for_timeout(1200);await ev("async()=>{await datosPone()}")
        await ev("([n,p])=>{S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n===n&&t.p===p).id);S.mc.hasta=2099;ui.elige=null}",[CL,PA])
        R={'precios':await ev(PRECIOS),'F':[]};plata0=await ev("()=>S.mc.plata");print('arranca',plata0/1e6,flush=True)
        for i in range(N):
            t=[] if MO=='nada' else await ev(MERC)
            x=await ev("""()=>{let n=0;const v=valorJug(S.mc.club),fp0=fpHay()?fpCuenta():null;let yaL=0,gr=0;while(!S.se.fin&&n++<400){if('%s'==='compra'&&typeof ctMitad==='function'&&!yaL&&ctMitad()){yaL=1;for(let i=0;i<3;i++){ctAviso();const o=CT_A&&CT_A.o;if(!o)break;ui.mrcO={t:o[0],k:o[1],m:1};ctFirma();if(typeof suCierra==='function'&&suEs())suCierra();CT_A=null;}ui.mrcO=null;gr=(S.mc.pre||[]).length;}if(S.mc.dec)decElige('mala');mcMejores();jugarFecha();for(const q in EC_INS)if(!ec().ob[q]&&ec().ins[q]<ecTope(q)&&S.mc.plata>ecCosto(q)*2&&(q!=='est'||ecQuieren(ec())>ecCap(ec())))ecObra(q);}
              const e=ec(),s=ecSuma(e.an),fp=fpHay()?fpCuenta():null,h=S.mc.his[S.mc.his.length-1];const o={que:Object.values(S.mc.bq||{}).filter(b=>b.s===2).length,gr,y:S.year,pos:h&&h.pos,cop:h&&h.cop.length,lv:+fuerzaJ(S.jug[S.mc.club]).toFixed(1),v,ent:s[0],sal:s[1],plata:S.mc.plata,an:{...e.an},hin:+e.hin.toFixed(2),i0:e.i0,q:+(ecNivelV(S.mc.club)/e.vn).toFixed(2),ins:Object.values(e.ins).join('/'),fp:fp&&[Math.round(fp.p),Math.round(fp.en/1e6)],fp0:fp0&&Math.round(fp0.p),n90:S.jug[S.mc.club].filter(j=>j[5]>=90).length};
              S.mc.hasta=2099;S.mc.conf=80;S.mc.fuera=false;nuevaTemporada();ui.rev=null;o.idos=(S.mc.bqs||[]).length;o.dir=ec().di||0;o.pl0=S.mc.plata;return o}""".replace("'%s'","'"+MO+"'"))
            x['m']=t;R['F'].append(x);json.dump(R,open(O,'w'))
            a=x['an'];f=lambda v:round(v/1e6)
            print(x['y'],'pos',x['pos'],'cop',x['cop'],'niv',x['lv'],'plantel',f(x['v']),'entra',f(x['ent']),'sale',f(x['sal']),'caja',f(x['plata']),'hin',x['hin'],'q',x['q'],'n90',x['n90'],'fp',x['fp'],{k[:5]:f(v) for k,v in a.items()},'dir',f(x['dir']),'queda',f(x['pl0']),'libres',x['gr'],'piden',x['que'],'idos',x['idos'],'mov',len(t),max([f(q[4]) for q in t if q[0]=='c'] or [0]),flush=True)
        R['precios2']=await ev(PRECIOS);json.dump(R,open(O,'w'));print('errores',err[:3]);await b.close()
asyncio.run(m())
