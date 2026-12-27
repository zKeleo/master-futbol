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
            if await pg.evaluate("()=>{try{return __t('!!(S&&!S.sinElegir&&S.jug&&Object.keys(S.jug).length>600&&S.se)')}catch(e){return false}}"):break
        ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
        async def foto(n):
            await pg.wait_for_timeout(350);await pg.screenshot(path=f'/home/claude/ref/ct-{n}{"" if W==844 else "-"+str(W)}.png');x=await pg.evaluate(B.MIRA);print('  foto',n,x or 'bien')
        await pg.wait_for_timeout(1200);await ev("async()=>{await datosPone()}")
        await ev("([n,p])=>{S.mc=null;S.mcEco=null;ui.mcn={dt:{n:'X',p:'URU',e:40,o:'futbolista',es:'parejo',c:0}};mcFirmar(Object.values(S.teams).find(t=>t.n===n&&t.p===p).id);S.mc.hasta=2099;ui.elige=null;document.querySelectorAll('.bv,.ov').forEach(e=>e.remove());render()}",[CL,PA])
        print(await ev("""()=>{const A=mrcIdx().a.filter(([j,t])=>j[5]>=86&&t!==S.mc.club),I=A.map(([j,t])=>[j,t,mrcInfo(t,j)]);const c=I.filter(x=>x[2].cer);
          return{n86:A.length,cerrados:c.length,sinClausula:c.filter(x=>!x[2].cl).length,libres:I.filter(x=>ctLibre(x[1],x[0])).map(x=>x[0][0]+' '+x[0][5]+' '+S.teams[x[1]].n),lista:I.slice(0,22).map(([j,t,i])=>j[0]+' '+S.teams[t].n+' vale '+plata(i.v)+' '+(i.cer?'CERRADO':'pide '+plata(i.si))+' cl '+(i.cl?plata(i.cl):'-')+' hasta '+ctFin(t,j)+' '+i.dice)}}"""))
        abre=lambda n:ev("n=>{const x=mrcIdx().a.find(([j,t])=>j[0]===n);ui.tab='mcMerc';ui.mrcV=false;mrcAbrir(x[1],jk(x[0]));render()}",n)
        async def uno(f): return await ev("()=>{const x=mrcIdx().a.find(([j,t])=>{if(t===S.mc.club||j[5]<80)return 0;const i=mrcInfo(t,j);return "+f+"});return x&&x[0][0]}")
        n=await uno("i.cer&&i.cl&&i.p>.3");print('con cláusula',n);await abre(n);await foto('clausula')
        await ev("()=>{S.mc.plata=2.5e9;render()}");await foto('clausula-rico')
        await pg.click('[data-act=ctClau]');await foto('habla');await pg.click('[data-act=mrcPaso][data-v="-1"]');await foto('habla-menos');await ev("()=>{window.R0=Math.random;Math.random=()=>.999}");await pg.click('[data-act=suCierra]');await foto('habla-no');print(await ev("()=>[ui.mrcO.r,ui.mrcO.s,ui.mrcO.pi]"));await ev("()=>{suMonto(ui.mrcO.pi);Math.random=()=>.001}");await pg.click('[data-act=suCierra]');await ev("()=>{Math.random=R0}");await foto('clausula-paga');print(await ev("()=>[ui.mrcO.r&&ui.mrcO.r.t,S.mc.plata]"))
        print('PIDEN',*await ev("""()=>{const o=[];for(const n of['Kylian Mbappé','Lamine Yamal','Vinícius Júnior','Pedri','Raphinha','Harry Kane','Virgil van Dijk','Luka Modrić','Endrick','Robert Lewandowski','Giorgian de Arrascaeta','Franco Mastantuono','Ibrahim Sangaré']){const x=mrcIdx().a.find(([j,t])=>j[0]===n&&t!==S.mc.club);if(!x)continue;const p=suPide(x[1],x[0]),l=suPide(x[1],x[0],1);o.push(n+' '+edadJ(x[0])+' niv '+x[0][5]+'/'+x[0][6]+' '+S.teams[x[1]].n+' cobra '+plata(p.c)+' acá '+plata(p.m)+' pide '+plata(p.p)+' piso '+plata(p.piso)+' ('+p.tx+') libre '+plata(l.p)+' cuota '+plata(ctPrima(valorJ(x[0],x[1]))))}return o}"""),sep='\n   ')
        n=await uno("i.cer&&!i.cl");await abre(n);await foto('sin-clausula')
        n=await uno("!i.cer&&!i.no2&&i.cl");await abre(n);await foto('normal')
        n=await uno("ctLibre(t,j)&&!i.no2");print('último año',n);
        if n: await abre(n);await foto('ultimo-anio')
        # hasta la mitad del año
        await ev("()=>{ui.mrcO=null;let n=0;while(!ctMitad()&&n++<60){if(S.mc.dec)decElige('mala');mcMejores();jugarFecha();}ui.rev=null;ui.tab='mcSem';render()}");await foto('semana');print('aviso',await ev("()=>[S.se.fecha,mrcVentana().ab,CT_A&&CT_A.o]"))
        n=await ev("()=>{const x=CT_A&&CT_A.o?null:mrcIdx().a.find(([j,t])=>t!==S.mc.club&&edadJ(j)<33&&ctLibre(t,j)&&mrcQuiere(t,j,mrcCtx()).p>.2);if(x){CT_A.o=[x[1],jk(x[0]),x[0][0]];render()}return x&&x[0][0]}");print('libre a mano',n)
        if await pg.query_selector('[data-act=ctVer]'):
            await pg.click('[data-act=ctVer]');await foto('libre')
            await ev("()=>{window.R0=Math.random;Math.random=()=>.01}");await pg.click('[data-act=ctFirma]');await foto('libre-habla');await pg.click('[data-act=suCierra]');await ev("()=>{Math.random=R0}");print(await ev("()=>[S.mc.sl,S.mc.pr]"));await foto('libre-si');k=await ev("()=>S.mc.pre");print('firmó',k)
            await ev("()=>{const x=S.mc.pre[0],j=S.jug[x.t].find(q=>jk(q)===x.k);mrcAbrir(x.t,x.k);render()}");await foto('libre-ya')
        else: k=[]
        await ev("()=>{ui.mrcO=null;Object.assign(mrcQ(),{al:false,li:true,mas:true});ui.tab='mcMerc';render()}");await foto('filtro');print('libres en la lista',await ev("()=>[mrcBusca().length,mrcBusca().every(([j,t])=>ctLibre(t,j))]"))
        await ev("()=>{S.mc.plata=4e9;let n=0;while(!S.se.fin&&n++<200){if(S.mc.dec)decElige('mala');mcMejores();jugarFecha();}S.mc.fuera=false;nuevaTemporada();ui.rev=null;ui.tab='mcSem';render()}");await foto('nueva')
        print('llegó',await ev("k=>[S.year,S.mc.lib,k.map(x=>!!mcJ(x.k)),S.mc.pre,plata(S.mc.plata),plata(ec().di),ecAnual()]",k))
        print('errores',err[:5]);await b.close()
asyncio.run(m())
