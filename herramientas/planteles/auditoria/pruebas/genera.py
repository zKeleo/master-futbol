# Partidas sanas de los tres modos para las pruebas. Quedan en salida/partida-MODO.json (lo que hay en localStorage, entero)
import asyncio,json,time;from aud_base import *
async def m(car):
    s=sirve(car)
    async with async_playwright() as p:
        for modo in('sim','mc','mj'):
            t=time.time();J=Juego(car);await J.abre(p,marcas=False);await J.empieza(modo)
            if modo=='mj':await J.ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:'URU',pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);}")
            if modo=='mc':await J.ev("()=>{const l=ligas()[0];if(!ui.mcn){S.mcN=1;ui.tab='inicio';render();}ui.mcn=ui.mcn||{paso:'dt',dt:{n:'Ana Prueba',p:l.p,e:45,o:'futbolista',es:'parejo',c:0}};mcFirmar(l.teams[3]);delete S.mcN;}")
            r=await J.ev("()=>{S.config.ritmo='todos';if(!S.miPais)S.miPais=ligas()[0].p;usarMiPais();let e=null;try{for(let y=0;y<2;y++){let i=0;while(!S.se.fin&&i++<200)jugarFecha(true);if(S.mj)S.mj.of=[];if(!y)nuevaTemporada();}}catch(x){e=String(x.stack).slice(0,300)}ui.rev=null;ui.panel=null;render();guardarYa();return[e,partidaTxt().length,S.year,S.hist.length]}")
            await J.pg.wait_for_timeout(1500);L=await J.pg.evaluate("()=>({...localStorage})")
            json.dump(L,open(f'{AQUI}/../salida/partida-{modo}.json','w'));print(modo,r,J.err[:3],{k:len(v) for k,v in L.items()},round(time.time()-t,1));await J.cierra()
asyncio.run(m(sys.argv[1]))
