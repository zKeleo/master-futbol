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
          const [j]=rnLista()[0],k=jk(j);Math.random=()=>.5;rnAbre(k);const pi=ui.rn.pi;ui.rn.s=mrcRed(ui.rn.piso*.6);rnCierra();o.poco=[ui.rn.no,ui.rn.va,ui.rn.pi===pi];rnCambia(2);o.alta=ui.rn.pi>pi;ui.rn.s=ui.rn.pi;rnCierra();o.si=[ui.rn.r,M.sl[k],rnFin(j),plata(rnCl(j))];o.yaNo=rnPuede(j);ui.rn=null;
          // cláusula: se queda, y se va
          const t=rnClub(j,0);M.cx=0;rnE().cp={k,t,m:5e6,f:0};Math.random=()=>.01;o.queda=[rnQueda(),!!mcJ(k),rnCp(),M.sl[k]];rnE().cp={k,t,m:5e6,f:0};const p0=M.plata,n=mcL().length;Math.random=()=>.99;o.va=[rnQueda(),!!mcJ(k),M.plata-p0,n-mcL().length,S.jug[t].some(x=>jk(x)===k),rnCp()];Math.random=az;
          // guardar y volver a leer
          o.guarda=JSON.stringify(normalizar(JSON.parse(JSON.stringify(S)))||S).length>1000;return o}""")
        for k,v in R.items():print(k,v)
        async def foto(n): await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/r66/{n}.png')
        await ev("()=>{ui.tab='mcSem';render()}");await foto('hoy-semana')
        await ev("()=>{S.mc.plata=4e7;const x=mrcIdx().a.find(([j,t])=>{if(t===S.mc.club||j[5]>79)return 0;return mrcQuiere(t,j,mrcCtx()).p>.4});ui.tab='mcMerc';ui.mrcV=false;mrcAbrir(x[1],jk(x[0]));const O=ui.mrcO;suAbre(O,x[0],5e6);render()}");await foto('hoy-hablar')
        await ev("()=>{ui.mrcO=null;ui.mrcV=true;ui.tab='mcMerc';render()}");await foto('hoy-lista')
        print('errores',err[:4]);await b.close()
asyncio.run(m())
