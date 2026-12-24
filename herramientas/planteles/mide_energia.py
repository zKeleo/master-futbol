# Cuánto pesa la energía en Mi club: puntos por partido y energía por fecha. python3 mide_energia.py ARCHIVO.html modo temporadas [semilla]
# modos: solo (solo aprieta Jugar), fijo (siempre los mismos once), rota (arma de nuevo el equipo antes de cada partido)
import sys,asyncio,json;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
H,MODO,N,SEM=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 1
MODO,ES,INT=(MODO.split(':')+['parejo','1'])[:3] if ':' in MODO else (MODO,'parejo','1')
JS=r"""(()=>{const MODO='%s',N=%d;Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);S.jug[S.mc.club]=S.jug[S.mc.club].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.hasta=2099;S.config.ritmo='todos';
const base=JSON.stringify(S),L=ligas().filter(l=>['URU','ARG','CHI','PAR','ECU','COL'].includes(l.p)&&l.tier===1),R={pj:0,pts:0,pjC:0,ptsC:0,gf:0,gc:0,les:0,tit:[],fin:[],cop:[],t15:[],t15c:[],viej:[],arq:[],lesj:0,sem2:[],tras:[],uno:[],rec:[],cam:0};
let UF=-9,U2=false;const n0=pvNuevo,p0=mcPartido;
pvNuevo=function(){const p=n0.apply(this,arguments);if(S.mc){p.e0={};for(const k of p.ini)p.e0[k]=mcEn(k);}return p;};
mcPartido=function(cid,h,a,gh,ga){const p=PV_U,m=S.mc,r=p0.apply(this,arguments);if(p&&p.e0&&(m.club===h||m.club===a)){const d=p.loc?gh-ga:ga-gh,li=!!S.se.ligas[cid];R.pj++;R.pts+=d>0?3:d?0:1;R.gf+=p.gm;R.gc+=p.gr;if(!li){R.pjC++;R.ptsC+=d>0?3:d?0:1;}R.les+=p.les.length;R.cam+=5-p.cam;
  for(const k in p.e0){const j=mcJ(k);if(!j||p.sa[k]!=null)continue;const v=edadJ(j);(j[2]==='P'?R.arq:v>31?R.viej:R.fin).push(p.e0[k]-mcEn(k));}
  if(p.ini.length){const f=S.se.fecha,q=p.ini.filter(k=>mcJ(k)&&mcJ(k)[2]!=='P'&&edadJ(mcJ(k))<=31).map(k=>p.e0[k]);if(f===UF)R.sem2.push(...q);else if(f===UF+1&&U2)R.tras.push(...q);else R.uno.push(...q);U2=f===UF;UF=f;}
  if(p.ini.length)R.tit.push(p.ini.reduce((s,k)=>s+p.e0[k],0)/p.ini.length);}return r;};
const T=[];for(const l of L)for(const t of l.teams)if(S.teams[t]&&!S.teams[t].filial)T.push(t);
for(let i=0;i<N;i++){S=normalizar(JSON.parse(base));PLANT.clear();const t=T[(i*7+%d*3)%%T.length];S.mc.club=t;S.mc.eco=null;S.mc.can=null;S.mc.on=[];S.mc.en={};S.mc.les={};S.mc.bco=null;S.mc.f='4-3-3';S.mc.dt.es='@ES';mcTac().int=@INT;mcMejores();UF=-9;U2=false;const F0=S.mc.on.slice();const pj={};
 while(!S.se.fin){
  if(MODO==='rota'){pvCon(()=>mcMejores());S.mc.fal=[];if(typeof mcMano==='function')mcMano();}
  if(MODO==='fijo'){pvCon(()=>{const o=S.mc.on=F0.map(k=>k&&mcJ(k)&&!mcNo(k)?k:null);S.mc.fal=[];mcMejores(true);S.mc.fal=[];if(typeof mcMano==='function')mcMano();});}
  jugarFecha(true);S.mc.plata=0;
  if(S.se.fecha===15&&!fePen()){const E=S.mc.on.filter(k=>k&&mcJ(k)&&mcJ(k)[2]!=='P').map(k=>[mcEn(k),edadJ(mcJ(k)),S.mc.pj[k]||0]);const c=S.mc.bal[0]-14;(c>3?R.t15c:R.t15).push(...E.filter(e=>e[2]>=12).map(e=>e[0]));}
 }}
const m=a=>a.length?+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(1):null;return{pj:R.pj,pts:R.pts,ppp:+(R.pts/R.pj).toFixed(3),gf:+(R.gf/R.pj).toFixed(2),gc:+(R.gc/R.pj).toFixed(2),copas:R.pjC,pppCopa:+(R.ptsC/R.pjC).toFixed(3),les:+(R.les/R.pj).toFixed(3),cambios:+(R.cam/R.pj).toFixed(2),baja90:m(R.fin),bajaViejo:m(R.viej),bajaArq:m(R.arq),empiezan:m(R.tit),unaPorSemana:m(R.uno),copaEntreSemana:m(R.sem2),fechaSiguiente:m(R.tras),f15:m(R.t15),f15copas:m(R.t15c)};})()"""%(MODO,N,SEM)
JS=JS.replace('@ES',ES).replace('@INT',INT)
async def m():
    html=open(H).read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,844,390)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=mj]');await pg.wait_for_selector('.bv-pk[data-v=sudamerica]');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mj-cr',timeout=60000)
        import time;t=time.time();r=await pg.evaluate('c=>__t(c)',JS);r['seg']=round(time.time()-t,1);print(H.split('/')[-1],MODO,ES,INT,SEM,json.dumps(r),err[:3],flush=True);await b.close()
asyncio.run(m())
