from base import *
import hashlib
AR=AQ+'mundo-completo.json'
# aplicarPack con el azar fijo, y foto de la partida justo despues
HOOK='''()=>{const o=aplicarPack;aplicarPack=pk=>{__sem(7);const t=performance.now(),r=o(pk);window.__ms=performance.now()-t;const g=S.gid;delete S.gid;window.__snap=JSON.stringify(S);if(g)S.gid=g;window.__esc=JSON.stringify(ESC);window.__err=r;return r;};return 1}'''
RES='''()=>{const J=Object.values(S.jug||{}).flat(),E=Object.values(S.teams);return{pack:S.pack.nombre,clubes:E.length,comps:S.comps.length,ligas:ligas().length,copas:copas().length,clasicos:S.clasicos.length,campeones:Object.keys(S.campeones||{}).length,paises:Object.keys(S.paises).length,cont:(S.continentes||[]).length,clubesConPlantel:Object.keys(S.jug).length,jugadores:J.length,escudosDb:E.filter(t=>t.escudo==='db').length,escudosEnMemoria:Object.keys(ESC).length,anio:S.year}}'''
MUE='''()=>['Peñarol','Real Madrid','Flamengo','Al-Hilal','Inter Miami','Al Ahly','Cerrito','Kashima Antlers'].map(n=>{const t=Object.values(S.teams).filter(t=>t.n===n).sort((a,b)=>b.lv-a.lv)[0];if(!t)return n+' NO';const L=S.jug[t.id];return[n,lv(t.id),L.length,L.slice(0,2).map(j=>j[0]+' '+j[5]+'/'+j[6]+' '+puDe(j)).join(', '),kitT(t).e].join(' | ')})'''
TEMP='''()=>{__sem(11);S.config.ritmo='todos';const t=performance.now();let n=0;while(!S.se.fin&&n<400){jugarFecha();n++;}const c={};for(const id in S.se.ligas)c[id]=campeonesDe({camp:null,tabla:posiciones(id).map(r=>[r.id,r.pts])});return{fechas:n,ms:Math.round(performance.now()-t),fin:!!S.se.fin,c,txt:JSON.stringify(S.se).length}}'''
SE='()=>{const g=S.gid;delete S.gid;const e=S.escV;delete S.escV;const s=JSON.stringify(S);if(g)S.gid=g;if(e)S.escV=e;return s}'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();R={}
    # A: el camino de siempre
    pg=await pagina(b);await pg.goto(U);await pg.wait_for_selector('.in-bt');await pg.ev(HOOK)
    await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_selector('.bv-pk[data-v=mundo]');await pg.click('.bv-pk[data-v=mundo]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.elige',timeout=60000)
    await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]')
    R['A']={'res':await pg.ev(RES),'mue':await pg.ev(MUE),'snap':await pg.evaluate('__snap'),'esc':await pg.evaluate('__esc'),'ms':await pg.evaluate('__ms'),'temp':await pg.ev(TEMP)};R['A']['fin']=await pg.ev(SE)
    print('A pide',pg.pide,'errores',pg.err)
    # B: desde el archivo, sin red de paquetes. Hace falta una partida abierta para llegar a Armado
    pg=await pagina(b,red=False);await pg.goto(U);await pg.wait_for_selector('.in-bt');await pg.ev(HOOK)
    await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_timeout(600)
    print('B: en la pantalla de elegir, botones',await pg.evaluate("[...document.querySelectorAll('[data-act]')].map(e=>e.dataset.act+(e.dataset.v?':'+e.dataset.v:'')).join(' ')"))
    await pg.screenshot(path=AQ+'img/b0.png')
    print('B: fPack en pantalla',await pg.evaluate("!!document.querySelector('#fPack')"))
    await pg.click('[data-act=bvSin]');await pg.wait_for_timeout(400);await pg.screenshot(path=AQ+'img/b1.png')
    print('B: crear, botones',await pg.evaluate("[...document.querySelectorAll('[data-act]')].map(e=>e.dataset.act).join(' ')"))
    await pg.click('[data-act=crAzar]');await pg.wait_for_timeout(500)
    await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]');await pg.wait_for_timeout(300)
    await pg.click('[data-act=seguir]') if await pg.query_selector('[data-act=seguir]') else None
    await pg.click('[data-act=tab][data-v=armado]')
    async with pg.expect_file_chooser() as fc: await pg.click('[data-act=packArchivo]')
    t=time.time();await (await fc.value).set_files(AR);await pg.wait_for_selector('#packMsg',timeout=60000);print('B: importar tarda s',round(time.time()-t,1),await pg.inner_text('#packMsg'),'| cartel:',pg.dial[-1][:90])
    await pg.wait_for_timeout(300);await pg.screenshot(path=AQ+'img/b2.png')
    R['B']={'res':await pg.ev(RES),'mue':await pg.ev(MUE),'snap':await pg.evaluate('__snap'),'esc':await pg.evaluate('__esc'),'ms':await pg.evaluate('__ms')}
    print('B estado',await pg.ev('()=>({tab:ui.tab,sinElegir:S.sinElegir,miPais:S.miPais,escV:S.escV,mcN:S.mcN,ls:(localStorage.getItem(CLAVE)||"").length,extraEnPartida:"extra" in S})'))
    # elegir pais como en el camino normal
    await pg.ev("()=>{ui.tab='inicio';render()}");await pg.wait_for_timeout(300);await pg.screenshot(path=AQ+'img/b3.png')
    await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]')
    R['B']['temp']=await pg.ev(TEMP);R['B']['fin']=await pg.ev(SE)
    await pg.ev('()=>{guardarYa();render()}');await pg.wait_for_timeout(2500)
    await pg.reload();await pg.wait_for_selector('.in-bt');await pg.wait_for_timeout(4000)
    print('B recargado',await pg.ev(RES),await pg.ev('()=>({escV:S.escV,d26:S.d26,puV:S.puV,fecha:S.se.fecha,fin:!!S.se.fin})'),'pidio a la red',pg.pide)
    await pg.ev("()=>{ui.tab='equipos';ui.eqPais='URU';render()}");await pg.wait_for_timeout(500);await pg.screenshot(path=AQ+'img/b4.png')
    print('B errores',pg.err)
    for k in ['res','mue','snap','esc','temp','fin']:print(k,'IGUAL' if R['A'][k]==R['B'][k] or (k=='temp' and R['A'][k]['c']==R['B'][k]['c']) else 'DISTINTO',len(str(R['A'][k])),len(str(R['B'][k])))
    print(R['A']['res']);print(R['B']['res']);print('\n'.join(R['B']['mue']));print({k:{x:v for x,v in R[k]['temp'].items() if x!='c'} for k in R},'aplicar ms',R['A']['ms'],R['B']['ms'])
    json.dump(R,open(AQ+'comparacion.json','w'),ensure_ascii=False);await b.close()
with Srv(): asyncio.run(main())
