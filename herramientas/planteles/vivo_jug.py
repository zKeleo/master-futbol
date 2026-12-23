# la jugada corriendo de verdad: tiempos, cuadros por segundo y capturas. python3 vivo_jug.py ANCHOxALTO id sem op sale
import asyncio,sys,io
from PIL import Image
from playwright.async_api import async_playwright
from aud_jug import abre
W,H=map(int,sys.argv[1].split('x'));ID,SE,OP,SA=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]=='1'
async def m():
    async with async_playwright() as p:
        br,g=await abre(p,W,H);
        await g.evaluate("""([id,s,sale])=>{const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:99999';document.body.append(d);const J=Jugadas.arma({...__J(id,s).o,puesto:'DC'});J.id=id;J.sem=s;window.__ev=[];const t0=performance.now(),e=x=>__ev.push([Math.round(performance.now()-t0),x]);window.__X=Jugadas.monta(d,JSON.parse(JSON.stringify(J)),{cab:'<div class="pt-m"><b>0 - 0</b></div>',marca:x=>'<header></header><div class="pt-m"><b>GOL</b></div>',suena:q=>e('suena '+q),elige:i=>e('elige '+i),suerte:()=>sale,fin:r=>e('fin '+r.tit)});e('montada');window.__fr=[];let u=0;(function f(n){if(u)__fr.push(n-u);u=n;requestAnimationFrame(f)})(0);window.__r=Jugadas.resuelve(J,0,true)}""",[ID,SE,SA])
        I=[]
        async def cap(ms):await g.wait_for_timeout(ms);I.append(Image.open(io.BytesIO(await g.screenshot())))
        await cap(250);await cap(500);await g.wait_for_selector('.jv-elige',timeout=8000);await cap(500)
        import time
        for paso in range(4):
            await g.click(f'[data-jug="{OP if paso==0 or OP<2 else OP}"]')
            for k in range(60):
                await cap(330)
                if await g.query_selector('.jv-elige'):await cap(450);print('otra decisión',await g.evaluate("()=>[...document.querySelectorAll('.jg-op b')].map(e=>e.textContent)"));break
                if await g.query_selector('.jv-fin'):break
            if await g.query_selector('.jv-fin'):break
            if not await g.query_selector('.jv-elige'):print('TRABADA',g.E,await g.evaluate("()=>[__X.fase,document.querySelector('.jg').className,__X.tf]"));break
        await cap(900)
        await g.click('[data-jug="sigue"]');print(await g.evaluate("()=>[__ev,__fr.length,__fr.filter(x=>x>40).length,document.querySelector('.pt-m')?.textContent]"));print(g.E)
        w,h=W//2,H//2;S=Image.new('RGB',(w*4,h*((len(I)+3)//4)))
        for n,i in enumerate(I):S.paste(i.resize((w,h)),((n%4)*w,n//4*h))
        S.save('/tmp/v.png');await br.close()
asyncio.run(m())
