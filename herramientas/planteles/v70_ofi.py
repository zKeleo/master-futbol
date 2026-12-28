import asyncio,json
from base import corre
async def a(pg,ev):
    await pg.wait_for_timeout(3500)
    print(await ev("()=>[S.pack.nombre,S.trV,S.comps.filter(c=>c.trofeo==='db').length,S.comps.length,JSON.stringify(S).length]"))
    for k,q in {'z1':"()=>{ui.tab='mcClub';ui.ecV='vit';render()}",'z2':"()=>{hiRetiraDT();render()}",'z3':"()=>{hiAct('hiVer')}",'z4':"()=>{ui.hd=null;ui.tab='copas';ui.copa='libertadores';render()}"}.items():
        await ev(q);await pg.wait_for_timeout(900);await pg.screenshot(path=f'c-{k}-844.png')
    await pg.reload();await pg.wait_for_timeout(3500);print('recargada',await ev("()=>[S.trV,Object.keys(ESC).filter(k=>k.startsWith('r~')).length,Object.keys(trFoto('libertadores'))]"))
asyncio.run(corre('mc',a,partida=json.load(open('largo-mc.json'))['L'],dsf=2))
async def b(pg,ev):
    print(await ev("""async()=>{const pk=JSON.parse(await(await fetch(PAQUETES+'sudamerica.json')).text());ui.bv={fase:'oferta',p:0};aplicarPack(pk);bvTermina();S.miPais='URU';usarMiPais();await new Promise(r=>setTimeout(r,3500));return[S.pack.nombre,S.trV,S.comps.filter(c=>c.trofeo==='db').map(c=>c.id).length]}"""))
    await ev("()=>{ui.tab='palmares';render()}");await pg.wait_for_timeout(500)
    await ev("()=>abrirClub?0:0") if False else None
    print(await ev("""async()=>{while(!S.se.fin)await jugarFecha(true);ui.tab='temporada';render();return S.year}"""));await pg.wait_for_timeout(900);await pg.screenshot(path='c-z5-844.png')
    t=await ev("()=>Object.keys(S.teams).find(t=>S.teams[t].n==='Peñarol')");print(t)
    await pg.evaluate("t=>window.__c=t",t);await ev("()=>{ui.tab='equipos';ui.panel={tipo:'club',id:__c};render()}");await pg.wait_for_timeout(600);await pg.screenshot(path='c-z6-844.png')
asyncio.run(corre(None,b,dsf=2))
