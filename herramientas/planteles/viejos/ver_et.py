import asyncio,re,sys
from playwright.async_api import async_playwright
SNAP="()=>{const q=document.documentElement.cloneNode(true);q.querySelectorAll('script,link').forEach(e=>e.remove());return q.outerHTML}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for dev,w,h in [('tel',844,390),('tab',1180,820)]:
      pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=1.5); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
      async def idx(r):
        t=open('/home/claude/master-futbol/index.html').read(); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
      await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort())
      await pg.add_init_script("let _s=7;Math.random=()=>{_s=(_s*16807)%2147483647;return _s/2147483647}")
      await pg.goto('http://localhost:8765/index.html'); await pg.evaluate("j=>{window.PK=JSON.parse(j)}",open('/home/claude/datos/sudamerica.json').read())
      ev=lambda q:pg.evaluate('q=>__t(q)()',q)
      async def foto(n,y=0):
        await pg.wait_for_timeout(350); await pg.evaluate("y=>scrollTo(0,y)",y); await pg.wait_for_timeout(80)
        await pg.screenshot(path=f'/home/claude/img/{dev}-{n}.png'); open(f'/home/claude/img/{dev}-{n}.html','w').write(await pg.evaluate(SNAP))
      await ev("()=>{aplicarPack(window.PK);delete S.sinElegir;S.miPais='URU';usarMiPais();S.config.ritmo='todos';while(!S.se.fin)jugarFecha();nuevaTemporada();window.j=n=>{while(S.se.fecha<n)jugarFecha()};j(27);ui.tab='ligas';ui.liga='uru1';ui.pais='URU';render()}")
      await foto('uru-cl')
      await ev("()=>{ui.etapa={uru1:'int'};render()}"); await foto('uru-int')
      await ev("()=>{ui.etapa={uru1:'prom'};render()}"); await foto('uru-prom')
      await ev("()=>{ui.pais='ARG';ui.liga='arg1';ui.etapa={arg1:'app'};render()}"); await foto('arg-po')
      await ev("()=>{ui.etapa={};render()}"); await foto('arg-cl')
      await ev("()=>{j(41);ui.pais='URU';ui.liga='uru1';ui.etapa={};render()}"); await foto('uru-fin')
      await ev("()=>{ui.tab='armado';ui.emAb=null;abrir('liga','uru1')}"); await pg.wait_for_timeout(300); await pg.evaluate("()=>{document.querySelector('#panel').scrollTop=250}"); await foto('ed1')
      await ev("()=>{ui.emAb='int';render()}"); await pg.evaluate("()=>{const p=document.querySelector('#panel');p.scrollTop=document.querySelector('.em-lista').offsetTop-20}"); await foto('ed2')
      await ev("()=>{ui.tab='equipos';ui.eqPais='URU';ui.emAb=null;abrir('equipo','t1')}"); await foto('ficha1')
      await ev("()=>{ui.eqPais='ARG';abrir('equipo','t34')}"); await foto('ficha2')
      await ev("()=>{ui.tab='armado';abrir('liga','uru1')}")
      if dev=='tel':
        # recorrer el editor como un usuario
        await pg.click('[data-act=emModelo][data-v=arg]'); await pg.click('[data-act=emMas][data-v=llave]')
        print('editor',await ev("()=>[comp('uru1').etapas.map(e=>e.n),revisarEtapas(comp('uru1')),modeloDe(comp('uru1'))]"))
        for m in ['iv','i','uru','cuad','liguilla','arg']:
          await pg.click(f'[data-act=emModelo][data-v={m}]')
          print(m,await ev("()=>{const a=comp('uru1');const x=clone(S);while(!S.se.fin)jugarFecha();nuevaTemporada();while(!S.se.fin)jugarFecha();const l=S.hist[S.hist.length-1].ligas.uru1;const r=[S.se.ligas.uru1.rounds.length,JSON.stringify((l.camp||[]).map(c=>[c[0],nombre(c[1])])),nombre(l.tabla[0][0])];S=x;return r}"))
      print(dev,err); await pg.close()
    await b.close()
asyncio.run(main())
