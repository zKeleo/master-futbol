# cuánto tarda cada cuadro en el lienzo (y, con el celular simulado 4 veces más lento, cuántos cuadros por segundo da)
import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h,d,cpu in((1180,820,2,1),(1180,820,2,4),(844,390,3,4)):
            cx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d);g=await cx.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));c=await cx.new_cdp_session(g);await c.send('Emulation.setCPUThrottlingRate',{'rate':cpu});await g.goto('file:///home/claude/img/reales/index.html');await g.wait_for_timeout(1500*cpu**.5);f=g.frames[1]
            r=await f.evaluate("""()=>new Promise(r=>{mjPr.sale(0);const t0=performance.now();let n=0,l=t0,L=0;const p=t=>{n++;if(t-l>34)L++;l=t;performance.now()-t0<4500?requestAnimationFrame(p):r({cps:Math.round(n/4.5),lentos:L,ms:+mjPr.L.ms.toFixed(1),ancho:document.querySelector('canvas').width,cal:mjPr.L.cal})};requestAnimationFrame(p)})""");print(w,h,'x',d,'cpu/',cpu,r,E)
            t=await f.evaluate("()=>{const j=mjPr.da(0);let t=performance.now();for(let i=0;i<100;i++)mjMueve.escena(j,mjPr.P,i/20);const a=(performance.now()-t)/100;return'cuentas '+a.toFixed(2)+' ms'}");print('   ',t);await cx.close()
        await b.close()
asyncio.run(m())
