# La simulación no cambia: con la misma suerte, la misma carrera antes y después. python3 igual.py CARPETA ANTES.html DESPUES.html [años]
import asyncio,sys,json;from aud_base import *;from rob import Rob,SAL
SEM="(()=>{let a=777;Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};window.__sem=x=>{a=x}})()"
JUE="""N=>{S.config.ritmo='todos';const o=[];let e='';try{for(let y=0;y<N;y++){let i=0;while(!S.se.fin&&i++<300){if(S.mj&&S.mj.le)mjCura();jugarFecha(true);}if(S.mj)S.mj.of=[];o.push(S.year);nuevaTemporada();}}catch(x){e=String(x).slice(0,120)}const h=x=>{const s=(JSON.stringify(x)||'').replace(/\\\\"|”/g,'”');let q=0;for(let i=0;i<s.length;i++)q=q*31+s.charCodeAt(i)|0;return[s.length,q]};return[o,e,h(S.teams),h(S.comps),h(S.jug),h(S.hist),h(S.se),h(S.mc),h(S.mj),h(Math.random())]}"""
async def main(car,A,B,N):
    s=sirve(car);ok=True
    async with async_playwright() as p:
        b=await p.chromium.launch();L=[]
        for h in(A,B):
            r=Rob(car,open(h,encoding='utf-8').read());r.b=b;V={}
            for m in('sim','mc','mj'):
                J=await r.nuevo(json.load(open(SAL+f'partida-{m}.json')),extra=SEM);a=await r.abrio();await asyncio.sleep(1.2);await J.ev('()=>{__sem(4242)}');V['seguir '+m]=await J.ev(JUE,N);await r.fin()
            J=await r.nuevo({},extra=SEM);await r.abrio();await J.ev("async()=>{ui.modoOk=true;await bvPreguntar();ui.pq='sudamerica';__sem(99);bvBajar();}")
            for _ in range(60):
                await asyncio.sleep(.5)
                if await J.ev('()=>!S.sinElegir'):break
            await asyncio.sleep(1);await J.ev("()=>{__sem(5);S.miPais='URU'}");V['paquete nuevo']=await J.ev(JUE,1);await r.fin();L.append(V)
        await b.close()
    for k in L[0]:
        i=L[0][k]==L[1][k];ok&=i;print('IGUAL' if i else 'DISTINTO',k,L[0][k][0],L[0][k][1],L[0][k][5],'' if i else 'cambia: '+', '.join(n for n,x,y in zip('años error clubes torneos jugadores historia temporada miclub mijugador azar'.split(),L[0][k],L[1][k]) if x!=y))
    s.shutdown();s.server_close();return ok
if __name__=='__main__':sys.exit(0 if asyncio.run(main(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]) if len(sys.argv)>4 else 2)) else 1)
