# El mercado, segunda vuelta, con toques: división, quieren venir, filtros, la oferta con el dedo, comprar, y "Solo el resultado". python3 t_merc2.py [ANCHOxALTO] [paquete]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));PQ=sys.argv[2] if len(sys.argv)>2 else 'sudamerica';MAL=[]
def ve(n,ok,x=''):
    print('  '+('bien' if ok else 'MAL '),n,x if not ok or x else '')
    if not ok: MAL.append(n)
# botones y filtros de menos de 44, textos cortados y cosas encimadas que MIRA no ve
CHI="()=>{const o=[];for(const e of document.querySelectorAll('#vista button,#vista select')){const r=e.getBoundingClientRect();if(r.width&&(r.height<43.5||r.width<44))o.push(Math.round(r.width)+'x'+Math.round(r.height)+' '+e.textContent.slice(0,16));}const D=document.documentElement;if(D.scrollWidth>innerWidth)o.push('se corre al costado');const c=document.createElement('canvas').getContext('2d');for(const s of document.querySelectorAll('.m2-f select,.m2-p select')){const g=getComputedStyle(s);c.font=g.font;const t=s.selectedOptions[0].text.trim(),w=c.measureText(t).width,q=s.clientWidth-parseFloat(g.paddingLeft)-parseFloat(g.paddingRight);if(w>q+1)o.push('select corto '+t+' '+Math.round(w)+' en '+Math.round(q));}for(const e of document.querySelectorAll('.m2-r p')){if(e.scrollWidth>e.clientWidth+1)o.push('se sale '+e.textContent);}return o}"
CLUBES="()=>[...document.querySelectorAll('.mf.m2')].map(b=>b.dataset.id)"
async def c(pg,ev,foto):
    async def mira(n):
        await foto('m2-'+n);x=await pg.evaluate(CHI);ve('pantalla '+n,not x,x)
    await ev("()=>{const P=ligas().filter(l=>l.tier===2)[0]||ligas()[0];Object.assign(S.mjN,{n:'Mateo Silvera',p:P.p,pu:7,nu:9});mjPrimeras();const t=P.teams.find(t=>S.jug[t]&&!Object.values(S.se.copas).some(c=>c.teams&&c.teams.includes(t)))||P.teams[2],of=S.mjN.of[0];of.t=t;mjArranca(of);S.jug[t]=S.jug[t].filter(j=>!j[13]);delete S.mj;while(S.jug[t].length>27)S.jug[t].splice(S.jug[t].findIndex(j=>j[2]!=='P'),1);PLANT.clear();delete S.mcEco;S.mc.can=null;S.mc.hasta=2099;S.mc.plata=2*mcCaja(t);canIni();mcMejores();S.config.ritmo='todos';ui.tab='mcSem';render()}")
    print(await ev("()=>[nombre(S.mc.club),mcLiga().name,S.mc.plata]"))
    print('filtros');await pg.click('#tabs [data-v=mcMerc]');await mira('lista')
    await pg.evaluate("()=>{document.querySelector('#top').dataset.marca=1}")
    await pg.click('[data-act=mrcMia]');ve('un toque: solo mi división',await ev("()=>{const D=new Set(mcLiga().teams),l=mrcBusca();return l.length>5&&l.every(x=>D.has(x[1]))}"));ve('no se redibuja la pantalla',await pg.evaluate("()=>document.querySelector('#top').dataset.marca==='1'"));await mira('mia')
    await pg.click('[data-act=mrcMia]');await pg.click('[data-act=mrcVi]');ve('solo los que quieren venir',await ev("()=>{const c=mrcCtx(),l=mrcBusca();return l.length>5&&l.every(([j,t])=>mrcQuiere(t,j,c).p>=.5)}"));await mira('quieren')
    print('    ms',await ev("()=>{const o=[],t=f=>{const a=performance.now();f();o.push(Math.round(performance.now()-a))};MRC=null;t(mrcIdx);t(mrcBusca);t(mrcBusca);mrcQ().pu='A';t(mrcBusca);mrcQ().pu='';return[MRC.a.length,...o]}"))
    await pg.click('[data-act=mrcVi]');await pg.click('[data-act=mrcMas]');await mira('filtros')
    ps=await pg.evaluate("()=>[...document.querySelectorAll('[data-f=p] option')].map(o=>o.value).filter(Boolean)")
    p=ps[1] if len(ps)>1 else ps[0];await pg.select_option('.m2-p [data-f=p]',p);ve('un país',await ev("()=>mrcBusca().every(x=>S.teams[x[1]].p===mrcQ().p)"),p)
    if await pg.query_selector('.m2-p [data-f=l]'):
        ls=await pg.evaluate("()=>[...document.querySelectorAll('.m2-p [data-f=l] option')].map(o=>o.value+'='+o.text)");l=ls[-1].split('=')[0];await pg.select_option('.m2-p [data-f=l]',l);ve('una división de ese país',await pg.evaluate("l=>__t(`()=>{const D=new Set(comp('${l}').teams),r=mrcBusca();return r.length>5&&r.every(x=>D.has(x[1]))}`)()",l),ls)
    await pg.select_option('.m2-p [data-f=ed]','m');await mira('filtros2')
    await pg.click('#tabs [data-v=mcSem]');await pg.click('#tabs [data-v=mcMerc]');ve('se acuerda',await ev("()=>mrcQ().ed==='m'&&mrcQ().p!==''"))
    await pg.fill('.mrc-b input','zzzz');await pg.wait_for_timeout(200);await mira('nada');await pg.click('[data-act=mrcTodos]');await pg.fill('.mrc-b input','');await pg.wait_for_timeout(200)
    ve('se sacan todos',await ev("()=>{const q=mrcQ();return!q.p&&!q.l&&!q.vi&&!q.ed&&!q.al}"));await pg.click('.mf.m2 >> nth=2');ve('tocar a uno cierra los filtros y muestra la ficha',await pg.query_selector('.fj') is not None and await pg.query_selector('.m2-p') is None);await mira('no-viene')
    print('la oferta');await ev("()=>{Object.assign(mrcQ(),{al:true})}");await pg.click('[data-act=mrcMia]');await pg.click('[data-act=mrcVi]');i=await ev("()=>{const l=mrcBusca();return[l.findIndex(([j,t],i)=>i&&!mrcInfo(t,j).no2),mrcInfo(l[1][1],l[1][0]).no2]}");print('    ',i);await pg.click(f'.mf.m2 >> nth={max(1,i[0])}');await mira('ficha');await pg.click('.fj>.btn');await mira('oferta')
    v=await ev("()=>{const O=ui.mrcO,I=mrcInfo(O.t,mrcJ(O));return[I.v,O.m,I.q(O.m).p,I.club(O.m)]}");b=await (await pg.query_selector('.m2-g>div')).bounding_box();y=b['y']+b['height']/2
    await pg.mouse.move(b['x']+b['width']*.3,y);await pg.mouse.down();await pg.mouse.move(b['x']+b['width']*.6,y,steps=5);m1=await ev("()=>ui.mrcO.m");await pg.mouse.move(b['x']+b['width'],y,steps=5);await pg.mouse.up();m2=await ev("()=>ui.mrcO.m");tope=await ev("()=>mrcTope()")
    ve('con el dedo llega a toda la plata',m2==tope and m1<m2,[v,m1,m2,tope]);r=await ev("()=>{const O=ui.mrcO,I=mrcInfo(O.t,mrcJ(O));return[I.q(O.m).p,I.club(O.m)]}");ve('más plata, más chance',r[0]>=v[2] and (r[1]>v[3] or r[1]==1),[v,r]);await mira('mucho')
    await pg.click('[data-act=mrcPaso][data-v="-1"]');m3=await ev("()=>ui.mrcO.m");ve('un toque, un paso',0<m2-m3<=max(1e3,m2*.12),m2-m3)
    x=await (await pg.query_selector('[data-act=mrcPaso][data-v="-1"]')).bounding_box();await pg.mouse.move(x['x']+20,x['y']+20);await pg.mouse.down();await pg.wait_for_timeout(1000);await pg.mouse.up();m4=await ev("()=>ui.mrcO.m");ve('apretado, baja seguido',m4<m3-2*(m2-m3) or m4==1000,[m3,m4]);await pg.wait_for_timeout(200);ve('y para al soltar',await ev("()=>ui.mrcO.m")==m4)
    await ev("()=>mrcMonto(1e3)");await mira('poco');await ev("()=>{const O=ui.mrcO,I=mrcInfo(O.t,mrcJ(O));mrcMonto(I.si*1.6)}");n=await ev("()=>mcL().length");p0=await ev("()=>S.mc.plata");await ev("()=>{window.__r=Math.random;Math.random=()=>.01}");await pg.click('[data-act=mrcMandar]');await mira('habla');await pg.click('[data-act=suCierra]');await ev("()=>{Math.random=window.__r}")
    ve('aceptan y lo compra',await ev("()=>ui.mrcO.r.t")=='si' and await ev("()=>mcL().length")==n+1 and await ev("()=>S.mc.plata===%d-ui.mrcO.m"%p0));await mira('comprado');await pg.click('[data-act=mrcVolver]')
    ve('vuelve a la lista con los mismos filtros',await ev("()=>mrcQ().l==='mia'&&mrcQ().vi"))
    print('una figura');await ev("()=>{const l=mrcIdx().a.find(([j,t])=>t!==S.mc.club&&j[5]<S.teams[S.mc.club].lv+26&&mrcLugar(S.jug[t],j)===0&&!mrcInfo(t,j).no2&&mrcQuiere(t,j,mrcCtx(),50).p===0);S.mc.plata=3e7;mrcAbrir(l[1],jk(l[0]));render()}");await pg.mouse.move(b['x']+b['width'],y);await pg.mouse.down();await pg.mouse.up();ve('ni con toda la plata',await ev("()=>{const O=ui.mrcO;return O.m===3e7&&mrcInfo(O.t,mrcJ(O)).q(O.m).p===0}"));await mira('figura')
    await ev("()=>{window.__r=Math.random;Math.random=()=>.5}");await pg.click('[data-act=mrcMandar]');await ev("()=>{Math.random=window.__r}");await mira('no-quiere');await pg.click('.mrc-bs [data-act=mrcVolver]');await ev("()=>{S.mc.plata=-5e4;const l=mrcIdx().a.find(([j,t])=>t!==S.mc.club&&!mrcInfo(t,j).no2&&!mrcInfo(t,j).cer);mrcAbrir(l[1],jk(l[0]));render()}");ve('debiendo no se puede',await pg.is_disabled('[data-act=mrcMandar]'));await mira('sin-plata');await pg.click('#tabs [data-v=mcSem]');await ev("()=>{S.mc.plata=1e6;render()}")
    print('solo el resultado')
    for i in range(6):
        await pg.click('#top .acciones .prim')
        if not await pg.query_selector('[data-act=pvYa]'): await pg.wait_for_timeout(100);continue
        f0=await ev("()=>[S.se.fecha,S.mc.bal[0]]");await pg.click('[data-act=pvYa]');ok=await pg.query_selector('.ptd.fin') is not None;q=await ev("()=>({f:S.se.fecha,j:S.mc.bal[0],pv:!!S.mc.pv,go:ui.pvf&&ui.pvf.go.length,g:ui.pvf&&ui.pvf.gm+ui.pvf.gr,nts:document.querySelectorAll('.nt').length})")
        ve('partido %d: la pantalla del final'%(i+1),ok and q['j']==f0[1]+1 and not q['pv'] and q['go']==q['g'] and q['nts']>=11,q)
        if i==0: await foto('m2-final')
        await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(150);z=await ev("()=>[ui.tab,!!document.querySelector('.ptd'),!!document.querySelector('.partido,.t')]");ve('  Seguir lleva a la tabla y los resultados',z[0] in('ligas','copas') and not z[1] and z[2],z)
        if i==0: await foto('m2-tabla')
        await ev("()=>{ui.rev=null;ui.tab='mcSem';render()}")
    print('mercado cerrado');await pg.click('#tabs [data-v=mcMerc]');await mira('cerrado')
    print('BIEN' if not MAL else 'MAL: '+', '.join(MAL))
corre(c,W,H,PQ)
