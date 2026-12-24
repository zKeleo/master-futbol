# Eliminatorias, copa del continente, Mundial y prensa: cuentas y pantallas con toques. python3 t_mun.py ANCHOxALTO [país] [cuentas]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));P=sys.argv[2] if len(sys.argv)>2 else 'URU';CU=len(sys.argv)>3
ARR="()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'%s',pu:9,nu:9,c:%d});mjPrimeras();mjArranca(S.mjN.of[0]);for(const q in S.mj.q)S.mj.q[q]=90;S.mj.te=95;mjPone();render()}"
async def c(pg,ev,foto):
    await ev(ARR%(P,2 if W==844 else 0))
    if CU:
        print(await ev("""()=>{const o={};for(const p of ['URU','ARG','BOL','ESP','USA','JPN','MAR','NZL','GEO']){S.mj.p=p;const r={si:0,cup:0,camp:{},mun:{},tam:new Set(),rep:0,dup:0};for(let i=0;i<150;i++){const ci=ciNueva(2034);ciPasa(ci,13);r.si+=ci.cl==='si'||ci.anf.includes(p);if(ci.rp)r.rep++;const E=ci.mu.g.flatMap(g=>g.eq);r.tam.add(E.length+'/'+ci.mu.ko.map(k=>k.length).join('-'));if(new Set(E).size!==48)r.dup++;if((ci.cl==='si')!==torEsta(ci.mu,p)&&!ci.anf.includes(p))r.dup+=100;r.camp[ci.mu.camp]=(r.camp[ci.mu.camp]||0)+1;const h=torHasta(ci.mu,p);r.mun[h]=(r.mun[h]||0)+1;for(const K of ci.mu.ko.slice(0,1))for(const f of K)if(torGr(ci.mu,f[0])===torGr(ci.mu,f[1]))r.dup+=1000;}
          o[p]=`va al Mundial ${Math.round(r.si/1.5)}%%, repechaje ${Math.round(r.rep/1.5)}%%, ${[...r.tam]}, errores ${r.dup}, ${JSON.stringify(r.mun)}, campeones ${Object.entries(r.camp).sort((a,b)=>b[1]-a[1]).slice(0,7).join(' ')}`;}S.mj.p='%s';S.mj.ci=null;return JSON.stringify(o,null,1)}"""%P));return
    async def fecha(): # hasta la próxima convocatoria (o lo que se mira de afuera)
        await ev("()=>{let n=0;while(!S.mj.sl&&!S.mj.ver&&n++<400){for(const q in S.mj.q)S.mj.q[q]=90;mjPone();S.mc.les={};S.mj.le=null;S.mc.en={};if(S.se.fin){ui.rev=null;S.mj.of=[];nuevaTemporada();}else jugarFecha();ui.rev=null;}ui.tab='mcSem';render()}")
        return await ev("()=>[S.year,S.se.fecha,S.mj.sl&&S.mj.sl.k,S.mj.sl&&S.mj.sl.w,S.mj.ver,S.mj.ci.cl]")
    async def juega():
        await pg.click('[data-act=mjIrS]');await pg.wait_for_timeout(120)
        if await pg.query_selector('[data-act=pvIr]'): await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvFin]');await pg.wait_for_timeout(80)
        if await pg.query_selector('.pt-cab [data-act=pvTn]'): await pg.click('.pt-cab [data-act=pvTn]');await pg.wait_for_timeout(80)
        if await pg.query_selector('[data-act=pvSeg]'): await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(80)
    vio=set();tit=None
    for v in range(30):
        q=await fecha();k=q[2];print(q)
        if not k: await pg.click('#top .prim');await foto(f'mu-afuera{q[0]}');await pg.click('[data-act=mjTorC]');continue
        if k=='am': await ev("()=>{slSimula();render()}");continue
        await pg.click('#top .prim');nu=k not in vio;vio.add(k)
        if nu: await foto(f'mu-{k}-lista')
        await pg.click('[data-act=mjIrS]');await pg.wait_for_selector('.s-p');n=0
        if nu or k in('mu','cc'): await foto(f'mu-{k}-0')
        while await pg.query_selector('[data-act=mjIrS]'):
            if k in('mu','cc') and n<7: await ev("()=>{window.__g=1}")
            if (nu or k=='mu') and n==1:
                await pg.click('[data-act=mjIrS]');await foto(f'mu-{k}-previa');await pg.click('[data-act=pvIr]');await pg.click('[data-act=pvFin]');await foto(f'mu-{k}-final');await pg.click('[data-act=pvSeg]')
            elif k in('mu','cc') and n>=3: # para ver la llave entera, gana la mitad de las veces por la fuerza
                await ev("()=>{slIr();const p=S.mc.pv;if(p){pvSolo(p);if(p.gm<=p.gr)p.gm=p.gr+(n=>n)(1);slCierra();slSigue();}render()}");await pg.wait_for_timeout(60)
            else: await juega()
            n+=1
            if nu or k in('mu','cc'): await foto(f'mu-{k}-{n}')
        print('   jugados',n,await ev("()=>{const c=S.mj.ci,k=S.mj.sl.k;return [c.cl,k==='mu'||k==='cc'?torHasta(c[k],S.mj.p)+' / campeón '+c[k].camp:'',S.mj.sl.ps.map(x=>x.r+' '+x.res.join('-')+(x.pen?' pen '+x.pen.join('-'):'')).join(', ')]}"))
        if k in('mu','cc') and await pg.query_selector('[data-act=mjTorL][data-v=gr]'): await pg.click('[data-act=mjTorL][data-v=gr]');await foto(f'mu-{k}-gr')
        await pg.click('[data-act=mjTorS]');await pg.wait_for_selector('.mj-se')
        if k=='mu': break
    await ev("()=>{ui.tab='mjCar';render()}");await foto('mu-car');await pg.click('.ca-sl');await foto('mu-mira');await pg.click('[data-act=mjTorA]');assert await pg.query_selector('.ca-sl')
    await ev("()=>{ui.tab='copas';render()}");await foto('mu-copas')
    # la prensa
    await ev("()=>{S.mj.pre={id:'clap',t:'Peñarol les ganó 2 a 0',cl:true};S.mj.tec=50;S.mj.hin=48;ui.preV='mcSem';ui.tab='mjPre';render()}");await foto('mu-pre');await pg.click('[data-act=mjPreR][data-v=\"1\"]');await foto('mu-pre2');await pg.click('[data-act=mjPreS]');await pg.wait_for_selector('.mj-se')
    print(await ev("()=>{const V={};let n=0,pr=0;for(let i=0;i<50;i++){if(S.se.fin)break;if(S.mj.sl)slSimula();S.mj.ver=null;S.mj.le=null;S.mc.les={};if(!pvAbrir()){jugarFecha();ui.rev=null;continue;}const p=S.mc.pv;pvSolo(p);const q=pvCierra();n++;ui.rev=null;if(prMira(q)){pr++;V[S.mj.pre.id]=(V[S.mj.pre.id]||0)+1;prResponde(0);S.mj.pre=null;}}return JSON.stringify([n,pr,V])}"))
corre(c,W,H,'mundo' if CU else 'sudamerica')
