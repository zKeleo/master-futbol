# el grito de gol: suena una vez por gol tuyo y se puede apagar
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
src=arma("""    await ev("()=>{for(let i=0;i<4;i++)jugarFecha();ui.rev=null;ui.tab='mcSem';render()}");await pg.click('[data-act=jugar]');await pg.click('[data-act=pvIr]');await pg.wait_for_timeout(900)
    print(await ev("()=>[sonC&&sonC.state,Object.keys(SON)]"));await ev("()=>{window.TS=[];const f=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){TS.push([Math.round(performance.now()),+this.buffer.duration.toFixed(2)]);return f.apply(this,arguments)}}")
    r=await ev("()=>{const p=pvA();p.pa=1;const n=p.ev.length;p.gm++;p.go.push([0,p.on[10],10,pvM(p)]);pvPinta(p,n,'gol');son('gol');son('contra');return performance.now()}");await pg.wait_for_timeout(700);print('suena',await ev("()=>TS"),'franja',await ev("()=>!!document.querySelector('.fg')"));await pg.wait_for_timeout(2300);print('franja al final',await ev("()=>!!document.querySelector('.fg')"))
    await ev("()=>{AJ.mudo=true;son('gol')}");await pg.wait_for_timeout(300);print('apagado',await ev("()=>TS.length"));await ev("()=>{AJ.mudo=false}")
""",'URU','sudamerica')
if 'webkit' in sys.argv: src=src.replace('p.chromium','p.webkit')
exec(src)
