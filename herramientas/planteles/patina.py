# cuánto se mueve cada pie mientras está apoyado (tendría que ser casi nada), y los saltos de una pose a la otra
import asyncio
from playwright.async_api import async_playwright
JS="""()=>{const o={};for(const k in mjPr.J){const J=mjPr.J[k];o[k]=J.A.map((a,i)=>{let sl=0,ap=0,mx=0,tm=0,pv=null,pp=null;for(let n=0;n<J.N-2;n++){const q=a.T[n],t=n/60,p=mjMueve.clava(mjMueve.pose(a,q,t).p,q);const pt=[-1,1].map(l=>{const u=mjMueve.punta(p,l),c=Math.cos(q.ya),s=Math.sin(q.ya),k=.025;return[q.x+(u[0]*c-u[1]*s)*k,q.y+(u[0]*s+u[1]*c)*k,u[2]]});
 if(pp){const b=pt[0][2]<pt[1][2]?0:1;if(pt[b][2]<8&&q.v>1){sl+=Math.hypot(pt[b][0]-pp[b][0],pt[b][1]-pp[b][1])*60;ap++;}}
 if(pv){let m=0;p.v.forEach((d,h)=>{const e=Math.acos(Math.max(-1,Math.min(1,d[0]*pv[h][0]+d[1]*pv[h][1]+d[2]*pv[h][2])))*57.3*60;if(e>m)m=e;});if(m>mx){mx=m;tm=t;}}pv=p.v;pp=pt;}
 return (a.base.num)+': patina '+(sl/Math.max(1,ap)).toFixed(1)+' m/s, giro max '+Math.round(mx)+' g/s en '+tm.toFixed(2)})}return o}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':844,'height':390});await g.goto('file:///home/claude/img/prueba-adentro.html');await g.wait_for_timeout(300)
        for k,v in (await g.evaluate(JS)).items():
            print(k);[print('  ',x) for x in v]
        await b.close()
asyncio.run(m())
