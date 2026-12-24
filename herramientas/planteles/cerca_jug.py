# cuadros de cerca de una decisión (opcion -1: la jugada real entera), siguiendo a un futbolista. python3 cerca_jug.py salida id sem opcion sale t0,t1,paso [actor o yo] [zoom]
import asyncio,sys,io
from PIL import Image,ImageDraw
from playwright.async_api import async_playwright
from aud_jug import abre
O,ID,SEM,OP,SA,TT=sys.argv[1:7];AC=sys.argv[7] if len(sys.argv)>7 else 'yo';Z=float(sys.argv[8]) if len(sys.argv)>8 else 5
JS="""([id,sem,i,sale])=>{const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:99999';document.body.append(d);const J=__J(id,sem),X=Jugadas.monta(d,J,{quieto:true,suerte:()=>sale});window.__X=X;if(i>=0)X.pr.juega(i);else{const F=X.pr.F,j=mjMueve.arma(mjGuion.lista(F.g,Jugadas._K(J.o)));mjGuion.camara(j,Jugadas._P(!F.ata));X.pr.Jv=()=>j;X.pr.F.T=-1;}}"""
async def m():
    a,b,s=map(float,TT.split(','));I=[]
    async with async_playwright() as p:
        br,g=await abre(p,844,390,2);await g.evaluate(JS,[ID,int(SEM),int(OP),SA=='1']);await g.wait_for_timeout(500)
        await g.add_style_tag(content='.jg>:not(.pr-li){display:none!important}');t=a
        while t<=b+1e-6:
            await g.evaluate("([t,k,z])=>{const X=__X,J=X.pr.Jv(),j=t<X.pr.F.T?X.pr.base():J,a=k==='yo'?J.A.findIndex(q=>q.yo):+k,q=j.A[a].T[Math.min(j.N-1,Math.round(t*60))],p=Jugadas._P(!X.pr.F.ata)(q.x,q.y);X.L.pinta(j,t,[p[0],p[1]-12,z])}",[t,AC,Z])
            im=Image.open(io.BytesIO(await g.locator('.pr-li').screenshot()));w,h=im.size;im=im.crop((w//2-h//2,0,w//2+h//2,h)).resize((400,400));ImageDraw.Draw(im).text((6,6),f'{t:.2f}',fill='yellow');I.append(im);t+=s
        print(g.E[:3]);await br.close()
    S=Image.new('RGB',(2000,400*((len(I)+4)//5)))
    for n,i in enumerate(I):S.paste(i,(n%5*400,n//5*400))
    S.save(O,quality=90)
asyncio.run(m())
