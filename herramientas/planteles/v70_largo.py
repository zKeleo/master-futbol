# una carrera de 12 años de verdad en cada modo, para mirar las pantallas con datos reales
import asyncio,json,time
from base import corre
async def mk(modo):
    async def f(pg,ev):
        t=time.time()
        for i in range(12):
            r=await ev("""async()=>{const q=()=>{if(S.mj){const M=S.mj;if(M.of&&M.of.length){mjFirma(M.of[M.of.length-1]);return 'f '+nombre(S.mc.club);}mjSigue();return 's';}
              const m=S.mc;if(m.fuera||m.ofs&&m.ofs.length){const t=m.ofs&&m.ofs.length?m.ofs[0].t:ligas().find(l=>l.tier===1&&l.p==='URU').teams[4];mcFirmar(t);nuevaTemporada();return 'c '+nombre(t);}m.hasta=S.year+2;nuevaTemporada();return 'r';};
              if(hiRet())return'fin';const x=S.se.fin?q():'';let n=0;while(!S.se.fin&&n++<400){try{await jugarFecha();}catch(e){return 'mal '+e.stack;}if(S.mj){S.mj.sl=null;S.mj.ver=null;S.mj.le=null;}}const h=(S.mj||S.mc).his;return[x,S.year,n,JSON.stringify(h[h.length-1])];}""")
            print(modo,round(time.time()-t),r)
        await ev("()=>guardarYa()");await pg.wait_for_timeout(1500)
        L=await pg.evaluate("()=>Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage[k]]))")
        json.dump({'L':L,'S':await ev("()=>JSON.stringify(S)")},open(f'largo-{modo}.json','w'))
    await corre(modo,f)
for m in('mj','mc'):asyncio.run(mk(m))
