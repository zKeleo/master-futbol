import asyncio,sys,glob
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=1.5)
        er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.on('console',lambda m:m.type=='error' and er.append(m.text))
        await pg.goto('http://localhost:8766/pen.html');await pg.wait_for_timeout(400)
        print(er);print(await pg.evaluate('''()=>{const J=Jugadas,P=n=>['Suárez','Viñas','Núñez','Pellistri','Torres','Olivera'].map((x,i)=>({nom:x+n,num:9-i,car:i*3+n}));
          window.X=J.tanda(document.querySelector('#e'),{pen:[4,3],sem:SEM,quieto:2,mio:{kit:{col:['#F2F4F8','#1f45a8','#fff'],pat:'rayas'},pat:P(0),arq:{nom:'A',car:5}},riv:{kit:{col:['#f0c922','#111','#111'],pat:'lisa'},pat:P(1),arq:{nom:'B',car:8}}});
          const t=performance.now();for(let i=0;i<X.T.length;i++)X.haz(i);const ms=(performance.now()-t)/X.T.length;
          const c={};for(let s=0;s<3000;s++)for(const r of [[5,4],[3,1],[4,2]]){const L=J._orden(r,J._dado(s));c[r+'/'+L.length]=(c[r+'/'+L.length]||0)+1;}
          return [ms,X.L.length,X.T.map(x=>x.e+x.que+x.t1.toFixed(2)).join(' '),JSON.stringify(c)]}'''.replace('SEM',sys.argv[1])))
        n=await pg.evaluate('X.T.length');ya=set()
        for i in range(n):
            q=await pg.evaluate(f'X.T[{i}].que')
            if q in ya: continue
            ya.add(q);t1=await pg.evaluate(f'X.T[{i}].t1')
            for k,t in enumerate([.9,1.48,t1-.12,t1+.02,t1+.4,t1+1.2]):
                await pg.evaluate(f'X.ve({i},{t})');await pg.screenshot(path=f'/tmp/pe-{q}-{k}.png')
        print(er);await b.close()
asyncio.run(main())
