# mira una decisión: python3 ve_jug.py salida.png id sem opcion sale t0,t1,paso [cols] [zoom-actor]   (cuadros con la cámara del juego)
import asyncio,sys,io
from PIL import Image,ImageDraw
from playwright.async_api import async_playwright
from aud_jug import abre
O,ID,SEM,OP,SA,TT=sys.argv[1:7];CO=int(sys.argv[7]) if len(sys.argv)>7 else 4;ZO=sys.argv[8] if len(sys.argv)>8 else ''
JS="""([id,sem,i,sale])=>{document.querySelector('#zz')?.remove();const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:99999';document.body.append(d);const J=__J(id,sem),X=Jugadas.monta(d,J,{quieto:true,suerte:()=>sale});window.__X=X;X.pr.juega(i);return X.pr.F.op.map(o=>o.t+' '+o.p.toFixed(2)).join(' | ')}"""
async def m():
    a,b,s=map(float,TT.split(','));I=[]
    async with async_playwright() as p:
        br,g=await abre(p);print(await g.evaluate(JS,[ID,int(SEM),int(OP),SA=='1']));await g.wait_for_timeout(500);print(await g.evaluate("()=>JSON.stringify(__X.pr.sg().r)"),await g.evaluate("()=>__X.pr.Jv().dura"))
        await g.evaluate("()=>{const J=__X.pr.Jv();J.de={J:__X.pr.base(),t:__X.pr.F.T}}")
        await g.add_style_tag(content='.jg>:not(.pr-li){display:none!important}')
        t=a
        while t<=b+1e-6:
            if ZO:
                sh=await g.evaluate("([t,k])=>{const X=__X,J=X.pr.Jv(),j=t<X.pr.F.T?X.pr.base():J,q=(k==='b')?j.B[Math.min(j.N-1,Math.round(t*60))]:j.A[+k].T[Math.min(j.N-1,Math.round(t*60))],p=Jugadas._P(!X.pr.F.ata)(q.x,q.y);X.L.pinta(j,t,[p[0],p[1]-14,7]);return 1}",[t,ZO])
            else: await g.evaluate("t=>__X.pr.ir(t,'va')",t)
            im=Image.open(io.BytesIO(await g.locator('.pr-li').screenshot()));im=im.crop((180,0,664,390)) if ZO else im;ImageDraw.Draw(im).text((6,6),f'{t:.2f}',fill='yellow');I.append(im);t+=s
        print(g.E[:3]);await br.close()
    w,h=I[0].size;k=min(1,1900/CO/w);w=int(w*k);h=int(h*k);S=Image.new('RGB',(w*CO,h*((len(I)+CO-1)//CO)))
    for n,i in enumerate(I):S.paste(i.resize((w,h)),((n%CO)*w,n//CO*h))
    S.save(O)
asyncio.run(m())
