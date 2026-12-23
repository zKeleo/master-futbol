import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1180,'height':820});E=[];pg.on('pageerror',lambda e:E.append(str(e)));pg.on('console',lambda c:E.append(c.text) if c.type=='error' else None)
        await pg.goto('file:///home/claude/img/prueba/index.html');await pg.wait_for_timeout(800);f=pg.frames[1];n=0
        async def s():
            nonlocal n;await pg.screenshot(path=f'/tmp/z{n}.png',clip=dict(x=0,y=137,width=1180,height=546));n+=1
        await s()
        for b,w in(('Filtrarla',4300),('Abrirla',4600),('Pegarle',3600)):
            await f.get_by_text(b).click(timeout=5000);await pg.wait_for_timeout(350);await s()
            print(b,await f.evaluate("()=>new Promise(r=>{const t0=performance.now();let n=0;const p=()=>{n++;performance.now()-t0<1500?requestAnimationFrame(p):r('cuadros por segundo '+Math.round(n/1.5))};p()})"),await f.evaluate("()=>{const t=performance.now();for(let i=0;i<60;i++)mjPr.J.filtrar&&mjPr.pinta('filtrar',i/20);return 'ms por cuadro '+((performance.now()-t)/60).toFixed(1)}") if b=='Pegarle' else '')
            await pg.wait_for_timeout(w-1850);await s();await f.get_by_text('Probar otra').click(timeout=5000);await pg.wait_for_timeout(400)
        await s();print(E);await br.close()
        R=Image.new('RGB',(1180*2//3*2+8,(546*2//3+6)*4))
        for i in range(n):R.paste(Image.open(f'/tmp/z{i}.png').convert('RGB').resize((786,364)),(794*(i%2),370*(i//2)))
        R.save('/home/claude/img/tira.png')
asyncio.run(m())
