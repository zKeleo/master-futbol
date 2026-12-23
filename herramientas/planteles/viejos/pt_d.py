import asyncio,json
exec(open('/home/claude/scripts/cr.py').read().split('FUZZ=')[0])
RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/'
PK=open('/home/claude/datos/sudamerica.json','rb').read()
LISTA={"paquetes":[{"nombre":"Sudamérica","archivo":"sudamerica.json","bytes":len(PK),"clubes":352,"paises":10,"actualizado":"a"}]}
MU=[['#ffffff','#f2c200','l'],['#a50044','#004d98','f'],['#da291c','#ffffff','l'],['#6cabdd','#ffffff','l'],['#dc052d','#ffffff','l'],['#ffffff','#1c1c1c','f'],['#010e80','#1c1c1c','f'],['#c8102e','#1c1c1c','f']]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for dev,w,h in [('tel',844,390),('tab',1180,820)]:
      c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,service_workers='block'); pg=await c.new_page(); err=[]; pg.on('pageerror',lambda e:err.append(str(e))); av=[]
      pg.on('dialog',lambda d:(av.append(d.message[:60]),asyncio.ensure_future(d.accept())))
      async def idx(r):
        t=open('/home/claude/master-futbol/index.html').read(); await r.fulfill(body=t.replace('render();escCargar();','render();escCargar();window.__t=c=>eval(c);'),content_type='text/html')
      await pg.route('**/index.html',idx); n={'baja':0}; L=json.loads(json.dumps(LISTA))
      async def ruta(r):
        H={'access-control-allow-origin':'*'}
        if r.request.url.endswith('paquetes.json'): return await r.fulfill(body=json.dumps(L),headers=H)
        n['baja']+=1; await r.fulfill(body=PK,headers=H)
      await pg.route(RAW+'**',ruta); ev=lambda q:pg.evaluate('q=>__t(q)()',q)
      async def foto(k): await pg.wait_for_timeout(250); await pg.screenshot(path=f'/home/claude/img/{dev}-{k}.png'); open(f'/home/claude/img/{dev}-{k}.html','w').write(await pg.evaluate(SNAP))
      await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(500); await pg.click('[data-act=bvBajar]'); await pg.click('[data-act=miPais]',timeout=9000)
      await ev("()=>{for(let i=0;i<3;i++){while(!S.se.fin)jugarFecha();nuevaTemporada();}for(let i=0;i<12;i++)jugarFecha();S.config.ritmo='todos';guardarYa();ui.tab='inicio';render()}"); await foto('pt0')
      await pg.click('[data-act=partidas]'); await foto('pt1')
      await pg.click('[data-act=ptNueva]'); await pg.wait_for_selector('.bv'); await pg.wait_for_timeout(400); await foto('pt2'); a0=await ev("()=>[S.gid,!!S.sinElegir,PT.l.length]")
      await pg.click('[data-act=bvBajar]'); await pg.wait_for_selector('.elige',timeout=9000); await pg.click('.pais[data-v=BRA]'); await pg.click('[data-act=miPais]'); await ev("()=>{for(let i=0;i<5;i++)jugarFecha();guardarYa();render()}")
      a1=await ev("()=>[S.gid,S.miPais,S.year,Object.keys(ESC).length,PT.l.length]"); await pg.click('[data-act=partidas]'); await pg.fill('.pa-c:nth-child(2) .pa-n','Con el Mengão'); await pg.locator('.pa-c:nth-child(2) .pa-n').blur(); await foto('pt3')
      print(await pg.evaluate("()=>__t(`(async()=>{try{const t=await dbLeer('partidas','p1');const r=[typeof t,t&&t.length];try{await ptGuardarActual();r.push('guardo')}catch(e){r.push('G '+e)}const st=normalizar(JSON.parse(t));r.push(st.gid,st.year);return r}catch(e){return 'E '+e.stack}})()`)")); await pg.click('.pa-c:nth-child(1) [data-act=ptAbrir]'); await pg.wait_for_timeout(1500); a2=await ev("()=>[S.gid,S.miPais,S.year,S.se.fecha,Object.keys(ESC).length]")
      await pg.reload(); await pg.wait_for_timeout(500); a3=await ev("()=>[S.gid,S.miPais,S.year,S.se.fecha,Object.keys(ESC).length,PT.l.map(x=>x.n||'')]")
      await pg.click('[data-act=partidas]'); await pg.click('.pa-c:nth-child(2) [data-act=ptBorrar]'); await pg.wait_for_timeout(300); a4=await ev("()=>[S.gid,PT.l.length,ui.partidas]")
      L['paquetes']+= [{"nombre":"Europa","archivo":"europa.json","bytes":2600000,"clubes":400,"paises":14,"actualizado":"b","muro":[MU[i%8] for i in range(30)]}]
      await pg.reload(); await pg.wait_for_timeout(500); await pg.click('[data-act=partidas]'); await pg.click('[data-act=ptNueva]'); await pg.wait_for_selector('.bv-packs',timeout=5000); await foto('pt4'); await pg.click('.bv-pk[data-v=europa]'); await foto('pt5')
      print(dev,a0,a1,a2,a3,a4,'bajadas',n['baja'],av,err); await c.close()
    await b.close()
asyncio.run(main())
