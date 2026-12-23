# suena el grito cuando entra la pelota en una jugada tuya? python3 t_mjug_son.py
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
async def c(pg,ev,foto):
    await pg.add_init_script('')
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');await pg.click('[data-act=mjFirma]')
    await ev("()=>{window.__s=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){__s.push(Math.round(performance.now()));return o.apply(this,arguments)};S.mj.tec=96;for(const k in S.mj.q)S.mj.q[k]+=9;mjPone();S.mj.pl=null;render()}")
    await pg.click('[data-act=jugar]');await pg.click('[data-act=pvIr]')
    await ev("()=>{const p=pvA();if(p.mj)p.mj.ra=1}");print(await ev("()=>{const p=pvA();return[p.st,!!p.mj,p.mj?p.on.indexOf(p.mj.k):0,MJ_OK]}"))
    for i in range(900):
        await pg.wait_for_timeout(100)
        if await pg.query_selector('.mj-fn'):break
        if await pg.query_selector('[data-act=pvPau].prim'):await pg.click('[data-act=pvPau]');continue
        b=await pg.query_selector('#mjj .jv-elige')
        if b:
            n0=await ev("()=>{pvA().mj.jg.u=0;pvA().mj.n=0;return[pvA().mj.jg.J.op.map(o=>o.k).indexOf('tiro'),__s.length,SON_HAY.join(),AJ.mudo,sonC&&sonC.state]}")
            await pg.click(f'#mjj [data-jug="{max(0,n0[0])}"]');await pg.wait_for_selector('#mjj .jv-fin',timeout=20000)
            print(n0,await ev("()=>[__s.length,document.querySelector('#mjj .jg-tx').textContent,document.querySelector('#mjj .pt-r').textContent]"));await pg.click('#mjj [data-jug=sigue]')
    print("fin",await ev("()=>{const p=pvA();return[p&&p.min,p&&p.st,p&&p.pa,MJ_OK,MJ_NO,p&&p.mj,document.body.innerText.slice(0,200)]}"));await pg.screenshot(path="/tmp/s.png")
corre(c)
