import asyncio,subprocess
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=2.5);await pg.goto('http://localhost:8766/pen.html');await pg.wait_for_timeout(300);fs=[]
        for c in range(16):
            await pg.evaluate('''c=>{const J=Jugadas,P=n=>[0,1,2,3,4,5].map((x,i)=>({nom:'x',num:10,car:c}));window.X=J.tanda(document.querySelector('#e'),{pen:[4,3],sem:11,quieto:1,mio:{kit:{col:['#F2F4F8','#1f45a8','#fff'],pat:'rayas'},pat:P(0),arq:{nom:'A',car:c}},riv:{kit:{col:['#d81e28','#111','#111'],pat:'lisa'},pat:P(1),arq:{nom:'B',car:c}}})}''',c)
            for i,t in ((0,2.15),(1,1.55)):
                await pg.evaluate(f'X.ve({i},{t})');f=f'/tmp/n-{len(fs):02d}.png';await pg.screenshot(path=f,clip={'x':205,'y':175,'width':150,'height':120});fs.append(f)
        subprocess.run(['montage',*fs,'-tile','8x4','-resize','300x','-geometry','+3+3','/tmp/nuca.png']);await b.close()
asyncio.run(main())
