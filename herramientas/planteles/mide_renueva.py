# Contratos propios y cláusulas, temporada por temporada. python3 mide_renueva.py "Club" PAIS años nada|renueva|pelea [index]
import sys,asyncio;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
CL,PA=sys.argv[1:3];N=int(sys.argv[3]);MO=sys.argv[4];F=sys.argv[5] if len(sys.argv)>5 else '/home/claude/r66/index.html'
ANIO=r"""mo=>{const M=S.mc,o={y:S.year,lv:S.teams[M.club].lv,n:mcL().length,lista:rnLista().map(([j,i])=>(i?'*':'')+apellidoJ(j[0],j[3])+' '+j[5]+' '+edadJ(j)+'a '+Math.round(rnPide(j).p/rnPide(j).c*100)+'% q'+rnQuiere(j).p.toFixed(2)),re:0,no:[],cp:null,sa:0};let n=0;
 const arregla=()=>{for(const[j,i]of rnLista()){if(!i&&mo!=='pelea')continue;for(let v=0;v<3;v++){if(!(ui.mrcO&&ui.mrcO.k===jk(j))&&!rnAbre(jk(j)))break;rnCierra();if(!suEs())break;}if(ui.mrcO&&!suEs())ui.mrcO.r.t==='rsi'?o.re++:o.no.push(apellidoJ(j[0],j[3])+' '+ui.mrcO.r.tx);ui.mrcO=null;}};
 if(mo!=='nada')arregla();let mit=0;
 while(!S.se.fin&&n++<400){if(M.dec)decElige('mala');mcMejores();jugarFecha();const x=rnCp();if(x&&!o.cp){const j=mcJ(x.k),c=rnConv(x);o.cp=[j[0],j[5],S.teams[x.t].n,(x.m/1e6).toFixed(1)+'M',(x.m/valorJ(j,M.club)).toFixed(2)+'v',c.p.toFixed(2),c.tx];if(mo==='pelea')o.cp.push(rnQueda()?'se quedó':'se fue');}if(mo!=='nada'&&!mit&&ctMitad()){mit=1;arregla();}}
 o.sa=Object.keys(rnE().sa).length;o.veces=+suVeces().toFixed(3);o.plata=Math.round(M.plata/1e5)/10;o.pos=(h=>h&&h.pos)(M.his[M.his.length-1]);
 M.hasta=2099;M.conf=80;M.fuera=false;nuevaTemporada();ui.rev=null;o.idos=(M.rni||[]).map(x=>x[0]+' '+x[2]+' a '+S.teams[x[1]].n);return o}"""
async def m():
    html=open(F).read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,844,390)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.bv-pk[data-v=mundo]');await pg.click('.bv-pk[data-v=mundo]');await pg.click('[data-act=bvBajar]')
        for _ in range(240):
            await pg.wait_for_timeout(500)
            if await pg.evaluate("()=>{try{return __t('!!(S&&S.jug&&Object.keys(S.jug).length>600&&S.se)')}catch(e){return false}}"):break
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        await pg.wait_for_timeout(1200);await ev("async()=>{await datosPone()}")
        await ev("([n,p])=>{S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n===n&&t.p===p).id);S.mc.hasta=2099;ui.elige=null}",[CL,PA]);print('==',CL,MO,flush=True)
        for i in range(N):
            x=await ev(ANIO,MO);print(x['y'],'niv',x['lv'],'n',x['n'],'pos',x['pos'],'vencen',len(x['lista']),'imp',sum(q[0]=='*' for q in x['lista']),'renové',x['re'],'no',x['no'],'arreglaron',x['sa'],'cláusula',x['cp'],'idos',x['idos'],'veces',x['veces'],'plata',x['plata'],flush=True)
            if i<2:print('   ',x['lista'],flush=True)
        print('errores',err[:4]);await b.close()
asyncio.run(m())
