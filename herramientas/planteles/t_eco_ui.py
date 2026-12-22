# las pantallas de Instalaciones y Las cuentas, con toques de verdad, en celular y en tablet
import asyncio,sys
PTO=sys.argv[1] if len(sys.argv)>1 else '8765'
src=open('/home/claude/scripts/v17.py').read().replace("D='/home/claude/master-futbol-paquetes/'","D='/home/claude/pq/'").replace('v17-','eco-').replace('8765',PTO)
i=src.index("await pg.click('.bv-pk[data-v=mundo]')")
exec(src[:i]+"""await pg.wait_for_timeout(400)
    await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.elige',timeout=30000);await pg.click('.pais[data-v=URU]');await pg.click('[data-act=miPais]')
    await ev("()=>{S.config.ritmo='todos';ui.mcn={dt:{n:'Bruno Olivera',p:'URU',e:39,o:'futbolista',es:'parejo',c:0,y:S.year}};mcFirmar(Object.values(S.teams).find(t=>t.n==='Peñarol').id);render()}")
    cab='''()=>{const o=[];const W=innerWidth,H=innerHeight;for(const e of document.querySelectorAll('#vista button,.ec-det *,.ec-cu *,.ec-gr *')){const r=e.getBoundingClientRect();if(!r.width)continue;if(e.tagName==='BUTTON'&&r.height<43.5)o.push('chico '+e.textContent.slice(0,20)+' '+r.height);if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline')o.push('cortado '+e.className+' '+e.textContent.slice(0,30));if(r.right>W)o.push('afuera '+e.className);}const m=document.querySelector('.ec-ins,.ec-cu');return{o:o.slice(0,8),abajo:m&&Math.round(m.getBoundingClientRect().bottom),H,W,ancho:document.documentElement.scrollWidth}}'''
    async def ver(n):
        await foto(n);print(n,await pg.evaluate(cab))
    await pg.click('[data-act=tab][data-v=mcClub]');await ver('1club')
    await pg.click('[data-act=ecVer][data-v=ins]');await ver('2ins0')
    await pg.click('[data-act=ecVer][data-v=cuentas]');await ver('3cu0')
    for k in range(17): await ev("()=>jugarFecha()")
    await ev("()=>render()");await ver('4cu')
    await pg.click('[data-act=ecVer][data-v=ins]');await pg.click('[data-act=ecK][data-v=can]');await ver('5ins');p0=await ev("()=>S.mc.plata")
    await pg.click('[data-act=ecObra]');await ver('6toca');await pg.click('[data-act=ecObra]');await ver('7obra');print('gastó',p0-await ev("()=>S.mc.plata"),await ev("()=>JSON.stringify(ec().ob)"))
    for k in range(8): await ev("()=>jugarFecha()")
    await pg.click('[data-act=tab][data-v=mcSem]');await ver('8sem');print(await ev("()=>JSON.stringify([ec().ins,ec().ob])"))
    for k in['pre','med','fis','est']:
        await pg.click('[data-act=tab][data-v=mcClub]');await pg.click(f'[data-act=ecK][data-v={k}]');await ver('9'+k)
    await ev("()=>{while(!S.se.fin)jugarFecha();ui.ecV='cuentas';render()}");await ver('10fin')
    print(await ev("()=>({ul:ec().ul,an:ec().an,hin:ec().hin,sumaOk:S.mc.plata})"))
    await ev("()=>{nuevaTemporada();for(let i=0;i<10;i++)jugarFecha();mcMover('ventas',2400000,'Venta de un delantero');mcMover('compras',-S.mc.plata-900000,'Fichaje de un volante');render()}");await ver('11rojo');await ev("()=>{ui.ecV='ins';render()}");await ver('12rojo');await pg.click('[data-act=tab][data-v=mcSem]');await ver('13rojo')
    await pg.set_viewport_size({'width':1180,'height':820});await pg.click('[data-act=tab][data-v=mcClub]');await ver('14tab');await pg.click('[data-act=ecVer][data-v=cuentas]');await ver('15tab')
    await ev("()=>{guardarYa()}");t=await ev("()=>S.mc.plata+'|'+JSON.stringify(ec())");await pg.reload();await pg.wait_for_timeout(1500);print('guarda y vuelve igual:',t==await ev("()=>S.mc.plata+'|'+JSON.stringify(ec())"))
    print('errores',err);await b.close()
asyncio.run(main())
""")
