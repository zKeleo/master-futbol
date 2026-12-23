# saca cuadros de la prueba: filma.py jugada paso [t0 t1] -> img/tira.png (hoja de cuadros)
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
k=sys.argv[1];pa=float(sys.argv[2]);a=float(sys.argv[3]);b=float(sys.argv[4]);cols=int(sys.argv[5]) if len(sys.argv)>5 else 3
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':844,'height':390},device_scale_factor=1)
        E=[];pg.on('pageerror',lambda e:E.append(str(e)))
        await pg.goto('file:///home/claude/img/prueba-adentro.html');await pg.wait_for_timeout(300);L=[];t=a
        while t<=b+1e-6:
            await pg.evaluate("([k,t])=>{mjPr.est('va');mjPr.pinta(k,t)}",[k,t]);f=f'/tmp/f{len(L)}.png'
            if not L:await pg.wait_for_timeout(900)
            await pg.screenshot(path=f);L.append(f);t+=pa
        print(E);await br.close()
        I=[Image.open(f).convert('RGB').crop((0,60,844,390)) for f in L];R=Image.new('RGB',(844*cols,336*((len(I)+cols-1)//cols)))
        for i,x in enumerate(I):R.paste(x,(844*(i%cols),336*(i//cols)))
        R.resize((R.width*2//3,R.height*2//3) if cols>2 else R.size).save('/home/claude/img/tira.png')
asyncio.run(m())
