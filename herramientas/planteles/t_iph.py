# el motor de Safari, con la medida y la muesca de un iPhone: parado, acostado y al girar
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch();cx=await b.new_context(viewport={'width':393,'height':852},screen={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);pg=await cx.new_page();err=[];nav=[]
        pg.on('pageerror',lambda e:err.append(str(e)));pg.on('framenavigated',lambda f:nav.append(f.name or 'marco'))
        await pg.add_init_script("if(self===top){const g=getComputedStyle;window.getComputedStyle=(e,x)=>{const c=g(e,x);if(e.parentNode&&e.parentNode.id==='marco'&&/hidden/.test(e.style.visibility)){const v=innerHeight>innerWidth;return v?{paddingTop:'59px',paddingRight:'0px',paddingBottom:'34px',paddingLeft:'0px'}:{paddingTop:'0px',paddingRight:'59px',paddingBottom:'21px',paddingLeft:'59px'};}return c;};}")
        await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(4000);print([f.name for f in pg.frames],nav);j=pg.frame(name='juego')
        await pg.screenshot(path='/home/claude/ref/i-1.png');print('por dentro',await j.evaluate("()=>[innerWidth,innerHeight,document.documentElement.className,!!document.querySelector('.ib')]"))
        await j.evaluate("()=>window.MARCA=1");await pg.set_viewport_size({'width':852,'height':393});await pg.wait_for_timeout(700);print('girado',await j.evaluate("()=>[innerWidth,innerHeight,window.MARCA]"),nav);await pg.screenshot(path='/home/claude/ref/i-2.png')
        print('errores',err);await b.close()
asyncio.run(main())
