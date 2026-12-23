import asyncio,json,base64
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':390,'height':800});pg=await c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));n={'i':0}
    async def lista(r): await r.fulfill(body=json.dumps(dict(nombre='Mundo',equipos=[dict(id=f't{i}',n=f'C{i}',p='X',escudo=f'https://upload.wikimedia.org/x{i}.png') for i in range(12)])),headers={'access-control-allow-origin':'*'})
    async def img(r): n['i']+=1;await r.fulfill(body=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='),content_type='image/png',headers={'access-control-allow-origin':'*'})
    await pg.route('**/para-armar-mundo.json',lista);await pg.route('https://upload.wikimedia.org/**',img)
    U='http://localhost:8765/bajar-escudos.html?paquete=mundo'
    await pg.goto(U);await pg.wait_for_timeout(400);print(await pg.inner_text('#intro'));await pg.click('#armar');await pg.wait_for_timeout(1500);print(await pg.inner_text('#estado'),n)
    await pg.reload();await pg.wait_for_timeout(400);await pg.click('#armar');await pg.wait_for_selector('#bajar:not([hidden])',timeout=15000);print(await pg.inner_text('#estado'),n,err);await b.close()
asyncio.run(main())
