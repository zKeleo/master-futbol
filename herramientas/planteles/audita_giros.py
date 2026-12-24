# ¿alguien gira sobre sí mismo sin motivo? Cuenta, en las 59 jugadas y sus decisiones, los giros de más de 200 grados en menos de 1,2 segundos,
# y los que dan la vuelta por el lado largo. python3 audita_giros.py [ids]
import asyncio,sys
from playwright.async_api import async_playwright
from aud_jug import abre
SOLO=sys.argv[1].split(',') if len(sys.argv)>1 else None
JS="""([id,op,sale])=>{const J=__J(id,1),F=Jugadas._foto(J),g=op<0?F.g:mjDecide.sigue(F,op,sale,1).g,j=mjMueve.arma(mjGuion.lista(g,Jugadas._K(J.o))),n0=op<0?0:Math.round(F.T*60),o=[];let mx=0;
 j.A.forEach((a,k)=>{const Y=[a.T[0].ya];for(let n=1;n<j.N;n++)Y.push(Y[n-1]+Math.atan2(Math.sin(a.T[n].ya-a.T[n-1].ya),Math.cos(a.T[n].ya-a.T[n-1].ya)));let ult=-99;for(let n=n0;n<j.N-10;n+=4){for(const w of[45,72]){if(n+w>=j.N)continue;const d=Math.abs(Y[n+w]-Y[n])*57.3;if(d>200&&n-ult>60){ult=n;o.push(k+(a.yo?' yo':'')+' '+(n/60).toFixed(1)+' '+Math.round(d));}mx=Math.max(mx,d);}}});return{o,op:op<0?'real':F.op[op].k,mx}}"""
async def m():
    async with async_playwright() as p:
        b,g=await abre(p);ids=await g.evaluate('()=>Jugadas._G().map(g=>g.id)');n=t=0;M=[];K={}
        for id in ids:
            if SOLO and id not in SOLO or not SOLO and len(id)>3:continue
            for op,sa in((-1,True),(0,True),(0,False),(1,True),(1,False),(2,True),(2,False)):
                r=await g.evaluate(JS,[id,op,sa]);t+=1;n+=len(r['o']);q=K.setdefault(r['op'],[0,0]);q[0]+=1;q[1]+=len(r['o']);M.append((len(r['o']),id,r['op'],r['o'][:9]))
        print('giros raros',n,'en',t,'jugadas');print({k:round(v[1]/v[0],2) for k,v in K.items()});M.sort(key=lambda x:-x[0]);print([(i,o,x) for _,i,o,L in M for x in L if int(x.split()[-1])>228 or 'yo' in x],g.E[:3]);await b.close()
asyncio.run(m())
