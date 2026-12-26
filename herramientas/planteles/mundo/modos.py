import asyncio,subprocess,time,json,sys
from playwright.async_api import async_playwright
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';D='/home/claude/pq/';O='/home/claude/mundo-inventado/fotos/';PA=sys.argv[1] if len(sys.argv)>1 else 'URU'
async def main():
  srv=subprocess.Popen(['python3','-m','http.server','8772','-d','/home/claude/mundo-inventado/juego'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,service_workers='block');pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)));pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    ev=lambda q:pg.evaluate('q=>__t(q)()',q);W={}
    async def ruta(r):
        n=r.request.url.split('/')[-1].split('?')[0];body=W['p'] if n=='sudamerica.json' and 'p' in W else open(D+n,'rb').read();await r.fulfill(body=body,headers={'access-control-allow-origin':'*'})
    await pg.route(RAW+'**',ruta)
    async def foto(n): await pg.wait_for_timeout(400);await pg.screenshot(path=O+n+'.png')
    async def nueva(m):
        await ev("()=>{ui.tab='inicio';render()}")
        if await pg.query_selector('.in-bt [data-act=partidas]'): await pg.click('[data-act=partidas]')
        await pg.click('[data-act=paNueva]');await pg.click(f'[data-act=nmModo][data-v={m}]')
    await pg.goto('http://localhost:8772/index.html');await pg.wait_for_selector('.in-bt');W['p']=await ev("()=>JSON.stringify(mmArma(7))");print('paquete',len(W['p'])//1024,'KB')
    await nueva('mc');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mc-dt',timeout=30000)
    await pg.fill('.mc-form input','Bruno Olivera');await foto('m1');await pg.click('[data-act=mcAClub]');await pg.click('[data-act=mcVerClubes]');await foto('m2');await pg.click('[data-act=mcFirma]');await pg.click('[data-act=mcFirma]');print(await ev("()=>[nombre(S.mc.club),S.teams[S.mc.club].lv,mcLiga().name,Object.keys(S.teams).length]"));await foto('m3')
    for t in ['mcEq','mcMerc','ligas','copas','mcCan','mcClub']:
        await pg.click(f'[data-act=tab][data-v={t}]');await foto('m-'+t)
    r=await ev("()=>{S.config.ritmo='todos';const o=[];for(let y=0;y<3;y++){while(!S.se.fin)jugarFecha();o.push([S.year,nombre(S.mc.club),plata(S.mc.plata)]);S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;nuevaTemporada();}ui.tab='mcSem';render();return o}");print('mi club',r);await foto('m9')
    await nueva('mj');await pg.wait_for_selector('.bv-pk[data-v=sudamerica]');await pg.click('.bv-pk[data-v=sudamerica]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector('.mj-da input',timeout=30000)
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjPu][data-v="7"]');await pg.click('[data-act=mjSeg1]');await foto('j1');await pg.click('[data-act=mjFirma]');await foto('j2')
    r=await ev("()=>{const o=[];S.config.ritmo='todos';for(let i=0;i<20&&!S.se.fin;i++)jugarFecha();ui.rev=null;render();return[S.year,nombre(S.mc.club),S.se.fecha]}");print('mi jugador',r);await foto('j3');print('errores',E);await b.close()
  finally: srv.kill()
asyncio.run(main())
