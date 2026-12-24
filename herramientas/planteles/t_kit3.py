# Los estilos en el motor de las jugadas, de frente, de costado y de espaldas. bash srv.sh; python3 t_kit3.py
import asyncio,io
from PIL import Image,ImageDraw
from playwright.async_api import async_playwright
from aud_jug import abre
C={'l':['f2f4f8','1f3f91'],'r':['f2c200','1c1c1c'],'g':['1f3f91','d0102e'],'v':['ffffff','d0102e'],'w':['0a1f5c','d0102e','ffffff'],'a':['0f7a3d','ffffff'],'o':['d0102e','1c1c1c'],'h':['1f3f91','f2c200'],'x':['ffffff','d0102e'],'z':['ffffff','1f3f91'],'m':['d0102e','1c1c1c'],'q':['ffffff','1f3f91'],'c':['ffffff','d0102e'],'y':['ffffff','1f3f91'],'u':['6cb6e4','ffffff'],'k':['ffffff','d0102e'],'f':['ffffff','d0102e'],'s':['d0102e','ffffff'],'j':['ffffff','d0102e','1c1c1c'],'t':['ffffff','7a1e3a','0f5a34'],'d':['d0102e','ffffff'],'n':['ffffff','d0102e','1f3f91']}
JS="""([e,c,W])=>{document.querySelector('#zz')?.remove();const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:99999';document.body.append(d);const J=__J(window.__id,1),x=v=>'#'+v,k={e,a:x(c[0]),b:x(c[1]),c:x(c[2]||'16244a'),m:null,sh:x(c[1]),so:x(c[0])};
 J.o.mio=J.o.riv={col:[k.a,k.b,k.c],pat:'rayas',kit:{...k,ma:[kitMan(k,0),kitMan(k,1)],pa:kitPan(e,51.4)}};const X=Jugadas.monta(d,J,{quieto:true,suerte:()=>true});window.__X=X;const Jv=X.pr.base(),t=X.pr.F.T,q=W.map(i=>Jv.A[i].T[Math.round(t*60)]);window.__v=[Jv,t,q];}"""
async def m():
    R=[]
    async with async_playwright() as p:
        br,g=await abre(p,844,390,2);M=open('mikit.js').read();q=M.index('function kitMan(');await g.add_script_tag(content=M[M.index('const kitR='):M.index('/* la camiseta de un equipo')]+M[q:M.index('\n',q)]);id=await g.evaluate("async()=>{const l=await (await fetch('jugadas.json')).json();return window.__id=l[3].id}")
        await g.evaluate(JS,['l',C['l'],[0]]);A=await g.evaluate("()=>{const[J,t]=__v;return J.A.map((a,i)=>[i,a.T[Math.round(t*60)].ya,!!a.arq])}");A=[a for a in A if not a[2]]
        W=[min(A,key=lambda a:abs((a[1]-o+180)%360-180))[0] for o in(0,60,120,180,240,300)];print(id,W)
        await g.add_style_tag(content='.jg>:not(.pr-li){display:none!important}')
        for e,c in C.items():
            await g.evaluate(JS,[e,c,W]);await g.wait_for_timeout(120);F=[]
            for n in range(len(W)):
                await g.evaluate("n=>{const X=__X,[J,t,q]=__v,p=Jugadas._P(!X.pr.F.ata)(q[n].x,q[n].y);X.L.pinta(J,t,[p[0],p[1]-13,9])}",n)
                im=Image.open(io.BytesIO(await g.locator('.pr-li').screenshot()));w,h=im.size;F.append(im.convert('RGB').crop((w//2-h//3,0,w//2+h//3,h)).resize((116,174)))
            s=Image.new('RGB',(116*len(F),174))
            for i,x in enumerate(F):s.paste(x,(i*116,0))
            ImageDraw.Draw(s).text((4,4),e,fill='yellow');R.append(s)
        print(g.E[:3]);await br.close()
    o=Image.new('RGB',(696*2+8,174*((len(R)+1)//2)))
    for i,x in enumerate(R):o.paste(x,(i%2*704,i//2*174))
    o.save('/tmp/k3.png')
asyncio.run(m())
