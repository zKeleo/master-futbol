# Safari, iPhone con la cámara (59 px a cada costado y 21 abajo): el partido de visitante, los cambios, el final y el portal
import sys;sys.path.insert(0,'/home/claude/scripts')
from mkfp import arma
src=arma("""    await pg.set_viewport_size({'width':771,'height':393})
    async def f(n):
        await pg.wait_for_timeout(300);await pg.evaluate("()=>{document.querySelectorAll('.muesca').forEach(e=>e.remove());const e=document.createElement('i');e.className='muesca';e.style.cssText='display:none;left:11px;top:50%;width:37px;height:126px;margin-top:-63px;border-radius:20px;background:#000;z-index:999';document.body.append(e)}");await pg.screenshot(path='/home/claude/ref/i-'+n+'.png')
    await ev("()=>{for(const[k,v]of[['--sal','0px'],['--sar','0px'],['--sab','21px'],['--sat','0px']])document.documentElement.style.setProperty(k,v);for(let i=0;i<5;i++)jugarFecha();let n=0;while(n++<9&&(mcProx()[0].loc||!S.se.ligas[mcProx()[0].c]))jugarFecha();mcMejores();ui.rev=null;ui.tab='mcSem';render()}");await f('sem')
    await pg.click('[data-act=jugar]');await f('previa');await pg.click('[data-act=pvIr]');await pg.wait_for_timeout(5000)
    if await pg.query_selector('[data-act=pvNo]'): await pg.click('[data-act=pvNo]')
    await pg.click('[data-act=pvPau]');await f('vivo');print(await ev("()=>{const p=pvA();return[p.loc,p.gm,p.gr,p.ti,document.querySelector('.pt-r b').textContent]}"));await pg.click('[data-act=pvCam]');await f('cam');await pg.click('[data-act=pvNo]');await pg.click('[data-act=pvFin]');await f('fin');await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(1200)
    await pg.click('[data-act=ptAbrir]');await f('portal');a=await ev("()=>{const h=document.querySelector('.pt-hoja');h.scrollTop=90;return[h.scrollHeight,h.clientHeight,ui.rev&&JSON.stringify(ui.rev.shown),getComputedStyle(document.documentElement).overflowY]}");await pg.wait_for_timeout(2600);print('portal',a,await ev("()=>[document.querySelector('.pt-hoja').scrollTop,JSON.stringify(ui.rev.shown)]"))
    await pg.click('[data-act=ptCerrar]');await pg.wait_for_timeout(1500);print('sigue',await ev("()=>JSON.stringify(ui.rev.shown)"))
""",'URU','sudamerica')
if 'chromium' not in sys.argv: src=src.replace('p.chromium','p.webkit').replace('pw.chromium','pw.webkit')
exec(src)
