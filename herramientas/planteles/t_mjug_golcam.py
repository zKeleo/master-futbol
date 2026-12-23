# gol y cambio en el mismo minuto: el festejo se ve entero y después entra el cambio
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]');await pg.click('[data-act=jugar]');await pg.click('[data-act=pvIr]')
    await ev("()=>{const v=mjMin;window.__h=0;mjMin=p=>{if(window.__h||p.min<4)return v(p);window.__h=1;const k=p.on[9],n=mcL().map(jk).find(x=>!p.on.includes(x));p.gm++;p.go.push([0,p.on[10],10,pvM(p)]);pvDi(p,'gol',0,'gol de prueba');p.on[9]=n;p.en[n]=p.min;if(p.km[n]==null)p.km[n]=0;return'gol';}}")
    await pg.wait_for_function("()=>document.querySelector('.fg')",timeout=20000);o=[]
    for i in range(16):
        o.append(await ev("()=>[!!document.querySelector('.fg'),pvA().st,pvA().min].join()"));
        if i==4: await foto('golcam',False)
        await pg.wait_for_timeout(300)
    print(o);print(await ev("()=>[!!document.querySelector('.ptd.viv'),[...document.querySelectorAll('.pj[data-k]')].map(e=>e.dataset.k).includes(pvA().on[9])]"))
corre(c)
