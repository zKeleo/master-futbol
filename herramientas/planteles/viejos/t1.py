import asyncio,sys,json
from playwright.async_api import async_playwright
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/'
PK=open('/home/claude/datos/sudamerica.json','rb').read()
SNAP="""()=>{const q=document.documentElement.cloneNode(true);q.querySelectorAll('script,link').forEach(e=>e.remove());return q.outerHTML}"""
async def foto(pg,n):
  await pg.screenshot(path=f'/home/claude/img/{n}.png'); open(f'/home/claude/img/{n}.html','w').write(await pg.evaluate(SNAP))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nom,w,h in [('tel',844,390),('tab',1180,820)]:
      c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,service_workers='block')
      pg=await c.new_page(); err=[]
      pg.on('pageerror',lambda e:err.append(str(e)))
      modo={'v':'falla'}
      async def ruta(r):
        if r.request.url.endswith('paquetes.json'): return await r.fulfill(status=404,headers={'access-control-allow-origin':'*'})
        if modo['v']=='falla': return await r.abort()
        await r.fulfill(body=PK,headers={'access-control-allow-origin':'*','content-type':'text/plain'})
      await pg.route(RAW+'**',ruta)
      async def idx(r):
        t=open('/home/claude/master-futbol/index.html').read(); assert t.count('render();escCargar();')==1
        await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
      await pg.route('**/index.html',idx)
      ev=lambda q:pg.evaluate('q=>__t(q)()',q)
      await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_selector('.bv'); await pg.wait_for_timeout(300)
      await foto(pg,f'{nom}-1oferta')
      if nom=='tel':
        await ev("()=>{ui.bv={fase:'bajando',p:.57};render()}"); await pg.wait_for_timeout(300); await foto(pg,f'{nom}-2baja')
        await ev("()=>{ui.bv=null;render()}")
        await pg.click('[data-act=bvBajar]'); await pg.wait_for_selector('.bv-error'); await foto(pg,f'{nom}-4error')
      modo['v']='ok'; await pg.click('[data-act=bvBajar]'); await pg.wait_for_selector('.bv-esc.llega'); await pg.wait_for_timeout(1100); await foto(pg,f'{nom}-3listo')
      await pg.wait_for_selector('.elige'); await pg.wait_for_timeout(300); await foto(pg,f'{nom}-5pais')
      print(nom,'pack',await ev("()=>[S.pack.nombre,!!S.sinElegir,Object.keys(ESC).length,S.year]"))
      await pg.click('[data-act=miPais]'); await pg.reload(); await pg.wait_for_timeout(600)
      print('recarga',await ev("()=>[S.pack.nombre,S.miPais,Object.keys(ESC).length,!!document.querySelector('.bv')]"))
      # sin paquete
      await ev("()=>{localStorage.clear()}"); await ev("()=>{S=inicial();armarTemporada();ui.tab='inicio';ui.bv=null;guardarYa();render()}")
      await pg.click('[data-act=bvSin]'); await pg.wait_for_selector('.elige'); await pg.wait_for_timeout(200); await foto(pg,f'{nom}-6inv')
      print('inventado',await ev("()=>[S.pack.nombre,!!S.sinElegir,validarPack(packInventado()),S.comps[0].teams.map(nombre).join(', '),new Set(Object.values(S.teams).map(t=>t.p+t.n)).size]"))
      await pg.click('[data-act=miPais]')
      print('sim',await ev("()=>{for(let i=0;i<3;i++){while(!S.se.fin)jugarFecha();nuevaTemporada();}ui.tab='ligas';render();return S.hist.length}"))
      print('err',err); await c.close()
    await b.close()
asyncio.run(main())
