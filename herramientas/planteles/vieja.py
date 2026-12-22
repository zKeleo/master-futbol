import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); c=await b.new_context(viewport={'width':844,'height':390},service_workers='block'); pg=await c.new_page(); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    v={'f':'/tmp/v0.html'}
    async def idx(r):
      t=open(v['f']).read(); a='render();escCargar();' if 'render();escCargar();' in t else 'cargaLista();pfIniciar();'; await r.fulfill(body=t.replace(a,a+'window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort())
    ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    await pg.goto('http://localhost:8765/index.html'); await ev("()=>{S.miPais='URU';while(!S.se.fin)jugarFecha();nuevaTemporada();for(let i=0;i<12;i++)jugarFecha();guardarYa()}")
    v['f']='/home/claude/master-futbol/index.html'; await pg.reload(); await pg.wait_for_timeout(500)
    print(await ev("()=>{const f=S.se.fecha;for(const t of ['inicio','temporada','ligas','copas','palmares','equipos','armado']){ui.tab=t;render()}abrir('equipo','t1');abrir('liga','uru1');ui.panel=null;while(!S.se.fin)jugarFecha();for(const t of ['temporada','ligas','palmares']){ui.tab=t;render()}nuevaTemporada();return [f,!!S.sinElegir,S.hist.length,S.pack.nombre]}"),err); await b.close()
asyncio.run(main())
