# cuánto tarda cada toque en el editor del escudo (procesador 6 veces más lento, como un celular)
import asyncio,sys;sys.path.insert(0,'/home/claude/scripts')
from playwright.async_api import async_playwright
from t_mjug_base import abre
async def m():
    async with async_playwright() as p:
        b,pg,err=await abre(p,844,390);c=await pg.context.new_cdp_session(pg);await pg.click('[data-act=pfAbre]');await pg.click('[data-act=pfEdit]');await pg.wait_for_timeout(500);await c.send('Emulation.setCPUThrottlingRate',{'rate':6})
        print(await pg.evaluate("""async()=>{const o=[];for(let i=0;i<40;i++){const B=document.querySelectorAll('.pf-ed button'),b=B[(i*7)%B.length],t=performance.now();b.click();const h=performance.now()-t;await new Promise(r=>requestAnimationFrame(()=>setTimeout(r)));o.push([h,performance.now()-t]);}const m=k=>o.map(x=>x[k]).sort((a,b)=>a-b);return{cuenta:Math.round(m(0)[20]),hastaVerlo:Math.round(m(1)[20]),peor:Math.round(m(1)[39]),nodos:document.querySelectorAll('.inicio *').length}}"""),err);await b.close()
asyncio.run(m())
