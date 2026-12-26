from base import *
AR=AQ+'mundo-completo.json';H=open(J+'index.html').read();GAN='let grande=false;'
def servir(h):
    async def f(r): await r.fulfill(body=h.replace(GAN,'window.__t=c=>eval(c);'+GAN,1),content_type='text/html')
    return f
def cambio(h):
    def rep(a,b):
        nonlocal h
        assert h.count(a)==1,(h.count(a),a[:80]);h=h.replace(a,b)
    # 1) boton en la pantalla de elegir paquete  2) terminar igual que cuando se baja
    rep('''const sin=`<button class="btn sec" data-act="bvSin"><b>Crear mis torneos</b><span>Tus clubes, tus reglas</span></button>`;''','''const sin=`<button class="btn sec" data-act="bvSin"><b>Crear mis torneos</b><span>Tus clubes, tus reglas</span></button><button class="btn sec" data-act="packArchivo"><b>Cargar un archivo</b></button><input type="file" accept=".json,application/json" data-ch="fPack" id="fPack" hidden>`;''')
    rep('''if(!confirm(`¿Cargar el paquete “${pk.nombre}”''','''if(!S.sinElegir&&!confirm(`¿Cargar el paquete “${pk.nombre}”''')
    rep('''aplicarPack(pk);ajustarUi();ui.tab='armado';msgPack(''','''const nuevo=enBienvenida();aplicarPack(pk);if(nuevo)return bvTermina();S.escV=1;ajustarUi();ui.tab='armado';msgPack(''')
    return h
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    # 1. hoy: Mi club -> clubes al azar -> firmar -> cargar el archivo desde Armar torneos
    pg=await pagina(b,red=False);await pg.goto(U);await pg.wait_for_selector('.in-bt')
    await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=mc]');await pg.wait_for_timeout(300);await pg.click('[data-act=bvSin]');await pg.click('[data-act=crAzar]');await pg.wait_for_timeout(500)
    await pg.ev("()=>{const l=ligas()[0];ui.mcn=ui.mcn||{};return S.mcN}")
    await pg.fill('.mc-form input','Prueba');await pg.click('[data-act=mcAClub]');await pg.click('[data-act=mcVerClubes]');await pg.click('[data-act=mcFirma]');await pg.click('[data-act=mcFirma]');await pg.wait_for_timeout(300)
    print('Mi club al azar',await pg.ev('()=>[!!S.mc,S.pack.nombre]'))
    await pg.ev("()=>{ui.tab='armado';render()}");await pg.set_input_files('#fPack',AR);await pg.wait_for_timeout(3000)
    print('HOY, archivo cargado estando en Mi club:',await pg.ev('()=>({mc:!!S.mc,mcN:S.mcN||0,pack:S.pack.nombre,tab:ui.tab,clubes:Object.keys(S.teams).length})'),pg.err)
    # exportar el Mundo y ver que se pierde
    r=await pg.ev('''()=>{const e=exportarPack();return{err:validarPack(e),claves:Object.keys(e),cont:!!e.continentes,extra:!!e.extra,mb:+(packTexto(e).length/1e6).toFixed(1),esc:e.equipos.filter(t=>t.escudo).length,jug:e.equipos.reduce((s,t)=>s+(t.pl||[]).length,0)}}''');print('Descargar este paquete:',r)
    # copia de partida: ¿lleva los escudos?
    r=await pg.ev('''()=>{const g=JSON.stringify({formato:'master-futbol-partida',version:1,partida:S});return[g.length,(g.match(/data:image/g)||[]).length]}''');print('Guardar una copia: letras, imagenes adentro',r)
    # link
    async def pr(r): await r.fulfill(body=open(AR,'rb').read(),headers={'access-control-allow-origin':'*'},content_type='application/json')
    await pg.route('https://ejemplo.test/mundo.json',pr);await pg.ev("()=>{ui.tab='armado';ui.packMsg=null;render()}");await pg.fill('#packUrl','https://ejemplo.test/mundo.json');await pg.click('[data-act=packLink]');await pg.wait_for_selector('#packMsg',timeout=30000);print('por link:',await pg.inner_text('#packMsg'),await pg.ev('()=>Object.values(S.teams).filter(t=>t.escudo==="db").length'))
    # celular lento
    cd=await pg.context.new_cdp_session(pg);await cd.send('Emulation.setCPUThrottlingRate',{'rate':6});await pg.ev("()=>{ui.packMsg=null;render()}");t=time.time();await pg.set_input_files('#fPack',AR);await pg.wait_for_selector('#packMsg',timeout=60000);print('importar con la compu 6 veces mas lenta, s',round(time.time()-t,1));await pg.context.close()
    # 2. con el cambio minimo: los tres modos desde el archivo
    for modo in('sim','mc','mj'):
        pg=await pagina(b,red=False);await pg.unroute('**/index.html');await pg.route('**/index.html',servir(cambio(H)));await pg.goto(U);await pg.wait_for_selector('.in-bt')
        await pg.click('[data-act=paNueva]');await pg.click(f'[data-act=nmModo][data-v={modo}]');await pg.wait_for_selector('[data-act=packArchivo]');
        if modo=='sim':await pg.screenshot(path=AQ+'img/c0.png')
        await pg.set_input_files('#fPack',AR)
        await pg.wait_for_selector({'sim':'.elige','mc':'.mc-dt','mj':'.mj-cr'}[modo],timeout=60000);await pg.wait_for_timeout(300);await pg.screenshot(path=AQ+f'img/c-{modo}.png')
        if modo=='mc':
            await pg.fill('.mc-form input','Prueba');await pg.click('[data-act=mcAClub]');await pg.click('[data-act=mcVerClubes]');await pg.click('[data-act=mcFirma]');await pg.click('[data-act=mcFirma]')
            await pg.ev("()=>{S.config.ritmo='todos';for(let i=0;i<6;i++)jugarFecha();render()}")
        if modo=='mj': await pg.ev("()=>{Object.assign(S.mjN,{n:'Prueba Uno',p:'URU',pu:9,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);for(let i=0;i<4;i++)jugarFecha();render()}")
        print('CON EL CAMBIO',modo,await pg.ev('()=>({mc:S.mc?nombre(S.mc.club):0,mj:!!S.mj,pack:S.pack.nombre,clubes:Object.keys(S.teams).length,fecha:S.se.fecha,esc:Object.keys(ESC).length})'),'avisos',pg.dial,'errores',pg.err);await pg.context.close()
    await b.close()
with Srv(): asyncio.run(main())
