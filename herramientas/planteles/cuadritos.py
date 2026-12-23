# un futbolista de cerca, cuadro por cuadro: cuadritos.py jugada actor t0 t1 paso -> img/tira.png
import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':844,'height':390},device_scale_factor=1)
        await pg.goto('file:///home/claude/img/prueba-adentro.html');await pg.wait_for_timeout(300);F=[]
        await pg.evaluate("()=>{mjPr.est('va');document.querySelector('header').style.display='none';document.querySelector('.pt-m').style.display='none'}");await pg.wait_for_timeout(900)
        for q in sys.argv[1:]:
            k,a,t0,t1,pa=q.split(',');t=float(t0)
            while t<=float(t1)+1e-6:
                await pg.evaluate("""([k,a,t])=>{mjPr.pinta(k,t);const q=mjPr.J[k].A[a].T[Math.round(t*60)],[x,y,e]=mjPr.P(q.x,q.y),s=document.querySelector('.pr-ge'),f=document.querySelector('.pr-fo');const w=e*3.6*844/390*1.15,h=w*390/844,z=844/w;s.setAttribute('viewBox',`${x-w/2} ${y-h*.72} ${w} ${h}`);f.style.transform=`translate(${-(x-w/2)*z}px,${-(y-h*.72)*z}px) scale(${z/1.6})`}""",[k,int(a),t])
                f=f'/tmp/q{len(F)}.png';await pg.screenshot(path=f,clip=dict(x=212,y=0,width=420,height=390));F.append(f);t+=float(pa)
        await br.close();c=8;R=Image.new('RGB',(210*c,197*((len(F)+c-1)//c)))
        for i,f in enumerate(F):R.paste(Image.open(f).convert('RGB').resize((208,193)),(210*(i%c),197*(i//c)))
        R.save('/home/claude/img/tira.png')
asyncio.run(m())
