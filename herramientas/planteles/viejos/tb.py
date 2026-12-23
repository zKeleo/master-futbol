import asyncio,json,base64
from playwright.async_api import async_playwright
png=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAUAAAAFCAYAAACNbyblAAAAHElEQVQI12P4//8/w38GIAXDIBKE0DHxgljNBAAO9TXL0Y4OHwAAAABJRU5ErkJggg==')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':844,'height':390}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    H={'access-control-allow-origin':'*'}
    pk=open('/home/claude/datos/con-links.json','rb').read()
    await pg.route('**/para-armar.json',lambda r:r.fulfill(body=pk,headers=H)); await pg.route('https://upload.wikimedia.org/**',lambda r:r.fulfill(body=png,content_type='image/png',headers=H))
    await pg.goto('http://localhost:8765/bajar-escudos.html'); await pg.wait_for_timeout(800); print(await pg.inner_text('#intro')); await pg.screenshot(path='/home/claude/img/bajar.png')
    await pg.click('#armar'); await pg.wait_for_selector('#bajar:not([hidden])',timeout=90000); print(await pg.inner_text('#estado'))
    async with pg.expect_download() as d: await pg.click('#bajar')
    f=await d.value; await f.save_as('/tmp/x.json'); x=json.load(open('/tmp/x.json')); print(f.suggested_filename,x['nombre'],len(x['equipos']),sum(1 for t in x['equipos'] if (t.get('escudo')or'').startswith('data:')),sum(1 for t in x['equipos'] if (t.get('escudo')or'').startswith('http')),'etapas' in x['competiciones'][0],err); await b.close()
asyncio.run(main())
