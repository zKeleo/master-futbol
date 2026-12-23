# Mi club: gol y roja (o lesión) en el mismo minuto: el grito y el festejo enteros, y después lo otro
import asyncio,sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    # el mismo club, pero dirigido: se saca el jugador y queda Mi club
    await ev("()=>{delete S.mj;S.mc.hasta=2099;ui.tab='mcSem';render()}")
    await pg.click('[data-act=jugar]')
    if await pg.query_selector('[data-act=pvIr]'):await pg.click('[data-act=pvIr]')
    for q in('roja','les'):
        await ev("()=>{window.__s=[];if(!window.__v){window.__v=pvMin;const o=son;son=(n,r)=>{__s.push(n);return o(n,r)}}window.__h=0;pvMin=(p,s)=>{if(window.__h)return __v(p,s);window.__h=1;const i=10,k=p.on[i]||p.on.find(Boolean);p.gm++;p.go.push([0,k,i,pvM(p)]);pvDi(p,'gol',0,'gol de prueba');if('"+q+"'==='roja')pvRoja(p,p.on[6],6,0);else p.les.push(p.on[5]);return'"+q+"';}}")
        await pg.wait_for_function("()=>document.querySelector('.fg')",timeout=20000);o=[]
        for i in range(11):o.append(await pg.query_selector('.fg') is not None);await pg.wait_for_timeout(300)
        print(q,o,await ev("()=>[__s.filter(x=>x==='gol').length,pvA().st,!!document.querySelector('.ptd.viv')]"))
        for _ in range(3):
            b=await pg.query_selector('[data-act=pvListo],[data-act=pvPau].prim')
            if b:await b.click();await pg.wait_for_timeout(200)
corre(c)
