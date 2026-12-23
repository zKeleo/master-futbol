import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':844,'height':390}); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    async def idx(r):
      t=open('/tmp/main.html').read(); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
    await pg.route('**/index.html',idx); await pg.route('**/paquetes.json',lambda r:r.abort())
    await pg.goto('http://localhost:8765/index.html'); await pg.evaluate("j=>{window.PK=JSON.parse(j)}",open('/home/claude/datos/sudamerica.json').read())
    ev=lambda q:pg.evaluate('q=>__t(q)()',q)
    print('valida',await ev("()=>aplicarPack(window.PK)"))
    print(await ev("()=>{S.miPais='URU';usarMiPais();return [S.se.total,Object.keys(S.se.copas).length]}"))
    print(json.dumps(await ev("""()=>{const t0=performance.now(),o=[];for(let i=0;i<20;i++){while(!S.se.fin)jugarFecha();const h=S.hist[S.hist.length-1];const n=x=>x?nombre(x):'—';
      o.push([h.year,n(h.ligas.uru1.tabla[0][0]),n(h.copas['copa-uru']&&h.copas['copa-uru'].champ),n(h.copas.libertadores&&h.copas.libertadores.champ),n(h.copas.sudamericana&&h.copas.sudamericana.champ),n(h.copas.recopa&&h.copas.recopa.champ),n(h.copas['super-uru']&&h.copas['super-uru'].champ),h.ligas.uru1.desc.map(n).join('/'),h.ligas.uru2.asc.map(n).join('/')].join(' | '));
      if(i<19)nuevaTemporada();}
      return {ms:Math.round(performance.now()-t0),kb:Math.round(JSON.stringify(S).length/1024),total:S.se.total,tam:ligas().map(l=>l.id+':'+l.teams.length).join(' '),faltan:S.comps.filter(c=>c.type==='copa'&&!S.hist[5].copas[c.id]).map(c=>c.id),o}}"""),ensure_ascii=False,indent=0))
    await ev("()=>{guardarYa();ui.tab='copas';render();ui.tab='palmares';render();ui.tab='equipos';render();ui.tab='armado';render();ui.tab='ligas';render()}")
    for t in ['t1','t31','t17']:
      await ev("()=>{ui.tab='equipos';abrir('equipo','%s')}"%t); await pg.wait_for_timeout(350); await pg.screenshot(path=f'/home/claude/img/ficha-{t}.png')
    print('err',err); await b.close()
asyncio.run(main())
