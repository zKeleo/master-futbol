# cuadros de las jugadas en lienzo: filma3.py salida columnas 'i,t0,t1,paso[,zoom]' ... (zoom>0: de cerca sobre la pelota; 'i:a' de cerca sobre el actor a)
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
PAG=__import__('os').environ.get('PAG','reales')
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':844,'height':390});E=[];g.on('pageerror',lambda e:E.append(str(e)));g.on('console',lambda c:E.append(c.text) if c.type=='error' else None);await g.goto('file:///home/claude/img/'+PAG+'-adentro.html');await g.wait_for_timeout(700);print(E)
        await g.evaluate("()=>{mjPr.para&&mjPr.para();for(const q of ['.pt-m','.re-ti','.re-op','.jg-op','.pr-ge']){const e=document.querySelector(q);if(e)e.style.display='none'}}");C=int(sys.argv[2]);F=[]
        for q in sys.argv[3:]:
            a=q.split(',');i,ac=(a[0].split(':')+[None])[:2];t=float(a[1]);z=float(a[4]) if len(a)>4 else 0
            while t<=float(a[2])+1e-6:
                if z or ac:await g.evaluate("([i,ac,t,z])=>{const j=(mjPr.da?mjPr.da(i):mjPr.J[Object.keys(mjPr.J)[i]]),n=Math.min(j.N-1,Math.round(t*60)),q=ac==null?j.B[n]:j.A[ac].T[n],[x,y,e]=mjPr.P(q.x,q.y,ac==null?q.z:1.2);mjPr.L.pinta(j,t,[x,y,z||6])}",[int(i),None if ac is None else int(ac),t,z])
                else:await g.evaluate("([i,t])=>mjPr.pinta(mjPr.da?i:Object.keys(mjPr.J)[i],t)",[int(i),t])
                f=f'/tmp/k{len(F)}.png';await g.screenshot(path=f);F.append((f,z or ac));t+=float(a[3])
        await b.close();w=1800//C
        S=[(lambda im:im.crop((227,0,617,390)) if z else im)(Image.open(f).convert('RGB')) for f,z in F];h=max(w*s.height//s.width for s in S);R=Image.new('RGB',(w*C,(h+2)*((len(S)+C-1)//C)))
        for i,s in enumerate(S):R.paste(s.resize((w-2,w*s.height//s.width)),(w*(i%C),(h+2)*(i//C)))
        R.save(sys.argv[1])
asyncio.run(m())
