# ¿algún brazo (o pierna) salta de adelante a atrás del cuerpo? Mira todos los cuadros de las 59 jugadas y sus decisiones. python3 audita_brazos.py [ids]
import asyncio,sys,json
from playwright.async_api import async_playwright
from aud_jug import abre
SOLO=sys.argv[1].split(',') if len(sys.argv)>1 else None
JS="""([id,op,sale])=>{const J=__J(id,1),F=Jugadas._foto(J),P=Jugadas._P(!F.ata),g=op<0?F.g:mjDecide.sigue(F,op,sale,1).g,j=mjMueve.arma(mjGuion.lista(g,Jugadas._K(J.o)));mjGuion.camara(j,P,{H:700,asp:.5,z0:2.75,z1:3.4});
 let s=0,cu=0;const o=[];const ant={};for(let n=op<0?0:Math.round(F.T*60);n<j.N-1;n++){const E=mjMueve.escena(j,P,n/60,null);for(const q of E.L){cu++;const r=mj2d.orden(P,q),k=q.id,a=ant[k];if(a)for(const x of['bd','bi'])if((a[x]>0)!==(r[x]>0)&&Math.max(r['t'+x],a['t'+x])>.12){s++;if(o.length<9)o.push(k+' '+x+' '+(n/60).toFixed(2)+' tapa '+Math.max(r['t'+x],a['t'+x]).toFixed(2));}
   if(a&&a.p!==r.p&&r.tp>.25)o.pi=(o.pi||0)+1;ant[k]=r;}}return{s,cu,o:[...o],p:o.pi||0}}"""
async def m():
    async with async_playwright() as p:
        b,g=await abre(p);ids=await g.evaluate('()=>Jugadas._G().map(g=>g.id)');T=[0,0,0,0];M=[]
        for id in ids:
            if SOLO and id not in SOLO:continue
            for op,sa in((-1,True),(0,True),(1,False),(2,True)):
                r=await g.evaluate(JS,[id,op,sa]);T[0]+=r['s'];T[1]+=r['cu'];T[2]+=r['p'];T[3]+=1;M.append((r['s'],id,op,r['o']))
        print('saltos de brazo',T[0],'cruces de pierna',T[2],'en',T[3],'jugadas,',T[1],'dibujos');M.sort(reverse=True,key=lambda x:x[0]);print(M[:8],g.E[:3]);await b.close()
asyncio.run(m())
