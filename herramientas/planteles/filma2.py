# todas las jugadas reales en una hoja: una fila por jugada -> img/tira.png
import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image
KS=sys.argv[1:];NC=9
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':844,'height':390});E=[];g.on('pageerror',lambda e:E.append(str(e)));await g.goto('file:///home/claude/img/reales-adentro.html');await g.wait_for_timeout(500);print(E);await g.evaluate('()=>mjPr.para()')
        R=Image.new('RGB',(272*NC,128*len(KS)))
        for f,k in enumerate(KS):
            d=await g.evaluate("k=>{const t=performance.now(),J=mjPr.da(k),a=performance.now()-t;return{d:J.dura,arma:Math.round(a),gol:J.gol,p:J.pelota.map(s=>(s.lleva!=null?'lleva'+s.lleva:s.pie!=null?'PIE'+s.pie:'sola')+' '+s.t0.toFixed(1)+'-'+s.t1.toFixed(1)).join(', '),v:J.A.filter(a=>a.gestos.some(z=>z.k==='vuela')).length}}",k);print(k,d)
            for i in range(NC):
                await g.evaluate("([k,t])=>mjPr.pinta(k,t)",[k,d['d']*i/(NC-1)]);await g.screenshot(path='/tmp/r.png',clip=dict(x=0,y=60,width=844,height=280));R.paste(Image.open('/tmp/r.png').convert('RGB').resize((270,90*280//195 if 0 else 126)),(272*i,128*f))
        await b.close();R.save('/home/claude/img/tira.png')
asyncio.run(m())
