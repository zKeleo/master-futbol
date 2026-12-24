# mira una volada y una patada cuadro por cuadro: python3 t_vol.py semilla indice...
import asyncio,sys,subprocess
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.5);er=[];pg.on('pageerror',lambda e:er.append(str(e)))
        await pg.goto('http://localhost:8766/pen.html');await pg.wait_for_timeout(300)
        print(await pg.evaluate('''s=>{const J=Jugadas,P=n=>['A','B','C','D','E','F'].map((x,i)=>({nom:x+n,num:9-i,car:i*3+n}));window.X=J.tanda(document.querySelector('#e'),{pen:[4,3],sem:s,quieto:2,mio:{kit:{col:['#F2F4F8','#1f45a8','#fff'],pat:'rayas'},pat:P(0),arq:{nom:'A',car:5}},riv:{kit:{col:['#f0c922','#111','#111'],pat:'lisa'},pat:P(1),arq:{nom:'B',car:8}}});return X.T.map((x,i)=>i+':'+x.que+' '+JSON.stringify([x.g.golero.hace,x.g.golero.lado,x.g.golero.D,x.g.golero.Z,x.g.golero.queda,x.g.pel[1].pen]))}''',int(sys.argv[1])))
        for i in map(int,sys.argv[2:]):
            t1=await pg.evaluate(f'X.T[{i}].g.golero.t');fs=[]
            for k,d in enumerate([-1.5,-1.0,-.75,-.6,-.45,-.33,-.22,-.12,-.04,.04,.14,.25,.4,.6,1.0,1.6]):
                await pg.evaluate(f'X.ve({i},{max(0,t1+d)})');f=f'/tmp/v-{k:02d}.png';await pg.screenshot(path=f,clip={'x':190,'y':50,'width':500,'height':330});fs.append(f)
            subprocess.run(['montage',*fs,'-tile','4x4','-resize','560x','-geometry','+3+3',f'/tmp/vol{i}.png'])
        print(er);await b.close()
asyncio.run(main())
