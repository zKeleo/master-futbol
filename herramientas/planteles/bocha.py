# la pelota de cerca y con números: velocidad, saltos y marcha atrás. bocha.py jugada t0 t1 paso
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':844,'height':390});E=[];g.on('pageerror',lambda e:E.append(str(e)));await g.goto('file:///home/claude/img/prueba-adentro.html');await g.wait_for_timeout(300);print(E)
        for k in('filtrar','banda','afuera'):print(k,await g.evaluate("""k=>{const B=mjPr.J[k].B,o=[];let ac=[];for(let n=2;n<B.length;n++){const a=[B[n].x-B[n-1].x,B[n].y-B[n-1].y],c=[B[n-1].x-B[n-2].x,B[n-1].y-B[n-2].y],v=Math.hypot(...a)*60,w=Math.hypot(...c)*60;if(n%9===0)o.push(v.toFixed(1));if(Math.abs(v-w)>1.2)ac.push((n/60).toFixed(2)+': '+w.toFixed(1)+'>'+v.toFixed(1));if(a[0]*c[0]+a[1]*c[1]<0&&v>.2)ac.push((n/60).toFixed(2)+' VUELVE')}return'vel cada .15s: '+o.join(' ')+' | cambios bruscos: '+ac.join(', ')}""",k))
        await b.close()
asyncio.run(m())
