# el dedo sobre el juego girado: ¿se desplaza la lista? Con eventos táctiles de verdad (touchStart, touchMove, touchEnd)
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();cx=await b.new_context(viewport={'width':390,'height':844},screen={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);pg=await cx.new_page()
        await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(2500);j=pg.frame(name='juego');cdp=await cx.new_cdp_session(pg)
        async def dedo(x,y,dx,dy):
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
            for i in range(1,21):
                await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*i/20,'y':y+dy*i/20}]});await pg.wait_for_timeout(16)
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await pg.wait_for_timeout(700)
        P=lambda:pg.set_viewport_size({'width':390,'height':844});A=lambda:pg.set_viewport_size({'width':844,'height':390})
        ve=lambda:j.evaluate("()=>document.getElementById('rueda').scrollTop")
        await j.evaluate("()=>{document.documentElement.classList.remove('fija');document.body.className='';document.getElementById('vista').innerHTML='<p style=height:3000px>x</p>'}")
        for n,c in (('hidden auto',''),('auto','overflow:auto'),('auto + clip en x','overflow:clip auto')):
            await j.evaluate("c=>{document.getElementById('rueda').style.cssText=c;scrollTo(0,0)}",c);await pg.wait_for_timeout(200);await dedo(150,400,200,0);print(n,await ve())
        await b.close()
asyncio.run(main())
