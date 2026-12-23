# las jugadas encadenadas en el partido: al salir bien aparece otra decisión; si se cierra el juego ahí, vuelve a esa misma. python3 t_mjug_cad.py
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjPu][data-v="6"]');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    await ev("()=>{S.mj.tec=96;for(const k in S.mj.q)S.mj.q[k]+=9;mjPone();S.mj.pl=null;guardarYa();render()}")
    await pg.click('[data-act=jugar]');await pg.click('[data-act=pvIr]');await ev("async()=>{await mjCarga();window.__s=0;const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){__s++;return o.apply(this,arguments)}}");ids=[]
    for v in range(4):
        await ev("()=>{const p=pvA();if(!p)return;p.pa=0;p.ent=0;p.mj.n=0;let r;pvCon(()=>{while(p.st!=='fin'&&(r=mjMin(p))!=='jug');});if(p.mj.jg)p.mj.jg.u=0;Math.random0=Math.random;render();}")
        if not await ev("()=>!!(pvA()&&pvA().mj.jg)"):break
        await pg.wait_for_selector('#mjj .jv-elige',timeout=15000);pasos=0
        while True:
            op=await ev("()=>[...document.querySelectorAll('#mjj .jg-op b')].map(e=>e.textContent)")
            i=next((k for k,t in enumerate(op) if any(x in t for x in('Encarar','Irte','Pararla','Gambetear'))),0)
            await ev("()=>{window.__r=Math.random;Math.random=()=>0;}");await pg.click(f'#mjj [data-jug="{i}"]');await ev("()=>{Math.random=window.__r}");pasos+=1
            el=await pg.wait_for_selector('#mjj .jv-elige, #mjj .jv-fin',timeout=25000)
            if await pg.query_selector('#mjj .jv-fin'):break
            if v==0 and pasos==1:
                a=await ev("()=>JSON.stringify([pvA().mj.jg.J.id,pvA().mj.jg.J.h])");o1=await ev("()=>[...document.querySelectorAll('#mjj .jg-op b')].map(e=>e.textContent).join()");await foto('cadena',False)
                await pg.reload();await pg.wait_for_timeout(1500);await pg.click('[data-act=seguir]');await pg.wait_for_selector('#mjj .jv-elige',timeout=15000)
                print('cerró en la segunda decisión: vuelve igual',a==await ev("()=>JSON.stringify([pvA().mj.jg.J.id,pvA().mj.jg.J.h])"),o1==await ev("()=>[...document.querySelectorAll('#mjj .jg-op b')].map(e=>e.textContent).join()"),o1)
                await ev("()=>{window.__s=0;const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){__s++;return o.apply(this,arguments)}}")
        print('decisiones',pasos,await ev("()=>[pvA().mj.jg.J.id,document.querySelector('#mjj .jg-tx').innerText,document.querySelector('#mjj .pt-r').innerText,'gritos '+__s]"));await foto(f'cad{v}',False);await pg.click('#mjj [data-jug=sigue]')
    print(await ev("()=>{const p=pvA();return p&&[p.gm,p.gr,p.mj.j]}"))
corre(c)
