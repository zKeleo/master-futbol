# La prueba, el debut (titular y entrando) y la decisión, con toques de verdad. python3 t_pib.py ANCHOxALTO [club]
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
W,H=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '844x390').split('x'));CL=sys.argv[2] if len(sys.argv)>2 else 'Danubio'
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();const t=Object.keys(S.teams).find(t=>S.teams[t].n==='%s'),of=S.mjN.of[0];of.t=t;mjArranca(of);S.jug[t]=S.jug[t].filter(j=>!j[13]);delete S.mj;PLANT.clear();S.mc.can=null;S.mc.sal=null;S.mc.rsv=null;S.mc.hasta=2099;S.mc.conf=70;S.mc.plata=6e6;canIni();mcMejores();ui.tab='mcSem';render()}"%CL)
    await foto('pb-sem');await pg.click('[data-act=tab][data-v=mcPrb]');await foto('pb-prueba0')
    assert await pg.is_disabled('[data-act=prOk]')
    q=await ev("()=>S.mc.prb.q")
    for i in (1,4,6)[:q]: await pg.click(f'[data-act=prV][data-v="{i}"]') if i else None; await pg.click('[data-act=prE]')
    await pg.click('[data-act=prV][data-v="2"]');await foto('pb-prueba');assert await pg.is_disabled('[data-act=prE]')
    n=await ev("()=>S.mc.can.length");await pg.click('[data-act=prOk]');await pg.wait_for_selector('.rs');print('entraron',await ev("()=>S.mc.can.length")-n);await foto('pb-cantera')
    # sube uno y entra desde el banco
    await ev("()=>{const c=S.mc.can.filter(c=>c.j[2]!=='P').sort((a,b)=>b.j[5]-a.j[5])[0];window.__k=jk(c.j);canSubir(c);mcMejores();ui.tab='mcSem';render()}")
    await pg.click('[data-act=mcJugar]') if await pg.query_selector('[data-act=mcJugar]') else await pg.click('#top .btn.prim');await pg.wait_for_selector('.ptd');await pg.click('[data-act=pvIr]');await pg.wait_for_timeout(600);assert not await pg.query_selector('#deb')
    print(await ev("()=>{const p=pvA(),j=mcJ(window.__k);p.pa=1;const a0=p.on.slice(),sl=mcSlots(p.fo),i=p.on.findIndex((k,i)=>sl[i][0]===j[2]);pvCambia(p,i,window.__k);return pibDebuta(p,a0)}"));await pg.wait_for_timeout(300);await foto('pb-debut');await pg.click('#deb .btn');await pg.wait_for_timeout(400);assert not await pg.query_selector('#deb')
    print('de nuevo',await ev("()=>pibDebuta(pvA(),[])"))
    await ev("()=>{const p=pvA();pvSolo(p);pvCierra();pvSigue();ui.pvf=null;ui.tab='mcSem';render()}");print(await ev("()=>S.mc.nov.map(n=>n.t||n.k)"))
    # de titular
    await ev("()=>{const c=S.mc.can.filter(c=>c.j[2]!=='P').sort((a,b)=>b.j[5]-a.j[5])[0];window.__k2=jk(c.j);canSubir(c);mcMejores();const sl=mcSlots(S.mc.f),i=S.mc.on.findIndex((k,i)=>sl[i][0]===c.j[2]);S.mc.on[i]=window.__k2;ui.tab='mcSem';render()}")
    await pg.click('#top .btn.prim');await pg.wait_for_selector('[data-act=pvIr]');await pg.click('[data-act=pvIr]');await pg.wait_for_selector('#deb');await foto('pb-debut2');await pg.click('#deb .btn');await pg.wait_for_timeout(500);print('en juego',await ev("()=>pvA().st+' '+pvA().pa"),await pg.query_selector('#deb') is None)
    await ev("()=>{const p=pvA();pvSolo(p);pvCierra();pvSigue();ui.pvf=null;ui.tab='mcSem';render()}")
    # la decisión: las tres respuestas
    for o in ('prom','mala','prest'):
        await ev("()=>{const x=S.mc.sal.find(x=>x.v==null&&mcJ(x.k)&&!S.mc.ani[x.k])||S.mc.sal.find(x=>mcJ(x.k));S.mc.dec={k:x.k,pj:2,f:11};ui.tab='mcSem';render()}");await pg.wait_for_selector('.dcs');await foto('pb-dec') if o=='prom' else None
        await pg.click(f'[data-act=decOp][data-v={o}]');await pg.wait_for_selector('.mc-sem');print(o,await ev("()=>[JSON.stringify(S.mc.ani),S.mc.can.filter(c=>c.pl).map(c=>c.j[0]+' en '+nombre(c.pr)),S.mc.on.filter(k=>k&&mcJ(k)).length]"))
    await ev("()=>{ui.tab='mcCan';ui.canT='sal';render()}");await foto('pb-sal')
    # tres años enteros sin mirar: cuántas decisiones, pruebas y vueltas
    print(await ev("()=>{const R=[];for(let y=0;y<3;y++){let d=0,g=0;while(!S.se.fin&&g++<70){jugarFecha();ui.rev=null;if(S.mc.dec){d++;decElige(['prom','prest','mala'][d%3]);}}const pre=S.mc.can.filter(c=>c.pl).length;try{ui.rev=null;nuevaTemporada();}catch(e){R.push('ERR '+e.message)}R.push([S.year,'decisiones',d,'prestados',pre,'quedan',S.mc.can.filter(c=>c.pl).length,'can',S.mc.can.length,'prueba',!!S.mc.prb]);}return JSON.stringify(R)}"))
corre(c,W,H)
