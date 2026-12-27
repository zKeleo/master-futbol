# abrir un paquete mientras se borra; y una liga con un club que falta: ni se abre a medias ni se cuelga
import asyncio
from playwright.async_api import async_playwright
async def m():
    html=open('/home/claude/r68/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;')
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        async def idx(r): await r.fulfill(body=html,content_type='text/html')
        await pg.route('**/index.html',idx);await pg.goto('http://localhost:8765/index.html');await pg.wait_for_selector('.in-bt')
        ev=lambda q:pg.evaluate('q=>__t(q)()',q)
        print('veinte carreras',await asyncio.wait_for(ev("""async()=>{const o={mal:0,sano:0,roto:0};for(let k=0;k<20;k++){const n=await cdpNuevo('mundo',{paises:['URU','ARG'],nombre:'x'});await cdpCierra();const B=cdpBorra(n.id);await new Promise(r=>setTimeout(r,k%5*3));const a=await cdpAbre(n.id);await B;if(a.mal)o.mal++;else{const P=CDP.p;if(!P||[...P.C.values()].every(l=>(l.teams||[]).every(i=>P.E.has(i))))o.sano++;else o.roto++;}CDP.p=null;}return o}"""),90))
        print('fantasma',await asyncio.wait_for(ev("""async()=>{await cdpNuevo('mundo',{paises:['URU'],nombre:'y'});const l=cdpLigas()[0],id=l.teams[l.teams.length-1];CDP.p.E.delete(id);const r=cdpCantidad(l.id,4);return[r,l.teams.length]}"""),20))
        print('faltante guardado',await asyncio.wait_for(ev("""async()=>{const n=await cdpNuevo('mundo',{paises:['URU'],nombre:'z'}),l=cdpLigas()[0],id=l.teams[3];await cdpCierra();await cdpTrans('readwrite',(p,d)=>d.delete(n.id+'|e|'+id));const a=await cdpAbre(n.id);const v=validarPack(cdpPack());return[a.mal||'abre',cdpC(l.id).teams.includes(id),cdpC(l.id).teams.length,v.slice(0,2)]}"""),20))
        await b.close()
asyncio.run(m())
