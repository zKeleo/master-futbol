# Hoja con las camisetas de la muestra, dibujadas por el juego
import asyncio,subprocess,time,json
from playwright.async_api import async_playwright
O='/home/claude/mundo-inventado/'
async def main():
  srv=subprocess.Popen(['python3','-m','http.server','8772','-d',O+'juego'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch();pg=await(await b.new_context(viewport={'width':760,'height':900},device_scale_factor=2,service_workers='block')).new_page()
    await pg.goto('http://localhost:8772/index.html');await pg.wait_for_function('()=>window.__t');await pg.wait_for_timeout(800);ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
    await ev("()=>{aplicarPack(mmArma(7));S.sinElegir=false}")
    for i,ps in enumerate((['URU','ARG','BRA','ESP'],['ENG','ITA','MEX','JPN'])):
      await ev("""ps=>{const h=ps.map(p=>{const l=ligas().find(l=>l.p===p&&l.tier===1),T=l.teams.map(t=>S.teams[t]).sort((a,b)=>b.lv-a.lv).slice(0,10);
        return`<section><h2>${esc(l.name)}</h2><div>${T.map(t=>`<p>${camiseta(t.id,'',false,60)}<b>${esc(t.n)}</b><i>${Math.round(t.lv)}</i></p>`).join('')}</div></section>`}).join('');
        document.body.innerHTML='<style>body{overflow:visible!important;position:static!important;transform:none!important;width:760px!important;height:auto!important;background:#0E1A36!important;margin:0!important;padding:0!important}html{overflow:visible!important;height:auto!important;background:#0E1A36}#hj{padding:22px 24px 8px;width:712px}#hj h2{font:800 27px/1 var(--tit);margin:0 0 12px;color:#F2F4F8}#hj section{margin-bottom:24px}#hj section>div{display:grid;grid-template-columns:repeat(5,1fr);gap:12px 8px}#hj p{margin:0;text-align:center;color:#F2F4F8;font-size:14px;line-height:1.2}#hj p svg{display:block;margin:0 auto 6px}#hj b{font-weight:600;display:block;min-height:34px}#hj i{font:800 17px/1 var(--tit);font-style:normal;color:#A7B2C8}</style><div id="hj">'+h+'</div>'}""",ps)
      await pg.wait_for_timeout(300);await (await pg.query_selector('#hj')).screenshot(path=O+f'mundo-inventado-{i+1}.png')
      await pg.reload();await pg.wait_for_function('()=>window.__t');await pg.wait_for_timeout(600);await ev("()=>{aplicarPack(mmArma(7));S.sinElegir=false}")
    await b.close()
  finally: srv.kill()
asyncio.run(main())
