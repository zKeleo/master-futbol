import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':844,'height':390},service_workers='block');pg=await c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));av=[]
    pg.on('dialog',lambda d:(av.append(d.message),asyncio.ensure_future(d.accept())))
    lim='4.3e6'
    async def idx(r): await r.fulfill(body=open('/home/claude/master-futbol/index.html').read().replace('let grande=false;','window.__t=c=>eval(c);let grande=false;').replace('let LIMITE_TXT=4.3e6','let LIMITE_TXT='+lim),content_type='text/html')
    await pg.route('**/index.html',idx);await pg.route('**/paquetes.json',lambda r:r.abort());ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    PK=json.load(open('/home/claude/datos/europa.json'));PN=json.load(open('/home/claude/datos/norteamerica.json'))
    await pg.goto('http://localhost:8765/index.html')
    await pg.evaluate('pk=>__t("(pk)=>{aplicarPack(pk);delete S.sinElegir;S.miPais=\'ENG\';for(let i=0;i<5;i++)jugarFecha();guardarYa()}")(pk)',PK);await pg.wait_for_timeout(400)
    E="()=>[S.gid||'p1',S.pack.nombre,S.year,S.se.fecha,Object.keys(ESC).length,localStorage.getItem(CLAVE).length,PG.hay]"
    print('chica',await ev(E))
    lim='1000';await pg.reload();await pg.wait_for_timeout(500);await ev("()=>{for(let i=0;i<4;i++)jugarFecha();guardarYa();jugarFecha();guardarYa();}");await pg.wait_for_timeout(600);print('pasa a grande',await ev(E))
    await pg.reload();await pg.wait_for_timeout(900);print('recargada',await ev(E))
    # segunda partida, ida y vuelta
    await ev("async()=>{await ptNueva()}");await pg.evaluate('pk=>__t("(pk)=>{aplicarPack(pk);delete S.sinElegir;S.miPais=\'MEX\';for(let i=0;i<7;i++)jugarFecha();guardarYa()}")(pk)',PN);await pg.wait_for_timeout(500);print('otra',await ev(E))
    await pg.reload();await pg.wait_for_timeout(700);print('otra recargada',await ev(E));await ev("async()=>{await ptAbrir('p1')}");await pg.wait_for_timeout(700);print('vuelvo',await ev(E))
    await pg.reload();await pg.wait_for_timeout(700);print('recargada',await ev(E))
    lim='4.3e6';await pg.reload();await pg.wait_for_timeout(700);await ev("()=>{jugarFecha();guardarYa()}");await pg.wait_for_timeout(300);print('vuelve a chica',await ev(E));await pg.reload();await pg.wait_for_timeout(500);print(await ev(E))
    print(err,av);await b.close()
asyncio.run(main())
