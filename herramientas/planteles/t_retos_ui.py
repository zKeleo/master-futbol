# el camino con toques: elegir, jugar, recargar a mitad, ganar o perder y volver a intentarlo
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_retos_base import corre,F
W=int(sys.argv[1]) if len(sys.argv)>1 else 844;H=390 if W==844 else 720;PQ=sys.argv[2] if len(sys.argv)>2 else 'sudamerica';T=f'u{W}{PQ[:3]}-'
ALTO="(()=>{const e=document.querySelector('.mcw')||document.documentElement;return[e.scrollHeight-e.clientHeight,document.documentElement.scrollWidth-innerWidth]})()"
CORTA="[...document.querySelectorAll('.rt-g b,.rt-g small,.rt-d dd,.rt-f span,.mc-f span,.rt-c *,.mc-top *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.className+':'+e.textContent.slice(0,30))"
async def cuerpo(pg,ev,foto):
    f=lambda n:foto(T+n)
    await pg.click('[data-act=rtLista]')
    for k in ['asc','inv','ocho','cla']:
        await pg.click(f'[data-act=rtVer][data-v={k}]');print(k,'sobra alto/ancho',await pg.evaluate(ALTO),await pg.evaluate(CORTA))
    await f('lista')
    async def empieza(k,n=2):
        await pg.click(f'[data-act=rtVer][data-v={k}]');await pg.click('[data-act=rtElegir]');await pg.locator('[data-act=mcClub]').nth(n).click();await f('club-'+k);await pg.click('[data-act=rtYa]');await pg.wait_for_selector('.mc-sem',timeout=60000);await f('sem-'+k);print(k,'semana',await pg.evaluate(ALTO),await pg.evaluate(CORTA),(await pg.inner_text('.rt-f')).replace('\n',' / '))
    await empieza('ocho')
    print('goleadores',await ev("()=>{const t=S.mc.club;const j=mrcJugo(t);return [j.length,S.mc.pg.length,Object.keys(S.mc.al).length,golesDe(t,plantelGol(t)[0].j)]}"))
    await ev("()=>{S.config.ritmo='todos'}")
    for _ in range(3):
        await pg.click('[data-act=jugar]')
        if await pg.query_selector('[data-act=pvYa]'): await pg.click('[data-act=pvYa]');await pg.click('[data-act=pvSeg]')
        await pg.click('[data-act=tab][data-v=mcSem]')
    a=await pg.inner_text('.rt-f');await pg.wait_for_timeout(500);await pg.reload();await pg.wait_for_selector('[data-act=seguir]');await pg.click('[data-act=seguir]');b=await pg.inner_text('.rt-f');print('recarga igual',a==b,b.replace('\n',' / '))
    await ev("()=>{S.config.ritmo='todos';for(const j of S.jug[S.mc.club]){j[5]=5;j[6]=9}PLANT.clear();S.teams[S.mc.club].lv=5}")
    n=0
    while not await pg.query_selector('.rt-fin') and n<30:
        await pg.click('[data-act=jugar]')
        if await pg.query_selector('[data-act=pvYa]'): await pg.click('[data-act=pvYa]');await pg.click('[data-act=pvSeg]')
        n+=1
        t=await pg.query_selector('[data-act=tab][data-v=mcSem]')
        if t: await t.click()
    print('perdido tras',n,await ev("()=>[S.mc.rt.fin,S.se.fin,S.se.fecha]"),await pg.evaluate(ALTO));await f('perdido')
    await pg.click('[data-act=rtOtro]');await f('otra');await pg.click('[data-act=rtYa]');await pg.wait_for_timeout(4000)
    if not await pg.query_selector('.rt-f'): print('aviso',await pg.inner_text('.mc-tit p'));await f('aviso');await pg.click('[data-act=rtYa]')
    await pg.wait_for_selector('.rt-f',timeout=60000);print('otra vez',await ev("()=>[S.year,S.mc.rt.k,nombre(S.mc.club),S.hist.length,S.mc.his.length]"))
    await ev("()=>{S.mc.rt.visto=0;rtFin(true,'Prueba.');render()}");await pg.click('[data-act=rtOtro]');await pg.wait_for_selector('.rt-g');await f('lista2')
    await empieza('can',0);await pg.click('[data-act=tab][data-v=mcMerc]');await ev("()=>{const x=mrcIdx().a.find(([j,t])=>t!==S.mc.club&&!mrcQuedan(t,j));mrcAbrir(x[1],jk(x[0]));render()}");await f('nocompra');await ev("()=>{ui.mrcO=null}")
    for k in ['cla','fun','inv','asc','pai']:
        await ev("()=>{const r=S.mc.rt;r.fin='no';r.por='x';r.visto=0;ui.tab='mcSem';render()}");await pg.click('[data-act=rtOtro]')
        await pg.click('[data-act=rtAtras]');await empieza(k,0)
    # ganar de verdad y cartel
    await ev("()=>{const r=S.mc.rt;r.fin='no';r.visto=0;ui.tab='mcSem';render()}");await pg.click('[data-act=rtOtro]');await pg.click('[data-act=rtAtras]');await empieza('can',0)
    await ev("()=>{S.config.ritmo='todos';for(let y=0;y<5&&!S.mc.rt.fin;y++){for(const j of S.jug[S.mc.club]){j[5]=96;j[6]=97}PLANT.clear();mcMejores();while(!S.se.fin)jugarFecha();if(!S.mc.rt.fin)nuevaTemporada()}ui.tab='temporada';render()}")
    print('cartel',await ev("()=>[S.mc.rt.fin,S.mc.rt.por]"));await f('ganado');await pg.click('[data-act=rtSigue]');await f('sigue')
corre(cuerpo,PQ,W,H)
