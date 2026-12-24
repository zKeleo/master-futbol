# el pateador bien de cerca en toda la patada: python3 t_cuer.py salida [semilla] [kit]
import asyncio,sys,subprocess
from playwright.async_api import async_playwright
K={'medias':"{col:['#d81e28','#0a7d2c','#111'],pat:'lisa',kit:{e:'m',a:'#d81e28',b:'#0a7d2c',c:'#fff',sh:'#0a7d2c',so:'#111',ma:['#d81e28','#0a7d2c']}}",'rayas':"{col:['#F2F4F8','#1f45a8','#fff'],pat:'rayas'}",'lisa':"{col:['#f0c922','#111','#111'],pat:'lisa'}",'celeste':"{col:['#6CC5F5','#1b2a4e','#fff'],pat:'lisa'}"}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=2.2);await pg.goto('http://localhost:8766/pen.html');await pg.wait_for_timeout(300);fs=[]
        ks=(sys.argv[3] if len(sys.argv)>3 else 'celeste,rayas').split(',')
        await pg.evaluate('''([s,k1,k2])=>{const J=Jugadas,P=n=>['A','B','C','D','E','F'].map((x,i)=>({nom:x+n,num:[9,10,7,21,8,16][i],car:i*3+n}));window.X=J.tanda(document.querySelector('#e'),{pen:[4,3],sem:s,quieto:2,mio:{kit:eval('('+k1+')'),pat:P(0),arq:{nom:'A',car:5}},riv:{kit:eval('('+k2+')'),pat:P(1),arq:{nom:'B',car:8}}})}''',[int(sys.argv[2]) if len(sys.argv)>2 else 11,K[ks[0]],K[ks[1]]])
        for i in (0,1,3,4):
            tk=await pg.evaluate(f'X.T[{i}].tk')
            for d in (-1.0,-.45,-.2,0,.2,.45,1.6):
                await pg.evaluate(f'X.ve({i},{tk+d})')
                x,y,z=await pg.evaluate(f'()=>{{const j=X.haz({i}),n=Math.round({tk+d}*60),q=j.A[0].T[n];return [q.x,q.y,0]}}')
                sx=452-(y-(-.3))*1460/(x+29.5)*1.0+0;w=230;f=f'/tmp/k-{len(fs):02d}.png';cx=max(0,min(844-w,sx-w/2));await pg.screenshot(path=f,clip={'x':cx,'y':130,'width':w,'height':260});fs.append(f)
        subprocess.run(['montage',*fs,'-tile','7x4','-resize','340x','-geometry','+3+3',sys.argv[1]]);await b.close()
asyncio.run(main())
