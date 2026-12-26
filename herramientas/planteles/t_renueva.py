# Reglas de los contratos propios (mirenueva.js) y capturas de referencia. python3 t_renueva.py [index] ANCHOxALTO
import sys,asyncio;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/r66/index.html';W,H=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '844x390').split('x'))
async def m():
    html=open(F).read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,W,H)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.bv-pk[data-v=mundo]');await pg.click('.bv-pk[data-v=mundo]');await pg.click('[data-act=bvBajar]')
        for _ in range(240):
            await pg.wait_for_timeout(500)
            if await pg.evaluate("()=>{try{return __t('!!(S&&S.jug&&Object.keys(S.jug).length>600&&S.se)')}catch(e){return false}}"):break
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        await pg.wait_for_timeout(1200);await ev("async()=>{await datosPone()}")
        await ev("([n,p])=>{S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'Keleo',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n===n&&t.p===p).id);S.mc.hasta=2099;ui.elige=null;document.querySelectorAll('.bv,.ov').forEach(e=>e.remove());render()}",['Peñarol','URU'])
        R=await ev("""()=>{const o={},M=S.mc,az=Math.random;
          // partida vieja: sin rn, el primer año no se le termina a nadie; al otro sí
          const v=JSON.parse(JSON.stringify(S));delete v.mc.rn;normalizar(v);o.vieja=v.mc.rn;const rn=M.rn;M.rn=v.mc.rn;o.viejaVencen=rnLista().length;M.rn=rn;o.nuevaVencen=rnLista().length;
          // renovar pagando lo que pide, bajar mucho la oferta, y lo que queda guardado
          const [j]=rnLista()[0],k=jk(j);Math.random=()=>.5;rnAbre(k);const pi=ui.mrcO.pi;ui.mrcO.s=mrcRed(ui.mrcO.piso*.6);rnCierra();o.poco=[ui.mrcO.r.no,ui.mrcO.va,ui.mrcO.pi===pi];rnCambia(2);o.alta=ui.mrcO.pi>pi;ui.mrcO.s=ui.mrcO.pi;rnCierra();o.si=[ui.mrcO.r,M.sl[k],rnFin(j),plata(rnCl(j))];o.yaNo=rnPuede(j);ui.mrcO=null;
          // cláusula: se queda, y se va
          const t=rnClub(j,0);M.cx=0;rnE().cp={k,t,m:5e6,f:0};Math.random=()=>.01;o.queda=[rnQueda(),!!mcJ(k),rnCp(),M.sl[k]];rnE().cp={k,t,m:5e6,f:0};const p0=M.plata,n=mcL().length;Math.random=()=>.99;o.va=[rnQueda(),!!mcJ(k),M.plata-p0,n-mcL().length,S.jug[t].some(x=>jk(x)===k),rnCp()];Math.random=az;
          // guardar y volver a leer
          o.guarda=JSON.stringify(normalizar(JSON.parse(JSON.stringify(S)))||S).length>1000;return o}""")
        for k,v in R.items():print(k,v)
        async def foto(n):
            await pg.wait_for_timeout(450);await pg.screenshot(path=f'/home/claude/r66/{n}{"" if W==844 else "-"+str(W)}.png');x=await pg.evaluate(B.MIRA);print('  foto',n,x or 'bien',await pg.evaluate("()=>document.documentElement.scrollHeight-innerHeight"))
        await ev("()=>{ui.mrcO=ui.rnR=null;S.mc.rn={no:{},dj:{},sa:{}};ui.tab='mcSem';render()}");await foto('1-semana')
        await pg.click('[data-act=rnVer]');await foto('2-contratos')
        await ev("()=>{const L=rnLista().filter(x=>x[1]);rnE().sa[jk(L[1][0])]=rnClub(L[1][0],0,20);ui.rnS=jk(L[1][0]);render()}");await foto('2b-arreglo')
        await ev("()=>{const L=rnLista().filter(x=>x[1]).sort((a,b)=>edadJ(a[0])-edadJ(b[0]));rnE().sa={};ui.rnS=jk(L[0][0]);render()}")
        await pg.click('[data-act=rnHabla]');await foto('3-renovar')
        await pg.click('[data-act=rnClau][data-v="2"]');await pg.click('[data-act=mrcPaso][data-v="-1"]');await ev("()=>{window.R0=Math.random;Math.random=()=>.999}");await pg.click('[data-act=suCierra]');await foto('3b-poco')
        await ev("()=>{Math.random=()=>.01}");await pg.click('[data-act=suCierra]');await foto('3c-firmo');await pg.click('[data-act=mrcVolver]');await foto('3d-lista')
        await ev("()=>{const L=mcL().filter(j=>j[5]>=72&&edadJ(j)<30&&j[2]!=='P').sort((a,b)=>b[5]-a[5]),j=L[0],t=Object.keys(S.teams).find(t=>S.teams[t].n==='Real Betis')||rnClub(j,0,20);rnE().cp={k:jk(j),t,m:rnCl(j)||6e6,f:0};ui.tab='mcSem';render()}");await foto('4-clausula')
        await pg.click('[data-act=rnNoV]');await foto('4b-semana');await pg.click('[data-act=rnAbre]');await pg.wait_for_timeout(200)
        c=await ev("()=>JSON.stringify(rnE().cp)");await pg.click('[data-act=rnQueda]');await foto('4c-se-queda');await pg.click('[data-act=rnSigue]')
        await ev("c=>{rnE().cp=JSON.parse(c);ui.rnNo=null;Math.random=()=>.999;render()}",c);await pg.click('[data-act=rnQueda]');await foto('4d-se-va');await ev("()=>{Math.random=R0}")
        await pg.click('[data-act=mrcReemp]');await foto('5-mercado')
        print('errores',err[:4]);await b.close()
asyncio.run(m())
