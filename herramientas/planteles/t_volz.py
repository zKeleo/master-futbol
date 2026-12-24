import asyncio,sys,subprocess
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=2.2)
        await pg.goto('http://localhost:8766/pen.html');await pg.wait_for_timeout(300);fs=[]
        for se,i,ds in [(11,3,[-.42,-.3,-.2,-.12,-.05,.02,.12,.3,1.1]),(int(sys.argv[1]),int(sys.argv[2]),[-.3,-.12,0,.15,.4,1.1])]:
            await pg.evaluate('''s=>{const J=Jugadas,P=n=>['A','B','C','D','E','F'].map((x,i)=>({nom:x+n,num:9-i,car:i*3+n}));window.X=J.tanda(document.querySelector('#e'),{pen:[4,3],sem:s,quieto:1,mio:{kit:{col:['#F2F4F8','#1f45a8','#fff'],pat:'rayas'},pat:P(0),arq:{nom:'A',car:5}},riv:{kit:{col:['#f0c922','#111','#111'],pat:'lisa'},pat:P(1),arq:{nom:'B',car:8}}})}''',se)
            if se==int(sys.argv[1]):print(await pg.evaluate('()=>X.T.map((x,i)=>i+":"+x.que+" "+x.g.golero.hace+" "+(x.g.golero.queda||"")+" "+(x.g.golero.Z||0).toFixed(1)).join(", ")'))
            t1=await pg.evaluate(f'X.T[{i}].g.golero.t')
            for d in ds:
                await pg.evaluate(f'X.ve({i},{t1+d})');q=await pg.evaluate(f'()=>{{const j=X.haz({i}),n=Math.round({t1+d}*60);return j.A[1].T[n].y}}')
                x=max(0,min(544,430-q*48-150+ (20)));f=f'/tmp/z-{len(fs):02d}.png';await pg.screenshot(path=f,clip={'x':x,'y':70,'width':300,'height':160});fs.append(f)
        subprocess.run(['montage',*fs,'-tile','3x5','-geometry','+3+3','/tmp/volz.png']);await b.close()
asyncio.run(main())
