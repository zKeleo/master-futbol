import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':844,'height':390});E=[];g.on('pageerror',lambda e:E.append(str(e)));await g.goto('file:///home/claude/img/reales-adentro.html');await g.wait_for_timeout(500);await g.evaluate('()=>mjPr.para()')
        print(E,await g.evaluate("""()=>{const J=mjPr.da('d03');for(let i=0;i<60;i++)mjPr.pinta('d03',i/12);let t=performance.now();for(let i=0;i<120;i++)mjPr.pinta('d03',i/24);const a=(performance.now()-t)/120;t=performance.now();for(let i=0;i<120;i++)mjMueve.cuadro(J,mjPr.P,i/24);return'pinta '+a.toFixed(1)+' ms, solo cuentas (todos) '+((performance.now()-t)/120).toFixed(1)+' ms, letras '+mjMueve.cuadro(J,mjPr.P,2).gente.length}"""))
        await b.close()
asyncio.run(m())
