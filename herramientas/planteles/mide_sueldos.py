# Contratos, cláusulas y la parte de la directiva, con el Mundo. python3 t_contrato.py [index] [WxH] [club] [país]
import sys,asyncio,json;sys.path.insert(0,'/home/claude/scripts')
import t_mjug_base as B
from playwright.async_api import async_playwright
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';W,H=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '844x390').split('x'));CL=sys.argv[3] if len(sys.argv)>3 else 'Manchester City';PA=sys.argv[4] if len(sys.argv)>4 else 'ENG'
async def m():
    html=open(F).read()
    async with async_playwright() as p:
        b,pg,err=await B.abre(p,W,H)
        async def idx(r): await r.fulfill(body=html.replace('let grande=false;','window.__t=c=>eval(c);let grande=false;'),content_type='text/html')
        await pg.unroute('**/index.html');await pg.route('**/index.html',idx);await pg.reload();await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.wait_for_timeout(300);await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.bv-pk[data-v=mundo]');await pg.click('.bv-pk[data-v=mundo]');await pg.click('[data-act=bvBajar]')
        for _ in range(120):
            await pg.wait_for_timeout(500)
            if await pg.evaluate("()=>{try{return __t('!!(S&&S.jug&&Object.keys(S.jug).length>600&&S.se)')}catch(e){return false}}"):break
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        async def foto(n):
            await pg.wait_for_timeout(350);await pg.screenshot(path=f'/home/claude/ref/ct-{n}{"" if W==844 else "-"+str(W)}.png');x=await pg.evaluate(B.MIRA);print('  foto',n,x or 'bien')
        await pg.wait_for_timeout(1200);await ev("async()=>{await datosPone()}")
        await ev("([n,p])=>{S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n===n&&t.p===p).id);S.mc.hasta=2099;ui.elige=null;document.querySelectorAll('.bv,.ov').forEach(e=>e.remove());render()}",[CL,PA])
        for n,p_ in (('Manchester City','ENG'),('Real Madrid','ESP'),('Barcelona','ESP'),('Flamengo','BRA'),('Nacional','URU'),('Montevideo Wanderers','URU')):
            r=await ev("""([n,p])=>{S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n===n&&t.p===p).id);const id=S.mc.club,e=ec(),A=ecAnual(),en=A.socios+A.tele+A.spon+e.nh*ecVan(e)*ecEntrada(e),T=ecNivelV(id),w=-A.sueldos*FP_PARTE;
              const pl=mcL().map(j=>[j[0],edadJ(j),j[5],w*valorDe(j[5],j[5],27,S.teams[id])/T/1e6]).sort((a,b)=>b[3]-a[3]);
              const suma=(k)=>{const x=mrcIdx().a.find(([j,t])=>j[0]===k&&t!==id);if(!x)return null;const[j,t]=x,v=valorDe(j[5],j[5],27,S.teams[id]),q0=T/e.vn,q1=(T+v)/e.vn,X=Math.pow(ecX(e),.3)*e.i0*e.su;return[k,'edad',edadJ(j),'vale',+(valorJ(j,t)/1e6).toFixed(1),'prima',+(ctPrima(valorJ(j,t))/1e6).toFixed(1),'sube los sueldos por año',+((Math.pow(q1,.75)-Math.pow(q0,.75))*X/1e6).toFixed(2)]};
              return{n,entra:Math.round(en/1e4)/100,sueldos:Math.round(-A.sueldos/1e4)/100,pc:Math.round(-A.sueldos/en*100),top:pl.slice(0,6).map(x=>x.map(y=>typeof y==='number'?+y.toFixed(2):y).join(' ')),medio:+pl[Math.floor(pl.length/2)][3].toFixed(2),ult:+pl[pl.length-1][3].toFixed(3),libre:['Kylian Mbappé','Lamine Yamal','Raphinha','Harry Kane'].map(suma)}}""",[n,p_])
            print(json.dumps(r,ensure_ascii=False))
        print('errores',err[:5]);await b.close()
asyncio.run(m())
